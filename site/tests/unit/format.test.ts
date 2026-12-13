import { describe, expect, it } from 'vitest';
import { formatPHT, oneDecimal, parseDecimal, percent, peso } from '../../src/lib/format';

it('never shows a possible outcome as 0%', () => {
  expect(percent(0)).toBe('0%');
  expect(percent(0.0001)).toBe('<1%');
  expect(percent(0.0049)).toBe('<1%');
  expect(percent(0.005)).toBe('1%');
  expect(percent(0.724)).toBe('72%');
  expect(percent(1)).toBe('100%');
});

it('never shows an uncertain outcome as 100%', () => {
  expect(percent(0.9949)).toBe('99%');
  expect(percent(0.995)).toBe('>99%');
  expect(percent(0.999999)).toBe('>99%');
});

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

it('shows a projection to one decimal', () => {
  expect(oneDecimal(0.08336876759241532)).toBe('0.1');
  expect(oneDecimal(25)).toBe('25');
});
