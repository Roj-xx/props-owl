import json
import math
import re
from datetime import datetime, timedelta, timezone

import pytest

from propsowl import config
from propsowl.model import nba
from propsowl.model.elo import expected
from propsowl.model.odds_math import blend
from propsowl.model.props import calibrate
from propsowl.picks import build_game_picks, build_props, props_of_day
from propsowl.run import _out_list
from propsowl.schema import NormalDist, Prop
from propsowl.sources.types import Event, MarketQuote, PlayerGame, TeamResult

NOW = datetime(2026, 12, 13, 12, 0, tzinfo=timezone.utc)


def event(sport="nba", best_of=None, hours=10, home="Home", away="Away", id=None):
    return Event(id or f"{sport}-1", sport, "League", NOW + timedelta(hours=hours), home, away, best_of)


def quote(market, outcomes, line=None, id="nba-1"):
    return MarketQuote(id, market, outcomes, line, NOW)


def result(i, home, away, hs, as_, sport="nba"):
    return TeamResult(f"{sport}-r{i}", sport, "League", NOW - timedelta(days=20 - i), home, away, hs, as_, "final")


def game(player, i, stats, team="Home", opponent="Away", minutes=None, days_ago=None):
    days = 12 - i if days_ago is None else days_ago
    return PlayerGame(player, team, opponent, f"g-{team}-{days}", NOW - timedelta(days=days), True, minutes, stats)


def picks_by_market(picks):
    return {p.market: p for p in picks}


# --- game picks -------------------------------------------------------------


def test_nba_winner_blends_market_and_elo():
    picks = build_game_picks([event()], [quote("h2h", {"home": 1.55, "away": 2.50})], {}, [], NOW)
    [p] = picks
    assert (p.id, p.market, p.selection) == ("nba-nba-1-winner", "winner", "Home")
    assert p.our_prob == pytest.approx(blend(expected(1500, 1500, 60), 0.617284), abs=1e-6)
    assert p.our_prob == pytest.approx(0.6077, abs=1e-4)
    assert p.implied_prob == pytest.approx(0.617284, abs=1e-6)
    assert (p.odds, p.odds_at, p.value) == (1.55, NOW, False)
    assert p.confidence == "low"  # no result history


def test_mlbb_bo3_without_odds():
    ratings = {"Home": 1500 + 70.4365, "Away": 1500}  # Elo says home wins the series 60% of the time
    picks = picks_by_market(build_game_picks([event("mlbb", 3)], [], ratings, [], NOW))
    score = picks["series_score"]
    assert score.selection == "2-0"
    assert score.our_prob == pytest.approx(0.3216, abs=1e-3)  # a 57% map chance gives a 60% series
    assert (score.odds, score.implied_prob, score.value) == (None, None, False)
    assert picks["winner"].selection == "Home"
    assert picks["winner"].our_prob == pytest.approx(0.6, abs=1e-4)


def test_no_odds_and_an_unrated_team_means_no_pick():
    assert build_game_picks([event("mlbb", 3)], [], {"Home": 1600.0}, [], NOW) == []
    # with odds the market still speaks for a team we have not rated
    [p] = build_game_picks([event()], [quote("h2h", {"home": 1.55, "away": 2.50})], {}, [], NOW)
    assert p.market == "winner"


def test_away_favourite_score_is_home_first():
    picks = picks_by_market(build_game_picks([event("mlbb", 3)], [], {"Away": 1700, "Home": 1500}, [], NOW))
    assert picks["series_score"].selection == "0-2"
    assert picks["winner"].selection == "Away"


@pytest.mark.parametrize("best_of", [2, None])
def test_even_or_unknown_best_of_has_no_picks(best_of):
    assert build_game_picks([event("dota2", best_of)], [], {}, [], NOW) == []


def test_dota_winner_blends_odds():
    quotes = [quote("h2h", {"home": 1.5, "away": 2.5}, id="dota2-1")]
    picks = picks_by_market(build_game_picks([event("dota2", 3)], quotes, {}, [], NOW))
    assert picks["winner"].our_prob == pytest.approx(blend(0.5, 0.625))
    assert picks["winner"].odds == 1.5
    assert picks["series_score"].odds is None


