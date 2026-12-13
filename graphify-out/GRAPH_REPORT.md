# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 202 files · ~99,676 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1239 nodes · 3215 edges · 60 communities (46 shown, 14 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 208 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `47230a28`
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
- format.ts
- test_elo.py
- ref_node_fs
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
- PropPage.astro
- PicksHome.astro
- picks.py
- env
- probe_sources.py
- Contract
- with
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- default_line
- make-icons.mjs
- formatPHT
- event
- Data sources
- test_sources_opendota.py
- guides.ts
- fit_model.py
- i18n.ts
- HomeList.ts

## God Nodes (most connected - your core abstractions)
1. `t()` - 43 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `SourceError` - 39 edges
5. `event()` - 36 edges
6. `build_props()` - 34 edges
7. `refresh()` - 32 edges
8. `go()` - 32 edges
9. `Prop` - 28 edges
10. `Lang` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 7: Assemble picks and props` --references--> `props_of_day()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/picks.py
- `Review Focus` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py
- `Task 7: Assemble picks and props` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py
- `Task 9: Job orchestration (`run.py`)` --references--> `next_run()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/schedule.py

## Import Cycles
- None detected.

## Communities (60 total, 14 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.06
Nodes (59): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, Env (+51 more)

### Community 4 - "TeamResult"
Cohesion: 0.06
Nodes (42): Client requirements, Task 6: Source clients against recorded fixtures, _normalised(), _box_score(), fetch_recent(), call(), _result(), get() (+34 more)

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (32): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_odds(), _fetch_stats(), _key() (+24 more)

### Community 6 - "package.json"
Cohesion: 0.14
Nodes (17): astro, @astrojs/check, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies (+9 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (56): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+48 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.15
Nodes (23): Task 12: Picks home — banner, pick cards, props of the day, { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs } (+15 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "format.ts"
Cohesion: 0.08
Nodes (21): vitest, paths, Props, leg, Props, teams, title, items (+13 more)

### Community 14 - "test_elo.py"
Cohesion: 0.27
Nodes (10): expected(), series_probs(), update(), result(), test_expected(), test_series_probs(), test_series_probs_rejects_even_best_of(), test_update_draw_and_unknown_teams() (+2 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.12
Nodes (16): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+8 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.12
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.09
Nodes (29): Task 17: Admin analytics page, collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery() (+21 more)

### Community 22 - "tl/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Bakit minsan luma ang odds, Kapag late ang update, Odds, Saan galing ang NBA player stats, Stats at resulta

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

### Community 35 - "PropPage.astro"
Cohesion: 0.15
Nodes (21): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+13 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.13
Nodes (14): data, markets, { meta, picks, props }, Props, stats, texts, views, Props (+6 more)

### Community 37 - "picks.py"
Cohesion: 0.12
Nodes (17): confidence(), is_value(), absence_inputs(), plain_name(), project(), shift(), _capped(), _event_picks() (+9 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.16
Nodes (19): Task 7: Assemble picks and props, calibrate(), make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals() (+11 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (17): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+9 more)

### Community 45 - "test_run.py"
Cohesion: 0.07
Nodes (57): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PicksFile, PropsFile, RecordFile (+49 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.10
Nodes (47): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), fetch_recent(), _best_of(), fetch_dota(), test_a_prop_frozen_before_calibration_still_loads(), test_assignment_is_validated() (+39 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "default_line"
Cohesion: 0.20
Nodes (7): inputs(), rotation(), default_line(), project(), cases(), test_default_line(), test_project()

### Community 50 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 51 - "formatPHT"
Cohesion: 0.10
Nodes (21): { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), over(), calibrate(), erfc() (+13 more)

### Community 52 - "event"
Cohesion: 0.10
Nodes (56): blend(), devig(), implied(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming() (+48 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 59 - "guides.ts"
Cohesion: 0.29
Nodes (5): collections, guides, guidePaths(), getStaticPaths(), getStaticPaths()

### Community 60 - "fit_model.py"
Cohesion: 0.10
Nodes (11): bands(), cases(), fit(), main(), calibration(), chances(), fit(), main() (+3 more)

### Community 62 - "i18n.ts"
Cohesion: 0.05
Nodes (30): Props, types, Props, Props, groups, Props, Props, Props (+22 more)

### Community 66 - "HomeList.ts"
Cohesion: 0.50
Nodes (4): apply(), chosen(), expanded, keys

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 451 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `BuilderApp.ts`, `test_run.py`?**
  _High betweenness centrality (0.341) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058596491228070174 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `BuilderApp.ts` to `PropsOwl Implementation Plan`, `analysis.ts`, `track.ts`?**
  _High betweenness centrality (0.332) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `TeamResult` be split into smaller, more focused modules?**
  _Cohesion score 0.0565684899485741 - nodes in this community are weakly interconnected._