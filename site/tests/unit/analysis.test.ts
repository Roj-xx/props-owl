import { describe, expect, it } from 'vitest';
import en from '../../src/i18n/en.json';
import tl from '../../src/i18n/tl.json';
import { breakdown, breakEven, compareRank, winningCount } from '../../src/lib/analysis';
import type { Pick, Prop } from '../../src/types/contract';

const pick = (over: Partial<Pick>): Pick => ({
  id: 'x', sport: 'nba', league: 'NBA', event_id: '1', starts_at: '2026-12-14T00:00:00Z', home: 'Home', away: 'Away', best_of: null,
  market: 'winner', selection: 'Away', line: null, our_prob: 0.74, odds: 1.3, odds_at: null, implied_prob: 0.73,
  reasons: [{ code: 'form_last10', params: { team: 'Away', wins: 3, n: 10 } }], ...over,
});
const prop: Prop = {
  id: 'p', sport: 'nba', event_id: '1', starts_at: '2026-12-14T00:00:00Z', player: 'Ann', team: 'Home', opponent: 'Away', stat: 'threes',
  projection: 2.6, line: 1.5, side: 'over', p_side: 0.65, dist: { kind: 'poisson', lam: 2.6 }, last10: [1, 4, 3, 2, 1, 2, 3, 2, 6, 6],
  sample: 20, reasons: [{ code: 'opp_defense', params: { opp: 'Away', rank: 4 } }],
};

it('ranks the surest first, players and matches together, then the earlier start', () => {
  const items = [pick({ id: 'late', starts_at: '2026-12-14T09:00:00Z' }), { ...prop, id: 'player', p_side: 0.8 }, pick({ id: 'early' }), pick({ id: 'least', our_prob: 0.7 })];
  expect(items.sort(compareRank).map((x) => x.id)).toEqual(['player', 'early', 'late', 'least']);
});

it('rounds break-even odds up, so the stated price never loses', () => {
  expect(breakEven('en', 0.8)).toContain('odds of 1.25 or');
  expect(breakEven('en', 0.74)).toContain('odds of 1.36 or'); // 1.3514
  expect(breakEven('en', 1e-12)).toBe('');
});

it('knows the count that wins', () => {
  expect([winningCount(1.5, 'over'), winningCount(1.5, 'under'), winningCount(2, 'over'), winningCount(2, 'under')]).toEqual([2, 1, 3, 1]);
});

describe('breakdown', () => {
  it('turns poor form, a road game and a short price into reasons against', () => {
    const b = breakdown('en', pick({}));
    expect(b.needs).toBe('Away wins the game');
    expect(b.pros).toEqual(['We rate it 74%, the odds say 73%']);
    expect(b.cons).toEqual([
      'Away won only 3 of last 10',
      'Away is playing away from home',
      'At 1.30 the payout does not cover the risk, by our numbers',
    ]);
  });
  it('gives a pick whose game turned against it no reason to win', () => {
    const b = breakdown('en', pick({ our_prob: 0.4, implied_prob: 0.41, odds: 2.4 }));
    expect(b.pros).toEqual([]);
    expect(b.cons).toContain('More likely to lose than win');
  });
  it('weighs a prop against the line it is given', () => {
    const b = breakdown('en', prop);
    expect(b.needs).toBe('Ann makes 2 or more threes');
    expect(b.pros).toContain('Went over this line in 8 of the last 10 games');
    expect(b.cons).toContain('Away defends threes well');
    expect(breakdown('en', prop, 4.5).cons).toContain('Stayed under this line in 8 of the last 10 games');
  });
  it('does not call a wrong-side projection or a long shot close', () => {
    const far = breakdown('en', prop, 9.5).cons;
    expect(far).toContain('We project 2.6, 6.9 on the wrong side of the line');
    expect(far).toContain('More likely to lose than win');
    expect(far).not.toContain('Close to a coin flip');
  });
  it('speaks of under props the right way round', () => {
    const under: Prop = { ...prop, side: 'under', line: 3.5, p_side: 0.7 };
    expect(breakdown('en', under).pros).toContain('Stayed under this line in 7 of the last 10 games');
  });
  it('says what a listed absence adds, for or against the side', () => {
    const out: Prop['reasons'] = [{ code: 'teammates_out', params: { players: 'Bo', shift: 1.4 } }];
    expect(breakdown('en', { ...prop, reasons: out }).pros[0]).toBe('Bo out: we added 1.4 to the projection');
    expect(breakdown('en', { ...prop, side: 'under', line: 3.5, reasons: out }).cons[0]).toBe('Bo out: we added 1.4 to the projection');
  });
  it('gives esports no home side and no single game', () => {
    const b = breakdown('en', pick({ sport: 'dota2', reasons: [] }));
    expect(b.needs).toBe('Away wins the match');
    expect(b.cons.join()).not.toContain('away from home');
  });
  it('always names a way to lose', () => {
    expect(breakdown('en', { ...prop, reasons: [] }).cons.length).toBeGreaterThan(0);
  });
});

it('has every string in both languages', () => {
  expect(Object.keys(tl).sort()).toEqual(Object.keys(en).sort());
});
