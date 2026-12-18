// Public and unauthenticated, same-origin only: stores the message, its type and the language, never the IP or headers.
// The message text is never logged.

// shortcut: hand-written binding type; use `wrangler types` once wrangler is a dependency.
type Env = { FEEDBACK?: { put(key: string, value: string, options: { expirationTtl: number }): Promise<void> } };

const MAX_BYTES = 4096;
const TTL = 90 * 86_400;
const TYPES = ['idea', 'problem', 'other'];
const LANGS = ['en', 'tl'];
// Everything below space except newline, plus DEL.
const CONTROL = /[\u0000-\u0009\u000b-\u001f\u007f]/;

// Counted while reading: a declared length can lie, and request.text() would buffer any size.
async function readBody(request: Request): Promise<string> {
  const reader = request.body!.getReader();
  const bytes = new Uint8Array(MAX_BYTES);
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    if (size + value.length > MAX_BYTES) {
      await reader.cancel();
      throw new RangeError('body too large');
    }
    bytes.set(value, size);
    size += value.length;
  }
  return new TextDecoder('utf-8', { fatal: true }).decode(bytes.subarray(0, size));
}

export type Parsed = { m: string; t: string; l: string; honeypot: boolean };

/** Returns null for anything invalid. A filled honeypot wins over every other check. */
export function parseFeedback(text: string): Parsed | null {
  let body: Record<string, unknown>;
  try {
    body = Object(JSON.parse(text));
  } catch {
    return null;
  }
  const { m, t, l, h } = body;
  if (typeof h === 'string' && h !== '') return { m: '', t: 'other', l: 'en', honeypot: true };
  if (typeof m !== 'string' || typeof t !== 'string' || typeof l !== 'string') return null;
  const message = m.trim();
  const length = [...message].length;
  if (length < 3 || length > 600 || CONTROL.test(message) || !TYPES.includes(t) || !LANGS.includes(l)) return null;
  return { m: message, t, l, honeypot: false };
}

export async function onRequestPost({ request, env }: { request: Request; env: Env }): Promise<Response> {
  if (!env.FEEDBACK) return new Response(null, { status: 503 });
  // A browser always sends Origin on a POST: refuse other sites and plain-text cross-site posts.
  if (request.headers.get('Origin') !== new URL(request.url).origin || !request.headers.get('Content-Type')?.startsWith('application/json')) {
    return new Response(null, { status: 403 });
  }
  let parsed: Parsed | null;
  try {
    parsed = parseFeedback(await readBody(request));
  } catch {
    return new Response(null, { status: 400 });
  }
  if (!parsed) return new Response(null, { status: 400 });
  if (parsed.honeypot) return new Response(null, { status: 204 });
  const rand = Array.from(crypto.getRandomValues(new Uint8Array(6)), (b) => (b % 36).toString(36)).join('');
  // Inverted time, so KV's ascending key order is newest first and the inbox never has to read every key.
  const key = `f:${String(9_999_999_999_999 - Date.now()).padStart(13, '0')}:${rand}`;
  const value = JSON.stringify({ m: parsed.m, t: parsed.t, l: parsed.l, at: new Date().toISOString() });
  try {
    await env.FEEDBACK.put(key, value, { expirationTtl: TTL });
  } catch {
    return new Response(null, { status: 503 });
  }
  return new Response(null, { status: 204 });
}
