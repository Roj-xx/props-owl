import { describe, expect, it } from 'vitest';
import { hits, sideProb } from '../../src/lib/labels';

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
