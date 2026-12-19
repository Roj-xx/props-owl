import json
from datetime import datetime, timedelta, timezone

import pytest

from propsowl.record import (
    freeze_started, grade, load_history, merge_pending, published, summarize, update_history,
)
from propsowl.schema import PendingFile, Pick, PoissonDist, Prop, RecordItem
from propsowl.sources.types import PlayerGame, TeamResult


def at(day, hour, minute=0):
    return datetime(2026, 12, day, hour, minute, tzinfo=timezone.utc)


START = at(13, 8, 30)
LATER = at(13, 12)


def pick(market="winner", selection="Home", odds=1.55, line=None, sport="nba", id=None, starts_at=START, best=True):
    return Pick(
        id=id or f"{sport}-e1-{market}", sport=sport, league="L", event_id="e1", starts_at=starts_at,
        home="Home", away="Away", best_of=None, market=market, selection=selection, line=line,
        our_prob=0.7, odds=odds, odds_at=None, implied_prob=None, reasons=[], best=best,
    )


def prop(stat="points", line=29.5, side="over", player="Ann", id=None, best=True):
    return Prop(
        id=id or f"nba-e1-{player.lower()}-{stat}", sport="nba", event_id="e1", starts_at=START,
        player=player, team="Home", opponent="Away", stat=stat, projection=30, line=line, side=side,
        p_side=0.7, dist=PoissonDist(kind="poisson", lam=30), last10=[30], sample=10, reasons=[], best=best,
    )


def result(hs=100, as_=90, status="final", home="Home", away="Away", event_id="e1", played_at=START):
    return TeamResult(event_id, "nba", "L", played_at, home, away, hs, as_, status)


def played(player="Ann", stats=None, minutes=30, team="Home", event_id="e1"):
    stats = {"points": 31} if stats is None else stats
    return PlayerGame(player, team, "Away", event_id, START, True, minutes, stats)


def empty():
    return PendingFile(picks=[], props=[])


def graded(frozen, results=None, games=(), now=START + timedelta(hours=13)):
    pending = PendingFile(
        picks=[frozen] if isinstance(frozen, Pick) else [],
        props=[frozen] if isinstance(frozen, Prop) else [],
    )
    objs, items = freeze_started(pending, LATER)
    by_id = {o.id: o for o in objs}
    [item] = grade(items, by_id, [result()] if results is None else results, list(games), now)
    return item


# --- freezing ---------------------------------------------------------------


def test_frozen_version_is_the_last_one_published_before_start():
    pending = merge_pending(empty(), [pick(odds=1.40)], [], at(13, 4, 7))
    pending = merge_pending(pending, [pick(odds=1.55)], [], at(13, 7, 7))
    pending = merge_pending(pending, [pick(odds=1.20)], [], at(13, 9, 7))  # after start
    frozen, [item] = freeze_started(pending, at(13, 9, 7))
    assert (frozen[0].odds, item.odds, item.result, item.profit_100) == (1.55, 1.55, "pending", None)
    assert pending.picks == []


def test_started_items_never_enter_pending():
    assert merge_pending(empty(), [pick()], [prop()], START) == empty()


def test_what_was_published_stays_when_a_later_run_misses_it():
    pending = merge_pending(empty(), [pick()], [prop()], at(13, 4))
    assert merge_pending(pending, [], [], at(13, 7)) == PendingFile(picks=[pick()], props=[prop()])


def test_unstarted_items_stay_pending():
    pending = PendingFile(picks=[pick()], props=[])
    assert freeze_started(pending, at(13, 8)) == ([], [])
    assert pending.picks == [pick()]


@pytest.mark.parametrize("item, label", [
    (pick(), "Home to beat Away"),
    (pick(selection="draw", sport="football"), "Home vs Away: draw"),
    (pick("total", "over", line=2.5, sport="football"), "Home vs Away: over 2.5 goals"),
    (pick("btts", "no", sport="football"), "Home vs Away: both teams to score: no"),
    (pick("series_score", "0-2", sport="mlbb"), "Home vs Away: exact score 0-2"),
    (prop(), "Ann over 29.5 points"),
    (prop("anytime_goal", 0.5), "Ann to score anytime"),
])
def test_labels(item, label):
    assert graded(item, []).label == label


# --- grading ----------------------------------------------------------------


def test_won_and_lost_profit():
    won = graded(pick())
    assert (won.result, won.profit_100) == ("won", 55.0)
    lost = graded(pick(), [result(80, 90)])
    assert (lost.result, lost.profit_100) == ("lost", -100.0)


@pytest.mark.parametrize("status", ["postponed", "cancelled"])
def test_postponed_is_void(status):
    for item in (graded(pick(), [result(None, None, status)]), graded(prop(), [result(None, None, status)])):
        assert (item.result, item.profit_100) == ("void", 0)
        summary = summarize([item], LATER)
        assert (summary.void, summary.hit_rate) == (1, None)


