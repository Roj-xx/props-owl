import { expect, test } from '@playwright/test';

for (const [base, lang] of [['', 'en'], ['/tl', 'tl']] as const) {
  test.describe(`feedback ${lang}`, () => {
    test('loads, rejects too short, sends, then rate limits', async ({ page }) => {
      const posts: unknown[] = [];
      await page.route('**/api/feedback', async (route) => {
        posts.push(route.request().postDataJSON());
        await route.fulfill({ status: 204 });
      });
      await page.goto(`${base}/feedback/`);
      await expect(page.locator('main h1')).toBeVisible();
      await page.locator('textarea').fill('ab');
      await page.locator('.fb-send').click();
      await expect(page.locator('#fb-msg')).not.toBeEmpty();
      expect(posts).toHaveLength(0);

      await page.locator('textarea').fill('Add more sports please');
      await page.locator('.fb-send').click();
      await expect(page.locator('[data-fb-done]')).toBeVisible();
      expect(posts).toEqual([{ m: 'Add more sports please', t: 'idea', l: lang, h: '' }]);

      await page.reload();
      await page.locator('textarea').fill('Another one');
      await page.locator('.fb-send').click();
      await expect(page.locator('#fb-msg')).not.toBeEmpty();
      expect(posts).toHaveLength(1);
    });

    test('a failed send shows the error and keeps the text', async ({ page }) => {
      await page.route('**/api/feedback', (route) => route.fulfill({ status: 503 }));
      await page.goto(`${base}/feedback/`);
      await page.locator('textarea').fill('Something broke');
      await page.locator('.fb-send').click();
      await expect(page.locator('#fb-msg')).not.toBeEmpty();
      await expect(page.locator('textarea')).toHaveValue('Something broke');
      await expect(page.locator('.fb-send')).toBeEnabled();
    });
  });
}
