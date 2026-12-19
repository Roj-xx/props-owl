"""Turn source data into candidates, and choose the few the site shows.

MarketQuote outcome keys may be "home"/"away" or the team names, plus "draw"; any case.
`published` is what the site shows now, by id: that bet is never switched, only its numbers move.
"""

import hashlib
import re
import unicodedata
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import date, datetime, timedelta, timezone
from statistics import mean

from propsowl import config
from propsowl.model import nba
from propsowl.model.elo import expected
from propsowl.model.odds_math import blend, devig
from propsowl.model.props import calibrate, default_line, make_dist, p_over
from propsowl.schema import Calibration, Pick, Prop, Reason
from propsowl.sources.types import Event, MarketQuote, PlayerGame, TeamResult

NO_ODDS = ("mlbb",)  # no free source has them
STATS = ("points", "rebounds", "assists", "threes", "pra")
ACTIVE_DAYS = 30
PHT = timezone(timedelta(hours=8))  # the site's dates; the Philippines has no daylight saving
MAX_PROP_ID = 71  # "/tl/prop/{id}/" must fit the path check in site/functions/api/e.ts


def site_date(at: datetime) -> date:
    return at.astimezone(PHT).date()


def _upcoming(events: list[Event], now: datetime) -> list[Event]:
    """Today's and tomorrow's. Whole days, because a day's best cannot be told from its first few games."""
    last = site_date(now) + timedelta(days=1)
    return sorted((e for e in events if e.starts_at > now and site_date(e.starts_at) <= last), key=lambda e: e.starts_at)


def choose(found: list, out: list, a_day: int) -> list:
    """The surest of `found` that can join what is already `out`: one per match, and `a_day` per site date."""
    full, taken = Counter(site_date(x.starts_at) for x in out), {x.event_id for x in out}
    joining = []
    for x in sorted(found, key=lambda x: (-x.chance, x.id)):
        day = site_date(x.starts_at)
        if x.chance >= config.BEST_MIN_CHANCE and x.event_id not in taken and full[day] < a_day:
            joining.append(x)
            taken.add(x.event_id)
            full[day] += 1
    return joining


# --- match winners ----------------------------------------------------------


def build_game_picks(
    events: list[Event],
    quotes: list[MarketQuote],
    ratings: dict[str, float],
    results: list[TeamResult],
    now: datetime,
    published: dict[str, Pick] = {},
) -> list[Pick]:
    latest = {q.event_id: q for q in sorted(quotes, key=lambda q: q.fetched_at) if q.market == "h2h"}
    finals = sorted(
        (r for r in results
         if r.status == "final" and r.home_score is not None and r.away_score is not None),
        key=lambda r: r.played_at,
    )
    found = []
    for event in _upcoming(events, now):
        id = f"{event.sport}-{event.id}-winner"
        pick = _winner(id, event, latest.get(event.id), ratings, finals, published.get(id))
        if pick:
            found.append(pick)
    return found


def _won(team: str, finals: list[TeamResult]) -> list[bool]:
    """Per game, oldest first."""
    return [(r.home_score > r.away_score) if r.home == team else (r.away_score > r.home_score)
            for r in finals if team in (r.home, r.away)]


