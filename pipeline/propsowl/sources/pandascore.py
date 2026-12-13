"""MLBB schedule and results from PandaScore.

No client yet: it needs recorded fixtures first.
"""

from datetime import date

import httpx

from propsowl.sources.types import Event, SourceError, TeamResult


def fetch_mlbb(client: httpx.Client, token: str, since: date) -> tuple[list[Event], list[TeamResult]]:
    raise SourceError("no client yet")
