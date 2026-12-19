import json
import re
from datetime import date, datetime, timedelta, timezone

from pathlib import Path

import httpx
import pytest
import respx

from propsowl import config, run
from propsowl.schema import Meta, PendingFile, PicksFile, PropsFile, RecordFile
from propsowl.sources import (
    nba_injuries,
    football_stats, nba_stats, odds_api, oddspapi, opendota, pandascore,
)
from propsowl.sources.types import Event, MarketQuote, PlanLimit, PlayerGame, SourceError, TeamResult

NOW = datetime(2026, 12, 13, 14, 7, tzinfo=timezone.utc)
SOON = NOW + timedelta(hours=10)
TEAMS = {
    "nba": ("Boston Celtics", "Miami Heat"),
    "football": ("Arsenal", "Chelsea"),
    "dota2": ("Team Spirit", "护鼠宝"),
}
STATS = {"points": 24, "rebounds": 8, "assists": 6, "threes": 3}
KEYS = ("ODDS_API_KEY", "API_FOOTBALL_KEY", "PANDASCORE_TOKEN", "ODDSPAPI_KEY", "BALLDONTLIE_KEY")


def event(sport, at=SOON, n=1):
    home, away = TEAMS[sport]
    return Event(f"{sport}-{n}", sport, "League", at, home, away, 3 if sport == "dota2" else None)


def history(sport, now=NOW):
    home, away = TEAMS[sport]
    results, games = [], []
    for i in range(1, 13):
        at, event_id = now - timedelta(days=i), f"{sport}-h{i}"
        results.append(TeamResult(event_id, sport, "League", at, home, away, 2, 1, "final"))
        for team, other in ((home, away), (away, home)):
            games.append(PlayerGame(f"{team} Star", team, other, event_id, at, team == home, 30.0, STATS))
    return results, games


class Fakes:
    """Every source, answering from memory. `calls` records what was asked."""

    def __init__(self, monkeypatch):
        self.calls, self.remaining, self.events_at, self.price = [], 400, SOON, 1.8
        monkeypatch.setattr(config, "BEST_MIN_CHANCE", 0.5)  # these players are coin flips; the bar is test_picks.py's
        for name in KEYS:
            monkeypatch.setenv(name, "test-key")
        monkeypatch.setattr(odds_api, "fetch_events", self.events)
        monkeypatch.setattr(odds_api, "fetch_odds", self.odds)
        monkeypatch.setattr(nba_stats, "fetch_recent", self.nba)
        monkeypatch.setattr(football_stats, "fetch_recent", self.football)
        monkeypatch.setattr(opendota, "fetch_recent", self.dota)
        monkeypatch.setattr(oddspapi, "fetch_dota", self.dota_odds)
        monkeypatch.setattr(pandascore, "fetch_mlbb", self.mlbb)
        monkeypatch.setattr(nba_injuries, "fetch_out", lambda client, events: {})

    def sport_of(self, key):
        return "nba" if key == config.SPORT_KEY_NBA else "football"

    def events(self, client, key, sport_key):
        self.calls.append(("events", sport_key))
        if sport_key == config.SPORT_KEY_UCL:
            return []
        return [event(self.sport_of(sport_key), self.events_at)]

    def odds(self, client, key, sport_key):
        self.calls.append(("odds", sport_key))
        sport = self.sport_of(sport_key)
        outcomes = {"home": self.price, "away": 2.1}
        if sport == "football":
            outcomes |= {"draw": 3.4}
        return [MarketQuote(f"{sport}-1", "h2h", outcomes, None, NOW)], self.remaining

    def nba(self, client, key, since, have=frozenset()):
        self.calls.append(("nba", since))
        return *history("nba"), None

    def football(self, client, key, since, max_requests, have):
        self.calls.append(("football", since, max_requests))
        return *history("football"), None

    def dota(self, client, since):
        self.calls.append(("dota2", since))
        return history("dota2")[0]

    def dota_odds(self, client, key):
        return [event("dota2")], [MarketQuote("dota2-1", "h2h", {"home": 1.5, "away": 2.5}, None, NOW)]

    def mlbb(self, client, token, since):
        return [], []


@pytest.fixture
def fakes(monkeypatch):
    return Fakes(monkeypatch)


def go(data, *args, now=NOW):
    assert run.main([*args, "--data-dir", str(data), "--now", now.isoformat()]) == 0


def read(data, name, model):
    return model.model_validate_json((data / f"{name}.json").read_text(encoding="utf-8"))


def of(sport, items):
    return [i for i in items if i.sport == sport]


def seed(data, *sports):
    """As if a stats run had worked before: an odds run pays only for a sport that has results."""
    (data / "state").mkdir(parents=True, exist_ok=True)
    for sport in sports:
        (data / "state" / f"{sport}.json").write_text(json.dumps({"fetched_at": NOW.isoformat()}))


