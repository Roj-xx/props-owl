// Ranking and the for/against breakdown, from the contract's own fields only. Safe for client code.
import type { Pick, Prop } from '../types/contract';
import { percent } from './format';
import { reasonText, t, type Lang } from './i18n';
import { hits, sideProb } from './labels';

export type Item = Pick | Prop;
export interface Breakdown { needs: string; pros: string[]; cons: string[] }

export const isProp = (x: Item): x is Prop => 'player' in x;
export const chanceOf = (x: Item): number => (isProp(x) ? x.p_side : x.our_prob);
/** How far our chance is above the one in the odds; null without odds. */
export const edgeOf = (x: Item): number | null => (isProp(x) || x.implied_prob === null ? null : x.our_prob - x.implied_prob);

export const TIER = { high: 2, medium: 1, low: 0 } as const;

/** Best first: confidence, then edge over the odds (none counts last), then chance, then the earlier start. */
export function compareRank(a: Item, b: Item): number {
  const edge = (x: Item) => edgeOf(x) ?? -2;
  return TIER[b.confidence] - TIER[a.confidence] || edge(b) - edge(a) || chanceOf(b) - chanceOf(a) || Date.parse(a.starts_at) - Date.parse(b.starts_at);
}

/** A match pick must beat the odds by at least this to be called one of the best (the pipeline's value margin). */
export const BEST_MIN_EDGE = 0.03;

/**
 * The short list: matches that beat the odds by 3+ points at medium confidence or better, one per game, and the
 * day's best player props (already capped per sport by the pipeline). Fewer is fine, and none is fine too.
 */
export function bestOfDay(picks: Pick[], props: Prop[], propIds: string[], now: number, caps = { picks: 3, props: 3 }): { picks: Pick[]; props: Prop[] } {
  const seen = new Set<string>();
  const games = picks
    .filter((p) => Date.parse(p.starts_at) > now && p.confidence !== 'low' && (edgeOf(p) ?? -1) >= BEST_MIN_EDGE)
    .sort(compareRank)
    .filter((p) => !seen.has(p.event_id) && seen.add(p.event_id))
    .slice(0, caps.picks);
  const ids = new Set(propIds);
  const players = new Set<string>();
  const chosen = props
    .filter((p) => ids.has(p.id) && p.confidence !== 'low' && Date.parse(p.starts_at) > now)
    .sort((a, b) => b.p_side - a.p_side || a.id.localeCompare(b.id))
    .filter((p) => !players.has(p.player) && players.add(p.player))
    .slice(0, caps.props);
  return { picks: games, props: chosen };
}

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
  const needs =
    p.stat === 'anytime_goal'
      ? t(lang, count > 1 ? 'why.needsGoals' : 'why.needsGoal', { player: p.player, count })
      : t(lang, over ? 'why.needsAtLeast' : 'why.needsAtMost', { player: p.player, count, stat: stat.toLowerCase() });
  return { needs, pros, cons };
}

function pickNeeds(lang: Lang, p: Pick): string {
  const series = p.sport === 'dota2' || p.sport === 'mlbb'; // a "game" there is one map
  if (p.market === 'winner') {
    return p.selection === 'draw' ? t(lang, 'why.needsDraw') : t(lang, series ? 'why.needsSeries' : 'why.needsWin', { team: p.selection });
  }
  if (p.market === 'btts') return t(lang, p.selection === 'no' ? 'why.needsBttsNo' : 'why.needsBttsYes');
  if (p.market === 'series_score') {
    // the score reads home first
    const [home = 0, away = 0] = p.selection.split('-').map(Number);
    return t(lang, 'why.needsScore', { team: home > away ? p.home : p.away, score: `${Math.max(home, away)}-${Math.min(home, away)}` });
  }
  const unit = p.market === 'maps_total' ? 'maps' : p.sport === 'nba' || p.sport === 'football' ? p.sport : 'other';
  const under = p.selection === 'under';
  return t(lang, under ? 'why.needsTotalUnder' : 'why.needsTotalOver', { count: winningCount(p.line ?? 0, p.selection), unit: t(lang, `unit.${unit}`) });
}

function pickBreakdown(lang: Lang, p: Pick): Breakdown {
  const pros: string[] = [];
  const cons: string[] = [];
  const team = p.market === 'winner' && p.selection !== 'draw' ? p.selection : null;

  for (const r of p.reasons) {
    if (r.code === 'market_value') continue; // the price line below says it better
    // the job attaches form whether it helps or not: a poor run is a reason against
    if (r.code === 'form_last10' && Number(r.params.wins) / Number(r.params.n) < 0.6) cons.push(t(lang, 'why.poorForm', r.params));
    else pros.push(reasonText(lang, r));
  }
  // esports have no home side (ELO_HOME_ADVANTAGE is 0)
  if (team && team === p.away && (p.sport === 'nba' || p.sport === 'football')) cons.push(t(lang, 'why.away', { team }));

  if (p.odds === null || p.implied_prob === null) cons.push(t(lang, 'why.noOdds'));
  else {
    const odds = p.odds.toFixed(2);
    // the edge is what ranks a pick, so it leads
    if (p.value) pros.unshift(t(lang, 'why.value', { ours: percent(p.our_prob), market: percent(p.implied_prob) }));
    if (p.odds * p.our_prob >= 1.02) pros.push(t(lang, 'why.priceGood', { odds }));
    else if (p.odds * p.our_prob < 1) cons.push(t(lang, 'why.priceShort', { odds }));
    if (p.our_prob < p.implied_prob - 0.005) cons.push(t(lang, 'why.marketHigher'));
  }
  if (p.market === 'series_score') {
    if (p.our_prob < 0.55) cons.push(t(lang, 'why.longShot'));
  } else if (p.our_prob < 0.45) cons.push(t(lang, 'why.unlikely'));
  else if (p.our_prob < 0.55) cons.push(t(lang, 'why.coinFlip'));
  if (!pros.length) cons.push(t(lang, 'why.modelOnly'));
  if (!cons.length) cons.push(t(lang, 'why.stillMiss', { chance: percent(1 - p.our_prob) }));
  return { needs: pickNeeds(lang, p), pros, cons };
}

export const breakdown = (lang: Lang, item: Item, line?: number): Breakdown =>
  isProp(item) ? propBreakdown(lang, item, line ?? item.line) : pickBreakdown(lang, item);
