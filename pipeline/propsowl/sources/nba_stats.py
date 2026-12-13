"""NBA results from BALLDONTLIE (free plan: games only, 5 calls a minute).

Box scores are a paid endpoint and stats.nba.com / cdn.nba.com refuse us, so there are no player rows
and no NBA props.
"""

from datetime import date, datetime, timedelta, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.teams import NBA
from propsowl.sources.types import PlayerGame, SourceError, TeamResult

API = "https://api.balldontlie.io/v1/games"
MAX_PAGES = 20  # 100 games a page: more than a whole season


def _tipoff(game: dict) -> datetime:
    if game["datetime"]:
        return datetime.fromisoformat(game["datetime"])
    # US date only: 23:00 UTC is within 6 h of any tip-off that day, inside the 12 h match window
    return datetime.fromisoformat(game["date"]).replace(hour=23, tzinfo=timezone.utc)


@readable("BALLDONTLIE")
def fetch_recent(client: httpx.Client, api_key: str, since: date) -> tuple[list[TeamResult], list[PlayerGame]]:
    # start_date is the US calendar date: a day earlier so no late game is missed
    params = {"start_date": (since - timedelta(days=1)).isoformat(),
              "end_date": (date.today() + timedelta(days=1)).isoformat(), "per_page": 100}
    results = []
    for _ in range(MAX_PAGES):
        body = get(client, API, params=params, headers={"Authorization": api_key}).json()
        for g in body["data"]:
            status = "postponed" if g["postponed"] else "final" if g["status_state"] == "final" else None
            if status is None:
                continue  # not played yet
            home, away = (g[s]["full_name"] for s in ("home_team", "visitor_team"))
            score = (g["home_team_score"], g["visitor_team_score"]) if status == "final" else (None, None)
            results.append(TeamResult(
                f"nba-{g['id']}", "nba", "NBA", _tipoff(g),
                NBA.get(home, home), NBA.get(away, away), *score, status,
            ))
        cursor = body["meta"].get("next_cursor")
        if not cursor:
            return results, []
        params["cursor"] = cursor
    raise SourceError("BALLDONTLIE: more pages than expected")
