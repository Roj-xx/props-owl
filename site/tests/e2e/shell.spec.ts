import { expect, test } from '@playwright/test';

const ROUTES = ['/', '/builder/', '/guides/', '/record/', '/tl/', '/tl/builder/', '/tl/guides/', '/tl/record/'];

test('every route renders the shell with its tab marked', async ({ page }) => {
  for (const route of ROUTES) {
    const res = await page.goto(route);
    expect(res?.status(), route).toBe(200);
    await expect(page.locator('nav a[aria-current="page"]'), route).toHaveAttribute('href', route);
    await expect(page.locator('footer'), route).toContainText('0000-TEST');
  }
});

test('the content security policy blocks nothing of our own, and blocks an injected script', async ({ page }) => {
  const blocked: string[] = [];
  page.on('console', (m) => m.text().includes('Content Security Policy') && blocked.push(m.text()));
  for (const route of [...ROUTES, '/feedback/', '/admin/', '/guides/parlay/', '/tl/guides/parlay/']) await page.goto(route);
  expect(blocked).toEqual([]);
  // The confidence rings use style="--p:…", which 'unsafe-inline' must still allow.
  await page.goto('/');
  await expect(page.locator('[style*="--p"]').first()).toHaveCSS('--p', /\d/);
  const ran = await page.evaluate(async () => {
    const s = document.createElement('script');
    s.textContent = 'window.__injected = true';
    document.body.append(s);
    return (window as { __injected?: boolean }).__injected ?? false;
  });
  expect(ran).toBe(false);
});

test('footer carries the responsible-play lines', async ({ page }) => {
  await page.goto('/');
  const footer = page.locator('footer');
  await expect(footer).toContainText('21+ only');
  await expect(footer).toContainText('Picks are not guarantees');
  await expect(footer).toContainText('PAGCOR 24/7 helpline');
  await expect(footer).toContainText('0000-TEST');
});

test('Donate opens a dialog with the QR', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('button', { name: 'Show your thanks' }).click();
  const img = page.locator('dialog[open] img');
  await expect(img).toBeVisible();
  await expect(img).toHaveAttribute('alt', /donation/);
  await expect.poll(() => img.evaluate((i: HTMLImageElement) => i.naturalWidth)).toBeGreaterThan(0);
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog[open]')).toHaveCount(0);
});

test('Tab reaches every tab with visible focus', async ({ page }) => {
  await page.goto('/');
  const seen = new Set<string>();
  for (let i = 0; i < 60 && seen.size < 4; i++) {
    await page.keyboard.press('Tab');
    const focused = await page.evaluate(() => {
      const el = document.activeElement as HTMLElement;
      return { href: el.closest('nav') ? el.getAttribute('href') : null, outline: getComputedStyle(el).outlineStyle };
    });
    if (focused.href) {
      expect(focused.outline, focused.href).not.toBe('none');
      seen.add(focused.href);
    }
  }
  expect([...seen].sort()).toEqual(['/', '/builder/', '/guides/', '/record/']);
});

test('the filter sheet slides, unless motion is reduced', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('dialog.sheet')).toHaveCSS('transition-property', /transform/);
});

test('reduced motion means no running animations', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');
  await expect(page.locator('dialog.sheet')).toHaveCSS('transition-duration', '0s');
  await page.getByRole('button', { name: 'Sort and filter' }).click();
  expect(await page.evaluate(() => document.getAnimations().length)).toBe(0);
});

test('language toggle mirrors the route and is remembered', async ({ page }) => {
  await page.goto('/builder/');
  await page.getByRole('link', { name: 'Switch to Taglish' }).click();
  await expect(page).toHaveURL('/tl/builder/');
  await expect(page.locator('html')).toHaveAttribute('lang', 'tl');
  expect(await page.evaluate(() => localStorage.getItem('propsowl.lang'))).toBe('tl');

  await page.goto('/record/?a=1#x');
  await expect(page).toHaveURL('/tl/record/?a=1#x');

  await page.getByRole('link', { name: 'English' }).click();
  await expect(page).toHaveURL('/record/');
  await page.goto('/tl/guides/');
  await expect(page).toHaveURL('/guides/');
});

test('fonts load and digits are tabular', async ({ page }) => {
  await page.goto('/');
  const widths = await page.evaluate(async () => {
    const out: Record<string, number[]> = {};
    for (const [weight, family] of [[400, 'Public Sans'], [600, 'Public Sans'], [700, 'Schibsted Grotesk']] as const) {
      const loaded = await document.fonts.load(`${weight} 40px "${family}"`);
      if (!loaded.length) throw new Error(`${family} ${weight} did not load`);
      out[`${family} ${weight}`] = ['1111', '8888'].map((s) => {
        const el = document.body.appendChild(document.createElement('span'));
        el.className = 'num';
        el.style.font = `${weight} 40px "${family}"`;
        el.style.fontVariantNumeric = 'tabular-nums';
        el.textContent = s;
        const w = el.getBoundingClientRect().width;
        el.remove();
        return w;
      });
    }
    return out;
  });
  for (const [font, [ones, eights]] of Object.entries(widths)) expect(ones, font).toBeCloseTo(eights!, 1);
});

test('tap targets are at least 44px and nothing overflows at 320px', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.emulateMedia({ reducedMotion: 'reduce' }); // a moving card measures as 43.99997px
  for (const route of ['/', '/tl/']) {
    await page.goto(route);
    for (const el of await page.locator('a:visible, button:visible').all()) {
      const box = (await el.boundingBox())!;
      expect(Math.min(box.width, box.height), await el.innerText()).toBeGreaterThanOrEqual(44);
    }
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
  }
});

