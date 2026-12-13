"""Football results and player stats from API-Football.

No client yet: it needs recorded fixtures first.
"""

from datetime import date

import httpx

from propsowl.sources.types import PlayerGame, SourceError, TeamResult


def fetch_recent(client: httpx.Client, api_key: str, since: date, max_requests: int = 25) -> tuple[list[TeamResult], list[PlayerGame]]:
    raise SourceError("no client yet")
