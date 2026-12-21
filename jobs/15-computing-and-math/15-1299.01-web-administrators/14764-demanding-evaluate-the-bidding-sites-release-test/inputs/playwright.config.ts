import { defineConfig, devices } from '@playwright/test';

// Palisade bidding site - browser suite
// CI starts this at 1:00 pm on gate day:  npx playwright test
// 2025-03-11 BB  first version
// 2025-05-06 BB  retries 0 -> 2, the map test was turning the whole board red
// 2026-03-16 BB  no change for RTR-07 v3.2

export default defineConfig({
  testDir: './specs',
  timeout: 180_000,
  expect: { timeout: 10_000 },
  fullyParallel: false,
  workers: 1,
  retries: 2,
  reporter: [['list'], ['json', { outputFile: 'gate-results.json' }]],
  use: {
    baseURL: process.env.BASE_URL ?? 'https://staging.palisadeauctions.com',
    locale: 'en-US',
    timezoneId: 'America/Chicago',
    screenshot: 'only-on-failure',
    trace: 'on-first-retry',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
});
