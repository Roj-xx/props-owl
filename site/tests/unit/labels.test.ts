import { describe, expect, it } from 'vitest';
import { hits, pickTitle, sideProb } from '../../src/lib/labels';
import type { Pick } from '../../src/types/contract';

describe('sides', () => {
  it('counts games on the chosen side; a push counts for neither', () => {
    expect(hits([2, 3, 4], 3, 'over')).toBe(1);
    expect(hits([2, 3, 4], 3, 'under')).toBe(1);
  });

  it('under excludes a push on a whole-number count line', () => {
    const dist = { kind: 'poisson', lam: 3 } as const;
    expect(sideProb(dist, 2.5, 'under')).toBeCloseTo(1 - sideProb(dist, 2.5, 'over'), 6);
    expect(sideProb(dist, 3, 'under')).toBeCloseTo(sideProb(dist, 2.5, 'under'), 6);
  });
});

describe('pick titles', () => {
  it('names a draw as a draw, not as a team that wins', () => {
    const draw = { market: 'winner', selection: 'draw' } as Pick;
    expect(pickTitle('en', draw)).toBe('Draw');
    expect(pickTitle('tl', draw)).toBe('Tabla');
  });
});

// Far lines underflow to exactly 0 or 1 in floating point; a model chance is never certain.
it('sideProb never returns a certainty', () => {
  for (const dist of [{ kind: 'normal', mean: 28.1, sd: 6.5 }, { kind: 'poisson', lam: 3.1 }] as const) {
    for (const side of ['over', 'under']) {
      const p = sideProb(dist, 900, side);
      expect(p).toBeGreaterThan(0);
      expect(p).toBeLessThan(1);
    }
  }
});