def test_only_next_36_hours():
    events = [event(hours=40), event(hours=-1, id="nba-2")]
    assert build_game_picks(events, [], {}, [], NOW) == []


def test_nba_total_needs_line_and_history():
    history = [result(1, "Home", "X", 120, 110), result(2, "Away", "Y", 118, 112)]
    quotes = [quote("totals", {"over": 1.9, "under": 1.9}, 220.5)]
    total = picks_by_market(build_game_picks([event()], quotes, {}, history, NOW))["total"]
    assert (total.selection, total.line, total.odds) == ("over", 220.5, 1.9)  # model mean 230
    assert total.our_prob > 0.5
    assert "total" not in picks_by_market(build_game_picks([event()], quotes, {}, [], NOW))
    assert "total" not in picks_by_market(build_game_picks([event()], [], {}, history, NOW))


def test_football_three_way_total_and_btts():
    history = [result(1, "Home", "X", 0, 0, "football"), result(2, "Away", "Y", 1, 0, "football")]
    quotes = [quote("h2h", {"home": 2.0, "draw": 3.4, "away": 3.8}, id="football-1")]
    picks = picks_by_market(build_game_picks([event("football")], quotes, {}, history, NOW))
    assert picks["winner"].selection == "Home"
    assert (picks["total"].selection, picks["total"].line, picks["total"].odds) == ("under", 2.5, None)
    assert picks["btts"].selection == "no"
    assert picks["btts"].implied_prob is None
    # no market draw price: no winner pick
    assert "winner" not in picks_by_market(build_game_picks([event("football")], [], {}, history, NOW))


def test_whole_number_total_excludes_the_push():
    history = [result(1, "Home", "X", 2, 1, "football"), result(2, "Away", "Y", 1, 2, "football")]
    quotes = [quote("totals", {"over": 1.9, "under": 1.9}, 3.0, id="football-1")]
    total = picks_by_market(build_game_picks([event("football")], quotes, {}, history, NOW))["total"]
    # lam 3: P(under 3) = .4232, P(over 3) = .3528
    assert total.selection == "under"
    assert total.our_prob == pytest.approx(blend(0.4232 / (0.4232 + 0.3528), 0.5), abs=1e-3)


def test_reasons_and_ids():
    history = [result(i, "Home", "X", 110, 100) for i in range(12)]
    quotes = [quote("h2h", {"home": 2.6, "away": 1.5}), quote("totals", {"over": 1.9, "under": 1.9}, 210.5)]
    history += [result(20, "Away", "Y", 100, 101)]
    picks = build_game_picks([event()], quotes, {"Home": 1900}, history, NOW)
    for p in picks:
        assert p.id == f"{p.sport}-{p.event_id}-{p.market}"
        assert len(p.reasons) <= 3
    winner = picks_by_market(picks)["winner"]
    assert [r.code for r in winner.reasons] == ["market_value", "form_last10", "rating_edge"]
    assert winner.reasons[0].params == {"edge_pct": round((winner.our_prob - winner.implied_prob) * 100, 1)}
    assert winner.reasons[1].params == {"team": "Home", "wins": 10, "n": 10}
    assert winner.reasons[2].params == {"team": "Home", "diff": 400}
    [plain] = build_game_picks([event()], [], {"Home": 1500, "Away": 1500}, [], NOW)
    assert [r.params for r in plain.reasons] == [{"team": "Home"}]  # home_advantage


# --- props ------------------------------------------------------------------


def season(player, values, stat="points", **kw):
    return [game(player, i, {stat: v}, **kw) for i, v in enumerate(values)]


def test_thin_history_is_low():
    [p] = build_props([event()], season("Rookie", [30, 31, 32]), NOW)
    assert (p.confidence, p.sample) == ("low", 3)
    assert props_of_day([p]) == []


