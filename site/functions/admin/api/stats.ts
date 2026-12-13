// Owner-only numbers for /admin. Cloudflare Access guards the path; verifyAccess checks again.
// The token stays on the server, and no request value is ever put into a query.
import { BET_TYPES, EVENT_NAMES, SPORTS } from '../../../src/lib/track';
import { verifyAccess } from '../../lib/access';

type Env = {
  ACCESS_TEAM_DOMAIN: string;
  ACCESS_AUD: string;
  CF_API_TOKEN: string;
  CF_ACCOUNT_ID: string;
  /** Web Analytics site tag. Without it, every site on the account is counted. */
  CF_SITE_TAG?: string;
};

const API = 'https://api.cloudflare.com/client/v4';
const DAY = 86_400_000;
const PHT = 8 * 3_600_000;
// shortcut: assumes one RUM query may span 30 days (its limit is not documented); widen if Cloudflare allows more.
const WINDOW_DAYS = 30;

type Group = { count: number; sum: { visits: number }; dimensions: Record<string, string> };
type Rum = Record<'hours' | 'countries' | 'devices' | 'pages' | 'referrers', Group[]>;

const rumQuery = (site: boolean) => {
  const filter = `{datetime_geq: $start, datetime_leq: $end${site ? ', siteTag: $site' : ''}}`;
  const part = (alias: string, dimension: string, limit: number, orderBy = 'count_DESC') =>
    `${alias}: rumPageloadEventsAdaptiveGroups(limit: ${limit}, filter: ${filter}, orderBy: [${orderBy}]) { count sum { visits } dimensions { ${dimension} } }`;
  return `query($account: string, $start: string, $end: string${site ? ', $site: string' : ''}) {
    viewer { accounts(filter: {accountTag: $account}) {
      ${part('hours', 'datetimeHour', 1000, 'datetimeHour_ASC')}
      ${part('countries', 'countryName', 300)}
      ${part('devices', 'deviceType', 10)}
      ${part('pages', 'requestPath', 500)}
      ${part('referrers', 'refererHost', 500, 'sum_visits_DESC')}
    } }
  }`;
};

