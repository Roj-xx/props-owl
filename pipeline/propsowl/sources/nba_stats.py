"""NBA results and box scores.

No client yet: it needs recorded fixtures first.
"""

from datetime import date

import httpx

from propsowl.sources.types import PlayerGame, SourceError, TeamResult


def fetch_recent(client: httpx.Client, since: date) -> tuple[list[TeamResult], list[PlayerGame]]:
    raise SourceError("no client yet")
