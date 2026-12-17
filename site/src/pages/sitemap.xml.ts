import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE_URL } from '../config';

// The stable pages only: match and player pages change every refresh. Without SITE_URL there is no full address to list.
export const GET: APIRoute = async () => {
  const guides = (await getCollection('guides', ({ id }) => id.startsWith('en/'))).map((g) => `guides/${g.id.split('/')[1]}`);
  const base = ['', 'builder', 'record', 'feedback', 'guides', ...guides].map((path) => (path ? `${path}/` : ''));
  const urls = SITE_URL ? base.flatMap((path) => [`${SITE_URL}/${path}`, `${SITE_URL}/tl/${path}`]) : [];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `  <url><loc>${u}</loc></url>`).join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
