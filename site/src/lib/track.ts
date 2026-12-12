// Anonymous events for /api/e: no IDs, no free text. functions/api/e.ts shares these lists, so import types only.
import type { Prop } from '../types/contract';
import type { BetType } from './odds';

export const EVENT_NAMES = ['pick_view', 'prop_open', 'line_edit', 'add_to_builder', 'bet_type', 'guide_read', 'lang_toggle', 'donate_click'] as const;
export const SPORTS = ['nba', 'football', 'dota2', 'mlbb'] as const satisfies readonly Prop['sport'][];
export const BET_TYPES = ['single', 'parlay', 'system_2_3', 'trixie', 'yankee', 'same_game'] as const satisfies readonly BetType[];
export type EventName = (typeof EVENT_NAMES)[number];
export type Sport = Prop['sport'];

export function track(name: EventName, props: { sport?: Sport; betType?: BetType } = {}): void {
  try {
    // Forced into the shape the endpoint accepts, so an unusual id in the address does not lose the event.
    const p = location.pathname.toLowerCase().replace(/[^a-z0-9/_-]/g, '-').slice(0, 81);
    navigator.sendBeacon?.('/api/e', JSON.stringify({ n: name, s: props.sport, b: props.betType, l: document.documentElement.lang, p }));
  } catch {
    // Analytics must never break the page.
  }
}
