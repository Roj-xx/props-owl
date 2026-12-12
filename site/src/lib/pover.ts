import type { NormalDist, PoissonDist } from '../types/contract';

// Abramowitz & Stegun 7.1.26, error below 1.5e-7: JS has no erfc.
function erfc(x: number): number {
  const t = 1 / (1 + 0.3275911 * Math.abs(x));
  const poly = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
  const tail = poly * Math.exp(-x * x);
  return x < 0 ? 2 - tail : tail;
}

export function pOver(dist: NormalDist | PoissonDist, line: number): number {
  if (dist.kind === 'normal') return 0.5 * erfc((line - dist.mean) / (dist.sd * Math.SQRT2));
  let term = Math.exp(-dist.lam);
  let cdf = 0;
  for (let k = 0; k <= Math.floor(line); k++) {
    cdf += term;
    term *= dist.lam / (k + 1);
  }
  return 1 - cdf;
}