def _winner(
    id: str, event: Event, quote: MarketQuote | None, ratings: dict[str, float], finals: list[TeamResult], was: Pick | None
) -> Pick | None:
    sport, teams = event.sport, {"home": event.home, "away": event.away}
    if sport in ("dota2", "mlbb") and event.best_of not in (3, 5, 7):
        return None  # a Bo2 can draw, and a Bo1 is closer to a coin flip than the rating knows
    form = {t: _won(t, finals) for t in teams.values()}
    if min(len(games) for games in form.values()) < config.MIN_GAMES:
        return None

    prices, market = {}, None
    if quote:
        names = {t.casefold(): side for side, t in teams.items()}
        prices = {names.get(k.casefold(), k.casefold()): v for k, v in quote.outcomes.items()}
        sides = ("home", "draw", "away") if sport == "football" else ("home", "away")
        if all(side in prices for side in sides):
            market = devig({side: prices[side] for side in sides})
    if market is None and sport not in NO_ODDS:
        return None  # where odds exist, our rating alone is not good enough

    draw = market.get("draw", 0) if market else 0
    p_home = expected(ratings[event.home], ratings[event.away], config.ELO_HOME_ADVANTAGE[sport])
    ours = {side: blend(p * (1 - draw), market and market[side]) for side, p in (("home", p_home), ("away", 1 - p_home))}
    side = max(ours, key=ours.get) if was is None else "home" if was.selection == event.home else "away"
    if was is None and market and prices[side] < config.BEST_MIN_ODDS:
        return None

    team, other = teams[side], teams["away" if side == "home" else "home"]
    recent, diff = form[team][-config.LAST_GAMES:], round(ratings[team] - ratings[other])
    reasons = [Reason(code="form_last10", params={"team": team, "wins": sum(recent), "n": len(recent)})]
    if diff > 0:
        reasons.append(Reason(code="rating_edge", params={"team": team, "diff": diff}))
    if side == "home" and config.ELO_HOME_ADVANTAGE[sport]:
        reasons.append(Reason(code="home_advantage", params={"team": team}))
    return Pick(
        id=id,
        sport=sport,
        league=event.league,
        event_id=event.id,
        starts_at=event.starts_at,
        home=event.home,
        away=event.away,
        best_of=event.best_of,
        market="winner",
        selection=team,
        line=None,
        our_prob=ours[side],
        odds=prices[side] if market else None,
        odds_at=quote.fetched_at if market else None,
        implied_prob=market[side] if market else None,
        reasons=reasons,
        best=True,
    )


# --- NBA players ------------------------------------------------------------


def _slug(name: str, room: int) -> str:
    """URL-safe and stable for a name. Non-ASCII or cut names get a hash, so "José" is not "Jose"."""
    plain = "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c))
    ascii_name = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    if ascii_name and name.isascii() and "\n" not in name and len(ascii_name) <= room:
        return ascii_name
    digest = hashlib.sha1(name.encode()).hexdigest()[:8]
    head = ascii_name[: max(room - 9, 0)].strip("-")
    return f"{head}-{digest}" if head else digest


def _prop_id(event_id: str, name: str, stat: str) -> str:
    prefix = f"nba-{event_id}-"
    return f"{prefix}{_slug(name, MAX_PROP_ID - len(prefix) - len(stat) - 1)}-{stat}"


def _with_pra(game: PlayerGame) -> PlayerGame:
    parts = ("points", "rebounds", "assists")
    if "pra" in game.stats or not all(p in game.stats for p in parts):
        return game
    return replace(game, stats={**game.stats, "pra": sum(game.stats[p] for p in parts)})


def build_props(
    events: list[Event],
    games: list[PlayerGame],
    now: datetime,
    out: dict[str, set[str]] = {},
    published: dict[str, Prop] = {},
) -> list[Prop]:
    """Every regular, in every stat a sportsbook would offer him in.

    out: site date (ISO) -> plain names (nba.plain_name) of players not playing.
    """
    games = sorted((_with_pra(g) for g in games if g.played_at <= now), key=lambda g: g.played_at)
    # sources give no player id, so a player is (name, team)
    debut = defaultdict(dict)  # name -> team -> first game
    squads = defaultdict(dict)  # team -> game -> {player: box score row}, oldest first
    for g in games:
        debut[g.player].setdefault(g.team, g.played_at)
        squads[g.team].setdefault(g.event_id, {})[g.player] = g
    next_match = {}  # team -> its next event
    for event in _upcoming(events, now):
        for team in (event.home, event.away):
            next_match.setdefault(team, event)

    props = []
    for stat in STATS:
        history = defaultdict(list)
        allowed = defaultdict(lambda: defaultdict(float))  # defence -> game -> total
        for g in games:
            if stat in g.stats:
                history[g.player, g.team].append(g)
                allowed[g.opponent][g.event_id] += g.stats[stat]
        conceded = {team: mean(totals.values()) for team, totals in allowed.items()}
        ids = {(player, team): _prop_id(next_match[team].id, player, stat) for player, team in history if team in next_match}
        shared = Counter(ids.values())
        for (player, team), id in ids.items():
            event, played = next_match[team], history[player, team]
            if shared[id] > 1:  # namesakes facing each other: "O'Neal" and "O Neal" slug alike, so hash the exact name
                id = _prop_id(event.id, f"{player}\n{team}", stat)
            recent_enough = now - played[-1].played_at <= timedelta(days=ACTIVE_DAYS)
            # a trade leaves no overlap: every game elsewhere is after the last one here
            moved = any(first > played[-1].played_at for first in debut[player].values())
            absent = out.get(site_date(event.starts_at).isoformat(), set())
            if not recent_enough or moved or nba.plain_name(player) in absent:
                continue
            squad = list(squads[team].values())[-config.HISTORY_GAMES:]
            prop = _prop(id, event, player, team, stat, played, conceded, squad, absent, published.get(id))
            if prop:
                props.append(prop)
    return props


