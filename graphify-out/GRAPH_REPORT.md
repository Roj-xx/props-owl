# Graph Report - props-owl  (2026-12-19)

## Corpus Check
- 243 files · ~476,755 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1408 nodes · 3598 edges · 85 communities (71 shown, 14 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 249 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ebc4ddcd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- SlipRail.astro
- SourceError
- run.py
- package.json
- PropsOwl — design
- propsowl
- test_record.py
- PropsOwl design direction
- analysis.ts
- MatchPage.astro
- src/config.ts
- test_elo.py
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
- PicksHome.astro
- picks.py
- env
- probe_sources.py
- PropsOwl Implementation Plan
- with
- Layout.astro
- PropsOwl: setup and operations
- builder.spec.ts
- test_run.py
- test_sources_keyed.py
- gen-types.mjs
- scripts
- format.ts
- make-icons.mjs
- nba_stats.py
- event
- Data sources
- refresh.yml
- en/how-accurate-are-we.md
- confidence.py
- tl/how-accurate-are-we.md
- track.ts
- httpx
- en/start-here.md
- Lang
- fit_model.py
- types.py
- tl/start-here.md
- with
- HomeList.ts
- functions/api/feedback.ts
- FeedbackPage.astro
- test_sources_opendota.py
- admin-feedback.test.ts
- stats.ts
- opendota.py
- test_props_model.py
- admin/index.astro
- Kv
- pytest
- en/privacy.md
- tl/privacy.md
- guides.ts
- .set
- get
- admin.spec.ts

## God Nodes (most connected - your core abstractions)
1. `SourceError` - 53 edges
2. `t()` - 49 edges
3. `TeamResult` - 44 edges
4. `PlayerGame` - 41 edges
5. `event()` - 38 edges
6. `refresh()` - 36 edges
7. `build_props()` - 35 edges
8. `go()` - 34 edges
9. `Lang` - 33 edges
10. `Event` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Task 16: Anonymous analytics` --references--> `track()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/src/lib/track.ts
- `Task 17: Admin analytics page` --references--> `verifyAccess()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → site/functions/lib/access.ts
- `Client requirements` --references--> `SourceError`  [INFERRED]
  docs/data-sources.md → pipeline/propsowl/sources/types.py
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py
- `Task 9: Job orchestration (`run.py`)` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (85 total, 14 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.08
Nodes (52): Task 14: Bet builder, Props, timers, BuilderApp, find(), readStake(), reload(), render() (+44 more)

### Community 4 - "SourceError"
Cohesion: 0.15
Nodes (11): _box_score(), fetch_recent(), call(), _result(), wrap(), safe(), PlanLimit, SourceError (+3 more)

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
Cohesion: 0.09
Nodes (62): Phase 1 — Data pipeline, Task 3: Odds math, Elo, series probabilities, Task 4: Props model, totals model, confidence, Task 5: Schedule slots and odds budget guard, Task 6: Source clients against recorded fixtures, Task 8: Track record — freeze, grade, summarise, _with_pra(), _find_result() (+54 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.08
Nodes (34): best, cards, { meta, picks, props, propsOfDay }, Props, { needs, pros, cons }, ours, Props, points (+26 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.14
Nodes (14): Task 13: Match page and prop detail, data, order, picks, Props, props, loadData(), getStaticPaths() (+6 more)

### Community 13 - "src/config.ts"
Cohesion: 0.16
Nodes (10): astro, astro@^5.18.2, assertHelpline(), CF_BEACON_TOKEN, CONTACT_EMAIL, HELPLINE_NUMBER, SITE_NAME, SITE_URL (+2 more)

### Community 14 - "test_elo.py"
Cohesion: 0.24
Nodes (12): expected(), map_prob(), series_probs(), update(), result(), test_expected(), test_map_prob_makes_the_series_win_match_elo(), test_series_probs() (+4 more)

### Community 15 - "tasks"
Cohesion: 0.17
Nodes (12): tasks, on, push, schedule, workflow_dispatch, branches, paths, cron (+4 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Injuries, Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "steps"
Cohesion: 0.20
Nodes (10): refresh, runs-on, steps, timeout-minutes, id, if, name, run (+2 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.12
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

### Community 25 - "get_json"
Cohesion: 0.30
Nodes (9): get_json(), make_client(), sleeps(), test_500_after_retries_is_a_source_error_without_the_query(), test_a_rate_limit_waits_out_the_window(), test_a_server_error_is_retried_after_a_second(), test_bad_answers_are_source_errors(), test_calls_that_cost_quota_are_not_retried() (+1 more)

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
Cohesion: 0.12
Nodes (22): Task 11: Client libraries — format, probability, builder math, freshness, slip, leg, Props, teams, title, pickTitle(), propTitle(), sideProb() (+14 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.15
Nodes (12): data, markets, { meta, picks, props }, Props, stats, texts, views, Data (+4 more)

### Community 37 - "picks.py"
Cohesion: 0.11
Nodes (15): absence_inputs(), inputs(), project(), rotation(), shift(), _capped(), _normalised(), _prop() (+7 more)

### Community 38 - "env"
Cohesion: 0.14
Nodes (14): API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN, GH_TOKEN, HELPLINE_NUMBER, ODDS_API_KEY (+6 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "PropsOwl Implementation Plan"
Cohesion: 0.12
Nodes (16): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 2 — Site, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+8 more)

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "Layout.astro"
Cohesion: 0.10
Nodes (15): Props, Props, alt, Props, route, Props, PropDetail, find() (+7 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (24): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+16 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (57): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PendingFile, PicksFile, PropsFile (+49 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.15
Nodes (37): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), client(), football(), load() (+29 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "format.ts"
Cohesion: 0.07
Nodes (26): vitest, { oddsAt, statsAt, nextAt }, Props, time(), leg, prob, Props, stat (+18 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.13
Nodes (5): files, owl, pub, svg, checks

### Community 51 - "nba_stats.py"
Cohesion: 0.13
Nodes (8): readable(), fetch_out(), _box_scores(), _player_game(), _results(), _tipoff(), read_games(), read_reports()

### Community 52 - "event"
Cohesion: 0.11
Nodes (53): plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), event(), game() (+45 more)

### Community 53 - "Data sources"
Cohesion: 0.17
Nodes (11): API-Football, BALLDONTLIE, Client requirements, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore (+3 more)

### Community 55 - "refresh.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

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
Nodes (9): Env, LANGS, oneOf(), onRequestPost(), BET_TYPES, EVENT_NAMES, SPORTS, post() (+1 more)

### Community 60 - "httpx"
Cohesion: 0.70
Nodes (3): client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error()

### Community 61 - "en/start-here.md"
Cohesion: 0.25
Nodes (7): How to read a pick, How we keep score, Keep reading, Limits and safety, Quick start, What you can do, Where the information comes from

### Community 62 - "Lang"
Cohesion: 0.07
Nodes (27): Task 12: Picks home — banner, pick cards, props of the day, Props, types, groups, Props, Props, Props, guides (+19 more)

### Community 63 - "fit_model.py"
Cohesion: 0.13
Nodes (13): default_line(), project(), bands(), fit(), main(), calibration(), cases(), chances() (+5 more)

### Community 64 - "types.py"
Cohesion: 0.17
Nodes (7): fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota(), MarketQuote

### Community 65 - "tl/start-here.md"
Cohesion: 0.25
Nodes (7): Ano ang magagawa mo, Basahin pa, Limitasyon at kaligtasan, Mabilis na simula, Paano basahin ang pick, Paano namin binibilang ang score, Saan galing ang impormasyon

### Community 66 - "with"
Cohesion: 0.25
Nodes (8): with, cache, cache-dependency-glob, cache-dependency-path, enable-cache, node-version, persist-credentials, ref

### Community 68 - "HomeList.ts"
Cohesion: 0.27
Nodes (10): apply(), chosen(), expanded, keys, rows(), update(), enter(), glide() (+2 more)

### Community 69 - "functions/api/feedback.ts"
Cohesion: 0.27
Nodes (7): Env, LANGS, onRequestPost(), Parsed, parseFeedback(), TYPES, readBody()

### Community 70 - "FeedbackPage.astro"
Cohesion: 0.25
Nodes (4): clean(), len(), Props, types

### Community 71 - "test_sources_opendota.py"
Cohesion: 0.41
Nodes (14): fetch(), load(), mock_api(), test_empty_page_before_the_cutoff_raises(), test_http_failure_raises(), test_match_without_a_series_uses_the_match_id(), test_non_latin_names_survive_and_unnamed_players_are_left_out(), test_one_result_per_tier1_series_scored_in_maps() (+6 more)

### Community 72 - "admin-feedback.test.ts"
Cohesion: 0.18
Nodes (11): Ctx, Env, gate(), headers, onRequestDelete(), onRequestGet(), Env, json() (+3 more)

### Community 73 - "stats.ts"
Cohesion: 0.27
Nodes (10): collect(), Env, Group, onRequestGet(), Rum, rum(), rumQuery(), share() (+2 more)

### Community 74 - "opendota.py"
Cohesion: 0.31
Nodes (5): _fetch(), fetch_recent(), _player_games(), _recent_matches(), _tier1_leagues()

### Community 75 - "test_props_model.py"
Cohesion: 0.13
Nodes (23): Task 7: Assemble picks and props, calibrate(), make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals() (+15 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.20
Nodes (16): el(), fbError(), Item, items, load(), loadFeedback(), { meta }, num() (+8 more)

### Community 78 - "pytest"
Cohesion: 0.15
Nodes (15): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), devig(), implied(), test_blend(), test_devig(), test_implied() (+7 more)

### Community 79 - "en/privacy.md"
Cohesion: 0.33
Nodes (5): Contact, Donations, Saved on your device, Suggestions you send, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.33
Nodes (5): Ano ang binibilang namin, Contact, Donasyon, Mga suhestiyong ipinadala mo, Naka-save sa device mo

### Community 81 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 82 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

### Community 83 - "get"
Cohesion: 0.14
Nodes (6): get(), _Polite, _rate_limit_wait(), fetch_mlbb(), page(), _match()

### Community 85 - "admin.spec.ts"
Cohesion: 0.60
Nodes (4): MESSAGES, mock(), mockFeedback(), stats()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 550 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_record.py`, `test_run.py`?**
  _High betweenness centrality (0.338) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 18 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.08076923076923077 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `PropsOwl Implementation Plan` to `SlipRail.astro`, `contract.ts`, `MatchPage.astro`, `Lang`?**
  _High betweenness centrality (0.335) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 18 INFERRED edges - model-reasoned connections that need verification._
- **Should `SourceError` be split into smaller, more focused modules?**
  _Cohesion score 0.14619883040935672 - nodes in this community are weakly interconnected._