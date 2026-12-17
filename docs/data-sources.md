# Data sources

Probed 2026-12-13 from the owner's Windows machine with `pipeline/scripts/probe_sources.py`, with keys.
Saved fixtures are never fetched again (quotas are small); `--overwrite` replaces them.

| Source | Used for | Free plan, as observed | Decision |
|---|---|---|---|
| The Odds API | NBA and EPL/UCL schedules and odds | 500 credits a month; odds cost 2, events 0 | used |
| BALLDONTLIE | NBA results | games only, 5 calls a minute; `/stats` is 401 (paid) | used for results and schedule |
| SportsDataverse (CC BY 4.0) | NBA player box scores | one CSV a season on GitHub, no key, about daily | used |
| API-Football | EPL/UCL results and player goals | 100 a day, 10 a minute; **seasons 2022-2024 only** | **football is off** until there is a current source |
| OddsPapi | Tier 1 Dota 2 schedule and winner odds | **250 requests a month** | used, at most 3 fetches a day |
| OpenDota | Dota 2 results, player kills | 60 a minute, 3,000 a day | used |
| PandaScore | MLBB schedule and results | 1,000 an hour | used; no odds, no player stats |
| stats.nba.com, cdn.nba.com | (NBA alternatives) | refuse automated requests | not used |

## What this means for the site

- **Football: no picks and no props.** The current season is refused, so there are no results to rate
  teams with or to grade picks with. The client is built and tested on 2024 responses; each football stats
  run spends one request, gets the refusal and marks football `error`. No odds credits are spent on a
  sport that never had a result. Options, all the owner's call: a paid API-Football plan (breaks the
  zero-cost rule), or a new client for another free results source such as football-data.org
  (current EPL and UCL results, no player goals on the free plan; not probed).
- **NBA: winner, totals and player props.** Box scores come from SportsDataverse, about a day late.
- **MLBB: ratings-only winner and series picks** (no odds source), no props.
- **Dota 2: picks only for Tier 1 matches that OddsPapi lists.** The series length comes from the odds'
  maps total (2.5 = best of 3, 3.5 or 4.5 = best of 5), so a match without one gets no winner pick.

## Client requirements

- **Bad values:** parsing errors become `SourceError` (`http.readable`).
- **Team names:** sources are joined on exact equality. The Odds API's spelling is the reference; the
  differences seen are mapped in `pipeline/propsowl/sources/teams.py` (BALLDONTLIE "LA Clippers", four
  API-Football clubs). OddsPapi and OpenDota agreed on every name seen. A new mismatch fails silently
  (default rating, pick never graded); the job warns about upcoming teams it has no data for. UCL names
  could not be checked: there are no current UCL results.
- **Start times:** `played_at` is the real start time with a UTC offset.

## The Odds API

- `regions=eu`, `markets=h2h,totals`, decimal. Headers `x-requests-remaining`, `x-requests-last`.
- One quote per event and market: the median across bookmakers; totals at the most usual line.
  Books with a price of 1 or less are left out.

## BALLDONTLIE

- `/v1/games` with `start_date`, `end_date`, `per_page=100`, cursor paging; key in `Authorization`.
  Fields: `datetime` (UTC), `status_state`, `postponed`, team `full_name`, scores.
- 12.5 s between calls. A 30-day first fetch is 3 calls; a year's backfill about 3 minutes.

## SportsDataverse

