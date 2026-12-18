export const SITE_NAME = 'PropsOwl';
// PAGCOR 24/7 helpline. A HELPLINE_NUMBER setting overrides it (tests use 0000-TEST).
export const HELPLINE_NUMBER = process.env.HELPLINE_NUMBER?.trim() || '02-8248-9568';

// Cloudflare Web Analytics; no beacon when empty.
export const CF_BEACON_TOKEN = process.env.CF_BEACON_TOKEN?.trim() ?? '';

// The public address, e.g. https://example.pages.dev. A share image needs a full URL, so none without it.
export const SITE_URL = process.env.SITE_URL?.trim().replace(/\/+$/, '') ?? '';

// Every `astro build` is a production build, so it may not ship without the helpline.
export function assertHelpline(command: string, number: string | undefined): void {
  if (command === 'build' && !number?.trim()) {
    throw new Error('HELPLINE_NUMBER is empty. Set it to the PAGCOR 24/7 helpline number to build.');
  }
}

// Shown in the footer and on the privacy page (src/content/guides/*/privacy.md repeats it).
export const CONTACT_EMAIL = 'roj.laguna@gmail.com';
