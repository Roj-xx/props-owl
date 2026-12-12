export const SITE_NAME = 'PropsOwl';
export const HELPLINE_NUMBER = process.env.HELPLINE_NUMBER?.trim() ?? '';

// Cloudflare Web Analytics; no beacon when empty.
export const CF_BEACON_TOKEN = process.env.CF_BEACON_TOKEN?.trim() ?? '';

// Every `astro build` is a production build, so it may not ship without the helpline.
export function assertHelpline(command: string, number: string | undefined): void {
  if (command === 'build' && !number?.trim()) {
    throw new Error('HELPLINE_NUMBER is empty. Set it to the PAGCOR 24/7 helpline number to build.');
  }
}
