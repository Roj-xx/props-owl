"""The public track record: freeze what was published at start time, grade it, never lose it.

Order for one job run: merge_pending, freeze_started, update_history (writes history.jsonl),
and only then save pending.json, so a crash in between cannot lose a pick.
"""

from datetime import datetime, timedelta
from pathlib import Path

from propsowl.picks import _with_pra
from propsowl.schema import (
    HistoryLine, PendingFile, Pick, Prop, RecordFile, RecordItem, RecordSummary,
)
from propsowl.sources.types import PlayerGame, TeamResult

# shortcut: a source that only gives a game date needs a wider window, but over 12 h risks grading
# yesterday's game between the same two teams; revisit when the source clients exist.
MATCH_WINDOW = timedelta(hours=12)
# a box score can arrive with some players still missing
BOX_SCORE_WAIT = timedelta(hours=12)
STAT_LABELS = {"threes": "threes", "pra": "points+rebounds+assists"}


def published(path: Path, pending: PendingFile) -> list[Pick | Prop]:
    """Everything that ever went out as one of the best, started or not."""
    return [p for p in (*(h.frozen for h in load_history(path)), *pending.picks, *pending.props) if p.best]


def merge_pending(pending: PendingFile, picks_now: list[Pick], props_now: list[Prop], now: datetime) -> PendingFile:
    """The last version published before start wins. Nothing already pending is ever removed here."""
    picks = {p.id: p for p in pending.picks}
    props = {p.id: p for p in pending.props}
    for store, latest in ((picks, picks_now), (props, props_now)):
        for new in latest:
            old = store.get(new.id)
            if new.starts_at > now and (old is None or old.starts_at > now):
                store[new.id] = new
    return PendingFile(picks=list(picks.values()), props=list(props.values()))


def freeze_started(pending: PendingFile, now: datetime) -> tuple[list[Pick | Prop], list[RecordItem]]:
    """Removes started games from `pending` (in place). Returns them and their record items, in step."""
    frozen = [p for p in (*pending.picks, *pending.props) if p.starts_at <= now]
    pending.picks = [p for p in pending.picks if p.starts_at > now]
    pending.props = [p for p in pending.props if p.starts_at > now]
    items = [
        RecordItem(
            pick_id=p.id,
            kind="pick" if isinstance(p, Pick) else "prop",
            sport=p.sport,
            label=_label(p),
            starts_at=p.starts_at,
            odds=p.odds if isinstance(p, Pick) else None,
            result="pending",
            profit_100=None,
            best=p.best,
        )
        for p in frozen
    ]
    return frozen, items


def _label(p: Pick | Prop) -> str:
    if isinstance(p, Prop):
        if p.stat == "anytime_goal":
            return f"{p.player} to score anytime"
        return f"{p.player} {p.side} {p.line:g} {STAT_LABELS.get(p.stat, p.stat)}"
    match = f"{p.home} vs {p.away}"
    if p.market == "winner":
        if p.selection == "draw":
            return f"{match}: draw"
        return f"{p.selection} to beat {p.away if p.selection == p.home else p.home}"
    if p.market == "btts":
        return f"{match}: both teams to score: {p.selection}"
    if p.market == "series_score":
        return f"{match}: exact score {p.selection}"
    unit = "maps" if p.market == "maps_total" else {"nba": "points", "football": "goals"}.get(p.sport, "maps")
    return f"{match}: {p.selection} {p.line:g} {unit}"


def grade(
    items: list[RecordItem],
    frozen: dict[str, Pick | Prop],
    results: list[TeamResult],
    games: list[PlayerGame],
    now: datetime,
) -> list[RecordItem]:
    """Grades pending items only. Anything without enough data to decide stays pending."""
    graded = []
    for item in items:
        outcome = _outcome(frozen[item.pick_id], results, games, now) if item.result == "pending" else None
        if outcome is None:
            graded.append(item)
            continue
        if outcome == "void":
            profit = 0.0
        elif item.odds is None:
            profit = None
        else:
            profit = round(100 * (item.odds - 1), 2) if outcome == "won" else -100.0
        graded.append(item.model_copy(update={"result": outcome, "profit_100": profit}))
    return graded


def _find_result(p: Pick | Prop, results: list[TeamResult]) -> TeamResult | None:
    """By event id, else (odds and stats sources number games differently) by teams and start time."""
    teams = {p.home, p.away} if isinstance(p, Pick) else {p.team, p.opponent}
    same = [r for r in results if r.sport == p.sport and {r.home, r.away} == teams]
    # an earlier result under this id is the postponed original of a replayed game
    near = [r for r in same if r.event_id == p.event_id and r.played_at >= p.starts_at - MATCH_WINDOW] or [
        r for r in same if abs(r.played_at - p.starts_at) <= MATCH_WINDOW
    ]
    return min(near, key=lambda r: (abs(r.played_at - p.starts_at), r.status != "final"), default=None)