def test_prop_fields_and_reasons():
    games = season("Star", [20, 30, 24, 26, 28, 22, 30, 24, 26, 30, 32, 28], minutes=36)
    games += season("Foe", [10, 10, 10], team="Away", opponent="Home")
    p = next(p for p in build_props([event()], games, NOW) if p.player == "Star")
    assert (p.team, p.opponent, p.stat, p.sample) == ("Home", "Away", "points", 12)
    assert p.last10 == [24, 26, 28, 22, 30, 24, 26, 30, 32, 28]
    assert p.line == 26.5 and p.side == "over" and p.p_side >= 0.5
    assert re.fullmatch(r"nba-nba-1-star-points", p.id)
    reasons = {r.code: r.params for r in p.reasons}
    assert reasons == {
        "recent_avg": {"avg": 27.0},
        "minutes": {"avg": 36.0},
        "opp_defense": {"opp": "Away", "rank": 2},  # Away allows 320/12 > Home's 10
    }


def test_minutes_factor_uses_last_five():
    flat = [game("A", i, {"points": 20}, minutes=30) for i in range(10)]
    ramp = [game("A", i, {"points": 20}, minutes=20 if i < 5 else 40) for i in range(10)]
    [a], [b] = build_props([event()], flat, NOW), build_props([event()], ramp, NOW)
    assert b.projection > a.projection  # more minutes lately, higher projection


def test_who_gets_a_prop():
    games = season("Stale", [9] * 6)
    games = [game("Stale", 0, {"points": 9}, days_ago=31)]
    games += season("Bench", [9] * 6, team="Idle")
    games += [game("Traded", 0, {"points": 9}, days_ago=9), game("Traded", 0, {"points": 9}, team="Idle", days_ago=2)]
    games += season("Never", [0] * 6, "threes")
    games += season("WrongSport", [2] * 6, "kills")
    assert build_props([event()], games, NOW) == []


def test_lines_and_pra():
    games = [game("A", i, {"points": 10, "rebounds": 1, "assists": 2}) for i in range(6)]
    props = {p.stat: p for p in build_props([event()], games, NOW)}
    assert set(props) == {"points", "rebounds", "assists", "pra"}
    assert props["rebounds"].line == 0.5
    assert props["pra"].last10 == [13] * 6
    goals = season("S", [1, 2, 1, 2, 1, 2], "anytime_goal")
    [goal] = build_props([event("football")], goals, NOW)
    assert goal.line == 0.5


def test_slugs_are_url_safe_stable_and_distinct():
    names = ["Nguyễn Văn Trọng", "Đặng", "Dang", "李明", "王伟", "Иван", "José", "Jose", "O'Neal", "x" * 200]
    games = [g for n in names for g in season(n, [5] * 6, "kills")]
    ids = {p.player: p.id for p in build_props([event("dota2", 3)], games, NOW)}
    assert len(set(ids.values())) == len(names)
    for i in ids.values():
        assert re.fullmatch(r"[a-z0-9_-]+", i) and len(i) <= 71  # /tl/prop/{id}/ must pass the analytics path check
    assert re.fullmatch(r"dota2-dota2-1-nguyen-van-trong-[0-9a-f]{8}-kills", ids["Nguyễn Văn Trọng"])
    assert ids["Jose"] == "dota2-dota2-1-jose-kills"
    assert ids == {p.player: p.id for p in build_props([event("dota2", 3)], games[::-1], NOW)}


def test_reason_params_match_site_strings():
    text = json.loads((config.ROOT / "site/src/i18n/en.json").read_text(encoding="utf-8"))
    history = [result(i, "Home", "X", 110, 100) for i in range(6)]
    picks = build_game_picks([event()], [quote("h2h", {"home": 2.6, "away": 1.5})], {"Home": 1900}, history, NOW)
    props = build_props([event()], season("A", [5] * 6, minutes=30) + season("B", [5] * 6, team="Away", opponent="Home"), NOW)
    for r in [r for x in [*picks, *props] for r in x.reasons]:
        assert set(re.findall(r"\{(\w+)\}", text[f"reason.{r.code}"])) <= set(r.params), r.code


