"""The JSON contract between the data job and the site."""

from datetime import datetime, timezone
from typing import Annotated, Literal

from pydantic import AfterValidator, AwareDatetime, BaseModel, ConfigDict, Field

from propsowl import config

# Naive datetimes are rejected; other offsets are converted, so output always ends in Z.
UtcDatetime = Annotated[AwareDatetime, AfterValidator(lambda d: d.astimezone(timezone.utc))]
Probability = Annotated[float, Field(ge=0, le=1)]

Sport = Literal["nba", "football", "dota2", "mlbb"]


class Contract(BaseModel):
    model_config = ConfigDict(validate_assignment=True)


class Reason(Contract):
    code: Literal[
        "form_last10", "home_advantage", "rating_edge", "market_value",
        "opp_defense", "minutes", "recent_avg", "teammates_out",
    ]
    params: dict[str, str | int | float]


class Pick(Contract):
    id: str  # f"{sport}-{event_id}-{market}"
    sport: Sport
    league: str
    event_id: str
    starts_at: UtcDatetime
    home: str
    away: str
    best_of: int | None
    market: Literal["winner", "total", "btts", "series_score", "maps_total"]
    selection: str
    line: float | None
    our_prob: Probability
    odds: float | None
    odds_at: UtcDatetime | None
    implied_prob: Probability | None  # devigged
    reasons: list[Reason] = Field(max_length=config.MAX_REASONS)
    best: bool = False  # default: picks from before only the best few went out

    @property
    def chance(self) -> float:
        return self.our_prob


class NormalDist(Contract):
    kind: Literal["normal"]
    mean: float
    sd: float


class PoissonDist(Contract):
    kind: Literal["poisson"]
    lam: float


class Calibration(Contract):
    """Chance of over = sigmoid(a + b*logit(p)), p being what `dist` gives. a=0, b=1 changes nothing."""

    a: float
    b: float


class Prop(Contract):
    id: str  # f"{sport}-{event_id}-{player_slug}-{stat}"
    sport: Sport
    event_id: str
    starts_at: UtcDatetime
    player: str
    team: str
    opponent: str
    stat: Literal["points", "rebounds", "assists", "threes", "pra", "anytime_goal", "kills"]
    projection: float
    line: float
    side: Literal["over", "under"]
    p_side: Probability
    dist: NormalDist | PoissonDist = Field(discriminator="kind")
    cal: Calibration = Calibration(a=0.0, b=1.0)  # default: props frozen before calibration
    last10: list[float] = Field(max_length=config.LAST_GAMES)  # oldest -> newest
    sample: int
    reasons: list[Reason] = Field(max_length=config.MAX_REASONS)
    best: bool = False

    @property
    def chance(self) -> float:
        return self.p_side


class SportMeta(Contract):
    odds_updated_at: UtcDatetime | None
    stats_updated_at: UtcDatetime | None
    next_odds_at: UtcDatetime | None
    next_stats_at: UtcDatetime | None
    status: Literal["ok", "skipped_budget", "skipped_no_games", "unavailable", "error"]


class Meta(Contract):
    generated_at: UtcDatetime
    timezone: Literal["Asia/Manila"]
    sports: dict[Sport, SportMeta]
    odds_credits_remaining: int | None
    odds_credits_used_this_run: int


class RecordItem(Contract):
    pick_id: str
    kind: Literal["pick", "prop"]
    sport: Sport
    label: str
    starts_at: UtcDatetime
    odds: float | None
    result: Literal["won", "lost", "void", "pending"]
    profit_100: float | None
    best: bool = False


class RecordSummary(Contract):
    picks: int
    won: int
    lost: int
    void: int
    hit_rate: float | None
    profit_100: float


class RecordFile(Contract):
    """The last 30 days, split: player picks are graded on our own line, so they must not prop up the rest."""

    matches_30d: RecordSummary
    players_30d: RecordSummary
    before_30d: RecordSummary  # everything from before only the best few went out
    items: list[RecordItem]


class PicksFile(Contract):
    picks: list[Pick]


class PropsFile(Contract):
    props: list[Prop]


class PendingFile(Contract):  # data/pending.json
    picks: list[Pick]
    props: list[Prop]


class HistoryLine(Contract):  # one per line in data/history.jsonl
    item: RecordItem
    frozen: Pick | Prop