def boom(*args, **kwargs):
    raise SourceError("HTTP 500")


def test_full_football_slot_writes_valid_files(tmp_path, fakes):
    go(tmp_path, "--slot", config.CRON_FOOTBALL_ODDS)

    meta = read(tmp_path, "meta", Meta)
    assert meta.generated_at == NOW
    assert {s: m.status for s, m in meta.sports.items()} == dict.fromkeys(
        ("nba", "football", "dota2", "mlbb"), "ok")
    assert meta.sports["football"].odds_updated_at == NOW
    assert meta.sports["football"].next_odds_at == datetime(2026, 12, 14, 0, 7, tzinfo=timezone.utc)
    assert meta.sports["dota2"].next_odds_at is None
    assert (meta.odds_credits_remaining, meta.odds_credits_used_this_run) == (400, 1)
    assert ("odds", config.SPORT_KEY_UCL) not in fakes.calls  # no UCL game
    assert ("football", date(2026, 10, 14), 25) in fakes.calls

    picks = read(tmp_path, "picks", PicksFile).picks
    assert [p.id for p in picks] == ["dota2-dota2-1-winner"]  # football's draw leaves no side at half
    assert read(tmp_path, "props", PropsFile).props == []
    assert read(tmp_path, "record", RecordFile).items == []
    assert read(tmp_path, "pending", PendingFile).picks == picks
    assert not list(tmp_path.rglob("*.tmp"))


