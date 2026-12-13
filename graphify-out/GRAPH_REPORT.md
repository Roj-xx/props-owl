# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 198 files · ~96,603 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 1196 nodes · 3071 edges · 68 communities (54 shown, 14 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 201 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f0bf846b`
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
- httpx
- format.ts
- test_elo.py
- odds_api.py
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
- _event_picks
- env
- probe_sources.py
- Contract
- with
- PickCard.astro
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- picks.py
- make-icons.mjs
- formatPHT
- event
- Data sources
- BuilderApp.ts
- test_sources_opendota.py
- opendota.py
- content/config.ts
- fit_calibration.py
- picks.spec.ts
- Layout.astro
- pytest
- RecordPage.astro
- blend
- HomeList.ts
- test_props_model.py

## God Nodes (most connected - your core abstractions)
1. `TeamResult` - 43 edges
2. `t()` - 42 edges
3. `SourceError` - 39 edges
4. `event()` - 34 edges
5. `go()` - 32 edges
6. `PlayerGame` - 31 edges
7. `refresh()` - 31 edges
8. `build_props()` - 30 edges
9. `Lang` - 27 edges
10. `build_game_picks()` - 27 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `t()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `reasonText()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (68 total, 14 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.08
Nodes (41): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, BuilderApp, find() (+33 more)

### Community 4 - "TeamResult"
Cohesion: 0.09
Nodes (19): Client requirements, _box_score(), fetch_recent(), call(), _result(), get(), readable(), wrap() (+11 more)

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
Cohesion: 0.10
Nodes (55): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+47 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.11
Nodes (38): { needs, pros, cons }, ours, Props, hit(), leg, prob, Props, stat (+30 more)

### Community 12 - "httpx"
Cohesion: 0.19
Nodes (10): get_json(), make_client(), _Polite, sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_bad_answers_are_source_errors(), test_calls_that_cost_quota_are_not_retried(), test_paces_calls_to_a_rate_limited_host() (+2 more)

### Community 13 - "format.ts"
Cohesion: 0.14
Nodes (15): vitest, PropDetail, find(), showError(), update(), day, locales, oneDecimal() (+7 more)

### Community 14 - "test_elo.py"
Cohesion: 0.40
Nodes (7): expected(), update(), result(), test_expected(), test_update_draw_and_unknown_teams(), test_update_home_win(), test_update_ignores_unplayed()

### Community 15 - "odds_api.py"
Cohesion: 0.43
Nodes (5): fetch_events(), fetch_odds(), _median(), _sport(), test_odds_errors_are_source_errors()

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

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
Nodes (3): @playwright/test, SLUGS, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.06
Nodes (39): Task 17: Admin analytics page, collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery() (+31 more)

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
Cohesion: 0.18
Nodes (10): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+2 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.13
Nodes (14): groups, Props, data, markets, { meta, picks, props }, Props, stats, texts (+6 more)

### Community 37 - "_event_picks"
Cohesion: 0.26
Nodes (9): confidence(), is_value(), _event_picks(), pick(), _games_of(), _normalised(), Reason, test_confidence() (+1 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "Contract"
Cohesion: 0.24
Nodes (13): Task 7: Assemble picks and props, make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals(), Contract (+5 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "PickCard.astro"
Cohesion: 0.20
Nodes (7): paths, Props, leg, Props, teams, title, Props

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.11
Nodes (16): A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run), C. GitHub secrets and variables, D. First run, E. Protect the admin page, Everyday tasks, F. GitHub Actions minutes (+8 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (55): Review Focus, Task 9: Job orchestration (`run.py`), Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer() (+47 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (34): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone() (+26 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, check, dev, gen:types, preview, test:e2e, test:unit

### Community 49 - "picks.py"
Cohesion: 0.21
Nodes (8): default_line(), project(), _capped(), _prop(), _prop_id(), _slug(), Calibration, test_project()

### Community 50 - "make-icons.mjs"
Cohesion: 0.17
Nodes (6): files, owl, pub, svg, mock(), stats()

### Community 51 - "formatPHT"
Cohesion: 0.09
Nodes (25): Task 13: Match page and prop detail, { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), over(), calibrate() (+17 more)

### Community 52 - "event"
Cohesion: 0.13
Nodes (46): build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event(), game(), make_prop() (+38 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "BuilderApp.ts"
Cohesion: 0.22
Nodes (9): Task 12: Picks home — banner, pick cards, props of the day, Props, timers, Props, BetType, EventName, Sport, track() (+1 more)

### Community 56 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 57 - "opendota.py"
Cohesion: 0.17
Nodes (9): _best_of(), fetch_dota(), _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), Event (+1 more)

### Community 59 - "content/config.ts"
Cohesion: 0.40
Nodes (4): astro, astro@^5.18.2, collections, guides

### Community 60 - "fit_calibration.py"
Cohesion: 0.17
Nodes (4): bands(), cases(), fit(), main()

### Community 62 - "Layout.astro"
Cohesion: 0.07
Nodes (26): Props, types, Props, Props, guides, Props, Props, alt (+18 more)

### Community 63 - "pytest"
Cohesion: 0.16
Nodes (10): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), test_a_prop_frozen_before_calibration_still_loads(), test_assignment_is_validated(), test_datetimes_are_utc_with_z(), test_prop_dist_discriminator(), test_prop_reasons_capped() (+2 more)

### Community 64 - "RecordPage.astro"
Cohesion: 0.13
Nodes (7): Props, Props, items, Props, { record }, Props, sports

### Community 65 - "blend"
Cohesion: 0.26
Nodes (9): series_probs(), blend(), devig(), implied(), test_series_probs(), test_series_probs_rejects_even_best_of(), test_blend(), test_devig() (+1 more)

### Community 66 - "HomeList.ts"
Cohesion: 0.50
Nodes (4): apply(), chosen(), expanded, keys

### Community 67 - "test_props_model.py"
Cohesion: 0.26
Nodes (8): calibrate(), fit_script(), test_calibrate_ends(), test_calibrate_fixture(), test_default_line(), test_fit_recovers_the_pair(), test_fit_sees_the_cases_the_site_would_drop(), test_p_over_fixture()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 433 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 2 — Site` connect `BuilderApp.ts` to `PropsOwl Implementation Plan`, `formatPHT`, `track.ts`, `BuilderApp.ts`?**
  _High betweenness centrality (0.338) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BuilderApp.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08235294117647059 - nodes in this community are weakly interconnected._
- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `BuilderApp.ts`, `test_run.py`?**
  _High betweenness centrality (0.337) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `TeamResult` be split into smaller, more focused modules?**
  _Cohesion score 0.09494949494949495 - nodes in this community are weakly interconnected._