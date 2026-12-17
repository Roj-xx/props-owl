"""Turn source data into the picks and props the site shows.

MarketQuote outcome keys may be "home"/"away" or the team names, plus "draw", "over", "under"; any case.
"""

import hashlib
import re
import unicodedata
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from statistics import mean

from propsowl import config
from propsowl.model import nba
from propsowl.model.confidence import confidence, is_value
from propsowl.model.elo import expected, map_prob, series_probs
from propsowl.model.odds_math import blend, devig
from propsowl.model.props import calibrate, default_line, make_dist, p_over, project
from propsowl.model.totals import football_lams, nba_total, p_btts
from propsowl.schema import Calibration, Pick, PoissonDist, Prop, Reason
from propsowl.sources.types import Event, MarketQuote, PlayerGame, TeamResult

ESPORTS = ("dota2", "mlbb")
STATS = {
    "nba": ("points", "rebounds", "assists", "threes", "pra"),
    "football": ("anytime_goal",),
    "dota2": ("kills",),
}
ACTIVE_DAYS = 30
FOOTBALL_DEFAULT_LINE = 2.5
PHT = timezone(timedelta(hours=8))  # the site's dates; the Philippines has no daylight saving
MAX_PER_SPORT_OF_DAY = 3
MAX_PROP_ID = 71  # "/tl/prop/{id}/" must fit the path check in site/functions/api/e.ts


def _upcoming(events: list[Event], now: datetime) -> list[Event]:
    end = now + timedelta(hours=config.ODDS_EVENTS_WINDOW_HOURS)
    return sorted((e for e in events if now < e.starts_at <= end), key=lambda e: e.starts_at)


# --- game picks -------------------------------------------------------------


def build_game_picks(
    events: list[Event],
    quotes: list[MarketQuote],
    ratings: dict[str, float],
    results: list[TeamResult],
    now: datetime,
) -> list[Pick]:
    latest = {(q.event_id, q.market): q for q in sorted(quotes, key=lambda q: q.fetched_at)}
    finals = sorted(
        (r for r in results
         if r.status == "final" and r.home_score is not None and r.away_score is not None),
        key=lambda r: r.played_at,
    )
    picks = []
    for event in _upcoming(events, now):
        picks += _event_picks(
            event, latest.get((event.id, "h2h")), latest.get((event.id, "totals")), ratings, finals
        )
    return picks


def _normalised(quote: MarketQuote | None, event: Event) -> MarketQuote | None:
    if quote is None:
        return None
    names = {event.home.casefold(): "home", event.away.casefold(): "away"}
    outcomes = {names.get(k.casefold(), k.casefold()): v for k, v in quote.outcomes.items()}
    return replace(quote, outcomes=outcomes)


def _games_of(team: str, sport: str, finals: list[TeamResult]) -> list[tuple[float, float]]:
    """(scored, allowed) per game, oldest first."""
    return [
        (r.home_score, r.away_score) if r.home == team else (r.away_score, r.home_score)
        for r in finals
        if r.sport == sport and team in (r.home, r.away)
    ]


