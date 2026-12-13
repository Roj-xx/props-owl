# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 207 files · ~102,846 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1273 nodes · 3334 edges · 72 communities (57 shown, 15 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 201 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a8b1f861`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- BuilderApp.ts
- TeamResult
- run.py
- package.json
- PropsOwl — design
- propsowl
- test_record.py
- PropsOwl design direction
- analysis.ts
- MatchPage.astro
- Layout.astro
- pytest
- TeamResult
- en/how-data-refreshes.md
- PropsOwl Implementation Plan
- tsconfig.json
- en/how-picks-work.md
- @playwright/test
- track.ts
- tl/how-data-refreshes.md
- tl/how-picks-work.md
- en/single.md
- http.py
- en/system.md
- tl/single.md
- tl/system.md
- en/bet-responsibly.md
- en/parlay.md
- en/same-game.md
- tl/bet-responsibly.md
- tl/parlay.md
- tl/same-game.md
- contract.ts
- odds.ts
- _prop
- env
- probe_sources.py
- Contract
- with
- fit_model.py
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- format.ts
- make-icons.mjs
- admin/index.astro
- event
- Data sources
- opendota.py
- test_sources_opendota.py
- _event_picks
- test_props_model.py
- TabBar.astro
- fit_model.py
- PropPage.astro
- t
- track
- types.py
- ref_node_fs
- SlipRail.astro
- .connectedCallback
- httpx
- .set

