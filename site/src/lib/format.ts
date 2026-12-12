import type { Lang } from './i18n';

const locales: Record<Lang, string> = { en: 'en-US', tl: 'fil-PH' };
const day: Intl.DateTimeFormatOptions = { weekday: 'short', month: 'short', day: 'numeric' };
const time: Intl.DateTimeFormatOptions = { hour: 'numeric', minute: '2-digit', hour12: true };
const styles = { day, time, datetime: { ...day, ...time } };
const pesos = new Intl.NumberFormat('en-PH', { style: 'currency', currency: 'PHP' });

export function formatPHT(iso: string, lang: Lang, style: 'datetime' | 'time' | 'day'): string {
  const text = new Intl.DateTimeFormat(locales[lang], { ...styles[style], timeZone: 'Asia/Manila' }).format(new Date(iso));
  // ICU puts a narrow no-break space before AM/PM, and which versions do differs between Node and browsers.
  return text.replace(/ /g, ' ');
}

// A possible outcome never reads as impossible.
export function percent(p: number): string {
  const whole = Math.round(p * 100);
  return whole === 0 && p > 0 ? '<1%' : `${whole}%`;
}

export const peso = (n: number): string => pesos.format(n);
const signed = new Intl.NumberFormat('en-PH', { style: 'currency', currency: 'PHP', signDisplay: 'always' });
// -0 + 0 is 0, so a break-even total never reads "-₱0.00".
export const signedPeso = (n: number): string => signed.format(n + 0);

export function parseDecimal(raw: string): number | null {
  const text = raw.trim().replace(',', '.');
  const n = Number(text);
  // Number() also reads "0x10" and "0b11", which nobody means as odds or pesos.
  return /^[+-]?(\d+(\.\d*)?|\.\d+)(e[+-]?\d+)?$/i.test(text) && Number.isFinite(n) ? n : null;
}
