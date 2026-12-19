import tomllib
from datetime import datetime, timedelta, timezone

import pytest

from propsowl.schedule import CRONS, Plan, catchup_plan, next_run, parse_manual, plan_for
from propsowl.schema import Meta, SportMeta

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
    assert parse_manual("odds:nba, stats:football") == Plan(frozenset({"nba"}), frozenset({"football"}), manual=True)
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


def _meta(now, **sports):
    base = dict(odds_updated_at=now, stats_updated_at=now, next_odds_at=None, next_stats_at=None, status="ok")
    return Meta(generated_at=now, timezone="Asia/Manila", odds_credits_remaining=300, odds_credits_used_this_run=0,
                sports={s: SportMeta(**{**base, **over}) for s, over in sports.items()})


def test_catchup_runs_nothing_when_fresh():
    now = utc(13, 12)
    meta = _meta(now - timedelta(hours=1), nba={}, dota2={}, mlbb={})
    assert catchup_plan(meta, now) == Plan(frozenset(), frozenset())


def test_catchup_runs_what_is_overdue_and_never_more():
    now = utc(13, 12)
    old = now - timedelta(hours=7)
    meta = _meta(now, nba=dict(odds_updated_at=old, stats_updated_at=old), dota2={}, mlbb=dict(stats_updated_at=old))
    assert catchup_plan(meta, now) == Plan(frozenset({"nba"}), frozenset({"nba", "mlbb"}))
    assert catchup_plan(None, now) == Plan(frozenset(), frozenset())


@pytest.mark.parametrize("status", ["unavailable", "error", "skipped_budget", "skipped_no_games"])
def test_catchup_leaves_a_sport_alone_when_asking_again_would_only_repeat_the_answer(status):
    now = utc(13, 12)
    old = now - timedelta(hours=30)
    plan = catchup_plan(_meta(now, nba=dict(odds_updated_at=old, stats_updated_at=now, status=status)), now)
    assert plan.odds == frozenset()
    assert plan.stats == frozenset()


def test_catchup_still_refreshes_stats_when_only_the_odds_were_skipped():
    now = utc(13, 12)
    old = now - timedelta(hours=9)
    plan = catchup_plan(_meta(now, nba=dict(odds_updated_at=old, stats_updated_at=old, status="skipped_budget")), now)
    assert plan == Plan(frozenset(), frozenset({"nba"}))


def test_the_workflow_runs_exactly_the_crons_the_code_knows():
    from propsowl import config

    text = (config.ROOT / ".github" / "workflows" / "refresh.yml").read_text(encoding="utf-8")
    for cron in (config.CRON_NBA_ODDS, config.CRON_FOOTBALL_ODDS, config.CRON_STATS, config.CRON_CATCHUP):
        assert f"- cron: '{cron}'" in text
    assert text.count("- cron:") == 4
    assert f'"$SLOT" = "{config.CRON_CATCHUP}"' in text
    assert text.count("SLOT: ${{ github.event.schedule || inputs.slot }}") == 2

    timer = tomllib.loads((config.ROOT / "timer" / "wrangler.toml").read_text(encoding="utf-8"))
    assert timer["triggers"]["crons"] == list(CRONS)
