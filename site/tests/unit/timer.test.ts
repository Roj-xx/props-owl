import { afterEach, expect, it, vi } from 'vitest';
import timer from '../../../timer/worker.js';

afterEach(() => vi.unstubAllGlobals());

const fire = (response: Response) => {
  const fetch = vi.fn(async (_url: string, _init: RequestInit) => response);
  vi.stubGlobal('fetch', fetch);
  return { fetch, done: timer.scheduled({ cron: '7 13,16,23 * * *' }, { GITHUB_TOKEN: 'test-token' }) };
};

it('starts the refresh workflow with the slot that fired', async () => {
  const { fetch, done } = fire(new Response(null, { status: 204 }));
  await done;
  const [url, init] = fetch.mock.calls[0]!;
  expect(url).toBe('https://api.github.com/repos/Roj-xx/props-owl/actions/workflows/refresh.yml/dispatches');
  expect(init.method).toBe('POST');
  expect(init.headers).toMatchObject({ authorization: 'Bearer test-token', 'user-agent': 'propsowl-timer' });
  expect(JSON.parse(init.body as string)).toEqual({ ref: 'main', inputs: { slot: '7 13,16,23 * * *' } });
});

it('fails loudly when GitHub refuses, so an expired token shows in Cloudflare', async () => {
  await expect(fire(new Response('Bad credentials', { status: 401 })).done).rejects.toThrow('GitHub answered 401');
});
