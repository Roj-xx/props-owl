import { beforeEach, describe, expect, it, vi } from 'vitest';

vi.mock('../../functions/lib/access', () => ({ verifyAccess: vi.fn() }));
import { verifyAccess } from '../../functions/lib/access';
import { onRequestDelete, onRequestGet } from '../../functions/admin/api/feedback';

const key = (i: number) => `f:${String(9_000_000_000_000 - i).padStart(13, '0')}:abc${String(i % 1000).padStart(3, '0')}`;
const value = (n: number) => JSON.stringify({ m: `msg ${n}`, t: 'idea', l: 'en', at: '2026-01-01T00:00:00Z', extra: 'dropped' });

// Fake KV: lists ascending by key like the real one, pages of `pageSize`.
function fakeKv(data: Record<string, string | null>, pageSize = 1000) {
  const names = Object.keys(data).sort();
  return {
    list: vi.fn(async ({ cursor }: { prefix: string; cursor?: string }) => {
      const from = cursor ? Number(cursor) : 0;
      const keys = names.slice(from, from + pageSize).map((name) => ({ name }));
      const done = from + pageSize >= names.length;
      return { keys, list_complete: done, cursor: done ? undefined : String(from + pageSize) };
    }),
    get: vi.fn(async (k: string) => data[k] ?? null),
    delete: vi.fn(async (_k: string) => {}),
  };
}

const get = (FEEDBACK?: ReturnType<typeof fakeKv>) =>
  onRequestGet({ request: new Request('https://x.test/admin/api/feedback'), env: { ACCESS_TEAM_DOMAIN: 't', ACCESS_AUD: 'a', FEEDBACK } });
const del = (id: string | null, FEEDBACK?: ReturnType<typeof fakeKv>) =>
  onRequestDelete({
    request: new Request(`https://x.test/admin/api/feedback${id === null ? '' : `?id=${encodeURIComponent(id)}`}`, { method: 'DELETE' }),
    env: { ACCESS_TEAM_DOMAIN: 't', ACCESS_AUD: 'a', FEEDBACK },
  });

beforeEach(() => vi.mocked(verifyAccess).mockResolvedValue(true));

describe('admin feedback access', () => {
  it('answers 403 and touches nothing without Access', async () => {
    vi.mocked(verifyAccess).mockResolvedValue(false);
    const kv = fakeKv({ [key(1)]: value(1) });
    expect((await get(kv)).status).toBe(403);
    expect((await del(key(1), kv)).status).toBe(403);
    expect(kv.list).not.toHaveBeenCalled();
    expect(kv.get).not.toHaveBeenCalled();
    expect(kv.delete).not.toHaveBeenCalled();
  });
  it('answers 503 not_configured without the binding', async () => {
    for (const res of [await get(), await del(key(1))]) {
      expect(res.status).toBe(503);
      expect(await res.json()).toEqual({ error: 'not_configured' });
    }
  });
});

describe('GET /admin/api/feedback', () => {
  it('returns newest first, with only the five fields, and no-store', async () => {
    // Inverted time: the smaller key is the newer message, and KV lists it first.
    const kv = fakeKv({ [key(1)]: value(1), [key(2)]: value(2), [key(3)]: value(3) });
    const res = await get(kv);
    expect(res.status).toBe(200);
    expect(res.headers.get('Cache-Control')).toBe('no-store');
    const { items } = await res.json();
    expect(items.map((i: { id: string }) => i.id)).toEqual([key(3), key(2), key(1)]);
    expect(Object.keys(items[0]).sort()).toEqual(['at', 'id', 'l', 'm', 't']);
    expect(items[0]).toMatchObject({ m: 'msg 3', t: 'idea', l: 'en', at: '2026-01-01T00:00:00Z' });
  });
  it('caps at 200 across pages', async () => {
    const data: Record<string, string> = {};
    for (let i = 0; i < 450; i++) data[key(i)] = value(i);
    const kv = fakeKv(data, 100);
    const { items } = await (await get(kv)).json();
    expect(items).toHaveLength(200);
    expect(items[0].id).toBe(Object.keys(data).sort()[0]);
    expect(kv.get).toHaveBeenCalledTimes(200);
  });
  it('skips null and invalid values', async () => {
    const kv = fakeKv({ [key(1)]: value(1), [key(2)]: null, [key(3)]: 'not json', [key(4)]: value(4) });
    const { items } = await (await get(kv)).json();
    expect(items.map((i: { id: string }) => i.id)).toEqual([key(4), key(1)]);
  });
});

describe('DELETE /admin/api/feedback', () => {
  it('answers 400 for a missing or malformed id and deletes nothing', async () => {
    const kv = fakeKv({});
    for (const id of [null, '', 'f:1:abc123', 'x:1234567890123:abc123', 'f:1234567890123:ABC123', 'f:1234567890123:abc12', 'f:1234567890123:abc123/extra']) {
      expect((await del(id, kv)).status).toBe(400);
    }
    expect(kv.delete).not.toHaveBeenCalled();
  });
  it('deletes a valid id and answers 204', async () => {
    const kv = fakeKv({});
    const res = await del(key(7), kv);
    expect(res.status).toBe(204);
    expect(kv.delete).toHaveBeenCalledExactlyOnceWith(key(7));
  });
});
