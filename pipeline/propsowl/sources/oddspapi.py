"""Dota 2 schedule and odds from OddsPapi.

No client yet: it needs recorded fixtures first.
"""

import httpx

from propsowl.sources.types import Event, MarketQuote, SourceError


def fetch_dota(client: httpx.Client, api_key: str) -> tuple[list[Event], list[MarketQuote]]:
    raise SourceError("no client yet")
