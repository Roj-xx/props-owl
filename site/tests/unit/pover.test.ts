import { describe, expect, it } from 'vitest';
import cases from '../../../data/fixtures/pover_cases.json';
import { pOver } from '../../src/lib/pover';
import type { NormalDist, PoissonDist } from '../../src/types/contract';

describe('pOver', () => {
  it('matches the Python cases', () => {
    expect(cases.length).toBeGreaterThan(0);
    for (const c of cases) {
      expect(Math.abs(pOver(c.dist as NormalDist | PoissonDist, c.line) - c.expected)).toBeLessThan(1e-4);
    }
  });
});
