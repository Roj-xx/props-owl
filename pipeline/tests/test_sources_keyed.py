"""The keyed clients against the recorded responses (respx: no live calls, no real keys)."""

import csv
import io
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import httpx
import pytest
import respx

from propsowl.record import freeze_started, grade
from propsowl.schema import PendingFile
from propsowl.sources import football_stats, nba_stats, odds_api, oddspapi, pandascore
from propsowl.sources.teams import FOOTBALL, NBA
from propsowl.sources.types import SourceError
from test_record import prop

FIXTURES = Path(__file__).parent / "fixtures"
ODDS = "https://api.the-odds-api.com/v4/sports"
AF = "https://v3.football.api-sports.io"
PAPI = "https://api.oddspapi.io/v4"
PANDA = "https://api.pandascore.co/mlbb/matches"
BDL = "https://api.balldontlie.io/v1/games"
BOX = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download/espn_nba_player_boxscores/"


def load(path):
    return json.loads((FIXTURES / f"{path}.json").read_text(encoding="utf-8"))


def utc(*args):
    return datetime(*args, tzinfo=timezone.utc)


@pytest.fixture
def client():
    with httpx.Client() as c:
        yield c


# --- The Odds API -----------------------------------------------------------


@respx.mock
def test_odds_events(client):
    respx.get(f"{ODDS}/basketball_nba/events").respond(json=load("odds_api/events_nba"))
    events = odds_api.fetch_events(client, "k", "basketball_nba")
    assert len(events) == 6
    first = events[0]
    assert (first.id, first.sport, first.league) == ("nba-" + load("odds_api/events_nba")[0]["id"], "nba", "NBA")
    assert (first.home, first.away) == ("Brooklyn Nets", "Boston Celtics")
    assert first.starts_at == utc(2026, 12, 13, 20, 10)


@respx.mock
def test_odds_are_one_median_quote_per_market(client):
    respx.get(f"{ODDS}/soccer_epl/odds").respond(
        json=load("odds_api/odds_epl"), headers={"x-requests-remaining": "496"})
    quotes, remaining = odds_api.fetch_odds(client, "k", "soccer_epl")
    assert remaining == 496
    by = {(q.event_id, q.market): q for q in quotes}
    assert len(by) == len(quotes) and {m for _, m in by} == {"h2h", "totals"}
    h2h = next(q for q in quotes if q.market == "h2h")
    assert set(h2h.outcomes) == {"home", "draw", "away"} and all(v > 1 for v in h2h.outcomes.values())
    totals = next(q for q in quotes if q.market == "totals")
    assert set(totals.outcomes) == {"over", "under"} and totals.line


def book(prices, point=None):
    outcomes = [{"name": n, "price": p} | ({"point": point} if point else {}) for n, p in prices.items()]
    return {"markets": [{"key": "totals" if point else "h2h", "outcomes": outcomes}]}


@respx.mock
def test_odds_take_the_usual_line_and_drop_suspended_prices(client):
    event = {"id": "e", "home_team": "A", "away_team": "B", "bookmakers": [
        book({"A": 1.8, "B": 2.0}), book({"A": 2.0, "B": 2.2}), book({"A": 1.0, "B": 9.0}),
        book({"Over": 1.9, "Under": 1.9}, 220.5), book({"Over": 2.1, "Under": 1.7}, 220.5),
        book({"Over": 1.5, "Under": 2.5}, 215.5),
    ]}
    respx.get(f"{ODDS}/basketball_nba/odds").respond(json=[event])
    quotes, remaining = odds_api.fetch_odds(client, "k", "basketball_nba")
    assert remaining is None
    h2h, totals = quotes
    assert h2h.outcomes == {"home": 1.9, "away": 2.1}  # the book with a price of 1 is left out whole
    assert (totals.line, totals.outcomes) == (220.5, {"over": 2.0, "under": 1.8})