def test_the_best_few_go_out_and_are_tracked(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:nba,stats:nba,stats:dota2")
    picks, props = read(tmp_path, "picks", PicksFile).picks, read(tmp_path, "props", PropsFile).props
    assert {p.id for p in picks} == {"dota2-dota2-1-winner", "nba-nba-1-winner"}
    assert len(props) == 1 and props[0].side == "over"  # eight candidates, one match
    assert all(p.best for p in (*picks, *props))
    pending = read(tmp_path, "pending", PendingFile)
    assert ({p.id for p in pending.picks}, pending.props) == ({p.id for p in picks}, props)


def test_a_pick_that_went_out_stays_out_and_only_its_numbers_move(tmp_path, fakes, monkeypatch):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    [before], [player] = read(tmp_path, "picks", PicksFile).picks, read(tmp_path, "props", PropsFile).props
    fakes.price = 4.0  # now the other side is the favourite
    monkeypatch.setattr(config, "BEST_MIN_CHANCE", 0.99)  # and nothing clears the bar any more
    go(tmp_path, "--tasks", "odds:nba,stats:nba", now=NOW + timedelta(hours=3))
    [after] = read(tmp_path, "picks", PicksFile).picks
    assert (before.selection, after.selection, after.odds) == ("Boston Celtics", "Boston Celtics", 4.0)
    assert after.our_prob < 0.5
    assert [(p.id, p.line) for p in read(tmp_path, "props", PropsFile).props] == [(player.id, player.line)]


def test_games_that_started_still_count_towards_the_days_limit(tmp_path, fakes, monkeypatch):
    monkeypatch.setattr(config, "BEST_PICKS_A_DAY", 1)
    fakes.events_at = datetime(2026, 12, 14, 1, tzinfo=timezone.utc)  # 9 AM on the 14th in Manila
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    later = datetime(2026, 12, 14, 2, tzinfo=timezone.utc)
    monkeypatch.setattr(oddspapi, "fetch_dota", lambda c, k: (
        [event("dota2", later + timedelta(hours=h), n=h) for h in (4, 16)],  # the 14th, then the 15th
        [MarketQuote(f"dota2-{h}", "h2h", {"home": 1.5, "away": 2.5}, None, later) for h in (4, 16)]))
    go(tmp_path, "--tasks", "stats:dota2", now=later)
    assert [p.id for p in read(tmp_path, "picks", PicksFile).picks] == ["dota2-dota2-16-winner"]
    assert [i.pick_id for i in read(tmp_path, "record", RecordFile).items if i.kind == "pick"] == ["nba-nba-1-winner"]


def test_older_picks_are_still_graded_but_no_longer_shown(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    path = tmp_path / "pending.json"
    path.write_text(path.read_text(encoding="utf-8").replace('"best": true', '"best": false'), encoding="utf-8")
    fakes.events_at = NOW + timedelta(days=9)
    go(tmp_path, "--tasks", "odds:nba", now=NOW + timedelta(hours=1))
    assert read(tmp_path, "picks", PicksFile).picks == read(tmp_path, "props", PropsFile).props == []
    go(tmp_path, "--tasks", "stats:dota2", now=SOON + timedelta(hours=1))
    record = read(tmp_path, "record", RecordFile)
    assert [(i.kind, i.best) for i in record.items] == [("pick", False), ("prop", False)]


def test_a_player_who_turns_out_not_to_play_leaves_the_site_not_the_record(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    [p] = read(tmp_path, "props", PropsFile).props
    (tmp_path / "out.json").write_text(json.dumps({"2026-12-14": [p.player]}), encoding="utf-8")
    go(tmp_path, "--tasks", "stats:nba", now=NOW + timedelta(hours=1))
    assert read(tmp_path, "props", PropsFile).props == []
    assert [q.id for q in read(tmp_path, "pending", PendingFile).props] == [p.id]


FIXTURES = Path(__file__).parent / "fixtures"


def answer(name, **kwargs):
    body = json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))
    return httpx.Response(200, json=body, **kwargs)


def recorded(router):
    """Every source as the free plans answered on 2026-12-13."""
    left = {"x-requests-remaining": "496"}
    for key, short in (("basketball_nba", "nba"), ("soccer_epl", "epl"), ("soccer_uefa_champs_league", "ucl")):
        router.get(url__regex=rf".*/sports/{key}/events").mock(return_value=answer(f"odds_api/events_{short}"))
        if short != "ucl":
            router.get(url__regex=rf".*/sports/{key}/odds").mock(
                return_value=answer(f"odds_api/odds_{short}", headers=left))
    router.get(url__regex=r".*balldontlie.*").mock(return_value=httpx.Response(200, json={
        "data": json.loads((FIXTURES / "nba_stats/balldontlie_games.json").read_text(encoding="utf-8"))["data"],
        "meta": {}}))
    router.get(url__regex=r".*injury_report_2027.csv").respond(
        text="report_datetime,game_date,team,report_player_name,current_status\n")
    refused = {"errors": {"plan": "Free plans do not have access to this season, try from 2022 to 2024."},
               "response": []}
    router.get(url__regex=r".*player_box_2027.csv").respond(
        text=(FIXTURES / "nba_stats/player_box.csv").read_text(encoding="utf-8"))
    router.get(url__regex=r".*api-sports.io/fixtures.*").respond(json=refused)
    old = {"match_id": 1, "start_time": 0, "leagueid": 0, "series_id": 1, "radiant_win": True}

    def pro_matches(request):  # the second page reaches past the window
        older = "less_than_match_id" in request.url.params
        return httpx.Response(200, json=[old]) if older else answer("opendota/pro_matches")

    router.get(url__regex=r".*proMatches.*").mock(side_effect=pro_matches)
    router.get(url__regex=r".*api/leagues").mock(return_value=answer("opendota/leagues"))
    router.get(url__regex=r".*oddspapi.io/v4/fixtures.*").mock(return_value=answer("oddspapi/fixtures_dota"))
    router.get(url__regex=r".*odds-by-tournaments.*").mock(return_value=answer("oddspapi/odds_dota"))
    router.get(url__regex=r".*mlbb/matches/upcoming.*").mock(return_value=answer("pandascore/mlbb_upcoming"))
    router.get(url__regex=r".*mlbb/matches/past.*").mock(return_value=answer("pandascore/mlbb_past"))


def test_full_slots_from_recorded_fixtures(tmp_path, monkeypatch):
    for name in KEYS:
        monkeypatch.setenv(name, "test-key")
    monkeypatch.setattr(run, "make_client", httpx.Client)  # no pacing against recorded answers
    # a few recorded days: enough to read every source, not to be sure of anything
    for name, value in (("MIN_GAMES", 1), ("BEST_MIN_CHANCE", 0.5), ("BEST_PICKS_A_DAY", 9)):
        monkeypatch.setattr(config, name, value)
    now = datetime(2026, 12, 13, 5, 7, tzinfo=timezone.utc)  # before the recorded MLBB final
    with respx.mock(assert_all_called=False) as router:
        recorded(router)
        go(tmp_path, "--slot", config.CRON_FOOTBALL_ODDS, now=now)
        assert not [c for c in router.calls if re.search(r"soccer_\w+/odds", str(c.request.url))]  # not paid
        go(tmp_path, "--slot", config.CRON_NBA_ODDS, now=now + timedelta(minutes=1))

    meta = read(tmp_path, "meta", Meta)
    assert {s: m.status for s, m in meta.sports.items()} == {
        "nba": "ok", "football": "unavailable", "dota2": "ok", "mlbb": "ok"}
    assert meta.sports["football"].next_odds_at is None and meta.sports["football"].next_stats_at is None
    assert meta.odds_credits_remaining == 496
    picks = read(tmp_path, "picks", PicksFile).picks
    assert not of("football", picks)
    assert of("nba", picks) and all(p.odds for p in of("nba", picks))
    assert state_of(tmp_path, "nba")["games"]
    assert [p for p in of("dota2", picks) if p.home == "Team Liquid" and p.odds == 1.568]
    assert of("mlbb", picks)


def test_dota_odds_are_fetched_at_most_every_few_hours(tmp_path, fakes, monkeypatch):
    seen = []
    monkeypatch.setattr(oddspapi, "fetch_dota", lambda c, k: (seen.append(1), fakes.dota_odds(c, k))[1])
    for hours in (0, 3, 6, 9):
        go(tmp_path, "--tasks", "stats:dota2", now=NOW + timedelta(hours=hours))
    assert len(seen) == 2
    assert of("dota2", read(tmp_path, "picks", PicksFile).picks)  # stored odds still used
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["dota2"].odds_updated_at == NOW + timedelta(hours=9)


def test_no_paid_odds_for_a_sport_that_never_had_results(tmp_path, fakes, monkeypatch):
    monkeypatch.setattr(football_stats, "fetch_recent", boom)
    go(tmp_path, "--slot", config.CRON_FOOTBALL_ODDS)
    assert not [c for c in fakes.calls if c[0] in ("events", "odds")]
    assert read(tmp_path, "meta", Meta).sports["football"].status == "error"


def test_a_plan_limit_is_unavailable_not_an_error_and_never_pays(tmp_path, fakes, monkeypatch):
    def limited(*args, **kwargs):
        raise PlanLimit("API-Football: {'plan': 'Free plans do not have access to this season'}")

    monkeypatch.setattr(football_stats, "fetch_recent", limited)
    go(tmp_path, "--tasks", "stats:football")
    meta = read(tmp_path, "meta", Meta).sports["football"]
    assert meta.status == "unavailable" and meta.next_odds_at is None and meta.next_stats_at is None
    assert meta.stats_updated_at is None  # nothing was fetched
    go(tmp_path, "--tasks", "odds:football", now=NOW + timedelta(hours=1))  # no stats this time: still not an error
    assert not [c for c in fakes.calls if c[0] in ("events", "odds")]
    assert read(tmp_path, "meta", Meta).sports["football"].status == "unavailable"


def test_stats_run_keeps_the_stored_odds(tmp_path, fakes):
    go(tmp_path, "--slot", config.CRON_NBA_ODDS)
    before = of("nba", read(tmp_path, "picks", PicksFile).picks)
    fakes.calls.clear()
    go(tmp_path, "--slot", config.CRON_STATS, now=NOW + timedelta(hours=1))

    assert not [c for c in fakes.calls if c[0] in ("events", "odds")]
    after = of("nba", read(tmp_path, "picks", PicksFile).picks)
    assert [(p.id, p.odds, p.odds_at) for p in after] == [(p.id, p.odds, p.odds_at) for p in before]
    assert after[0].odds_at == NOW
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].odds_updated_at == NOW
    assert meta.sports["nba"].stats_updated_at == NOW + timedelta(hours=1)
    # not due in this run, so a missed odds slot still turns the banner stale
    assert meta.sports["nba"].next_odds_at == datetime(2026, 12, 13, 16, 7, tzinfo=timezone.utc)


