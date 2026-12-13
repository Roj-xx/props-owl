# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 202 files · ~99,846 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1240 nodes · 3223 edges · 64 communities (50 shown, 14 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 208 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1a0edb32`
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
- RecordPage.astro
- test_elo.py
- Event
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
- PropPage.astro
- t
- picks.py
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
- astro
- fit_model.py
- picks.spec.ts
- Layout.astro
- HomeList.ts

## God Nodes (most connected - your core abstractions)
1. `t()` - 43 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `SourceError` - 39 edges
5. `event()` - 37 edges
6. `build_props()` - 35 edges
7. `refresh()` - 32 edges
8. `go()` - 32 edges
9. `Prop` - 28 edges
10. `Lang` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Task 7: Assemble picks and props` --references--> `props_of_day()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/picks.py
- `Review Focus` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py
- `Task 7: Assemble picks and props` --references--> `test_thin_history_is_low()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_picks.py

## Import Cycles
- None detected.

## Communities (64 total, 14 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.08
Nodes (45): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, Props (+37 more)

### Community 4 - "TeamResult"
Cohesion: 0.12
Nodes (16): Client requirements, Task 6: Source clients against recorded fixtures, _box_score(), fetch_recent(), call(), _result(), readable(), wrap() (+8 more)

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (32): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_odds(), _fetch_stats(), _key() (+24 more)

### Community 6 - "package.json"
Cohesion: 0.14
Nodes (17): @astrojs/check, json-schema-to-typescript, motion, @types/node, typescript, dependencies, motion@^15.0.2, devDependencies (+9 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.07
Nodes (70): Phase 1 — Data pipeline, Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), Task 3: Odds math, Elo, series probabilities, Task 4: Props model, totals model, confidence, Task 5: Schedule slots and odds budget guard, Task 8: Track record — freeze, grade, summarise, build(), main() (+62 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.12
Nodes (26): { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs }, Props (+18 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.18
Nodes (10): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+2 more)

### Community 13 - "RecordPage.astro"
Cohesion: 0.11
Nodes (11): Props, paths, Props, Props, leg, Props, teams, title (+3 more)

### Community 14 - "test_elo.py"
Cohesion: 0.27
Nodes (10): expected(), series_probs(), update(), result(), test_expected(), test_series_probs(), test_series_probs_rejects_even_best_of(), test_update_draw_and_unknown_teams() (+2 more)

### Community 15 - "Event"
Cohesion: 0.13
Nodes (14): _normalised(), get(), fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota() (+6 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.17
Nodes (11): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 3 — Automation and launch, PropsOwl Implementation Plan, Task 0: Tooling, repo, graphify, skills (+3 more)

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
Cohesion: 0.33
Nodes (5): Bakit minsan luma ang odds, Kapag late ang update, Odds, Saan galing ang NBA player stats, Stats at resulta

### Community 23 - "tl/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Mga label, Pagbibilang, Player props, Sino ang mananalo

### Community 24 - "en/single.md"
Cohesion: 0.50
Nodes (3): Example, In the builder, What the odds say

### Community 25 - "http.py"
Cohesion: 0.19
Nodes (10): get_json(), make_client(), _Polite, sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_bad_answers_are_source_errors(), test_calls_that_cost_quota_are_not_retried(), test_paces_calls_to_a_rate_limited_host() (+2 more)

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
Cohesion: 0.09
Nodes (34): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+26 more)

### Community 36 - "t"
Cohesion: 0.07
Nodes (31): Props, groups, Props, Props, Props, guides, Props, Props (+23 more)

### Community 37 - "picks.py"
Cohesion: 0.13
Nodes (14): absence_inputs(), inputs(), plain_name(), project(), rotation(), shift(), default_line(), project() (+6 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.16
Nodes (20): Task 7: Assemble picks and props, calibrate(), make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals() (+12 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "fit_model.py"
Cohesion: 0.22
Nodes (9): calibration(), chances(), fit(), main(), predict(), read_games(), read_reports(), ridge() (+1 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (17): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+9 more)

### Community 45 - "test_run.py"
Cohesion: 0.07
Nodes (59): Review Focus, Task 9: Job orchestration (`run.py`), Calibration, Contract, EloFile, Meta, PicksFile, PropsFile (+51 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.17
Nodes (34): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone() (+26 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "format.ts"
Cohesion: 0.14
Nodes (13): Task 12: Picks home — banner, pick cards, props of the day, vitest, day, locales, oneDecimal(), peso(), pesos, signed (+5 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.17
Nodes (6): files, owl, pub, svg, mock(), stats()

### Community 51 - "admin/index.astro"
Cohesion: 0.13
Nodes (17): { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), el(), load(), { meta } (+9 more)

### Community 52 - "event"
Cohesion: 0.10
Nodes (57): blend(), devig(), implied(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming() (+49 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "opendota.py"
Cohesion: 0.27
Nodes (5): _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues()

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 57 - "_event_picks"
Cohesion: 0.31
Nodes (7): confidence(), is_value(), _event_picks(), pick(), _games_of(), test_confidence(), test_is_value()

### Community 59 - "astro"
Cohesion: 0.40
Nodes (4): astro, astro@^5.18.2, collections, guides

### Community 60 - "fit_model.py"
Cohesion: 0.12
Nodes (4): bands(), cases(), fit(), main()

### Community 62 - "Layout.astro"
Cohesion: 0.09
Nodes (15): Props, types, alt, Props, route, Props, refresh(), show() (+7 more)

### Community 66 - "HomeList.ts"
Cohesion: 0.50
Nodes (4): apply(), chosen(), expanded, keys

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 450 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_record.py`, `BuilderApp.ts`, `test_run.py`?**
  _High betweenness centrality (0.392) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08208020050125313 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `BuilderApp.ts` to `format.ts`, `track.ts`, `PropsOwl Implementation Plan`?**
  _High betweenness centrality (0.374) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `TeamResult` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._