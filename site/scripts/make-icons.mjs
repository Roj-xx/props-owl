// Redraws the PNG icons and the share image from public/owl.svg: node scripts/make-icons.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import sharp from 'sharp'; // installed with astro

const pub = new URL('../public/', import.meta.url);
const svg = readFileSync(new URL('owl.svg', pub), 'utf8');
const owl = svg.slice(svg.indexOf('<path'), svg.lastIndexOf('</svg>')); // the drawing without its tile
const bg = '#17223A';

// The owl centred on a full square; phones round the corners themselves.
const square = (size, scale) => {
  const k = (size * scale) / 32;
  const at = (size - 32 * k) / 2;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}"><rect width="100%" height="100%" fill="${bg}"/><g transform="translate(${at} ${at}) scale(${k})">${owl}</g></svg>`;
};

const share = `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
  <rect width="100%" height="100%" fill="#0E1626"/>
  <rect x="0" y="618" width="1200" height="12" fill="#F5B83D"/>
  <g transform="translate(70 135) scale(11)">${owl}</g>
  <g font-family="Segoe UI, Arial, sans-serif" fill="#EEF1F6">
    <text x="470" y="255" font-size="112" font-weight="700">PropsOwl</text>
    <text x="474" y="345" font-size="44">NBA player props and match picks</text>
    <text x="474" y="410" font-size="36" fill="#F5B83D">Free. No account.</text>
    <text x="474" y="480" font-size="30" fill="#9CA8BE">21+ only. Picks are not guarantees.</text>
  </g>
</svg>`;

const files = {
  'apple-touch-icon.png': square(180, 0.86),
  'icon-192.png': square(192, 0.86),
  'icon-512.png': square(512, 0.86),
  'icon-maskable-512.png': square(512, 0.66), // inside the maskable safe zone
  'og.png': share,
};
for (const [name, source] of Object.entries(files)) {
  writeFileSync(new URL(name, pub), await sharp(Buffer.from(source)).png().toBuffer());
  console.log(name);
}
