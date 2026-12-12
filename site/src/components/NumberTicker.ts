// A number that counts to its new value. Screen readers get the final value at once, never the frames.
export class NumberTicker extends HTMLElement {
  #shown: number | null = null;
  #target: number | null | undefined;
  #frame = 0;

  set(value: number | null, format: (n: number) => string): void {
    if (value === this.#target) return;
    this.#target = value;
    if (!this.firstChild) {
      const visual = document.createElement('span');
      visual.setAttribute('aria-hidden', 'true');
      const spoken = document.createElement('span');
      spoken.className = 'sr-only';
      this.append(visual, spoken);
    }
    const [visual, spoken] = this.children as unknown as [HTMLElement, HTMLElement];
    const text = (n: number | null) => (n === null ? '—' : format(n));
    const show = (n: number | null) => {
      this.#shown = n;
      visual.textContent = text(n);
    };
    spoken.textContent = text(value);
    cancelAnimationFrame(this.#frame);

    const from = this.#shown;
    if (from === null || value === null || matchMedia('(prefers-reduced-motion: reduce)').matches) return show(value);
    // The CSS minifier may rewrite 300ms as .3s.
    const token = getComputedStyle(this).getPropertyValue('--dur-slow').trim();
    const duration = parseFloat(token) * (token.endsWith('ms') ? 1 : 1000);
    const start = performance.now();
    const step = (now: number) => {
      const t = Math.min(Math.max((now - start) / duration, 0), 1);
      // easeOutQuint is the --ease-out curve.
      show(t < 1 ? from + (value - from) * (1 - (1 - t) ** 5) : value);
      if (t < 1) this.#frame = requestAnimationFrame(step);
    };
    this.#frame = requestAnimationFrame(step);
  }
}
customElements.define('number-ticker', NumberTicker);
