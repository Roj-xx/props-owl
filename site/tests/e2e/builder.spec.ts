import { expect, test, type Page } from '@playwright/test';

const leg = (id: string, odds: number | null, prob: number | null, extra = {}) => ({ id, label: `Pick ${id}`, eventId: `e-${id}`, odds, prob, ...extra });
const THREE = [leg('a', 1.55, 0.72, { oddsAt: '2026-12-13T23:07:00Z' }), leg('b', 1.7, 0.62), leg('c', 1.65, 0.61)];

async function open(page: Page, legs: unknown[] = THREE, path = '/builder/') {
  await page.goto(path);
  await page.evaluate((l) => localStorage.setItem('propsowl.slip.v1', JSON.stringify(l)), legs);
  await page.reload();
}
const type = (page: Page, name: string) => page.getByRole('button', { name, exact: true });
const shown = (page: Page, key: string) => page.locator(`[data-out="${key}"] [aria-hidden]`);
const stored = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('propsowl.slip.v1')!));
const odds = (page: Page) => page.getByRole('textbox', { name: /^Odds/ });
const stake = (page: Page) => page.getByLabel('Stake per bet');

test('parlay and system 2/3 totals', async ({ page }) => {
  await open(page);
  await type(page, 'Parlay').click();
  await expect(type(page, 'Parlay')).toHaveAttribute('aria-pressed', 'true');
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
  await expect(shown(page, 'cost')).toHaveText('₱100.00');
  await expect(page.locator('[data-row="atleast"]')).toBeHidden();

  await type(page, 'System 2/3').click();
  await expect(type(page, 'Parlay')).toHaveAttribute('aria-pressed', 'false');
  await expect(shown(page, 'payout')).toHaveText('₱799.75');
  await expect(shown(page, 'cost')).toHaveText('₱300.00');
  await expect(shown(page, 'atleast')).toHaveText('72%');
  await expect(page.locator('[data-row="atleast"] dt')).toHaveText('Chance at least 2 win');
  await expect(page.locator('[data-announce]')).toContainText('₱799.75');
});

test('a type with the wrong number of picks says what to do', async ({ page }) => {
  await open(page);
  await type(page, 'Yankee').click();
  await expect(page.locator('[data-status]')).toHaveText('Add 1 more pick for a Yankee.');
  await expect(page.locator('[data-numbers]')).toBeHidden();

  await open(page, [...THREE, leg('d', 2, 0.5)]);
  await type(page, 'Trixie').click();
  await expect(page.locator('[data-status]')).toHaveText('A Trixie uses exactly 3 picks. Remove 1.');
});

test('same game needs one match and warns about dependency', async ({ page }) => {
  await open(page);
  await type(page, 'Same-game').click();
  await expect(page.locator('[data-status]')).toContainText('same match');
  await expect(page.locator('[data-warning]')).toBeHidden();

  await open(page, [leg('a', 2, 0.5, { eventId: 'g' }), leg('b', 3, null, { eventId: 'g' })]);
  await type(page, 'Same-game').click();
  await expect(page.locator('[data-warning]')).toContainText('depend on each other');
  await expect(shown(page, 'payout')).toHaveText('₱600.00');
  await expect(shown(page, 'allwin')).toHaveText('—'); // one chance is unknown
});

test('each leg shows its fetch time until the odds are typed over', async ({ page }) => {
  await open(page);
  const first = page.locator('[data-legs] li').first();
  await expect(first.locator('[data-asof]')).toHaveText('as of Mon, Dec 14, 7:07 AM');
  await expect(page.locator('[data-legs] li').nth(1).locator('[data-asof]')).toBeHidden();
  await odds(page).first().fill('1,8');
  await expect(first.locator('[data-asof]')).toBeHidden();
  expect((await stored(page))[0]).toMatchObject({ odds: 1.8, oddsAt: null });
});

test('clearing an odds field keeps the last valid numbers, marked out of date', async ({ page }) => {
  await open(page);
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
  await odds(page).first().fill('');
  await expect(page.locator('[data-legs] li').first().locator('[data-error]')).toHaveText('Enter odds');
  await expect(odds(page).first()).toHaveAttribute('aria-invalid', 'true');
  await expect(page.locator('[data-stale]')).toBeVisible();
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
  await expect(page.locator('main')).not.toContainText(/NaN|Infinity/);
  expect((await stored(page))[0].odds).toBe(1.55);

  await odds(page).first().fill('2');
  await expect(page.locator('[data-stale]')).toBeHidden();
  await expect(shown(page, 'payout')).toHaveText('₱561.00');
});

test('a value parseOdds rejects is never stored', async ({ page }) => {
  await open(page);
  for (const raw of ['1', '0x10', '1e9']) {
    await odds(page).first().fill(raw);
    await odds(page).first().blur();
    await expect(page.locator('[data-legs] li').first().locator('[data-error]')).toBeVisible();
    expect((await stored(page))[0].odds).toBe(1.55);
  }
});

test('a prop without odds asks for them without an error', async ({ page }) => {
  await open(page, [leg('a', null, 0.6), leg('b', 2, 0.5)]);
  await expect(page.locator('[data-status]')).toHaveText('Enter odds for every pick to see the payout.');
  await expect(page.locator('[data-error]:visible')).toHaveCount(0);
  await odds(page).first().fill('1.5');
  await expect(shown(page, 'payout')).toHaveText('₱300.00');
});

test('stake is validated', async ({ page }) => {
  await open(page);
  await stake(page).fill('1e9');
  await expect(page.locator('[data-stake-error]')).toHaveText('Max stake ₱1,000,000');
  await expect(page.locator('[data-stale]')).toBeVisible();
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
  await stake(page).fill('1,000');
  await expect(shown(page, 'payout')).toHaveText('₱4,347.75');
  await expect(page.locator('[data-stake-error]')).toBeHidden();
  await stake(page).fill('');
  await expect(page.locator('[data-stake-error]')).toHaveText('Enter a stake above 0');
});

