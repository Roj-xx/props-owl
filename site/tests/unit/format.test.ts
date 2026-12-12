import { describe, expect, it } from 'vitest';
import { formatPHT, parseDecimal, peso } from '../../src/lib/format';

describe('format', () => {
  it('formatPHT day boundary', () => {
    expect(formatPHT('2026-12-13T16:30:00Z', 'en', 'datetime')).toBe('Mon, Dec 14, 12:30 AM');
  });

  it('formatPHT time and day styles', () => {
    expect(formatPHT('2026-12-13T16:30:00Z', 'en', 'time')).toBe('12:30 AM');
    expect(formatPHT('2026-12-13T16:30:00Z', 'en', 'day')).toBe('Mon, Dec 14');
    expect(formatPHT('2026-12-13T16:30:00Z', 'tl', 'day')).toContain('14');
  });

  it('peso', () => {
    expect(peso(434.775)).toBe('₱434.78');
    expect(peso(1234.5)).toBe('₱1,234.50');
    expect(peso(-45)).toBe('-₱45.00');
  });

  it('parseDecimal', () => {
    expect(parseDecimal('1,85')).toBe(1.85);
    expect(parseDecimal(' 1.85 ')).toBe(1.85);
    expect(parseDecimal('')).toBeNull();
    expect(parseDecimal('1.85abc')).toBeNull();
  });
});
