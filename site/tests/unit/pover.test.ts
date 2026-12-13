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
  it('matches the Python cases, ends, identity and a whole-number under included', () => {
    expect(calCases.length).toBeGreaterThan(0);
    for (const c of calCases) {
      const got = sideProb(c.dist as NormalDist | PoissonDist, c.line, c.side, c.cal);
      expect(Math.abs(got - c.expected)).toBeLessThan(1e-4);
    }
  });
  it('leaves the number alone without a pair or with the identity one', () => {
    expect(calibrate(0, { a: 0, b: 1 })).toBe(0);
    expect(calibrate(0.7)).toBe(0.7);
  });
});
