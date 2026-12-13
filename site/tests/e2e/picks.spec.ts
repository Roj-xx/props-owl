import { expect, test, type Page } from '@playwright/test';

// The sample meta is fixed: odds 14:07Z (10:07 PM PHT), first refresh due 16:07Z.
const FRESH = new Date('2026-12-13T15:20:00Z');

async function open(page: Page, url = '/', at = FRESH) {
  await page.clock.setFixedTime(at);
  await page.goto(url);
}
const cards = (page: Page) => page.locator('.pick:visible');

test('banner says the data is not live, on every page and in both languages', async ({ page }) => {
  await page.clock.setFixedTime(FRESH);
  for (const url of ['/', '/builder/', '/record/']) {
    await page.goto(url);
    await expect(page.locator('.banner .when-live'), url).toContainText('Not live. Odds updated 10:07 PM PHT · Stats updated 11:07 PM PHT · Next update 12:07 AM PHT.');
    await expect(page.locator('.banner .when-stale'), url).toBeHidden();
  }
  await page.goto('/tl/');
  await expect(page.locator('.banner .when-live')).toContainText('Hindi live.');
});

test('banner turns stale when a refresh is over an hour late', async ({ page }) => {
  await open(page, '/', new Date('2026-12-13T18:07:00Z'));
  await expect(page.locator('.banner .when-stale')).toHaveText('Outdated: last updated 3 hours ago. Check the odds at your sportsbook before you bet.');
  await expect(page.locator('.banner .when-stale')).toBeVisible();
  await expect(page.locator('.banner .when-live')).toBeHidden();
  await expect(page.locator('.banner')).toHaveClass(/stale/);
});

test('a card shows the pick, its odds time and its reasons', async ({ page }) => {
  await open(page);
  const card = cards(page).filter({ hasText: 'Miami Heat' });
  await expect(card).toContainText('Mon, Dec 14, 12:30 AM');
  await expect(card).toContainText('71%');
  await expect(card).toContainText('1.55 as of Sun, Dec 13, 9:07 PM');
  await expect(card).toContainText('Good value');
  await expect(card).toContainText('Boston Celtics has a rating edge of 112 points');
  await expect(card.locator('li')).toHaveCount(3);
});

test('MLBB card has no odds number', async ({ page }) => {
  await open(page);
  const card = cards(page).filter({ hasText: 'MPL Philippines' });
  await expect(card).toContainText("Enter your sportsbook's odds in the builder");
  await expect(card.locator('.odds')).not.toContainText(/\d/);
});

test('chips filter by sport and the switch shows props of the day', async ({ page }) => {
  await open(page);
  await expect(cards(page)).toHaveCount(5);
  await page.getByRole('button', { name: 'Dota 2' }).click();
  await expect(cards(page)).toHaveCount(1);
  await expect(page.getByText('Miami Heat').first()).toBeHidden();
  await expect(page.getByRole('button', { name: 'Dota 2' })).toHaveAttribute('aria-pressed', 'true');

  await page.getByRole('button', { name: 'All', exact: true }).click();
  await page.getByRole('button', { name: 'Player props' }).click();
  await expect(cards(page)).toHaveCount(0);
  const rows = page.locator('.prop-row:visible');
  await expect(rows).toHaveCount(8);
  await expect(rows.first()).toContainText('Jayson Tatum');
  await expect(rows.first()).toContainText('hit 6 of last 10');
  await expect(rows.first()).toHaveAttribute('href', '/prop/nba-1001-jayson-tatum-points/');

  await page.getByRole('button', { name: 'Dota 2' }).click();
  await expect(page.locator('.empty:visible')).toContainText('No player props for this sport right now.');
});

test('a revealed card does not replay its entrance', async ({ page }) => {
  await open(page);
  await page.getByRole('button', { name: 'NBA', exact: true }).click();
  await page.getByRole('button', { name: 'All', exact: true }).click();
  await expect(cards(page).first()).toHaveCSS('animation-name', 'none');
});

test('add to builder confirms, counts, and survives a reload', async ({ page }) => {
  await page.goto('/');
  const badge = page.locator('[data-slip-count]');
  await expect(badge).toBeHidden();
  const card = cards(page).filter({ hasText: 'Miami Heat' });
  await card.getByRole('button', { name: '+ Add to builder' }).click();
  await expect(badge).toHaveText('1');
  await expect(card.getByRole('button', { name: 'Added to builder' })).toBeVisible();
  await expect(card.getByRole('button', { name: '+ Add to builder' })).toBeVisible();
  const [leg] = await page.evaluate(() => JSON.parse(localStorage.getItem('propsowl.slip.v1')!));
  expect(leg).toMatchObject({ id: 'nba-1001-winner', eventId: '1001', odds: 1.55, prob: 0.71, oddsAt: '2026-12-13T13:07:00Z' });
  await page.reload();
  await expect(badge).toHaveText('1');
});

test('the owl blinks only when the data is new', async ({ page }) => {
  await open(page);
  await expect(page.locator('.site-header .owl')).toHaveAttribute('data-state', 'blink');
  await open(page, '/', new Date('2026-12-13T16:00:00Z'));
  await expect(page.locator('.site-header .owl')).toHaveAttribute('data-state', 'idle');
});

test('long names do not overflow', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 740 });
  for (const url of ['/', '/tl/']) {
    await open(page, url);
    for (const view of ['picks', 'props']) {
      await page.locator(`[data-view-button="${view}"]`).click();
      const wide = await page.evaluate(() =>
        [...document.querySelectorAll('body *:not(.sr-only):not(.sr-only *)')]
          .filter((el) => el.scrollWidth > el.clientWidth && el.clientWidth > 0)
          .map((el) => `${el.tagName}.${el.getAttribute('class')}`),
      );
      expect(wide, `${url} ${view}`).toEqual([]);
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360);
    }
  }
});

test('a sport with no picks shows the owl and the next game time', async ({ page }) => {
  await open(page, 'http://localhost:4330/');
  await page.getByRole('button', { name: 'Football' }).click();
  await expect(cards(page)).toHaveCount(0);
  await expect(page.locator('.empty:visible svg')).toBeVisible();
  await expect(page.locator('.empty:visible')).toContainText('No games today. Next game Mon, Dec 14, 12:30 AM.');
});

test('the % and the result stay on the line of a long label', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 740 });
  const paired = (row: string) =>
    page.locator(row).evaluateAll((rows) =>
      rows.map((el) => {
        const a = el.firstElementChild!.getBoundingClientRect();
        const b = el.lastElementChild!.getBoundingClientRect();
        return b.left >= a.right && b.top < a.bottom;
      }),
    );
  await open(page);
  await expect(cards(page)).toHaveCount(5);
  expect(await paired('.pick div.spread:has(.selection)')).toEqual([true, true, true, true, true]);
  await page.goto('/record/');
  await page.locator('[data-result] .spread > span').first().evaluate((el) => (el.textContent = 'Nguyễn Văn Trọng-Hoàng Alexander-Antetokounmpo over 2.5 threes'));
  expect(await paired('[data-result] .spread:first-child')).toEqual([true, true, true, true]);
});

test('the browser toolbar follows the theme', async ({ page }) => {
  await open(page);
  await expect(page.locator('meta[name="theme-color"][media*="light"]')).toHaveAttribute('content', '#FAF7F0');
  await expect(page.locator('meta[name="theme-color"][media*="dark"]')).toHaveAttribute('content', '#0E1626');
});