- Data: [sportsdataverse-data](https://github.com/sportsdataverse/sportsdataverse-data), release
  `espn_nba_player_boxscores`, `player_box_{season}.csv` (season = the year it ends in), licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credited on the "How our data refreshes" guide.
- About 5 MB for 2026-27 (up to about 18 MB for a full season). Read in memory, never stored; downloaded only
  when a finished game still has no box score. The previous season's file is not used.
- Rows are attached to BALLDONTLIE games by the two teams and the tip-off time (`game_date_time`, US
  Eastern with its offset). "LA Clippers" is mapped; the other 29 names match. Player names are kept as given.
- `did_not_play` rows are stored with 0 minutes and no stats, so that player's props void.
- A missing box score keeps the pick pending and is asked for again. If finished games older than 3 days
  are all newer than the last box score, NBA shows status `error` and the run log says so.
- Checked 2026-12-13 on the 2026-27 file (356 games): every game has both sides and each side's points add
  up to its score. A game is downloaded once, so a partial one would not be corrected.
- It is a community mirror of ESPN data with no uptime promise. We do not call ESPN or NBA.com.

- Injuries: release `nba_stats_injury_report`, `injury_report_{season}.csv` (16 to 64 MB), read on each NBA
  run with upcoming games; only players listed Out or Doubtful are used, on top of `data/out.json`.
- It lags. On 2026-12-13 the file published 2026-12-12 22:55 UTC reached only 2026-12-12 00:00 US Eastern
  and listed nobody for that day's games. One observation; check again before relying on it.
- It is derived from the NBA's official injury report. NBA.com's terms bar using NBA statistics in connection
  with gambling; the owner chose this file knowing that (2026-12-13). Drop `nba_injuries` to stop using it.
- 2026-12-17: the current season's file (`injury_report_2027.csv`) returned HTTP 404; only seasons up to 2026
  were listed. The run carries on without absences; add known ones to `data/out.json`.
- Alternatives researched 2026-12-17 (nothing adopted): the NBA's own report PDFs
  (`ak-static.cms.nba.com/referee/injury/Injury-Report_YYYY-MM-DD_HH_MMAM.pdf`, every 15 minutes, no key, but PDF
  parsing needs a library such as `nbainjuries` that needs Java, and the same NBA.com terms bar gambling use);
  BALLDONTLIE injuries and lineups are paid tiers only; ESPN's public JSON refused one test request (403) and its
  terms were not read; stats.nba.com blocks cloud IPs. No free source of expected starters was found.
- The owner decided on 2026-12-17 not to read the NBA report PDFs (terms bar gambling use).

## API-Football

- `/fixtures?league=39|2&season&from&to`, `/fixtures/players?fixture=`; key in `x-apisports-key`.
  A refused query is HTTP 200 with an `errors` object.
- Scores are the 90-minute `score.fulltime`, as winner and totals bets settle.
- At most 25 requests a run, stopping when `x-ratelimit-requests-remaining` is 0.

## OddsPapi

- `/v4/fixtures?sportId=16&from&to` then one `/v4/odds-by-tournaments` (`bookmaker=pinnacle+30`, up to
  5 Tier 1 tournaments). Winner is market `161`; outcome `161` is participant 1, `162` participant 2.
- 2 requests a fetch. The job's ~13 runs a day would need up to 800 a month, over the 250 free, so
  `ODDSPAPI_MIN_HOURS` (7.5) limits it to 3 fetches a day: at most about 200 a month. `/v4/account`
  is free and shows the count.

## PandaScore

- `/mlbb/matches/upcoming` and `/past`; token as `Bearer`. One result per series, in maps won.
  Forfeits and cancellations are `cancelled` (picks void). Team names carry stray spaces; trimmed.

## OpenDota

- **Limits observed** (response headers, no key): 60 calls a minute, 3,000 a day.
  The client waits 1.05 s between calls.
- **Endpoints:** `/leagues` (about 10,400 rows), `/proMatches` (100 maps a page, older pages with
  `less_than_match_id`), `/matches/{id}`.
- **Fields used:** `match_id`, `series_id`, `series_type`, `leagueid`, `start_time`, team ids and
  names, `radiant_win`; per player `name`, `isRadiant`, `kills`.
- **Series:** one result per finished series, scored in maps won. Sides swap between maps, so wins
  are counted by team id. Kills come from map 1. `series_id` is 0 for matches outside a series; the
  match id is used then.
- **`series_type`:** 0 and 1 seen (1 fits best of 3). 2 is taken as best of 5 (not seen). Other
  values are skipped.
- **Tier 1:** the `tier` field cannot do it (`premium` is The International only; DreamLeague is
  `professional`, like small events). The client keeps leagues by name; the list is `TIER1` in
  `pipeline/propsowl/sources/opendota.py` and needs the owner's eye.
- **Missing:** no upcoming matches, no postponed or cancelled status. Upcoming Dota matches must
  come from OddsPapi, and its team names must be mapped to the names here.
- **Cost of a long window:** one call per series for kills, so 90 series take about 100 s.
- Players with no registered pro name are left out.

## NBA sites (not used)

- `stats.nba.com` and `cdn.nba.com` refuse automated requests. We do not work around blocks, so neither
  is used and the probe script no longer calls them.
