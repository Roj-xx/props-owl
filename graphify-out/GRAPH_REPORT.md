# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 185 files · ~89,492 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1119 nodes · 2831 edges · 60 communities (44 shown, 16 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 110 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c8ba7e1f`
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
- i18n.ts
- PropsOwl design direction
- schema.py
- config.py
- format.ts
- test_picks.py
- TeamResult
- en/how-data-refreshes.md
- test_schema.py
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
- probe_sources.py
- schedule.py
- with
- schema.py
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- astro
- ref_node_fs
- formatPHT
- guides.ts
- Data sources
- picks.spec.ts
- test_sources_opendota.py
- Layout.astro
- types.py

## God Nodes (most connected - your core abstractions)
1. `TeamResult` - 43 edges
2. `t()` - 35 edges
3. `SourceError` - 34 edges
4. `go()` - 32 edges
5. `event()` - 31 edges
6. `refresh()` - 31 edges
7. `PlayerGame` - 29 edges
8. `build_game_picks()` - 27 edges
9. `build_props()` - 27 edges
10. `Lang` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 7: Assemble picks and props` --references--> `is_value()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/model/confidence.py
- `Task 7: Assemble picks and props` --references--> `series_probs()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/model/elo.py

## Import Cycles
- None detected.

## Communities (60 total, 16 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.05
Nodes (63): vitest, collect(), Env, Group, Rum, rum(), rumQuery(), share() (+55 more)

### Community 4 - "run.py"
Cohesion: 0.15
Nodes (18): props_of_day(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_odds(), _fetch_stats(), _key() (+10 more)

### Community 5 - "test_record.py"
Cohesion: 0.08
Nodes (54): _most_relevant(), _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending() (+46 more)

### Community 6 - "package.json"
Cohesion: 0.16
Nodes (15): @astrojs/check, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies, @astrojs/check@^0.9.12 (+7 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "i18n.ts"
Cohesion: 0.16
Nodes (9): Task 12: Picks home — banner, pick cards, props of the day, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, dictionaries, reasonText() (+1 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "schema.py"
Cohesion: 0.22
Nodes (12): confidence(), is_value(), _event_picks(), pick(), Contract, EloFile, Pick, Reason (+4 more)

### Community 13 - "format.ts"
Cohesion: 0.10
Nodes (18): time(), leg, Props, teams, title, items, Props, { record } (+10 more)

### Community 14 - "test_picks.py"
Cohesion: 0.10
Nodes (57): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), blend(), devig(), implied(), build_game_picks(), build_props() (+49 more)

### Community 15 - "TeamResult"
Cohesion: 0.23
Nodes (12): expected(), series_probs(), update(), _games_of(), TeamResult, result(), test_expected(), test_series_probs() (+4 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "test_schema.py"
Cohesion: 0.07
Nodes (27): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 2 — Site, Phase 3 — Automation and launch (+19 more)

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
Cohesion: 0.12
Nodes (19): onRequestGet(), Env, json(), verifyAccess(), certs, check(), ACCESS_ENV, AUD (+11 more)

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

### Community 35 - "data.ts"
Cohesion: 0.20
Nodes (9): data, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths(), getStaticPaths() (+1 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.13
Nodes (13): byStart, data, day, { meta, picks, props, propsOfDay }, Props, texts, Props, sports (+5 more)

### Community 37 - "PropPage.astro"
Cohesion: 0.18
Nodes (19): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+11 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (47): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+39 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.13
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "schedule.py"
Cohesion: 0.21
Nodes (11): main(), next_run(), parse_manual(), Plan, plan_for(), test_late_football_stats_slot_still_runs_football(), test_next_run(), test_next_run_rejects_naive_datetimes() (+3 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "schema.py"
Cohesion: 0.13
Nodes (21): Task 7: Assemble picks and props, default_line(), make_dist(), p_over(), project(), football_lams(), nba_total(), p_btts() (+13 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (16): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+8 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (51): Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer(), boom(), event() (+43 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.06
Nodes (60): Client requirements, _box_score(), fetch_recent(), call(), _result(), get(), readable(), wrap() (+52 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "astro"
Cohesion: 0.40
Nodes (4): astro, astro@^5.18.2, collections, guides

### Community 51 - "formatPHT"
Cohesion: 0.11
Nodes (18): { oddsAt, statsAt, nextAt }, Props, freshness(), erfc(), pOver(), Contract, EloFile, HistoryLine (+10 more)

### Community 52 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 60 - "test_sources_opendota.py"
Cohesion: 0.10
Nodes (29): get_json(), make_client(), _Polite, _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues() (+21 more)

### Community 62 - "Layout.astro"
Cohesion: 0.08
Nodes (17): Props, types, Props, Props, Props, Props, guides, Props (+9 more)

### Community 65 - "types.py"
Cohesion: 0.18
Nodes (3): _normalised(), Event, MarketQuote

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 407 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 2 — Site` connect `test_schema.py` to `i18n.ts`?**
  _High betweenness centrality (0.340) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.05230678812812224 - nodes in this community are weakly interconnected._
- **Why does `Phase 1 — Data pipeline` connect `test_schema.py` to `schema.py`, `config.py`, `test_picks.py`?**
  _High betweenness centrality (0.338) - this node is a cross-community bridge._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14772727272727273 - nodes in this community are weakly interconnected._
- **Should `test_record.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08367271380970011 - nodes in this community are weakly interconnected._