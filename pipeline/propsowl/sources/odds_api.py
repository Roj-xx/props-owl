"""Upcoming events and odds from The Odds API. Its team names are the reference spelling.

One quote per event and market: the median price across bookmakers, totals at their most usual line.
"""

from collections import Counter
from datetime import datetime, timezone
from statistics import median

import httpx

from propsowl import config
from propsowl.sources.http import get, readable
from propsowl.sources.types import Event, MarketQuote

API = "https://api.the-odds-api.com/v4/sports"


def _sport(sport_key: str) -> str:
    return "nba" if sport_key == config.SPORT_KEY_NBA else "football"


@readable("The Odds API")
def fetch_events(client: httpx.Client, api_key: str, sport_key: str) -> list[Event]:
    body = get(client, f"{API}/{sport_key}/events", params={"apiKey": api_key}).json()
    sport = _sport(sport_key)
    return [
        Event(f"{sport}-{e['id']}", sport, e["sport_title"], datetime.fromisoformat(e["commence_time"]),
              e["home_team"], e["away_team"], None)
        for e in body
    ]


@readable("The Odds API")
def fetch_odds(client: httpx.Client, api_key: str, sport_key: str) -> tuple[list[MarketQuote], int | None]:
    response = get(client, f"{API}/{sport_key}/odds", params={
        "apiKey": api_key, "regions": config.ODDS_REGIONS, "oddsFormat": config.ODDS_FORMAT,
        "markets": ",".join(config.ODDS_MARKETS),
    })
    now = datetime.now(timezone.utc)
    quotes = []
    for event in response.json():
        event_id = f"{_sport(sport_key)}-{event['id']}"
        names = {event["home_team"]: "home", event["away_team"]: "away", "Draw": "draw",
                 "Over": "over", "Under": "under"}
        h2h, totals = [], []
        for book in event["bookmakers"]:
            for market in book["markets"]:
                prices = {names[o["name"]]: o["price"] for o in market["outcomes"]}
                if not all(p > 1 for p in prices.values()):
                    continue  # suspended
                if market["key"] == "h2h":
                    h2h.append(prices)
                elif market["key"] == "totals":
                    totals.append((market["outcomes"][0]["point"], prices))
        if h2h:
            quotes.append(MarketQuote(event_id, "h2h", _median(h2h), None, now))
        if totals:
            usual = Counter(line for line, _ in totals)
            line = min(usual, key=lambda x: (-usual[x], x))
            at_line = [prices for x, prices in totals if x == line]
            quotes.append(MarketQuote(event_id, "totals", _median(at_line), line, now))
    remaining = response.headers.get("x-requests-remaining")
    return quotes, None if remaining is None else int(float(remaining))


def _median(books: list[dict]) -> dict[str, float]:
    # only books quoting the full set, so a two-way price never mixes into a three-way one
    keys = max((set(b) for b in books), key=len)
    full = [b for b in books if set(b) == keys]
    return {k: round(median(b[k] for b in full), 3) for k in keys}
