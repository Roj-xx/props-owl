"""NBA results from BALLDONTLIE, player box scores from SportsDataverse (CC BY 4.0, no key).

BALLDONTLIE's free plan has games only (5 calls a minute); stats.nba.com and cdn.nba.com refuse us.
The box scores are one CSV per season, refreshed about daily. Its rows are attached to BALLDONTLIE's
games by the two teams and the tip-off time, so ids and start times are the schedule's. The file is
read in memory and never stored.

fetch_recent returns (results, games, resume_from), like football_stats: resume_from is the date of the
oldest final whose box score has not arrived, so the next run asks again.
"""

import csv
import io
import re
import sys
from datetime import date, datetime, timedelta, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.teams import NBA
from propsowl.sources.types import PlayerGame, SourceError, TeamResult

API = "https://api.balldontlie.io/v1/games"
BOX = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
       "espn_nba_player_boxscores/player_box_{season}.csv")
STATS = {"points": "points", "rebounds": "rebounds", "assists": "assists",
         "threes": "three_point_field_goals_made"}  # ours: the file's
COLUMNS = {"game_date", "game_date_time", "athlete_display_name", "team_display_name",
           "opponent_team_display_name", "minutes", "did_not_play", *STATS.values()}
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
MATCH = timedelta(hours=12)
MAX_PAGES = 20  # 100 games a page: more than a whole season


def _tipoff(game: dict) -> datetime:
    if game["datetime"]:
        return datetime.fromisoformat(game["datetime"])
    # US date only: 23:00 UTC is within 6 h of any tip-off that day, inside the 12 h match window
    return datetime.fromisoformat(game["date"]).replace(hour=23, tzinfo=timezone.utc)


@readable("BALLDONTLIE")
def _results(client: httpx.Client, api_key: str, since: date) -> list[TeamResult]:
    # start_date is the US calendar date: a day earlier so no late game is missed
    params = {"start_date": (since - timedelta(days=1)).isoformat(),
              "end_date": (datetime.now(timezone.utc).date() + timedelta(days=1)).isoformat(), "per_page": 100}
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
                f"nba-{g['id']}", "nba", "NBA", _tipoff(g), NBA.get(home, home), NBA.get(away, away),
                *score, status,
            ))
        cursor = body["meta"].get("next_cursor")
        if not cursor:
            return results
        params["cursor"] = cursor
    raise SourceError("BALLDONTLIE: more pages than expected")


@readable("SportsDataverse")
def _box_scores(client: httpx.Client, finals: list[TeamResult]) -> tuple[list[PlayerGame], date | None]:
    """Rows of the given games, and the first date in the file.

    The file is untrusted: a bad row is skipped (that player's props then void, as if he had not played).
    """
    newest = max(r.played_at for r in finals)
    season = newest.year + (newest.month >= 9)  # a season is named by the year it ends in
    text = get(client, BOX.format(season=season), follow_redirects=True).text
    by_teams = {}
    for r in finals:
        by_teams.setdefault(frozenset((r.home, r.away)), []).append(r)
    reader = csv.DictReader(io.StringIO(text))
    if not COLUMNS <= set(reader.fieldnames or ()):
        raise SourceError("SportsDataverse: not the expected file")
    games, dates, bad = [], [], 0
    for row in reader:
        dates.append(row["game_date"] or "")
        team, other = (NBA.get(row[c], row[c]) for c in ("team_display_name", "opponent_team_display_name"))
        candidates = by_teams.get(frozenset((team, other)))
        if not candidates:
            continue
        try:
            game = _player_game(row, team, other, candidates)
        except (TypeError, ValueError):  # a bad date or number; pydantic's error is a ValueError
            bad += 1
            continue
        if game:
            games.append(game)
    if bad:
        if not games:
            raise SourceError(f"SportsDataverse: all {bad} matching rows are bad")
        print(f"nba: stats: SportsDataverse: skipped {bad} bad row(s)", file=sys.stderr)
    first = min((d for d in dates if ISO_DATE.fullmatch(d)), default=None)
    return games, first and date.fromisoformat(first)


def _player_game(row: dict, team: str, other: str, candidates: list[TeamResult]) -> PlayerGame | None:
    tip = datetime.fromisoformat(row["game_date_time"])
    result = next((r for r in candidates if abs(r.played_at - tip) <= MATCH), None)
    if result is None:
        return None
    played = row["did_not_play"] != "true"
    return PlayerGame(
        row["athlete_display_name"], team, other, result.event_id, result.played_at, team == result.home,
        # 0 voids his props; a few seconds on court is not "did not play"
        (float(row["minutes"] or 0) or None) if played else 0,
        {ours: float(row[theirs]) for ours, theirs in STATS.items()} if played else {},
    )


def fetch_recent(
    client: httpx.Client, api_key: str, since: date, have: set[str] = frozenset()
) -> tuple[list[TeamResult], list[PlayerGame], date | None]:
    results = _results(client, api_key, since)
    wanted = [r for r in results if r.status == "final" and r.event_id not in have]
    if not wanted:
        return results, [], None
    try:
        games, first = _box_scores(client, wanted)
    except SourceError as e:  # the results still count; run.py shows the gap if it lasts
        print(f"nba: stats: {e}", file=sys.stderr)
        games, first = [], None
    boxed = {g.event_id for g in games}
    # games before the file's first one (preseason) will never be in it
    missing = [r.played_at for r in wanted if r.event_id not in boxed and (first is None or r.played_at.date() >= first)]
    return results, games, min(missing, default=None) and min(missing).date()
