// The bet builder: the legs come from localStorage, the maths from lib/odds.
import { formatPHT, percent, peso } from '../lib/format';
import { t, type Lang } from '../lib/i18n';
import { computeSlip, parseOdds, parseStake, type BetType, type Leg } from '../lib/odds';
import { clearSlip, HALF_STAKE, loadSlip, loadStake, removeLeg, saveStake, setLegOdds } from '../lib/slip';
import { track } from '../lib/track';
import { NumberTicker } from './NumberTicker';

// "1" and "1." on the way to 1.5, "0" and "0." on the way to 0.5: complain only once the field is left.
const HALF_ODDS = /^1([.,]0*)?$/;

class BuilderApp extends HTMLElement {
  connectedCallback() {
    const lang = this.dataset.lang as Lang;
    const find = <T extends Element = HTMLElement>(selector: string, root: ParentNode = this) => root.querySelector<T & HTMLElement>(selector)!;
    const list = find('[data-legs]');
    const template = find<HTMLTemplateElement>('template');
    const stakeInput = find<HTMLInputElement>('[data-stake]');
    const stakeError = find('[data-stake-error]');
    let legs: Leg[] = loadSlip();
    let type: BetType = legs.length > 1 ? 'parlay' : 'single';
    let stake = 100; // the last valid stake
    let rows = 0;

    const showError = (input: HTMLInputElement, error: HTMLElement, show: boolean) => {
      error.hidden = !show;
      input.setAttribute('aria-invalid', String(show));
    };

    const reveal = (selector: string, show: boolean) => (find(selector).style.visibility = show ? '' : 'hidden');

    const update = () => {
      find('[data-empty-slip]').hidden = legs.length > 0;
      find('[data-slip]').hidden = legs.length === 0;
      for (const button of this.querySelectorAll<HTMLElement>('[data-type]')) button.setAttribute('aria-pressed', String(button.dataset.type === type));
      if (!legs.length) return;

      const result = computeSlip(legs, type, stake);
      const failed = 'error' in result;
      // The numbers come from storage. Flag them when the screen says otherwise: a half-typed field, or a write that failed.
      const stale =
        !parseStake(stakeInput.value).ok ||
        list.children.length !== legs.length ||
        [...list.children].some((row) => {
          const { value } = find<HTMLInputElement>('input', row);
          const odds = legs.find((l) => l.id === (row as HTMLElement).dataset.id)?.odds;
          const parsed = parseOdds(value);
          return value === '' ? odds !== null : !parsed.ok || parsed.value !== odds;
        });
      reveal('[data-numbers]', !failed);
      reveal('[data-stale]', !failed && stale);
      reveal('[data-warning]', !failed && !!result.warning);

      let status = '';
      if (failed) {
        if (result.error === 'need_legs') {
          const name = t(lang, `bet.${type}`);
          const more = result.need - legs.length;
          status =
            more > 0
              ? t(lang, more === 1 ? 'builder.needOne' : 'builder.need', { n: more, type: name })
              : t(lang, 'builder.tooMany', { need: result.need, n: -more, type: name });
        } else status = t(lang, result.error === 'missing_odds' ? 'builder.missingOdds' : 'builder.sameMatch');
      }
      find('[data-status]').textContent = status;
      if (failed) {
        find('[data-announce]').textContent = '';
        return;
      }

      const atleast = result.minWins === null ? '' : t(lang, 'builder.atLeast', { k: result.minWins });
      // '' inherits from the list, which is hidden while the slip is incomplete.
      reveal('[data-row="atleast"]', result.minWins !== null);
      find('[data-row="atleast"] dt').textContent = atleast;
      const money = (n: number) => (Number.isFinite(n) ? peso(n) : '—');
      const out = (key: string) => find<NumberTicker>(`[data-out="${key}"]`);
      find('[data-bets]').textContent = String(result.bets);
      out('cost').set(result.totalCost, money);
      out('payout').set(result.bestPayout, money);
      out('allwin').set(result.pAllWin, percent);
      out('atleast').set(result.pMinWins, percent);

      const spoken = [
        `${t(lang, 'builder.cost')} ${money(result.totalCost)}`,
        `${t(lang, 'builder.payout')} ${money(result.bestPayout)}`,
        result.pAllWin === null ? '' : `${t(lang, 'builder.allWin')} ${percent(result.pAllWin)}`,
        result.pMinWins === null ? '' : `${atleast} ${percent(result.pMinWins)}`,
      ];
      find('[data-announce]').textContent = spoken.filter(Boolean).join('. ');
    };

    const row = (leg: Leg) => {
      const li = find('li', template.content.cloneNode(true) as DocumentFragment);
      const n = ++rows;
      li.dataset.id = leg.id;
      const label = find('[data-label]', li);
      label.textContent = leg.label;
      label.id = `leg-label-${n}`;
      find('[data-odds-label]', li).id = `leg-odds-${n}`;
      const input = find<HTMLInputElement>('input', li);
      const error = find('[data-error]', li);
      error.id = `leg-error-${n}`;
      input.value = leg.odds === null ? '' : String(leg.odds);
      input.setAttribute('aria-labelledby', `leg-odds-${n} leg-label-${n}`);
      input.setAttribute('aria-describedby', error.id);
      const asOf = find('[data-asof]', li);
      // A stored time that is not a date would make Intl throw and leave the page blank.
      asOf.hidden = !leg.oddsAt || Number.isNaN(Date.parse(leg.oddsAt));
      if (!asOf.hidden) asOf.textContent = t(lang, 'builder.asOf', { time: formatPHT(leg.oddsAt!, lang, 'datetime') });

      input.addEventListener('input', () => {
        const parsed = parseOdds(input.value);
        // Only accepted values are stored: anything else would drop the leg on the next load.
        if (parsed.ok) {
          setLegOdds(leg.id, parsed.value);
          legs = loadSlip();
          asOf.hidden = true;
        }
        showError(input, error, !parsed.ok && !HALF_ODDS.test(input.value.trim()));
        update();
      });
      input.addEventListener('blur', () => {
        const untouched = input.value === '' && legs.find((l) => l.id === leg.id)?.odds === null;
        showError(input, error, !untouched && !parseOdds(input.value).ok);
      });

      const remove = find<HTMLButtonElement>('[data-remove]', li);
      remove.setAttribute('aria-label', t(lang, 'builder.removeLeg', { label: leg.label }));
      remove.addEventListener('click', () => {
        const next = li.nextElementSibling ?? li.previousElementSibling;
        removeLeg(leg.id);
        legs = loadSlip();
        li.remove();
        update();
        (next ? find('[data-remove]', next) : document.querySelector<HTMLElement>('main h1'))?.focus();
      });
      return li;
    };

    const render = () => {
      legs = loadSlip();
      list.replaceChildren(...legs.map(row));
      update();
    };

    const readStake = (leaving: boolean) => {
      const parsed = parseStake(stakeInput.value);
      if (parsed.ok) stake = parsed.value;
      else stakeError.textContent = t(lang, parsed.error === 'too_high' ? 'builder.stakeMax' : 'builder.stakeError');
      showError(stakeInput, stakeError, !parsed.ok && (leaving || !HALF_STAKE.test(stakeInput.value.trim())));
    };
    stakeInput.addEventListener('input', () => {
      saveStake(stakeInput.value);
      readStake(false);
      update();
    });
    stakeInput.addEventListener('blur', () => readStake(true));

    find('[data-clear]').addEventListener('click', () => {
      if (!confirm(t(lang, 'builder.clearConfirm'))) return;
      clearSlip();
      render();
      document.querySelector<HTMLElement>('main h1')?.focus();
    });
    this.addEventListener('click', (event) => {
      const button = (event.target as Element).closest<HTMLElement>('[data-type]');
      if (!button) return;
      type = button.dataset.type as BetType;
      track('bet_type', { betType: type });
      update();
    });
    // The slip can change in another tab, or on another page before a back-navigation restores this one.
    // The stake can change there too, from the slip panel.
    const reload = () => {
      stakeInput.value = loadStake();
      readStake(false);
      render();
    };
    window.addEventListener('storage', reload);
    window.addEventListener('pageshow', (event) => event.persisted && reload());

    stakeInput.value = loadStake();
    readStake(false);
    render();
  }
}
customElements.define('builder-app', BuilderApp);
