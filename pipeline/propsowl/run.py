"""One refresh run: fetch, model, keep the track record, write data/*.json.

A failing source keeps that sport's last published picks; only a bug makes the run exit 1.
Each run fetches a short window, so what sources return is kept per sport in data/state/.
"""

import argparse
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import httpx
from pydantic import BaseModel, ConfigDict, ValidationError

from propsowl import config
from propsowl.budget import can_spend
from propsowl.model import elo
from propsowl.model import nba
from propsowl.picks import build_game_picks, build_props, props_of_day
from propsowl.record import freeze_started, merge_pending, update_history
from propsowl.schedule import SPORTS, Plan, catchup_plan, next_run, parse_manual, plan_for
from propsowl.schema import EloFile, Meta, PendingFile, PicksFile, PropsFile, Sport, SportMeta
from propsowl.sources import (
    football_stats, nba_injuries, nba_stats, odds_api, oddspapi, opendota, pandascore,
)
from propsowl.sources.http import make_client
from propsowl.sources.types import Event, MarketQuote, PlanLimit, PlayerGame, SourceError, TeamResult

ORDER: tuple[Sport, ...] = ("nba", "football", "dota2", "mlbb")
ODDS_SPORT_KEYS = {
    "nba": (config.SPORT_KEY_NBA,),
    "football": (config.SPORT_KEY_EPL, config.SPORT_KEY_UCL),
}


class SportState(BaseModel):
    """data/state/{sport}.json: what the sources said, pruned."""

    model_config = ConfigDict(validate_assignment=True)  # never write what cannot be loaded

    events: list[Event] = []
    quotes: list[MarketQuote] = []
    results: list[TeamResult] = []
    games: list[PlayerGame] = []
    fetched_at: datetime | None = None  # last good stats fetch; sets the next window
    paid_at: datetime | None = None  # last paid odds call, failed or not; dates the credit balance
    blind_calls: int = 0  # paid calls this month that never told us the balance
    resume_from: date | None = None  # a capped fetch stopped here: the next one starts here
    odds_tried_at: datetime | None = None  # Dota: last OddsPapi fetch, to space them out
    out: dict[str, list[str]] = {}  # NBA: the last injury report read, by site date


class Credits(BaseModel):
    remaining: int | None
    used: int = 0


