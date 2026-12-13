// A copy of the sample data with no football picks, for the empty-state test,
// plus an under prop and a prop with no history.
import { cpSync, readFileSync, writeFileSync } from 'node:fs';

const out = 'node_modules/.cache/variant-data';
cpSync('../data/fixtures/sample', out, { recursive: true });
const edit = (name, change) => {
  const file = `${out}/${name}.json`;
  writeFileSync(file, JSON.stringify(change(JSON.parse(readFileSync(file, 'utf8')))));
};
edit('picks', ({ picks }) => ({ picks: picks.filter((p) => p.sport !== 'football') }));
edit('props', ({ props, props_of_day }) => {
  const under = { ...props[0], id: 'nba-under', side: 'under', p_side: 0.4 };
  const fresh = { ...props[0], id: 'nba-no-history', last10: [], sample: 0 };
  return { props: [...props, under, fresh], props_of_day: [under.id, fresh.id, ...props_of_day] };
});