# --- props of the day -------------------------------------------------------


def make_prop(sport, i, p_side, confidence="high"):
    return Prop(
        id=f"{sport}-{i}", sport=sport, event_id=f"{sport}-1", starts_at=NOW, player="p", team="t",
        opponent="o", stat="points", projection=1, line=0.5, side="over", p_side=p_side,
        dist=NormalDist(kind="normal", mean=1, sd=1), last10=[], sample=10, confidence=confidence, reasons=[],
    )


def test_props_of_day_caps_per_sport():
    sports = ["nba", "football", "dota2", "mlbb"]
    props = [make_prop(s, i, 0.9 - n * 0.1 - i * 0.001) for n, s in enumerate(sports) for i in range(5)]
    ids = props_of_day(props)
    assert len(ids) == 8
    assert [sum(i.startswith(s) for i in ids) for s in sports] == [3, 3, 2, 0]


def test_props_of_day_backfills_and_skips_low():
    props = [make_prop("nba", i, 0.9 - i * 0.01) for i in range(5)]
    props += [make_prop("dota2", 0, 0.6), make_prop("dota2", 1, 0.99, "low")]
    assert props_of_day(props) == ["nba-0", "nba-1", "nba-2", "nba-3", "nba-4", "dota2-0"]


def test_raw_outcome_names_are_understood():
    history = [result(1, "Celtics", "X", 120, 110), result(2, "Heat", "Y", 118, 112)]
    quotes = [quote("h2h", {"CELTICS": 1.55, "Heat": 2.5}), quote("totals", {"Over": 1.9, "Under": 1.9}, 220.5)]
    picks = picks_by_market(build_game_picks([event(home="Celtics", away="Heat")], quotes, {}, history, NOW))
    assert (picks["winner"].odds, picks["total"].odds) == (1.55, 1.9)
    h2h = [quote("h2h", {"Home": 2.0, "Draw": 3.4, "Away": 3.8}, id="football-1")]
    assert picks_by_market(build_game_picks([event("football")], h2h, {}, [], NOW))["winner"].odds == 2.0


def test_dota_score_agrees_with_market_blended_winner():
    quotes = [quote("h2h", {"home": 4.0, "away": 1.25}, id="dota2-1")]
    picks = picks_by_market(build_game_picks([event("dota2", 3)], quotes, {"Home": 1550}, [], NOW))
    assert picks["winner"].selection == "Away"
    home_maps, away_maps = map(int, picks["series_score"].selection.split("-"))
    assert away_maps > home_maps


def test_namesakes_on_two_teams_both_get_distinct_props():
    games = season("Pedro", [1, 1, 1, 1, 1, 1], "anytime_goal")
    games += season("Pedro", [1, 1, 1, 1, 1, 1], "anytime_goal", team="Away", opponent="Home")
    props = build_props([event("football")], games, NOW)
    assert sorted(p.team for p in props) == ["Away", "Home"]
    assert len({p.id for p in props}) == 2
    assert all(re.fullmatch(r"[a-z0-9_-]{1,71}", p.id) for p in props)


def test_namesake_on_an_idle_team_does_not_hide_a_player():
    games = season("Pedro", [1] * 6, "anytime_goal")
    games += [game("Pedro", i, {"anytime_goal": 1}, team="Idle", days_ago=d) for i, d in enumerate([20, 2])]
    [p] = build_props([event("football")], games, NOW)
    assert p.team == "Home"


def test_anytime_goal_is_over_only():
    [p] = build_props([event("football")], season("Defender", [0, 0, 0, 0, 0, 1], "anytime_goal"), NOW)
    assert p.side == "over" and p.p_side < 0.5
    assert p.p_side == pytest.approx(1 - math.exp(-p.projection))
    assert p.confidence == "low" and props_of_day([p]) == []


