import { describe, expect, it, vi } from 'vitest';
import { onRequestPost, parseFeedback } from '../../functions/api/feedback';

const body = (o: Record<string, unknown>) => JSON.stringify({ t: 'idea', l: 'en', m: 'hello there', ...o });

describe('parseFeedback', () => {
  it('accepts a valid message and trims it', () => {
    expect(parseFeedback(body({ m: '  hello  ' }))).toEqual({ m: 'hello', t: 'idea', l: 'en', honeypot: false });
  });
  it('rejects too short and too long, counting code points', () => {
    expect(parseFeedback(body({ m: 'hi' }))).toBeNull();
    expect(parseFeedback(body({ m: 'a'.repeat(600) }))).not.toBeNull();
    expect(parseFeedback(body({ m: 'a'.repeat(601) }))).toBeNull();
    expect(parseFeedback(body({ m: '😀'.repeat(600) }))).not.toBeNull();
    expect(parseFeedback(body({ m: '😀'.repeat(601) }))).toBeNull();
  });
  it('rejects control characters but allows newlines', () => {
    expect(parseFeedback(body({ m: 'bad\u0007text' }))).toBeNull();
    expect(parseFeedback(body({ m: 'two\nlines' }))).not.toBeNull();
  });
  it('flags a filled honeypot', () => {
    expect(parseFeedback(body({ h: 'x' }))?.honeypot).toBe(true);
    expect(parseFeedback(body({ h: '' }))?.honeypot).toBe(false);
  });
  it('rejects a bad type, language or JSON', () => {
    expect(parseFeedback(body({ t: 'spam' }))).toBeNull();
    expect(parseFeedback(body({ l: 'fr' }))).toBeNull();
    expect(parseFeedback('not json')).toBeNull();
  });
});

describe('POST /api/feedback', () => {
  const call = (text: string, put?: ReturnType<typeof vi.fn>) =>
    onRequestPost({
      request: new Request('https://x.test/api/feedback', { method: 'POST', body: text, headers: { Origin: 'https://x.test', 'Content-Type': 'application/json' } }),
      env: put ? { FEEDBACK: { put } } : {},
    });

  it('stores once with the key shape and ttl, then answers 204', async () => {
    const put = vi.fn(async () => {});
    expect((await call(body({}), put)).status).toBe(204);
    expect(put).toHaveBeenCalledOnce();
    const [key, value, options] = put.mock.calls[0] as unknown as [string, string, { expirationTtl: number }];
    expect(key).toMatch(/^f:\d{13}:[a-z0-9]{6}$/);
    expect(options).toEqual({ expirationTtl: 90 * 86_400 });
    expect(Object.keys(JSON.parse(value)).sort()).toEqual(['at', 'l', 'm', 't']);
  });
  it('refuses another origin and a non-JSON post', async () => {
    const put = vi.fn(async () => {});
    const post = (headers: Record<string, string>) =>
      onRequestPost({ request: new Request('https://x.test/api/feedback', { method: 'POST', body: body({}), headers }), env: { FEEDBACK: { put } } });
    expect((await post({ Origin: 'https://evil.test', 'Content-Type': 'application/json' })).status).toBe(403);
    expect((await post({ Origin: 'https://x.test', 'Content-Type': 'text/plain' })).status).toBe(403);
    expect((await post({ 'Content-Type': 'application/json' })).status).toBe(403);
    expect(put).not.toHaveBeenCalled();
  });
  it('answers 503 without the binding', async () => {
    expect((await call(body({}))).status).toBe(503);
  });
  it('answers 400 for junk and stores nothing', async () => {
    const put = vi.fn(async () => {});
    expect((await call('junk', put)).status).toBe(400);
    expect((await call(body({ m: 'x'.repeat(5000) }), put)).status).toBe(400);
    expect(put).not.toHaveBeenCalled();
  });
  it('answers 204 for the honeypot and stores nothing', async () => {
    const put = vi.fn(async () => {});
    expect((await call(body({ h: 'bot' }), put)).status).toBe(204);
    expect(put).not.toHaveBeenCalled();
  });
});
