// A copy of the sample data with no football picks, for the empty-state test.
import { cpSync, readFileSync, writeFileSync } from 'node:fs';

const out = 'node_modules/.cache/variant-data';
cpSync('../data/fixtures/sample', out, { recursive: true });
const file = `${out}/picks.json`;
const { picks } = JSON.parse(readFileSync(file, 'utf8'));
writeFileSync(file, JSON.stringify({ picks: picks.filter((p) => p.sport !== 'football') }));
