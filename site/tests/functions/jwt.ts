// A throwaway Access team: a local RSA key pair, and tokens signed with it.
export const TEAM = 'team.cloudflareaccess.com';
export const AUD = 'test-aud';
export const CERTS = `https://${TEAM}/cdn-cgi/access/certs`;
export const ACCESS_ENV = { ACCESS_TEAM_DOMAIN: TEAM, ACCESS_AUD: AUD };

const RSA = { name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' };
const b64 = (data: string | ArrayBuffer) => Buffer.from(data as ArrayBuffer).toString('base64url');

export async function team(kid = 'k1') {
  const { publicKey, privateKey } = await crypto.subtle.generateKey(RSA, true, ['sign', 'verify']);
  const jwk = { ...(await crypto.subtle.exportKey('jwk', publicKey)), kid };
  async function token(claims: Record<string, unknown> = {}, header: Record<string, unknown> = {}) {
    const now = Math.floor(Date.now() / 1000);
    const head = b64(JSON.stringify({ alg: 'RS256', kid, ...header }));
    const body = b64(JSON.stringify({ aud: [AUD], iss: `https://${TEAM}`, exp: now + 600, nbf: now - 60, ...claims }));
    const signature = await crypto.subtle.sign(RSA.name, privateKey, new TextEncoder().encode(`${head}.${body}`));
    return `${head}.${body}.${b64(signature)}`;
  }
  return { jwks: { keys: [jwk] }, token };
}

export const withToken = (jwt: string | null, url = 'https://propsowl.test/admin/api/stats') =>
  new Request(url, { headers: jwt === null ? {} : { 'Cf-Access-Jwt-Assertion': jwt } });
