// A copy of the sample data on a quiet day: nothing cleared the bar, for the empty-state test.
import { cpSync, writeFileSync } from 'node:fs';

const out = 'node_modules/.cache/variant-data';
cpSync('../data/fixtures/sample', out, { recursive: true });
for (const name of ['picks', 'props']) writeFileSync(`${out}/${name}.json`, JSON.stringify({ [name]: [] }));
