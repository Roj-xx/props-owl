import { describe, expect, it } from 'vitest';
import calCases from '../../../data/fixtures/calibration_cases.json';
import cases from '../../../data/fixtures/pover_cases.json';
import { sideProb } from '../../src/lib/labels';
import { calibrate, pOver } from '../../src/lib/pover';
import type { NormalDist, PoissonDist } from '../../src/types/contract';

describe('pOver', () => {
  it('matches the Python cases', () => {
    expect(cases.length).toBeGreaterThan(0);
    for (const c of cases) {
      expect(Math.abs(pOver(c.dist as NormalDist | PoissonDist, c.line) - c.expected)).toBeLessThan(1e-4);
    }
  });
});

describe('calibrated chance', () => {
  it('matches the Python cases, on both sides', () => {
    expect(calCases.length).toBeGreaterThan(0);
    for (const c of calCases) {
      const dist = c.dist as NormalDist | PoissonDist;
      expect(Math.abs(calibrate(pOver(dist, c.line), c.cal) - c.expected)).toBeLessThan(1e-4);
      expect(Math.abs(sideProb(dist, c.line, 'over', c.cal) - c.expected)).toBeLessThan(1e-4);
      expect(Math.abs(sideProb(dist, c.line, 'under', c.cal) - (1 - c.expected))).toBeLessThan(1e-4);
    }
  });
  it('leaves the number alone without a pair or with the identity one', () => {
    expect(calibrate(0, { a: 0, b: 1 })).toBe(0);
    expect(calibrate(0.7)).toBe(0.7);
  });
  it('calibrates a whole-number under, where a push is not an under', () => {
    const dist: PoissonDist = { kind: 'poisson', lam: 2 };
    const cal = { a: -0.1, b: 0.8 };
    expect(sideProb(dist, 2, 'under', cal)).toBeCloseTo(1 - calibrate(pOver(dist, 1), cal), 10);
  });
});