def _outcome(
    p: Pick | Prop, results: list[TeamResult], games: list[PlayerGame], now: datetime
) -> str | None:
    result = _find_result(p, results)
    if result is None:
        return None
    if result.status != "final":
        return "void"
    if isinstance(p, Prop):
        return _prop_outcome(p, result, games, now)
    home, away = result.home_score, result.away_score
    if home is None or away is None:
        return None
    if result.home != p.home:
        home, away = away, home

    if p.market in ("total", "maps_total"):
        return _over_under(home + away, p.line, p.selection)
    if p.market == "btts":
        won = (home > 0 and away > 0) == (p.selection == "yes")
    elif p.market == "series_score":
        won = [int(n) for n in p.selection.split("-")] == [home, away]  # home-first
    else:  # winner
        winner = p.home if home > away else p.away if away > home else "draw"
        won = p.selection == winner
    return "won" if won else "lost"


def _prop_outcome(p: Prop, result: TeamResult, games: list[PlayerGame], now: datetime) -> str | None:
    team = [g for g in games if g.event_id == result.event_id and g.team == p.team]
    if not team:
        return None  # box score not in yet
    mine = [g for g in team if g.player == p.player]
    if not mine:
        return "void" if now - result.played_at > BOX_SCORE_WAIT else None  # did not play
    if len(mine) == 1 and mine[0].minutes == 0:
        return "void"  # did not play
    if len(mine) > 1:
        return None  # several rows for one game: a guess could be wrong
    value = _with_pra(mine[0]).stats.get(p.stat)
    return None if value is None else _over_under(value, p.line, p.side)


def _over_under(value: float, line: float, side: str) -> str:
    if value == line:
        return "void"  # push
    return "won" if (value > line) == (side == "over") else "lost"


def summarize(items: list[RecordItem], now: datetime, days: int = 30) -> RecordSummary:
    recent = [i for i in items if i.starts_at >= now - timedelta(days=days)]
    won, lost, void = (sum(i.result == r for i in recent) for r in ("won", "lost", "void"))
    return RecordSummary(
        picks=won + lost + void,
        won=won,
        lost=lost,
        void=void,
        hit_rate=won / (won + lost) if won + lost else None,
        profit_100=round(sum(i.profit_100 or 0.0 for i in recent), 2),
    )


def load_history(path: Path) -> list[HistoryLine]:
    """A bad line raises: skipping it would erase that pick at the next write."""
    if not path.exists():
        return []
    # not splitlines(): a name may contain U+2028, which JSON leaves unescaped
    lines = path.read_text(encoding="utf-8").split("\n")
    return [HistoryLine.model_validate_json(line) for line in lines if line.strip()]


def update_history(
    path: Path,
    frozen: list[Pick | Prop],
    items: list[RecordItem],
    results: list[TeamResult],
    games: list[PlayerGame],
    now: datetime,
) -> RecordFile:
    """Adds newly frozen picks, grades what is pending, returns record.json's content.

    One line per id and start time. A start over 12 h later under the same id is a replay: it gets its own line
    unless the pick was already won or lost, and the line it replaces, if its own results cannot grade it, is void.
    """
    history = load_history(path)
    latest = {h.item.pick_id: h for h in history}
    for pick, item in zip(frozen, items, strict=True):
        old = latest.get(item.pick_id)
        if old:
            if old.item.result not in ("void", "pending") or item.starts_at - old.item.starts_at <= MATCH_WINDOW:
                continue
            if old.item.result == "pending":
                # the original may have been played after all: its own result beats a void
                earlier = [r for r in results if r.played_at < item.starts_at - MATCH_WINDOW]
                [old.item] = grade([old.item], {item.pick_id: old.frozen}, earlier, games, now)
            if old.item.result == "pending":
                old.item = old.item.model_copy(update={"result": "void", "profit_100": 0.0})
        latest[item.pick_id] = HistoryLine(item=item, frozen=pick)
        history.append(latest[item.pick_id])
    for h in history:
        [h.item] = grade([h.item], {h.item.pick_id: h.frozen}, results, games, now)
    graded = [h.item for h in history]
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(
        "".join(h.model_dump_json() + "\n" for h in history), encoding="utf-8", newline="\n"
    )
    temp.replace(path)
    return RecordFile(
        matches_30d=summarize([i for i in graded if i.best and i.kind == "pick"], now),
        players_30d=summarize([i for i in graded if i.best and i.kind == "prop"], now),
        before_30d=summarize([i for i in graded if not i.best], now),
        items=sorted(graded, key=lambda i: i.starts_at, reverse=True),
    )
