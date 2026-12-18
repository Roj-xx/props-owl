// Counted while reading: a declared length can lie, and request.text() would buffer any size.
export async function readBody(request: Request, maxBytes: number): Promise<string> {
  const reader = request.body!.getReader();
  const bytes = new Uint8Array(maxBytes);
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    if (size + value.length > maxBytes) {
      await reader.cancel();
      throw new RangeError('body too large');
    }
    bytes.set(value, size);
    size += value.length;
  }
  return new TextDecoder('utf-8', { fatal: true }).decode(bytes.subarray(0, size));
}