## God Nodes (most connected - your core abstractions)
1. `t()` - 45 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `SourceError` - 38 edges
5. `event()` - 37 edges
6. `build_props()` - 35 edges
7. `refresh()` - 34 edges
8. `go()` - 33 edges
9. `Lang` - 29 edges
10. `Event` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `addLeg()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/slip.ts
- `Task 13: Match page and prop detail` --references--> `addLeg()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/slip.ts
- `Task 11: Client libraries — format, probability, builder math, freshness, slip` --references--> `clearSlip()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/slip.ts
- `Client requirements` --references--> `SourceError`  [INFERRED]
  docs/data-sources.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (72 total, 15 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.21
Nodes (17): Task 14: Bet builder, Props, timers, BuilderApp, NumberTicker, Leg, parseStake(), addLeg() (+9 more)

### Community 4 - "TeamResult"
Cohesion: 0.16
Nodes (7): Client requirements, readable(), fetch_out(), _box_scores(), _player_game(), _results(), _tipoff()

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (33): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats() (+25 more)

### Community 6 - "package.json"
Cohesion: 0.14
Nodes (17): astro, @astrojs/check, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies (+9 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (55): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+47 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.12
Nodes (24): { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs }, Props (+16 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "Layout.astro"
Cohesion: 0.15
Nodes (9): alt, Props, route, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME (+1 more)

### Community 14 - "pytest"
Cohesion: 0.11
Nodes (25): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), expected(), series_probs(), update(), devig(), implied() (+17 more)

### Community 15 - "TeamResult"
Cohesion: 0.15
Nodes (9): _box_score(), fetch_recent(), call(), _result(), get(), fetch_mlbb(), page(), _match() (+1 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Injuries, Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.11
Nodes (17): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+9 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.17
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.06
Nodes (41): Task 17: Admin analytics page, collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery() (+33 more)

### Community 22 - "tl/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Bakit minsan luma ang odds, Injuries, Kapag late ang update, Odds, Saan galing ang NBA player stats, Stats at resulta

### Community 23 - "tl/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Mga label, Pagbibilang, Player props, Sino ang mananalo

### Community 24 - "en/single.md"
Cohesion: 0.50
Nodes (3): Example, In the builder, What the odds say

### Community 25 - "http.py"
Cohesion: 0.21
Nodes (9): get_json(), make_client(), _Polite, sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_bad_answers_are_source_errors(), test_calls_that_cost_quota_are_not_retried(), test_paces_calls_to_a_rate_limited_host() (+1 more)

### Community 26 - "en/system.md"
Cohesion: 0.50
Nodes (3): System 2/3, Trixie, Yankee

### Community 27 - "tl/single.md"
Cohesion: 0.50
Nodes (3): Ano ang sinasabi ng odds, Halimbawa, Sa builder

### Community 28 - "tl/system.md"
Cohesion: 0.50
Nodes (3): System 2/3, Trixie, Yankee

### Community 35 - "contract.ts"
Cohesion: 0.11
Nodes (18): { oddsAt, statsAt, nextAt }, Props, freshness(), over(), calibrate(), erfc(), pOver(), Calibration (+10 more)

### Community 36 - "odds.ts"
Cohesion: 0.14
Nodes (15): Task 13: Match page and prop detail, Props, types, parseDecimal(), betsOf(), BetType, combinations(), computeSlip() (+7 more)

### Community 37 - "_prop"
Cohesion: 0.20
Nodes (7): absence_inputs(), inputs(), project(), rotation(), shift(), _capped(), _prop()

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.22
Nodes (13): make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals(), NormalDist, PoissonDist (+5 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "fit_model.py"
Cohesion: 0.17
Nodes (13): default_line(), project(), calibration(), cases(), chances(), fit(), main(), predict() (+5 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (17): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+9 more)

### Community 45 - "test_run.py"
Cohesion: 0.07
Nodes (58): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PicksFile, PropsFile, RecordFile (+50 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (35): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone() (+27 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "format.ts"
Cohesion: 0.08
Nodes (21): vitest, time(), paths, Props, leg, Props, teams, title (+13 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 51 - "admin/index.astro"
Cohesion: 0.36
Nodes (9): el(), load(), { meta }, num(), pct(), ranked(), render(), Stats (+1 more)

### Community 52 - "event"
Cohesion: 0.11
Nodes (54): Task 7: Assemble picks and props, plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming() (+46 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "opendota.py"
Cohesion: 0.23
Nodes (8): wrap(), safe(), _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), SourceError

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 57 - "_event_picks"
Cohesion: 0.14
Nodes (12): confidence(), is_value(), _event_picks(), pick(), _games_of(), _normalised(), _prop_id(), _slug() (+4 more)

### Community 58 - "test_props_model.py"
Cohesion: 0.25
Nodes (7): calibrate(), PlayerGame, fit_script(), test_calibrate_ends(), test_fit_recovers_the_pair(), test_fit_sees_the_cases_the_site_would_drop(), test_project()

### Community 59 - "TabBar.astro"
Cohesion: 0.12
Nodes (12): Props, guides, Props, Props, refresh(), show(), tabs, collections (+4 more)

### Community 60 - "fit_model.py"
Cohesion: 0.15
Nodes (4): bands(), cases(), fit(), main()

### Community 61 - "PropPage.astro"
Cohesion: 0.19
Nodes (16): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+8 more)

### Community 62 - "t"
Cohesion: 0.07
Nodes (31): Task 12: Picks home — banner, pick cards, props of the day, Props, Props, groups, Props, Props, Props, data (+23 more)

### Community 63 - "track"
Cohesion: 0.29
Nodes (7): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 15: Guides and track record pages, Task 16: Anonymous analytics, track(), sent()

### Community 64 - "types.py"
Cohesion: 0.20
Nodes (8): fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota(), Event, MarketQuote

### Community 66 - "SlipRail.astro"
Cohesion: 0.15
Nodes (19): money(), apply(), chosen(), expanded, keys, rows(), update(), desktop (+11 more)

### Community 68 - ".connectedCallback"
Cohesion: 0.42
Nodes (9): find(), readStake(), render(), reveal(), row(), showError(), update(), out() (+1 more)

### Community 69 - "httpx"
Cohesion: 0.36
Nodes (4): client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error(), client()

### Community 70 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 462 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_run.py`, `track`?**
  _High betweenness centrality (0.381) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07853107344632769 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `track` to `BuilderApp.ts`, `odds.ts`, `PropsOwl Implementation Plan`, `track.ts`, `t`?**
  _High betweenness centrality (0.372) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._