def test_source_failure_keeps_last_good(tmp_path, fakes, monkeypatch):
    go(tmp_path, "--slot", config.CRON_NBA_ODDS)
    before = read(tmp_path, "picks", PicksFile).picks
    props_before = of("nba", read(tmp_path, "props", PropsFile).props)
    monkeypatch.setattr(nba_stats, "fetch_recent", boom)
    later = NOW + timedelta(hours=2)
    go(tmp_path, "--slot", config.CRON_NBA_ODDS, now=later)

    assert of("nba", read(tmp_path, "picks", PicksFile).picks) == of("nba", before)
    assert of("nba", read(tmp_path, "props", PropsFile).props) == props_before
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == "error"
    assert (meta.sports["nba"].stats_updated_at, meta.sports["nba"].odds_updated_at) == (NOW, NOW)
    assert meta.sports["dota2"].status == "ok"
    assert meta.sports["dota2"].stats_updated_at == later
    assert meta.generated_at == later


def test_budget_skip_keeps_old_odds(tmp_path, fakes):
    fakes.remaining = config.ODDS_BUDGET_FLOOR
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    before = read(tmp_path, "picks", PicksFile).picks
    fakes.calls.clear()
    later = NOW + timedelta(hours=2)
    go(tmp_path, "--tasks", "odds:nba,stats:nba", now=later)

    assert not [c for c in fakes.calls if c[0] == "odds"]
    after = read(tmp_path, "picks", PicksFile).picks
    assert [(p.odds, p.odds_at) for p in after] == [(p.odds, p.odds_at) for p in before]
    assert after[0].odds_at == NOW
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == "skipped_budget"
    assert meta.sports["nba"].odds_updated_at == NOW
    assert (meta.odds_credits_remaining, meta.odds_credits_used_this_run) == (config.ODDS_BUDGET_FLOOR, 0)

    go(tmp_path, "--tasks", "stats:nba", now=later + timedelta(hours=1))
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "skipped_budget"

    # credits reset monthly, and only a paid call can tell us the new balance
    fakes.events_at = datetime(2027, 1, 1, 20, tzinfo=timezone.utc)
    go(tmp_path, "--tasks", "odds:nba", now=datetime(2027, 1, 1, 13, 7, tzinfo=timezone.utc))
    assert ("odds", config.SPORT_KEY_NBA) in fakes.calls


