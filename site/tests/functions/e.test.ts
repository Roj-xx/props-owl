import { describe, expect, it, vi } from 'vitest';
import { onRequestPost } from '../../functions/api/e';

const valid = { n: 'prop_open', s: 'nba', b: 'parlay', l: 'en', p: '/prop/nba-1001-x/' };
const without = (key: string) => Object.fromEntries(Object.entries(valid).filter(([k]) => k !== key));

async function post(body: BodyInit) {
  const writeDataPoint = vi.fn();
  // duplex is what Node needs for a stream body.
  const request = new Request('https://propsowl.test/api/e', { method: 'POST', body, duplex: 'half' } as RequestInit);
  const response = await onRequestPost({ request, env: { EVENTS: { writeDataPoint } } });
  return { status: response.status, text: await response.text(), writeDataPoint };
}

describe('POST /api/e', () => {
  it('stores exactly the five fields and answers 204', async () => {
    const { status, writeDataPoint } = await post(JSON.stringify({ ...valid, ip: '1.2.3.4', note: 'free text' }));
    expect(status).toBe(204);
    expect(writeDataPoint.mock.calls).toEqual([
      [{ blobs: ['prop_open', 'nba', 'parlay', 'en', '/prop/nba-1001-x/'], doubles: [1], indexes: ['prop_open'] }],
    ]);
  });

  it('stores empty strings for a missing sport and bet type', async () => {
    const { status, writeDataPoint } = await post(JSON.stringify({ n: 'lang_toggle', l: 'tl', p: '/' }));
    expect(status).toBe(204);
    expect(writeDataPoint.mock.calls[0]![0].blobs).toEqual(['lang_toggle', '', '', 'tl', '/']);
  });

  it('accepts a body of exactly 1024 bytes', async () => {
    const body = JSON.stringify(valid).padEnd(1024, ' ');
    expect((await post(body)).status).toBe(204);
  });

  it.each([
    ['unknown event', { ...valid, n: 'page_view' }],
    ['prototype key as event', { ...valid, n: 'toString' }],
    ['array as event', { ...valid, n: ['prop_open'] }],
    ['unknown sport', { ...valid, s: 'tennis' }],
    ['null sport', { ...valid, s: null }],
    ['unknown bet type', { ...valid, b: '__proto__' }],
    ['unknown language', { ...valid, l: 'de' }],
    ['missing language', without('l')],
    ['missing path', without('p')],
    ['path with query', { ...valid, p: '/prop/x?q=1' }],
    ['uppercase path', { ...valid, p: '/Prop/x' }],
    ['relative path', { ...valid, p: 'prop/x' }],
    ['path over 81 characters', { ...valid, p: `/${'a'.repeat(81)}` }],
    ['array as path', { ...valid, p: ['/prop'] }],
    ['array body', [valid]],
    ['null body', null],
    ['string body', 'prop_open'],
  ])('rejects %s with 400 and writes nothing', async (_name, body) => {
    const { status, text, writeDataPoint } = await post(JSON.stringify(body));
    expect(status).toBe(400);
    expect(text).toBe('');
    expect(writeDataPoint).not.toHaveBeenCalled();
  });

  it.each([
    ['non-JSON', 'n=prop_open'],
    ['empty body', ''],
    ['oversize body', JSON.stringify(valid).padEnd(1025, ' ')],
    ['over 1024 bytes but not characters', JSON.stringify({ ...valid, x: 'é'.repeat(500) })],
    ['invalid UTF-8', new Uint8Array([...new TextEncoder().encode(JSON.stringify({ ...valid, x: '' }).slice(0, -2)), 0xff, 0x22, 0x7d])],
  ])('rejects %s with 400 and writes nothing', async (_name, body) => {
    const { status, writeDataPoint } = await post(body);
    expect(status).toBe(400);
    expect(writeDataPoint).not.toHaveBeenCalled();
  });

  it('stops reading an endless body', async () => {
    let cancelled = false;
    const body = new ReadableStream<Uint8Array>({
      pull: (c) => c.enqueue(new Uint8Array(600)),
      cancel: () => void (cancelled = true),
    });
    expect((await post(body)).status).toBe(400);
    expect(cancelled).toBe(true);
  });
});
