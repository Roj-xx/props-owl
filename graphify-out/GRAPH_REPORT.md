# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 157 files · ~55,673 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 887 nodes · 1988 edges · 57 communities (43 shown, 14 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 35 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fe26602d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- BuilderApp.ts
- schedule.py
- test_record.py
- package.json
- PropsOwl — design
- propsowl
- GuidePage.astro
- PropsOwl design direction
- schema.py
- probe_sources.py
- format.ts
- test_picks.py
- test_sources_opendota.py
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
- i18n.ts
- astro
- with
- picks.py
- PropsOwl: setup and operations
- builder.spec.ts
- TeamResult
- pytest
- gen-types.mjs
- scripts
- Layout.astro
- ref_node_fs
- formatPHT
- _event_picks
- blend
- config.py
- .set
- picks.spec.ts

## God Nodes (most connected - your core abstractions)
1. `t()` - 34 edges
2. `event()` - 28 edges
3. `build_game_picks()` - 25 edges
4. `TeamResult` - 24 edges
5. `Lang` - 23 edges
6. `_event_picks()` - 22 edges
7. `build_props()` - 21 edges
8. `pick()` - 21 edges
9. `graded()` - 18 edges
10. `PropsOwl — design` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 7: Assemble picks and props` --references--> `is_value()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/model/confidence.py
- `Keyed sources (pending key)` --references--> `api_football()`  [INFERRED]
  docs/data-sources.md → pipeline/scripts/probe_sources.py

## Import Cycles
- None detected.

## Communities (57 total, 14 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.11
Nodes (31): BuilderApp, find(), readStake(), render(), reveal(), row(), showError(), update() (+23 more)

### Community 4 - "schedule.py"
Cohesion: 0.24
Nodes (9): Task 9: Job orchestration (`run.py`), next_run(), parse_manual(), Plan, plan_for(), test_next_run(), test_parse_manual(), test_plan_for() (+1 more)

### Community 5 - "test_record.py"
Cohesion: 0.09
Nodes (51): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+43 more)

### Community 6 - "package.json"
Cohesion: 0.16
Nodes (15): @astrojs/check, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies, @astrojs/check@^0.9.12 (+7 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "GuidePage.astro"
Cohesion: 0.14
Nodes (10): Props, guides, Props, Props, refresh(), show(), tabs, guidePaths() (+2 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "schema.py"
Cohesion: 0.15
Nodes (18): Task 7: Assemble picks and props, football_lams(), nba_total(), p_btts(), p_over_goals(), Contract, EloFile, HistoryLine (+10 more)

### Community 12 - "probe_sources.py"
Cohesion: 0.11
Nodes (19): Data sources, Keyed sources (pending key), OpenDota, stats.nba.com, api_football(), balldontlie(), game_log(), load_env() (+11 more)

### Community 13 - "format.ts"
Cohesion: 0.19
Nodes (10): vitest, day, locales, parseDecimal(), peso(), pesos, signed, signedPeso() (+2 more)

### Community 14 - "test_picks.py"
Cohesion: 0.16
Nodes (42): build_game_picks(), build_props(), _normalised(), props_of_day(), _upcoming(), Event, MarketQuote, event() (+34 more)

### Community 15 - "test_sources_opendota.py"
Cohesion: 0.10
Nodes (26): get(), get_json(), make_client(), _Polite, _fetch(), fetch_recent(), _player_games(), _recent_matches() (+18 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.40
Nodes (4): Late updates, Odds, Stats and results, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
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
Cohesion: 0.06
Nodes (38): collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery(), share() (+30 more)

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
Cohesion: 0.16
Nodes (12): data, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths(), getStaticPaths() (+4 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.09
Nodes (16): Props, time(), Props, byStart, day, emptyText(), { meta, picks, props, propsOfDay }, Props (+8 more)

### Community 37 - "PropPage.astro"
Cohesion: 0.14
Nodes (25): Task 12: Picks home — banner, pick cards, props of the day, leg, Props, teams, title, PropDetail, find(), showError() (+17 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (47): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+39 more)

### Community 39 - "i18n.ts"
Cohesion: 0.16
Nodes (8): Props, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, dictionaries, Reason

### Community 40 - "astro"
Cohesion: 0.40
Nodes (4): astro, astro@^5.18.2, collections, guides

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "picks.py"
Cohesion: 0.14
Nodes (11): default_line(), make_dist(), p_over(), project(), _prop(), _prop_id(), _slug(), test_default_line() (+3 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.20
Nodes (9): A. GitHub, B. Cloudflare: project, tokens, analytics, C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes, G. Custom domain (after you own it) (+1 more)

### Community 45 - "TeamResult"
Cohesion: 0.23
Nodes (11): expected(), series_probs(), update(), TeamResult, result(), test_expected(), test_series_probs(), test_series_probs_rejects_even_best_of() (+3 more)

### Community 46 - "pytest"
Cohesion: 0.29
Nodes (10): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), Prop, test_assignment_is_validated(), test_datetimes_are_utc_with_z(), test_prop_dist_discriminator(), test_prop_reasons_capped() (+2 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "Layout.astro"
Cohesion: 0.13
Nodes (14): Props, timers, Props, types, Props, alt, Props, route (+6 more)

### Community 51 - "formatPHT"
Cohesion: 0.13
Nodes (15): { oddsAt, statsAt, nextAt }, Props, freshness(), erfc(), pOver(), Contract, EloFile, HistoryLine (+7 more)

### Community 52 - "_event_picks"
Cohesion: 0.27
Nodes (9): confidence(), is_value(), _event_picks(), pick(), _games_of(), Pick, Reason, test_confidence() (+1 more)

### Community 53 - "blend"
Cohesion: 0.42
Nodes (6): blend(), devig(), implied(), test_blend(), test_devig(), test_implied()

### Community 55 - ".set"
Cohesion: 0.47
Nodes (4): NumberTicker, show(), step(), text()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 345 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 2 — Site` connect `PropsOwl Implementation Plan` to `PropPage.astro`?**
  _High betweenness centrality (0.327) - this node is a cross-community bridge._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.11470985155195682 - nodes in this community are weakly interconnected._
- **Why does `Task 12: Picks home — banner, pick cards, props of the day` connect `PropPage.astro` to `PropsOwl Implementation Plan`?**
  _High betweenness centrality (0.321) - this node is a cross-community bridge._
- **Should `test_record.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09233954451345756 - nodes in this community are weakly interconnected._
- **Should `PropsOwl — design` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._
- **Should `GuidePage.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._