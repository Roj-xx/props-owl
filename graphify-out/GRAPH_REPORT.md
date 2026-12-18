# Graph Report - props-owl  (2026-12-18)

## Corpus Check
- 232 files · ~113,882 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1401 nodes · 3566 edges · 81 communities (66 shown, 15 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 214 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b978643a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- SlipRail.astro
- get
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
- odds_api.py
- en/how-data-refreshes.md
- t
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
- formatPHT
- with
- track.ts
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
- verifyAccess
- en/start-here.md
- t
- fit_model.py
- types.py
- tl/start-here.md
- test_props_model.py
- test_elo.py
- functions/api/feedback.ts
- FeedbackPage.astro
- PropPage.astro
- admin-feedback.test.ts
- stats.ts
- guides.ts
- _event_picks
- admin/index.astro
- Kv
- en/privacy.md
- tl/privacy.md

## God Nodes (most connected - your core abstractions)
1. `t()` - 49 edges
2. `TeamResult` - 44 edges
3. `PlayerGame` - 41 edges
4. `SourceError` - 41 edges
5. `event()` - 38 edges
6. `refresh()` - 36 edges
7. `build_props()` - 35 edges
8. `go()` - 34 edges
9. `Lang` - 33 edges
10. `Event` - 29 edges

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

## Communities (81 total, 15 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.06
Nodes (65): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 14: Bet builder, Task 15: Guides and track record pages, Task 16: Anonymous analytics, BuilderApp, find() (+57 more)

### Community 4 - "get"
Cohesion: 0.13
Nodes (8): _box_score(), fetch_recent(), call(), _result(), get(), fetch_mlbb(), page(), _match()

### Community 5 - "run.py"
Cohesion: 0.05
Nodes (51): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+43 more)

