# PropsOwl design direction

Source of truth for visual decisions (Task 10 Step 1). Spec: `docs/2026-12-13-betting-assistant-design.md` §3, §3b, §7, §8, §8b.
Mode: **Operate** (an app people check nightly on a phone). Brand shows in precise details, not decoration.
Idea in one line: *a quiet scoreboard read by lamplight* — night navy, one amber light (the owl's eyes), numbers that line up.

## 1. Type

| Role | Font | Licence | Files (self-hosted in `site/public/fonts/`) |
|---|---|---|---|
| Headings, pick name, big % | **Schibsted Grotesk** 700 | SIL OFL 1.1 | `schibsted-grotesk-latin-700-normal.woff2` (from `@fontsource/schibsted-grotesk`) |
| UI, body, odds, ₱ | **Public Sans** 400, 600 | SIL OFL 1.1 | `public-sans-latin-400-normal.woff2`, `public-sans-latin-600-normal.woff2` (from `@fontsource/public-sans`) |

- Copy the three woff2 files out of the Fontsource packages at build setup; no CDN, no Google Fonts request.
- Latin subset only (covers English, Tagalog, ñ). Budget: three files, ~60 KB total; preload only Public Sans 400.
- `@font-face { font-display: swap; }` with `size-adjust`-tuned fallbacks (`Arial`) so the swap causes no layout shift.
- Tabular figures: `font-variant-numeric: tabular-nums;` on `.num` (odds, %, ₱, times, counts). Both fonts ship `tnum`; verify in a test render that "1.11" and "8.88" are the same width.
- No italics shipped. Never fake bold: only 400/600/700 exist.
- Scale (rem, 16 px base, 1.2 ratio): `--fs-xs .75` · `--fs-sm .875` · `--fs-md 1` · `--fs-lg 1.25` · `--fs-xl 1.5` · `--fs-2xl 2` (card %). Line height 1.45 body, 1.15 headings. Headings tracking -0.01em.

## 2. Palette

Single accent: owl-eye amber. Green/red only for Won/Lost (and the red stale banner). No gradients, no glass, no purple.

| Token | Dark (default at night) | Light | Use |
|---|---|---|---|
| `--c-bg` | `#0E1626` night navy | `#FAF7F0` warm off-white | page |
| `--c-surface` | `#17223A` | `#FFFFFF` | cards, tab bar, dialogs |
| `--c-line` | `#26324D` | `#E6E0D3` | hairlines, card borders (decorative) |
| `--c-text` | `#EEF1F6` | `#18202F` | primary text |
| `--c-muted` | `#9CA8BE` | `#586274` | secondary text, fetch times |
| `--c-accent` | `#F5B83D` | `#8F5B00` | accent *text*, focus ring, active tab |
| `--c-accent-fill` | `#F5B83D` | `#F0A92E` | primary button / badge background |
| `--c-on-accent` | `#0E1626` | `#18202F` | text on accent fill |
| `--c-won` | `#4CC38A` | `#1C7A4A` | Won only |
| `--c-lost` | `#F27A72` | `#B42F28` | Lost only, stale banner |

Theme follows `prefers-color-scheme`; no toggle in v1.

**Measured WCAG 2.x contrast** (node snippet, relative luminance; AA = 4.5 text, 3.0 non-text):

| Pair | Dark on bg | Dark on surface | Light on bg | Light on surface |
|---|---|---|---|---|
| text | 15.97 | 13.98 | 15.26 | 16.32 |
| muted | 7.54 | 6.60 | 5.75 | 6.15 |
| accent | 10.17 | 8.90 | 5.36 | 5.73 |
| won | 8.16 | 7.15 | 4.99 | 5.34 |
| lost | 6.72 | 5.88 | 5.81 | 6.22 |
| on-accent on accent-fill | 10.17 | | 8.10 | |

All pass AA for body text. Won/Lost are always paired with the word ("Won", "Lost"), never colour alone.
Stale banner: `--c-lost` text on `--c-surface` with a 4 px left rule in `--c-lost` (5.88 / 6.22).

## 3. Space, radius, layout

- Spacing (4 px base): `--s-1 4px` · `--s-2 8px` · `--s-3 12px` · `--s-4 16px` · `--s-5 24px` · `--s-6 32px` · `--s-7 48px`.
- Radius: `--r-sm 6px` (chips, badges) · `--r-md 12px` (cards, inputs, buttons) · `--r-pill 999px` (tab badge only).
- Single column, max width 40rem, page gutter `--s-4`; safe-area padding on the tab bar (`env(safe-area-inset-bottom)`).
- Tap targets ≥ 44×44 px (chips 44 px tall even when they look smaller). Bottom tab bar 56 px + safe area.
- Elevation: none. Cards separate by `--c-line` border + surface colour, no shadows.
- Focus: `outline: 2px solid var(--c-accent); outline-offset: 2px;` on `:focus-visible`, every interactive element.
- `-webkit-tap-highlight-color: transparent`; hover styles only inside `@media (hover: hover) and (pointer: fine)`.

## 4. Card anatomy (win pick)

```
┌──────────────────────────────────────────┐
│ NBA · Mon, Dec 14, 8:30 AM        [High] │  fs-xs muted · confidence badge (outline, accent text)
│ Lakers vs Celtics                        │  fs-sm text, wraps, never truncates
│                                          │
│ Celtics win                     62%      │  pick: fs-xl 700 · %: fs-2xl 700 .num  ← largest
│ 1.55 as of 7:07 AM        Good value     │  .num fs-sm muted · tag: accent text, no fill
│ · Won 8 of last 10 at home               │  2–3 reasons, fs-sm, muted bullets
│ · Opponent on back-to-back               │
│ [ + Add to builder ]                     │  full-width secondary button (accent border)
└──────────────────────────────────────────┘
```

- Padding `--s-4`, gap `--s-3` between rows, radius `--r-md`.
- Only the pick line and % are large; everything else ≤ fs-sm. One accent-fill element per screen (the screen's primary action); on Picks there is none, so "+ Add" is outlined.
- Prop row (props of the day / match page): one line, `Player · PTS · O 24.5 · 64% · hit 7 of 10`; % is the only 600-weight, right-aligned .num; wraps to two lines on long names.
- Skeletons use the exact card box (same heights per row) in `--c-line`, static (no shimmer).
- Long names wrap (`overflow-wrap: anywhere`); missing stat shows "—" with a screen-reader label "no data".

## 5. Owl mark

Flat geometric: one body silhouette, two amber eyes, beak. Body uses `currentColor` (text colour), eyes use the accent fill, pupils use the page bg so it reads on both themes. Sizes: 24 px header, 64 px empty states and the donate dialog (bobbing, blinking, with an amber-tinted speech bubble; motion only while open). Never on cards. `site/public/owl.svg` = this file with literal colours (`#17223A` body, `#F5B83D` eyes/beak, `#0E1626` pupils) for the favicon.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" role="img" aria-label="PropsOwl">
  <path fill="currentColor" d="M6 12V5l5.2 3.4Q16 6.6 20.8 8.4L26 5v7q2 6 0 11-4 6-10 6T6 23q-2-5 0-11Z"/>
  <g class="owl-eyes" fill="var(--c-accent-fill)">
    <circle cx="11.5" cy="15" r="4.5"/><circle cx="20.5" cy="15" r="4.5"/>
  </g>
  <g class="owl-pupils" fill="var(--c-bg)">
    <circle cx="11.5" cy="15" r="2"/><circle cx="20.5" cy="15" r="2"/>
  </g>
  <path fill="var(--c-accent-fill)" d="M14.5 19.5h3L16 22.5Z"/>
</svg>
```

States (`<Owl state>`): `idle` static · `blink` = `.owl-eyes, .owl-pupils` `scaleY(1 → 0.1 → 1)`, origin `center 15px` · `glance` = `.owl-pupils` `translate(1.5px, 1px)` and back (toward the bottom-right Builder tab).

## 6. Motion

Tokens: `--dur-fast: 150ms` · `--dur-base: 220ms` · `--dur-slow: 300ms` · `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` · `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` (on-screen movement only). Transform and opacity only. Never `scale(0)`, never `transition: all`, never `ease-in`.

| Moment (§8b) | Tool | Motion | Duration / easing |
|---|---|---|---|
| Cards enter, once per page load | CSS animation | opacity 0→1, `translateY(8px)`→0; stagger 40 ms, cap 6 cards (rest appear with the 6th) | 220 ms ease-out |
| Tab / screen change | View Transitions API (`@view-transition { navigation: auto; }`) | root cross-fade; no slide (avoids motion on every tab tap) | 150 ms ease-out |
| Builder payout and % change | JS (rAF) number tween on text, value updates immediately for screen readers (`aria-live="polite"` on final value) | count to new value | 220 ms ease-out |
| Prop chart bars | CSS animation | `scaleY(0)`→1 from baseline, stagger 20 ms | 300 ms ease-out |
| Line moves on edit | CSS transition | `translateY` | 150 ms ease-in-out |
| Press | CSS transition on `:active` | `scale(0.97)` | 150 ms ease-out |
| "+ Add" confirms | CSS transition | label swaps to "Added" (opacity cross-fade), returns after 1.2 s | 150 ms ease-out |
| Builder tab badge bump | WAAPI | `scale(1 → 1.2 → 1)` | 300 ms ease-out |
| Owl blink (new data since last visit) | WAAPI, once | see §5 | 160 ms ease-in-out |
| Owl glance (pick added) | WAAPI, once | see §5 | 300 ms ease-in-out (out and back) |

Not animated: chip/switch toggles (instant), banner text, the Donate dialog (opens instantly; it's a QR, not a show), keyboard focus moves, skeletons.
**Reduced motion: all of the above off** (`prefers-reduced-motion: reduce` → no animations, no view transitions, numbers jump to final value). This is stricter than "gentler" on purpose: the e2e test asserts `document.getAnimations().length === 0`.
Motion library: none needed for v1; `motion` stays installed per plan but unused unless a spring is required.

## 7. Voice

Calm night owl: says what it saw, admits misses, never hypes. Short sentences, numbers first, no exclamation marks, no "lock", "sure win", "guaranteed".

| Place | English | Taglish |
|---|---|---|
| Card intro | Here's what I saw. | Ito ang nakita ko. |
| Empty day | No games today. Next game 7:30 AM. | Walang laro ngayon. Next game 7:30 AM. |
| Value tag | Good value | Sulit ang odds |
| Added | Added to builder | Nasa builder na |
| Loss on record | Lost. We log every miss. | Talo. Nilalagay namin lahat, pati talo. |
| Same-game warning | These legs depend on each other, so the real chance is lower than shown. | Magkakakonekta ang mga leg na 'to, kaya mas mababa ang tunay na chance. |
| Stale | Outdated: last updated 3 hours ago. Check the odds at your sportsbook before you bet. | Luma na: huling update 3 oras na ang nakalipas. I-check ang odds sa sportsbook mo bago tumaya. |

Taglish copy needs native review before launch (owner checklist).
