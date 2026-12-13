import { describe, expect, it } from 'vitest';
import { emptyText } from '../../src/lib/empty';

const generatedAt = '2026-12-13T14:07:00Z';
const nba = { sport: 'nba', starts_at: '2026-12-13T20:00:00Z' };

describe('emptyText', () => {
  it('says football is unavailable when there is no football at all', () => {
    const data = { picks: [nba], props: [], generatedAt };
    expect(emptyText('en', 'football', data)).toBe("Football isn't available yet.");
    expect(emptyText('tl', 'football', data)).toBe('Wala pang football sa ngayon.');
    expect(emptyText('en', 'mlbb', data)).toBe('No games today.');
  });

  it('keeps the usual wording once football is in the data', () => {
    const data = { picks: [{ ...nba, sport: 'football' }], props: [], generatedAt };
    expect(emptyText('en', 'football', data)).toContain('No games today. Next game');
  });
});
