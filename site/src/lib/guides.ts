import { getCollection } from 'astro:content';
import type { Lang } from './i18n';

export const guidePaths = async (lang: Lang) =>
  (await getCollection('guides', ({ id }) => id.startsWith(`${lang}/`))).map((guide) => ({
    params: { slug: guide.id.split('/')[1] },
    props: { guide },
  }));