def test_no_games_skips_paid_call(tmp_path, fakes):
    seed(tmp_path, "nba")
    fakes.events_at = NOW + timedelta(hours=37)
    go(tmp_path, "--tasks", "odds:nba")
    assert not [c for c in fakes.calls if c[0] == "odds"]
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == "skipped_no_games"
    assert meta.odds_credits_used_this_run == 0


def test_the_same_slot_twice_gives_the_same_picks(tmp_path, fakes):
    go(tmp_path, "--slot", config.CRON_NBA_ODDS)
    once = read(tmp_path, "pending", PendingFile)
    go(tmp_path, "--slot", config.CRON_NBA_ODDS)
    assert read(tmp_path, "pending", PendingFile) == once


def test_started_pick_is_frozen_and_graded(tmp_path, fakes, monkeypatch):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    after_game = SOON + timedelta(hours=3)
    final = TeamResult("nba-1", "nba", "League", SOON, *TEAMS["nba"], 110, 100, "final")
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda client, key, since, have: ([final], [], None))
    go(tmp_path, "--tasks", "stats:nba", now=after_game)

    record = read(tmp_path, "record", RecordFile)
    assert [(i.pick_id, i.result) for i in record.items if i.kind == "pick"] == [
        ("nba-nba-1-winner", "won")]
    assert read(tmp_path, "pending", PendingFile).picks == []


def test_refetch_window_is_short_and_history_is_kept(tmp_path, fakes, monkeypatch):
    go(tmp_path, "--tasks", "stats:dota2")
    monkeypatch.setattr(opendota, "fetch_recent", lambda c, since: (fakes.calls.append(since), [])[1])
    fakes.calls.clear()
    go(tmp_path, "--tasks", "stats:dota2", now=NOW + timedelta(hours=3))
    go(tmp_path, "--tasks", "stats:dota2", now=NOW + timedelta(days=30))

    assert fakes.calls == [date(2026, 12, 11), date(2027, 1, 5)]  # 2 days back, at most 7
    state = json.loads((tmp_path / "state" / "dota2.json").read_text(encoding="utf-8"))
    assert len(state["results"]) == 12 and state["games"] == []


def test_history_is_capped_per_team(tmp_path, fakes, monkeypatch):
    home, away = TEAMS["nba"]
    ats = [(f"nba-{i}", NOW - timedelta(days=i)) for i in range(1, 61)]
    results = [TeamResult(e, "nba", "L", at, home, away, 2, 1, "final") for e, at in ats]
    games = [PlayerGame(f"P{t}", t, away if t == home else home, e, at, t == home, 30.0, STATS)
             for e, at in ats for t in (home, away)]
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda c, k, s, have: (results, games, None))
    go(tmp_path, "--tasks", "stats:nba")
    state = state_of(tmp_path, "nba")
    assert (len(state["results"]), len(state["games"])) == (config.HISTORY_GAMES, 2 * config.HISTORY_GAMES)


def test_a_new_nba_season_starts_from_nothing(tmp_path, fakes, monkeypatch):
    results, games = history("nba", now=datetime(2026, 9, 5, tzinfo=timezone.utc))  # 4 September back to 24 August
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda c, k, s, have: (results, games, None))
    go(tmp_path, "--tasks", "stats:nba")
    kept = state_of(tmp_path, "nba")
    assert (len(kept["results"]), len(kept["games"])) == (4, 8)
    go(tmp_path, "--tasks", "stats:nba", now=datetime(2027, 6, 1, tzinfo=timezone.utc))  # the same season
    assert len(state_of(tmp_path, "nba")["results"]) == 4


def test_one_failing_dota_source_still_stores_the_other(tmp_path, fakes, monkeypatch):
    monkeypatch.setenv("ODDSPAPI_KEY", "")  # empty is missing
    go(tmp_path, "--tasks", "stats:dota2")
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["dota2"].status == "error"
    assert meta.sports["dota2"].stats_updated_at is None
    assert "护鼠宝" in {r["away"] for r in state_of(tmp_path, "dota2")["results"]}


