# Graph Report - props-owl  (2026-12-18)

## Corpus Check
- 228 files · ~111,287 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1381 nodes · 3493 edges · 82 communities (67 shown, 15 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 198 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ae9d427b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- BuilderApp.ts
- t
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
- nba_stats.py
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
- _prop
- env
- probe_sources.py
- schema.py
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
- odds_api.py
- event
- Data sources
- opendota.py
- en/how-accurate-are-we.md
- picks.py
- tl/how-accurate-are-we.md
- track.ts
- i18n.ts
- en/start-here.md
- Layout.astro
- fit_model.py
- httpx
- tl/start-here.md
- make-icons.mjs
- test_elo.py
- functions/api/feedback.ts
- FeedbackPage.astro
- odds.ts
- admin.spec.ts
- SlipRail.astro
- .connectedCallback
- HomeList.ts
- admin/index.astro
- Phase 2 — Site
- .set
- en/privacy.md
- tl/privacy.md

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
- `Task 6: Source clients against recorded fixtures` --references--> `SourceError`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/sources/types.py

## Import Cycles
- None detected.

## Communities (82 total, 15 thin omitted)

### Community 3 - "BuilderApp.ts"
Cohesion: 0.26
Nodes (13): Task 14: Bet builder, NumberTicker, Leg, addLeg(), clearSlip(), HALF_STAKE, isLeg(), loadSlip() (+5 more)

### Community 4 - "t"
Cohesion: 0.15
Nodes (21): leg, Props, teams, title, PropDetail, find(), showError(), update() (+13 more)

### Community 5 - "run.py"
Cohesion: 0.08
Nodes (34): can_spend(), _apply_elo(), _box_scores_stale(), Credits, _fetch_dota_odds(), _fetch_injuries(), _fetch_odds(), _fetch_stats() (+26 more)

### Community 6 - "package.json"
Cohesion: 0.17
Nodes (14): @astrojs/check, json-schema-to-typescript, @types/node, typescript, devDependencies, @astrojs/check@^0.9.12, json-schema-to-typescript@^16.0.0, @playwright/test@^1.66.0 (+6 more)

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
Cohesion: 0.12
Nodes (26): { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs }, Props (+18 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "src/config.ts"
Cohesion: 0.13
Nodes (12): astro, astro@^5.18.2, assertHelpline(), CF_BEACON_TOKEN, HELPLINE_NUMBER, SITE_NAME, SITE_URL, collections (+4 more)

### Community 14 - "pytest"
Cohesion: 0.16
Nodes (16): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), blend(), devig(), implied(), test_blend(), test_devig() (+8 more)

### Community 15 - "nba_stats.py"
Cohesion: 0.12
Nodes (11): Client requirements, call(), get(), readable(), wrap(), safe(), fetch_out(), _box_scores() (+3 more)

### Community 16 - "en/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Injuries, Late updates, Odds, Stats and results, Where the NBA player stats come from, Why an odds time can be older

### Community 17 - "PropsOwl Implementation Plan"
Cohesion: 0.12
Nodes (16): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 3 — Automation and launch, PropsOwl Implementation Plan (+8 more)

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 19 - "en/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Keeping score, Labels, Player props, Who wins

### Community 20 - "@playwright/test"
Cohesion: 0.15
Nodes (4): @playwright/test, SLUGS, FRESH, ROUTES

### Community 21 - "track.ts"
Cohesion: 0.07
Nodes (36): Task 17: Admin analytics page, Ctx, Env, gate(), headers, Kv, onRequestDelete(), onRequestGet() (+28 more)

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
Nodes (19): Task 11: Client libraries — format, probability, builder math, freshness, slip, { oddsAt, statsAt, nextAt }, Props, freshness(), over(), calibrate(), erfc(), pOver() (+11 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.11
Nodes (16): groups, Props, data, markets, { meta, picks, props }, Props, stats, texts (+8 more)

### Community 37 - "_prop"
Cohesion: 0.20
Nodes (7): absence_inputs(), inputs(), project(), rotation(), shift(), _capped(), _prop()

### Community 38 - "env"
Cohesion: 0.04
Nodes (48): concurrency, cancel-in-progress, group, API_FOOTBALL_KEY, BALLDONTLIE_KEY, CF_BEACON_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN (+40 more)

### Community 39 - "probe_sources.py"
Cohesion: 0.14
Nodes (9): load_env(), main(), oddspapi(), opendota(), pandascore(), Probe, scrub(), slim_match() (+1 more)

### Community 40 - "schema.py"
Cohesion: 0.11
Nodes (24): Task 7: Assemble picks and props, calibrate(), default_line(), make_dist(), p_over(), football_lams(), nba_total(), p_btts() (+16 more)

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
Cohesion: 0.08
Nodes (56): Review Focus, Task 9: Job orchestration (`run.py`), Meta, PicksFile, PropsFile, RecordFile, odds_api(), answer() (+48 more)

### Community 46 - "test_sources_keyed.py"
Cohesion: 0.16
Nodes (35): fetch_recent(), bdl_fixture(), book(), box(), box_csv(), football(), load(), test_a_bad_box_score_row_is_skipped_alone() (+27 more)

### Community 47 - "gen-types.mjs"
Cohesion: 0.33
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 48 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, check, dev, gen:types, preflight, preview, test:e2e (+1 more)

### Community 49 - "format.ts"
Cohesion: 0.11
Nodes (15): Task 12: Picks home — banner, pick cards, props of the day, vitest, time(), items, Props, { record }, day, formatPHT() (+7 more)

### Community 51 - "odds_api.py"
Cohesion: 0.22
Nodes (8): Task 6: Source clients against recorded fixtures, fetch_events(), fetch_odds(), _median(), _sport(), _best_of(), fetch_dota(), MarketQuote

### Community 52 - "event"
Cohesion: 0.11
Nodes (53): plain_name(), build_game_picks(), build_props(), _most_relevant(), props_of_day(), _upcoming(), event(), game() (+45 more)

### Community 53 - "Data sources"
Cohesion: 0.18
Nodes (10): API-Football, BALLDONTLIE, Data sources, NBA sites (not used), OddsPapi, OpenDota, PandaScore, SportsDataverse (+2 more)

### Community 55 - "opendota.py"
Cohesion: 0.14
Nodes (13): _box_score(), fetch_recent(), _result(), _player_game(), _fetch(), fetch_recent(), _player_games(), _recent_matches() (+5 more)

### Community 56 - "en/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): How to use this, What helped and what did not, What that number does not tell you, What we tested

### Community 57 - "picks.py"
Cohesion: 0.19
Nodes (11): confidence(), is_value(), _event_picks(), pick(), _games_of(), _normalised(), _prop_id(), _slug() (+3 more)

### Community 58 - "tl/how-accurate-are-we.md"
Cohesion: 0.40
Nodes (4): Ano ang hindi sinasabi ng numerong iyon, Ano ang nakatulong at ano ang hindi, Ano ang tinest namin, Paano gamitin ito

### Community 59 - "track.ts"
Cohesion: 0.14
Nodes (16): Env, LANGS, oneOf(), onRequestPost(), readBody(), Props, timers, BET_TYPES (+8 more)

### Community 60 - "i18n.ts"
Cohesion: 0.19
Nodes (6): icons, Props, system, dictionaries, reasonText(), Reason

### Community 61 - "en/start-here.md"
Cohesion: 0.25
Nodes (7): How to read a pick, How we keep score, Keep reading, Limits and safety, Quick start, What you can do, Where the information comes from

### Community 62 - "Layout.astro"
Cohesion: 0.07
Nodes (23): Props, types, Props, Props, Props, Props, guides, Props (+15 more)

### Community 63 - "fit_model.py"
Cohesion: 0.10
Nodes (14): project(), bands(), cases(), fit(), main(), calibration(), cases(), chances() (+6 more)

### Community 64 - "httpx"
Cohesion: 0.15
Nodes (7): fetch_mlbb(), page(), _match(), client(), test_each_teams_latest_report_counts(), test_no_games_means_no_download_and_a_wrong_file_is_an_error(), client()

### Community 65 - "tl/start-here.md"
Cohesion: 0.25
Nodes (7): Ano ang magagawa mo, Basahin pa, Limitasyon at kaligtasan, Mabilis na simula, Paano basahin ang pick, Paano namin binibilang ang score, Saan galing ang impormasyon

### Community 66 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

### Community 68 - "test_elo.py"
Cohesion: 0.24
Nodes (12): expected(), map_prob(), series_probs(), update(), result(), test_expected(), test_map_prob_makes_the_series_win_match_elo(), test_series_probs() (+4 more)

### Community 69 - "functions/api/feedback.ts"
Cohesion: 0.29
Nodes (7): Env, LANGS, onRequestPost(), Parsed, parseFeedback(), readBody(), TYPES

### Community 70 - "FeedbackPage.astro"
Cohesion: 0.25
Nodes (4): clean(), len(), Props, types

### Community 71 - "odds.ts"
Cohesion: 0.20
Nodes (13): Task 13: Match page and prop detail, parseDecimal(), betsOf(), BetType, combinations(), computeSlip(), parseAbove(), Parsed (+5 more)

### Community 72 - "admin.spec.ts"
Cohesion: 0.60
Nodes (4): MESSAGES, mock(), mockFeedback(), stats()

### Community 73 - "SlipRail.astro"
Cohesion: 0.19
Nodes (13): count, desktop, find(), lang, panel, Props, reload(), show() (+5 more)

### Community 74 - ".connectedCallback"
Cohesion: 0.31
Nodes (12): BuilderApp, find(), readStake(), reload(), render(), reveal(), row(), showError() (+4 more)

### Community 75 - "HomeList.ts"
Cohesion: 0.27
Nodes (10): apply(), chosen(), expanded, keys, rows(), update(), enter(), glide() (+2 more)

### Community 76 - "admin/index.astro"
Cohesion: 0.20
Nodes (16): el(), fbError(), Item, items, load(), loadFeedback(), { meta }, num() (+8 more)

### Community 77 - "Phase 2 — Site"
Cohesion: 0.50
Nodes (4): Phase 2 — Site, Task 10: Astro scaffold, design system, layout shell, Task 15: Guides and track record pages, Task 16: Anonymous analytics

### Community 78 - ".set"
Cohesion: 0.83
Nodes (3): show(), step(), text()

### Community 79 - "en/privacy.md"
Cohesion: 0.40
Nodes (4): Donations, Saved on your device, Suggestions you send, What we count

### Community 80 - "tl/privacy.md"
Cohesion: 0.40
Nodes (4): Ano ang binibilang namin, Donasyon, Mga suhestiyong ipinadala mo, Naka-save sa device mo

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 535 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 2 — Site` connect `Phase 2 — Site` to `BuilderApp.ts`, `contract.ts`, `odds.ts`, `format.ts`, `PropsOwl Implementation Plan`, `track.ts`?**
  _High betweenness centrality (0.376) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `_find_result()`) actually correct?**
  _`TeamResult` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07814207650273224 - nodes in this community are weakly interconnected._
- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_run.py`, `Phase 2 — Site`?**
  _High betweenness centrality (0.376) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `PlayerGame` (e.g. with `grade()` and `_outcome()`) actually correct?**
  _`PlayerGame` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `PropsOwl — design` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._