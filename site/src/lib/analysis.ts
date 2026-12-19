// Ranking and the for/against breakdown, from the contract's own fields only. Safe for client code.
import type { Pick, Prop } from '../types/contract';
import { percent } from './format';
import { reasonText, t, type Lang } from './i18n';
import { hits, sideProb } from './labels';

export type Item = Pick | Prop;
export interface Breakdown { needs: string; pros: string[]; cons: string[] }

export const isProp = (x: Item): x is Prop => 'player' in x;
export const chanceOf = (x: Item): number => (isProp(x) ? x.p_side : x.our_prob);

/** Surest first, then the earlier start. */
export const compareRank = (a: Item, b: Item): number => chanceOf(b) - chanceOf(a) || Date.parse(a.starts_at) - Date.parse(b.starts_at);

/** The lowest odds that pay off in the long run at this chance, rounded up. Below 1% no real odds would. */
export const breakEven = (lang: Lang, chance: number): string =>
  chance < 0.01 ? '' : t(lang, 'why.breakEven', { odds: (Math.ceil(100 / chance) / 100).toFixed(2) });

/** The count that settles the bet: the least that wins an over, the most that wins an under. */
export const winningCount = (line: number, side: string): number => (side === 'under' ? Math.ceil(line) - 1 : Math.floor(line) + 1);

const average = (v: number[]) => v.reduce((sum, x) => sum + x, 0) / v.length;
const short = (n: number) => String(Math.round(n * 10) / 10);
const NBA_TEAMS_THIRD = 10; // a defence rank in the top or bottom third of 30 says something

function propBreakdown(lang: Lang, p: Prop, line: number): Breakdown {
  const pros: string[] = [];
  const cons: string[] = [];
  const over = p.side === 'over';
  const chance = line === p.line ? p.p_side : sideProb(p.dist, line, p.side, p.cal);
  const stat = t(lang, `stat.${p.stat}`);
  const m = p.last10.length;
  const n = hits(p.last10, line, p.side);
  const margin = over ? p.projection - line : line - p.projection;

  // each sentence says which way the games went; a game landing on a whole-number line is neither
  const went = (side: string) => ({ text: side === 'over' ? 'why.wentOver' : 'why.stayedUnder', count: hits(p.last10, line, side) });
  if (!m) cons.push(t(lang, 'why.noGames'));
  else if (n / m >= 0.6) pros.push(t(lang, went(p.side).text, { n, m }));
  else {
    const other = went(over ? 'under' : 'over');
    if (other.count) cons.push(t(lang, other.text, { n: other.count, m }));
  }
  if (m && m < 10) cons.push(t(lang, 'why.fewGames', { m }));

  const projection = { projection: short(p.projection), gap: short(Math.abs(margin)) };
  if (margin >= Math.max(0.5, line * 0.1)) pros.push(t(lang, over ? 'why.projAbove' : 'why.projBelow', projection));
  else cons.push(t(lang, margin < 0 ? 'why.wrongSide' : 'why.thin', projection));

  if (m >= 8) {
    const recent = average(p.last10.slice(-5));
    const drift = recent - average(p.last10);
    if (Math.abs(drift) >= Math.max(0.3, average(p.last10) * 0.1)) {
      (drift > 0 === over ? pros : cons).push(t(lang, drift > 0 ? 'why.trendUp' : 'why.trendDown', { avg: short(recent) }));
    }
  }

  // Rank 1 allows the fewest of this stat.
  const defence = p.reasons.find((r) => r.code === 'opp_defense');
  if (p.sport === 'nba' && defence) {
    const rank = Number(defence.params.rank);
    const tough = rank <= NBA_TEAMS_THIRD;
    if (tough || rank > 30 - NBA_TEAMS_THIRD) {
      (tough === over ? cons : pros).push(t(lang, tough ? 'why.defTough' : 'why.defSoft', { opp: p.opponent, stat: stat.toLowerCase() }));
    }
  }
  // a listed absence only ever raises a projection
  const gone = p.reasons.find((r) => r.code === 'teammates_out');
  if (gone && Number(gone.params.shift) >= 0.1) {
    const params = { players: String(gone.params.players), shift: short(Number(gone.params.shift)) };
    (over ? pros : cons).unshift(t(lang, 'why.outUp', params));
  }
  if (chance < 0.45) cons.push(t(lang, 'why.unlikely'));
  else if (chance < 0.57) cons.push(t(lang, 'why.coinFlip'));
  if (!cons.length) cons.push(t(lang, 'why.stillMiss', { chance: percent(1 - chance) }));

  const count = winningCount(line, p.side);
  const needs = t(lang, over ? 'why.needsAtLeast' : 'why.needsAtMost', { player: p.player, count, stat: stat.toLowerCase() });
  return { needs, pros, cons };
}

function pickBreakdown(lang: Lang, p: Pick): Breakdown {
  const pros: string[] = [];
  const cons: string[] = [];
  const series = p.sport === 'dota2' || p.sport === 'mlbb'; // a "game" there is one map

  for (const r of p.reasons) {
    // the job attaches form whether it helps or not: a poor run is a reason against
    if (r.code === 'form_last10' && Number(r.params.wins) / Number(r.params.n) < 0.6) cons.push(t(lang, 'why.poorForm', r.params));
    else pros.push(reasonText(lang, r));
  }
  // esports have no home side (ELO_HOME_ADVANTAGE is 0)
  if (p.selection === p.away && !series) cons.push(t(lang, 'why.away', { team: p.selection }));

  if (p.odds === null || p.implied_prob === null) cons.push(t(lang, 'why.noOdds'));
  else {
    const odds = p.odds.toFixed(2);
    // most of our number comes from the odds (MARKET_WEIGHT), so they lead
    if (p.our_prob >= 0.5) pros.unshift(t(lang, 'why.value', { ours: percent(p.our_prob), market: percent(p.implied_prob) }));
    if (p.odds * p.our_prob >= 1.02) pros.push(t(lang, 'why.priceGood', { odds }));
    else if (p.odds * p.our_prob < 1) cons.push(t(lang, 'why.priceShort', { odds }));
    if (p.our_prob < p.implied_prob - 0.005) cons.push(t(lang, 'why.marketHigher'));
  }
  if (p.our_prob < 0.45) cons.push(t(lang, 'why.unlikely'));
  else if (p.our_prob < 0.55) cons.push(t(lang, 'why.coinFlip'));
  if (!cons.length) cons.push(t(lang, 'why.stillMiss', { chance: percent(1 - p.our_prob) }));
  return { needs: t(lang, series ? 'why.needsSeries' : 'why.needsWin', { team: p.selection }), pros, cons };
}

export const breakdown = (lang: Lang, item: Item, line?: number): Breakdown =>
  isProp(item) ? propBreakdown(lang, item, line ?? item.line) : pickBreakdown(lang, item);
