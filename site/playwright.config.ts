import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests/e2e',
  use: { ...devices['Pixel 7'], baseURL: 'http://localhost:4329' },
  // A real production build, so the helpline guard is exercised. The number is deliberately fake.
  webServer: {
    command: 'npm run build && npm run preview -- --port 4329',
    url: 'http://localhost:4329',
    env: { HELPLINE_NUMBER: '0000-TEST' },
    reuseExistingServer: false,
    timeout: 120_000,
  },
});
