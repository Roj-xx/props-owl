# Graph Report - props-owl  (2026-12-19)

## Corpus Check
- 231 files · ~455,436 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1358 nodes · 3450 edges · 85 communities (70 shown, 15 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 245 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `359d786e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- SlipRail.astro
- opendota.py
- run.py
- package.json
- PropsOwl — design
- propsowl
- test_record.py
- PropsOwl design direction
- t
- MatchPage.astro
- src/config.ts
- schema.py
- tasks
- en/how-data-refreshes.md
- steps
- tsconfig.json
- en/how-picks-work.md
- @playwright/test
- stats.test.ts
- tl/how-data-refreshes.md
- tl/how-picks-work.md
- en/single.md
- get_json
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
- test_schedule.py
- picks.py
- env
- probe_sources.py
- Event
- with
- Layout.astro
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- format.ts
- ref_node_fs
- get
- test_picks.py
- Data sources
- refresh.yml
- en/how-accurate-are-we.md
- TeamResult
- tl/how-accurate-are-we.md
- track.ts
- TeamResult
- en/start-here.md
- i18n.ts
- fit_model.py
- pytest
- tl/start-here.md
- with
- choose
- guides.ts
- functions/api/feedback.ts
- FeedbackPage.astro
- PicksHome.astro
- admin-feedback.test.ts
- stats.ts
- ParlayDemo
- test_props_model.py
- admin/index.astro
- Kv
- PropsOwl Implementation Plan
- en/privacy.md
- tl/privacy.md
- ThemeSwitch.astro
- pandascore.py
- admin.spec.ts

## God Nodes (most connected - your core abstractions)
1. `SourceError` - 52 edges
2. `t()` - 46 edges
3. `go()` - 44 edges
4. `TeamResult` - 43 edges
5. `refresh()` - 41 edges
6. `PlayerGame` - 37 edges
7. `Lang` - 31 edges
8. `build_props()` - 30 edges
9. `read()` - 30 edges
10. `Meta` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Task 3: Odds math, Elo, series probabilities` --references--> `TeamResult`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 17: Admin analytics page` --references--> `verifyAccess()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/functions/lib/access.ts
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Task 9: Job orchestration (`run.py`)` --references--> `can_spend()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/budget.py
- `Task 8: Track record — freeze, grade, summarise` --references--> `summarize()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/record.py

## Import Cycles
- None detected.

## Communities (85 total, 15 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.06
Nodes (63): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, Task 17: Admin analytics page (+55 more)

### Community 4 - "opendota.py"
Cohesion: 0.19
Nodes (9): Client requirements, Task 6: Source clients against recorded fixtures, wrap(), safe(), _fetch(), fetch_recent(), _recent_matches(), _tier1_leagues() (+1 more)

### Community 5 - "run.py"
Cohesion: 0.15
Nodes (18): _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats(), _key(), _load() (+10 more)

### Community 6 - "package.json"
Cohesion: 0.17
Nodes (14): @astrojs/check, json-schema-to-typescript, @types/node, typescript, devDependencies, @astrojs/check@^0.9.12, json-schema-to-typescript@^16.0.0, @playwright/test@^1.66.0 (+6 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (57): _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending(), _outcome() (+49 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "t"
Cohesion: 0.11
Nodes (32): { needs, pros, cons }, ours, Props, PropDetail, find(), showError(), update(), hit() (+24 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.16
Nodes (12): data, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths(), getStaticPaths() (+4 more)

### Community 13 - "src/config.ts"
Cohesion: 0.15
Nodes (10): astro, astro@^5.18.2, assertHelpline(), CF_BEACON_TOKEN, CONTACT_EMAIL, HELPLINE_NUMBER, SITE_NAME, SITE_URL (+2 more)

### Community 14 - "schema.py"
Cohesion: 0.13
Nodes (18): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), expected(), rate(), result(), test_a_win_moves_both_teams_and_twice_as_far_while_they_are_new(), test_expected() (+10 more)

### Community 15 - "tasks"
Cohesion: 0.17
Nodes (12): tasks, on, push, schedule, workflow_dispatch, branches, paths, cron (+4 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Injuries, Odds, Results and stats, When an update is late, Where the NBA player stats come from

### Community 17 - "steps"
Cohesion: 0.20
Nodes (10): refresh, runs-on, steps, timeout-minutes, id, if, name, run (+2 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.33
Nodes (5): Keeping score, Likely is not the same as profitable, Player picks, What makes the list, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.12
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "stats.test.ts"
Cohesion: 0.15
Nodes (15): certs, check(), ACCESS_ENV, AUD, b64(), CERTS, RSA, TEAM (+7 more)

### Community 22 - "tl/how-data-refreshes.md"
Cohesion: 0.33
Nodes (5): Injuries, Kapag late ang update, Odds, Resulta at stats, Saan galing ang NBA player stats

### Community 23 - "tl/how-picks-work.md"
Cohesion: 0.33
Nodes (5): Ang malamang manalo ay hindi laging sulit, Ano ang nakakapasok sa listahan, Pagbibilang, Picks sa player, Sino ang mananalo

### Community 24 - "en/single.md"
Cohesion: 0.50
Nodes (3): Example, In the builder, What the odds say

### Community 25 - "get_json"
Cohesion: 0.15
Nodes (12): get_json(), make_client(), _Polite, _rate_limit_wait(), sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_a_rate_limit_waits_out_the_window(), test_a_server_error_is_retried_after_a_second() (+4 more)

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
Nodes (19): vitest, { oddsAt, statsAt, nextAt }, Props, freshness(), sideProb(), over(), calibrate(), erfc() (+11 more)

### Community 36 - "test_schedule.py"
Cohesion: 0.19
Nodes (18): main(), catchup_plan(), next_run(), parse_manual(), Plan, plan_for(), SportMeta, _meta() (+10 more)

### Community 37 - "picks.py"
Cohesion: 0.12
Nodes (11): absence_inputs(), inputs(), plain_name(), project(), rotation(), shift(), default_line(), _prop() (+3 more)

### Community 38 - "env"
Cohesion: 0.14
Nodes (14): API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN, GH_TOKEN, HELPLINE_NUMBER, ODDS_API_KEY (+6 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.12
Nodes (22): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+14 more)

### Community 40 - "Event"
Cohesion: 0.23
Nodes (6): fetch_out(), Event, client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error(), test_the_fit_and_the_site_see_the_same_numbers()

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "Layout.astro"
Cohesion: 0.12
Nodes (12): Props, timers, Props, Props, alt, Props, route, Props (+4 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (24): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once) (+16 more)

### Community 45 - "test_run.py"
Cohesion: 0.06
Nodes (71): Review Focus, Task 9: Job orchestration (`run.py`), Calibration, Contract, Meta, PicksFile, PropsFile, Reason (+63 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.17
Nodes (34): fetch_recent(), bdl_fixture(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone(), test_an_unreadable_box_score_file_gives_no_games() (+26 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "format.ts"
Cohesion: 0.07
Nodes (27): Task 12: Picks home — banner, pick cards, props of the day, time(), paths, Props, leg, Props, teams, title (+19 more)

### Community 50 - "ref_node_fs"
Cohesion: 0.14
Nodes (5): files, owl, pub, svg, checks

### Community 51 - "get"
Cohesion: 0.23
Nodes (8): get(), fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota(), MarketQuote

### Community 52 - "test_picks.py"
Cohesion: 0.16
Nodes (33): build_props(), _out_list(), event(), form(), game(), quote(), season(), squad_games() (+25 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "refresh.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 56 - "en/how-accurate-are-we.md"
Cohesion: 0.50
Nodes (3): The real score, What those numbers do not tell you, What we tested

### Community 57 - "TeamResult"
Cohesion: 0.20
Nodes (6): _box_score(), fetch_recent(), call(), _result(), PlanLimit, TeamResult

### Community 58 - "tl/how-accurate-are-we.md"
Cohesion: 0.50
Nodes (3): Ang totoong score, Ano ang hindi sinasabi ng mga numerong iyon, Ano ang tinest namin

### Community 59 - "track.ts"
Cohesion: 0.21
Nodes (9): Env, LANGS, oneOf(), onRequestPost(), BET_TYPES, EVENT_NAMES, SPORTS, post() (+1 more)

### Community 60 - "TeamResult"
Cohesion: 0.16
Nodes (7): readable(), _box_scores(), _player_game(), _results(), _tipoff(), PlayerGame, read_games()

### Community 61 - "en/start-here.md"
Cohesion: 0.40
Nodes (4): How to read a pick, Keep reading, Limits and safety, Where the data comes from

### Community 62 - "i18n.ts"
Cohesion: 0.08
Nodes (23): Props, types, Props, Props, guides, Props, Props, points (+15 more)

### Community 63 - "fit_model.py"
Cohesion: 0.13
Nodes (9): at_lines(), calibration(), fit(), main(), predict(), rated(), read_reports(), ridge() (+1 more)

### Community 64 - "pytest"
Cohesion: 0.29
Nodes (8): blend(), devig(), implied(), _winner(), _won(), test_blend(), test_devig(), test_implied()

### Community 65 - "tl/start-here.md"
Cohesion: 0.40
Nodes (4): Basahin pa, Limitasyon at kaligtasan, Paano basahin ang pick, Saan galing ang data

### Community 66 - "with"
Cohesion: 0.25
Nodes (8): with, cache, cache-dependency-glob, cache-dependency-path, enable-cache, node-version, persist-credentials, ref

### Community 67 - "choose"
Cohesion: 0.21
Nodes (10): build_game_picks(), choose(), site_date(), _upcoming(), going_out(), ids(), option(), test_one_pick_per_match() (+2 more)

### Community 68 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 69 - "functions/api/feedback.ts"
Cohesion: 0.27
Nodes (7): Env, LANGS, onRequestPost(), Parsed, parseFeedback(), TYPES, readBody()

### Community 70 - "FeedbackPage.astro"
Cohesion: 0.25
Nodes (4): clean(), len(), Props, types

### Community 71 - "PicksHome.astro"
Cohesion: 0.29
Nodes (4): days, items, { picks, props }, Props

### Community 72 - "admin-feedback.test.ts"
Cohesion: 0.18
Nodes (11): Ctx, Env, gate(), headers, onRequestDelete(), onRequestGet(), Env, json() (+3 more)

### Community 73 - "stats.ts"
Cohesion: 0.27
Nodes (10): collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery(), share() (+2 more)

### Community 75 - "test_props_model.py"
Cohesion: 0.21
Nodes (12): calibrate(), make_dist(), p_over(), NormalDist, PoissonDist, fit_script(), test_calibrate_ends(), test_calibrate_fixture() (+4 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.20
Nodes (16): el(), fbError(), Item, items, load(), loadFeedback(), { meta }, num() (+8 more)

### Community 78 - "PropsOwl Implementation Plan"
Cohesion: 0.09
Nodes (19): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+11 more)

### Community 79 - "en/privacy.md"
Cohesion: 0.33
Nodes (5): Contact, Donations, Saved on your device, Suggestions you send, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.33
Nodes (5): Ano ang binibilang namin, Contact, Donasyon, Mga suhestiyong ipinadala mo, Naka-save sa device mo

### Community 81 - "ThemeSwitch.astro"
Cohesion: 0.40
Nodes (3): icons, Props, system

### Community 83 - "pandascore.py"
Cohesion: 0.29
Nodes (3): fetch_mlbb(), page(), _match()

### Community 85 - "admin.spec.ts"
Cohesion: 0.60
Nodes (4): MESSAGES, mock(), mockFeedback(), stats()

## Knowledge Gaps
- **2 isolated node(s):** `propsowl`, `astro/tsconfigs/strict`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 538 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `SlipRail.astro`, `test_run.py`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 18 INFERRED edges - model-reasoned connections that need verification._
- **What connects `propsowl`, `astro/tsconfigs/strict` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.063568010936432 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `SlipRail.astro` to `format.ts`, `PropsOwl Implementation Plan`?**
  _High betweenness centrality (0.344) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `rate()`) actually correct?**
  _`TeamResult` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14772727272727273 - nodes in this community are weakly interconnected._