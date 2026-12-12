import type { Leg } from './odds';

const KEY = 'propsowl.slip.v1';

export function loadSlip(): Leg[] {
  try {
    const legs: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]');
    return Array.isArray(legs) && legs.every((l) => typeof l?.id === 'string') ? (legs as Leg[]) : [];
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
