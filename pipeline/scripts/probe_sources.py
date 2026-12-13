"""Call each data source once, save a trimmed raw response as a fixture, print a summary.

Usage: uv run --project pipeline python pipeline/scripts/probe_sources.py [--only opendota,nba_stats] [--overwrite]
Sources whose key is missing are skipped. Key values are never printed or saved.
"""

import argparse
import json
import os
import re
import time
from datetime import date, timedelta
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "pipeline" / "tests" / "fixtures"
MAX_ITEMS = 50
# a generic client: no names or emails in any request
BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
NBA_HEADERS = {
    "User-Agent": BROWSER,
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://www.nba.com/",
    "Origin": "https://www.nba.com",
    "x-nba-stats-origin": "stats",
    "x-nba-stats-token": "true",
}


def load_env(path: Path = ROOT / ".env") -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        name, sep, value = line.strip().partition("=")
        value = value.strip().strip("\"'")
        if sep and value and not name.startswith("#"):
            os.environ.setdefault(name.strip(), value)


def scrub(text: str) -> str:
    text = re.sub(r"(?i)(apikey|api_key|token)=[^&\s\"']+", r"\1=***", text)
    for name, value in os.environ.items():
        if value and name.endswith(("_KEY", "_TOKEN")):
            text = text.replace(value, "***")
    return text


def trim(data):
    if isinstance(data, list):
        return [trim(x) for x in data[:MAX_ITEMS]]
    if isinstance(data, dict):
        return {k: trim(v) for k, v in data.items()}
    return data


class Probe:
    def __init__(self, overwrite=False):
        self.overwrite = overwrite
        self.client = httpx.Client(timeout=30, headers={"User-Agent": "propsowl"})
        self.rows = []

    def get(self, source, name, url, shape=lambda d: d, **kwargs):
        """One call. Returns the body, or None if it failed. A saved fixture means no call at all."""
        path = FIXTURES / source / f"{name}.json"
        if path.exists() and not self.overwrite:  # quotas are small: never pay twice
            self.rows.append((source, name, "saved", "-", ""))
            return json.loads(path.read_text(encoding="utf-8"))
        time.sleep(13 if "balldontlie" in url else 1.5)  # free tiers: balldontlie is 5 a minute  # well inside every free tier's per-minute limit
        try:
            r = self.client.get(url, **kwargs)
        except httpx.HTTPError as e:
            self.rows.append((source, name, type(e).__name__, "-", ""))
            return None
        limits = " ".join(
            f"{k}={v}" for k, v in r.headers.items() if re.search("rate|limit|remaining|requests", k, re.I)
        )
        try:
            body = r.json()
        except ValueError:
            body = None
        # API-Football answers 200 with an "errors" object when the plan refuses the query
        errors = body.get("errors") if isinstance(body, dict) else None
        if errors:
            print(f"{source}/{name}: {scrub(json.dumps(errors))[:300]}")
        if body is None or not r.is_success or errors:
            self.rows.append((source, name, r.status_code, "-", limits))
            print(f"{source}/{name}: {scrub(r.text[:300])}")
            return None
        rows = body if isinstance(body, list) else next((v for v in body.values() if isinstance(v, list)), [])
        self.rows.append((source, name, r.status_code, len(rows), limits))
        path.parent.mkdir(parents=True, exist_ok=True)
        text = json.dumps(trim(shape(body)), ensure_ascii=False, indent=1)
        path.write_text(scrub(text) + "\n", encoding="utf-8")
        return body


def odds_api(p, key):
    base = "https://api.the-odds-api.com/v4/sports"
    p.get("odds_api", "sports", base, params={"apiKey": key})
    events = {
        short: p.get("odds_api", f"events_{short}", f"{base}/{sport}/events", params={"apiKey": key})
        for short, sport in (("nba", "basketball_nba"), ("epl", "soccer_epl"),
                             ("ucl", "soccer_uefa_champs_league"))
    }
    for sport, short in (("basketball_nba", "nba"), ("soccer_epl", "epl")):
        if events[short]:
            params = {"apiKey": key, "regions": "eu", "markets": "h2h,totals", "oddsFormat": "decimal"}
            p.get("odds_api", f"odds_{short}", f"{base}/{sport}/odds", params=params)


