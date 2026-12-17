import { describe, expect, it } from 'vitest';
import { parseDecimal } from '../../src/lib/format';
import { computeSlip, parseOdds, parseStake, type BetType, type Leg, type SlipResult } from '../../src/lib/odds';

const legs = (odds: (number | null)[], probs: (number | null)[] = [], events: string[] = []): Leg[] =>
  odds.map((o, i) => ({ id: `l${i}`, label: `L${i}`, eventId: events[i] ?? `e${i}`, odds: o, prob: probs[i] ?? null }));

const ok = (l: Leg[], type: BetType, stake: number): SlipResult => {
  const r = computeSlip(l, type, stake);
  if ('error' in r) throw new Error(r.error);
  return r;
};

describe('parseOdds / parseStake', () => {
  it('rejects bad input', () => {
    const error = (e: string) => ({ ok: false, error: e });
    expect(parseOdds('1.00')).toEqual(error('too_low'));
    expect(parseOdds('')).toEqual(error('empty'));
    expect(parseOdds('abc')).toEqual(error('invalid'));
    expect(parseOdds('1e9')).toEqual(error('too_high'));
    expect(parseStake('-5')).toEqual(error('too_low'));
    expect(parseStake('0')).toEqual(error('too_low'));
    expect(parseStake('1000001')).toEqual(error('too_high'));
  });

  it('rejects hex, binary and octal', () => {
    for (const raw of ['0x10', '0b11', '0o17', 'Infinity']) {
      expect(parseDecimal(raw), raw).toBeNull();
      expect(parseOdds(raw), raw).toEqual({ ok: false, error: 'invalid' });
      expect(parseStake(raw), raw).toEqual({ ok: false, error: 'invalid' });
    }
  });

  it('reads grouped commas in a stake as thousands, but not in odds', () => {
    expect(parseStake('1,000')).toEqual({ ok: true, value: 1000 });
    expect(parseStake(' 12,345.50 ')).toEqual({ ok: true, value: 12345.5 });
    expect(parseStake('1,000,000')).toEqual({ ok: true, value: 1000000 });
    expect(parseStake('1,5')).toEqual({ ok: true, value: 1.5 });
    expect(parseStake('1,0000')).toEqual({ ok: true, value: 1 });
    expect(parseOdds('1,850')).toEqual({ ok: true, value: 1.85 });
  });

  it('accepts the range edges and a comma', () => {
    expect(parseOdds('1000')).toEqual({ ok: true, value: 1000 });
    expect(parseOdds(' 1,85 ')).toEqual({ ok: true, value: 1.85 });
    expect(parseStake('1000000')).toEqual({ ok: true, value: 1000000 });
  });
});

describe('computeSlip', () => {
  const three = [1.55, 1.7, 1.65];

  it('single: one bet per leg', () => {
    const r = ok(legs([2, 3], [0.5, 0.4]), 'single', 10);
    expect([r.bets, r.totalCost, r.bestPayout, r.minWins, r.pMinWins]).toEqual([2, 20, 50, null, null]);
    expect(r.pAllWin).toBeCloseTo(0.2, 10);
  });

  it('parlay', () => {
    const r = ok(legs(three), 'parlay', 100);
    expect([r.bets, r.totalCost, r.pAllWin, r.warning]).toEqual([1, 100, null, null]);
    expect(r.bestPayout).toBeCloseTo(434.775, 6);
  });

  it('system 2/3', () => {
    const r = ok(legs(three, [0.72, 0.62, 0.61]), 'system_2_3', 100);
    expect([r.bets, r.totalCost, r.minWins]).toEqual([3, 300, 2]);
    expect(r.bestPayout).toBeCloseTo(799.75, 6);
    expect(r.pMinWins).toBeCloseTo(0.719192, 6);
    expect(r.pAllWin).toBeCloseTo(0.272304, 6);
  });

  it('trixie and yankee', () => {
    expect(ok(legs([2, 2, 2]), 'trixie', 10)).toMatchObject({ bets: 4, totalCost: 40, bestPayout: 200, minWins: 2 });
    expect(ok(legs([2, 2, 2, 2]), 'yankee', 10)).toMatchObject({ bets: 11, totalCost: 110, bestPayout: 720, minWins: 2 });
  });

  it('same game warns that legs are dependent', () => {
    const r = ok(legs([2, 3], [], ['g', 'g']), 'same_game', 10);
    expect(r).toMatchObject({ bets: 1, bestPayout: 60, warning: 'dependent_legs' });
  });

  it('a parlay with two legs from one match also warns', () => {
    expect(ok(legs([2, 3], [], ['g', 'g']), 'parlay', 10).warning).toBe('dependent_legs');
    expect(ok(legs([2, 3], [], ['a', 'b']), 'parlay', 10).warning).toBeNull();
  });

  it('errors', () => {
    expect(computeSlip(legs([2, 2, 2]), 'yankee', 10)).toEqual({ error: 'need_legs', need: 4 });
    expect(computeSlip(legs([2, 2, 2, 2]), 'trixie', 10)).toEqual({ error: 'need_legs', need: 3 });
    expect(computeSlip([], 'single', 10)).toEqual({ error: 'need_legs', need: 1 });
    expect(computeSlip(legs([2]), 'parlay', 10)).toEqual({ error: 'need_legs', need: 2 });
    expect(computeSlip(legs([2, null]), 'parlay', 10)).toEqual({ error: 'missing_odds', legIds: ['l1'] });
    expect(computeSlip(legs([2, 2], [], ['a', 'b']), 'same_game', 10)).toEqual({ error: 'same_event_required' });
  });
});
