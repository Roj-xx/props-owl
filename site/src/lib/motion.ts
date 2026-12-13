// Entrance and reorder motion. Nothing is ever hidden while waiting: each animation starts from
// "not there yet" and ends on the element's own styles, so a failure leaves the page as it is.
export const still = () => !matchMedia('(prefers-reduced-motion: no-preference)').matches;

const EASE = 'cubic-bezier(0.23, 1, 0.32, 1)';

export function enter(element: Element, delay = 0): void {
  element.animate([{ opacity: 0, transform: 'translateY(14px)' }, {}], { duration: 420, delay, easing: EASE, fill: 'backwards' });
}

/** Each block rises in the first time it scrolls into view, one after another within a screenful. */
export function revealOnScroll(selector: string): void {
  if (still()) return;
  const seen = new IntersectionObserver((entries) => {
    let n = 0;
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      seen.unobserve(entry.target);
      if (!entry.target.getAnimations().length) enter(entry.target, Math.min(n++, 8) * 45); // a filter may already be bringing it in
    }
  });
  for (const element of document.querySelectorAll(selector)) {
    // what is already on screen rises from CSS (motion.css), so it never paints and then vanishes
    if (element.getBoundingClientRect().top >= innerHeight) seen.observe(element);
  }
}

/** Runs a change to a list, then glides kept rows to their new places and brings new ones in. */
export function glide(rows: () => HTMLElement[], change: () => void): void {
  if (still()) return change();
  const shown = () => rows().filter((r) => r.getClientRects().length);
  const before = new Map(shown().map((r) => [r, r.getBoundingClientRect().top]));
  change();
  let n = 0;
  for (const row of shown()) {
    const from = before.get(row);
    if (from === undefined) enter(row, Math.min(n++, 8) * 30);
    else {
      const moved = from - row.getBoundingClientRect().top;
      // a long jump from far off screen reads as noise
      if (moved && Math.abs(moved) < innerHeight) row.animate([{ transform: `translateY(${moved}px)` }, {}], { duration: 360, easing: EASE });
    }
  }
}
