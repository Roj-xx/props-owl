// Entrance motion. Nothing is ever hidden while waiting: each animation starts from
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
      if (!entry.target.getAnimations().length) enter(entry.target, Math.min(n++, 8) * 45); // motion.css may already be bringing it in
    }
  });
  for (const element of document.querySelectorAll(selector)) {
    // what is already on screen rises from CSS (motion.css), so it never paints and then vanishes
    if (element.getBoundingClientRect().top >= innerHeight) seen.observe(element);
  }
}
