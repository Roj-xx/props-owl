"""EPL and UCL results and player goals from API-Football.

The free plan only serves seasons 2022-2024, so for the current season this raises SourceError
(and costs one request). It works unchanged on a plan that has the season.

fetch_recent returns (results, games, resume_from): the whole window's results, box scores oldest
fixture first, and the date of the oldest fixture still without one (None when nothing was left out).
"""

from datetime import date, datetime, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.teams import FOOTBALL
from propsowl.sources.types import PlanLimit, PlayerGame, SourceError, TeamResult

API = "https://v3.football.api-sports.io"
LEAGUES = (39, 2)  # Premier League, Champions League
STATUS = {"FT": "final", "AET": "final", "PEN": "final", "PST": "postponed",
          "CANC": "cancelled", "ABD": "cancelled", "AWD": "cancelled", "WO": "cancelled"}


@readable("API-Football")
def fetch_recent(
    client: httpx.Client, api_key: str, since: date, max_requests: int = 25, have: set[str] = frozenset()
) -> tuple[list[TeamResult], list[PlayerGame], date | None]:
    used, left = 0, None

    def call(path, **params):
        nonlocal used, left
        response = get(client, f"{API}/{path}", params=params, headers={"x-apisports-key": api_key})
        body = response.json()
        if body["errors"]:  # a refused query is a 200
            if "plan" in body["errors"]:  # the free plan does not serve this season
                raise PlanLimit(f"API-Football: {body['errors']}")
            raise SourceError(f"API-Football: {body['errors']}")
        used += 1
        left = response.headers.get("x-ratelimit-requests-remaining")
        return body["response"]

    today = datetime.now(timezone.utc).date()
    window = {"season": since.year - (since.month < 7), "from": since.isoformat(), "to": today.isoformat()}
    results, fixtures = [], {}
    for league in LEAGUES:
        for row in call("fixtures", league=league, **window):
            status = STATUS.get(row["fixture"]["status"]["short"])
            if status is None:
                continue
            result = _result(row, status)
            results.append(result)
            if status == "final":
                fixtures[row["fixture"]["id"]] = result

    games, left_out = [], []
    for fixture_id, result in sorted(fixtures.items(), key=lambda f: (f[1].played_at, f[0])):
        if result.event_id in have:
            continue
        rows = []
        if used < max_requests and left != "0":
            rows = _box_score(call("fixtures/players", fixture=fixture_id), result)
        if rows:
            games += rows
        else:
            left_out.append(result.played_at.date())
    return results, games, min(left_out, default=None)


def _result(row: dict, status: str) -> TeamResult:
    home, away = (row["teams"][s]["name"] for s in ("home", "away"))
    # 90 minutes, which is what winner and totals bets settle on (not extra time or penalties)
    score = row["score"]["fulltime"] if status == "final" else {"home": None, "away": None}
    return TeamResult(
        f"football-{row['fixture']['id']}", "football", row["league"]["name"],
        datetime.fromisoformat(row["fixture"]["date"]), FOOTBALL.get(home, home), FOOTBALL.get(away, away),
        score["home"], score["away"], status,
    )


def _box_score(teams: list[dict], result: TeamResult) -> list[PlayerGame]:
    """Everyone who played. Empty unless both teams are in: it is not fetched again."""
    games = {}
    for side in teams:
        name = FOOTBALL.get(side["team"]["name"], side["team"]["name"])
        home = name == result.home
        for player in side["players"]:
            stats = player["statistics"][0]
            if not stats["games"]["minutes"]:
                continue  # stayed on the bench
            games.setdefault(name, []).append(PlayerGame(
                player["player"]["name"], name, result.away if home else result.home, result.event_id,
                result.played_at, home, stats["games"]["minutes"],
                {"anytime_goal": stats["goals"]["total"] or 0},
            ))
    return [g for rows in games.values() for g in rows] if set(games) == {result.home, result.away} else []