def test_no_odds_counts_in_hit_rate_without_profit():
    won = graded(pick(sport="mlbb", odds=None), [TeamResult("e1", "mlbb", "L", START, "Home", "Away", 2, 0, "final")])
    lost = graded(pick(odds=None), [result(80, 90)])
    assert (won.result, won.profit_100, lost.result, lost.profit_100) == ("won", None, "lost", None)
    summary = summarize([won, lost], LATER)
    assert (summary.picks, summary.hit_rate, summary.profit_100) == (2, 0.5, 0.0)


@pytest.mark.parametrize("frozen, hs, as_, expected", [
    (pick(selection="Away"), 90, 100, "won"),
    (pick(selection="draw", sport="nba"), 1, 1, "won"),
    (pick(), 1, 1, "lost"),
    (pick("total", "over", line=2.5), 2, 1, "won"),
    (pick("total", "under", line=2.5), 2, 1, "lost"),
    (pick("total", "under", line=3), 2, 1, "void"),  # push
    (pick("maps_total", "under", line=2.5), 2, 0, "won"),
    (pick("btts", "yes"), 1, 1, "won"),
    (pick("btts", "yes"), 2, 0, "lost"),
    (pick("btts", "no"), 2, 0, "won"),
    (pick("series_score", "0-2"), 0, 2, "won"),  # home-first
    (pick("series_score", "0-2"), 2, 0, "lost"),
    (pick("series_score", "2-1"), 2, 1, "won"),
])
def test_markets(frozen, hs, as_, expected):
    assert graded(frozen, [result(hs, as_)]).result == expected


def test_result_listed_the_other_way_round_is_turned():
    swapped = result(2, 0, home="Away", away="Home")
    assert graded(pick("series_score", "0-2"), [swapped]).result == "won"


@pytest.mark.parametrize("results", [
    [],
    [result(None, None)],
    [result(home="X", away="Y", event_id="other")],
    [result(event_id="other", played_at=START - timedelta(hours=24))],  # yesterday's back-to-back
])
def test_missing_result_stays_pending(results):
    item = graded(pick(), results)
    assert (item.result, item.profit_100) == ("pending", None)


def test_result_from_another_source_matches_by_teams_and_time():
    other = result(event_id="stats-9", played_at=START + timedelta(hours=2))
    assert graded(pick(), [other]).result == "won"
    assert graded(prop(), [other], [played(event_id="stats-9")]).result == "won"


@pytest.mark.parametrize("frozen, games, expected", [
    (prop(), [played()], "won"),
    (prop(side="under"), [played()], "lost"),
    (prop(line=31), [played()], "void"),
    (prop("pra", 39.5), [played(stats={"points": 30, "rebounds": 6, "assists": 4})], "won"),
    (prop("anytime_goal", 0.5), [played(stats={"anytime_goal": 0})], "lost"),
    (prop(), [played("Bo")], "void"),  # did not play
    (prop(), [played(minutes=0, stats={"points": 0})], "void"),
    (prop(), [], "pending"),  # box score not in yet
    (prop(), [played("Cy", team="Away")], "pending"),  # only the other team's box score
    (prop(), [played(stats={"rebounds": 3})], "pending"),
])
def test_props(frozen, games, expected):
    item = graded(frozen, games=games)
    assert item.result == expected
    assert item.odds is None
    assert item.profit_100 == (0 if expected == "void" else None)


def test_prop_waits_for_a_final_result():
    assert graded(prop(), [], [played()]).result == "pending"


def test_graded_items_are_not_regraded():
    item = graded(pick())
    assert grade([item], {pick().id: pick()}, [result(0, 9)], [], LATER) == [item]


# --- history and summary ----------------------------------------------------


def run(path, results, frozen=(), now=LATER):
    pending = PendingFile(
        picks=[f for f in frozen if isinstance(f, Pick)], props=[f for f in frozen if isinstance(f, Prop)]
    )
    return update_history(path, *freeze_started(pending, now), results, [], now)


def test_history_has_one_line_per_pick_and_keeps_results(tmp_path):
    path = tmp_path / "history.jsonl"
    first = run(path, [], [pick(), prop()])
    assert [i.result for i in first.items] == ["pending", "pending"]
    run(path, [result()], [pick(odds=9.0)])  # same pick id again
    last = run(path, [])  # result has left the source window
    assert len(path.read_text(encoding="utf-8").splitlines()) == 2
    assert {i.pick_id: (i.result, i.odds) for i in last.items} == {
        "nba-e1-winner": ("won", 1.55), "nba-e1-ann-points": ("pending", None),
    }
    assert {type(h.frozen) for h in load_history(path)} == {Pick, Prop}
    assert last.matches_30d.won == 1


def test_matches_players_and_older_picks_are_counted_apart(tmp_path):
    path = tmp_path / "history.jsonl"
    old = [pick(id="old", odds=2.0, best=False), prop(id="old-prop", best=False)]
    record = run(path, [result()], [pick(), prop(), *old])
    assert (record.matches_30d.won, record.matches_30d.profit_100) == (1, 55.0)
    assert (record.before_30d.won, record.before_30d.profit_100) == (1, 100.0)
    assert record.players_30d.picks == 0  # both props still wait for the box score
    assert {i.pick_id: i.best for i in record.items} == {
        "nba-e1-winner": True, "nba-e1-ann-points": True, "old": False, "old-prop": False}
    waiting = PendingFile(picks=[pick(id="next", starts_at=REPLAY), pick(id="next-old", starts_at=REPLAY, best=False)], props=[])
    assert [p.id for p in published(path, waiting)] == ["nba-e1-winner", "nba-e1-ann-points", "next"]


