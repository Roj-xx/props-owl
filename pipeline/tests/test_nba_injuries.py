from datetime import datetime, timezone

import httpx
import pytest

from propsowl.sources import nba_injuries
from propsowl.sources.types import Event, SourceError

HEADER = "report_datetime,game_date,team,report_player_name,current_status\n"
# 00:10 UTC on the 15th is the evening of the 14th in the US and the morning of the 15th in Manila
GAME = Event("nba-1", "nba", "NBA", datetime(2026, 12, 15, 0, 10, tzinfo=timezone.utc),
             "Los Angeles Clippers", "Boston Celtics", None)


def client(body, status=200):
    return httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(status, text=body)))


def test_each_teams_latest_report_counts():
    rows = [
        '2026-12-13T17:00:00,2026-12-14,Boston Celtics,"Brown, Jaylen",Out',
        '2026-12-14T00:00:00,2026-12-14,Boston Celtics,"Brown, Jaylen",Available',
        '2026-12-14T00:00:00,2026-12-14,Boston Celtics,"Payton II, Gary",Doubtful',
        '2026-12-14T00:00:00,2026-12-14,Boston Celtics,"White, Derrick",Questionable',
        '2026-12-13T23:00:00,2026-12-14,LA Clippers,"Leonard, Kawhi",Out',
        '2026-12-14T00:00:00,2026-12-14,Miami Heat,"Adebayo, Bam",Out',
        '2026-12-14T00:00:00,2026-12-10,Boston Celtics,"Old, Game",Out',
    ]
    out = nba_injuries.fetch_out(client(HEADER + "\n".join(rows)), [GAME])
    assert out == {"2026-12-15": ["Gary Payton II", "Kawhi Leonard"]}


def test_no_games_means_no_download_and_a_wrong_file_is_an_error():
    assert nba_injuries.fetch_out(client("", 500), []) == {}
    for body, status in (("nope,columns\n", 200), ("", 404), (HEADER + "when,2026-12-14,Boston Celtics,x,Out", 200)):
        with pytest.raises(SourceError):
            nba_injuries.fetch_out(client(body, status), [GAME])
