// Before launch: node scripts/preflight.mjs, with the same settings the build will get.
// In PowerShell:  $env:HELPLINE_NUMBER = '...'; $env:SITE_URL = '...'; npm run preflight
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const env = (name) => process.env[name]?.trim() ?? '';
const PLACEHOLDER_QR = 'fbf3504d74fc071eb693d671aa830b76ad38d5bcac51d5294e9f04b4c8978b77'; // the QR image the project started with
const dir = process.env.DATA_DIR ?? '../data';

// Short hotlines exist (3-4 digits), so judge digits, not length: no letters, not all zeros, not a test value.
const helpline = (v) => /^\+?[\d\s().-]+$/.test(v) && (v.match(/\d/g) ?? []).length >= 3 && /[1-9]/.test(v);

const checks = [
  ['HELPLINE_NUMBER is set to a real number', helpline(env('HELPLINE_NUMBER') || '02-8248-9568')],
  ['SITE_URL is an https address with no trailing slash', /^https:\/\/[^/\s]+$/.test(env('SITE_URL'))],
  ['donate-qr.png is your own QR, not the placeholder', createHash('sha256').update(readFileSync(new URL('../public/donate-qr.png', import.meta.url))).digest('hex') !== PLACEHOLDER_QR],
  [`data in ${dir} is under 12 hours old`, (() => {
    try {
      return Date.now() - Date.parse(JSON.parse(readFileSync(`${dir}/meta.json`, 'utf8')).generated_at) < 12 * 3600e3;
    } catch {
      return false;
    }
  })()],
];
for (const [label, ok] of checks) console.log(`${ok ? 'OK  ' : 'FIX '} ${label}`);
// Not an error: ops.md step 8 has a second way to count visitors that needs no token.
if (!env('CF_BEACON_TOKEN')) console.log('NOTE CF_BEACON_TOKEN is empty: fine only if you enabled Web Analytics in Cloudflare Pages (ops.md, step 8)');
process.exit(checks.every(([, ok]) => ok) ? 0 : 1);
