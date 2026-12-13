"""Which sports each cron run covers, and when the next one is."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Literal, get_args

from propsowl import config
from propsowl.schema import Sport

CRONS = (config.CRON_NBA_ODDS, config.CRON_FOOTBALL_ODDS, config.CRON_STATS)
SPORTS: frozenset[Sport] = frozenset(get_args(Sport))
NO_FOOTBALL = SPORTS - {"football"}


@dataclass(frozen=True)
class Plan:
    odds: frozenset[Sport]
    stats: frozenset[Sport]


def plan_for(cron: str, utc_hour: int) -> Plan:
    if cron == config.CRON_NBA_ODDS:
        return Plan(frozenset({"nba"}), NO_FOOTBALL)
    if cron == config.CRON_FOOTBALL_ODDS:
        return Plan(frozenset({"football"}), SPORTS)
    if cron == config.CRON_STATS:
        # GitHub cron can start hours late: 22, 23 or 0-2 can only be the 21:07 slot
        late = utc_hour >= config.FOOTBALL_STATS_HOUR_UTC or utc_hour < 3
        stats = SPORTS if late else NO_FOOTBALL
        return Plan(frozenset(), stats)
    raise ValueError(f"unknown cron: {cron!r}")


def parse_manual(tasks: str) -> Plan:
    wanted: dict[str, set] = {"odds": set(), "stats": set()}
    for task in tasks.split(","):
        kind, _, sport = task.strip().partition(":")
        if kind not in wanted or sport not in SPORTS:
            raise ValueError(f"bad task: {task!r}")
        wanted[kind].add(sport)
    return Plan(frozenset(wanted["odds"]), frozenset(wanted["stats"]))


def next_run(sport: Sport, kind: Literal["odds", "stats"], now: datetime) -> datetime:
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    now = now.astimezone(timezone.utc)
    start = now.replace(hour=0, minute=config.CRON_MINUTE, second=0, microsecond=0)
    for offset in range(48):  # today and tomorrow cover every daily slot
        at = start + timedelta(hours=offset)
        if at <= now:
            continue
        for cron in CRONS:
            hours = cron.split()[1].split(",")
            if str(at.hour) in hours and sport in getattr(plan_for(cron, at.hour), kind):
                return at
    raise ValueError(f"no scheduled {kind} run for {sport}")
