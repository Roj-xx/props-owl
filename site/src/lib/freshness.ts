import type { Meta } from '../types/contract';

const HOUR = 3_600_000;

export function freshness(
  meta: Meta,
  now: Date,
): { state: 'ok' | 'stale'; oddsAt: string | null; statsAt: string | null; nextAt: string | null; hoursSince: number } {
  const sports = Object.values(meta.sports);
  const sorted = (times: (string | null)[]) =>
    times.filter((t): t is string => t !== null).sort((a, b) => Date.parse(a) - Date.parse(b));
  const oddsAt = sorted(sports.map((s) => s.odds_updated_at)).at(-1) ?? null;
  const statsAt = sorted(sports.map((s) => s.stats_updated_at)).at(-1) ?? null;
  const next = sorted(sports.flatMap((s) => [s.next_odds_at, s.next_stats_at]));
  // Age of the newest data; a file with no updates at all is as old as its generation.
  const latest = sorted([oddsAt, statsAt]).at(-1) ?? meta.generated_at;
  return {
    state: next.some((t) => now.getTime() - Date.parse(t) > HOUR) ? 'stale' : 'ok',
    oddsAt,
    statsAt,
    nextAt: next.find((t) => Date.parse(t) > now.getTime()) ?? null,
    hoursSince: (now.getTime() - Date.parse(latest)) / HOUR,
  };
}
