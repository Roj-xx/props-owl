import { expect, test, type Page } from '@playwright/test';

// The sample meta is fixed: odds 14:07Z (10:07 PM PHT), first refresh due 16:07Z.
const FRESH = new Date('2026-12-13T15:20:00Z');

async function open(page: Page, url = '/', at = FRESH) {
  await page.clock.setFixedTime(at);
  await page.goto(url);
}
const rows = (page: Page) => page.locator('.day .row');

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

test('banner turns stale when a refresh is over four hours late', async ({ page }) => {
  await open(page, '/', new Date('2026-12-13T20:00:00Z'));
  await expect(page.locator('.banner')).not.toHaveClass(/stale/);
  await open(page, '/', new Date('2026-12-13T21:07:00Z'));
  await expect(page.locator('.banner .when-stale')).toHaveText('Outdated: last updated 8 hours ago. Check the odds at your sportsbook before you bet.');
  await expect(page.locator('.banner .when-stale')).toBeVisible();
  await expect(page.locator('.banner .when-live')).toBeHidden();
  await expect(page.locator('.banner')).toHaveClass(/stale/);
});

test('the match page argues both sides of a pick, with its odds time', async ({ page }) => {
  await open(page, '/match/1001/');
  const card = page.locator('.pick');
  await expect(card).toContainText('Mon, Dec 14, 12:30 AM');
  await expect(card).toContainText('71%');
  await expect(card).toContainText('1.38 as of Sun, Dec 13, 9:07 PM');
  await expect(card).toContainText('Wins if Boston Celtics wins the game');
  await expect(card.locator('[data-pros]')).toContainText('Boston Celtics has a rating edge of 112 points');
  // likely is not the same as profitable, and the card says so
  await expect(card.locator('[data-cons]')).toContainText('At 1.38 the payout does not cover the risk');
  await expect(card).toContainText('Pays off in the long run only at odds of 1.41 or higher');
  await expect(card.locator('.compare')).toContainText('In the odds');
});

test('a pick without odds says so instead of showing a number', async ({ page }) => {
  await open(page, '/match/3001/');
  const card = page.locator('.pick');
  await expect(card).toContainText("Enter your sportsbook's odds in the builder");
  await expect(card.locator('.odds')).not.toContainText(/\d/);
  await expect(card.locator('.compare')).toHaveCount(0);
});

test('the home page is one short list by day, the surest first', async ({ page }) => {
  await open(page);
  await expect(page.locator('.day h2')).toHaveText(['Sun, Dec 13', 'Mon, Dec 14']);
  await expect(page.locator('.day').nth(0).locator('.pct')).toHaveText(['73%']);
  const monday = page.locator('.day').nth(1);
  await expect(monday.locator('.pct')).toHaveText(['75%', '74%', '73%', '71%', '71%']);
  await expect(monday.locator('.rank')).toHaveText(['1', '2', '3', '4', '5']);

  const player = rows(page).filter({ hasText: 'Jayson Tatum' });
  await expect(player).toContainText('Over 26.5 points · Boston Celtics vs Miami Heat · 12:30 AM');
  await expect(player.getByRole('button')).toHaveCount(0); // its line is ours: check it on its own page first
  await expect(player.getByRole('link')).toHaveAttribute('href', '/prop/nba-1001-jayson-tatum-points/');
  await expect(rows(page).filter({ hasText: 'Boston Celtics win' }).getByRole('link')).toHaveAttribute('href', '/match/1001/');
  await expect(page.getByText('Player lines are our own estimates.')).toBeVisible();
});

test('the surest pick of each day shows its case without a tap', async ({ page }) => {
  await open(page);
  const cases = page.locator('.row-more:visible');
  await expect(cases).toHaveCount(2);
  await expect(cases.first()).toContainText('Wins if Team Spirit wins the match');
});

test('a day with nothing good enough says so instead of filling the list', async ({ page }) => {
  await open(page, 'http://localhost:4330/');
  await expect(rows(page)).toHaveCount(0);
  await expect(page.locator('.empty svg')).toBeVisible();
  await expect(page.locator('.empty')).toContainText('No pick clears our bar right now.');
  await expect(page.getByText('Player lines are our own estimates.')).toHaveCount(0);
  await expect(page.locator('.hero-demo')).toHaveCount(0);
});

test('add to builder confirms, counts, and survives a reload', async ({ page }) => {
  await page.goto('/');
  const badge = page.locator('[data-slip-count]');
  await expect(badge).toBeHidden();
  const card = rows(page).filter({ hasText: 'Boston Celtics win' });
  await card.getByRole('button', { name: '+ Add to builder' }).click();
  await expect(badge).toHaveText('1');
  await expect(card.getByRole('button', { name: 'Added to builder' })).toBeVisible();
  await expect(card.getByRole('button', { name: '+ Add to builder' })).toBeVisible();
  const [leg] = await page.evaluate(() => JSON.parse(localStorage.getItem('propsowl.slip.v1')!));
  expect(leg).toMatchObject({ id: 'nba-1001-winner', eventId: '1001', odds: 1.38, prob: 0.71, oddsAt: '2026-12-13T13:07:00Z' });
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
    const wide = await page.evaluate(() =>
      [...document.querySelectorAll('body *:not(.sr-only):not(.sr-only *)')]
        .filter((el) => el.scrollWidth > el.clientWidth && el.clientWidth > 0)
        .map((el) => `${el.tagName}.${el.getAttribute('class')}`),
    );
    expect(wide, url).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360);
  }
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
  expect(await paired('.day .row-link', '.row-text', '.ring')).toEqual(Array(6).fill(true));
  await page.goto('/record/');
  await page.locator('[data-result] .spread > span').first().evaluate((el) => (el.textContent = 'Nguyễn Văn Trọng-Hoàng Alexander-Antetokounmpo over 2.5 threes'));
  expect(await paired('[data-result] .spread:first-child', ':first-child', ':last-child')).toEqual(Array(6).fill(true));
});

test('the browser toolbar follows the theme', async ({ page }) => {
  await open(page);
  await expect(page.locator('meta[name="theme-color"][media*="light"]')).toHaveAttribute('content', '#EDF0F5');
  await expect(page.locator('meta[name="theme-color"][media*="dark"]')).toHaveAttribute('content', '#0B1020');
});
