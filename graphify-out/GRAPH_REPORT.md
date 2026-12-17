# Graph Report - props-owl  (2026-12-17)

## Corpus Check
- 215 files · ~105,417 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1309 nodes · 3381 edges · 70 communities (56 shown, 14 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 198 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c4842406`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- SlipRail.astro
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
- odds_api.py
- event
- Data sources
- opendota.py
- en/how-accurate-are-we.md
- confidence.py
- tl/how-accurate-are-we.md
- guides.ts
- picks.spec.ts
- Layout.astro
- fit_model.py
- types.py
- ref_node_fs
- i18n.ts
- admin/index.astro
- en/privacy.md
- tl/privacy.md

## God Nodes (most connected - your core abstractions)
1. `t()` - 45 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `SourceError` - 38 edges
5. `event()` - 38 edges
6. `build_props()` - 35 edges
7. `refresh()` - 34 edges
8. `go()` - 33 edges
9. `Lang` - 29 edges
10. `Event` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Client requirements` --references--> `SourceError`  [INFERRED]
  docs/data-sources.md → pipeline/propsowl/sources/types.py
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (70 total, 14 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.06
Nodes (68): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, Props (+60 more)

### Community 4 - "TeamResult"
Cohesion: 0.31
Nodes (6): _box_scores(), fetch_recent(), _player_game(), _results(), _tipoff(), TeamResult

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (34): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats() (+26 more)

### Community 6 - "package.json"
Cohesion: 0.16
Nodes (15): @astrojs/check, json-schema-to-typescript, @types/node, typescript, devDependencies, astro@^5.18.2, @astrojs/check@^0.9.12, json-schema-to-typescript@^16.0.0 (+7 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (55): Task 8: Track record — freeze, grade, summarise, _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+47 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.10
Nodes (39): { needs, pros, cons }, ours, Props, PropDetail, find(), showError(), update(), hit() (+31 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "src/config.ts"
Cohesion: 0.16
Nodes (9): astro, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, SITE_URL, collections (+1 more)

### Community 14 - "pytest"
Cohesion: 0.20
Nodes (7): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), test_a_prop_frozen_before_calibration_still_loads(), test_prop_dist_discriminator(), test_sample_files_validate(), test_schema_files_current()

### Community 15 - "TeamResult"
Cohesion: 0.13
Nodes (8): _box_score(), fetch_recent(), call(), _result(), get(), fetch_mlbb(), page(), _match()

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
Nodes (3): @playwright/test, SLUGS, ROUTES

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
Cohesion: 0.25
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

### Community 36 - "PicksHome.astro"
Cohesion: 0.15
Nodes (12): data, markets, { meta, picks, props }, Props, stats, texts, views, Data (+4 more)

### Community 37 - "picks.py"
Cohesion: 0.10
Nodes (17): absence_inputs(), inputs(), plain_name(), project(), rotation(), shift(), _capped(), _prop() (+9 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.12
Nodes (23): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+15 more)

### Community 40 - "Contract"
Cohesion: 0.14
Nodes (22): Task 7: Assemble picks and props, calibrate(), make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals() (+14 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "test_elo.py"
Cohesion: 0.16
Nodes (18): expected(), series_probs(), update(), devig(), implied(), result(), test_expected(), test_series_probs() (+10 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (22): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+14 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (56): Review Focus, Task 9: Job orchestration (`run.py`), Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer() (+48 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (35): bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone(), test_an_unreadable_box_score_file_gives_no_games() (+27 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "RecordPage.astro"
Cohesion: 0.08
Nodes (22): vitest, time(), paths, Props, leg, Props, teams, title (+14 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 51 - "odds_api.py"
Cohesion: 0.23
Nodes (9): Client requirements, Task 6: Source clients against recorded fixtures, readable(), wrap(), safe(), fetch_events(), fetch_odds(), _median() (+1 more)

### Community 52 - "event"
Cohesion: 0.11
Nodes (53): blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event(), game() (+45 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "opendota.py"
Cohesion: 0.28
Nodes (6): _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), SourceError

### Community 56 - "en/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): How to use this, What helped and what did not, What that number does not tell you, What we tested

### Community 57 - "confidence.py"
Cohesion: 0.43
Nodes (5): confidence(), is_value(), pick(), test_confidence(), test_is_value()

### Community 58 - "tl/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): Ano ang hindi sinasabi ng numerong iyon, Ano ang nakatulong at ano ang hindi, Ano ang tinest namin, Paano gamitin ito

### Community 59 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 62 - "Layout.astro"
Cohesion: 0.08
Nodes (19): Props, types, Props, Props, Props, Props, guides, Props (+11 more)

### Community 63 - "fit_model.py"
Cohesion: 0.12
Nodes (14): default_line(), project(), bands(), fit(), main(), calibration(), cases(), chances() (+6 more)

### Community 64 - "types.py"
Cohesion: 0.12
Nodes (10): _normalised(), fetch_out(), _best_of(), fetch_dota(), Event, MarketQuote, client(), test_each_teams_latest_report_counts() (+2 more)

### Community 65 - "ref_node_fs"
Cohesion: 0.20
Nodes (3): checks, mock(), stats()

### Community 71 - "i18n.ts"
Cohesion: 0.13
Nodes (14): Task 12: Picks home — banner, pick cards, props of the day, groups, Props, Props, sports, icons, Props, system (+6 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.36
Nodes (9): el(), load(), { meta }, num(), pct(), ranked(), render(), Stats (+1 more)

### Community 79 - "en/privacy.md"
Cohesion: 0.50
Nodes (3): Donations, Saved on your device, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.50
Nodes (3): Ano ang binibilang namin, Donasyon, Naka-save sa device mo

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 487 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `SlipRail.astro`, `test_run.py`?**
  _High betweenness centrality (0.329) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.05880665519219736 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `SlipRail.astro` to `PropsOwl Implementation Plan`, `track.ts`, `i18n.ts`?**
  _High betweenness centrality (0.326) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07814207650273224 - nodes in this community are weakly interconnected._