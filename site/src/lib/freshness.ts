import type { Meta } from '../types/contract';

const HOUR = 3_600_000;
// Our free host starts many runs hours late (docs/ops.md): up to here is an ordinary day, past it something is broken.
const LATE_HOURS = 4;

export function freshness(
  meta: Meta,
  now: Date,
): { oddsAt: string | null; statsAt: string | null; nextAt: string | null; staleHours: number | null } {
  const sports = Object.values(meta.sports);
  const sorted = (times: (string | null)[]) =>
    times.filter((t): t is string => t !== null).sort((a, b) => Date.parse(a) - Date.parse(b));
  const hoursSince = (iso: string) => (now.getTime() - Date.parse(iso)) / HOUR;
  const parts = sports.flatMap((s) => [
    { at: s.odds_updated_at, next: s.next_odds_at },
    { at: s.stats_updated_at, next: s.next_stats_at },
  ]);
  // The oldest of what is late, never the newest of everything: that read "Outdated: last updated 0 hours ago".
  const late = sorted(parts.filter((p) => p.next && hoursSince(p.next) > LATE_HOURS).map((p) => p.at ?? p.next))[0];
  return {
    oddsAt: sorted(sports.map((s) => s.odds_updated_at)).at(-1) ?? null,
    statsAt: sorted(sports.map((s) => s.stats_updated_at)).at(-1) ?? null,
    nextAt: sorted(parts.map((p) => p.next)).find((t) => Date.parse(t) > now.getTime()) ?? null,
    staleHours: late ? hoursSince(late) : null,
  };
}
