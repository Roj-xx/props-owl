"""MLBB schedule and results from PandaScore.

No client yet: it needs recorded fixtures first.

The client must:
- turn KeyError, TypeError, ValueError and AttributeError from parsing into SourceError (see opendota.py);
- spell team names as this source's own schedule does, in events, results and box scores (the join is exact equality);
- put the real start time, with a UTC offset, in played_at: a bare date misses the 12 h match window;
- give one result per series, scored in maps won.
"""

from datetime import date

import httpx

from propsowl.sources.types import Event, SourceError, TeamResult


def fetch_mlbb(client: httpx.Client, token: str, since: date) -> tuple[list[Event], list[TeamResult]]:
    raise SourceError("no client yet")
