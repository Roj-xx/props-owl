import { parseStake, type Leg } from './odds';

const KEY = 'propsowl.slip.v1';

// Storage is user-editable, and an older build may have written another shape.
function isLeg(value: unknown): value is Leg {
  const l = value as Record<string, unknown> | null;
  const within = (v: unknown, ok: (n: number) => boolean) => v === null || (typeof v === 'number' && Number.isFinite(v) && ok(v));
  return (
    typeof l?.id === 'string' &&
    typeof l.label === 'string' &&
    typeof l.eventId === 'string' &&
    within(l.odds, (n) => n > 1 && n <= 1000) &&
    within(l.prob, (n) => n >= 0 && n <= 1) &&
    (l.oddsAt == null || typeof l.oddsAt === 'string')
  );
}

export function loadSlip(): Leg[] {
  try {
    const legs: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]');
    if (!Array.isArray(legs)) return [];
    const seen = new Set<string>();
    return legs.filter(isLeg).filter((l) => !seen.has(l.id) && !!seen.add(l.id));
  } catch {
    return [];
  }
}

function save(legs: Leg[]): void {
  try {
    localStorage.setItem(KEY, JSON.stringify(legs));
  } catch {
    // Storage blocked or full: the slip is not kept, and the count below says what was.
  }
  window.dispatchEvent(new CustomEvent('slip:change', { detail: { count: loadSlip().length } }));
}

export function addLeg(leg: Leg): void {
  const legs = loadSlip();
  save(legs.some((l) => l.id === leg.id) ? legs : [...legs, leg]);
}
export const removeLeg = (id: string): void => save(loadSlip().filter((l) => l.id !== id));
// Typed odds were not fetched by us, so the fetch time no longer applies.
export const setLegOdds = (id: string, odds: number): void => save(loadSlip().map((l) => (l.id === id ? { ...l, odds, oddsAt: null } : l)));
export const clearSlip = (): void => save([]);

// One stake for the builder and the desktop slip panel, so they show the same payout.
const STAKE_KEY = 'propsowl.stake.v1';
/** "0" and "0." on the way to 0.5: complain only once the field is left. */
export const HALF_STAKE = /^0([.,]0*)?$/;
export function loadStake(): string {
  try {
    const stake = localStorage.getItem(STAKE_KEY);
    return stake !== null && parseStake(stake).ok ? stake : '100';
  } catch {
    return '100';
  }
}
export function saveStake(stake: string): void {
  if (!parseStake(stake).ok) return;
  try {
    localStorage.setItem(STAKE_KEY, stake);
  } catch {
    // Storage blocked or full: each page starts from 100 again.
  }
}