def balldontlie(p, key):
    since = (date.today() - timedelta(days=7)).isoformat()
    for name in ("games", "stats"):
        p.get(
            "nba_stats", f"balldontlie_{name}", f"https://api.balldontlie.io/v1/{name}",
            params={"start_date": since, "per_page": MAX_ITEMS}, headers={"Authorization": key},
        )


def api_football(p, key):
    base, headers = "https://v3.football.api-sports.io", {"x-apisports-key": key}
    # /status does not count against the day; it names the account holder, which is not saved
    p.get("football_stats", "status", f"{base}/status", headers=headers,
          shape=lambda b: {**b, "response": {k: v for k, v in b["response"].items() if k != "account"}})
    season = date.today().year - (date.today().month < 7)
    window = {"from": (date.today() - timedelta(days=7)).isoformat(), "to": date.today().isoformat()}
    fixtures = p.get("football_stats", "fixtures", f"{base}/fixtures", headers=headers,
                     params={"league": 39, "season": season, **window})
    if fixtures is None:  # refused: which season does the free plan still give?
        fixtures = p.get("football_stats", "fixtures_old", f"{base}/fixtures", headers=headers,
                         params={"league": 39, "season": 2024, "from": "2024-12-01", "to": "2024-12-09"})
    done = [f for f in (fixtures or {}).get("response", []) if f["fixture"]["status"]["short"] == "FT"]
    if done:
        p.get("football_stats", "players", f"{base}/fixtures/players", headers=headers,
              params={"fixture": done[0]["fixture"]["id"]})


def nba_cdn(p, _key):
    base = "https://cdn.nba.com/static/json"
    headers = {"User-Agent": BROWSER, "Referer": "https://www.nba.com/", "Origin": "https://www.nba.com"}
    today = date.today().isoformat()

    def around_today(body):
        days = body["leagueSchedule"]["gameDates"]
        def iso(day):
            month, dom, year = day["gameDate"].split()[0].split("/")
            return f"{year}-{int(month):02}-{int(dom):02}"
        past = [d for d in days if iso(d) < today][-3:]
        coming = [d for d in days if iso(d) >= today][:2]
        return {"leagueSchedule": {**body["leagueSchedule"], "gameDates": past + coming}}

    schedule = p.get("nba_stats", "schedule", f"{base}/staticData/scheduleLeagueV2.json",
                     headers=headers, shape=around_today)
    if not schedule:
        return
    done = [g for d in schedule["leagueSchedule"]["gameDates"] for g in d["games"] if g["gameStatus"] == 3]
    if done:
        p.get("nba_stats", "boxscore", f"{base}/liveData/boxscore/boxscore_{done[-1]['gameId']}.json",
              headers=headers)


def oddspapi(p, key):
    base = "https://api.oddspapi.io/v4"
    # /account is free of quota; it echoes the key, which is not saved
    p.get("oddspapi", "account", f"{base}/account", params={"apiKey": key},
          shape=lambda b: {"subscriptions": b["subscriptions"]})
    window = {"from": date.today().isoformat(), "to": (date.today() + timedelta(days=9)).isoformat()}
    fixtures = p.get("oddspapi", "fixtures_dota", f"{base}/fixtures",
                     params={"apiKey": key, "sportId": 16, **window})
    soon = sorted((f for f in fixtures or [] if f.get("hasOdds") and f.get("statusId") == 0),
                  key=lambda f: f["startTime"])
    if soon:
        leagues = list(dict.fromkeys(str(f["tournamentId"]) for f in soon))[:5]
        p.get("oddspapi", "odds_dota", f"{base}/odds-by-tournaments",
              params={"apiKey": key, "tournamentIds": ",".join(leagues), "bookmaker": "pinnacle+30"})


def pandascore(p, token):
    for name in ("upcoming", "past"):
        p.get("pandascore", f"mlbb_{name}", f"https://api.pandascore.co/mlbb/matches/{name}",
              params={"per_page": MAX_ITEMS}, headers={"Authorization": f"Bearer {token}"})


