import type { Pick, Prop } from '../types/contract';
import { t, type Lang } from './i18n';
import { calibrate, pOver } from './pover';

export function pickTitle(lang: Lang, p: Pick): string {
  if (p.market === 'winner' && p.selection === 'draw') return t(lang, 'sel.draw');
  if (p.market === 'winner') return t(lang, 'sel.winner', { team: p.selection });
  if (p.market === 'btts') return t(lang, `sel.btts_${p.selection === 'no' ? 'no' : 'yes'}`);
  if (p.market === 'series_score') return t(lang, 'sel.series_score', { score: p.selection });
  const unit = p.market === 'maps_total' ? 'maps' : p.sport === 'nba' || p.sport === 'football' ? p.sport : 'other';
  return t(lang, p.selection === 'under' ? 'sel.under' : 'sel.over', { line: p.line ?? '', unit: t(lang, `unit.${unit}`) });
}

export const propTitle = (lang: Lang, p: Pick | Prop, line: number, side: string): string =>
  'player' in p ? `${p.player} · ${t(lang, `stat.${p.stat}`)} · ${t(lang, `side.${side}`)} ${line}` : pickTitle(lang, p);

/** Games on the given side of the line. */
export const hits = (last10: number[], line: number, side: string): number =>
  last10.filter((v) => (side === 'under' ? v < line : v > line)).length;

/** Model chance of the side, never exactly 0 or 1. A whole-number count line can push, which is not an "under". */
export function sideProb(dist: Prop['dist'], line: number, side: string, cal?: Prop['cal']): number {
  const over = (at: number) => calibrate(pOver(dist, at), cal);
  const p = side === 'over' ? over(line) : 1 - over(dist.kind === 'poisson' ? Math.ceil(line) - 1 : line);
  // Far lines round to exactly 0 or 1 in floating point, which would read as impossible or certain.
  return Math.min(Math.max(p, 1e-12), 1 - 1e-12);
}
