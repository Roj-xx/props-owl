import { defineConfig } from 'vitest/config';

// tests/e2e belongs to Playwright.
export default defineConfig({ test: { include: ['tests/unit/**/*.test.ts', 'tests/functions/**/*.test.ts'] } });
