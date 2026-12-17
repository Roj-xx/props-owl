# Graph Report - props-owl  (2026-12-17)

## Corpus Check
- 213 files · ~104,601 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1302 nodes · 3377 edges · 82 communities (68 shown, 14 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 198 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4ea6f754`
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
- src/config.ts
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
- PicksHome.astro
- picks.py
- env
- probe_sources.py
- Contract
- with
- test_elo.py
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- RecordPage.astro
- make-icons.mjs
- get
- event
- Data sources
- opendota.py
- test_sources_opendota.py
- confidence.py
- schema.py
- guides.ts
- fit_model.py
- picks.py
- Layout.astro
- fit_calibration.py
- httpx
- ref_node_fs
- SlipRail.astro
- schedule.py
- odds.ts
- .set
- i18n.ts
- fetch_recent
- format.ts
- .connectedCallback
- SlipRail.astro
- admin/index.astro
- track
- can_spend
- en/privacy.md
- tl/privacy.md

## God Nodes (most connected - your core abstractions)
1. `t()` - 45 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `event()` - 38 edges
5. `SourceError` - 38 edges
6. `build_props()` - 35 edges
7. `refresh()` - 34 edges
8. `go()` - 33 edges
9. `Lang` - 29 edges
10. `build_game_picks()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Review Focus` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py
- `Task 7: Assemble picks and props` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `t()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `reasonText()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts

## Import Cycles
- None detected.

## Communities (82 total, 14 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.22
Nodes (15): Task 14: Bet builder, Props, timers, BuilderApp, NumberTicker, Leg, addLeg(), clearSlip() (+7 more)

### Community 4 - "TeamResult"
Cohesion: 0.31
Nodes (4): _box_scores(), _player_game(), _results(), _tipoff()

### Community 5 - "run.py"
Cohesion: 0.15
Nodes (19): _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats(), _key() (+11 more)

### Community 6 - "package.json"
Cohesion: 0.14
Nodes (17): @astrojs/check, json-schema-to-typescript, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies (+9 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.17
Nodes (36): Task 8: Track record — freeze, grade, summarise, merge_pending(), PendingFile, at(), empty(), graded(), pick(), played() (+28 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.10
Nodes (42): { needs, pros, cons }, ours, Props, PropDetail, find(), showError(), update(), hit() (+34 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "src/config.ts"
Cohesion: 0.15
Nodes (10): astro, astro@^5.18.2, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, SITE_URL (+2 more)

### Community 14 - "pytest"
Cohesion: 0.15
Nodes (15): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), devig(), implied(), test_blend(), test_devig(), test_implied() (+7 more)

### Community 15 - "TeamResult"
Cohesion: 0.22
Nodes (4): _box_score(), fetch_recent(), call(), _result()

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Injuries, Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.12
Nodes (15): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+7 more)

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
Nodes (40): Task 17: Admin analytics page, collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery() (+32 more)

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
Cohesion: 0.19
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
Cohesion: 0.10
Nodes (22): Task 12: Picks home — banner, pick cards, props of the day, { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), over(), calibrate() (+14 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.13
Nodes (14): groups, Props, data, markets, { meta, picks, props }, Props, stats, texts (+6 more)

### Community 37 - "picks.py"
Cohesion: 0.20
Nodes (11): absence_inputs(), inputs(), project(), rotation(), shift(), default_line(), project(), _prop() (+3 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.15
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.18
Nodes (18): calibrate(), make_dist(), p_over(), football_lams(), p_btts(), p_over_goals(), NormalDist, PoissonDist (+10 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "test_elo.py"
Cohesion: 0.17
Nodes (11): expected(), series_probs(), update(), TeamResult, result(), test_expected(), test_series_probs(), test_series_probs_rejects_even_best_of() (+3 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (22): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+14 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (54): Review Focus, Task 9: Job orchestration (`run.py`), Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer() (+46 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.22
Nodes (24): book(), football(), load(), test_dota_errors(), test_dota_names_match_opendota(), test_dota_series_length_skips_a_line_that_is_not_one(), test_dota_spends_one_request_with_no_tier1_game(), test_dota_tier1_schedule_and_odds() (+16 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "RecordPage.astro"
Cohesion: 0.10
Nodes (12): paths, Props, leg, Props, teams, title, items, Props (+4 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 51 - "get"
Cohesion: 0.14
Nodes (11): get(), readable(), fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota() (+3 more)

### Community 52 - "event"
Cohesion: 0.10
Nodes (53): plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), _out_list(), event(), game() (+45 more)

### Community 53 - "Data sources"
Cohesion: 0.17
Nodes (11): API-Football, BALLDONTLIE, Client requirements, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore (+3 more)

### Community 55 - "opendota.py"
Cohesion: 0.19
Nodes (10): wrap(), safe(), _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), SourceError (+2 more)

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 57 - "confidence.py"
Cohesion: 0.22
Nodes (11): Task 7: Assemble picks and props, confidence(), is_value(), nba_total(), _event_picks(), pick(), _games_of(), props_of_day() (+3 more)

### Community 58 - "schema.py"
Cohesion: 0.16
Nodes (20): _find_result(), freeze_started(), grade(), _label(), load_history(), _outcome(), _over_under(), _prop_outcome() (+12 more)

### Community 59 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 60 - "fit_model.py"
Cohesion: 0.22
Nodes (9): calibration(), chances(), fit(), main(), predict(), read_games(), read_reports(), ridge() (+1 more)

### Community 61 - "picks.py"
Cohesion: 0.16
Nodes (8): _capped(), _normalised(), _prop_id(), _slug(), _upcoming(), Calibration, Event, MarketQuote

### Community 62 - "Layout.astro"
Cohesion: 0.08
Nodes (18): Props, types, Props, Props, Props, Props, guides, Props (+10 more)

### Community 63 - "fit_calibration.py"
Cohesion: 0.14
Nodes (5): _with_pra(), bands(), cases(), fit(), main()

### Community 64 - "httpx"
Cohesion: 0.21
Nodes (5): fetch_out(), client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error(), client()

### Community 65 - "ref_node_fs"
Cohesion: 0.20
Nodes (3): checks, mock(), stats()

### Community 66 - "SlipRail.astro"
Cohesion: 0.27
Nodes (10): apply(), chosen(), expanded, keys, rows(), update(), enter(), glide() (+2 more)

### Community 68 - "schedule.py"
Cohesion: 0.25
Nodes (11): main(), next_run(), parse_manual(), Plan, plan_for(), test_late_football_stats_slot_still_runs_football(), test_next_run(), test_next_run_rejects_naive_datetimes() (+3 more)

### Community 69 - "odds.ts"
Cohesion: 0.20
Nodes (13): Task 13: Match page and prop detail, parseDecimal(), betsOf(), BetType, combinations(), computeSlip(), parseAbove(), Parsed (+5 more)

### Community 70 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

### Community 71 - "i18n.ts"
Cohesion: 0.19
Nodes (6): icons, Props, system, dictionaries, reasonText(), Reason

### Community 72 - "fetch_recent"
Cohesion: 0.32
Nodes (12): fetch_recent(), bdl_fixture(), box(), box_csv(), test_a_bad_box_score_row_is_skipped_alone(), test_an_unreadable_box_score_file_gives_no_games(), test_junk_in_a_row_that_matches_no_game_is_ignored(), test_nba_box_scores_already_stored_are_not_downloaded() (+4 more)

### Community 73 - "format.ts"
Cohesion: 0.19
Nodes (9): vitest, day, locales, oneDecimal(), pesos, signed, signedPeso(), styles (+1 more)

### Community 74 - ".connectedCallback"
Cohesion: 0.35
Nodes (11): find(), readStake(), reload(), render(), reveal(), row(), showError(), update() (+3 more)

### Community 75 - "SlipRail.astro"
Cohesion: 0.27
Nodes (11): desktop, find(), lang, Props, reload(), show(), stakeInput, peso() (+3 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.36
Nodes (9): el(), load(), { meta }, num(), pct(), ranked(), render(), Stats (+1 more)

### Community 77 - "track"
Cohesion: 0.29
Nodes (7): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 15: Guides and track record pages, Task 16: Anonymous analytics, track(), sent()

### Community 78 - "can_spend"
Cohesion: 0.47
Nodes (3): Task 5: Schedule slots and odds budget guard, can_spend(), test_budget_floor()

### Community 79 - "en/privacy.md"
Cohesion: 0.50
Nodes (3): Donations, Saved on your device, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.50
Nodes (3): Ano ang binibilang namin, Donasyon, Naka-save sa device mo

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 479 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_run.py`, `track`?**
  _High betweenness centrality (0.365) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14795008912655971 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `track` to `BuilderApp.ts`, `contract.ts`, `odds.ts`, `PropsOwl Implementation Plan`, `track.ts`?**
  _High betweenness centrality (0.356) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._