import { expect, test } from '@playwright/test';

test('every event is sent from a real interaction', async ({ page }) => {
  // sessionStorage survives the navigations; preview has no /api/e to receive them.
  await page.addInitScript(() => {
    navigator.sendBeacon = (_url, body) => {
      const all = JSON.parse(sessionStorage.getItem('beacons') ?? '[]');
      sessionStorage.setItem('beacons', JSON.stringify([...all, JSON.parse(body as string)]));
      return true;
    };
  });
  const events = () => page.evaluate(() => JSON.parse(sessionStorage.getItem('beacons') ?? '[]') as { n: string; s?: string; b?: string; l: string; p: string }[]);
  const last = async () => (await events()).at(-1);

  await page.goto('/match/1001/');
  await expect.poll(last).toEqual({ n: 'pick_view', s: 'nba', l: 'en', p: '/match/1001/' });

  await page.goto('/prop/nba-1001-jayson-tatum-points/');
  await expect.poll(last).toMatchObject({ n: 'prop_open', s: 'nba' });
  const line = page.getByRole('textbox');
  await line.fill('27.5');
  await line.blur();
  await expect.poll(last).toMatchObject({ n: 'line_edit', s: 'nba' });
  await page.locator('[data-add]').click();
  await expect.poll(last).toMatchObject({ n: 'add_to_builder', s: 'nba' });

  await page.goto('/builder/');
  await page.getByRole('button', { name: 'Parlay', exact: true }).click();
  await expect.poll(last).toMatchObject({ n: 'bet_type', b: 'parlay' });

  await page.goto('/guides/parlay/');
  await expect.poll(last).toMatchObject({ n: 'guide_read' });
  await page.locator('[data-donate]:not(.banner-why):visible').first().click();
  await expect.poll(last).toMatchObject({ n: 'donate_click' });
  await page.locator('#donate button').click();
  await page.locator('a[data-set-lang]').click();
  await expect(page).toHaveURL(/\/tl\/guides\/parlay\/$/);
  await expect.poll(async () => (await events()).map((e) => e.n)).toContain('lang_toggle');

  expect(new Set((await events()).map((e) => e.n)).size).toBe(8);
});

test('the banner Why? opens the dialog without counting a donate click', async ({ page }) => {
  const sent: string[] = [];
  await page.route('**/api/e', (route) => {
    sent.push(route.request().postData() ?? '');
    return route.fulfill({ status: 204 });
  });
  await page.goto('/');
  await page.getByRole('button', { name: 'Why is the data not live?' }).click();
  await expect(page.locator('#donate')).toBeVisible();
  await page.waitForTimeout(300);
  expect(sent.join()).not.toContain('donate_click');
});
