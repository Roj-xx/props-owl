import { afterEach, beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';
import { verifyAccess } from '../../functions/lib/access';
import { ACCESS_ENV, CERTS, team, withToken } from './jwt';

let ours: Awaited<ReturnType<typeof team>>;
let impostor: Awaited<ReturnType<typeof team>>;
beforeAll(async () => {
  [ours, impostor] = await Promise.all([team(), team()]);
});
const certs = vi.fn();
beforeEach(() => {
  certs.mockReset().mockImplementation(async () => Response.json(ours.jwks));
  vi.stubGlobal('fetch', certs);
});
afterEach(() => vi.unstubAllGlobals());

const check = (jwt: string | null, env = ACCESS_ENV) => verifyAccess(withToken(jwt), env);
const past = () => Math.floor(Date.now() / 1000) - 10;

describe('verifyAccess', () => {
  it('accepts a good token and asks the team for its keys', async () => {
    expect(await check(await ours.token())).toBe(true);
    expect(certs).toHaveBeenCalledWith(CERTS);
  });

  it('accepts aud as a plain string', async () => {
    expect(await check(await ours.token({ aud: 'test-aud' }))).toBe(true);
  });

  it('accepts a team domain pasted with its scheme', async () => {
    expect(await check(await ours.token(), { ...ACCESS_ENV, ACCESS_TEAM_DOMAIN: `https://${ACCESS_ENV.ACCESS_TEAM_DOMAIN}/` })).toBe(true);
  });

  it.each<[string, () => Promise<string | null>]>([
    ['no header', async () => null],
    ['not a JWT', async () => 'nonsense'],
    ['wrong aud', () => ours.token({ aud: ['other'] })],
    ['aud that only contains ours as text', () => ours.token({ aud: 'test-aud-2' })],
    ['wrong issuer', () => ours.token({ iss: 'https://other.cloudflareaccess.com' })],
    ['expired', () => ours.token({ exp: past() })],
    ['no exp', () => ours.token({ exp: undefined })],
    ['not yet valid', () => ours.token({ nbf: past() + 3600 })],
    ['alg none', () => ours.token({}, { alg: 'none' })],
    ['alg HS256', () => ours.token({}, { alg: 'HS256' })],
    ['unknown kid', () => ours.token({}, { kid: 'k2' })],
    ['signed by another key with the same kid', () => impostor.token()],
    ['payload swapped after signing', async () => {
      const [head, , signature] = (await ours.token()).split('.');
      return `${head}.${(await ours.token({ sub: 'someone-else' })).split('.')[1]}.${signature}`;
    }],
  ])('rejects %s', async (_name, make) => {
    expect(await check(await make())).toBe(false);
  });

  it.each(['ACCESS_AUD', 'ACCESS_TEAM_DOMAIN'])('fails closed without %s', async (name) => {
    expect(await check(await ours.token(), { ...ACCESS_ENV, [name]: '' })).toBe(false);
  });

  it('fails closed when the keys cannot be fetched', async () => {
    certs.mockImplementation(async () => new Response('down', { status: 500 }));
    expect(await check(await ours.token())).toBe(false);
    certs.mockRejectedValue(new Error('offline'));
    expect(await check(await ours.token())).toBe(false);
  });
});