@respx.mock
@pytest.mark.parametrize("answer", [dict(status_code=500), dict(json={"message": "no"}), dict(text="<html>")])
def test_odds_errors_are_source_errors(client, answer):
    respx.get(f"{ODDS}/soccer_epl/odds").respond(**answer)
    respx.get(f"{ODDS}/soccer_epl/events").respond(**answer)
    with pytest.raises(SourceError):
        odds_api.fetch_odds(client, "secret", "soccer_epl")
    with pytest.raises(SourceError) as e:
        odds_api.fetch_events(client, "secret", "soccer_epl")
    assert "secret" not in str(e.value)


# --- BALLDONTLIE ------------------------------------------------------------


@respx.mock
def test_nba_results(client):
    body = load("nba_stats/balldontlie_games")
    postponed = {**body["data"][0], "id": 1, "postponed": True, "status_state": "scheduled"}
    route = respx.get(BDL).mock(side_effect=[
        httpx.Response(200, json={"data": body["data"], "meta": {"next_cursor": 7}}),
        httpx.Response(200, json={"data": [postponed], "meta": {}}),
    ])
    box()
    results, games, _ = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert route.calls[1].request.url.params["cursor"] == "7"
    assert route.calls[0].request.headers["Authorization"] == "k"
    finals = [r for r in results if r.status == "final"]
    assert len(finals) == sum(g["status_state"] == "final" for g in body["data"])
    first = next(r for r in results if r.event_id == "nba-24975406")
    assert (first.home, first.away, first.home_score, first.away_score) == (
        "Houston Rockets", "Phoenix Suns", 121, 110)
    assert first.played_at == utc(2026, 12, 6, 20, 30)
    assert [r.status for r in results if r.event_id == "nba-1"] == ["postponed"]


def test_nba_names_match_the_odds_source():
    stats = {g[s]["full_name"] for g in load("nba_stats/balldontlie_games")["data"]
             for s in ("home_team", "visitor_team")}
    mapped = {NBA.get(n, n) for n in stats}
    odds = {e[k] for e in load("odds_api/events_nba") for k in ("home_team", "away_team")}
    assert odds <= mapped, odds - mapped


def box(**answer):
    text = (FIXTURES / "nba_stats/player_box.csv").read_text(encoding="utf-8")
    return respx.get(url__startswith=BOX).respond(**(answer or {"text": text}))


def bdl_fixture():
    respx.get(BDL).respond(json={"data": load("nba_stats/balldontlie_games")["data"], "meta": {}})


@respx.mock
def test_nba_box_scores_join_their_game(client):
    bdl_fixture()
    route = box()
    results, games, resume = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert route.calls[0].request.url.path.endswith("/player_box_2027.csv")
    by_id = {r.event_id: r for r in results}
    assert len({g.event_id for g in games}) == 2 and len(games) == 22
    for g in games:  # ids, start time and sides are the schedule's, though the file dates games in US time
        r = by_id[g.event_id]
        assert (g.played_at, g.team, g.opponent) == (
            r.played_at, r.home if g.home else r.away, r.away if g.home else r.home)
    ingram = next(g for g in games if g.player == "Brandon Ingram")
    assert (ingram.team, ingram.minutes) == ("Los Angeles Clippers", 35)
    assert ingram.stats == {"points": 18, "rebounds": 4, "assists": 8, "threes": 2}
    out = next(g for g in games if g.player == "Jalen Pickett")
    assert (out.minutes, out.stats) == (0, {})  # did not play: his props void, his history is untouched
    boxed = {g.event_id for g in games}
    missing = [r for r in results if r.event_id not in boxed and r.played_at.date() >= date(2026, 12, 10)]  # the slice starts then
    assert resume == min(r.played_at for r in missing).date()


@respx.mock
def test_nba_box_scores_already_stored_are_not_downloaded(client):
    bdl_fixture()
    route = box()
    have = {f"nba-{g['id']}" for g in load("nba_stats/balldontlie_games")["data"]}
    _, games, resume = nba_stats.fetch_recent(client, "k", date(2026, 12, 7), have=have)
    assert (route.call_count, games, resume) == (0, [], None)


@respx.mock
@pytest.mark.parametrize("answer", [dict(status_code=404), dict(text="<html>no</html>")])
def test_nba_results_survive_a_broken_box_score_file(client, answer, capsys):
    bdl_fixture()
    box(**answer)
    results, games, resume = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert results and games == [] and resume is not None
    assert "sportsdataverse" in capsys.readouterr().err.lower()


