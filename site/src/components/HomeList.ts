// Switch, sport row, sort and filter for the home lists.
import { glide } from '../lib/motion';

const main = document.querySelector('main')!;
const sheet = main.querySelector<HTMLDialogElement>('[data-sheet]')!;
const form = sheet.querySelector('form')!;
const filterButton = main.querySelector<HTMLElement>('[data-filter]')!;
let view = 'picks';
let sport = 'all';
const expanded = new Set<string>();

const chosen = (name: string) => new FormData(form).get(name) as string;
const keys: Record<string, (row: HTMLElement) => number> = {
  best: (row) => Number(row.dataset.best),
  chance: (row) => -Number(row.dataset.chanceValue),
  soonest: (row) => Number(row.dataset.start),
};

function apply() {
  const key = keys[chosen('sort')]!;
  const tier = Number(chosen('tier'));
  for (const panel of main.querySelectorAll<HTMLElement>('[data-view]')) {
    const name = panel.dataset.view!;
    panel.hidden = name !== view;
    const type = chosen(name === 'picks' ? 'market' : 'stat');
    const list = panel.querySelector('.ranked')!;
    const rows = ([...list.children] as HTMLElement[]).sort((a, b) => key(a) - key(b) || Number(a.dataset.best) - Number(b.dataset.best));
    const limit = expanded.has(name) ? Infinity : Number(panel.dataset.limit);
    let matched = 0;
    let inSport = 0;
    for (const row of rows) {
      list.append(row);
      const sportOk = sport === 'all' || row.dataset.sport === sport;
      if (sportOk) inSport++;
      const ok = sportOk && Number(row.dataset.tier) >= tier && (type === 'all' || row.dataset.type === type);
      if (ok) matched++;
      row.hidden = !ok || matched > limit;
      row.classList.toggle('featured', ok && matched === 1);
      if (ok) row.querySelector('.rank')!.textContent = String(matched);
    }
    const more = panel.querySelector<HTMLElement>('[data-more]')!;
    more.hidden = matched <= limit;
    more.textContent = more.dataset.label!.replace('{n}', String(matched));
    const texts = JSON.parse(panel.dataset.empty!) as Record<string, string>;
    const empty = panel.querySelector<HTMLElement>('.empty')!;
    empty.hidden = matched > 0;
    // games exist for this sport but the filters hide them all
    empty.querySelector('p')!.textContent = inSport ? panel.dataset.none! : (texts[sport] ?? texts.all!);
  }
  for (const b of main.querySelectorAll<HTMLElement>('[data-view-button]')) b.setAttribute('aria-pressed', String(b.dataset.viewButton === view));
  for (const b of main.querySelectorAll<HTMLElement>('[data-sport-button]')) b.setAttribute('aria-pressed', String(b.dataset.sportButton === sport));
  for (const f of sheet.querySelectorAll<HTMLElement>('fieldset[data-for]')) f.hidden = f.dataset.for !== view;
  // the note describes the default order only
  for (const note of main.querySelectorAll<HTMLElement>('[data-ranked]')) note.hidden = chosen('sort') !== 'best';
  const changed = chosen('sort') !== 'best' || tier > 0 || chosen(view === 'picks' ? 'market' : 'stat') !== 'all';
  filterButton.classList.toggle('on', changed);
  // the colour alone would not reach a screen reader
  filterButton.querySelector('.sr-only')!.textContent = filterButton.dataset[changed ? 'active' : 'idle']!;
}

main.addEventListener('click', (event: MouseEvent) => {
  const target = event.target as Element;
  if (target.closest('[data-filter]')) return sheet.showModal();
  // a tap on the dimmed backdrop lands on the dialog itself, and so does one on its padding
  if (target === sheet) return void (event.clientY < sheet.getBoundingClientRect().top && sheet.close());
  if (target.closest('[data-more]')) expanded.add(view);
  else {
    const button = target.closest<HTMLElement>('[data-view-button], [data-sport-button]');
    if (!button) return;
    view = button.dataset.viewButton ?? view;
    sport = button.dataset.sportButton ?? sport;
  }
  update();
});
const rows = () => [...main.querySelectorAll<HTMLElement>('.ranked > li')];
const update = () => glide(rows, apply);
sheet.addEventListener('change', update);
// the sheet is a bottom sheet on a phone and an open panel on a wide screen
matchMedia('(min-width: 64rem)').addEventListener('change', (wide) => wide.matches && sheet.close());
apply();
