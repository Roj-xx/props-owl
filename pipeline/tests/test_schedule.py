from datetime import datetime, timedelta, timezone

import pytest

from propsowl.schedule import Plan, next_run, parse_manual, plan_for

ALL = {"nba", "football", "dota2", "mlbb"}
NO_FOOTBALL = ALL - {"football"}


def utc(*args):
    return datetime(2026, 12, *args, tzinfo=timezone.utc)


def test_plan_for():
    assert plan_for("7 13,16,23 * * *", 13) == Plan(frozenset({"nba"}), frozenset(NO_FOOTBALL))
    assert plan_for("7 0,8,14 * * *", 8) == Plan(frozenset({"football"}), frozenset(ALL))
    assert plan_for("7 3,6,9,12,15,18,21 * * *", 21) == Plan(frozenset(), frozenset(ALL))
    assert plan_for("7 3,6,9,12,15,18,21 * * *", 15) == Plan(frozenset(), frozenset(NO_FOOTBALL))
    with pytest.raises(ValueError):
        plan_for("0 * * * *", 0)


def test_parse_manual():
    assert parse_manual("odds:nba, stats:football") == Plan(frozenset({"nba"}), frozenset({"football"}))
    for bad in ("", "odds", "odds:nhl", "news:nba"):
        with pytest.raises(ValueError):
            parse_manual(bad)


def test_next_run():
    assert next_run("nba", "odds", utc(13, 16, 30)) == utc(13, 23, 7)
    assert next_run("football", "odds", utc(13, 23, 30)) == utc(14, 0, 7)
    assert next_run("nba", "odds", utc(13, 16, 7)) == utc(13, 23, 7)  # strictly after now
    assert next_run("football", "stats", utc(13, 14, 30)) == utc(13, 21, 7)
    assert next_run("mlbb", "stats", utc(13, 0, 30)) == utc(13, 3, 7)
    manila = utc(14, 0, 30).astimezone(timezone(timedelta(hours=8)))
    assert next_run("nba", "stats", manila) == utc(14, 3, 7)
    with pytest.raises(ValueError):
        next_run("dota2", "odds", utc(13, 0))  # esports have no odds slot


@pytest.mark.parametrize("hour", [22, 23, 0])
def test_late_football_stats_slot_still_runs_football(hour):
    assert plan_for("7 3,6,9,12,15,18,21 * * *", hour).stats == frozenset(ALL)


def test_next_run_rejects_naive_datetimes():
    with pytest.raises(ValueError):
        next_run("nba", "stats", datetime(2026, 12, 13, 14, 0))