async function upstream(env: Env, url: string, body: string, type = 'application/json'): Promise<any> {
  const response = await fetch(url, {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.CF_API_TOKEN}`, 'Content-Type': type },
    body,
  });
  if (!response.ok) throw new Error(`${url} answered ${response.status}`);
  return response.json();
}

async function rum(env: Env, start: number, end: number): Promise<Rum> {
  const variables = {
    account: env.CF_ACCOUNT_ID,
    start: new Date(start).toISOString(),
    end: new Date(end).toISOString(),
    ...(env.CF_SITE_TAG && { site: env.CF_SITE_TAG }),
  };
  const answer = await upstream(env, `${API}/graphql`, JSON.stringify({ query: rumQuery(!!env.CF_SITE_TAG), variables }));
  // GraphQL reports its failures with a 200.
  const account = answer.data?.viewer?.accounts?.[0];
  if (answer.errors?.length || !account) throw new Error(`GraphQL: ${JSON.stringify(answer.errors)}`);
  return account;
}

/** Sums one metric per dimension value across the windows. */
function tally(windows: Rum[], part: keyof Rum, dimension: string, metric = (g: Group) => g.count): [string, number][] {
  const totals = new Map<string, number>();
  for (const group of windows.flatMap((w) => w[part])) {
    const key = group.dimensions[dimension];
    totals.set(key, (totals.get(key) ?? 0) + metric(group));
  }
  return [...totals].sort((a, b) => b[1] - a[1]);
}

const share = (rows: [string, number][], match: (key: string) => boolean) => {
  const total = rows.reduce((sum, [, n]) => sum + n, 0);
  return total ? rows.reduce((sum, [key, n]) => sum + (match(key) ? n : 0), 0) / total : 0;
};

async function collect(env: Env, days: number) {
  const now = Date.now();
  // Days are Manila days: midnight there is 16:00 UTC the day before.
  const today = Math.floor((now + PHT) / DAY) * DAY - PHT;
  const first = today - (days - 1) * DAY;
  const spans: [number, number][] = [];
  for (let end = now, start = today - (WINDOW_DAYS - 1) * DAY; end > first; end = start - 1000, start -= WINDOW_DAYS * DAY) {
    spans.push([Math.max(start, first), end]);
  }

  const [windows, sql] = await Promise.all([
    Promise.all(spans.map(([start, end]) => rum(env, start, end))),
    // Column order is set by functions/api/e.ts: blob1 = event, blob2 = sport, blob3 = bet type.
    upstream(env, `${API}/accounts/${env.CF_ACCOUNT_ID}/analytics_engine/sql`,
      `SELECT blob1 AS event, blob2 AS sport, blob3 AS bet_type, SUM(_sample_interval) AS n FROM propsowl_events ` +
      `WHERE timestamp > NOW() - INTERVAL '${days}' DAY GROUP BY event, sport, bet_type FORMAT JSON`, 'text/plain'),
  ]);

  const daily = new Map(Array.from({ length: days }, (_, i) => {
    const date = new Date(first + i * DAY + PHT).toISOString().slice(0, 10);
    return [date, { date, visitors: 0, pageviews: 0 }];
  }));
  for (const group of windows.flatMap((w) => w.hours)) {
    const row = daily.get(new Date(Date.parse(group.dimensions.datetimeHour) + PHT).toISOString().slice(0, 10));
    if (!row) continue;
    // Cloudflare Web Analytics is cookieless: it counts visits, not unique people.
    row.visitors += group.sum.visits;
    row.pageviews += group.count;
  }
  const visitors_daily = [...daily.values()];

  const events = Object.fromEntries(EVENT_NAMES.map((name) => [name, 0]));
  const bets = new Map<string, number>();
  const sports = new Map<string, number>();
  for (const row of sql.data as { event: string; sport: string; bet_type: string; n: string | number }[]) {
    if (!(EVENT_NAMES as readonly string[]).includes(row.event)) continue;
    events[row.event] += Number(row.n);
    if ((SPORTS as readonly string[]).includes(row.sport)) sports.set(row.sport, (sports.get(row.sport) ?? 0) + Number(row.n));
    if (row.event === 'bet_type' && (BET_TYPES as readonly string[]).includes(row.bet_type)) {
      bets.set(row.bet_type, (bets.get(row.bet_type) ?? 0) + Number(row.n));
    }
  }

  return {
    range: `${days}d`,
    visitors_daily,
    totals: {
      visitors: visitors_daily.reduce((sum, d) => sum + d.visitors, 0),
      pageviews: visitors_daily.reduce((sum, d) => sum + d.pageviews, 0),
    },
    share_ph: share(tally(windows, 'countries', 'countryName'), (c) => c === 'PH' || c === 'Philippines'),
    share_mobile: share(tally(windows, 'devices', 'deviceType'), (d) => d.toLowerCase() === 'mobile'),
    top_pages: tally(windows, 'pages', 'requestPath').slice(0, 10).map(([path, views]) => ({ path, views })),
    // An empty host is a direct visit; zero visits is a move between our own pages.
    top_referrers: tally(windows, 'referrers', 'refererHost', (g) => g.sum.visits)
      .filter(([host, visits]) => host && visits)
      .slice(0, 10)
      .map(([host, visits]) => ({ host, visits })),
    events,
    top_sports: [...sports].sort((a, b) => b[1] - a[1]).map(([sport, count]) => ({ sport, count })),
    top_bet_type: [...bets].sort((a, b) => b[1] - a[1])[0]?.[0] ?? null,
  };
}

export async function onRequestGet({ request, env }: { request: Request; env: Env }): Promise<Response> {
  const headers = { 'Cache-Control': 'no-store' };
  if (!(await verifyAccess(request, env))) return new Response(null, { status: 403, headers });
  const days = new URL(request.url).searchParams.get('range') === '90d' ? 90 : 30;
  try {
    return Response.json(await collect(env, days), { headers });
  } catch (error) {
    // Seen only in the server log (wrangler pages deployment tail), never sent to the browser.
    console.error(error);
    return Response.json({ error: 'analytics_unavailable' }, { status: 502, headers });
  }
}
