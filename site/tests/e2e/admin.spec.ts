import { readFileSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';

const HOSTILE = '<img src=x onerror="window.pwned=1">';

function stats(range: '30d' | '90d') {
  const days = range === '90d' ? 90 : 30;
  return {
    range,
    visitors_daily: Array.from({ length: days }, (_, i) => ({
      date: new Date(Date.UTC(2026, 11, 13) - (days - 1 - i) * 86_400_000).toISOString().slice(0, 10),
      visitors: i,
      pageviews: i * 3,
    })),
    totals: { visitors: range === '90d' ? 4005 : 1234, pageviews: 5678 },
    share_ph: 0.824,
    share_mobile: 0.905,
    top_pages: [{ path: '/builder/', views: 321 }],
    top_referrers: [{ host: HOSTILE, visits: 7 }],
    events: { pick_view: 1, prop_open: 2, line_edit: 3, add_to_builder: 44, bet_type: 12, guide_read: 4, lang_toggle: 5, donate_click: 9 },
    top_bet_type: 'system_2_3',
    top_sports: [{ sport: 'dota2', count: 31 }, { sport: 'nba', count: 8 }],
  };
}

const MESSAGES = [
  { id: 'fb:2', m: '<img src=x onerror=alert(1)>\nsecond line', t: 'idea', l: 'en', at: '2026-12-13T02:00:00.000Z' },
  { id: 'fb:1/a b', m: 'Chart is broken', t: 'problem', l: 'tl', at: '2026-12-12T02:00:00.000Z' },
];

// Registered first in `mock`; a later page.route (per-test) wins over it.
const mockFeedback = (page: Page, items: unknown[] = []) =>
  page.route('**/admin/api/feedback*', (route) => route.fulfill({ json: { items } }));

const mock = async (page: Page) => {
  await mockFeedback(page);
  await page.route('**/admin/api/stats*', (route) =>
    route.fulfill({ json: stats(new URL(route.request().url()).searchParams.get('range') === '90d' ? '90d' : '30d') }),
  );
};

test('tiles, lists, builder use and data health show', async ({ page }) => {
  await mock(page);
  await page.goto('/admin/');
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
  await expect(page.locator('[data-tile="pageviews"]')).toHaveText('5,678');
  await expect(page.locator('[data-tile="ph"]')).toHaveText('82%');
  await expect(page.locator('[data-tile="mobile"]')).toHaveText('91%');
  await expect(page.locator('.plot .col')).toHaveCount(30);
  await expect(page.locator('[data-list="pages"]')).toContainText('/builder/');
  await expect(page.locator('[data-event="add_to_builder"]')).toHaveText('44');
  await expect(page.locator('[data-event="donate_click"]')).toHaveText('9');
  await expect(page.locator('[data-event="prop_open"]')).toHaveText('2');
  await expect(page.locator('[data-list="sports"] li')).toHaveText(['Dota 231', 'NBA8']);
  await expect(page.locator('[data-top-bet]')).toHaveText('System 2/3');
  await expect(page.locator('[data-health]')).toContainText('412');
  await expect(page.locator('[data-health] tbody tr')).toHaveCount(4);
  // Referrer hosts come from visitors: shown as text, never parsed as markup.
  await expect(page.locator('[data-list="referrers"]')).toContainText(HOSTILE);
  await expect(page.locator('main img')).toHaveCount(0);
  await expect(page.getByRole('alert')).toBeHidden();
  expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
});

test('the toggle loads 90 days', async ({ page }) => {
  await mock(page);
  await page.goto('/admin/');
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
  await page.getByRole('button', { name: '90 days' }).click();
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('4,005');
  await expect(page.locator('.plot .col')).toHaveCount(90);
  await expect(page.getByRole('button', { name: '90 days' })).toHaveAttribute('aria-pressed', 'true');
});

test('CSV export holds the daily series', async ({ page }) => {
  await mock(page);
  await page.goto('/admin/');
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
  const [download] = await Promise.all([page.waitForEvent('download'), page.getByRole('button', { name: 'Export CSV' }).click()]);
  expect(download.suggestedFilename()).toBe('propsowl-30d.csv');
  const lines = readFileSync(await download.path(), 'utf8').trim().split('\n');
  expect(lines[0]).toBe('date,visitors,pageviews');
  expect(lines).toHaveLength(31);
  expect(lines.at(-1)).toBe('2026-12-13,29,87');
});

test('the printed summary is one A4 page', async ({ page }) => {
  await mock(page);
  await page.emulateMedia({ colorScheme: 'dark' });
  await page.goto('/admin/');
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
  await page.emulateMedia({ media: 'print', colorScheme: 'dark' });
  await expect(page.locator('body')).toHaveCSS('background-color', 'rgb(255, 255, 255)');
  const pdf = (await page.pdf({ format: 'A4' })).toString('latin1');
  expect(pdf.match(/\/Type\s*\/Page[^s]/g)).toHaveLength(1);
});

test('suggestions render as text, newest first', async ({ page }) => {
  await mock(page);
  await mockFeedback(page, MESSAGES);
  await page.goto('/admin/');
  const rows = page.locator('[data-fb-list] > li');
  await expect(rows).toHaveCount(2);
  await expect(page.locator('[data-fb-count]')).toHaveText('2 messages');
  await expect(rows.first()).toContainText('<img src=x onerror=alert(1)>');
  await expect(rows.first()).toContainText('Idea · English');
  await expect(rows.nth(1)).toContainText('Problem · Taglish');
  await expect(page.locator('main img')).toHaveCount(0);
  await page.getByRole('button', { name: 'Problems' }).click();
  await expect(rows).toHaveCount(1);
});

test('deleting a suggestion sends the encoded id and removes the row', async ({ page }) => {
  await mock(page);
  await mockFeedback(page, MESSAGES);
  let deleted = '';
  await page.route('**/admin/api/feedback?id=*', (route) => {
    if (route.request().method() !== 'DELETE') return route.fallback();
    deleted = new URL(route.request().url()).search;
    return route.fulfill({ status: 204 });
  });
  page.on('dialog', (dialog) => dialog.accept());
  await page.goto('/admin/');
  await expect(page.locator('[data-fb-list] > li')).toHaveCount(2);
  await page.locator('[data-fb-list] > li').nth(1).getByRole('button', { name: 'Delete' }).click();
  await expect(page.locator('[data-fb-list] > li')).toHaveCount(1);
  expect(deleted).toBe('?id=fb%3A1%2Fa%20b');
  await expect(page.locator('[data-fb-count]')).toHaveText('1 message');
});

test('suggestions say when the inbox is not set up', async ({ page }) => {
  await mock(page);
  await page.route('**/admin/api/feedback*', (route) => route.fulfill({ status: 503, json: { error: 'not_configured' } }));
  await page.goto('/admin/');
  await expect(page.locator('[data-fb-hint]')).toHaveText('Suggestions are not set up yet. Follow section G in docs/ops.md.');
  await expect(page.getByRole('alert')).toBeHidden();
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
});

test('an empty inbox says so', async ({ page }) => {
  await mock(page);
  await page.goto('/admin/');
  await expect(page.locator('[data-fb-status]')).toHaveText('No suggestions yet.');
});

test('an upstream error says so and shows no numbers', async ({ page }) => {
  await mockFeedback(page);
  await page.route('**/admin/api/stats*', (route) => route.fulfill({ status: 502, json: { error: 'analytics_unavailable' } }));
  await page.goto('/admin/');
  await expect(page.getByRole('alert')).toHaveText('Analytics unavailable, try again later.');
  await expect(page.locator('[data-stats]')).toBeHidden();
  await expect(page.getByRole('button', { name: 'Export CSV' })).toBeDisabled();
  await expect(page.locator('[data-health] tbody tr')).toHaveCount(4);
});

test('admin is noindex, English only, and ignores a stored Taglish choice', async ({ page }) => {
  await mock(page);
  await page.addInitScript(() => localStorage.setItem('propsowl.lang', 'tl'));
  await page.goto('/admin/');
  await expect(page.locator('[data-tile="visitors"]')).toHaveText('1,234');
  await expect(page).toHaveURL(/\/admin\/$/);
  await expect(page.locator('meta[name="robots"]')).toHaveAttribute('content', 'noindex');
  await expect(page.locator('a[data-set-lang]')).toHaveCount(0);
  await expect(page.locator('.tabbar [aria-current]')).toHaveCount(0);
});