def _key(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SourceError(f"{name} is not set")
    return value


def _merge(old: list, new: list, key) -> list:
    return list({key(item): item for item in (*old, *new)}.values())


# --- fetching ---------------------------------------------------------------


def _fetch_odds(
    client, sport: Sport, state: SportState, credits: Credits, now: datetime, manual: bool = True
) -> str | None:
    """The status when a paid call was skipped, else None."""
    key = _key("ODDS_API_KEY")
    events = {k: odds_api.fetch_events(client, key, k) for k in ODDS_SPORT_KEYS[sport]}
    state.events = [e for found in events.values() for e in found]
    window = now + timedelta(hours=config.ODDS_EVENTS_WINDOW_HOURS)
    skipped = "skipped_no_games"
    too_soon = not manual and state.paid_at is not None and now - state.paid_at < timedelta(hours=config.ODDS_MIN_GAP_HOURS)
    for sport_key, found in events.items():
        if not any(now < e.starts_at <= window for e in found):
            continue
        if too_soon:  # the last paid call is still fresh: keep its odds, spend nothing
            skipped = skipped if skipped == "skipped_budget" else None
            continue
        blind = credits.remaining is None
        # per sport: a run that skips this sport must not leave last month's count in force
        if state.paid_at and (state.paid_at.year, state.paid_at.month) < (now.year, now.month):
            state.blind_calls = 0
        if not can_spend(credits.remaining, config.ODDS_REQUEST_COST) or (
            blind and state.blind_calls >= config.ODDS_BLIND_CALLS
        ):
            skipped = "skipped_budget"
            continue
        # charged before the call: a failure after spending must still count
        if blind:
            state.blind_calls += 1
        else:
            credits.remaining -= config.ODDS_REQUEST_COST
        credits.used += config.ODDS_REQUEST_COST
        state.paid_at = now
        try:
            quotes, remaining = odds_api.fetch_odds(client, key, sport_key)
        except Exception as e:  # even a client bug: a crashed run would not save the charge
            # other errors by name only: their messages can carry the URL, and the key is in it
            detail = e if isinstance(e, (SourceError, ValidationError)) else type(e).__name__
            raise SourceError(f"paid call failed: {detail}") from e
        if remaining is not None:
            credits.remaining, state.blind_calls = remaining, 0
        state.quotes = _merge(state.quotes, quotes, lambda q: (q.event_id, q.market))
        if skipped != "skipped_budget":
            skipped = None
    return skipped


def _fetch_dota_odds(client, state: SportState) -> None:
    state.events, quotes = oddspapi.fetch_dota(client, _key("ODDSPAPI_KEY"))
    state.quotes = _merge(state.quotes, quotes, lambda q: (q.event_id, q.market))


def _since(sport: Sport, state: SportState, now: datetime, backfill: int | None):
    if backfill:
        return (now - timedelta(days=backfill)).date()
    first = (now - timedelta(days=config.FIRST_FETCH_DAYS[sport])).date()
    since = first
    if state.fetched_at is not None:
        least, most = (timedelta(days=d) for d in config.REFETCH_DAYS)
        since = (now - min(max(now - state.fetched_at + timedelta(days=1), least), most)).date()
    if state.resume_from:  # further back than usual if need be, or the gap would be skipped
        # but never past the first-fetch window: a capped backfill would crawl a year of box scores
        since = min(since, max(state.resume_from, first))
    return since


def _fetch_stats(client, sport: Sport, state: SportState, now: datetime, backfill: int | None) -> None:
    since = _since(sport, state, now, backfill)
    games: list[PlayerGame] = []
    have = {g.event_id for g in state.games}
    if sport == "nba":
        results, games, resume_from = nba_stats.fetch_recent(client, _key("BALLDONTLIE_KEY"), since, have=have)
        state.resume_from = resume_from
    elif sport == "football":
        results, games, resume_from = football_stats.fetch_recent(
            client, _key("API_FOOTBALL_KEY"), since,
            max_requests=config.API_FOOTBALL_MAX_REQUESTS_PER_RUN,
            have=have,
        )
        state.resume_from = resume_from  # first: a bad value must leave the stored data as it was
    elif sport == "dota2":
        _, results, games = opendota.fetch_recent(client, since)  # finished series only
    else:
        state.events, results = pandascore.fetch_mlbb(client, _key("PANDASCORE_TOKEN"), since)
    # by status too: a postponed original and its replay can share an id
    state.results = _merge(state.results, results, lambda r: (r.event_id, r.status == "final"))
    # a box score is replaced whole, so namesakes within a game stay two rows
    refreshed = {g.event_id for g in games}
    state.games = [g for g in state.games if g.event_id not in refreshed] + games
    state.fetched_at = now


def _box_scores_stale(state: SportState, now: datetime) -> bool:
    """Games finished days ago, all newer than the last box score: the file has stopped moving."""
    newest = max((g.played_at for g in state.games), default=None)
    overdue = now - timedelta(days=config.BOX_STALE_DAYS)
    return any(
        r.status == "final" and r.played_at < overdue and (newest is None or r.played_at > newest)
        for r in state.results
    )


def _out_list(data: Path, games: list[PlayerGame]) -> dict[str, set[str]]:
    """data/out.json, typed by hand: {"YYYY-MM-DD" as the site shows the game: ["Player Name", ...]}."""
    path = data / "out.json"
    if not path.exists():
        return {}
    try:
        listed = json.loads(path.read_text(encoding="utf-8-sig"))
        out = {}
        for day, names in listed.items():
            if not isinstance(names, list):
                raise ValueError
            out[date.fromisoformat(day).isoformat()] = {nba.plain_name(n): n for n in names}
    except (ValueError, TypeError, AttributeError):
        print('out list: data/out.json is not {"date": ["name"]}; ignored', file=sys.stderr)
        return {}
    known = {nba.plain_name(g.player) for g in games}
    for names in out.values():
        for plain, typed in names.items():
            if plain not in known:
                print(f"out list: no NBA player called {typed!r}", file=sys.stderr)
    return {day: set(names) for day, names in out.items()}


def _fetch_injuries(client, state: SportState, now: datetime) -> None:
    """A failure keeps the last list and does not fail the sport: its picks are still good."""
    window = now + timedelta(hours=config.ODDS_EVENTS_WINDOW_HOURS)
    upcoming = [e for e in state.events if now < e.starts_at <= window]
    try:
        state.out = nba_injuries.fetch_out(client, upcoming)
    except (SourceError, ValidationError) as e:
        print(f"nba: injuries: {e}", file=sys.stderr)


def _prune(state: SportState, now: datetime) -> None:
    """Keeps each team's last games, whole, and sorts everything so the daily diffs stay small."""
    floor = now - timedelta(days=config.HISTORY_MAX_DAYS)

    results, count = [], {}
    for r in sorted(state.results, key=lambda r: (r.played_at, r.event_id), reverse=True):
        wanted = any(count.get(t, 0) < config.HISTORY_GAMES for t in (r.home, r.away))
        for team in (r.home, r.away):
            count[team] = count.get(team, 0) + 1
        if wanted and r.played_at >= floor:
            results.append(r)
    state.results = results[::-1]

    games, seen = [], {}
    newest_first = sorted(state.games, key=lambda g: (g.played_at, g.event_id), reverse=True)
    for g in newest_first:
        of_team = seen.setdefault(g.team, set())
        if g.played_at >= floor and (g.event_id in of_team or len(of_team) < config.HISTORY_GAMES):
            of_team.add(g.event_id)
            games.append(g)
    state.games = sorted(games, key=lambda g: (g.played_at, g.event_id, g.team, g.player))

    state.events = sorted(
        (e for e in state.events if e.starts_at > now), key=lambda e: (e.starts_at, e.id)
    )
    upcoming = {e.id for e in state.events}
    state.quotes = sorted(
        (q for q in state.quotes if q.event_id in upcoming), key=lambda q: (q.event_id, q.market)
    )


def _warn_unknown_teams(sport: Sport, state: SportState, ratings: EloFile, now: datetime) -> None:
    """Sources are joined on exact team names; a mismatch fails silently, so say it in the log."""
    known = set(ratings.ratings.get(sport, {}))
    known.update(t for r in state.results for t in (r.home, r.away))
    window = now + timedelta(hours=config.ODDS_EVENTS_WINDOW_HOURS)
    upcoming = {t for e in state.events if e.starts_at <= window for t in (e.home, e.away)}
    for team in sorted(upcoming - known):
        print(f"warning: {sport}: no rating or results for {team!r}: check the name mapping",
              file=sys.stderr)


def _apply_elo(ratings: EloFile, sport: Sport, results: list[TeamResult]) -> None:
    done = set(ratings.processed)
    for r in sorted(results, key=lambda r: (r.played_at, r.event_id)):
        # unscored or postponed games stay unprocessed, so the real result still counts later
        if r.event_id in done or r.status != "final" or r.home_score is None or r.away_score is None:
            continue
        elo.update(
            ratings.ratings.setdefault(sport, {}), r, config.ELO_K, config.ELO_HOME_ADVANTAGE[sport]
        )
        ratings.processed.append(r.event_id)
        done.add(r.event_id)


# --- files ------------------------------------------------------------------


def _load(path: Path, model, default):
    """A file that exists but does not parse raises: starting over would erase it."""
    if not path.exists():
        return default
    return model.model_validate_json(path.read_text(encoding="utf-8"))


def _write(path: Path, model: BaseModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(model.model_dump_json(indent=1) + "\n", encoding="utf-8", newline="\n")
    temp.replace(path)


# --- the run ----------------------------------------------------------------


def _next(sport: Sport, kind: str, now: datetime) -> datetime | None:
    try:
        return next_run(sport, kind, now)
    except ValueError:  # esports have no odds slot
        return None


def refresh(client: httpx.Client, plan: Plan, data: Path, now: datetime, backfill: int | None) -> None:
    meta = _load(data / "meta.json", Meta, None)
    old_picks = _load(data / "picks.json", PicksFile, PicksFile(picks=[])).picks
    old_props = _load(data / "props.json", PropsFile, PropsFile(props=[], props_of_day=[])).props
    pending = _load(data / "pending.json", PendingFile, PendingFile(picks=[], props=[]))
    ratings = _load(data / "elo.json", EloFile, EloFile(ratings={}, processed=[]))
    states = {s: _load(data / "state" / f"{s}.json", SportState, SportState()) for s in ORDER}

    credits = Credits(remaining=meta.odds_credits_remaining if meta else None)
    paid = [s.paid_at for s in states.values() if s.paid_at]
    # shortcut: assumes The Odds API resets on the 1st (UTC); only a paid call reports the balance
    if paid and (max(paid).year, max(paid).month) < (now.year, now.month):
        credits.remaining = None

    planned = [s for s in ORDER if s in plan.odds | plan.stats]
    failed: set[Sport] = set()
    unavailable: set[Sport] = set()  # the free plan does not cover it: shown as such, never as an error
    skipped: dict[Sport, str] = {}
    odds_fetched: set[Sport] = set()
    stale: set[Sport] = set()  # shown as an error, but the picks are still rebuilt

    def attempt(sport, what, fetch) -> bool:
        try:
            fetch()
            return True
        except PlanLimit as e:
            print(f"{sport}: {what}: {e}", file=sys.stderr)
            unavailable.add(sport)
            return False
        except (SourceError, ValidationError) as e:  # ValidationError: a bad value from a source
            print(f"{sport}: {what}: {e}", file=sys.stderr)
            failed.add(sport)
            return False

    for sport in planned:
        state = states[sport]
        if sport in plan.stats:
            attempt(sport, "stats", lambda: _fetch_stats(client, sport, state, now, backfill))
            if sport == "nba" and sport not in failed and _box_scores_stale(state, now):
                print("nba: stats: no box score for games finished days ago", file=sys.stderr)
                stale.add(sport)
        # without a single result nothing can be modelled or graded: never pay for its odds
        if sport in plan.odds and sport in ODDS_SPORT_KEYS and state.fetched_at is None:
            old_meta = meta.sports.get(sport) if meta else None
            # a sport the plan cannot serve stays "unavailable" on a run that only asked for its odds
            (unavailable if sport in unavailable or (old_meta and old_meta.status == "unavailable") else failed).add(sport)
        elif sport in plan.odds and sport in ODDS_SPORT_KEYS:
            def odds():
                status = _fetch_odds(client, sport, state, credits, now, plan.manual)
                if status:
                    skipped[sport] = status
                if state.paid_at == now:
                    odds_fetched.add(sport)
            attempt(sport, "odds", odds)
            if state.paid_at == now:  # saved at once: a later crash must not forget the charge
                _write(data / "state" / f"{sport}.json", state)
                if meta:
                    charged = {"odds_credits_remaining": credits.remaining}
                    _write(data / "meta.json", meta.model_copy(update=charged))
        # Dota's schedule and odds have no slot of their own, so they come with either task
        gap = timedelta(hours=config.ODDSPAPI_MIN_HOURS)
        if sport == "dota2" and (state.odds_tried_at is None or now - state.odds_tried_at >= gap):
            state.odds_tried_at = now
            _write(data / "state" / "dota2.json", state)  # a later crash must not forget the request
            if attempt(sport, "odds", lambda: _fetch_dota_odds(client, state)):
                odds_fetched.add(sport)
        if sport == "nba":  # after the odds: they bring the upcoming games
            _fetch_injuries(client, state, now)
        _apply_elo(ratings, sport, state.results)  # before pruning, so a backfill counts in full
        _prune(state, now)
        _warn_unknown_teams(sport, state, ratings, now)

    picks, props = [], []
    for sport in ORDER:  # carried-over lists shed started games, like fresh ones
        if sport in planned and sport not in failed:
            state = states[sport]
            built = build_game_picks(
                state.events, state.quotes, ratings.ratings.get(sport, {}), state.results, now
            )
            picks += sorted(built, key=lambda p: (p.starts_at, p.id))
            out = None
            if sport == "nba":  # the report and what was typed by hand add up
                out = _out_list(data, state.games)
                for day, names in state.out.items():
                    out[day] = out.get(day, set()) | {nba.plain_name(n) for n in names}
            props += sorted(build_props(state.events, state.games, now, out), key=lambda p: (p.starts_at, p.id))
        else:
            picks += [p for p in old_picks if p.sport == sport and p.starts_at > now]
            props += [p for p in old_props if p.sport == sport and p.starts_at > now]
    of_day = props_of_day([p for p in props if p.starts_at > now])

    data.mkdir(parents=True, exist_ok=True)
    pending = merge_pending(pending, picks, props, set(of_day), now)
    frozen, items = freeze_started(pending, now)
    record = update_history(
        data / "history.jsonl", frozen, items,
        [r for s in states.values() for r in s.results],
        [g for s in states.values() for g in s.games],
        now,
    )
    _write(data / "pending.json", pending)  # only after the history holds the frozen picks
    _write(data / "elo.json", ratings)
    for sport in planned:
        _write(data / "state" / f"{sport}.json", states[sport])
    _write(data / "picks.json", PicksFile(picks=picks))
    _write(data / "props.json", PropsFile(props=props, props_of_day=of_day))
    _write(data / "record.json", record)

    sports = {}
    for sport in ORDER:
        old = meta.sports.get(sport) if meta else None
        if sport in failed | stale:
            status = "error"
        elif sport in unavailable:
            status = "unavailable"
        elif sport in skipped:
            status = skipped[sport]
        elif sport not in planned:
            status = old.status if old else "error"  # never run: no data is not "ok"
        elif old and sport not in plan.odds and (
            old.status.startswith("skipped")
            or (old.status == "error" and sport in ODDS_SPORT_KEYS)  # esports have no odds slot
        ):
            status = old.status  # a stats run says nothing about why the odds are old
        else:
            status = "ok"
        good = sport not in failed | unavailable
        sports[sport] = SportMeta(
            odds_updated_at=now if good and sport in odds_fetched else old and old.odds_updated_at,
            stats_updated_at=now if good and sport in plan.stats else old and old.stats_updated_at,
            # carried over unless due now, so a missed slot turns the site's banner stale
            # nothing is due for a sport the plan cannot serve, so it cannot make the site's banner stale
            next_odds_at=None if status == "unavailable" else _next(sport, "odds", now) if sport in plan.odds or not old else old.next_odds_at,
            next_stats_at=None if status == "unavailable" else _next(sport, "stats", now) if sport in plan.stats or not old else old.next_stats_at,
            status=status,
        )
    _write(data / "meta.json", Meta(
        generated_at=now,
        timezone=config.TIMEZONE,
        sports=sports,
        odds_credits_remaining=credits.remaining,
        odds_credits_used_this_run=credits.used,
    ))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="propsowl.run", description=__doc__)
    what = parser.add_mutually_exclusive_group()
    what.add_argument("--slot", help="the cron string that triggered the run")
    what.add_argument("--tasks", help="for example odds:nba,stats:dota2")
    what.add_argument("--catchup", action="store_true", help="run only what is overdue; does nothing when all is fresh")
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--now", type=datetime.fromisoformat, help="ISO time with an offset")
    parser.add_argument("--backfill-elo", type=int, metavar="DAYS", help="fetch this many days of results")
    args = parser.parse_args(argv)
    if args.now and args.now.tzinfo is None:
        parser.error("--now needs an offset, for example 2026-12-13T14:07:00+00:00")
    now = (args.now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    if args.slot:
        plan = plan_for(args.slot, now.hour)
    elif args.catchup:
        plan = catchup_plan(_load(args.data_dir / "meta.json", Meta, None), now)
        if not plan.odds and not plan.stats:
            print("catch-up: nothing is overdue")
            return 0
        print(f"catch-up: odds {sorted(plan.odds)}, stats {sorted(plan.stats)}")
    elif args.tasks:
        plan = parse_manual(args.tasks)
    elif args.backfill_elo:
        plan = Plan(frozenset(), SPORTS)
    else:
        parser.error("one of --slot, --tasks, --catchup or --backfill-elo is required")
    with make_client() as client:
        refresh(client, plan, args.data_dir, now, args.backfill_elo)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
