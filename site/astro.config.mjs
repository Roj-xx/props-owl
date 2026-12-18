import { defineConfig } from 'astro/config';
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { assertHelpline, HELPLINE_NUMBER } from './src/config.ts';

// Each "## heading" section of a guide becomes a tap-to-open <details>; text before the first heading stays visible.
// Safety and privacy stay fully open: nobody should have to tap to read them.
const ALWAYS_OPEN = /[\\/](bet-responsibly|privacy)\.md$/;
function guideSections() {
  return (tree, file) => {
    if (ALWAYS_OPEN.test(file.path ?? file.history?.[0] ?? '')) return;
    const out = [];
    let open = null;
    for (const node of tree.children) {
      if (node.type === 'element' && node.tagName === 'h2') {
        open = { type: 'element', tagName: 'details', properties: { className: ['section'] }, children: [{ type: 'element', tagName: 'summary', properties: {}, children: [node] }] };
        out.push(open);
      } else if (open) open.children.push(node);
      else out.push(node);
    }
    tree.children = out;
  };
}

const EMPTY_HASH ='sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU='; // sha256 of ''

export default defineConfig({
  i18n: { defaultLocale: 'en', locales: ['en', 'tl'], routing: { prefixDefaultLocale: false } },
  markdown: { rehypePlugins: [guideSections] },
  // Bundled CSS only: an inline <style> would get a hash, and a hash switches off 'unsafe-inline' for the style="--p:…" rings.
  build: { inlineStylesheets: 'never' },
  // A per-page <meta> CSP with hashes for Astro's inline scripts. frame-ancestors cannot go in a meta: X-Frame-Options covers it.
  experimental: {
    csp: {
      directives: [
        "default-src 'self'",
        "img-src 'self' data:",
        "font-src 'self'",
        "connect-src 'self' https://cloudflareinsights.com",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
      ],
      scriptDirective: { resources: ["'self'", 'https://static.cloudflareinsights.com'] },
      styleDirective: { resources: ["'self'", "'unsafe-inline'"] },
    },
  },
  integrations: [
    {
      name: 'require-helpline',
      hooks: {
        'astro:config:setup': ({ command }) => assertHelpline(command, HELPLINE_NUMBER),
      },
    },
    {
      // Astro 5.18 hashes an empty stylesheet into style-src, and any hash makes browsers ignore 'unsafe-inline'.
      name: 'csp-style-attributes',
      hooks: {
        'astro:build:done': async ({ dir }) => {
          for (const file of await readdir(dir, { recursive: true })) {
            if (!file.endsWith('.html')) continue;
            const path = new URL(file.replaceAll('\\', '/'), dir);
            const html = (await readFile(path, 'utf8')).replaceAll(` '${EMPTY_HASH}'`, '');
            if (/style-src[^;"]*'sha/.test(html)) throw new Error(`${file}: an inline <style> got a CSP hash; style="" attributes would be blocked.`);
            await writeFile(path, html);
          }
        },
      },
    },
  ],
});
