import json
import re
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from propsowl import config
from propsowl.model import nba
from propsowl.model.elo import expected
from propsowl.model.odds_math import blend
from propsowl.model.props import calibrate, p_over
from propsowl.picks import build_game_picks, build_props, choose, site_date
from propsowl.run import _out_list
from propsowl.sources.types import Event, MarketQuote, PlayerGame, TeamResult

NOW = datetime(2026, 12, 13, 12, 0, tzinfo=timezone.utc)  # 8 PM in Manila


def event(sport="nba", best_of=None, hours=10, home="Home", away="Away", id=None):
    return Event(id or f"{sport}-1", sport, "League", NOW + timedelta(hours=hours), home, away, best_of)


def quote(outcomes, id="nba-1"):
    return MarketQuote(id, "h2h", outcomes, None, NOW)


def form(sport="nba", home="Home", away="Away", n=6, home_wins=True):
    score = (2, 1) if home_wins else (1, 2)
    return [TeamResult(f"{sport}-r{i}", sport, "League", NOW - timedelta(days=20 - i), home, away, *score, "final")
            for i in range(n)]


LEVEL = {"Home": 1500.0, "Away": 1500.0}


def winners(event, quotes=(), ratings=LEVEL, results=None, published={}):
    results = form(event.sport, event.home, event.away) if results is None else results
    return build_game_picks([event], list(quotes), ratings, results, NOW, published)


# --- match winners ----------------------------------------------------------


def test_winner_blends_the_market_and_our_rating():
    [p] = winners(event(), [quote({"home": 1.55, "away": 2.50})])
    market = (1 / 1.55) / (1 / 1.55 + 1 / 2.5)
    assert (p.id, p.market, p.selection, p.best) == ("nba-nba-1-winner", "winner", "Home", True)
    assert p.our_prob == pytest.approx(blend(expected(1500, 1500, 45), market))
    assert p.our_prob == pytest.approx(0.85 * market + 0.15 * expected(1500, 1500, 45))
    assert (p.odds, p.odds_at, p.implied_prob) == (1.55, NOW, pytest.approx(market))


def test_our_rating_alone_is_enough_only_where_no_odds_exist():
    ratings = {"Home": 1500 + 70.4365, "Away": 1500}  # says home wins 60% of the time
    [p] = winners(event("mlbb", 3), ratings=ratings)
    assert p.our_prob == pytest.approx(0.6, abs=1e-4)
    assert (p.odds, p.odds_at, p.implied_prob) == (None, None, None)
    assert winners(event("dota2", 3)) == winners(event()) == []


@pytest.mark.parametrize("best_of", [1, 2, None])
def test_a_series_that_can_draw_or_is_one_map_has_no_pick(best_of):
    quotes = [quote({"home": 1.3, "away": 3.5}, id="dota2-1")]
    assert winners(event("dota2", best_of), quotes) == []
    assert len(winners(event("dota2", 3), quotes)) == 1


def test_a_team_we_have_barely_seen_has_no_pick():
    quotes = [quote({"home": 1.3, "away": 3.5})]
    few = form(n=config.MIN_GAMES - 1)
    assert winners(event(), quotes, results=few) == []
    assert winners(event(), quotes, results=few + form(home="Home", away="Other")) == []  # only one of them is known


def test_a_price_too_short_to_list():
    assert winners(event(), [quote({"home": 1.24, "away": 4.2})]) == []
    assert len(winners(event(), [quote({"home": 1.25, "away": 4.2})])) == 1


def test_a_pick_that_went_out_keeps_its_side():
    [before] = winners(event(), [quote({"home": 1.5, "away": 2.6})])
    [after] = winners(event(), [quote({"home": 2.6, "away": 1.5})], published={before.id: before})
    assert (after.selection, after.odds) == ("Home", 2.6) and after.our_prob < 0.5  # the numbers are today's
    [short] = winners(event(), [quote({"home": 1.1, "away": 8.0})], published={before.id: before})
    assert short.odds == 1.1


def test_only_today_and_tomorrow_on_the_sites_calendar():
    prices = [quote({"home": 1.3, "away": 3.5})]
    assert [len(winners(event(hours=h), prices)) for h in (-1, 3, 27, 28)] == [0, 1, 1, 0]  # 28 h on is midnight
    assert site_date(NOW + timedelta(hours=3)).day == 13 and site_date(NOW + timedelta(hours=4)).day == 14


def test_football_winner_leaves_room_for_the_draw():
    [p] = winners(event("football"), [quote({"Home": 2.0, "Draw": 3.4, "AWAY": 3.8}, id="football-1")])
    assert (p.selection, p.odds) == ("Home", 2.0)
    draw = (1 / 3.4) / (1 / 2 + 1 / 3.4 + 1 / 3.8)
    assert p.our_prob == pytest.approx(blend(expected(1500, 1500, 50) * (1 - draw), p.implied_prob))
    assert winners(event("football"), [quote({"home": 2.0, "away": 3.8}, id="football-1")]) == []  # no price for the draw


