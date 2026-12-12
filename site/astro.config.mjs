import { defineConfig } from 'astro/config';
import { assertHelpline } from './src/config.ts';

export default defineConfig({
  i18n: { defaultLocale: 'en', locales: ['en', 'tl'], routing: { prefixDefaultLocale: false } },
  integrations: [
    {
      name: 'require-helpline',
      hooks: {
        'astro:config:setup': ({ command }) => assertHelpline(command, process.env.HELPLINE_NUMBER),
      },
    },
  ],
});
