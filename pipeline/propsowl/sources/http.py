"""Shared HTTP for every source: timeout, retries, per-host pacing, one error type."""

import time

import httpx

from propsowl.sources.types import SourceError

TIMEOUT = 20
RETRIES = 2
MIN_INTERVAL = {"api.opendota.com": 1.05}  # seconds between calls; free tier is 60 a minute


class _Polite(httpx.HTTPTransport):
    def __init__(self):
        super().__init__(retries=RETRIES)  # httpx's own retries cover connection failures only
        self._last: dict[str, float] = {}

    def handle_request(self, request):
        host = request.url.host
        for attempt in range(RETRIES + 1):
            wait = self._last.get(host, float("-inf")) + MIN_INTERVAL.get(host, 0) - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self._last[host] = time.monotonic()
            response = super().handle_request(request)
            retry = response.status_code == 429 or response.status_code >= 500
            if not retry or attempt == RETRIES:
                return response
            response.close()
            time.sleep(2**attempt)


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
