import json
from datetime import date, datetime, timezone
from pathlib import Path

import httpx
import pytest
import respx

from propsowl.sources import opendota
from propsowl.sources.types import SourceError

FIXTURES = Path(__file__).parent / "fixtures" / "opendota"
API = "https://api.opendota.com/api"
SINCE = date(2026, 12, 12)


def load(name):
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


def mock_api(pages=None):
    respx.get(url__startswith=f"{API}/proMatches").mock(
        side_effect=[httpx.Response(200, json=p) for p in pages or [load("pro_matches")]]
    )
    respx.get(f"{API}/leagues").respond(json=load("leagues"))


def fetch(since=SINCE):
    with httpx.Client() as client:
        return opendota.fetch_recent(client, since)


@respx.mock
def test_one_result_per_tier1_series_scored_in_maps():
    mock_api()
    results = fetch()

    # EPL Masters is not tier 1, and series that started before `since` are left out
    assert [r.event_id for r in results] == ["dota2-1178347", "dota2-1178480", "dota2-1178562"]
    result = results[-1]
    assert (result.sport, result.league) == ("dota2", "DreamLeague Season 30")
    assert (result.home, result.away) == ("DO KONCA", "1win")
    assert result.played_at == datetime(2026, 12, 12, 18, 17, tzinfo=timezone.utc)
    assert (result.home_score, result.away_score, result.status) == (0, 2, "final")
    # sides swap between maps: a 2-1 series is counted by team, not by radiant/dire
    assert (results[0].home, results[0].away, results[0].home_score, results[0].away_score) == (
        "Team Spirit", "1win", 1, 2
    )


@respx.mock
def test_non_latin_names_survive():
    rows = load("pro_matches")
    for row in rows:
        if row["series_id"] == 1178562:
            row["radiant_name"] = "护鼠宝"
    mock_api(pages=[rows])
    assert fetch()[-1].home == "护鼠宝"


@respx.mock
def test_unfinished_series_is_not_a_result():
    rows = load("pro_matches")
    rows.remove(next(m for m in rows if m["series_id"] == 1178562))  # Bo3 now 1-0
    mock_api(pages=[rows])
    assert "dota2-1178562" not in [r.event_id for r in fetch()]


@respx.mock
def test_match_without_a_series_uses_the_match_id():
    rows = load("pro_matches")
    bo1 = [{**rows[1], "match_id": n, "series_id": 0, "series_type": 0, "leagueid": 20635,
            "start_time": rows[1]["start_time"] + i} for i, n in enumerate((111, 222))]
    mock_api(pages=[bo1 + rows])
    assert {"dota2-111", "dota2-222"} <= {r.event_id for r in fetch()}


@respx.mock
def test_pages_back_until_the_window_is_covered():
    rows = load("pro_matches")
    older = {**rows[-1], "match_id": 1, "series_id": 1, "start_time": rows[-1]["start_time"] - 30 * 86400}
    mock_api(pages=[rows[:25], rows[25:], [older]])
    assert len(fetch(since=date(2026, 12, 1))) == 8
    second = respx.calls[2].request.url  # leagues, page 1, page 2
    assert second.params["less_than_match_id"] == str(min(m["match_id"] for m in rows[:25]))


@respx.mock
def test_an_unreadable_body_raises():
    mock_api(pages=[[{"match_id": 1}]])
    with pytest.raises(SourceError):
        fetch()


@respx.mock
def test_http_failure_raises():
    respx.get(url__startswith=API).respond(500)
    with pytest.raises(SourceError):
        fetch()


@respx.mock
def test_empty_page_before_the_cutoff_raises():
    rows = load("pro_matches")
    mock_api(pages=[rows, []])
    with pytest.raises(SourceError):
        fetch(since=date(2026, 12, 1))


@respx.mock
def test_page_count_is_capped(monkeypatch):
    monkeypatch.setattr(opendota, "PAGES_PER_DAY", 0)
    mock_api(pages=[load("pro_matches")] * 3)
    with pytest.raises(SourceError):
        fetch(since=date(2026, 12, 1))


@respx.mock
@pytest.mark.parametrize("team_id", [None, "same"])
def test_series_without_two_teams_is_skipped(team_id):
    rows = load("pro_matches")
    for row in rows:
        if row["series_id"] == 1178562:
            row["dire_team_id"] = row["radiant_team_id"] if team_id == "same" else None
    mock_api(pages=[rows])
    assert [r.event_id for r in fetch()] == ["dota2-1178347", "dota2-1178480"]
