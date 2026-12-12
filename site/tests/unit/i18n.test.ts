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

  // Correlated legs can make the real chance higher or lower, so the copy claims neither.
  it('calls the same-game multiplied figure a rough guide, not too high', () => {
    expect(en['builder.sameWarning']).toContain('rough guide');
    expect(en['builder.sameWarning']).not.toMatch(/lower|higher/);
    expect(tl['builder.sameWarning']).toContain('pahiwatig lang');
    expect(tl['builder.sameWarning']).not.toMatch(/mas mababa|mas mataas/);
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

  it('fills each reason from the params the job sends', () => {
    const reasons: Reason[] = [
      { code: 'form_last10', params: { team: 'Celtics', wins: 8, n: 10 } },
      { code: 'home_advantage', params: { team: 'Celtics' } },
      { code: 'rating_edge', params: { team: 'Celtics', diff: 112 } },
      { code: 'market_value', params: { edge_pct: 9 } },
    ];
    for (const lang of ['en', 'tl'] as const) {
      for (const r of reasons) {
        expect(reasonText(lang, r)).toContain(String(r.params.team ?? '9%'));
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
