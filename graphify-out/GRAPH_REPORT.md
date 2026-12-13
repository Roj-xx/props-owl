# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 165 files · ~61,531 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1014 nodes · 2449 edges · 56 communities (41 shown, 15 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 119 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bd129cfe`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- BuilderApp.ts
- run.py
- test_record.py
- package.json
- PropsOwl — design
- propsowl
- t
- PropsOwl design direction
- picks.py
- i18n.ts
- RecordPage.astro
- test_picks.py
- PlayerGame
- en/how-data-refreshes.md
- PropsOwl Implementation Plan
- tsconfig.json
- en/how-picks-work.md
- @playwright/test
- track.ts
- tl/how-data-refreshes.md
- tl/how-picks-work.md
- en/single.md
- admin/index.astro
- en/system.md
- tl/single.md
- tl/system.md
- en/bet-responsibly.md
- en/parlay.md
- en/same-game.md
- tl/bet-responsibly.md
- tl/parlay.md
- tl/same-game.md
- data.ts
- PicksHome.astro
- PropPage.astro
- env
- t
- SourceError
- with
- astro
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- httpx
- gen-types.mjs
- scripts
- schedule.py
- ref_node_fs
- formatPHT
- test_sources_opendota.py
- picks.spec.ts

## God Nodes (most connected - your core abstractions)
1. `TeamResult` - 38 edges
2. `SourceError` - 35 edges
3. `t()` - 34 edges
4. `refresh()` - 31 edges
5. `PlayerGame` - 28 edges
6. `event()` - 28 edges
7. `build_game_picks()` - 27 edges
8. `go()` - 25 edges
9. `Event` - 24 edges
10. `Lang` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Client requirements` --references--> `SourceError`  [INFERRED]
  docs/data-sources.md → pipeline/propsowl/sources/types.py
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `next_run()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/schedule.py

## Import Cycles
- None detected.

## Communities (56 total, 15 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.09
Nodes (41): vitest, Props, timers, BuilderApp, find(), readStake(), render(), reveal() (+33 more)

### Community 4 - "run.py"
Cohesion: 0.15
Nodes (17): _apply_elo(), Credits, _fetch_dota_odds(), _fetch_odds(), _fetch_stats(), _key(), _load(), _merge() (+9 more)

### Community 5 - "test_record.py"
Cohesion: 0.09
Nodes (52): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+44 more)

### Community 6 - "package.json"
Cohesion: 0.16
Nodes (15): @astrojs/check, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies, @astrojs/check@^0.9.12 (+7 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "t"
Cohesion: 0.11
Nodes (12): Props, types, Props, guides, Props, Props, refresh(), show() (+4 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "picks.py"
Cohesion: 0.05
Nodes (56): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), Task 7: Assemble picks and props, build(), main(), confidence(), is_value(), expected(), series_probs() (+48 more)

### Community 12 - "i18n.ts"
Cohesion: 0.18
Nodes (8): Task 12: Picks home — banner, pick cards, props of the day, leg, Props, teams, title, dictionaries, reasonText(), Reason

### Community 13 - "RecordPage.astro"
Cohesion: 0.14
Nodes (10): items, Props, { record }, day, locales, pesos, signed, signedPeso() (+2 more)

### Community 14 - "test_picks.py"
Cohesion: 0.17
Nodes (39): build_game_picks(), build_props(), props_of_day(), _upcoming(), event(), game(), make_prop(), picks_by_market() (+31 more)

### Community 15 - "PlayerGame"
Cohesion: 0.30
Nodes (6): _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), PlayerGame

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.40
Nodes (4): Late updates, Odds, Stats and results, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.07
Nodes (29): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 2 — Site, Phase 3 — Automation and launch (+21 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.18
Nodes (3): @playwright/test, SLUGS, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.06
Nodes (40): collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery(), share() (+32 more)

### Community 22 - "tl/how-data-refreshes.md"
Cohesion: 0.40
Nodes (4): Bakit minsan luma ang odds, Kapag late ang update, Odds, Stats at resulta

### Community 23 - "tl/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Mga label, Pagbibilang, Player props, Sino ang mananalo

### Community 24 - "en/single.md"
Cohesion: 0.50
Nodes (3): Example, In the builder, What the odds say

### Community 25 - "admin/index.astro"
Cohesion: 0.36
Nodes (9): el(), load(), { meta }, num(), pct(), ranked(), render(), Stats (+1 more)

### Community 26 - "en/system.md"
Cohesion: 0.50
Nodes (3): System 2/3, Trixie, Yankee

### Community 27 - "tl/single.md"
Cohesion: 0.50
Nodes (3): Ano ang sinasabi ng odds, Halimbawa, Sa builder

### Community 28 - "tl/system.md"
Cohesion: 0.50
Nodes (3): System 2/3, Trixie, Yankee

### Community 35 - "data.ts"
Cohesion: 0.20
Nodes (9): data, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths(), getStaticPaths() (+1 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.12
Nodes (10): Props, Props, byStart, day, emptyText(), { meta, picks, props, propsOfDay }, Props, texts (+2 more)

### Community 37 - "PropPage.astro"
Cohesion: 0.19
Nodes (19): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+11 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (47): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+39 more)

### Community 39 - "t"
Cohesion: 0.13
Nodes (13): Props, Props, Props, alt, Props, route, assertHelpline(), CF_BEACON_TOKEN (+5 more)

### Community 40 - "SourceError"
Cohesion: 0.12
Nodes (10): fetch_recent(), fetch_recent(), fetch_events(), fetch_odds(), fetch_dota(), fetch_mlbb(), Event, MarketQuote (+2 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "astro"
Cohesion: 0.40
Nodes (4): astro, astro@^5.18.2, collections, guides

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (16): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+8 more)

### Community 45 - "test_run.py"
Cohesion: 0.05
Nodes (63): Client requirements, Data sources, Keyed sources (pending key), OpenDota, stats.nba.com, Contract, EloFile, Meta (+55 more)

### Community 46 - "httpx"
Cohesion: 0.16
Nodes (9): get(), get_json(), make_client(), _Polite, sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_bad_answers_are_source_errors(), test_paces_calls_to_a_rate_limited_host() (+1 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "schedule.py"
Cohesion: 0.23
Nodes (11): main(), next_run(), parse_manual(), Plan, plan_for(), test_late_football_stats_slot_still_runs_football(), test_next_run(), test_next_run_rejects_naive_datetimes() (+3 more)

### Community 51 - "formatPHT"
Cohesion: 0.10
Nodes (21): { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), erfc(), pOver(), when() (+13 more)

### Community 52 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 380 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 2 — Site` connect `PropsOwl Implementation Plan` to `i18n.ts`?**
  _High betweenness centrality (0.328) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `_apply_elo()`) actually correct?**
  _`TeamResult` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08552188552188553 - nodes in this community are weakly interconnected._
- **Why does `Task 12: Picks home — banner, pick cards, props of the day` connect `i18n.ts` to `PropsOwl Implementation Plan`, `PropPage.astro`?**
  _High betweenness centrality (0.320) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_record.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08985507246376812 - nodes in this community are weakly interconnected._