def test_backfill_widens_the_window(tmp_path, fakes):
    go(tmp_path, "--backfill-elo", "365")
    assert ("nba", date(2025, 12, 13)) in fakes.calls
    assert ("dota2", date(2025, 12, 13)) in fakes.calls


def test_first_run_with_nothing_available(tmp_path, monkeypatch):
    """The real clients and no keys: every source fails, the run still publishes."""
    for name in KEYS:
        monkeypatch.delenv(name, raising=False)
    go(tmp_path, "--tasks", "odds:nba,stats:football")
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == meta.sports["football"].status == "error"
    assert meta.sports["mlbb"].status == "error"  # never ran: no data is not "ok"
    assert read(tmp_path, "picks", PicksFile).picks == []
    assert read(tmp_path, "props", PropsFile).props == []
    assert read(tmp_path, "record", RecordFile).matches_30d.picks == 0


@pytest.mark.parametrize("args", [[], ["--tasks", "stats:nba", "--now", "2026-12-13T14:07:00"]])
def test_bad_arguments(args, tmp_path):
    with pytest.raises(SystemExit):
        run.main([*args, "--data-dir", str(tmp_path)])


def test_carried_over_picks_drop_started_games(tmp_path, fakes, monkeypatch):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    monkeypatch.setattr(nba_stats, "fetch_recent", boom)
    for tasks in ("stats:dota2", "stats:nba"):  # not planned, then failing
        go(tmp_path, "--tasks", tasks, now=SOON + timedelta(minutes=1))
        assert of("nba", read(tmp_path, "picks", PicksFile).picks) == []
        assert of("nba", read(tmp_path, "props", PropsFile).props) == []


def state_of(data, sport):
    return json.loads((data / "state" / f"{sport}.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("bad", [
    lambda: TeamResult("x", "nba", "L", NOW, None, "Miami Heat", 1, 2, "final"),
    lambda: TeamResult("x", "nba", "L", datetime(2026, 12, 12), "A", "B", 1, 2, "final"),
    lambda: PlayerGame("P", "A", "B", "x", NOW, True, "34:12", {"points": 1}),
    lambda: PlayerGame("P", "A", "B", "x", NOW, True, 30, {"points": float("nan")}),
])
def test_a_bad_source_value_fails_only_that_sport(tmp_path, fakes, monkeypatch, bad):
    go(tmp_path, "--tasks", "stats:nba")
    stored = state_of(tmp_path, "nba")
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda c, k, s, have: ([bad()], [], None))
    go(tmp_path, "--tasks", "stats:nba")
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "error"
    assert state_of(tmp_path, "nba") == stored


@pytest.mark.parametrize("error", [SourceError("unreadable"), KeyError("odds")])
def test_a_failed_paid_call_still_counts(tmp_path, fakes, monkeypatch, error):
    seed(tmp_path, "nba")
    go(tmp_path, "--tasks", "odds:nba")

    def paid_then_broke(*args):
        raise error

    monkeypatch.setattr(odds_api, "fetch_odds", paid_then_broke)
    go(tmp_path, "--tasks", "odds:nba")
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == "error"
    assert (meta.odds_credits_remaining, meta.odds_credits_used_this_run) == (399, 1)


@pytest.mark.parametrize("answer", ["raises", "no header"])
def test_paid_calls_stop_while_the_balance_stays_unknown(tmp_path, fakes, monkeypatch, answer):
    seed(tmp_path, "nba")
    tried = []

    def odds(*args):
        tried.append(1)
        if answer == "raises":
            raise SourceError("unreadable")
        return [], None

    monkeypatch.setattr(odds_api, "fetch_odds", odds)
    for _ in range(3):
        go(tmp_path, "--tasks", "odds:nba")
    assert len(tried) == 2
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "skipped_budget"

    fakes.events_at = datetime(2027, 1, 1, 20, tzinfo=timezone.utc)  # a new month tries again
    go(tmp_path, "--tasks", "odds:nba", now=datetime(2027, 1, 1, 13, 7, tzinfo=timezone.utc))
    assert len(tried) == 3


def test_a_capped_football_fetch_resumes_where_it_stopped(tmp_path, fakes, monkeypatch):
    stopped = date(2026, 10, 24)
    seen = []

    def football(client, key, since, max_requests, have):
        seen.append((since, have))
        return *history("football"), stopped if len(seen) == 1 else None

    monkeypatch.setattr(football_stats, "fetch_recent", football)
    for hours in (0, 3, 6):
        go(tmp_path, "--tasks", "stats:football", now=NOW + timedelta(hours=hours))

    stored = {f"football-h{i}" for i in range(1, 13)}
    assert seen == [(date(2026, 10, 14), set()), (stopped, stored), (date(2026, 12, 11), stored)]