def _event_picks(
    event: Event,
    h2h: MarketQuote | None,
    totals: MarketQuote | None,
    ratings: dict[str, float],
    finals: list[TeamResult],
) -> list[Pick]:
    sport = event.sport
    h2h, totals = _normalised(h2h, event), _normalised(totals, event)
    if sport in ESPORTS and (event.best_of is None or event.best_of % 2 == 0):
        return []  # a Bo2 can draw: no winner or exact score to pick
    rating = {t: ratings.get(t, config.ELO_START) for t in (event.home, event.away)}
    games = {t: _games_of(t, sport, finals) for t in (event.home, event.away)}
    sample = min(len(g) for g in games.values())
    p_home = expected(rating[event.home], rating[event.away], config.ELO_HOME_ADVANTAGE[sport])

    def pick(market, selection, our, quote=None, key=None, market_p=None, line=None, team=None, rated=None):
        implied = None if market_p is None else market_p[key]
        value = is_value(our, implied)
        reasons = []
        if value:
            edge = round((our - implied) * 100, 1)
            reasons.append(Reason(code="market_value", params={"edge_pct": edge}))
        if team:
            recent = games[team][-config.LAST_GAMES:]
            if recent:
                wins = sum(scored > allowed for scored, allowed in recent)
                params = {"team": team, "wins": wins, "n": len(recent)}
                reasons.append(Reason(code="form_last10", params=params))
            other = event.away if team == event.home else event.home
            diff = round(rating[team] - rating[other])
            if diff > 0:
                reasons.append(Reason(code="rating_edge", params={"team": team, "diff": diff}))
            if team == event.home and config.ELO_HOME_ADVANTAGE[sport]:
                reasons.append(Reason(code="home_advantage", params={"team": team}))
        return Pick(
            id=f"{sport}-{event.id}-{market}",
            sport=sport,
            league=event.league,
            event_id=event.id,
            starts_at=event.starts_at,
            home=event.home,
            away=event.away,
            best_of=event.best_of,
            market=market,
            selection=selection,
            line=line,
            our_prob=our,
            odds=None if implied is None else quote.outcomes[key],
            odds_at=None if implied is None else quote.fetched_at,
            implied_prob=implied,
            # rated below the market is never a confident pick
            confidence=rated or (
                "low" if implied is not None and our < implied else confidence(our, implied, sample)
            ),
            value=value,
            reasons=reasons[: config.MAX_REASONS],
        )

    picks = []
    keys = ("home", "draw", "away") if sport == "football" else ("home", "away")
    market_p = None
    if h2h and all(k in h2h.outcomes for k in keys):
        market_p = devig({k: h2h.outcomes[k] for k in keys})

    # No odds and a team the ratings have never seen (a name that does not match, or a new team):
    # both would start at 1500, so the "pick" would only be the home edge.
    unrated = market_p is None and not all(t in ratings for t in (event.home, event.away))
    # Winner. Football needs the market's draw price to split three ways.
    if (sport != "football" or market_p) and not unrated:
        if sport in ESPORTS:
            # Elo rates whole series, so p_home is the series chance: turn it into a map chance first
            series = series_probs(map_prob(p_home, event.best_of), event.best_of)
            model = {"home": series.pop("win")}
            model["away"] = 1 - model["home"]
        elif sport == "football":
            draw = market_p["draw"]
            model = {"home": p_home * (1 - draw), "draw": draw, "away": (1 - p_home) * (1 - draw)}
        else:
            model = {"home": p_home, "away": 1 - p_home}
        ours = {k: blend(p, market_p[k] if market_p else None) for k, p in model.items()}
        key = max(ours, key=ours.get)
        team = {"home": event.home, "away": event.away}.get(key)
        picks.append(pick("winner", team or "draw", ours[key], h2h, key, market_p, team=team))
        if sport in ESPORTS and event.best_of > 1:
            # only scores the winner pick can produce, so the two cards never disagree
            sides = {s: [int(n) for n in s.split("-")] for s in series}
            agreeing = [s for s, (h, a) in sides.items() if (h > a) == (key == "home")]
            score = max(agreeing, key=series.get)
            home_won, away_won = map(int, score.split("-"))
            winner = event.home if home_won > away_won else event.away
            # an exact score's own probability says nothing about how sure the series call is
            rated = picks[-1].confidence
            picks.append(pick("series_score", score, series[score], team=winner, rated=rated))

    if sport in ESPORTS or not sample:
        return picks

    averages = []
    for team in (event.home, event.away):
        recent = games[team][-config.LAST_GAMES:]
        averages += [mean(scored for scored, _ in recent), mean(allowed for _, allowed in recent)]

    if totals and (totals.line is None or not {"over", "under"} <= totals.outcomes.keys()):
        totals = None
    line = totals.line if totals else FOOTBALL_DEFAULT_LINE if sport == "football" else None
    if line is not None:
        if sport == "football":
            lams = football_lams(*averages)
            dist = PoissonDist(kind="poisson", lam=sum(lams))
        else:
            dist = nba_total(*averages)
        over = p_over(dist, line)
        # a whole-number line can push, which is neither over nor under
        under = 1 - p_over(dist, -(-line // 1) - 1 if dist.kind == "poisson" else line)
        model_over = over / (over + under)
        sides = devig({k: totals.outcomes[k] for k in ("over", "under")}) if totals else None
        our_over = blend(model_over, sides["over"] if sides else None)
        side = "over" if round(our_over, 9) > 0.5 else "under"
        our = our_over if side == "over" else 1 - our_over
        picks.append(pick("total", side, our, totals, side, sides, line=line))

    if sport == "football":
        yes = p_btts(*football_lams(*averages))
        picks.append(pick("btts", "yes" if yes >= 0.5 else "no", max(yes, 1 - yes)))
    return picks


# --- props ------------------------------------------------------------------


def _slug(name: str, room: int) -> str:
    """URL-safe and stable for a name. Non-ASCII or cut names get a hash, so "José" is not "Jose"."""
    plain = "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c))
    ascii_name = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    if ascii_name and name.isascii() and "\n" not in name and len(ascii_name) <= room:
        return ascii_name
    digest = hashlib.sha1(name.encode()).hexdigest()[:8]
    head = ascii_name[: max(room - 9, 0)].strip("-")
    return f"{head}-{digest}" if head else digest


def build_props(
    events: list[Event], games: list[PlayerGame], now: datetime, out: dict[str, set[str]] | None = None
) -> list[Prop]:
    """out: the site's date (YYYY-MM-DD) -> plain names (nba.plain_name) of NBA players not playing."""
    games = sorted((_with_pra(g) for g in games if g.played_at <= now), key=lambda g: g.played_at)
    # sources give no player id, so a player is (name, team)
    debut = defaultdict(dict)  # name -> team -> first game
    for g in games:
        debut[g.player].setdefault(g.team, g.played_at)

    next_match = {}  # (sport, team) -> next event
    for event in _upcoming(events, now):
        for team in (event.home, event.away):
            next_match.setdefault((event.sport, team), event)

    squads = defaultdict(dict)  # NBA team -> game -> {player: box score row}, oldest first
    for g in games:
        if "points" in g.stats or g.minutes == 0:
            squads[g.team].setdefault(g.event_id, {})[g.player] = g

    props = []
    usage = {}  # (event, player, team) -> (recent minutes, games): who matters in a match
    for sport, stats in STATS.items():
        for stat in stats:
            history = defaultdict(list)
            allowed = defaultdict(lambda: defaultdict(float))  # defence -> game -> total
            for g in games:
                if stat in g.stats:
                    history[g.player, g.team].append(g)
                    allowed[g.opponent][g.event_id] += g.stats[stat]
            conceded = {team: mean(totals.values()) for team, totals in allowed.items()}
            league_mean = mean(conceded.values()) if conceded else 0
            for (player, team), played in history.items():
                event = next_match.get((sport, team))
                recent_enough = now - played[-1].played_at <= timedelta(days=ACTIVE_DAYS)
                # a trade leaves no overlap: every game elsewhere is after the last one here
                moved = any(first > played[-1].played_at for first in debut[player].values())
                if not event or not recent_enough or moved:
                    continue
                absent = (out or {}).get(event.starts_at.astimezone(PHT).date().isoformat(), set())
                if sport == "nba" and nba.plain_name(player) in absent:
                    continue
                squad = list(squads[team].values())[-config.HISTORY_GAMES:] if sport == "nba" else []
                prop = _prop(event, player, team, stat, played, conceded, league_mean, squad, absent)
                if prop:
                    props.append(prop)
                    minutes = [g.minutes for g in played[-5:] if g.minutes is not None]
                    key = (event.id, player, team)
                    used = (mean(minutes) if minutes else 0, len(played))
                    usage[key] = max(used, usage.get(key, used))

    shared = Counter(p.id for p in props)
    for p in props:
        if shared[p.id] > 1:  # namesakes facing each other
            # hash the exact name and team: "O'Neal" and "O Neal" slug alike
            exact = f"{p.player}\n{p.team}"
            p.id = _prop_id(p.sport, p.event_id, exact, p.stat)
    return _most_relevant(props, usage)  # after the ids: trimming must not change one


def _most_relevant(props: list[Prop], usage: dict[tuple, tuple]) -> list[Prop]:
    """Per match: the most used players' strongest prop each, then their second, up to the cap."""
    of_player = defaultdict(list)
    for p in sorted(props, key=lambda p: (-p.p_side, p.id)):
        of_player[p.event_id, p.player, p.team].append(p)
    players = sorted(of_player, key=lambda k: (-usage[k][0], -usage[k][1], k))
    turns = sorted((turn, rank, p.id, p) for rank, k in enumerate(players) for turn, p in enumerate(of_player[k]))
    taken, kept = Counter(), set()
    for *_, p in turns:
        if taken[p.event_id] < config.MAX_PROPS_PER_EVENT:
            taken[p.event_id] += 1
            kept.add(p.id)
    return [p for p in props if p.id in kept]


def _prop_id(sport: str, event_id: str, name: str, stat: str) -> str:
    prefix = f"{sport}-{event_id}-"
    return f"{prefix}{_slug(name, MAX_PROP_ID - len(prefix) - len(stat) - 1)}-{stat}"


def _with_pra(game: PlayerGame) -> PlayerGame:
    parts = ("points", "rebounds", "assists")
    if "pra" in game.stats or not all(p in game.stats for p in parts):
        return game
    return replace(game, stats={**game.stats, "pra": sum(game.stats[p] for p in parts)})


def _prop(
    event: Event,
    player: str,
    team: str,
    stat: str,
    played: list[PlayerGame],
    conceded: dict[str, float],
    league_mean: float,
    squad: list[dict[str, PlayerGame]] = [],
    absent: set[str] = frozenset(),
) -> Prop | None:
    values = [g.stats[stat] for g in played]
    season_mean = mean(values)
    # under 0.5 a game there is no real line, only "under 0.5" for someone who rarely does it
    if season_mean <= 0 or (stat != "anytime_goal" and season_mean < 0.5):
        return None
    last10 = values[-config.LAST_GAMES:]
    home = team == event.home
    opponent = event.away if home else event.home

    minutes = [g.minutes for g in played if g.minutes is not None]
    last5 = [g.minutes for g in played[-5:] if g.minutes is not None]
    minutes_factor = mean(last5) / mean(minutes) if last5 and mean(minutes) > 0 else 1.0
    opp_factor = conceded[opponent] / league_mean if opponent in conceded and league_mean else 1.0

    inputs = nba.inputs(stat, played, season_mean, minutes_factor, opp_factor, home) if event.sport == "nba" else None
    freed, gone = 0.0, []
    if inputs and absent:
        by_id = {next(iter(game.values())).event_id: game for game in squad}
        freed, gone = nba.absence_inputs(
            player, season_mean, played, nba.rotation(squad, stat), by_id, absent)
    if inputs:
        projection = nba.project(stat, inputs, freed)
    else:
        projection = project(last10, season_mean, minutes_factor, opp_factor, home)
    dist = make_dist(stat, projection, last10)
    # default_line goes negative for a season mean under 0.5
    line = 0.5 if stat == "anytime_goal" else max(default_line(season_mean), 0.5)
    a, b = config.PROP_CALIBRATION.get(stat, (0.0, 1.0))
    raw = p_over(dist, line)
    over = calibrate(raw, a, b)
    if stat != "anytime_goal" and (over >= 0.5) != (raw >= 0.5):
        return None  # "projection 25.3, under 24.5" reads as a mistake, and it is a coin flip anyway
    # "won't score" is not a bet we show, so goals are over-only
    side = "over" if stat == "anytime_goal" or over >= 0.5 else "under"
    p_side = over if side == "over" else 1 - over

    reasons = []
    if gone:
        names = ", ".join(gone[:2]) + (f" +{len(gone) - 2}" if len(gone) > 2 else "")
        params = {"players": names, "shift": round(nba.shift(stat, freed), 1)}
        reasons.append(Reason(code="teammates_out", params=params))
    reasons.append(Reason(code="recent_avg", params={"avg": round(mean(last10), 1)}))
    if opponent in conceded:
        rank = 1 + sum(v < conceded[opponent] for v in conceded.values())  # 1 = allows fewest
        reasons.append(Reason(code="opp_defense", params={"opp": opponent, "rank": rank}))
    if last5:
        reasons.append(Reason(code="minutes", params={"avg": round(mean(last5), 1)}))

    return Prop(
        id=_prop_id(event.sport, event.id, player, stat),
        sport=event.sport,
        event_id=event.id,
        starts_at=event.starts_at,
        player=player,
        team=team,
        opponent=opponent,
        stat=stat,
        projection=projection,
        line=line,
        side=side,
        p_side=p_side,
        dist=dist,
        cal=Calibration(a=a, b=b),
        last10=last10,
        sample=len(values),
        # only goals can sit under 50%: a long shot is never a confident pick.
        # "high" needs a bookmaker to beat, and props are measured against our own line
        confidence="low" if p_side < 0.5 else _capped(confidence(p_side, None, len(values))),
        reasons=reasons[: config.MAX_REASONS],
    )


def _capped(rating: str) -> str:
    return "medium" if rating == "high" else rating


def props_of_day(props: list[Prop], n: int = config.PROPS_OF_DAY_COUNT) -> list[str]:
    ranked = sorted((p for p in props if p.confidence != "low"), key=lambda p: (-p.p_side, p.id))
    per_sport = defaultdict(int)
    chosen, spare = [], []
    for prop in ranked:
        per_sport[prop.sport] += 1
        (chosen if per_sport[prop.sport] <= MAX_PER_SPORT_OF_DAY else spare).append(prop)
    best = chosen[:n] + spare[: max(n - len(chosen), 0)]
    return [p.id for p in sorted(best, key=lambda p: (-p.p_side, p.id))]
