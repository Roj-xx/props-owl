"""Tier 1 Dota 2 schedule and match-winner odds from OddsPapi (Pinnacle).

The free plan is 250 requests a month. One fetch is at most two (fixtures, then all their
tournaments at once), and run.py spaces the fetches out.
"""

from datetime import datetime, timedelta, timezone

import httpx

from propsowl.sources.http import get, readable
from propsowl.sources.opendota import NOT_TIER1, TIER1
from propsowl.sources.types import Event, MarketQuote

API = "https://api.oddspapi.io/v4"
BOOK = "pinnacle+30"
DOTA = 16
WINNER = "161"  # match winner; outcome 161 is participant 1, 162 participant 2
# a match's usual maps total says how long the series is; a Bo2 or Bo1 has none
BEST_OF_BY_LINE = {2.5: 3, 3.5: 5, 4.5: 5}


@readable("OddsPapi")
def fetch_dota(client: httpx.Client, api_key: str) -> tuple[list[Event], list[MarketQuote]]:
    today = datetime.now(timezone.utc).date()
    fixtures = get(client, f"{API}/fixtures", params={
        "apiKey": api_key, "sportId": DOTA, "from": today.isoformat(),
        "to": (today + timedelta(days=9)).isoformat(),
    }).json()
    tier1 = [
        f for f in fixtures
        if f["statusId"] == 0 and TIER1.search(f["tournamentName"]) and not NOT_TIER1.search(f["tournamentName"])
    ]
    tournaments = list(dict.fromkeys(str(f["tournamentId"]) for f in tier1 if f["hasOdds"]))[:5]
    odds = {}
    if tournaments:
        body = get(client, f"{API}/odds-by-tournaments", params={
            "apiKey": api_key, "tournamentIds": ",".join(tournaments), "bookmaker": BOOK,
        }).json()
        odds = {row["fixtureId"]: row["bookmakerOdds"].get(BOOK) for row in body}

    now = datetime.now(timezone.utc)
    events, quotes = [], []
    for f in tier1:
        event_id = f"dota2-{f['fixtureId']}"
        book = odds.get(f["fixtureId"])
        markets = book["markets"] if book and not book["suspended"] else {}
        events.append(Event(
            event_id, "dota2", f["tournamentName"], datetime.fromisoformat(f["startTime"]),
            f["participant1Name"].strip(), f["participant2Name"].strip(), _best_of(markets),
        ))
        winner = markets.get(WINNER)
        if winner and winner["marketActive"]:
            sides = {side: winner["outcomes"].get(oid, {}).get("players", {}).get("0")
                     for side, oid in (("home", WINNER), ("away", "162"))}
            if all(p and p["active"] and p["price"] > 1 for p in sides.values()):
                prices = {side: p["price"] for side, p in sides.items()}
                quotes.append(MarketQuote(event_id, "h2h", prices, None, now))
    return events, quotes


def _best_of(markets: dict) -> int | None:
    for market in markets.values():
        if not market["bookmakerMarketId"].endswith("/0/totals"):
            continue  # map totals count kills
        outcome = next(iter(market["outcomes"].values()))["players"]["0"]
        line = float(outcome["bookmakerOutcomeId"].split("/")[0])
        if outcome["mainLine"] and line in BEST_OF_BY_LINE:
            return BEST_OF_BY_LINE[line]
    return None