def test_winner_reasons():
    results = form(n=12)
    [p] = winners(event(), [quote({"home": 1.5, "away": 2.6})], {"Home": 1900, "Away": 1500}, results)
    assert {r.code: r.params for r in p.reasons} == {
        "form_last10": {"team": "Home", "wins": 10, "n": 10}, "rating_edge": {"team": "Home", "diff": 400},
        "home_advantage": {"team": "Home"},
    }
    [away] = winners(event(), [quote({"home": 2.6, "away": 1.5})], LEVEL, results)
    assert [r.code for r in away.reasons] == ["form_last10"]


# --- the best few -----------------------------------------------------------


def option(id, chance, match=None, hours=3):
    return SimpleNamespace(id=id, event_id=match or id, chance=chance, starts_at=NOW + timedelta(hours=hours))


def ids(chosen):
    return [c.id for c in chosen]


def test_the_surest_go_out_up_to_the_days_limit():
    found = [option("a", 0.71), option("b", 0.9), option("c", 0.8), option("d", 0.699)]
    assert ids(choose(found, [], 2)) == ["b", "c"]
    assert ids(choose(found, [], 9)) == ["b", "c", "a"]  # 0.699 never does


def test_one_pick_per_match():
    assert ids(choose([option("a", 0.8, "m"), option("b", 0.9, "m"), option("c", 0.75)], [], 9)) == ["b", "c"]


def test_the_limit_is_per_site_date_and_counts_what_already_went_out():
    out = [option("old", 0.7, hours=-2), option("older", 0.7, hours=2)]  # one has started: still today's
    tonight, tomorrow = option("tonight", 0.95, hours=3), option("tomorrow", 0.75, hours=4)
    assert ids(choose([tonight, tomorrow], out, 2)) == ["tomorrow"]
    assert ids(choose([tonight, tomorrow], out, 3)) == ["tonight", "tomorrow"]
    assert choose([option("again", 0.9, "older")], out, 9) == []  # its match already has one


@pytest.mark.parametrize("lang", ["en", "tl"])
def test_the_site_states_the_real_limits(lang):
    site = config.ROOT / "site" / "src"
    note = json.loads((site / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))["home.note"]
    guide = (site / "content" / "guides" / lang / "how-picks-work.md").read_text(encoding="utf-8")
    limits = [f"{100 * config.BEST_MIN_CHANCE:g}", str(config.BEST_PICKS_A_DAY), str(config.BEST_PROPS_A_DAY)]
    assert re.findall(r"\d+", note) == limits
    assert re.findall(r"\d+", guide.split("\n## ")[1]) == limits  # its list of rules


# --- NBA players ------------------------------------------------------------


def game(player, i, stats, team="Home", opponent="Away", minutes=30, days_ago=None):
    days = 15 - i if days_ago is None else days_ago
    return PlayerGame(player, team, opponent, f"g-{team}-{days}", NOW - timedelta(days=days), team == "Home", minutes, stats)


def season(player, values, stat="points", **kw):
    return [game(player, i, {stat: v}, **kw) for i, v in enumerate(values)]


STAR = [20, 30, 24, 26, 28, 22, 30, 24, 26, 30, 32, 28]


def test_prop_fields_and_reasons():
    games = season("Star", STAR, minutes=36) + season("Foe", [10] * 12, team="Away", opponent="Home")
    p = next(p for p in build_props([event()], games, NOW) if p.player == "Star")
    assert (p.sport, p.team, p.opponent, p.stat, p.sample, p.best) == ("nba", "Home", "Away", "points", 12, True)
    assert p.last10 == STAR[-10:]
    assert (p.line, p.side) == (26.5, "over")
    assert p.p_side == pytest.approx(calibrate(p_over(p.dist, 26.5), *config.PROP_CALIBRATION["points"]))
    assert (p.cal.a, p.cal.b) == config.PROP_CALIBRATION["points"]
    assert p.dist.mean == p.projection
    assert p.id == "nba-nba-1-star-points"
    assert {r.code: r.params for r in p.reasons} == {
        "recent_avg": {"avg": 27.0}, "minutes": {"avg": 36.0},
        "opp_defense": {"opp": "Away", "rank": 2},  # Away allows more than Home
    }


def test_a_prop_is_always_over_even_when_we_expect_less():
    [p] = build_props([event()], season("Fading", [30] * 8 + [12] * 6), NOW)
    assert p.side == "over" and p.p_side < 0.5 and p.projection < p.line


def test_who_gets_a_prop():
    def made(games):
        return [p.player for p in build_props([event()], games, NOW)]

    assert made(season("Regular", [12] * 10)) == ["Regular"]
    assert made(season("New", [12] * 9)) == []
    assert made(season("Bench", [12] * 10, minutes=23)) == []
    assert made(season("Promoted", [12] * 10, minutes=10)[:5] + season("Promoted", [12] * 10, minutes=34)[5:]) == ["Promoted"]
    assert made(season("Quiet", [9] * 10)) == []  # 8.5 points: no sportsbook offers it
    assert made(season("Elsewhere", [12] * 10, team="Idle")) == []
    assert made([game("Gone", i, {"points": 12}, days_ago=45 - i) for i in range(10)]) == []
    assert made(season("Traded", [12] * 10) + [game("Traded", 0, {"points": 12}, team="Idle", days_ago=2)]) == []
    assert made([game("Future", i, {"points": 12}, days_ago=-1) for i in range(10)]) == []


