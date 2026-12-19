// Re-reads the chart and the numbers when the visitor types their sportsbook's line.
import { breakdown, breakEven } from '../lib/analysis';
import { parseDecimal, percent } from '../lib/format';
import { t, type Lang } from '../lib/i18n';
import { hits, propTitle, sideProb } from '../lib/labels';
import { track } from '../lib/track';
import type { Prop } from '../types/contract';

class PropDetail extends HTMLElement {
  connectedCallback() {
    const prop: Prop = JSON.parse(this.dataset.prop!);
    const lang = this.dataset.lang as Lang;
    const max = Number(this.dataset.max);
    const find = <T extends Element = HTMLElement>(selector: string) => this.querySelector<T & HTMLElement>(selector)!;
    const input = find<HTMLInputElement>('input');
    const error = find('[data-error]');
    const add = find('[data-add]');

    const showError = (show: boolean) => {
      error.hidden = !show;
      input.setAttribute('aria-invalid', String(show));
    };
    const update = () => {
      const line = parseDecimal(input.value);
      // The upper bound keeps the Poisson sum from looping for ever on a pasted huge number.
      if (line === null || line <= 0 || line > 1000) {
        // "", "0" and "0." are still being typed: complain only once the field is left.
        showError(!/^(0[.,]?0*)?$/.test(input.value.trim()));
        // Numbers for an earlier line must not sit beside this one.
        find('[data-chance]').textContent = '—';
        find('[data-ring]').style.setProperty('--p', '0');
        find('.breakdown').hidden = true;
        if (prop.last10.length) find('[data-hits]').textContent = '—';
        return;
      }
      showError(false);
      const chance = sideProb(prop.dist, line, prop.side, prop.cal);
      find('[data-chance]').textContent = percent(chance);
      find('[data-ring]').style.setProperty('--p', String(Math.round(chance * 100)));
      const why = breakdown(lang, prop, line);
      find('.breakdown').hidden = false;
      find('[data-needs]').textContent = why.needs;
      for (const [list, kind] of [['pros', 'pro'], ['cons', 'con']] as const) {
        find(`[data-${list}]`).replaceChildren(...why[list].map((text) => Object.assign(document.createElement('li'), { className: kind, textContent: text })));
      }
      find('[data-pros-section]').hidden = !why.pros.length;
      find('[data-break-even]').textContent = breakEven(lang, chance);
      // A prop with no history has no hit count, bars or line to move.
      if (prop.last10.length) {
        find('[data-hits]').textContent = t(lang, `detail.hits_${prop.side}`, { n: hits(prop.last10, line, prop.side), m: prop.last10.length });
        this.querySelectorAll('.bar').forEach((bar, i) => bar.classList.toggle('over', hits([prop.last10[i]!], line, prop.side) > 0));
        find('.line-layer').style.transform = `translateY(-${Math.min(line / max, 1) * 100}%)`;
      }

      const title = propTitle(lang, prop, line, prop.side);
      find('[data-adds]').textContent = t(lang, 'detail.adds', { title });
      add.dataset.add = JSON.stringify({ ...JSON.parse(add.dataset.add!), label: title, prob: chance });
    };
    input.addEventListener('input', update);
    // 'change' fires once per committed edit, not once per keystroke.
    input.addEventListener('change', () => {
      const line = parseDecimal(input.value);
      if (line !== null && line > 0 && line <= 1000) track('line_edit', { sport: prop.sport });
    });
    input.addEventListener('blur', () => {
      const line = parseDecimal(input.value);
      showError(line === null || line <= 0 || line > 1000);
    });
    // A value the browser restored on back-navigation must match the numbers beside it.
    if (input.value !== input.defaultValue) update();
  }
}
customElements.define('prop-detail', PropDetail);
