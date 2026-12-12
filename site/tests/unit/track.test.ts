import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { track } from '../../src/lib/track';

beforeEach(() => {
  vi.stubGlobal('document', { documentElement: { lang: 'tl' } });
  vi.stubGlobal('location', { pathname: '/tl/prop/nba-1001-x/', search: '?q=secret' });
});
afterEach(() => vi.unstubAllGlobals());

const sent = (path?: string) => {
  const sendBeacon = vi.fn((_url: string, _body: string) => true);
  vi.stubGlobal('navigator', { sendBeacon });
  if (path !== undefined) vi.stubGlobal('location', { pathname: path });
  track('prop_open', { sport: 'nba' });
  return sendBeacon.mock.calls;
};

describe('track', () => {
  it('beacons the event, language and path without the query', () => {
    const [[url, body]] = sent() as [[string, string]];
    expect(url).toBe('/api/e');
    expect(JSON.parse(body)).toEqual({ n: 'prop_open', s: 'nba', l: 'tl', p: '/tl/prop/nba-1001-x/' });
  });

  it('keeps the path inside what the endpoint accepts', () => {
    const [[, body]] = sent(`/match/ID1000.A%20B/${'x'.repeat(100)}`) as [[string, string]];
    expect(JSON.parse(body).p).toMatch(/^\/match\/id1000-a-20b\/x+$/);
    expect(JSON.parse(body).p).toHaveLength(81);
  });

  it('does nothing without sendBeacon, and never throws', () => {
    vi.stubGlobal('navigator', {});
    expect(() => track('donate_click')).not.toThrow();
    vi.stubGlobal('navigator', undefined);
    expect(() => track('donate_click')).not.toThrow();
    vi.stubGlobal('navigator', {
      sendBeacon: () => {
        throw new TypeError('blocked');
      },
    });
    expect(() => track('donate_click')).not.toThrow();
  });
});
