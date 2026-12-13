import httpx
import pytest
import respx

from propsowl.sources import http
from propsowl.sources.types import SourceError

URL = "https://example.test/x"


@pytest.fixture
def sleeps(monkeypatch):
    calls = []
    monkeypatch.setattr(http.time, "sleep", calls.append)
    return calls


@respx.mock
@pytest.mark.parametrize("status", [429, 500])
def test_retries_then_succeeds(sleeps, status):
    route = respx.get(URL).mock(side_effect=[httpx.Response(status), httpx.Response(200, json=[1])])
    with http.make_client() as client:
        assert http.get_json(client, URL) == [1]
    assert route.call_count == 2 and sleeps == [1]


@respx.mock
def test_500_after_retries_is_a_source_error_without_the_query(sleeps):
    route = respx.get(URL).respond(500)
    with http.make_client() as client, pytest.raises(SourceError) as error:
        http.get_json(client, URL, params={"apiKey": "secret"})
    assert route.call_count == 3
    assert "500" in str(error.value) and "secret" not in str(error.value)


@respx.mock
@pytest.mark.parametrize("answer", [
    {"return_value": httpx.Response(404)},
    {"return_value": httpx.Response(200, text="<html>")},
    {"side_effect": httpx.ReadTimeout("slow")},
])
def test_bad_answers_are_source_errors(answer):
    respx.get(URL).mock(**answer)
    with http.make_client() as client, pytest.raises(SourceError):
        http.get_json(client, URL)


@respx.mock
def test_paces_calls_to_a_rate_limited_host(sleeps):
    respx.get("https://api.opendota.com/api/x").respond(json=[])
    with http.make_client() as client:
        for _ in range(2):
            http.get_json(client, "https://api.opendota.com/api/x")
    assert len(sleeps) == 1 and 0 < sleeps[0] <= http.MIN_INTERVAL["api.opendota.com"] + 1e-6  # float clock maths


@respx.mock
@pytest.mark.parametrize("url", [
    "https://api.the-odds-api.com/v4/sports/basketball_nba/odds",
    "https://api.oddspapi.io/v4/fixtures",
])
def test_calls_that_cost_quota_are_not_retried(sleeps, url):
    route = respx.get(url).respond(500)
    with http.make_client() as client, pytest.raises(SourceError):
        http.get_json(client, url)
    assert route.call_count == 1
