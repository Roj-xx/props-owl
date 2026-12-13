"""Upcoming events and odds from The Odds API.

No client yet: it needs recorded fixtures first.

The client must:
- turn KeyError, TypeError, ValueError and AttributeError from parsing into SourceError (see opendota.py);
- always return the x-requests-remaining header from fetch_odds, and test for it: without it
  paid calls stop after config.ODDS_BLIND_CALLS;
- use this source's team names as the reference spelling: stats clients map to it;
- drop suspended markets: a price of 1 or less fails the whole sport;
- give the real start time, with a UTC offset.
"""

import httpx

from propsowl.sources.types import Event, MarketQuote, SourceError


def fetch_events(client: httpx.Client, api_key: str, sport_key: str) -> list[Event]:
    raise SourceError("no client yet")


def fetch_odds(client: httpx.Client, api_key: str, sport_key: str) -> tuple[list[MarketQuote], int | None]:
    raise SourceError("no client yet")
