"""Shapes every data source returns."""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

from propsowl.schema import Sport


@dataclass(frozen=True)
class Event:
    id: str
    sport: Sport
    league: str
    starts_at: datetime
    home: str
    away: str
    best_of: int | None


@dataclass(frozen=True)
class MarketQuote:
    event_id: str
    market: Literal["h2h", "totals"]
    outcomes: dict[str, float]
    line: float | None
    fetched_at: datetime


@dataclass(frozen=True)
class TeamResult:
    event_id: str
    sport: Sport
    league: str
    played_at: datetime
    home: str
    away: str
    home_score: float | None
    away_score: float | None
    status: Literal["final", "postponed", "cancelled"]


@dataclass(frozen=True)
class PlayerGame:
    player: str
    team: str
    opponent: str
    event_id: str
    played_at: datetime
    home: bool
    minutes: float | None
    stats: dict[str, float]


class SourceError(Exception):
    pass
