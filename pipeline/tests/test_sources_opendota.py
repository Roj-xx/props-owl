import json
import re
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


def mock_api(pages=None, leagues=None, match=None):
    respx.get(url__startswith=f"{API}/proMatches").mock(
        side_effect=[httpx.Response(200, json=p) for p in pages or [load("pro_matches")]]
    )
    respx.get(f"{API}/leagues").respond(json=leagues or load("leagues"))
    return respx.get(url__regex=re.escape(API) + r"/matches/\d+").respond(json=match or load("match"))


def fetch(since=SINCE):
    with httpx.Client() as client:
        return opendota.fetch_recent(client, since)


@respx.mock
def test_one_result_per_tier1_series_scored_in_maps():
    matches = mock_api()
    events, results, _ = fetch()

    # EPL Masters is not tier 1, and series that started before `since` are left out
    assert [e.id for e in events] == ["dota2-1178347", "dota2-1178480", "dota2-1178562"]
    assert [r.event_id for r in results] == [e.id for e in events]
    event, result = events[-1], results[-1]
    assert (event.sport, event.league, event.best_of) == ("dota2", "DreamLeague Season 30", 3)
    assert (event.home, event.away) == ("DO KONCA", "1win")
    assert event.starts_at == result.played_at == datetime(2026, 12, 12, 18, 17, tzinfo=timezone.utc)
    assert (result.home_score, result.away_score, result.status) == (0, 2, "final")
    # sides swap between maps: a 2-1 series is counted by team, not by radiant/dire
    assert (results[0].home, results[0].away, results[0].home_score, results[0].away_score) == (
        "Team Spirit", "1win", 1, 2
    )
    # box scores come from map 1 of each series
    assert [c.request.url.path.rsplit("/", 1)[1] for c in matches.calls] == [
        "9137319567", "9137971943", "9138528739"
    ]


@respx.mock
def test_player_kills_on_map_one():
    mock_api()
    _, _, games = fetch()
    series = [g for g in games if g.event_id == "dota2-1178562"]
    assert len(series) == 10
    first = series[0]
    assert (first.player, first.team, first.opponent, first.home) == ("Kiritych~", "DO KONCA", "1win", True)
    assert first.stats == {"kills": 13} and first.minutes is None
    assert first.played_at == datetime(2026, 12, 12, 18, 17, tzinfo=timezone.utc)
    assert (series[-1].team, series[-1].home) == ("1win", False)


@respx.mock
def test_non_latin_names_survive_and_unnamed_players_are_left_out():
    match = load("match")
    match["players"][0]["name"] = "emptiness死"
    match["players"][1]["name"] = None
    match["players"][2]["kills"] = 0  # appeared without a kill: still a row
    rows = load("pro_matches")
    for row in rows:
        if row["series_id"] == 1178562:
            row["radiant_name"] = "护鼠宝"
    mock_api(pages=[rows], match=match)
    events, results, games = fetch()
    assert events[-1].home == results[-1].home == "护鼠宝"
    series = [g for g in games if g.event_id == "dota2-1178562"]
    assert len(series) == 9 and series[0].player == "emptiness死"
    assert series[1].stats == {"kills": 0}


@respx.mock
def test_unfinished_series_is_not_a_result():
    rows = load("pro_matches")
    rows.remove(next(m for m in rows if m["series_id"] == 1178562))  # Bo3 now 1-0
    mock_api(pages=[rows])
    _, results, _ = fetch()
    assert "dota2-1178562" not in [r.event_id for r in results]


@respx.mock
def test_match_without_a_series_uses_the_match_id():
    rows = load("pro_matches")
    bo1 = [{**rows[1], "match_id": n, "series_id": 0, "series_type": 0, "leagueid": 20635,
            "start_time": rows[1]["start_time"] + i} for i, n in enumerate((111, 222))]
    mock_api(pages=[bo1 + rows])
    events, _, _ = fetch()
    assert {"dota2-111", "dota2-222"} <= {e.id for e in events}
    assert next(e for e in events if e.id == "dota2-111").best_of == 1


@respx.mock
def test_pages_back_until_the_window_is_covered():
    rows = load("pro_matches")
    older = {**rows[-1], "match_id": 1, "series_id": 1, "start_time": rows[-1]["start_time"] - 30 * 86400}
    mock_api(pages=[rows[:25], rows[25:], [older]])
    events, _, _ = fetch(since=date(2026, 12, 1))
    assert len(events) == 8
    second = respx.calls[2].request.url  # leagues, page 1, page 2
    assert second.params["less_than_match_id"] == str(min(m["match_id"] for m in rows[:25]))


@respx.mock
@pytest.mark.parametrize("broken", [{"pages": [[{"match_id": 1}]]}, {"match": {"players": []}}])
def test_unreadable_bodies_raise(broken):
    mock_api(**broken)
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
    events, _, _ = fetch()
    assert [e.id for e in events] == ["dota2-1178347", "dota2-1178480"]
