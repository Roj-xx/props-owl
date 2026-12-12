import { defineConfig, devices } from '@playwright/test';

const VARIANT_DATA = 'node_modules/.cache/variant-data';
const VARIANT_DIST = 'node_modules/.cache/dist-variant';

export default defineConfig({
  testDir: 'tests/e2e',
  use: { ...devices['Pixel 7'], baseURL: 'http://localhost:4329' },
  // A real production build, so the helpline guard is exercised. The number is deliberately fake.
  // shortcut: the second server builds the no-football variant; Playwright starts servers one at a time, so the builds never overlap.
  webServer: [{
    command: 'npm run build && npm run preview -- --port 4329',
    url: 'http://localhost:4329',
    env: { HELPLINE_NUMBER: '0000-TEST', DATA_DIR: '../data/fixtures/sample' },
    reuseExistingServer: false,
    timeout: 120_000,
  }, {
    command: `node tests/e2e/make-variant.mjs && npx astro build --outDir ${VARIANT_DIST} && npx astro preview --outDir ${VARIANT_DIST} --port 4330`,
    url: 'http://localhost:4330',
    env: { HELPLINE_NUMBER: '0000-TEST', DATA_DIR: VARIANT_DATA },
    reuseExistingServer: false,
    timeout: 120_000,
  }],
});
