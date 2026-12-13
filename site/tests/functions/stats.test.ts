import { afterEach, beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';
import { onRequestGet } from '../../functions/admin/api/stats';
import { ACCESS_ENV, CERTS, team, withToken } from './jwt';

const ENV = { ...ACCESS_ENV, CF_API_TOKEN: 'test-token', CF_ACCOUNT_ID: 'acct' };
const GRAPHQL = 'https://api.cloudflare.com/client/v4/graphql';
const SQL = 'https://api.cloudflare.com/client/v4/accounts/acct/analytics_engine/sql';

let ours: Awaited<ReturnType<typeof team>>;
beforeAll(async () => {
  ours = await team();
});

const group = (count: number, dimensions: Record<string, string>, visits = 0) => ({ count, sum: { visits }, dimensions });
const rum = (part: Partial<Record<'hours' | 'countries' | 'devices' | 'pages' | 'referrers', unknown[]>> = {}) => ({
  data: { viewer: { accounts: [{ hours: [], countries: [], devices: [], pages: [], referrers: [], ...part }] } },
  errors: null,
});
// 16:00 UTC on the 12th is already the 13th in Manila.
const full = rum({
  hours: [
    group(10, { datetimeHour: '2026-12-12T15:00:00Z' }, 4),
    group(20, { datetimeHour: '2026-12-12T16:00:00Z' }, 6),
    group(10, { datetimeHour: '2026-12-13T02:00:00Z' }, 5),
  ],
  countries: [group(30, { countryName: 'PH' }), group(10, { countryName: 'US' })],
  devices: [group(25, { deviceType: 'mobile' }), group(15, { deviceType: 'desktop' })],
  pages: [group(12, { requestPath: '/builder/' }), group(28, { requestPath: '/' })],
  referrers: [group(20, { refererHost: '' }, 9), group(5, { refererHost: 'google.com' }, 3), group(8, { refererHost: 'propsowl.com' }, 0)],
});
const rows = {
  data: [
    { event: 'donate_click', bet_type: '', n: '3' },
    { event: 'bet_type', bet_type: 'parlay', n: '7' },
    { event: 'bet_type', bet_type: 'single', n: 2 },
    { event: 'add_to_builder', bet_type: '', sport: 'nba', n: 5 },
    { event: 'add_to_builder', bet_type: '', sport: 'dota2', n: 6 },
    { event: 'line_edit', bet_type: '', sport: 'dota2', n: 2 },
    { event: 'line_edit', bet_type: '', sport: 'curling', n: 1 },
    { event: 'made_up', bet_type: '', n: 99 },
  ],
};

// The first 30-day window gets the data; earlier windows are empty, so nothing is counted twice.
let graphql: () => Response;
let sql: () => Response;
let calls: { url: string; init: RequestInit }[];
beforeEach(() => {
  vi.useFakeTimers({ toFake: ['Date'], now: new Date('2026-12-13T04:00:00Z') });
  let windows = 0;
  calls = [];
  graphql = () => Response.json(windows++ === 0 ? full : rum());
  sql = () => Response.json(rows);
  vi.stubGlobal('fetch', async (url: string, init: RequestInit) => {
    if (url === CERTS) return Response.json(ours.jwks);
    calls.push({ url, init });
    if (url === GRAPHQL) return graphql();
    if (url === SQL) return sql();
    throw new Error(`unexpected ${url}`);
  });
  vi.spyOn(console, 'error').mockImplementation(() => {});
});
afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

const get = async (query = '', jwt?: string | null, env = ENV) =>
  onRequestGet({
    request: withToken(jwt === undefined ? await ours.token() : jwt, `https://propsowl.test/admin/api/stats${query}`),
    env,
  });
const sent = (url: string) => calls.filter((call) => call.url === url).map((call) => call.init);

describe('GET /admin/api/stats', () => {
  it('refuses a request without a token, and calls nothing upstream', async () => {
    const response = await get('', null);
    expect(response.status).toBe(403);
    expect(calls).toEqual([]);
  });

  it('refuses a token for another application', async () => {
    expect((await get('', await ours.token({ aud: ['other'] }))).status).toBe(403);
    expect(calls).toEqual([]);
  });

  it('returns exact totals, shares and tops', async () => {
    const response = await get();
    expect(response.status).toBe(200);
    expect(response.headers.get('cache-control')).toBe('no-store');
    const body = (await response.json()) as any;
    expect(body.range).toBe('30d');
    expect(body.visitors_daily).toHaveLength(30);
    expect(body.visitors_daily[0]).toEqual({ date: '2026-11-14', visitors: 0, pageviews: 0 });
    expect(body.visitors_daily.slice(-2)).toEqual([
      { date: '2026-12-12', visitors: 4, pageviews: 10 },
      { date: '2026-12-13', visitors: 11, pageviews: 30 },
    ]);
    expect(body.totals).toEqual({ visitors: 15, pageviews: 40 });
    expect(body.share_ph).toBe(0.75);
    expect(body.share_mobile).toBe(0.625);
    expect(body.top_pages).toEqual([{ path: '/', views: 28 }, { path: '/builder/', views: 12 }]);
    expect(body.top_referrers).toEqual([{ host: 'google.com', visits: 3 }]);
    expect(body.events).toEqual({
      pick_view: 0, prop_open: 0, line_edit: 3, add_to_builder: 11, bet_type: 9, guide_read: 0, lang_toggle: 0, donate_click: 3,
    });
    expect(body.top_bet_type).toBe('parlay');
    expect(body.top_sports).toEqual([{ sport: 'dota2', count: 8 }, { sport: 'nba', count: 5 }]);
  });

  it('uses the server token upstream and counts sampled events', async () => {
    await get();
    for (const { init } of calls) expect((init.headers as Record<string, string>).Authorization).toBe('Bearer test-token');
    // The body is raw SQL, so it must not claim to be JSON.
    expect((sent(SQL)[0].headers as Record<string, string>)['Content-Type']).toBe('text/plain');
    const query = sent(SQL)[0].body as string;
    expect(query).toContain('SUM(_sample_interval)');
    expect(query).toContain('propsowl_events');
    expect(query).toContain('blob2 AS sport');
    expect(query).toContain("INTERVAL '30' DAY");
    const { variables } = JSON.parse(sent(GRAPHQL)[0].body as string);
    expect(variables).toEqual({ account: 'acct', start: '2026-11-13T16:00:00.000Z', end: '2026-12-13T04:00:00.000Z' });
  });

  it('asks for 90 days in windows of at most 30', async () => {
    const body = (await (await get('?range=90d')).json()) as any;
    expect(body.range).toBe('90d');
    expect(body.visitors_daily).toHaveLength(90);
    expect(body.totals.pageviews).toBe(40);
    expect(sent(SQL)[0].body).toContain("INTERVAL '90' DAY");
    const spans = sent(GRAPHQL).map((init) => JSON.parse(init.body as string).variables);
    expect(spans).toHaveLength(3);
    expect(spans.map((v) => v.start)).toEqual(['2026-11-13T16:00:00.000Z', '2026-10-14T16:00:00.000Z', '2026-09-14T16:00:00.000Z']);
    for (const v of spans) expect(Date.parse(v.end) - Date.parse(v.start)).toBeLessThanOrEqual(30 * 86_400_000);
  });

  it('never puts the range parameter into a query', async () => {
    const body = (await (await get("?range=1'%20OR%201=1")).json()) as any;
    expect(body.range).toBe('30d');
    expect(sent(SQL)[0].body).not.toContain('OR 1=1');
  });

  it('filters to one site when CF_SITE_TAG is set', async () => {
    await get('', undefined, { ...ENV, CF_SITE_TAG: 'site-1' } as typeof ENV);
    const { query, variables } = JSON.parse(sent(GRAPHQL)[0].body as string);
    expect(variables.site).toBe('site-1');
    expect(query).toContain('siteTag: $site');
  });

  it('has zero shares and no top bet type with no traffic', async () => {
    graphql = () => Response.json(rum());
    sql = () => Response.json({ data: [] });
    const body = (await (await get()).json()) as any;
    expect([body.share_ph, body.share_mobile, body.top_bet_type, body.totals.pageviews]).toEqual([0, 0, null, 0]);
  });

  it.each<[string, () => void]>([
    ['GraphQL 500', () => { graphql = () => new Response('boom', { status: 500 }); }],
    ['GraphQL errors with a 200', () => { graphql = () => Response.json({ data: null, errors: [{ message: 'secret detail' }] }); }],
    ['no account in the answer', () => { graphql = () => Response.json({ data: { viewer: { accounts: [] } } }); }],
    ['SQL 500', () => { sql = () => new Response('boom', { status: 500 }); }],
    ['SQL answer that is not JSON', () => { sql = () => new Response('Code: 62'); }],
    ['a network failure', () => { sql = () => { throw new Error('offline'); }; }],
  ])('answers 502 on %s, without the upstream text', async (_name, breakIt) => {
    breakIt();
    const response = await get();
    expect(response.status).toBe(502);
    expect(await response.json()).toEqual({ error: 'analytics_unavailable' });
  });
});
