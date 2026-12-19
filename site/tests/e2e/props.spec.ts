import { expect, test, type Page } from '@playwright/test';

// Sample prop: normal mean 30.1, sd 6.4, line 26.5.
const TATUM = '/prop/nba-1001-jayson-tatum-points/';
const chance = (page: Page) => page.locator('[data-chance]');
const input = (page: Page) => page.getByLabel("Your sportsbook's line");

test('prop page shows the model chance, hit count and reasons', async ({ page }) => {
  await page.goto(TATUM);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Jayson Tatum');
  await expect(input(page)).toHaveValue('26.5');
  await expect(chance(page)).toHaveText('71%');
  await expect(page.locator('[data-hits]')).toHaveText('Hit 6 of last 10 (over)');
  await expect(page.locator('.reasons li')).toHaveCount(3);
  await expect(page.locator('table tbody tr')).toHaveCount(10);
  await expect(page.locator('.bar')).toHaveCount(10);
  await expect(page.locator('.bar.over')).toHaveCount(6);
});

test('editing the line updates chance, hits, bars, line and the leg', async ({ page }) => {
  await page.goto(TATUM);
  const line = page.locator('.line-layer');
  const before = await line.getAttribute('style');
  await expect(page.locator('[data-break-even]')).toContainText('odds of 1.42 or higher');
  await page.getByRole('button', { name: '+ Add to builder' }).click();
  await input(page).fill('30,5');
  await expect(chance(page)).toHaveText('47%');
  await expect(page.locator('[data-break-even]')).toContainText('odds of 2.15 or higher');
  await expect(page.locator('[data-hits]')).toHaveText('Hit 3 of last 10 (over)');
  await expect(page.locator('.bar.over')).toHaveCount(3);
  expect(await line.getAttribute('style')).not.toBe(before);

  await page.getByRole('button', { name: /Add to builder|Added/ }).click();
  const legs = await page.evaluate(() => JSON.parse(localStorage.getItem('propsowl.slip.v1')!));
  expect(legs).toHaveLength(1);
  expect(legs[0]).toMatchObject({ id: 'nba-1001-jayson-tatum-points', eventId: '1001', odds: null });
  expect(legs[0].label).toContain('O 30.5');
  expect(legs[0].prob).toBeCloseTo(0.465, 2);
});

test('an invalid line shows an error and blanks the numbers', async ({ page }) => {
  await page.goto(TATUM);
  await input(page).fill('30,5');
  for (const bad of ['-1', 'abc', '1000000000']) {
    await input(page).fill(bad);
    await expect(page.getByText('Enter a line above 0')).toBeVisible();
    await expect(input(page)).toHaveAttribute('aria-invalid', 'true');
    await expect(chance(page)).toHaveText('—');
    await expect(page.locator('[data-hits]')).toHaveText('—');
    expect(await page.locator('body').innerText()).not.toContain('NaN');
  }
  // Half-typed decimals are not errors until the field is left.
  await input(page).fill('0.');
  await expect(page.getByText('Enter a line above 0')).toBeHidden();
  await input(page).blur();
  await expect(page.getByText('Enter a line above 0')).toBeVisible();
  await input(page).fill('25.5');
  await expect(page.getByText('Enter a line above 0')).toBeHidden();
  await expect(chance(page)).not.toHaveText('—');
});

test('a line far off the chart stays inside it', async ({ page }) => {
  await page.goto(TATUM);
  await input(page).fill('900');
  await expect(page.locator('.line-layer')).toHaveAttribute('style', 'transform: translateY(-100%);');
});

test('bars grow and the line glides, unless motion is reduced', async ({ page }) => {
  await page.goto(TATUM);
  await expect(page.locator('.bar').first()).toHaveCSS('animation-name', 'bar-grow');
  await expect(page.locator('.line-layer')).toHaveCSS('transition-property', 'transform');
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.reload();
  await expect(page.locator('.bar').first()).toHaveCSS('animation-name', 'none');
  await expect(page.locator('.line-layer')).toHaveCSS('transition-duration', '0s');
});

test('match page lists the match pick and the player pick', async ({ page }) => {
  await page.goto('/match/1001/');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Boston Celtics vs Miami Heat');
  await expect(page.locator('.pick')).toHaveCount(1);
  const row = page.locator('.prop-row');
  await expect(row).toHaveText(/Jayson Tatum.*71%/s);
  await row.click();
  await expect(page).toHaveURL(TATUM);
});

test('a match with no player pick has no empty player section', async ({ page }) => {
  await page.goto('/match/3001/');
  await expect(page.locator('.pick')).toHaveCount(1);
  await expect(page.getByRole('heading', { name: 'Player pick' })).toHaveCount(0);
});

test('both pages exist in Taglish and fit a narrow screen', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const long = '/prop/nba-1002-nguyen-van-trong-hoang-alexander-antetokounmpo-threes/';
  for (const url of ['/match/1002/', long, `/tl/match/1001/`, `/tl${TATUM}`]) {
    expect((await page.goto(url))?.status(), url).toBe(200);
    await expect(page.locator('.banner'), url).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth), url).toBeLessThanOrEqual(320);
    for (const el of await page.locator('a:visible, button:visible, input:visible').all()) {
      const box = (await el.boundingBox())!;
      expect(Math.min(box.width, box.height), url).toBeGreaterThanOrEqual(44);
    }
  }
  await expect(page.getByLabel('Line ng sportsbook mo')).toBeVisible();
});