# --- API-Football -----------------------------------------------------------


def football(remaining="90", fixtures=None):
    body = fixtures or load("football_stats/fixtures_old")
    head = {"x-ratelimit-requests-remaining": remaining}
    respx.get(f"{AF}/fixtures", params={"league": "39"}).respond(json=body, headers=head)
    respx.get(f"{AF}/fixtures", params={"league": "2"}).respond(json={"errors": [], "response": []}, headers=head)
    return respx.get(f"{AF}/fixtures/players").respond(json=load("football_stats/players"), headers=head)


@respx.mock
def test_football_results_and_box_scores_up_to_the_cap(client):
    players = football()
    rows = sorted(load("football_stats/fixtures_old")["response"],
                  key=lambda f: (f["fixture"]["date"], f["fixture"]["id"]))
    at = [f["fixture"]["id"] for f in rows].index(1208148)
    have = {f"football-{f['fixture']['id']}" for f in rows[:at]}
    results, games, resume = football_stats.fetch_recent(
        client, "k", date(2024, 12, 1), max_requests=3, have=have)
    assert len(results) == 23 and players.call_count == 1  # two fixture lists, one box score
    first = next(r for r in results if r.event_id == "football-1208148")
    assert (first.home, first.away, first.home_score, first.away_score) == ("Manchester United", "Everton", 4, 0)
    assert (first.played_at, first.league, first.status) == (utc(2024, 12, 1, 13, 30), "Premier League", "final")
    assert {g.team for g in games} == {"Manchester United", "Everton"}
    assert all(g.minutes and set(g.stats) == {"anytime_goal"} for g in games)  # unused subs left out
    onana = next(g for g in games if g.player == "André Onana")
    assert (onana.home, onana.opponent, onana.minutes, onana.stats) == (True, "Everton", 90, {"anytime_goal": 0})
    assert resume == date(2024, 12, 1)  # more 1 December games are still without a box score


@respx.mock
def test_football_stops_when_the_day_is_used_up(client):
    players = football(remaining="0")
    results, games, resume = football_stats.fetch_recent(client, "k", date(2024, 12, 1))
    assert (players.call_count, games) == (0, []) and len(results) == 23 and resume == date(2024, 12, 1)


@respx.mock
def test_football_skips_stored_box_scores_and_maps_postponed(client):
    body = load("football_stats/fixtures_old")
    played, off = body["response"][0], json.loads(json.dumps(body["response"][1]))
    off["fixture"]["status"]["short"] = "PST"
    players = football(fixtures={**body, "response": [played, off]})
    results, games, resume = football_stats.fetch_recent(client, "k", date(2024, 12, 1), have={"football-1208148"})
    assert (players.call_count, games, resume) == (0, [], None)
    assert [(r.status, r.home_score) for r in results] == [("final", 4), ("postponed", None)]


@respx.mock
def test_football_refused_season_is_an_error(client):
    respx.get(f"{AF}/fixtures").respond(json={"errors": {"plan": "try from 2022 to 2024"}, "response": []})
    with pytest.raises(SourceError, match="try from 2022"):
        football_stats.fetch_recent(client, "secret", date(2026, 12, 1))


def test_football_names_match_the_odds_source():
    stats = {f["teams"][s]["name"] for f in load("football_stats/fixtures_old")["response"]
             for s in ("home", "away")}
    mapped = {FOOTBALL.get(n, n) for n in stats}
    odds = {e[k] for e in load("odds_api/events_epl") for k in ("home_team", "away_team")}
    promoted = {"Coventry City", "Hull City", "Leeds United", "Sunderland"}  # not in the 2024 season
    assert odds - promoted <= mapped, odds - promoted - mapped


# --- OddsPapi ---------------------------------------------------------------


