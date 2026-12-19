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
ODDS_MARKETS = ("h2h",)
ODDS_REQUEST_COST = 1  # markets x regions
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
MARKET_WEIGHT = 0.85  # the rest is our rating: over eight NBA seasons the odds alone beat every rating (Manner, 2006-14)
ELO_START = 1500
# Dota and MLBB tuned on the first half of a year of series and checked on the second, the NBA on 2025-26
ELO_K = {"nba": 30, "football": 20, "dota2": 48, "mlbb": 48}
ELO_NEW_GAMES = 10  # a team's first results count double: nothing else is known about it yet
ELO_HOME_ADVANTAGE = {"nba": 45, "football": 50, "dota2": 0, "mlbb": 0}
MIN_GAMES = 5  # a team with fewer is never picked

# What gets published: only the best, and all of it goes on the record
BEST_MIN_CHANCE = 0.7
BEST_MIN_ODDS = 1.25  # a surer favourite pays too little to be worth listing
BEST_PICKS_A_DAY = 2  # match winners per site date
BEST_PROPS_A_DAY = 3  # player picks per site date, one per match; always "over" (picks._prop)
# Sportsbooks rarely offer less than this, and "over 0.5 assists" would flatter our record
PROP_MIN_LINE = {"points": 9.5, "rebounds": 3.5, "assists": 2.5, "threes": 1.5, "pra": 14.5}
PROP_MIN_MINUTES = 24  # on average over his last five games

# List sizes
MAX_REASONS = 3
LAST_GAMES = 10

# Source data kept in data/state/, and how far back each stats fetch asks
FIRST_FETCH_DAYS = {"nba": 30, "football": 60, "dota2": 7, "mlbb": 45}
REFETCH_DAYS = (2, 7)  # at least, at most: late results are caught, OpenDota stays cheap
HISTORY_GAMES = 45  # per team: for player picks 45 beat 20 and 82 on past games
HISTORY_MAX_DAYS = 365
NBA_SEASON_MONTH = 9  # nothing from before the last September is kept: a new season starts from nothing

# Player picks only: chance of over = sigmoid(a + b*logit(model's p)), which brings it to how often it came true.
# Printed by pipeline/scripts/fit_model.py, which also fits model/nba_weights.json; fitted 2026-12-19 on
# 2025-26 and 2026-27 to date, on regulars, at our line and the lines around it.
_POINTS = (-0.038, 1.004)
_COUNTS = (-0.02, 0.885)
PROP_CALIBRATION = {
    "points": _POINTS, "pra": _POINTS,
    "rebounds": _COUNTS, "assists": _COUNTS, "threes": _COUNTS,
}