test('leg labels are text, and long ones wrap at 320px', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.emulateMedia({ reducedMotion: 'reduce' }); // a moving card measures as 43.99997px
  await open(page, [leg('a', 2, 0.5, { label: '<img src=x onerror=alert(1)>' + 'x'.repeat(120) }), leg('b', 1000, 0.5)]);
  await expect(page.locator('[data-label]').first()).toContainText('<img src=x');
  await expect(page.locator('main img:not(.owl)')).toHaveCount(0);
  await stake(page).fill('1000000');
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
  for (const el of await page.locator('main button:visible, main input:visible').all()) {
    const box = (await el.boundingBox())!;
    expect(Math.min(box.width, box.height)).toBeGreaterThanOrEqual(44);
  }
});

test('removing picks keeps focus and ends on the empty state', async ({ page }) => {
  await open(page, THREE.slice(0, 2));
  await page.getByRole('button', { name: 'Remove Pick a' }).click();
  await expect(page.getByRole('button', { name: 'Remove Pick b' })).toBeFocused();
  await expect(page.locator('nav [data-slip-count]')).toHaveText('1');
  await page.keyboard.press('Enter');
  await expect(page.locator('[data-empty-slip]')).toBeVisible();
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused();
  await expect(page.locator('[data-slip]')).toBeHidden();
  await page.getByRole('link', { name: 'Go to Picks' }).click();
  await expect(page).toHaveURL('/');
});

test('reduced motion: numbers jump to the final value', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await open(page);
  await type(page, 'System 2/3').click();
  // No auto-retry: the value must already be there.
  expect(await shown(page, 'payout').textContent()).toBe('₱799.75');
  expect(await page.evaluate(() => document.getAnimations().length)).toBe(0);
});

test('the Taglish builder works', async ({ page }) => {
  await open(page, THREE, '/tl/builder/');
  await type(page, 'Yankee').click();
  await expect(page.locator('[data-status]')).toHaveText('Magdagdag pa ng 1 pick para sa Yankee.');
  await type(page, 'Parlay').click();
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
});

const breakStorage = (page: Page) =>
  page.evaluate(() => {
    Storage.prototype.setItem = () => {
      throw new DOMException('full', 'QuotaExceededError');
    };
  });

test('odds that could not be saved mark the payout out of date', async ({ page }) => {
  await open(page);
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
  await breakStorage(page);
  await odds(page).first().fill('2');
  await expect(page.locator('[data-stale]')).toBeVisible();
  await expect(shown(page, 'payout')).toHaveText('₱434.78');
});

test('a remove that could not be saved marks the payout out of date', async ({ page }) => {
  await open(page);
  await expect(page.locator('[data-stale]')).toBeHidden();
  await breakStorage(page);
  await page.locator('[data-remove]').first().click();
  await expect(page.locator('[data-stale]')).toBeVisible();
});

test('a tiny chance is not shown as 0%', async ({ page }) => {
  await open(page, [leg('a', 100, 0.001), leg('b', 100, 0.5)]);
  await expect(shown(page, 'allwin')).toHaveText('<1%');
});

test('the filled slip does not shift a desktop page as it loads', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  // Stale, so the banner is exercised too.
  await page.clock.setFixedTime(new Date('2026-12-14T03:00:00Z'));
  await page.addInitScript(() => {
    const w = window as unknown as { cls: number };
    w.cls = 0;
    new PerformanceObserver((list) => {
      for (const e of list.getEntries() as unknown as { value: number; hadRecentInput: boolean }[]) if (!e.hadRecentInput) w.cls += e.value;
    }).observe({ type: 'layout-shift', buffered: true });
  });
  // On localhost the script can beat the first paint; hold it back so the empty page is painted first.
  await page.route('**/*.js', async (route) => {
    await new Promise((done) => setTimeout(done, 500));
    await route.continue();
  });
  await open(page);
  await expect(page.locator('[data-legs] li')).toHaveCount(3);
  await page.waitForTimeout(500);
  expect(await page.evaluate(() => (window as unknown as { cls: number }).cls)).toBe(0);
});

test('the results come before the legs, so a long slip does not bury them', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' }); // measure where things end up, not mid-entrance
  await open(page);
  const results = (await page.locator('.results').boundingBox())!;
  const first = (await page.locator('[data-legs] li').first().boundingBox())!;
  expect(results.y + results.height).toBeLessThanOrEqual(first.y);
});

test('clear slip asks first', async ({ page }) => {
  await open(page);
  const clear = page.getByRole('button', { name: 'Clear slip' });
  page.once('dialog', (d) => d.dismiss());
  await clear.click();
  await expect(page.locator('[data-legs] li')).toHaveCount(3);
  page.once('dialog', (d) => d.accept());
  await clear.click();
  await expect(page.locator('[data-empty-slip]')).toBeVisible();
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused();
  await expect(page.locator('nav [data-slip-count]')).toBeHidden();
  expect(await stored(page)).toEqual([]);
});

test('typing odds does not move the field being typed in', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.emulateMedia({ reducedMotion: 'reduce' }); // the cards' entrance would read as movement
  await open(page, [leg('a', null, 0.6), leg('b', null, 0.5)]);
  await odds(page).first().fill('1.5');
  const field = odds(page).nth(1);
  const top = async () => (await field.boundingBox())!.y;
  await field.focus();
  const before = await top();
  for (const keys of ['1', '.5']) {
    await field.pressSequentially(keys);
    expect(Math.abs((await top()) - before), `after typing ${keys}`).toBeLessThan(1);
  }
});
