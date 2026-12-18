import { expect, test } from '@playwright/test';

const SLUGS = ['start-here', 'single', 'parlay', 'system', 'same-game', 'how-picks-work', 'how-accurate-are-we', 'how-data-refreshes', 'bet-responsibly', 'privacy'];

test('all ten guides exist in both languages and are linked from the index', async ({ page }) => {
  for (const base of ['', '/tl']) {
    await page.goto(`${base}/guides/`);
    const hrefs = await page.locator('main a').evaluateAll((links) => links.map((a) => a.getAttribute('href')));
    expect(hrefs).toEqual(SLUGS.map((s) => `${base}/guides/${s}/`));
    for (const slug of SLUGS) {
      const res = await page.goto(`${base}/guides/${slug}/`);
      expect(res?.status(), `${base}/${slug}`).toBe(200);
      await expect(page.locator('main h1')).toHaveCount(1);
      await expect(page.locator('nav a[aria-current="page"]')).toHaveAttribute('href', `${base}/guides/`);
    }
  }
});

test('the refresh guide lists the PHT slots', async ({ page }) => {
  for (const base of ['', '/tl']) {
    await page.goto(`${base}/guides/how-data-refreshes/`);
    for (const slot of ['9:07 PM', '12:07 AM', '7:07 AM', '8:07 AM', '4:07 PM', '10:07 PM', '5:07 AM']) {
      await expect(page.locator('main')).toContainText(slot);
    }
  }
});

test('bet responsibly shows the configured helpline', async ({ page }) => {
  for (const base of ['', '/tl']) {
    await page.goto(`${base}/guides/bet-responsibly/`);
    await expect(page.locator('main a[href^="tel:"]')).toHaveText('0000-TEST');
  }
});

test('record shows the summary, and voids and pending are listed', async ({ page }) => {
  await page.goto('/record/');
  const summary = page.locator('[data-summary]');
  await expect(summary).toContainText('50%');
  await expect(summary).toContainText('1 won · 1 lost · 1 void');
  const profit = summary.locator('[data-profit]');
  await expect(profit).toHaveText('-₱45.00');
  await expect(profit).toHaveClass(/lost/);

  const rows = page.locator('[data-result]:visible');
  await expect(rows).toHaveCount(4);
  await expect(rows.first()).toContainText('Miami Heat'); // newest first
  await expect(rows.first()).toContainText('Pending');
  await expect(rows.filter({ hasText: 'Luka Doncic' })).toContainText('Void');
  await expect(rows.filter({ hasText: 'Luka Doncic' })).toContainText('₱0.00');
  await expect(rows.filter({ hasText: 'Luka Doncic' })).not.toContainText('+₱0.00');
  await expect(rows.filter({ hasText: 'New York Knicks' })).toContainText('+₱55.00');
});

test('record chips hide other sports', async ({ page }) => {
  await page.goto('/record/');
  const rows = page.locator('[data-result]:visible');
  await page.getByRole('button', { name: 'Football' }).click();
  await expect(rows).toHaveCount(1);
  await expect(rows).toContainText('Liverpool');
  await expect(page.getByRole('button', { name: 'Football' })).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', { name: 'Dota 2' }).click();
  await expect(rows).toHaveCount(0);
  await expect(page.getByText('No picks for this sport yet.')).toBeVisible();
  await page.getByRole('button', { name: 'All', exact: true }).click();
  await expect(rows).toHaveCount(4);
});

test('guides and record fit 320px with 44px targets', async ({ page }) => {
  test.setTimeout(90_000); // it visits every guide twice, and each new guide adds to it
  await page.setViewportSize({ width: 320, height: 640 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const routes = ['/record/', '/guides/', ...SLUGS.map((s) => `/guides/${s}/`)];
  for (const route of [...routes, ...routes.map((r) => `/tl${r}`)]) {
    await page.goto(route);
    for (const el of await page.locator('a:visible, button:visible').all()) {
      const box = (await el.boundingBox())!;
      expect(Math.min(box.width, box.height), `${route} ${await el.innerText()}`).toBeGreaterThanOrEqual(44);
    }
    expect(await page.evaluate(() => document.documentElement.scrollWidth), route).toBeLessThanOrEqual(320);
  }
});

test('guide sections open on tap, and the parlay box multiplies the legs', async ({ page }) => {
  await page.goto('/guides/parlay/');
  const section = page.locator('article details.section').first();
  await expect(section).not.toHaveAttribute('open');
  await section.locator('summary').click();
  await expect(section).toHaveAttribute('open');
  const demo = page.locator('parlay-demo');
  await expect(demo.locator('[data-all]')).toHaveText('34%'); // 0.70^3, the guide's own example
  await demo.locator('[data-legs]').fill('5');
  await expect(demo.locator('[data-all]')).toHaveText('17%');
});

test('safety and privacy guides are never folded away', async ({ page }) => {
  for (const slug of ['bet-responsibly', 'privacy']) {
    await page.goto(`/guides/${slug}/`);
    await expect(page.locator('article details.section')).toHaveCount(0);
  }
});
