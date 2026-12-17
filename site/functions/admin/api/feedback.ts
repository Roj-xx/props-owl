// Owner-only inbox for /admin. Cloudflare Access guards the path; verifyAccess checks again.
import { verifyAccess } from '../../lib/access';

type Kv = {
  list(options: { prefix: string; cursor?: string }): Promise<{ keys: { name: string }[]; list_complete: boolean; cursor?: string }>;
  get(key: string): Promise<string | null>;
  delete(key: string): Promise<void>;
};
type Env = { ACCESS_TEAM_DOMAIN: string; ACCESS_AUD: string; FEEDBACK?: Kv };

const headers = { 'Cache-Control': 'no-store' };
const ID = /^f:\d{13}:[a-z0-9]{6}$/;
const MAX_KEYS = 1000;
const MAX_ITEMS = 200;
const BATCH = 20;

type Ctx = { request: Request; env: Env };

// Returns the error response, or the namespace when the caller may proceed.
async function gate({ request, env }: Ctx): Promise<Response | Kv> {
  if (!(await verifyAccess(request, env))) return new Response(null, { status: 403, headers });
  if (!env.FEEDBACK) return Response.json({ error: 'not_configured' }, { status: 503, headers });
  return env.FEEDBACK;
}

export async function onRequestGet(ctx: Ctx): Promise<Response> {
  const kv = await gate(ctx);
  if (kv instanceof Response) return kv;
  const names: string[] = [];
  let cursor: string | undefined;
  do {
    const page = await kv.list({ prefix: 'f:', cursor });
    names.push(...page.keys.map((k) => k.name));
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor && names.length < MAX_KEYS);
  // Keys start with a fixed-width timestamp, so a reverse sort is newest first.
  const newest = names.sort().reverse().slice(0, MAX_ITEMS);
  const items: { id: string; m: string; t: string; l: string; at: string }[] = [];
  for (let i = 0; i < newest.length; i += BATCH) {
    const chunk = newest.slice(i, i + BATCH);
    const values = await Promise.all(chunk.map((id) => kv.get(id)));
    values.forEach((raw, j) => {
      try {
        const v = JSON.parse(raw ?? '');
        items.push({ id: chunk[j], m: v.m, t: v.t, l: v.l, at: v.at });
      } catch {
        // Expired between list and get, or not ours: skip.
      }
    });
  }
  return Response.json({ items }, { headers });
}

export async function onRequestDelete(ctx: Ctx): Promise<Response> {
  const kv = await gate(ctx);
  if (kv instanceof Response) return kv;
  const id = new URL(ctx.request.url).searchParams.get('id') ?? '';
  if (!ID.test(id)) return new Response(null, { status: 400, headers });
  await kv.delete(id);
  return new Response(null, { status: 204, headers });
}