def test_unknown_team_names_are_warned(tmp_path, fakes, monkeypatch, capsys):
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda c, k, s, have: ([], [], None))
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    err = capsys.readouterr().err
    assert all(f"nba: no results for {team!r}" in err for team in TEAMS["nba"])

    monkeypatch.setattr(nba_stats, "fetch_recent", lambda c, k, s, have: (*history("nba"), None))
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    assert "no results for" not in capsys.readouterr().err


def test_a_stats_run_does_not_clear_an_odds_error(tmp_path, fakes, monkeypatch):
    monkeypatch.setattr(odds_api, "fetch_events", boom)
    go(tmp_path, "--tasks", "odds:nba")
    go(tmp_path, "--tasks", "stats:nba")
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "error"


def test_a_capped_backfill_does_not_crawl_the_whole_year(tmp_path, fakes, monkeypatch):
    seen = []

    def football(client, key, since, max_requests, have):
        seen.append(since)
        return *history("football"), (NOW - timedelta(days=300)).date()

    monkeypatch.setattr(football_stats, "fetch_recent", football)
    go(tmp_path, "--tasks", "stats:football", "--backfill-elo", "365")
    go(tmp_path, "--tasks", "stats:football")
    assert seen[1] == date(2026, 10, 14)  # the first-fetch window, not 300 days back


def test_each_sports_blind_calls_reset_with_its_own_month(tmp_path, fakes, monkeypatch):
    seed(tmp_path, "nba", "football")
    tried = []

    def odds(client, key, sport_key):
        tried.append(sport_key)
        raise SourceError("unreadable")

    monkeypatch.setattr(odds_api, "fetch_odds", odds)
    for _ in range(2):
        go(tmp_path, "--tasks", "odds:nba")
    new_month = datetime(2027, 1, 1, 0, 7, tzinfo=timezone.utc)
    fakes.events_at = new_month + timedelta(hours=20)
    go(tmp_path, "--tasks", "odds:football", now=new_month)  # nba is not in this run
    tried.clear()
    go(tmp_path, "--tasks", "odds:nba", now=new_month + timedelta(hours=13))
    assert tried == [config.SPORT_KEY_NBA]


@pytest.mark.parametrize("price", [0.0, 1.0, -2.0, float("inf")])
def test_a_price_that_cannot_be_devigged_is_rejected(price):
    with pytest.raises(ValueError):
        MarketQuote("nba-1", "h2h", {"home": price, "away": 2.0}, None, NOW)


def test_the_odds_charge_survives_a_later_crash(tmp_path, fakes, monkeypatch):
    seed(tmp_path, "nba")
    go(tmp_path, "--tasks", "odds:nba")
    fakes.remaining = 398

    def crash(*args):
        raise RuntimeError("bug")

    monkeypatch.setattr(run, "build_game_picks", crash)
    later = NOW + timedelta(hours=1)
    with pytest.raises(RuntimeError):
        go(tmp_path, "--tasks", "odds:nba", now=later)
    assert read(tmp_path, "meta", Meta).odds_credits_remaining == 398
    assert datetime.fromisoformat(state_of(tmp_path, "nba")["paid_at"]) == later


@pytest.mark.parametrize("value, stored", [
    (datetime(2026, 10, 24), "2026-10-24"),
    (datetime(2026, 10, 24, 19, 45, tzinfo=timezone.utc), None),  # rejected: the sport fails
    ("soon", None),
])
def test_resume_from_is_validated_within_the_sport(tmp_path, fakes, monkeypatch, value, stored):
    go(tmp_path, "--tasks", "stats:football")
    before = state_of(tmp_path, "football")
    monkeypatch.setattr(football_stats, "fetch_recent", lambda *a, **k: (*history("football"), value))
    later = NOW + timedelta(hours=1)
    go(tmp_path, "--tasks", "stats:football", now=later)
    after = state_of(tmp_path, "football")
    status = read(tmp_path, "meta", Meta).sports["football"].status
    if stored:
        assert (after["resume_from"], status) == (stored, "ok")
    else:
        assert (after, status) == (before, "error")
    go(tmp_path, "--tasks", "stats:football", now=later)  # the file still loads


def test_the_dota_gate_survives_a_later_crash(tmp_path, fakes, monkeypatch):
    def crash(*args):
        raise RuntimeError("bug")

    monkeypatch.setattr(run, "build_game_picks", crash)
    with pytest.raises(RuntimeError):
        go(tmp_path, "--tasks", "stats:dota2")
    assert datetime.fromisoformat(state_of(tmp_path, "dota2")["odds_tried_at"]) == NOW


