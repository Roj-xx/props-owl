import { describe, expect, it } from 'vitest';
import { freshness } from '../../src/lib/freshness';
import type { Meta, SportMeta } from '../../src/types/contract';

const sport = (over: Partial<SportMeta> = {}): SportMeta => ({
  odds_updated_at: '2026-12-13T13:07:00Z',
  stats_updated_at: '2026-12-13T15:07:00Z',
  next_odds_at: '2026-12-13T23:07:00Z',
  next_stats_at: '2026-12-14T03:07:00Z',
  status: 'ok',
  ...over,
});
const meta = (sports: Meta['sports']): Meta => ({
  generated_at: '2026-12-13T15:07:00Z',
  timezone: 'Asia/Manila',
  sports,
  odds_credits_remaining: null,
  odds_credits_used_this_run: 0,
});

describe('freshness', () => {
  const nba = meta({ nba: sport() });

  it('is stale when a refresh is more than 60 minutes overdue', () => {
    expect(freshness(nba, new Date('2026-12-14T00:30:00Z')).state).toBe('stale');
    expect(freshness(nba, new Date('2026-12-13T23:45:00Z')).state).toBe('ok');
    expect(freshness(nba, new Date('2026-12-14T00:07:00Z')).state).toBe('ok');
  });

  it('checks stats too', () => {
    const m = meta({ nba: sport({ next_odds_at: null, next_stats_at: '2026-12-13T16:07:00Z' }) });
    expect(freshness(m, new Date('2026-12-13T17:08:00Z')).state).toBe('stale');
  });

  it('ignores a sport the plan cannot serve: nothing is due, so it cannot make the data look late', () => {
    const m = meta({ nba: sport(), football: sport({ status: 'unavailable', next_odds_at: null, next_stats_at: null }) });
    expect(freshness(m, new Date('2026-12-13T16:07:00Z')).state).toBe('ok');
  });

  it('takes the latest update and the earliest future refresh across sports', () => {
    const m = meta({
      nba: sport(),
      football: sport({ odds_updated_at: '2026-12-13T14:07:00Z', next_odds_at: '2026-12-14T00:07:00Z', next_stats_at: '2026-12-13T21:07:00Z' }),
      mlbb: sport({ odds_updated_at: null, next_odds_at: null }),
    });
    expect(freshness(m, new Date('2026-12-13T16:07:00Z'))).toEqual({
      state: 'ok',
      oddsAt: '2026-12-13T14:07:00Z',
      statsAt: '2026-12-13T15:07:00Z',
      nextAt: '2026-12-13T21:07:00Z',
      hoursSince: 1,
    });
  });
});
