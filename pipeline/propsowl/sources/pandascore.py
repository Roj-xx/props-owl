"""MLBB schedule and results from PandaScore (free plan: fixtures and results, no player stats).

One result per series, scored in maps won. It has no odds.
"""

from datetime import date, datetime, time, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.types import Event, SourceError, TeamResult

API = "https://api.pandascore.co/mlbb/matches"
MAX_PAGES = 50


@readable("PandaScore")
def fetch_mlbb(client: httpx.Client, token: str, since: date) -> tuple[list[Event], list[TeamResult]]:
    def page(path, **params):
        return get(client, f"{API}/{path}", params={"per_page": 100, **params},
                   headers={"Authorization": f"Bearer {token}"}).json()

    events = []
    for m in page("upcoming"):
        match = _match(m)
        if match and m["status"] == "not_started":
            event_id, league, at, home, away = match
            best_of = m["number_of_games"] if m["match_type"] == "best_of" else None
            events.append(Event(event_id, "mlbb", league, at, home[1], away[1], best_of))

    results, floor = [], datetime.combine(since, time(), timezone.utc)
    for number in range(1, MAX_PAGES + 1):
        rows = page("past", sort="-begin_at", page=number)
        recent = [(m, match) for m in rows if (match := _match(m)) and match[2] >= floor]
        for m, (event_id, league, at, home, away) in recent:
            # a forfeit is not a played series: void, like a cancellation
            status = "cancelled" if m["forfeit"] or m["status"] == "canceled" else {
                "finished": "final", "postponed": "postponed"}.get(m["status"])
            if status is None:
                continue
            maps = {r["team_id"]: r["score"] for r in m["results"]}
            score = (maps[home[0]], maps[away[0]]) if status == "final" else (None, None)
            results.append(TeamResult(event_id, "mlbb", league, at, home[1], away[1], *score, status))
        if len(rows) < 100 or not recent:
            return events, results
    raise SourceError("PandaScore: more pages than expected")


def _match(m: dict):
    """(event id, league, start, (team id, name) x 2), or None while a side or the time is unknown."""
    at = m["begin_at"] or m["scheduled_at"]
    teams = [(o["opponent"]["id"], o["opponent"]["name"].strip()) for o in m["opponents"]]
    if not at or len(teams) != 2:
        return None
    return f"mlbb-{m['id']}", m["league"]["name"], datetime.fromisoformat(at), *teams
