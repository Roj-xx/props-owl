// Re-reads the chart and the numbers when the visitor types their sportsbook's line.
import { parseDecimal } from '../lib/format';
import { t, type Lang } from '../lib/i18n';
import { hits, propTitle, sideProb } from '../lib/labels';
import { pOver } from '../lib/pover';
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
        return;
      }
      showError(false);
      find('[data-chance]').textContent = `${Math.round(pOver(prop.dist, line) * 100)}%`;
      find('[data-hits]').textContent = t(lang, 'detail.hits', { n: hits(prop.last10, line, 'over'), m: prop.last10.length });
      this.querySelectorAll('.bar').forEach((bar, i) => bar.classList.toggle('over', prop.last10[i]! > line));
      find('.line-layer').style.transform = `translateY(-${Math.min(line / max, 1) * 100}%)`;

      const title = propTitle(lang, prop, line, prop.side);
      find('[data-adds]').textContent = t(lang, 'detail.adds', { title });
      add.dataset.add = JSON.stringify({ ...JSON.parse(add.dataset.add!), label: title, prob: sideProb(prop.dist, line, prop.side) });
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
