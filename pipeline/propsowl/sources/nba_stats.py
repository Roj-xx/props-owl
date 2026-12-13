"""NBA results and box scores.

No client yet: it needs recorded fixtures first.

The client must:
- turn KeyError, TypeError, ValueError and AttributeError from parsing into SourceError (see opendota.py);
- spell team names as The Odds API does, in events, results and box scores (the join is exact equality);
- put the real start time, with a UTC offset, in played_at: a bare date misses the 12 h match window;
- give a row for every player who played, or their props are graded void.
"""

from datetime import date

import httpx

from propsowl.sources.types import PlayerGame, SourceError, TeamResult


def fetch_recent(client: httpx.Client, since: date) -> tuple[list[TeamResult], list[PlayerGame]]:
    raise SourceError("no client yet")
