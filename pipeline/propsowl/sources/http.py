"""Shared HTTP for every source: timeout, retries, per-host pacing, one error type."""

import functools
import time

import httpx

from propsowl.sources.types import SourceError

TIMEOUT = 20
RETRIES = 2
MIN_INTERVAL = {  # seconds between calls, from each free tier's limit
    "api.opendota.com": 1.05,  # 60 a minute
    "api.balldontlie.io": 12.5,  # 5 a minute
    "v3.football.api-sports.io": 6.5,  # 10 a minute
    "api.oddspapi.io": 0.6,
}


def _rate_limit_wait(response: httpx.Response, attempt: int) -> float:
    """What the host asks for (Retry-After), else 20 s then 40 s; never more than a minute."""
    try:
        asked = float(response.headers["Retry-After"])
    except (KeyError, ValueError):
        asked = 20 * (attempt + 1)
    return min(max(asked, 1), 65)


class _Polite(httpx.HTTPTransport):
    def __init__(self):
        super().__init__(retries=RETRIES)  # httpx's own retries cover connection failures only
        self._last: dict[str, float] = {}

    def handle_request(self, request):
        host = request.url.host
        # each attempt at these is paid for or counts against a small quota
        costly = host == "api.oddspapi.io" or (
            host == "api.the-odds-api.com" and request.url.path.endswith("/odds"))
        for attempt in range(RETRIES + 1):
            wait = self._last.get(host, float("-inf")) + MIN_INTERVAL.get(host, 0) - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self._last[host] = time.monotonic()
            response = super().handle_request(request)
            retry = response.status_code == 429 or response.status_code >= 500
            if not retry or costly or attempt == RETRIES:
                return response
            response.close()
            # a rate limit is a window of a minute: waiting a second or two would only be refused again
            time.sleep(_rate_limit_wait(response, attempt) if response.status_code == 429 else 2**attempt)


def readable(source: str):
    """A body that does not have the expected shape is that source's error, not a crash."""

    def wrap(fetch):
        @functools.wraps(fetch)
        def safe(*args, **kwargs):
            try:
                return fetch(*args, **kwargs)
            except (KeyError, IndexError, TypeError, ValueError, AttributeError) as e:
                raise SourceError(f"{source}: unreadable body ({type(e).__name__}: {e})") from None

        return safe

    return wrap


def make_client() -> httpx.Client:
    return httpx.Client(timeout=TIMEOUT, transport=_Polite(), headers={"User-Agent": "propsowl"})


def get(client: httpx.Client, url: str, **kwargs) -> httpx.Response:
    """A 2xx response, or SourceError. Messages carry no query string: keys travel there."""
    where = url.split("?")[0]
    try:
        response = client.get(url, **kwargs)
    except httpx.HTTPError as e:
        raise SourceError(f"{where}: {type(e).__name__}") from None
    if not response.is_success:
        raise SourceError(f"{where}: HTTP {response.status_code}")
    return response


def get_json(client: httpx.Client, url: str, **kwargs):
    response = get(client, url, **kwargs)
    try:
        return response.json()
    except ValueError:
        raise SourceError(f"{url.split('?')[0]}: body is not JSON") from None
