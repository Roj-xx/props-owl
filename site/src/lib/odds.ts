import { parseDecimal } from './format';

export type Parsed = { ok: true; value: number } | { ok: false; error: 'empty' | 'invalid' | 'too_low' | 'too_high' };
export type BetType = 'single' | 'parlay' | 'system_2_3' | 'trixie' | 'yankee' | 'same_game';
export type Leg = {
  id: string;
  label: string;
  eventId: string;
  odds: number | null;
  prob: number | null;
  oddsAt?: string | null;
};
export type SlipResult = {
  bets: number;
  totalCost: number;
  bestPayout: number;
  pAllWin: number | null;
  minWins: number | null;
  pMinWins: number | null;
  warning: 'dependent_legs' | null;
};
export type SlipError =
  | { error: 'need_legs'; need: number }
  | { error: 'missing_odds'; legIds: string[] }
  | { error: 'same_event_required' };

function parseAbove(raw: string, floor: number, max: number): Parsed {
  if (!raw.trim()) return { ok: false, error: 'empty' };
  const value = parseDecimal(raw);
  if (value === null) return { ok: false, error: 'invalid' };
  if (value <= floor) return { ok: false, error: 'too_low' };
  if (value > max) return { ok: false, error: 'too_high' };
  return { ok: true, value };
}
export const parseOdds = (raw: string): Parsed => parseAbove(raw, 1, 1000);
// "1,000" is a thousand pesos; any other comma is a decimal separator.
export const parseStake = (raw: string): Parsed =>
  parseAbove(/^\d{1,3}(,\d{3})+(\.\d+)?$/.test(raw.trim()) ? raw.replaceAll(',', '') : raw, 0, 1_000_000);

// `sizes`: how many legs each bet of the type combines, given n legs.
const rules: Record<BetType, { need: number; exact?: boolean; minWins?: number; sizes: (n: number) => number[] }> = {
  single: { need: 1, sizes: () => [1] },
  parlay: { need: 2, sizes: (n) => [n] },
  same_game: { need: 2, sizes: (n) => [n] },
  system_2_3: { need: 3, exact: true, minWins: 2, sizes: () => [2] },
  trixie: { need: 3, exact: true, minWins: 2, sizes: () => [2, 3] },
  yankee: { need: 4, exact: true, minWins: 2, sizes: () => [2, 3, 4] },
};

function combinations<T>(items: T[], size: number): T[][] {
  if (size === 0) return [[]];
  return items.flatMap((item, i) => combinations(items.slice(i + 1), size - 1).map((rest) => [item, ...rest]));
}

// shortcut: enumerates combinations, fine while only one-size types take any number of legs.
function betsOf(odds: number[], size: number): number[] {
  if (size === odds.length) return [odds.reduce((a, b) => a * b, 1)];
  return combinations(odds, size).map((c) => c.reduce((a, b) => a * b, 1));
}

function pAtLeast(probs: number[], wins: number): number {
  let dist = [1]; // dist[k] = P(exactly k wins)
  for (const p of probs) {
    const next = new Array<number>(dist.length + 1).fill(0);
    dist.forEach((q, k) => {
      next[k] += q * (1 - p);
      next[k + 1] += q * p;
    });
    dist = next;
  }
  return dist.slice(wins).reduce((a, b) => a + b, 0);
}

export function computeSlip(legs: Leg[], type: BetType, stake: number): SlipResult | SlipError {
  const { need, exact, minWins = null, sizes } = rules[type];
  if (legs.length < need || (exact && legs.length !== need)) return { error: 'need_legs', need };
  if (type === 'same_game' && legs.some((l) => l.eventId !== legs[0].eventId)) return { error: 'same_event_required' };
  const missing = legs.filter((l) => l.odds === null);
  if (missing.length) return { error: 'missing_odds', legIds: missing.map((l) => l.id) };

  const odds = legs.map((l) => l.odds as number);
  const bets = sizes(legs.length).flatMap((size) => betsOf(odds, size));
  const probs = legs.flatMap((l) => (l.prob === null ? [] : [l.prob]));
  const known = probs.length === legs.length;
  return {
    bets: bets.length,
    totalCost: bets.length * stake,
    bestPayout: stake * bets.reduce((a, b) => a + b, 0),
    pAllWin: known ? probs.reduce((a, b) => a * b, 1) : null,
    minWins,
    pMinWins: known && minWins !== null ? pAtLeast(probs, minWins) : null,
    warning: type === 'same_game' || new Set(legs.map((l) => l.eventId)).size < legs.length ? 'dependent_legs' : null,
  };
}