# Fields the client does not read; the raw match is several MB with them.
MATCH_KEYS = ("match_id", "start_time", "series_id", "series_type", "leagueid", "radiant_win",
              "radiant_score", "dire_score", "radiant_team", "dire_team", "duration")
PLAYER_KEYS = ("name", "isRadiant", "kills", "deaths", "assists", "player_slot")


def slim_match(match):
    slim = {k: match.get(k) for k in MATCH_KEYS}
    slim["players"] = [{k: pl.get(k) for k in PLAYER_KEYS} for pl in match["players"]]
    return slim


def opendota(p, _key):
    base = "https://api.opendota.com/api"
    matches = p.get("opendota", "pro_matches", f"{base}/proMatches")
    if not matches:
        return
    seen = {m["leagueid"] for m in matches[:MAX_ITEMS]}
    p.get("opendota", "leagues", f"{base}/leagues",
          shape=lambda rows: [x for x in rows if x["leagueid"] in seen])
    # map 1 of the newest series from a tournament the client keeps
    newest = next((m for m in matches if "DreamLeague" in m["league_name"]), matches[0])
    first = min(m["match_id"] for m in matches if m["series_id"] == newest["series_id"])
    p.get("opendota", "match", f"{base}/matches/{first}", shape=slim_match)


def game_log(body, keep_games):
    table = body["resultSets"][0]
    at = table["headers"].index("GAME_ID")
    rows = [r for r in table["rowSet"] if r[at] in keep_games]
    return {"resultSets": [{**table, "rowSet": rows}]}


def nba_stats(p, _key):
    season_start = date.today().year - (date.today().month < 9)
    params = {
        "Counter": 0, "Direction": "DESC", "LeagueID": "00", "Sorter": "DATE",
        "Season": f"{season_start}-{(season_start + 1) % 100:02}", "SeasonType": "Regular Season",
        "DateFrom": (date.today() - timedelta(days=7)).strftime("%m/%d/%Y"),
        "DateTo": date.today().strftime("%m/%d/%Y"),
    }
    url = "https://stats.nba.com/stats/leaguegamelog"
    keep = []

    def two_games(body):
        table = body["resultSets"][0]
        at = table["headers"].index("GAME_ID")
        keep.extend(list(dict.fromkeys(r[at] for r in table["rowSet"]))[:2])
        return game_log(body, keep)

    team = p.get("nba_stats", "teams", url, shape=two_games, headers=NBA_HEADERS,
                 params={**params, "PlayerOrTeam": "T"})
    if team:
        p.get("nba_stats", "players", url, shape=lambda b: game_log(b, keep), headers=NBA_HEADERS,
              params={**params, "PlayerOrTeam": "P"})


SOURCES = {
    "odds_api": (odds_api, "ODDS_API_KEY"),
    "balldontlie": (balldontlie, "BALLDONTLIE_KEY"),
    "api_football": (api_football, "API_FOOTBALL_KEY"),
    "oddspapi": (oddspapi, "ODDSPAPI_KEY"),
    "pandascore": (pandascore, "PANDASCORE_TOKEN"),
    "opendota": (opendota, None),
    "nba_stats": (nba_stats, None),
    "nba_cdn": (nba_cdn, None),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default=",".join(SOURCES), help="comma-separated source names")
    parser.add_argument("--overwrite", action="store_true", help="replace fixtures that already exist")
    args = parser.parse_args()
    only = args.only.split(",")
    if unknown := set(only) - SOURCES.keys():
        parser.error(f"unknown source: {', '.join(sorted(unknown))}")
    load_env()
    probe = Probe(args.overwrite)
    for name in only:
        call, env = SOURCES[name]
        key = os.environ.get(env) if env else None
        if env and not key:
            print(f"{name}: no key ({env}), skipped")
            continue
        try:
            call(probe, key)
        except Exception as e:  # one source's surprising body must not stop the others
            print(f"{name}: probe failed: {type(e).__name__}: {scrub(str(e))[:200]}")
    for source, name, status, items, limits in probe.rows:
        print(f"{source:15} {name:18} {status!s:16} {items!s:6} {limits}")


if __name__ == "__main__":
    main()
