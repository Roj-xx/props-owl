import type { Pick, Prop } from '../types/contract';
import { t, type Lang } from './i18n';
import { calibrate, pOver } from './pover';

/** A match pick is always a winner: the contract's other markets are only in old history lines. */
export const pickTitle = (lang: Lang, p: Pick): string => t(lang, 'sel.winner', { team: p.selection });

export const propTitle = (lang: Lang, p: Prop, line: number, side: string): string =>
  `${p.player} · ${t(lang, `stat.${p.stat}`)} · ${t(lang, `side.${side}`)} ${line}`;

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
