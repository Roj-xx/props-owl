# PropsOwl

Free, no-account betting assistant for Filipino bettors: daily picks and player props from free public data, a bet builder, guides and a public track record. Data is not live.

Spec: `docs/2026-12-13-betting-assistant-design.md` · Plan: `docs/superpowers/plans/2026-12-13-propsowl.md`

## Tests

    uv run --project pipeline pytest -q
    npm --prefix site run test:unit
    npm --prefix site run test:e2e

Graph: `graphify query|explain|path`, `graphify update .` to rebuild.