@respx.mock
def test_dota_tier1_schedule_and_odds(client):
    respx.get(f"{PAPI}/fixtures").respond(json=load("oddspapi/fixtures_dota"))
    odds = respx.get(f"{PAPI}/odds-by-tournaments").respond(json=load("oddspapi/odds_dota"))
    events, quotes = oddspapi.fetch_dota(client, "k")
    assert odds.calls[0].request.url.params["tournamentIds"] == "400185"  # DreamLeague only
    [event] = events
    assert (event.id, event.sport, event.home, event.away, event.best_of) == (
        "dota2-od164001853526450", "dota2", "Team Liquid", "1win", 3)
    assert event.starts_at == utc(2026, 12, 13, 11)
    [quote] = quotes
    assert (quote.event_id, quote.market, quote.outcomes) == (event.id, "h2h", {"home": 1.568, "away": 2.48})


@respx.mock
def test_dota_spends_one_request_with_no_tier1_game(client):
    respx.get(f"{PAPI}/fixtures").respond(json=load("oddspapi/fixtures_dota")[:2])
    assert oddspapi.fetch_dota(client, "k") == ([], [])  # respx fails on an unmocked odds call


@respx.mock
def test_dota_errors(client):
    respx.get(f"{PAPI}/fixtures").respond(429, json={"error": {"code": "REQUEST_LIMIT_EXCEEDED"}})
    with pytest.raises(SourceError) as e:
        oddspapi.fetch_dota(client, "secret")
    assert "secret" not in str(e.value)


def test_dota_names_match_opendota():
    stats = {m[k] for m in load("opendota/pro_matches") for k in ("radiant_name", "dire_name")}
    odds = {f[k] for f in load("oddspapi/fixtures_dota") if f["tournamentName"] == "DreamLeague"
            for k in ("participant1Name", "participant2Name")}
    assert odds and odds <= stats


# --- PandaScore -------------------------------------------------------------


@respx.mock
def test_mlbb_schedule_and_results(client):
    respx.get(f"{PANDA}/upcoming").respond(json=load("pandascore/mlbb_upcoming"))
    respx.get(f"{PANDA}/past").respond(json=load("pandascore/mlbb_past"))
    events, results = pandascore.fetch_mlbb(client, "k", date(2026, 12, 10))
    [event] = events  # the other has one team so far
    assert (event.home, event.away, event.best_of) == ("Vigor Apex", "Team Falcons Academy", 5)
    assert event.id.startswith("mlbb-") and event.starts_at == utc(2026, 12, 13, 6, 10)
    first = results[0]
    assert (first.home, first.away, first.home_score, first.away_score) == (
        "Team Falcons Academy", "Falcon Esports", 0, 2)
    assert (first.played_at, first.status) == (utc(2026, 12, 12, 13, 45, 22), "final")
    assert min(r.played_at for r in results) >= utc(2026, 12, 10)
    assert all(not re.search(r"^\s|\s$", t) for r in results for t in (r.home, r.away))


@respx.mock
def test_mlbb_cancelled_forfeit_and_non_latin_names(client):
    match = load("pandascore/mlbb_past")[0]
    cancelled = {**match, "id": 1, "status": "canceled", "begin_at": None}
    forfeit = {**match, "id": 2, "forfeit": True}
    named = json.loads(json.dumps(match))
    named["id"], named["opponents"][0]["opponent"]["name"] = 3, "护鼠宝"
    respx.get(f"{PANDA}/upcoming").respond(json=[])
    respx.get(f"{PANDA}/past").respond(json=[cancelled, forfeit, named])
    _, results = pandascore.fetch_mlbb(client, "k", date(2026, 12, 1))
    by = {r.event_id: r for r in results}
    assert (by["mlbb-1"].status, by["mlbb-1"].home_score) == ("cancelled", None)
    assert by["mlbb-2"].status == "cancelled"  # nothing was played
    assert by["mlbb-3"].home == "护鼠宝"


@respx.mock
def test_mlbb_error(client):
    respx.get(f"{PANDA}/upcoming").respond(500)
    with pytest.raises(SourceError):
        pandascore.fetch_mlbb(client, "secret", date(2026, 12, 1))


