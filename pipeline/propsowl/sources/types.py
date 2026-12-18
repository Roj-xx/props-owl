"""Shapes every data source returns.

Validated when built: a value that could not be read back from data/state/ raises ValidationError
inside the fetch, so only that sport fails and nothing bad is stored.
"""

from typing import Annotated, Literal

from pydantic import AwareDatetime, ConfigDict, Field
from pydantic.dataclasses import dataclass

from propsowl.schema import Sport

Price = Annotated[float, Field(gt=1)]  # decimal odds; 0 would divide by zero in devig
_record = dataclass(frozen=True, config=ConfigDict(allow_inf_nan=False))  # NaN is written as null


@_record
class Event:
    id: str
    sport: Sport
    league: str
    starts_at: AwareDatetime
    home: str
    away: str
    best_of: int | None


@_record
class MarketQuote:
    event_id: str
    market: Literal["h2h", "totals"]
    outcomes: dict[str, Price]
    line: float | None
    fetched_at: AwareDatetime


@_record
class TeamResult:
    event_id: str
    sport: Sport
    league: str
    played_at: AwareDatetime
    home: str
    away: str
    home_score: float | None
    away_score: float | None
    status: Literal["final", "postponed", "cancelled"]


@_record
class PlayerGame:
    player: str
    team: str
    opponent: str
    event_id: str
    played_at: AwareDatetime
    home: bool
    minutes: float | None
    stats: dict[str, float]


class SourceError(Exception):
    pass


class PlanLimit(SourceError):
    """The provider's plan does not cover what we asked for: not a fault, so not an error on the site."""