@pytest.mark.parametrize("rating, expected_confidence", [(1500, "low"), (1800, "high")])
def test_series_score_reuses_winner_confidence(rating, expected_confidence):
    history = [result(i, "Home", "Away", 2, 0, "mlbb") for i in range(6)]
    picks = picks_by_market(build_game_picks([event("mlbb", 3)], [], {"Home": rating, "Away": 1500}, history, NOW))
    assert picks["winner"].confidence == expected_confidence
    assert picks["series_score"].confidence == expected_confidence


def test_pick_below_the_market_is_low_confidence():
    history = [result(i, "Home", "Away", 110, 100) for i in range(6)]
    quotes = [quote("h2h", {"home": 1.1, "away": 8.0})]
    [winner] = [p for p in build_game_picks([event()], quotes, {}, history, NOW) if p.market == "winner"]
    assert winner.implied_prob - winner.our_prob > 0.06  # a gap that would otherwise rate "high"
    assert winner.confidence == "low"


def test_names_that_slug_alike_on_one_team_get_distinct_ids():
    games = season("O'Neal", [5] * 6, "kills") + season("O Neal", [5] * 6, "kills")
    ids = [p.id for p in build_props([event("dota2", 3)], games, NOW)]
    assert len(ids) == len(set(ids)) == 2
    assert all(re.fullmatch(r"[a-z0-9_-]{1,71}", i) for i in ids)


def test_even_total_is_under():
    history = [result(1, "Home", "X", 110, 110), result(2, "Away", "Y", 110, 110)]
    quotes = [quote("totals", {"over": 1.9, "under": 1.9}, 220.0)]
    total = picks_by_market(build_game_picks([event()], quotes, {}, history, NOW))["total"]
    assert (total.selection, total.our_prob) == ("under", pytest.approx(0.5))


def test_a_prop_is_never_rated_high():
    games = [game("Ace", i, {"points": 10 if i < 10 else 40}, minutes=30, days_ago=20 - i) for i in range(20)]
    props = build_props([event()], games, NOW)
    assert props[0].p_side > 0.65 and props[0].confidence == "medium"  # would be "high" against a market


def test_a_match_publishes_its_twelve_most_used_players():
    games = [game(f"P{n:02}", i, {"points": 10 + n, "rebounds": 5}, minutes=n)
             for n in range(1, 21) for i in range(1, 7)]
    props = build_props([event()], games, NOW)
    assert sorted(p.player for p in props) == [f"P{n:02}" for n in range(9, 21)]  # one each
    assert len({p.id for p in props}) == config.MAX_PROPS_PER_EVENT == 12
    for p in props:  # the same id the player would have alone, and his stronger stat
        alone = build_props([event()], [g for g in games if g.player == p.player], NOW)
        assert p.id in {a.id for a in alone} and p.p_side == max(a.p_side for a in alone)


def test_a_match_with_few_players_fills_with_second_props():
    games = [game(f"P{n}", i, {"kills": n}, minutes=None) for n in range(1, 4) for i in range(1, 7)]
    nba = [game(f"N{n}", i, {"points": 20, "rebounds": 5, "assists": 4}, minutes=30)
           for n in range(1, 4) for i in range(1, 7)]
    assert len(build_props([event("dota2", 3)], games, NOW)) <= 3
    assert len(build_props([event()], nba, NOW)) == 12  # 3 players x 4 stats incl. pra


def test_calibration_sets_the_chance_and_drops_a_flipped_side(monkeypatch):
    games = season("Star", [20, 30, 24, 26, 28, 22, 30, 24, 26, 30, 32, 28])
    monkeypatch.setattr(config, "PROP_CALIBRATION", {})
    [raw] = build_props([event()], games, NOW)
    monkeypatch.setattr(config, "PROP_CALIBRATION", {"points": (0.1, 0.6)})
    [p] = build_props([event()], games, NOW)
    assert (raw.side, raw.cal.a, raw.cal.b) == ("over", 0, 1)
    assert (p.side, p.cal.a, p.cal.b) == ("over", 0.1, 0.6)
    assert p.p_side == pytest.approx(calibrate(raw.p_side, 0.1, 0.6))
    # "projection above the line, under" is never shown
    monkeypatch.setattr(config, "PROP_CALIBRATION", {"points": (-1.0, 0.6)})
    assert build_props([event()], games, NOW) == []