@respx.mock
def test_nba_game_without_a_time_uses_its_date(client):
    game = {**load("nba_stats/balldontlie_games")["data"][0], "datetime": None}
    respx.get(BDL).respond(json={"data": [game], "meta": {}})
    box()
    [result], _, _ = nba_stats.fetch_recent(client, "k", date(2026, 12, 1))
    assert result.played_at == utc(2026, 12, 6, 23)


@respx.mock
def test_dota_series_length_skips_a_line_that_is_not_one(client):
    odds = load("oddspapi/odds_dota")
    markets = odds[0]["bookmakerOdds"]["pinnacle+30"]["markets"]
    first = json.loads(json.dumps(markets["163"]))
    for outcome in first["outcomes"].values():
        outcome["players"]["0"]["bookmakerOutcomeId"] = "1.5/over"
    odds[0]["bookmakerOdds"]["pinnacle+30"]["markets"] = {"1": first, **markets}
    respx.get(f"{PAPI}/fixtures").respond(json=load("oddspapi/fixtures_dota"))
    respx.get(f"{PAPI}/odds-by-tournaments").respond(json=odds)
    assert oddspapi.fetch_dota(client, "k")[0][0].best_of == 3


@respx.mock
def test_nba_props_grade_against_the_downloaded_box_score(client):
    bdl_fixture()
    box()
    results, games, _ = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    boxed = {g.event_id for g in games if g.player == "Brandon Ingram"}
    [clippers] = [r for r in results if r.event_id in boxed]
    old = next(r for r in results if r.event_id == "nba-24975406")  # 6 December: no rows in the file

    def on(result, player, stat, line):  # the odds source numbers games its own way, minutes apart
        return prop(stat, line, player=player, id=f"{player}-{stat}").model_copy(update={
            "event_id": "nba-xyz", "starts_at": result.played_at - timedelta(minutes=10),
            "team": result.home, "opponent": result.away})

    frozen = [on(clippers, "Brandon Ingram", "points", 17.5), on(clippers, "Brandon Ingram", "pra", 30.5),
              on(clippers, "Jalen Pickett", "points", 4.5), on(old, "Kevin Durant", "points", 20.5)]
    now = clippers.played_at + timedelta(days=1)
    objs, items = freeze_started(PendingFile(picks=[], props=frozen), now)
    graded = grade(items, {o.id: o for o in objs}, results, games, now)
    assert [i.result for i in graded] == ["won", "lost", "void", "pending"]


def box_csv(change):
    rows = list(csv.DictReader(io.StringIO((FIXTURES / "nba_stats/player_box.csv").read_text(encoding="utf-8"))))
    change(rows)
    out = io.StringIO()
    writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


@respx.mock
@pytest.mark.parametrize("column, value", [
    ("game_date_time", "soon"), ("game_date_time", "2026-12-10T22:30:00"),
    ("points", ""), ("rebounds", "--"), ("assists", "NaN"), ("minutes", "nan"),
])
def test_a_bad_box_score_row_is_skipped_alone(client, capsys, column, value):
    bdl_fixture()
    box(text=box_csv(lambda rows: rows[0].update({column: value})))  # row 0 is Brandon Ingram
    _, games, _ = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert len(games) == 21 and "Brandon Ingram" not in {g.player for g in games}
    assert "skipped 1 bad row" in capsys.readouterr().err


@respx.mock
def test_junk_in_a_row_that_matches_no_game_is_ignored(client, capsys):
    bdl_fixture()

    def stray(rows):
        rows.append(rows[0] | {"team_display_name": "East All-Stars", "game_date_time": "soon", "points": "--"})

    box(text=box_csv(stray))
    _, games, _ = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert len(games) == 22 and capsys.readouterr().err == ""


@respx.mock
@pytest.mark.parametrize("change", [
    lambda rows: [r.pop("rebounds") for r in rows],
    lambda rows: [r.update(game_date_time="soon") for r in rows],
])
def test_an_unreadable_box_score_file_gives_no_games(client, capsys, change):
    bdl_fixture()
    box(text=box_csv(change))
    results, games, resume = nba_stats.fetch_recent(client, "k", date(2026, 12, 7))
    assert results and games == [] and resume is not None
    assert "SportsDataverse" in capsys.readouterr().err
