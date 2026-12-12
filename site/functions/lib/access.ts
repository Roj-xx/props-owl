// Verifies the Cloudflare Access token ourselves, in case the Access policy is ever missing or misconfigured.
type Env = { ACCESS_TEAM_DOMAIN: string; ACCESS_AUD: string };

const bytes = (b64url: string) => Uint8Array.from(atob(b64url.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const json = (b64url: string) => JSON.parse(new TextDecoder().decode(bytes(b64url)));

export async function verifyAccess(request: Request, env: Env): Promise<boolean> {
  try {
    const { ACCESS_AUD: audience } = env;
    // Cloudflare's own examples write the team domain with its scheme.
    const team = env.ACCESS_TEAM_DOMAIN?.replace(/^https:\/\/|\/$/g, '');
    const token = request.headers.get('Cf-Access-Jwt-Assertion');
    if (!token || !team || !audience) return false;
    const [head, body, signature] = token.split('.');
    const { alg, kid } = json(head);
    const { aud, iss, exp, nbf } = json(body);
    const now = Date.now() / 1000;
    // Claims first, so junk tokens never cost a key fetch. [aud].flat() keeps a string aud from matching by substring.
    if (alg !== 'RS256' || !kid || ![aud].flat().includes(audience) || iss !== `https://${team}`) return false;
    if (!(typeof exp === 'number' && exp > now) || (nbf !== undefined && !(nbf <= now))) return false;

    const certs = await fetch(`https://${team}/cdn-cgi/access/certs`);
    if (!certs.ok) return false;
    const jwk = ((await certs.json()) as { keys: (JsonWebKey & { kid: string })[] }).keys.find((key) => key.kid === kid);
    if (!jwk) return false;
    const rsa = { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' };
    const key = await crypto.subtle.importKey('jwk', jwk, rsa, false, ['verify']);
    return await crypto.subtle.verify(rsa, key, bytes(signature), new TextEncoder().encode(`${head}.${body}`));
  } catch {
    return false;
  }
}
