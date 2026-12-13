"""Who is listed Out or Doubtful for upcoming NBA games, from SportsDataverse (CC BY 4.0, no key).

The file is the NBA's injury report, every published version, refreshed about daily: when checked it
reached only midnight US Eastern before game day, so late scratches are missing. It is 16-64 MB,
read in memory and never stored.
"""

import csv
import io
from datetime import datetime, timedelta, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.teams import NBA
from propsowl.sources.types import Event, SourceError

FILE = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
        "nba_stats_injury_report/injury_report_{season}.csv")
COLUMNS = {"report_datetime", "game_date", "team", "report_player_name", "current_status"}
OUT = {"Out", "Doubtful"}
# tip-offs run from noon to late evening US Eastern, so -5 h gives the US date with or without summer time
US_DATE = timezone(timedelta(hours=-5))
PHT = timezone(timedelta(hours=8))  # the date the site shows


@readable("SportsDataverse injuries")
def fetch_out(client: httpx.Client, events: list[Event]) -> dict[str, list[str]]:
    """Site date -> players listed for that day's games, from each team's latest report."""
    if not events:
        return {}
    games = {}  # (US date, team) -> site date
    for e in events:
        for team in (e.home, e.away):
            games[e.starts_at.astimezone(US_DATE).date().isoformat(), team] = e.starts_at.astimezone(PHT).date().isoformat()
    newest = max(e.starts_at for e in events)
    season = newest.year + (newest.month >= 9)
    reader = csv.DictReader(io.StringIO(get(client, FILE.format(season=season), follow_redirects=True).text))
    if not COLUMNS <= set(reader.fieldnames or ()):
        raise SourceError("SportsDataverse injuries: not the expected file")
    latest = {}  # (US date, team) -> (report time, names)
    for row in reader:
        key = row["game_date"], NBA.get(row["team"], row["team"])
        if key not in games:
            continue
        when = datetime.fromisoformat(row["report_datetime"])
        if key not in latest or when > latest[key][0]:
            latest[key] = when, set()
        if when == latest[key][0] and row["current_status"] in OUT:
            last, _, first = row["report_player_name"].partition(",")
            latest[key][1].add(f"{first.strip()} {last.strip()}".strip())
    out = {}
    for key, (_, names) in latest.items():
        if names:
            out.setdefault(games[key], set()).update(names)
    return {day: sorted(names) for day, names in sorted(out.items())}
