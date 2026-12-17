import { defineConfig } from 'astro/config';
import { assertHelpline, HELPLINE_NUMBER } from './src/config.ts';

export default defineConfig({
  i18n: { defaultLocale: 'en', locales: ['en', 'tl'], routing: { prefixDefaultLocale: false } },
  integrations: [
    {
      name: 'require-helpline',
      hooks: {
        'astro:config:setup': ({ command }) => assertHelpline(command, HELPLINE_NUMBER),
      },
    },
  ],
});