def test_pra_is_the_sum_and_small_lines_are_left_out():
    games = [game("A", i, {"points": 10, "rebounds": 4, "assists": 2, "threes": 2}) for i in range(12)]
    lines = {p.stat: p.line for p in build_props([event()], games, NOW)}
    assert lines == {"points": 9.5, "rebounds": 3.5, "threes": 1.5, "pra": 15.5}  # no "over 1.5 assists"


def test_a_prop_that_went_out_keeps_its_line():
    [before] = build_props([event()], season("Star", STAR), NOW)
    more = season("Star", [*STAR, 45, 45], days_ago=None)
    [fresh] = build_props([event()], more, NOW)
    [kept] = build_props([event()], more, NOW, published={before.id: before})
    assert fresh.line > before.line == kept.line
    assert kept.projection == fresh.projection and kept.p_side > fresh.p_side
    benched = [*season("Star", STAR), *(game("Star", 12 + i, {"points": 2}, minutes=5) for i in range(2))]
    assert build_props([event()], benched, NOW) == []
    assert [p.line for p in build_props([event()], benched, NOW, published={before.id: before})] == [26.5]


def test_slugs_are_url_safe_stable_and_distinct():
    names = ["Nguyễn Văn Trọng", "Đặng", "Dang", "李明", "王伟", "Иван", "José", "Jose", "O'Neal", "O Neal", "x" * 200]
    games = [g for n in names for g in season(n, [12] * 10)]
    ids = {p.player: p.id for p in build_props([event()], games, NOW)}
    assert len(set(ids.values())) == len(names)
    for i in ids.values():
        assert re.fullmatch(r"[a-z0-9_-]{1,71}", i)  # /tl/prop/{id}/ must pass the analytics path check
    assert re.fullmatch(r"nba-nba-1-nguyen-van-trong-[0-9a-f]{8}-points", ids["Nguyễn Văn Trọng"])
    assert ids["Jose"] == "nba-nba-1-jose-points"
    assert ids == {p.player: p.id for p in build_props([event()], games[::-1], NOW)}


def test_namesakes_on_two_teams_both_get_distinct_props():
    games = season("Pedro", [12] * 10) + season("Pedro", [12] * 10, team="Away", opponent="Home")
    props = build_props([event()], games, NOW)
    assert sorted(p.team for p in props) == ["Away", "Home"]
    assert len({p.id for p in props}) == 2


def test_namesake_on_an_idle_team_does_not_hide_a_player():
    games = season("Pedro", [12] * 10)
    games += [game("Pedro", i, {"points": 12}, team="Idle", days_ago=d) for i, d in enumerate([20, 2])]
    [p] = build_props([event()], games, NOW)
    assert p.team == "Home"


def test_reason_params_match_site_strings():
    text = json.loads((config.ROOT / "site/src/i18n/en.json").read_text(encoding="utf-8"))
    picks = winners(event(), [quote({"home": 1.5, "away": 2.6})], {"Home": 1900, "Away": 1500})
    props = build_props([event()], season("A", [12] * 10) + season("B", [12] * 10, team="Away", opponent="Home"), NOW)
    reasons = [r for x in [*picks, *props] for r in x.reasons]
    assert len({r.code for r in reasons}) == 6
    for r in reasons:
        assert set(re.findall(r"\{(\w+)\}", text[f"reason.{r.code}"])) <= set(r.params), r.code


# --- who is out -------------------------------------------------------------


def squad_games(star_out_in_last=0):
    """Home: a star and a mate over twelve shared games."""
    rows = []
    for i in range(12):
        rows.append(game("Mate", i, {"points": 14, "rebounds": 5, "assists": 4}))
        played = i < 12 - star_out_in_last
        rows.append(game("José Star Jr.", i, {"points": 28, "rebounds": 6, "assists": 5} if played else {},
                         minutes=36 if played else 0))
    return rows


TODAY = site_date(NOW + timedelta(hours=10)).isoformat()


def test_a_listed_player_loses_his_props_and_his_teammates_gain():
    listed = {TODAY: {nba.plain_name("jose star jr")}}
    before = {(p.player, p.stat): p for p in build_props([event()], squad_games(), NOW)}
    after = {(p.player, p.stat): p for p in build_props([event()], squad_games(), NOW, listed)}
    assert {name for name, _ in after} == {"Mate"}
    assert all(p.projection > before[key].projection for key, p in after.items())
    [why] = [r for r in after["Mate", "points"].reasons if r.code == "teammates_out"]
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
