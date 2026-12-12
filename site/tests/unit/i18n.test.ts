import { afterEach, describe, expect, it, vi } from 'vitest';
import picks from '../../../data/fixtures/sample/picks.json';
import props from '../../../data/fixtures/sample/props.json';
import { assertHelpline } from '../../src/config';
import en from '../../src/i18n/en.json';
import tl from '../../src/i18n/tl.json';
import { reasonText, t } from '../../src/lib/i18n';
import type { Reason } from '../../src/types/contract';

afterEach(() => {
  vi.doUnmock('../../src/i18n/tl.json');
  vi.resetModules();
});

describe('i18n', () => {
  it('tl has exactly the keys of en', () => {
    expect(Object.keys(tl).sort()).toEqual(Object.keys(en).sort());
  });

  it('tl falls back to English for a key it lacks', async () => {
    vi.resetModules();
    vi.doMock('../../src/i18n/tl.json', () => ({ default: {} }));
    const mocked = await import('../../src/lib/i18n');
    expect(mocked.t('tl', 'nav.picks')).toBe(en['nav.picks']);
  });

  it('returns the key itself when no language has it', () => {
    expect(t('tl', 'missing.key')).toBe('missing.key');
  });

  it('fills params and leaves unknown ones visible', () => {
    expect(t('en', 'reason.opp_defense', { rank: 26 })).toContain('26');
    expect(t('en', 'reason.opp_defense')).toContain('{rank}');
  });

  it('renders every sample reason in both languages', () => {
    const reasons = [...picks.picks, ...props.props].flatMap((x): unknown[] => x.reasons) as Reason[];
    expect(reasons.length).toBeGreaterThan(0);
    for (const lang of ['en', 'tl'] as const) {
      for (const r of reasons) expect(reasonText(lang, r)).not.toMatch(/\{|reason\./);
    }
  });

  it('shows the market edge as a percentage', () => {
    expect(reasonText('en', { code: 'market_value', params: { edge: 0.09 } })).toContain('9%');
    expect(reasonText('en', { code: 'market_value', params: { edge_pct: 9 } })).toContain('9%');
  });

  // Param shapes from the plan's Task 7, which differ from the sample data.
  it('names the team when the job sends one', () => {
    const planned: Reason[] = [
      { code: 'form_last10', params: { team: 'Celtics', wins: 8, n: 10 } },
      { code: 'home_advantage', params: { team: 'Celtics' } },
      { code: 'rating_edge', params: { team: 'Celtics', diff: 112 } },
    ];
    for (const lang of ['en', 'tl'] as const) {
      for (const r of planned) {
        expect(reasonText(lang, r)).toContain('Celtics');
        expect(reasonText(lang, r)).not.toMatch(/\{|reason\./);
      }
    }
  });
});

describe('helpline guard', () => {
  it('fails a build without a number', () => {
    expect(() => assertHelpline('build', '  ')).toThrow(/HELPLINE_NUMBER/);
    expect(() => assertHelpline('build', undefined)).toThrow(/HELPLINE_NUMBER/);
  });

  it('allows dev without one and build with one', () => {
    expect(() => assertHelpline('dev', '')).not.toThrow();
    expect(() => assertHelpline('build', '0000-TEST')).not.toThrow();
  });
});
