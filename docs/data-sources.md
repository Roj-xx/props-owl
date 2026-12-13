# Data sources

Probed 2026-12-13 from the owner's Windows machine with `pipeline/scripts/probe_sources.py`.
Only the keyless sources have been called; everything else is pending a key.
Existing fixtures are kept on a rerun (tests pin their contents); `--overwrite` replaces them.

| Source | Used for | Status |
|---|---|---|
| OpenDota | Dota 2 results, player kills | works, client built |
| stats.nba.com (`nba_api` source) | NBA results, box scores | did not answer; NBA source not decided |
| BALLDONTLIE | NBA alternative | pending key |
| The Odds API | NBA and football odds, schedules | pending key |
| API-Football | EPL and UCL results, player stats | pending key |
| OddsPapi | Dota 2 schedule and odds | pending key |
| PandaScore | MLBB schedule and results | pending key |

## Client requirements

Each stub in `pipeline/propsowl/sources/` lists its own; these hold for all of them.

- **Bad values:** turn parsing errors (`KeyError`, `TypeError`, `ValueError`, `AttributeError`) into
  `SourceError`, as `opendota.py` does.
- **Team names:** sources are joined on exact equality. Map stats sources to the spelling of the odds
  source (The Odds API: "Los Angeles Clippers", not "LA Clippers"). A mismatch fails silently: default
  rating, no player history, picks pending forever. The job warns about upcoming teams it has no data for.
  Dota is the exception: OddsPapi names are mapped to OpenDota's.
- **Start times:** `played_at` is the real start time with a UTC offset. A bare date misses the 12 h
  match window for US evening games.
- **Odds API:** always return `x-requests-remaining`.
- **API-Football:** request cap, resume date and stored box scores, see `football_stats.py`. Four stats
  runs a day at 25 requests is the whole free day, so stop at the remaining-requests header.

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

## stats.nba.com

- `leaguegamelog` with plain httpx and the usual `nba_api` headers: the server closed the
  connection without a response (`RemoteProtocolError`), twice, with two header sets.
- No fixture and no `nba_stats.py`.
- Still open: try it from a GitHub Actions runner (planned in Task 1; cloud addresses are often
  blocked harder), or use BALLDONTLIE once there is a key.

## Keyed sources (pending key)

The probe script has a first version of each call. None has been run, so paths, fields and limits
are unverified. Add the key to `.env`, then run:

```
uv run --project pipeline python pipeline/scripts/probe_sources.py --only odds_api
```

Names: `odds_api` (spends 4 credits), `balldontlie`, `api_football`, `oddspapi`, `pandascore`.
Without `--only`, every source that has a key is called.