def test_a_manual_odds_run_never_pays_without_results(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:football")
    assert not [c for c in fakes.calls if c[0] in ("events", "odds")]
    assert read(tmp_path, "meta", Meta).sports["football"].status == "error"


def test_a_missing_nba_box_score_stays_pending_and_a_stale_file_shows(tmp_path, fakes, monkeypatch):
    results, games = history("nba")
    seen = []

    def nba(client, key, since, have=frozenset()):
        seen.append(since)
        return results, games, None

    monkeypatch.setattr(nba_stats, "fetch_recent", nba)
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "ok"

    # the game is played, but the box score file does not move for days
    final = TeamResult("nba-1", "nba", "League", SOON, *TEAMS["nba"], 110, 100, "final")
    results.append(final)
    monkeypatch.setattr(nba_stats, "fetch_recent", lambda *a, **k: (results, games, SOON.date()))
    later = SOON + timedelta(days=1)
    go(tmp_path, "--tasks", "stats:nba", now=later)
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "ok"  # a day late is normal
    assert {i.result for i in read(tmp_path, "record", RecordFile).items if i.kind == "prop"} == {"pending"}

    go(tmp_path, "--tasks", "stats:nba", now=SOON + timedelta(days=4))
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "error"
    assert {i.result for i in read(tmp_path, "record", RecordFile).items if i.kind == "prop"} == {"pending"}


def test_a_late_box_score_is_asked_for_again(tmp_path, fakes, monkeypatch):
    seen = []

    def nba(client, key, since, have=frozenset()):
        seen.append(since)
        return *history("nba"), date(2026, 12, 3)

    monkeypatch.setattr(nba_stats, "fetch_recent", nba)
    go(tmp_path, "--tasks", "stats:nba")
    go(tmp_path, "--tasks", "stats:nba", now=NOW + timedelta(hours=3))
    assert seen[1] == date(2026, 12, 3)  # not just the usual two days


def test_a_missing_injury_file_keeps_the_last_list_and_the_picks(tmp_path, fakes, monkeypatch):
    listed = {"2026-12-14": ["Some Player"]}
    seed(tmp_path, "nba")
    monkeypatch.setattr(nba_injuries, "fetch_out", lambda client, events: listed)
    go(tmp_path, "--tasks", "odds:nba")
    monkeypatch.setattr(nba_injuries, "fetch_out", boom)
    go(tmp_path, "--tasks", "stats:nba")
    assert state_of(tmp_path, "nba")["out"] == listed
    assert read(tmp_path, "meta", Meta).sports["nba"].status == "ok"


def test_scheduled_runs_never_pay_twice_within_the_minimum_gap(tmp_path, fakes):
    go(tmp_path, "--slot", config.CRON_NBA_ODDS)
    paid = [c for c in fakes.calls if c[0] == "odds"]
    assert len(paid) == 1
    fakes.calls.clear()
    go(tmp_path, "--slot", config.CRON_NBA_ODDS, now=NOW + timedelta(hours=1))
    assert not [c for c in fakes.calls if c[0] == "odds"]
    meta = read(tmp_path, "meta", Meta)
    assert meta.sports["nba"].status == "ok"
    assert meta.sports["nba"].odds_updated_at == NOW  # the old odds stay, and say so
    go(tmp_path, "--slot", config.CRON_NBA_ODDS, now=NOW + timedelta(hours=3))
    assert [c for c in fakes.calls if c[0] == "odds"]


def test_a_manual_run_may_pay_inside_the_gap(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:nba,stats:nba")
    fakes.calls.clear()
    go(tmp_path, "--tasks", "odds:nba", now=NOW + timedelta(minutes=30))
    assert [c for c in fakes.calls if c[0] == "odds"]


def test_catchup_with_nothing_overdue_changes_no_file(tmp_path, fakes, capsys):
    go(tmp_path, "--tasks", "odds:nba,stats:nba,stats:dota2,stats:mlbb")
    before = {p.name: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    fakes.calls.clear()
    go(tmp_path, "--catchup", now=NOW + timedelta(hours=1))
    assert fakes.calls == []
    assert {p.name: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before
    assert "nothing is overdue" in capsys.readouterr().out


def test_catchup_refreshes_only_the_overdue_sport(tmp_path, fakes):
    go(tmp_path, "--tasks", "odds:nba,stats:nba,stats:dota2,stats:mlbb")
    fakes.calls.clear()
    go(tmp_path, "--catchup", now=NOW + timedelta(hours=7))
    asked = {c[0] for c in fakes.calls}
    assert "odds" in asked
