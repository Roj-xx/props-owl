# Graph Report - props-owl  (2026-12-18)

## Corpus Check
- 230 files · ~112,585 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1389 nodes · 3515 edges · 90 communities (74 shown, 16 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 200 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3925f807`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- SlipRail.astro
- PickCard.astro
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
- SourceError
- en/how-data-refreshes.md
- PropsOwl Implementation Plan
- tsconfig.json
- en/how-picks-work.md
- @playwright/test
- stats.test.ts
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
- BuilderApp.ts
- with
- test_sources_opendota.py
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- format.ts
- make-icons.mjs
- TeamResult
- event
- Data sources
- types.py
- en/how-accurate-are-we.md
- confidence.py
- tl/how-accurate-are-we.md
- track.ts
- i18n.ts
- en/start-here.md
- Layout.astro
- fit_model.py
- httpx
- tl/start-here.md
- test_props_model.py
- test_elo.py
- functions/api/feedback.ts
- FeedbackPage.astro
- fit_calibration.py
- admin-feedback.test.ts
- stats.ts
- verifyAccess
- _event_picks
- admin/index.astro
- Kv
- odds.ts
- en/privacy.md
- tl/privacy.md
- .connectedCallback
- RecordPage.astro
- track.ts
- make-icons.mjs
- HomeList.ts
- Phase 2 — Site
- admin.spec.ts
- .set

## God Nodes (most connected - your core abstractions)
1. `t()` - 48 edges
2. `TeamResult` - 43 edges
3. `PlayerGame` - 39 edges
4. `SourceError` - 38 edges
5. `event()` - 38 edges
6. `build_props()` - 35 edges
7. `refresh()` - 34 edges
8. `go()` - 33 edges
9. `Lang` - 32 edges
10. `Event` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `t()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts
- `Task 12: Picks home — banner, pick cards, props of the day` --references--> `reasonText()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/i18n.ts
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (90 total, 16 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.16
Nodes (16): money(), count, desktop, find(), lang, panel, Props, reload() (+8 more)

### Community 4 - "PickCard.astro"
Cohesion: 0.29
Nodes (5): leg, Props, teams, title, Props

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (33): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats() (+25 more)

### Community 6 - "package.json"
Cohesion: 0.17
Nodes (14): @astrojs/check, json-schema-to-typescript, @types/node, typescript, devDependencies, @astrojs/check@^0.9.12, json-schema-to-typescript@^16.0.0, @playwright/test@^1.66.0 (+6 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (55): Task 8: Track record — freeze, grade, summarise, _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending() (+47 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.10
Nodes (41): { needs, pros, cons }, ours, Props, PropDetail, find(), showError(), update(), hit() (+33 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "src/config.ts"
Cohesion: 0.11
Nodes (14): astro, astro@^5.18.2, Props, Props, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME (+6 more)

### Community 14 - "pytest"
Cohesion: 0.14
Nodes (15): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), devig(), implied(), test_blend(), test_devig(), test_implied() (+7 more)

### Community 15 - "SourceError"
Cohesion: 0.13
Nodes (15): Client requirements, Task 6: Source clients against recorded fixtures, call(), get(), readable(), wrap(), safe(), fetch_events() (+7 more)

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
Cohesion: 0.15
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "stats.test.ts"
Cohesion: 0.15
Nodes (15): certs, check(), ACCESS_ENV, AUD, b64(), CERTS, RSA, TEAM (+7 more)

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
Cohesion: 0.11
Nodes (19): { oddsAt, statsAt, nextAt }, Props, time(), freshness(), over(), calibrate(), erfc(), pOver() (+11 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.10
Nodes (18): groups, Props, data, markets, { meta, picks, props }, Props, stats, texts (+10 more)

### Community 37 - "picks.py"
Cohesion: 0.12
Nodes (13): absence_inputs(), inputs(), project(), rotation(), shift(), _capped(), _games_of(), _normalised() (+5 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "BuilderApp.ts"
Cohesion: 0.26
Nodes (12): Task 14: Bet builder, BuilderApp, NumberTicker, addLeg(), clearSlip(), HALF_STAKE, isLeg(), loadSlip() (+4 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (24): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+16 more)

### Community 45 - "test_run.py"
Cohesion: 0.07
Nodes (58): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PicksFile, PropsFile, RecordFile (+50 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (36): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone() (+28 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "format.ts"
Cohesion: 0.17
Nodes (11): Task 12: Picks home — banner, pick cards, props of the day, vitest, day, formatPHT(), locales, oneDecimal(), pesos, signed (+3 more)

### Community 51 - "TeamResult"
Cohesion: 0.16
Nodes (9): _box_score(), fetch_recent(), _result(), _box_scores(), _player_game(), _results(), _tipoff(), PlayerGame (+1 more)

### Community 52 - "event"
Cohesion: 0.10
Nodes (54): plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event() (+46 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "types.py"
Cohesion: 0.17
Nodes (9): _best_of(), fetch_dota(), _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues(), Event (+1 more)

### Community 56 - "en/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): How to use this, What helped and what did not, What that number does not tell you, What we tested

### Community 57 - "confidence.py"
Cohesion: 0.43
Nodes (5): confidence(), is_value(), pick(), test_confidence(), test_is_value()

### Community 58 - "tl/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): Ano ang hindi sinasabi ng numerong iyon, Ano ang nakatulong at ano ang hindi, Ano ang tinest namin, Paano gamitin ito

### Community 59 - "track.ts"
Cohesion: 0.21
Nodes (10): Env, LANGS, oneOf(), onRequestPost(), readBody(), BET_TYPES, EVENT_NAMES, SPORTS (+2 more)

### Community 60 - "i18n.ts"
Cohesion: 0.15
Nodes (7): icons, Props, system, dictionaries, reasonText(), Reason, prop

### Community 61 - "en/start-here.md"
Cohesion: 0.25
Nodes (7): How to read a pick, How we keep score, Keep reading, Limits and safety, Quick start, What you can do, Where the information comes from

### Community 62 - "Layout.astro"
Cohesion: 0.07
Nodes (17): Props, types, Props, guides, Props, points, Props, paths (+9 more)

### Community 63 - "fit_model.py"
Cohesion: 0.20
Nodes (11): project(), calibration(), cases(), chances(), fit(), main(), predict(), read_games() (+3 more)

### Community 64 - "httpx"
Cohesion: 0.22
Nodes (5): fetch_out(), client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error(), client()

### Community 65 - "tl/start-here.md"
Cohesion: 0.25
Nodes (7): Ano ang magagawa mo, Basahin pa, Limitasyon at kaligtasan, Mabilis na simula, Paano basahin ang pick, Paano namin binibilang ang score, Saan galing ang impormasyon

### Community 66 - "test_props_model.py"
Cohesion: 0.17
Nodes (10): calibrate(), default_line(), fit_script(), test_calibrate_ends(), test_calibrate_fixture(), test_default_line(), test_fit_recovers_the_pair(), test_fit_sees_the_cases_the_site_would_drop() (+2 more)

### Community 68 - "test_elo.py"
Cohesion: 0.24
Nodes (12): expected(), map_prob(), series_probs(), update(), result(), test_expected(), test_map_prob_makes_the_series_win_match_elo(), test_series_probs() (+4 more)

### Community 69 - "functions/api/feedback.ts"
Cohesion: 0.29
Nodes (7): Env, LANGS, onRequestPost(), Parsed, parseFeedback(), readBody(), TYPES

### Community 70 - "FeedbackPage.astro"
Cohesion: 0.25
Nodes (4): clean(), len(), Props, types

### Community 71 - "fit_calibration.py"
Cohesion: 0.18
Nodes (4): bands(), cases(), fit(), main()

### Community 72 - "admin-feedback.test.ts"
Cohesion: 0.23
Nodes (8): Ctx, Env, gate(), headers, onRequestDelete(), onRequestGet(), del(), get()

### Community 73 - "stats.ts"
Cohesion: 0.29
Nodes (9): collect(), Env, Group, Rum, rum(), rumQuery(), share(), tally() (+1 more)

### Community 74 - "verifyAccess"
Cohesion: 0.38
Nodes (5): Task 17: Admin analytics page, onRequestGet(), Env, json(), verifyAccess()

### Community 75 - "_event_picks"
Cohesion: 0.26
Nodes (13): Task 7: Assemble picks and props, make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals(), _event_picks() (+5 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.20
Nodes (16): el(), fbError(), Item, items, load(), loadFeedback(), { meta }, num() (+8 more)

### Community 78 - "odds.ts"
Cohesion: 0.21
Nodes (14): parseDecimal(), betsOf(), BetType, combinations(), computeSlip(), Leg, parseAbove(), Parsed (+6 more)

### Community 79 - "en/privacy.md"
Cohesion: 0.40
Nodes (4): Donations, Saved on your device, Suggestions you send, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.40
Nodes (4): Ano ang binibilang namin, Donasyon, Mga suhestiyong ipinadala mo, Naka-save sa device mo

### Community 82 - ".connectedCallback"
Cohesion: 0.35
Nodes (12): find(), readStake(), reload(), render(), reveal(), row(), showError(), update() (+4 more)

### Community 83 - "RecordPage.astro"
Cohesion: 0.17
Nodes (5): Props, Props, items, Props, { record }

### Community 84 - "track.ts"
Cohesion: 0.31
Nodes (6): Props, timers, Props, Sport, track(), sent()

### Community 85 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 86 - "HomeList.ts"
Cohesion: 0.43
Nodes (6): apply(), chosen(), expanded, keys, rows(), update()

### Community 87 - "Phase 2 — Site"
Cohesion: 0.33
Nodes (6): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 15: Guides and track record pages, Task 16: Anonymous analytics

### Community 88 - "admin.spec.ts"
Cohesion: 0.60
Nodes (4): MESSAGES, mock(), mockFeedback(), stats()

### Community 89 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 540 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_run.py`, `Phase 2 — Site`?**
  _High betweenness centrality (0.350) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `_find_result()`) actually correct?**
  _`TeamResult` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07853107344632769 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `Phase 2 — Site` to `BuilderApp.ts`, `format.ts`, `verifyAccess`, `PropsOwl Implementation Plan`?**
  _High betweenness centrality (0.342) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `PropsOwl — design` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._