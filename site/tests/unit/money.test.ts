import { expect, it } from 'vitest';
import { signedPeso } from '../../src/lib/format';

it('always shows the sign, and never a negative zero', () => {
  expect(signedPeso(55)).toBe('+₱55.00');
  expect(signedPeso(-45)).toBe('-₱45.00');
  expect(signedPeso(0)).toBe('+₱0.00');
  expect(signedPeso(-0)).toBe('+₱0.00');
});
