import { describe, expect, it } from 'vitest';
import en from '../../src/i18n/en.json';
import tl from '../../src/i18n/tl.json';
import { bestOfDay, breakdown, compareRank, winningCount } from '../../src/lib/analysis';
import type { Pick, Prop } from '../../src/types/contract';

const pick = (over: Partial<Pick>): Pick => ({
  id: 'x', sport: 'nba', league: 'NBA', event_id: '1', starts_at: '2026-12-14T00:00:00Z', home: 'Home', away: 'Away', best_of: null,
  market: 'winner', selection: 'Away', line: null, our_prob: 0.74, odds: 1.3, odds_at: null, implied_prob: 0.73, confidence: 'low', value: false,
  reasons: [{ code: 'form_last10', params: { team: 'Away', wins: 3, n: 10 } }], ...over,
});
const prop: Prop = {
  id: 'p', sport: 'nba', event_id: '1', starts_at: '2026-12-14T00:00:00Z', player: 'Ann', team: 'Home', opponent: 'Away', stat: 'threes',
  projection: 2.6, line: 1.5, side: 'over', p_side: 0.65, dist: { kind: 'poisson', lam: 2.6 }, last10: [1, 4, 3, 2, 1, 2, 3, 2, 6, 6],
  sample: 20, confidence: 'medium', reasons: [{ code: 'opp_defense', params: { opp: 'Away', rank: 4 } }],
};

it('ranks by confidence, then edge over the odds, then chance', () => {
  const low = pick({ id: 'low', our_prob: 0.9, implied_prob: 0.6 });
  const medium = pick({ id: 'medium', confidence: 'medium', our_prob: 0.55 });
  const thinEdge = pick({ id: 'thin', our_prob: 0.8, implied_prob: 0.79 });
  const noOdds = pick({ id: 'none', our_prob: 0.99, implied_prob: null, odds: null });
  expect([noOdds, thinEdge, low, medium].sort(compareRank).map((p) => p.id)).toEqual(['medium', 'low', 'thin', 'none']);
});

it('knows the count that wins', () => {
  expect([winningCount(1.5, 'over'), winningCount(1.5, 'under'), winningCount(2, 'over'), winningCount(2, 'under')]).toEqual([2, 1, 3, 1]);
});

describe('breakdown', () => {
  it('turns poor form, a road game and a short price into reasons against', () => {
    const b = breakdown('en', pick({}));
    expect(b.needs).toBe('Away wins the game');
    expect(b.pros).toEqual([]);
    expect(b.cons).toEqual([
      'Away won only 3 of last 10',
      'Away is playing away from home',
      'At 1.30 the payout does not cover the risk, by our numbers',
      "Only our model's number backs this",
    ]);
  });
  it('leads with the edge on a value pick', () => {
    expect(breakdown('en', pick({ value: true, implied_prob: 0.6 })).pros[0]).toBe('We rate it 74%, the odds say 60%');
  });
  it('reads a series score home first', () => {
    expect(breakdown('en', pick({ market: 'series_score', selection: '1-2' })).needs).toBe('Away wins the series 2-1');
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
  it('counts the goals a moved line needs', () => {
    expect(breakdown('en', { ...prop, stat: 'anytime_goal', line: 0.5 }, 1.5).needs).toBe('Ann scores 2 or more goals');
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

describe('best of the day', () => {
  const NOW = Date.parse('2026-12-13T00:00:00Z');
  const good = (id: string, event: string, over: Partial<Pick> = {}) => pick({ id, event_id: event, confidence: 'medium', our_prob: 0.56, implied_prob: 0.51, ...over });
  it('keeps only picks that beat the odds by 3+ points at medium confidence or better, one per game', () => {
    const picks = [
      good('a', '1'), good('a2', '1', { our_prob: 0.6 }), // same game: the better one only
      good('thin', '2', { our_prob: 0.53 }), // 2-point edge
      good('low', '3', { confidence: 'low' }),
      good('noodds', '4', { implied_prob: null, odds: null }),
      good('started', '5', { starts_at: '2026-12-12T00:00:00Z' }),
    ];
    expect(bestOfDay(picks, [], [], NOW).picks.map((p) => p.id)).toEqual(['a2']);
  });
  it('caps matches and props, takes one prop per player and only those the pipeline chose', () => {
    const picks = [1, 2, 3, 4, 5].map((n) => good(`g${n}`, String(n)));
    const props = [
      { ...prop, id: 'p1', player: 'Ann', p_side: 0.7 }, { ...prop, id: 'p2', player: 'Ann', p_side: 0.69 },
      { ...prop, id: 'p3', player: 'Bo', p_side: 0.68 }, { ...prop, id: 'p4', player: 'Cy', p_side: 0.67 },
      { ...prop, id: 'p5', player: 'Di', p_side: 0.66 }, { ...prop, id: 'p6', player: 'Ed', p_side: 0.9 },
    ];
    const out = bestOfDay(picks, props, ['p1', 'p2', 'p3', 'p4', 'p5'], NOW);
    expect(out.picks).toHaveLength(3);
    expect(out.props.map((p) => p.id)).toEqual(['p1', 'p3', 'p4']);
  });
  it('can be empty', () => {
    expect(bestOfDay([good('low', '1', { confidence: 'low' })], [], [], NOW)).toEqual({ picks: [], props: [] });
  });
});
