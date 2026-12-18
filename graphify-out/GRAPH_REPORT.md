# Graph Report - props-owl  (2026-12-19)

## Corpus Check
- 244 files · ~477,149 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 3, .woff2 3, .example 1)

## Summary
- 1408 nodes · 3601 edges · 85 communities (69 shown, 16 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 250 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c3b402f6`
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
- SourceError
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
- i18n.ts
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
- t
- en/start-here.md
- Lang
- fit_model.py
- PickCard.astro
- tl/start-here.md
- with
- make-icons.mjs
- functions/api/feedback.ts
- FeedbackPage.astro
- test_sources_opendota.py
- admin-feedback.test.ts
- stats.ts
- ParlayDemo.astro
- test_props_model.py
- admin/index.astro
- Kv
- pytest
- en/privacy.md
- tl/privacy.md
- guides.ts
- ThemeSwitch.astro
- types.py
- admin.spec.ts

## God Nodes (most connected - your core abstractions)
1. `SourceError` - 53 edges
2. `t()` - 50 edges
3. `TeamResult` - 44 edges
4. `PlayerGame` - 41 edges
5. `event()` - 38 edges
6. `refresh()` - 36 edges
7. `build_props()` - 35 edges
8. `Lang` - 34 edges
9. `go()` - 34 edges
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

## Communities (85 total, 16 thin omitted)

### Community 3 - "SlipRail.astro"
Cohesion: 0.06
Nodes (62): Task 14: Bet builder, BuilderApp, find(), readStake(), reload(), render(), reveal(), row() (+54 more)

### Community 4 - "SourceError"
Cohesion: 0.19
Nodes (6): _box_score(), fetch_recent(), call(), _result(), PlanLimit, limited()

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
Cohesion: 0.14
Nodes (23): { needs, pros, cons }, ours, Props, href, prop, Props, { pros, cons, needs }, BEST_MIN_EDGE (+15 more)

### Community 12 - "MatchPage.astro"
Cohesion: 0.15
Nodes (13): data, order, picks, Props, props, loadData(), getStaticPaths(), getStaticPaths() (+5 more)

### Community 13 - "src/config.ts"
Cohesion: 0.15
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
Nodes (15): onRequestGet(), certs, ACCESS_ENV, AUD, b64(), CERTS, RSA, TEAM (+7 more)

### Community 22 - "tl/how-data-refreshes.md"
Cohesion: 0.29
Nodes (6): Bakit minsan luma ang odds, Injuries, Kapag late ang update, Odds, Saan galing ang NBA player stats, Stats at resulta

### Community 23 - "tl/how-picks-work.md"
Cohesion: 0.40
Nodes (4): Mga label, Pagbibilang, Player props, Sino ang mananalo

### Community 24 - "en/single.md"
Cohesion: 0.50
Nodes (3): Example, In the builder, What the odds say

### Community 25 - "SourceError"
Cohesion: 0.14
Nodes (19): get_json(), make_client(), wrap(), safe(), _fetch(), fetch_recent(), _player_games(), _recent_matches() (+11 more)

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
Nodes (20): Task 11: Client libraries — format, probability, builder math, freshness, slip, Task 13: Match page and prop detail, { oddsAt, statsAt, nextAt }, Props, freshness(), over(), calibrate(), erfc() (+12 more)

### Community 36 - "PicksHome.astro"
Cohesion: 0.11
Nodes (16): groups, Props, data, markets, { meta, picks, props }, Props, stats, texts (+8 more)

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

### Community 42 - "i18n.ts"
Cohesion: 0.13
Nodes (10): Task 12: Picks home — banner, pick cards, props of the day, vitest, Props, Props, Props, dictionaries, reasonText(), track() (+2 more)

### Community 43 - "PropsOwl: setup and operations"
Cohesion: 0.08
Nodes (24): After launch, PropsOwl: launch checklist, Steps, What is blocking you now, What the site does not do (be honest about it), A. GitHub, B. Cloudflare: project, tokens, analytics, C2. Load past results (once, before the first run) (+16 more)

### Community 45 - "test_run.py"
Cohesion: 0.08
Nodes (57): Review Focus, Task 9: Job orchestration (`run.py`), Contract, EloFile, Meta, PendingFile, PicksFile, PropsFile (+49 more)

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
Cohesion: 0.09
Nodes (19): best, cards, { meta, picks, props, propsOfDay }, Props, time(), items, Props, { record } (+11 more)

### Community 51 - "nba_stats.py"
Cohesion: 0.11
Nodes (11): fetch_out(), _box_scores(), _player_game(), _results(), _tipoff(), read_games(), read_reports(), client() (+3 more)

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
Cohesion: 0.31
Nodes (6): Env, LANGS, oneOf(), onRequestPost(), post(), valid

### Community 60 - "t"
Cohesion: 0.17
Nodes (21): PropDetail, find(), showError(), update(), hit(), leg, prob, Props (+13 more)

### Community 61 - "en/start-here.md"
Cohesion: 0.40
Nodes (4): How to read a pick, Keep reading, Limits and safety, Where the data comes from

### Community 62 - "Lang"
Cohesion: 0.07
Nodes (20): Props, types, Props, Props, guides, Props, Props, points (+12 more)

### Community 63 - "fit_model.py"
Cohesion: 0.13
Nodes (13): default_line(), project(), bands(), fit(), main(), calibration(), cases(), chances() (+5 more)

### Community 64 - "PickCard.astro"
Cohesion: 0.22
Nodes (7): Props, timers, leg, Props, teams, title, Sport

### Community 65 - "tl/start-here.md"
Cohesion: 0.40
Nodes (4): Basahin pa, Limitasyon at kaligtasan, Paano basahin ang pick, Saan galing ang data

### Community 66 - "with"
Cohesion: 0.25
Nodes (8): with, cache, cache-dependency-glob, cache-dependency-path, enable-cache, node-version, persist-credentials, ref

### Community 68 - "make-icons.mjs"
Cohesion: 0.29
Nodes (4): files, owl, pub, svg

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
Cohesion: 0.17
Nodes (12): Ctx, Env, gate(), headers, onRequestDelete(), onRequestGet(), Env, json() (+4 more)

### Community 73 - "stats.ts"
Cohesion: 0.20
Nodes (13): collect(), Env, Group, Rum, rum(), rumQuery(), share(), tally() (+5 more)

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

### Community 82 - "ThemeSwitch.astro"
Cohesion: 0.40
Nodes (3): icons, Props, system

### Community 83 - "types.py"
Cohesion: 0.09
Nodes (15): get(), _Polite, _rate_limit_wait(), readable(), fetch_events(), fetch_odds(), _median(), _sport() (+7 more)

### Community 85 - "admin.spec.ts"
Cohesion: 0.60
Nodes (4): MESSAGES, mock(), mockFeedback(), stats()

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 547 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropsOwl Implementation Plan` connect `PropsOwl Implementation Plan` to `test_record.py`, `test_run.py`?**
  _High betweenness centrality (0.352) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `SourceError` (e.g. with `Client requirements` and `Task 6: Source clients against recorded fixtures`) actually correct?**
  _`SourceError` has 18 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SlipRail.astro` be split into smaller, more focused modules?**
  _Cohesion score 0.06293706293706294 - nodes in this community are weakly interconnected._
- **Why does `Phase 2 — Site` connect `PropsOwl Implementation Plan` to `SlipRail.astro`, `i18n.ts`, `contract.ts`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `TeamResult` (e.g. with `Task 3: Odds math, Elo, series probabilities` and `update()`) actually correct?**
  _`TeamResult` has 18 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08065458796025717 - nodes in this community are weakly interconnected._