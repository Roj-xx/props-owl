import en from '../i18n/en.json';
import tl from '../i18n/tl.json';
import type { Reason } from '../types/contract';

export type Lang = 'en' | 'tl';

const dictionaries: Record<Lang, Record<string, string>> = { en, tl };

export function t(lang: Lang, key: string, params: Record<string, string | number> = {}): string {
  const text = dictionaries[lang][key] ?? dictionaries.en[key] ?? key;
  return text.replace(/\{(\w+)\}/g, (match, name: string) => String(params[name] ?? match));
}

export function reasonText(lang: Lang, r: Reason): string {
  return t(lang, `reason.${r.code}`, r.params);
}
