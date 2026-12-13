import { expect, test } from '@playwright/test';

test('an old link shows the 404 page in both languages', async ({ page }) => {
  const response = await page.goto('/match/long-gone');
  expect(response!.status()).toBe(404);
  await expect(page.getByRole('heading', { name: 'Page not found' })).toBeVisible();
  await expect(page.getByText('Tapos na ang game')).toBeVisible();
});

test('every icon the page and the manifest name is there', async ({ page, request }) => {
  await page.goto('/');
  const linked = await page.locator('link[rel="icon"], link[rel="apple-touch-icon"], link[rel="manifest"]').evaluateAll((links) => links.map((l) => l.getAttribute('href')!));
  expect(linked).toHaveLength(3);
  const manifest = await (await request.get('/site.webmanifest')).json();
  for (const url of [...linked, ...manifest.icons.map((i: { src: string }) => i.src), '/og.png']) {
    expect((await request.get(url)).ok(), url).toBe(true);
  }
});