### Community 6 - "package.json"
Cohesion: 0.17
Nodes (14): @astrojs/check, json-schema-to-typescript, @types/node, typescript, devDependencies, @astrojs/check@^0.9.12, json-schema-to-typescript@^16.0.0, @playwright/test@^1.66.0 (+6 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_record.py"
Cohesion: 0.10
Nodes (56): Task 8: Track record — freeze, grade, summarise, _with_pra(), _find_result(), freeze_started(), grade(), _label(), load_history(), merge_pending() (+48 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "analysis.ts"
Cohesion: 0.12
Nodes (29): { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs }, Props (+21 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.11
Nodes (17): best, cards, { meta, picks, props, propsOfDay }, Props, data, order, picks, Props (+9 more)

### Community 13 - "src/config.ts"
Cohesion: 0.17
Nodes (9): astro, astro@^5.18.2, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, SITE_URL, collections (+1 more)

### Community 14 - "pytest"
Cohesion: 0.16
Nodes (15): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), devig(), implied(), test_blend(), test_devig(), test_implied() (+7 more)

### Community 15 - "odds_api.py"
Cohesion: 0.23
Nodes (9): Client requirements, Task 6: Source clients against recorded fixtures, readable(), wrap(), safe(), fetch_events(), fetch_odds(), _median() (+1 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Injuries, Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "t"
Cohesion: 0.13
Nodes (12): Task 12: Picks home — banner, pick cards, props of the day, groups, Props, Props, sports, icons, Props, system (+4 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.12
Nodes (8): @playwright/test, MESSAGES, mock(), mockFeedback(), stats(), SLUGS, FRESH, ROUTES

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
Cohesion: 0.10
Nodes (25): Task 13: Match page and prop detail, points, Props, leg, Props, teams, title, pickTitle() (+17 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.15
Nodes (12): data, markets, { meta, picks, props }, Props, stats, texts, views, Data (+4 more)

### Community 37 - "picks.py"
Cohesion: 0.13
Nodes (14): absence_inputs(), inputs(), project(), rotation(), shift(), default_line(), project(), _capped() (+6 more)

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.12
Nodes (23): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+15 more)

### Community 40 - "formatPHT"
Cohesion: 0.22
Nodes (7): { oddsAt, statsAt, nextAt }, Props, time(), formatPHT(), freshness(), Meta, SportMeta

### Community 41 - "with"
Cohesion: 0.08
Nodes (23): concurrency, cancel-in-progress, group, jobs, test, name, on, permissions (+15 more)

### Community 42 - "track.ts"
Cohesion: 0.24
Nodes (8): Props, timers, Props, BetType, EventName, Sport, track(), sent()

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (24): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+16 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (57): Review Focus, Task 9: Job orchestration (`run.py`), Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer() (+49 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (35): bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone(), test_an_unreadable_box_score_file_gives_no_games() (+27 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "format.ts"
Cohesion: 0.14
Nodes (15): vitest, PropDetail, find(), showError(), update(), day, locales, oneDecimal() (+7 more)

### Community 50 - "make-icons.mjs"
Cohesion: 0.13
Nodes (5): files, owl, pub, svg, checks

### Community 51 - "TeamResult"
Cohesion: 0.31
Nodes (6): _box_scores(), fetch_recent(), _player_game(), _results(), _tipoff(), TeamResult

### Community 52 - "event"
Cohesion: 0.10
Nodes (54): plain_name(), blend(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event() (+46 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "types.py"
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

### Community 59 - "track.ts"
Cohesion: 0.21
Nodes (10): Env, LANGS, oneOf(), onRequestPost(), readBody(), BET_TYPES, EVENT_NAMES, SPORTS (+2 more)

### Community 60 - "verifyAccess"
Cohesion: 0.38
Nodes (5): Task 17: Admin analytics page, onRequestGet(), Env, json(), verifyAccess()

### Community 61 - "en/start-here.md"
Cohesion: 0.25
Nodes (7): How to read a pick, How we keep score, Keep reading, Limits and safety, Quick start, What you can do, Where the information comes from

### Community 62 - "t"
Cohesion: 0.06
Nodes (23): Props, types, Props, Props, Props, guides, Props, Props (+15 more)

### Community 63 - "fit_model.py"
Cohesion: 0.10
Nodes (13): bands(), cases(), fit(), main(), calibration(), chances(), fit(), main() (+5 more)

### Community 64 - "types.py"
Cohesion: 0.12
Nodes (10): _normalised(), fetch_out(), _best_of(), fetch_dota(), Event, MarketQuote, client(), test_each_teams_latest_report_counts() (+2 more)

### Community 65 - "tl/start-here.md"
Cohesion: 0.25
Nodes (7): Ano ang magagawa mo, Basahin pa, Limitasyon at kaligtasan, Mabilis na simula, Paano basahin ang pick, Paano namin binibilang ang score, Saan galing ang impormasyon

### Community 66 - "test_props_model.py"
Cohesion: 0.16
Nodes (8): calibrate(), fit_script(), test_calibrate_ends(), test_calibrate_fixture(), test_fit_recovers_the_pair(), test_fit_sees_the_cases_the_site_would_drop(), test_p_over_fixture(), test_project()

### Community 68 - "test_elo.py"
Cohesion: 0.24
Nodes (12): expected(), map_prob(), series_probs(), update(), result(), test_expected(), test_map_prob_makes_the_series_win_match_elo(), test_series_probs() (+4 more)

### Community 69 - "functions/api/feedback.ts"
Cohesion: 0.29
Nodes (7): Env, LANGS, onRequestPost(), Parsed, parseFeedback(), readBody(), TYPES

### Community 70 - "FeedbackPage.astro"
Cohesion: 0.25
Nodes (4): clean(), len(), Props, types

### Community 71 - "PropPage.astro"
Cohesion: 0.29
Nodes (6): hit(), leg, prob, Props, stat, title

### Community 72 - "admin-feedback.test.ts"
Cohesion: 0.23
Nodes (8): Ctx, Env, gate(), headers, onRequestDelete(), onRequestGet(), del(), get()

### Community 73 - "stats.ts"
Cohesion: 0.29
Nodes (9): collect(), Env, Group, Rum, rum(), rumQuery(), share(), tally() (+1 more)

### Community 74 - "guides.ts"
Cohesion: 0.60
Nodes (3): guidePaths(), getStaticPaths(), getStaticPaths()

### Community 75 - "_event_picks"
Cohesion: 0.21
Nodes (16): Task 7: Assemble picks and props, make_dist(), p_over(), football_lams(), nba_total(), p_btts(), p_over_goals(), _event_picks() (+8 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.20
Nodes (16): el(), fbError(), Item, items, load(), loadFeedback(), { meta }, num() (+8 more)

### Community 79 - "en/privacy.md"
Cohesion: 0.40
Nodes (4): Donations, Saved on your device, Suggestions you send, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.40
Nodes (4): Ano ang binibilang namin, Donasyon, Mga suhestiyong ipinadala mo, Naka-save sa device mo

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 547 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `run.py` to `SlipRail.astro`, `test_run.py`?**
  _High betweenness centrality (0.369) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `_find_result()`) actually correct?**
  _`TeamResult` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.05802469135802469 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `SlipRail.astro` to `t`, `contract.ts`, `verifyAccess`, `run.py`?**
  _High betweenness centrality (0.366) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `get` be split into smaller, more focused modules?**
  _Cohesion score 0.12631578947368421 - nodes in this community are weakly interconnected._