def _prop(
    id: str,
    event: Event,
    player: str,
    team: str,
    stat: str,
    played: list[PlayerGame],
    conceded: dict[str, float],
    squad: list[dict[str, PlayerGame]],
    absent: set[str],
    was: Prop | None,
) -> Prop | None:
    values = [g.stats[stat] for g in played]
    season_mean = mean(values)
    line = was.line if was else default_line(season_mean)
    minutes = [g.minutes for g in played if g.minutes is not None]
    last5 = [g.minutes for g in played[-5:] if g.minutes is not None]
    regular = last5 and mean(last5) >= config.PROP_MIN_MINUTES and line >= config.PROP_MIN_LINE[stat]
    if not last5 or (was is None and not regular):
        return None

    home = team == event.home
    opponent = event.away if home else event.home
    league_mean = mean(conceded.values())
    opp_factor = conceded[opponent] / league_mean if opponent in conceded and league_mean else 1.0
    inputs = nba.inputs(stat, played, season_mean, mean(last5) / (mean(minutes) or 1), opp_factor, home)
    if inputs is None:
        return None
    freed, gone = 0.0, []
    if absent:
        by_id = {next(iter(game.values())).event_id: game for game in squad}
        freed, gone = nba.absence_inputs(player, season_mean, played, nba.rotation(squad, stat), by_id, absent)
    projection = nba.project(stat, inputs, freed)
    dist = make_dist(stat, projection)
    a, b = config.PROP_CALIBRATION[stat]

    reasons = []
    if gone:
        names = ", ".join(gone[:2]) + (f" +{len(gone) - 2}" if len(gone) > 2 else "")
        params = {"players": names, "shift": round(nba.shift(stat, freed), 1)}
        reasons.append(Reason(code="teammates_out", params=params))
    last10 = values[-config.LAST_GAMES:]
    reasons.append(Reason(code="recent_avg", params={"avg": round(mean(last10), 1)}))
    if opponent in conceded:
        rank = 1 + sum(v < conceded[opponent] for v in conceded.values())  # 1 = allows fewest
        reasons.append(Reason(code="opp_defense", params={"opp": opponent, "rank": rank}))
    reasons.append(Reason(code="minutes", params={"avg": round(mean(last5), 1)}))

    return Prop(
        id=id,
        sport=event.sport,
        event_id=event.id,
        starts_at=event.starts_at,
        player=player,
        team=team,
        opponent=opponent,
        stat=stat,
        projection=projection,
        line=line,
        # never "under": on past games those won 59% where we said 69%, as a slump rarely lasts
        side="over",
        p_side=calibrate(p_over(dist, line), a, b),
        dist=dist,
        cal=Calibration(a=a, b=b),
        last10=last10,
        sample=len(values),
        reasons=reasons[: config.MAX_REASONS],
        best=True,
    )
