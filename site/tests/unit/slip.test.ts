import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { Leg } from '../../src/lib/odds';
import { addLeg, clearSlip, loadSlip, removeLeg, setLegOdds } from '../../src/lib/slip';

const KEY = 'propsowl.slip.v1';
const leg = (id: string): Leg => ({ id, label: id, eventId: 'e', odds: null, prob: null });
const store = new Map<string, string>();
let counts: number[];

beforeEach(() => {
  store.clear();
  counts = [];
  const target = new EventTarget();
  target.addEventListener('slip:change', (e) => counts.push((e as CustomEvent<{ count: number }>).detail.count));
  vi.stubGlobal('window', target);
  vi.stubGlobal('localStorage', {
    getItem: (k: string) => store.get(k) ?? null,
    setItem: (k: string, v: string) => void store.set(k, v),
  });
});

describe('slip', () => {
  it('returns [] for missing, corrupt or wrong-shaped storage', () => {
    expect(loadSlip()).toEqual([]);
    for (const raw of ['{nope', 'null', '{}', '[null]']) {
      store.set(KEY, raw);
      expect(loadSlip()).toEqual([]);
    }
  });

  it('keeps one of a leg added twice and reports the count', () => {
    addLeg(leg('a'));
    addLeg(leg('a'));
    addLeg(leg('b'));
    expect(loadSlip().map((l) => l.id)).toEqual(['a', 'b']);
    expect(counts.at(-1)).toBe(2);
  });

  it('edits, removes and clears', () => {
    addLeg({ ...leg('a'), oddsAt: '2026-12-13T13:07:00Z' });
    setLegOdds('a', 1.85);
    expect(loadSlip()[0]).toMatchObject({ odds: 1.85, oddsAt: null });
    removeLeg('a');
    expect(loadSlip()).toEqual([]);
    addLeg(leg('b'));
    clearSlip();
    expect(loadSlip()).toEqual([]);
    expect(counts).toEqual([1, 1, 0, 1, 0]);
  });
});
