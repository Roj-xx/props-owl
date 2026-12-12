# Graph Report - props-owl  (2026-12-13)

## Corpus Check
- 72 files · ~22,817 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: .woff2 3, (none) 2, .example 1)

## Summary
- 296 nodes · 481 edges · 19 communities (14 shown, 5 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 5 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2a073464`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- PropsOwl
- CLAUDE.md
- .claude/CLAUDE.md
- schema.py
- PropsOwl Implementation Plan
- contract.ts
- package.json
- PropsOwl — design
- propsowl
- test_schema.py
- PropsOwl design direction
- test_elo.py
- config.py
- schedule.py
- test_props_model.py
- Layout.astro
- gen-types.mjs
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `PropsOwl — design` - 18 edges
2. `Contract` - 17 edges
3. `PropsOwl Implementation Plan` - 10 edges
4. `NormalDist` - 9 edges
5. `Phase 1 — Data pipeline` - 9 edges
6. `Phase 2 — Site` - 9 edges
7. `scripts` - 8 edges
8. `t()` - 8 edges
9. `PoissonDist` - 8 edges
10. `PropsOwl design direction` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` --references--> `test_sample_files_validate()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_schema.py
- `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` --references--> `build()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/export_schema.py
- `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` --references--> `main()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/propsowl/export_schema.py
- `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` --references--> `test_prop_dist_discriminator()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_schema.py
- `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` --references--> `test_schema_files_current()`  [INFERRED]
  docs/superpowers/plans/2026-12-13-propsowl.md → pipeline/tests/test_schema.py

## Import Cycles
- None detected.

## Communities (19 total, 5 thin omitted)

### Community 3 - "schema.py"
Cohesion: 0.23
Nodes (13): Contract, EloFile, HistoryLine, Meta, PendingFile, Pick, PicksFile, PropsFile (+5 more)

### Community 4 - "PropsOwl Implementation Plan"
Cohesion: 0.07
Nodes (29): Execution rules (owner's instructions, every task), File structure (per-task **Files** lists are authoritative), Global Constraints, Owner checklist (blocks the tasks named), Phase 0 — Setup, Phase 1 — Data pipeline, Phase 2 — Site, Phase 3 — Automation and launch (+21 more)

### Community 5 - "contract.ts"
Cohesion: 0.13
Nodes (14): Contract, EloFile, HistoryLine, NormalDist, PendingFile, Pick, PicksFile, PoissonDist (+6 more)

### Community 6 - "package.json"
Cohesion: 0.08
Nodes (28): @astrojs/check, json-schema-to-typescript, motion, @playwright/test, @types/node, typescript, vitest, dependencies (+20 more)

### Community 7 - "PropsOwl — design"
Cohesion: 0.11
Nodes (18): 10. Architecture, 10b. Analytics and admin page, 11. Constraints, 12. Left to the builder, 13. Calls made while writing this up (owner to check), 14. Owner decisions recorded, 1. Intent, 2. Goals, non-goals, anti-goals (+10 more)

### Community 9 - "test_schema.py"
Cohesion: 0.17
Nodes (16): Task 2: JSON contract (Python models, JSON Schema, TS types, sample data), build(), main(), blend(), devig(), implied(), Prop, test_blend() (+8 more)

### Community 10 - "PropsOwl design direction"
Cohesion: 0.22
Nodes (8): 1. Type, 2. Palette, 3. Space, radius, layout, 4. Card anatomy (win pick), 5. Owl mark, 6. Motion, 7. Voice, PropsOwl design direction

### Community 11 - "test_elo.py"
Cohesion: 0.14
Nodes (15): expected(), series_probs(), update(), Event, MarketQuote, PlayerGame, SourceError, TeamResult (+7 more)

### Community 12 - "config.py"
Cohesion: 0.18
Nodes (6): can_spend(), confidence(), is_value(), test_budget_floor(), test_confidence(), test_is_value()

### Community 13 - "schedule.py"
Cohesion: 0.35
Nodes (8): next_run(), parse_manual(), Plan, plan_for(), test_next_run(), test_parse_manual(), test_plan_for(), utc()

### Community 14 - "test_props_model.py"
Cohesion: 0.15
Nodes (16): default_line(), make_dist(), p_over(), project(), football_lams(), nba_total(), p_btts(), p_over_goals() (+8 more)

### Community 16 - "Layout.astro"
Cohesion: 0.07
Nodes (21): astro, astro@^5.18.2, Props, Props, alt, Props, route, Props (+13 more)

### Community 17 - "gen-types.mjs"
Cohesion: 0.29
Nodes (5): $defs, files, outDir, schemaDir, untitle()

### Community 18 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

## Knowledge Gaps
- **2 isolated node(s):** `astro/tsconfigs/strict`, `propsowl`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 140 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 1 — Data pipeline` connect `PropsOwl Implementation Plan` to `test_schema.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **What connects `astro/tsconfigs/strict`, `propsowl` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `PropsOwl Implementation Plan` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Why does `Task 2: JSON contract (Python models, JSON Schema, TS types, sample data)` connect `test_schema.py` to `PropsOwl Implementation Plan`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Should `contract.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.07661290322580645 - nodes in this community are weakly interconnected._
- **Should `PropsOwl — design` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._