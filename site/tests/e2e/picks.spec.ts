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

test('the match page argues both sides of a pick, with its odds time', async ({ page }) => {
  await open(page, '/match/1001/');
  const card = page.locator('.pick');
  await expect(card).toContainText('Mon, Dec 14, 12:30 AM');
  await expect(card).toContainText('71%');
  await expect(card).toContainText('1.55 as of Sun, Dec 13, 9:07 PM');
  await expect(card).toContainText('Good value');
  await expect(card).toContainText('Wins if Boston Celtics wins the game');
  await expect(card.locator('[data-pros]')).toContainText('Boston Celtics has a rating edge of 112 points');
  expect(await card.locator('[data-cons] li').count()).toBeGreaterThan(0);
  await expect(card.locator('.compare')).toContainText('In the odds');
});

test('a pick without odds says so instead of showing a number', async ({ page }) => {
  await open(page, '/match/3001/');
  const card = page.locator('.pick');
  await expect(card).toContainText("Enter your sportsbook's odds in the builder");
  await expect(card.locator('.odds')).not.toContainText(/\d/);
  await expect(card.locator('.compare')).toHaveCount(0);
});

test('chips filter by sport and the switch shows every prop, ranked', async ({ page }) => {
  await open(page);
  await expect(cards(page)).toHaveCount(5);
  await page.getByRole('button', { name: 'Dota 2' }).click();
  await expect(cards(page)).toHaveCount(1);
  await expect(page.locator('[data-view=picks]').getByText('Miami Heat').first()).toBeHidden();
  await expect(page.getByRole('button', { name: 'Dota 2' })).toHaveAttribute('aria-pressed', 'true');

  await page.getByRole('button', { name: 'All', exact: true }).click();
  await page.getByRole('button', { name: 'Players' }).click();
  await expect(cards(page)).toHaveCount(0);
  const rows = page.locator('.prop-row:visible');
  await expect(rows).toHaveCount(10);
  await expect(rows.first()).toContainText('Jayson Tatum');
  await expect(rows.first()).toContainText('hit 6 of last 10');
  await expect(rows.first()).toHaveAttribute('href', '/prop/nba-1001-jayson-tatum-points/');

  await page.getByRole('button', { name: 'MLBB' }).click();
  await expect(page.locator('.empty:visible')).toContainText('No player props for this sport right now.');
});

test('the top row is numbered one and shows its case, whatever the filter', async ({ page }) => {
  await open(page);
  const top = page.locator('.row.featured:visible');
  await expect(top).toHaveCount(1);
  await expect(top.locator('.rank')).toHaveText('1');
  await expect(top.locator('.row-more')).toContainText('Wins if');
  await page.getByRole('button', { name: 'Dota 2' }).click();
  await expect(top).toContainText('Team Spirit');
  await expect(top.locator('.rank')).toHaveText('1');
});

test('sort and filter change the order and can empty the list', async ({ page }) => {
  await open(page);
  const chances = () => cards(page).locator('.pct').allInnerTexts().then((all) => all.map((x) => parseInt(x)));
  await page.getByRole('button', { name: 'Sort and filter' }).click();
  const sheet = page.getByRole('dialog');
  await sheet.getByRole('radio', { name: 'Highest chance' }).check();
  await sheet.getByRole('button', { name: 'Done' }).click();
  await expect(sheet).toBeHidden();
  expect(await chances()).toEqual([71, 58, 58, 52, 31]);

  await page.getByRole('button', { name: 'Sort and filter' }).click();
  await sheet.getByRole('radio', { name: 'Medium or higher' }).check();
  await sheet.getByRole('button', { name: 'Done' }).click();
  await expect(cards(page)).toHaveCount(4);
  await page.getByRole('button', { name: 'MLBB' }).click();
  await expect(cards(page)).toHaveCount(0);
  await expect(page.locator('.empty:visible')).toContainText('Nothing matches these filters.');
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
        // .best-grid is the one deliberate sideways scroller (the phone strip)
        [...document.querySelectorAll('body *:not(.sr-only):not(.sr-only *):not(.best-grid)')]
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

test('the dial and the result stay beside a long label', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 740 });
  const paired = (row: string, first: string, last: string) =>
    page.locator(row).evaluateAll(
      (rows, [first, last]) =>
        rows.map((el) => {
          const a = el.querySelector(first!)!.getBoundingClientRect();
          const b = el.querySelector(last!)!.getBoundingClientRect();
          return b.left >= a.right && b.top < a.bottom;
        }),
      [first, last],
    );
  await open(page);
  await expect(cards(page)).toHaveCount(5);
  expect(await paired('.pick:visible .row-link', '.row-text', '.ring')).toEqual([true, true, true, true, true]);
  await page.goto('/record/');
  await page.locator('[data-result] .spread > span').first().evaluate((el) => (el.textContent = 'Nguyễn Văn Trọng-Hoàng Alexander-Antetokounmpo over 2.5 threes'));
  expect(await paired('[data-result] .spread:first-child', ':first-child', ':last-child')).toEqual([true, true, true, true]);
});

test('the browser toolbar follows the theme', async ({ page }) => {
  await open(page);
  await expect(page.locator('meta[name="theme-color"][media*="light"]')).toHaveAttribute('content', '#EDF0F5');
  await expect(page.locator('meta[name="theme-color"][media*="dark"]')).toHaveAttribute('content', '#0B1020');
});
