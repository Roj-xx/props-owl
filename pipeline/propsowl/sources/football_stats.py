"""Football results and player stats from API-Football.

No client yet: it needs recorded fixtures first.

fetch_recent returns (results, games, resume_from). The client must:
- turn KeyError, TypeError, ValueError and AttributeError from parsing into SourceError (see opendota.py);
- spell team names as The Odds API does, in events, results and box scores (the join is exact equality);
- put the real start time, with a UTC offset, in played_at: a bare date misses the 12 h match window;
- return the results of the whole window, and spend requests on box scores oldest fixture first;
- skip box scores whose event_id is in `have` (so build event_id from the fixture id alone);
- return a box score only when complete (both teams): it is not fetched again;
- stop at max_requests, or when the remaining-requests header reaches 0 (the free day is 100), and
  return as resume_from the date of the oldest fixture still without its box score. Return None
  when nothing was left out. Do not raise for hitting the cap, or the window never shrinks.
"""

from datetime import date

import httpx

from propsowl.sources.types import PlayerGame, SourceError, TeamResult


def fetch_recent(
    client: httpx.Client, api_key: str, since: date, max_requests: int = 25, have: set[str] = frozenset()
) -> tuple[list[TeamResult], list[PlayerGame], date | None]:
    raise SourceError("no client yet")