def test_a_dropped_prop_leaves_its_place_to_another(monkeypatch):
    games = [game(f"P{n}", i, {"points": 20 + i % 3, "rebounds": 8 + i % 3}) for n in range(12) for i in range(8)]
    monkeypatch.setattr(config, "PROP_CALIBRATION", {"points": (-9.0, 1.0)})
    kept = build_props([event()], games, NOW)
    assert len(kept) == config.MAX_PROPS_PER_EVENT and {p.stat for p in kept} == {"rebounds"}


def test_no_prop_for_a_player_who_rarely_records_the_stat():
    assert build_props([event()], season("Big", [1, 0, 0, 0, 0, 0, 0, 0, 0, 0], "threes"), NOW) == []
    [p] = build_props([event()], season("Guard", [1, 0, 1, 0, 1, 0], "threes"), NOW)
    assert p.line == 0.5


def squad_games(star_out_in_last=0):
    """Home: a star and a mate over ten shared games."""
    rows = []
    for i in range(10):
        days = 12 - i
        rows.append(PlayerGame("Mate", "Home", "Away", f"g{days}", NOW - timedelta(days=days), True, 30,
                               {"points": 14, "rebounds": 4, "assists": 3}))
        played = i < 10 - star_out_in_last
        rows.append(PlayerGame("José Star Jr.", "Home", "Away", f"g{days}", NOW - timedelta(days=days), True,
                               36 if played else 0, {"points": 28, "rebounds": 6, "assists": 5} if played else {}))
    return rows


TODAY = (NOW + timedelta(hours=10)).astimezone(timezone(timedelta(hours=8))).date().isoformat()


def test_a_listed_player_loses_his_props_and_his_teammates_gain():
    listed = {TODAY: {nba.plain_name("jose star jr")}}
    before = {(p.player, p.stat): p for p in build_props([event()], squad_games(), NOW)}
    after = {(p.player, p.stat): p for p in build_props([event()], squad_games(), NOW, listed)}
    assert {name for name, _ in after} == {"Mate"}
    # a stat near its line can drop out, so compare whichever of his props both runs made
    both = [key for key in after if key in before]
    assert both and all(after[key].projection > before[key].projection for key in both)
    [why] = [r for r in after[both[0]].reasons if r.code == "teammates_out"]
    assert why.params["players"] == "José Star Jr." and why.params["shift"] > 0


def test_listing_someone_who_has_been_out_changes_nothing():
    listed = {TODAY: {nba.plain_name("José Star Jr.")}}
    long_gone = squad_games(star_out_in_last=10)
    before = build_props([event()], long_gone, NOW)
    after = build_props([event()], long_gone, NOW, listed)
    assert [p.projection for p in after] == [p.projection for p in before if p.player == "Mate"]
    assert not [r for p in after for r in p.reasons if r.code == "teammates_out"]


def test_a_list_for_another_day_changes_nothing():
    stale = {"2000-01-01": {nba.plain_name("José Star Jr.")}}
    assert build_props([event()], squad_games(), NOW, stale) == build_props([event()], squad_games(), NOW)


def test_the_hand_typed_out_list_survives_typos(tmp_path, capsys):
    games = squad_games()
    assert _out_list(tmp_path, games) == {}
    (tmp_path / "out.json").write_text('{"2026-12-14": ["José Star Jr.", "Nobody"]}', encoding="utf-8-sig")
    assert _out_list(tmp_path, games) == {"2026-12-14": {"josestarjr", "nobody"}}
    assert "Nobody" in capsys.readouterr().err
    for bad in ("{oops", '{"12/14/2026": ["Mate"]}', '{"2026-12-14": "Mate"}'):
        (tmp_path / "out.json").write_text(bad, encoding="utf-8")
        assert _out_list(tmp_path, games) == {}
        assert "ignored" in capsys.readouterr().err