def test_a_history_line_from_before_the_best_few_still_loads(tmp_path):
    path = tmp_path / "history.jsonl"
    run(path, [], [pick("total", "over", line=220.5)])
    line = json.loads(path.read_text(encoding="utf-8"))
    del line["item"]["best"], line["frozen"]["best"]
    line["frozen"] |= {"confidence": "high", "value": True}
    path.write_text(json.dumps(line) + "\n", encoding="utf-8")
    record = run(path, [result(120, 110)])
    assert (record.before_30d.won, record.matches_30d.picks) == (1, 0)


def test_record_is_newest_first_and_keeps_old_items(tmp_path):
    path = tmp_path / "history.jsonl"
    old = pick(id="old", starts_at=START - timedelta(days=60))
    record = run(path, [], [old, pick()])
    assert [i.pick_id for i in record.items] == ["nba-e1-winner", "old"]


def test_corrupt_history_is_not_silently_dropped(tmp_path):
    path = tmp_path / "history.jsonl"
    path.write_text("{broken\n", encoding="utf-8")
    with pytest.raises(ValueError):
        run(path, [], [pick()])
    assert path.read_text(encoding="utf-8") == "{broken\n"


def item(result, profit, days_ago=1):
    return RecordItem(
        pick_id=f"{result}-{days_ago}", kind="pick", sport="nba", label="x",
        starts_at=LATER - timedelta(days=days_ago), odds=None, result=result, profit_100=profit,
    )


def test_summarize_counts_the_last_30_days():
    items = [
        item("won", 55.0), item("lost", -100.0), item("void", 0.0), item("pending", None),
        item("won", 90.0, days_ago=31),
    ]
    summary = summarize(items, LATER)
    assert summary.model_dump() == {
        "picks": 3, "won": 1, "lost": 1, "void": 1, "hit_rate": 0.5, "profit_100": -45.0,
    }


@pytest.mark.parametrize("hours, expected", [(3, "pending"), (12, "pending"), (13, "void")])
def test_player_missing_from_a_box_score_waits_12_hours(hours, expected):
    item = graded(prop(), games=[played("Bo")], now=START + timedelta(hours=hours))
    assert item.result == expected


REPLAY = START + timedelta(days=7)


@pytest.mark.parametrize("first_results", [[result(None, None, "postponed")], []])
def test_replay_under_the_same_id_is_a_new_entry(tmp_path, first_results):
    path = tmp_path / "history.jsonl"
    run(path, first_results, [pick()])
    replay = pick(odds=2.0, starts_at=REPLAY)
    # the source still lists the postponement: it must not void the replay
    after = run(path, first_results, [replay], now=REPLAY + timedelta(hours=1))
    assert [(i.starts_at, i.result) for i in after.items] == [(REPLAY, "pending"), (START, "void")]
    final = run(path, [result(played_at=REPLAY)], [replay], now=REPLAY + timedelta(hours=4))
    assert [(i.odds, i.result) for i in final.items] == [(2.0, "won"), (1.55, "void")]
    assert len(load_history(path)) == 2


def test_a_graded_pick_is_not_recorded_again(tmp_path):
    path = tmp_path / "history.jsonl"
    run(path, [result()], [pick()])
    after = run(path, [], [pick(starts_at=REPLAY)], now=REPLAY)
    assert [(i.starts_at, i.result) for i in after.items] == [(START, "won")]


def test_summarize_boundary_is_inclusive():
    edge = item("won", 55.0, days_ago=30)
    assert summarize([edge], LATER).won == 1
    assert summarize([edge], LATER + timedelta(seconds=1)).won == 0


def test_winner_with_home_and_away_swapped_in_the_result():
    assert graded(pick(), [result(90, 100, home="Away", away="Home")]).result == "won"


@pytest.mark.parametrize("delay", [timedelta(minutes=5), timedelta(hours=12)])
def test_a_small_delay_is_the_same_game(tmp_path, delay):
    path = tmp_path / "history.jsonl"
    run(path, [], [pick()])
    delayed = pick(odds=2.0, starts_at=START + delay)
    after = run(path, [result(played_at=START + delay)], [delayed], now=START + delay + timedelta(hours=1))
    assert [(i.starts_at, i.odds, i.result) for i in after.items] == [(START, 1.55, "won")]


def test_a_lost_original_is_not_voided_by_the_replay(tmp_path):
    path = tmp_path / "history.jsonl"
    run(path, [], [pick()])
    after = run(path, [result(80, 90)], [pick(starts_at=REPLAY)], now=REPLAY + timedelta(hours=1))
    assert [(i.starts_at, i.result) for i in after.items] == [(REPLAY, "pending"), (START, "lost")]
