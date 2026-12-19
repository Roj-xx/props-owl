"""Every constant from the plan's Global Constraints. No logic here."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "data" / "schema"

TIMEZONE = "Asia/Manila"

# Refresh slots: GitHub cron strings, UTC (PHT = UTC+8).
CRON_MINUTE = 7
CRON_NBA_ODDS = "7 13,16,23 * * *"
CRON_FOOTBALL_ODDS = "7 0,8,14 * * *"
CRON_STATS = "7 3,6,9,12,15,18,21 * * *"
CRON_CATCHUP = "37 * * * *"  # hourly watchdog: runs only what is overdue (GitHub drops or delays scheduled runs)
STATS_OVERDUE_HOURS = 4  # the slowest slot gap is 3 h
ODDS_OVERDUE_HOURS = 6  # NBA odds slots are 3-14 h apart; this caps catch-up paid calls near 4 a day
ODDS_MIN_GAP_HOURS = 2.5  # no scheduled or catch-up paid call within this of the last one, per sport
FOOTBALL_STATS_HOUR_UTC = 21  # the only CRON_STATS hour that also runs football stats
API_FOOTBALL_MAX_REQUESTS_PER_RUN = 25

# The Odds API
ODDS_REGIONS = "eu"
ODDS_FORMAT = "decimal"
ODDS_MARKETS = ("h2h", "totals")
ODDS_REQUEST_COST = 2  # markets x regions
ODDS_BUDGET_FLOOR = 100  # skip when remaining - cost < floor
ODDS_EVENTS_WINDOW_HOURS = 36
ODDS_BLIND_CALLS = 2  # per sport and month, while the balance is unknown
SPORT_KEY_NBA = "basketball_nba"
SPORT_KEY_EPL = "soccer_epl"
SPORT_KEY_UCL = "soccer_uefa_champs_league"

STALE_AFTER_MINUTES = 60

# OddsPapi's free plan is 250 requests a month and one fetch is up to 2: at most 3 fetches a day
ODDSPAPI_MIN_HOURS = 7.5

BOX_STALE_DAYS = 3  # NBA box scores arrive about a day after the game

# Model
MARKET_WEIGHT = 0.7
VALUE_MARGIN = 0.03
ELO_K = 20
ELO_START = 1500
ELO_HOME_ADVANTAGE = {"nba": 60, "football": 50, "dota2": 0, "mlbb": 0}

# List sizes
MAX_REASONS = 3
LAST_GAMES = 10
MIN_PROP_SAMPLE = 5  # fewer games than this: low confidence, not in props of the day
MAX_PROPS_PER_MATCH = 5
MAX_PROPS_PER_EVENT = 12  # published per match, so the site and the track record stay readable
PROPS_OF_DAY_COUNT = 8

# Source data kept in data/state/, and how far back each stats fetch asks
FIRST_FETCH_DAYS = {"nba": 30, "football": 60, "dota2": 7, "mlbb": 45}
REFETCH_DAYS = (2, 7)  # at least, at most: late results are caught, OpenDota stays cheap
HISTORY_GAMES = 20  # per team; covers the last-10 lists
HISTORY_MAX_DAYS = 365

# Player props only: chance of over = sigmoid(a + b*logit(model's p)). The raw model was overconfident.
# NBA pairs are printed by pipeline/scripts/fit_model.py, which also fits model/nba_weights.json; fitted
# 2026-12-13 on 2025-26 and 2026-27 to date. A stat not listed is left as it is (kills had too few past
# games to fit; goals were not fitted).
_POINTS = (-0.153, 0.632)
_COUNTS = (-0.1, 0.833)
PROP_CALIBRATION = {
    "points": _POINTS, "pra": _POINTS,
    "rebounds": _COUNTS, "assists": _COUNTS, "threes": _COUNTS,
}
