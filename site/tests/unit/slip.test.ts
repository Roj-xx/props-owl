import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { Leg } from '../../src/lib/odds';
import { addLeg, clearSlip, loadSlip, loadStake, removeLeg, saveStake, setLegOdds } from '../../src/lib/slip';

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

  it('drops bad legs and repeated ids, keeping the rest', () => {
    const good = { ...leg('a'), odds: 1.5, prob: 0, oddsAt: '2026-12-13T13:07:00Z' };
    const also = { ...leg('b'), prob: 1, oddsAt: null };
    const bad = [
      null,
      { ...leg('c'), id: 1 },
      { ...leg('d'), label: null },
      { ...leg('e'), eventId: undefined },
      { ...leg('f'), odds: 1 },
      { ...leg('g'), odds: '2' },
      { ...leg('h'), prob: 1.01 },
      { ...leg('i'), prob: -0.1 },
      { ...leg('j'), prob: undefined },
      { ...leg('k'), oddsAt: 5 },
    ];
    store.set(KEY, JSON.stringify([good, ...bad, { ...good, odds: 3 }, also]).replace('"prob":1.01', '"prob":1e999'));
    expect(loadSlip()).toEqual([good, also]);
    store.set(KEY, '[{"id":"x","label":"x","eventId":"e","odds":1e999,"prob":null}]');
    expect(loadSlip()).toEqual([]);
  });

  it('keeps odds of 1000 and drops higher ones, as the odds field does', () => {
    const top = { ...leg('a'), odds: 1000 };
    store.set(KEY, JSON.stringify([top, { ...leg('b'), odds: 1000.01 }]));
    expect(loadSlip()).toEqual([top]);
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

describe('stake', () => {
  it('starts at 100, keeps a valid stake and ignores a bad one', () => {
    expect(loadStake()).toBe('100');
    saveStake('500');
    expect(loadStake()).toBe('500');
    for (const bad of ['', '0', 'abc']) saveStake(bad);
    expect(loadStake()).toBe('500');
    store.set('propsowl.stake.v1', 'junk');
    expect(loadStake()).toBe('100');
  });
});
