// Public and unauthenticated: stores only allowlisted values, and never looks at the IP or headers.
import { BET_TYPES, EVENT_NAMES, SPORTS } from '../../src/lib/track';

// shortcut: hand-written binding type; use `wrangler types` once wrangler is a dependency.
type Env = { EVENTS: { writeDataPoint(point: { blobs: string[]; doubles: number[]; indexes: string[] }): void } };

const MAX_BYTES = 1024;
const LANGS = ['en', 'tl'];
const PATH = /^\/[a-z0-9/_-]{0,80}$/;

const oneOf = (list: readonly string[], v: unknown): v is string => typeof v === 'string' && list.includes(v);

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

export async function onRequestPost({ request, env }: { request: Request; env: Env }): Promise<Response> {
  let body: Record<string, unknown>;
  try {
    body = Object(JSON.parse(await readBody(request)));
  } catch {
    return new Response(null, { status: 400 });
  }
  const { n, s, b, l, p } = body;
  if (
    !oneOf(EVENT_NAMES, n) ||
    !(s === undefined || oneOf(SPORTS, s)) ||
    !(b === undefined || oneOf(BET_TYPES, b)) ||
    !oneOf(LANGS, l) ||
    typeof p !== 'string' ||
    !PATH.test(p)
  ) {
    return new Response(null, { status: 400 });
  }
  env.EVENTS.writeDataPoint({ blobs: [n, s ?? '', b ?? '', l, p], doubles: [1], indexes: [n] });
  return new Response(null, { status: 204 });
}
