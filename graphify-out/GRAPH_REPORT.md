# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 207 files · ~102,974 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1275 nodes · 3343 edges · 66 communities (52 shown, 14 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 202 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `06114409`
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
- format.ts
- make-icons.mjs
- odds_api.py
- event
- Data sources
- opendota.py
- test_sources_opendota.py
- confidence.py
- guides.ts
- fit_model.py
- t
- types.py
- ref_node_fs
- SlipRail.astro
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

## Communities (66 total, 14 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.09
Nodes (49): Task 14: Bet builder, Props, timers, BuilderApp, find(), readStake(), reload(), render() (+41 more)

### Community 4 - "TeamResult"
Cohesion: 0.31
Nodes (6): _box_scores(), fetch_recent(), _player_game(), _results(), _tipoff(), TeamResult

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
Cohesion: 0.11
Nodes (54): Task 8: Track record — freeze, grade, summarise, _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+46 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.09
Nodes (40): { needs, pros, cons }, ours, Props, PropDetail, find(), showError(), update(), hit() (+32 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "Layout.astro"
Cohesion: 0.11
Nodes (14): Props, Props, alt, Props, route, Props, assertHelpline(), CF_BEACON_TOKEN (+6 more)

### Community 14 - "pytest"
Cohesion: 0.18
Nodes (15): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), devig(), implied(), test_blend(), test_devig(), test_implied() (+7 more)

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
Cohesion: 0.12
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.06
Nodes (39): Task 17: Admin analytics page, collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery() (+31 more)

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
Cohesion: 0.08
Nodes (25): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 15: Guides and track record pages, Task 16: Anonymous analytics, vitest, { oddsAt, statsAt, nextAt } (+17 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.15
Nodes (12): data, markets, { meta, picks, props }, Props, stats, texts, views, Data (+4 more)

### Community 37 - "picks.py"
Cohesion: 0.11
Nodes (18): absence_inputs(), inputs(), project(), rotation(), shift(), default_line(), project(), _capped() (+10 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.14
Nodes (22): Task 7: Assemble picks and props, calibrate(), make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals() (+14 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "test_elo.py"
Cohesion: 0.27
Nodes (10): expected(), series_probs(), update(), result(), test_expected(), test_series_probs(), test_series_probs_rejects_even_best_of(), test_update_draw_and_unknown_teams() (+2 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (17): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+9 more)

### Community 45 - "test_run.py"
Cohesion: 0.07
Nodes (58): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PicksFile, PropsFile, RecordFile (+50 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (35): bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone(), test_an_unreadable_box_score_file_gives_no_games() (+27 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.25
Nodes (7): json-schema-to-typescript, json-schema-to-typescript@^16.0.0, $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "format.ts"
Cohesion: 0.07
Nodes (29): time(), paths, Props, leg, Props, teams, title, items (+21 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 51 - "odds_api.py"
Cohesion: 0.23
Nodes (9): Client requirements, Task 6: Source clients against recorded fixtures, readable(), wrap(), safe(), fetch_events(), fetch_odds(), _median() (+1 more)

### Community 52 - "event"
Cohesion: 0.11
Nodes (53): plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event() (+45 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "opendota.py"
Cohesion: 0.28
Nodes (6): _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), SourceError

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 57 - "confidence.py"
Cohesion: 0.43
Nodes (5): confidence(), is_value(), pick(), test_confidence(), test_is_value()

### Community 59 - "guides.ts"
Cohesion: 0.29
Nodes (5): collections, guides, guidePaths(), getStaticPaths(), getStaticPaths()

### Community 60 - "fit_model.py"
Cohesion: 0.11
Nodes (12): bands(), cases(), fit(), main(), calibration(), chances(), fit(), main() (+4 more)

### Community 62 - "t"
Cohesion: 0.07
Nodes (27): Task 12: Picks home — banner, pick cards, props of the day, Props, types, groups, Props, Props, Props, guides (+19 more)

### Community 64 - "types.py"
Cohesion: 0.12
Nodes (10): _normalised(), fetch_out(), _best_of(), fetch_dota(), Event, MarketQuote, client(), test_each_teams_latest_report_counts() (+2 more)

### Community 66 - "SlipRail.astro"
Cohesion: 0.27
Nodes (10): apply(), chosen(), expanded, keys, rows(), update(), enter(), glide() (+2 more)

### Community 70 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 462 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `contract.ts`, `test_run.py`?**
  _High betweenness centrality (0.334) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.08831306187202538 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `contract.ts` to `PropsOwl Implementation Plan`, `SlipRail.astro`, `track.ts`, `t`?**
  _High betweenness centrality (0.331) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07853107344632769 - nodes in this community are weakly interconnected._