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

// A possible outcome never reads as impossible, nor an uncertain one as certain.
export function percent(p: number): string {
  const whole = Math.round(p * 100);
  if (whole === 0 && p > 0) return '<1%';
  return whole === 100 && p < 1 ? '>99%' : `${whole}%`;
}

export const oneDecimal = (n: number): string => String(Math.round(n * 10) / 10);

export const peso = (n: number): string => pesos.format(n);
const signed = new Intl.NumberFormat('en-PH', { style: 'currency', currency: 'PHP', signDisplay: 'exceptZero' });
export const signedPeso = (n: number): string => signed.format(n);

export function parseDecimal(raw: string): number | null {
  const text = raw.trim().replace(',', '.');
  const n = Number(text);
  // Number() also reads "0x10" and "0b11", which nobody means as odds or pesos.
  return /^[+-]?(\d+(\.\d*)?|\.\d+)(e[+-]?\d+)?$/i.test(text) && Number.isFinite(n) ? n : null;
}
