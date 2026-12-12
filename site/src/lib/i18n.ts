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
  const params: Reason['params'] = { n: 10, ...r.params };
  // The sample data sends the value edge as a fraction, the plan as edge_pct.
  if (typeof params.edge === 'number') params.edge_pct = Math.round(params.edge * 100);
  let key: string = r.code;
  if (key === 'form_last10' && 'avg_total' in params) key = 'form_total';
  if (key === 'form_last10' && 'games_with_btts' in params) key = 'form_btts';
  if ('team' in params && `reason.${key}_team` in en) key += '_team';
  return t(lang, `reason.${key}`, params);
}
