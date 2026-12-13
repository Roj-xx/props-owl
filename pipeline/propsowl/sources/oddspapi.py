"""Dota 2 schedule and odds from OddsPapi.

No client yet: it needs recorded fixtures first.

The client must:
- turn KeyError, TypeError, ValueError and AttributeError from parsing into SourceError (see opendota.py);
- spell team names as OpenDota does (the join is exact equality);
- drop suspended markets: a price of 1 or less fails the whole sport;
- give the real start time, with a UTC offset.
"""

import httpx

from propsowl.sources.types import Event, MarketQuote, SourceError


def fetch_dota(client: httpx.Client, api_key: str) -> tuple[list[Event], list[MarketQuote]]:
    raise SourceError("no client yet")