test('a page whose mirror is its own address does not redirect forever', async ({ page }) => {
  // What a host does with a missing /tl/ page: the English 404 is served at the /tl/ address.
  const english = await (await page.request.get('/')).text();
  let loads = 0;
  await page.route('**/tl/', (r) => (loads++, r.fulfill({ status: 404, contentType: 'text/html', body: english })));
  await page.addInitScript(() => localStorage.setItem('propsowl.lang', 'tl'));
  await page.goto('/tl/');
  await page.waitForTimeout(1000);
  expect(loads).toBe(1);
});

test('opening the language toggle in a new tab does not change the stored language', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('link', { name: 'Switch to Taglish' }).click({ button: 'middle' });
  expect(await page.evaluate(() => localStorage.getItem('propsowl.lang'))).toBeNull();
});

test('a tab left open turns stale by itself, and the change is announced', async ({ page }) => {
  // The sample data is generated at 15:07Z with the next refresh due at 16:07Z.
  await page.clock.install({ time: new Date('2026-12-13T15:10:00Z') });
  await page.goto('/');
  const banner = page.locator('.banner');
  await expect(banner).toHaveAttribute('aria-live', 'polite');
  await expect(banner).not.toHaveClass(/stale/);
  await page.clock.setSystemTime(new Date('2026-12-13T18:00:00Z'));
  await page.clock.runFor(60_000); // no reload, no visibilitychange
  await expect(banner).toHaveClass(/stale/);
  await expect(banner.locator('.when-stale')).toBeVisible();
  await expect(banner.locator('.when-stale')).toContainText('Outdated');
});

test('the theme switch overrides the device setting and is remembered', async ({ page }) => {
  await page.emulateMedia({ colorScheme: 'light' });
  await page.goto('/');
  await expect(page.getByRole('button', { name: 'Light' })).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', { name: 'Dark' }).click();
  const background = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor);
  await expect.poll(background).toBe('rgb(11, 16, 32)');
  await page.goto('/record/');
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  await expect(page.getByRole('button', { name: 'Dark' })).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('meta[name="theme-color"]').first()).toHaveAttribute('content', '#0B1020');
  await page.getByRole('button', { name: 'Light' }).click();
  await expect.poll(background).toBe('rgb(237, 240, 245)');
});

test('a wide screen gets a top bar, open filters and a slip that folds into a button', async ({ page }) => {
  await page.setViewportSize({ width: 1366, height: 900 });
  await page.goto('/');
  const nav = page.getByRole('navigation');
  expect((await nav.boundingBox())!.y).toBeLessThan(40); // in the top bar, not down a side
  await expect(page.getByRole('radio', { name: 'Soonest' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Sort and filter' })).toBeHidden();
  const toggle = page.getByRole('button', { name: 'Your slip' });
  const slip = page.getByRole('region', { name: 'Your slip' });
  await expect(toggle).toHaveAttribute('aria-expanded', 'false');
  await expect(slip).toBeHidden(); // closed: nothing but the button takes room
  await page.locator('[data-view=picks] [data-add]').first().click();
  await expect(toggle).toContainText('1');
  await toggle.click();
  await expect(slip.getByRole('listitem')).toHaveCount(1);
  // the stake carries over to the builder
  await slip.getByRole('textbox', { name: /^Stake/ }).fill('500');
  await slip.getByRole('link', { name: 'Open builder' }).click();
  await expect(page.getByRole('textbox', { name: /^Stake/ })).toHaveValue('500');
  await page.goto('/');
  await expect(slip).toBeVisible(); // it stays open once opened
  await slip.getByRole('button', { name: /^Remove/ }).click();
  await expect(slip.getByRole('listitem')).toHaveCount(0);
  await page.keyboard.press('Escape');
  await expect(slip).toBeHidden();
  await expect(toggle).toBeFocused();
});

test('a phone keeps the bottom tabs and no side slip', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('[data-rail]')).toBeHidden();
  await expect(page.getByRole('button', { name: 'Sort and filter' })).toBeVisible();
});

test('the footer links to a privacy page that is not blocked from search', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('link', { name: 'Privacy' }).click();
  await expect(page.getByRole('heading', { level: 1, name: 'Privacy' })).toBeVisible();
  const robots = await page.request.get('/robots.txt');
  expect(await robots.text()).toContain('Disallow: /admin');
});

test('share tags: title always, image tags only once SITE_URL is set', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('meta[property="og:title"]')).toHaveAttribute('content', /PropsOwl/);
  // the e2e build runs without SITE_URL, so no absolute image URL may be emitted
  await expect(page.locator('meta[property="og:image"], meta[name="twitter:image"], meta[name="twitter:card"]')).toHaveCount(0);
});

test('the donate QR is already loaded when the banner Why? opens it', async ({ page }) => {
  await page.goto('/');
  await page.waitForLoadState('load');
  await page.getByRole('button', { name: 'Why is the data not live?' }).click();
  const qr = page.locator('#donate img');
  await expect(qr).toBeVisible();
  expect(await qr.evaluate((img: HTMLImageElement) => img.complete && img.naturalWidth > 0)).toBe(true);
  await expect(page.locator('#donate .bubble')).toBeVisible();
});

test('the footer has a contact email', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('footer a[href^="mailto:"]')).toHaveAttribute('href', 'mailto:roj.laguna@gmail.com');
});
