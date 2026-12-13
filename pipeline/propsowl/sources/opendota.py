"""Dota 2 results and map 1 kills from OpenDota (no key). It has no upcoming schedule.

A series is one result, scored in maps won; `home` is the radiant side of map 1.
"""

import re
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta, timezone

import httpx

from propsowl.sources.http import get_json
from propsowl.sources.types import Event, PlayerGame, SourceError, TeamResult

API = "https://api.opendota.com/api"
# OpenDota's tier field calls only The International "premium", so Tier 1 is picked by name.
TIER1 = re.compile(
    r"The International|DreamLeague|ESL One|PGL Wallachia|BLAST Slam|FISSURE (Playground|Universe)"
    r"|Esports World Cup|Riyadh Masters", re.I
)
NOT_TIER1 = re.compile(r"qualifier|division 2|practice", re.I)
BEST_OF = {0: 1, 1: 3, 2: 5}  # series_type; any other value is skipped, its length is unknown
PAGES_PER_DAY = 10  # 100 matches a page: a ceiling on paging, well above real pro volume


def fetch_recent(client: httpx.Client, since: date) -> tuple[list[Event], list[TeamResult], list[PlayerGame]]:
    """Finished Tier 1 series whose first map started on or after `since` (UTC)."""
    try:
        return _fetch(client, datetime.combine(since, time(), timezone.utc))
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        raise SourceError(f"OpenDota: unreadable body ({type(e).__name__}: {e})") from None


def _tier1_leagues(client: httpx.Client) -> dict[int, str]:
    return {
        x["leagueid"]: x["name"].strip()
        for x in get_json(client, f"{API}/leagues")
        if x["tier"] in ("premium", "professional")
        and TIER1.search(x["name"] or "") and not NOT_TIER1.search(x["name"])
    }


def _recent_matches(client: httpx.Client, since: datetime) -> list[dict]:
    # one extra day, so a series that straddles `since` is seen from its first map
    cutoff = (since - timedelta(days=1)).timestamp()
    matches, params = [], {}
    days = (datetime.now(timezone.utc) - since).days + 2
    for _ in range(max(days, 1) * PAGES_PER_DAY):
        page = get_json(client, f"{API}/proMatches", params=params)
        if not page:
            break
        matches += page
        if min(m["start_time"] for m in page) < cutoff:
            return matches
        params = {"less_than_match_id": min(m["match_id"] for m in page)}
    # a partial window would pass for a quiet week
    raise SourceError("OpenDota: match list ended before the window was covered")


def _fetch(client, since):
    leagues = _tier1_leagues(client)
    series = defaultdict(list)
    for m in _recent_matches(client, since):
        if m["leagueid"] in leagues and m["radiant_win"] is not None:
            series[m["series_id"] or m["match_id"]].append(m)

    events, results, games = [], [], []
    for native_id, maps in sorted(series.items(), key=lambda s: min(m["start_time"] for m in s[1])):
        maps.sort(key=lambda m: m["start_time"])
        first = maps[0]
        started = datetime.fromtimestamp(first["start_time"], timezone.utc)
        best_of = BEST_OF.get(first["series_type"])
        sides = [(first[f"{s}_team_id"], (first[f"{s}_name"] or "").strip()) for s in ("radiant", "dire")]
        (home_id, home), (away_id, away) = sides
        if started < since or best_of is None or not home or not away:
            continue
        if not home_id or not away_id or home_id == away_id:
            continue
        wins = Counter(m["radiant_team_id" if m["radiant_win"] else "dire_team_id"] for m in maps)
        if max(wins[home_id], wins[away_id]) <= best_of // 2:
            continue  # still being played
        event_id = f"dota2-{native_id}"
        league = leagues[first["leagueid"]]
        events.append(Event(event_id, "dota2", league, started, home, away, best_of))
        results.append(TeamResult(
            event_id, "dota2", league, started, home, away, wins[home_id], wins[away_id], "final"
        ))
        games += _player_games(client, first["match_id"], event_id, started, home, away)
    return events, results, games


def _player_games(client, match_id, event_id, started, home, away) -> list[PlayerGame]:
    players = get_json(client, f"{API}/matches/{match_id}")["players"]
    if not players:
        raise SourceError(f"OpenDota: match {match_id} has no players")
    return [
        PlayerGame(
            player=p["name"].strip(),
            team=home if p["isRadiant"] else away,
            opponent=away if p["isRadiant"] else home,
            event_id=event_id,
            played_at=started,
            home=p["isRadiant"],
            minutes=None,
            stats={"kills": int(p["kills"])},
        )
        for p in players
        if p["name"]  # no registered pro name: nothing to show or match on
    ]
