# PropsOwl — design

Date: 2026-12-13 · Status: draft for approval

## 1. Intent

A free, no-account website that tells Filipino bettors **who to bet on and why**, in plain language, using predictive analytics built on free public data. It is a simpler alternative to research tools like PropsMadness (data dumps, heavy filters, paywalls). It earns nothing except optional donations through an e-wallet QR.

Why it can win: competitors either show raw data or sell unexplained picks. This site gives one clear pick, a probability, 2–3 reasons, a public track record that never hides losses, and a bet builder that explains singles, parlays and system bets with real ₱ examples. It also covers esports (MLBB, Dota 2), which free tools barely serve.

## 2. Goals, non-goals, anti-goals

**Goals (v1)**
- Daily picks for NBA, football, Dota 2 and MLBB: who wins, plus player props where we have the data.
- Each pick shows: the pick, our win %, a confidence badge, the odds and when they were fetched, and 2–3 plain reasons.
- Bet builder: Singles, Parlay, System (2/3, Trixie, Yankee) and same-game builder, with cost, best-case payout and real chance of winning.
- Guides for every bet type, with ₱ examples, in English and Taglish.
- Public track record, updated automatically, with every pick kept.
- Clear wording everywhere that **data is not live**: when it last refreshed and when it refreshes next.
- Running cost ₱0.

**Non-goals (v1)**
- Accounts, logins, saved slips, notifications.
- Live/in-play odds.
- PBA, PVL, boxing/UFC, other esports.
- MLBB player props (team markets only).
- Paid data feeds.

**Anti-goals (would make it a failure even if it works)**
- Presenting picks as guaranteed, or hiding losses.
- Showing old odds without saying how old they are.
- Sportsbook logos, affiliate links, "sign up here" buttons, or anything that reads as gambling advertising (pending PH ad-ban bills HB 10982 / SB 2347).
- Making it look like the donation QR is a betting deposit.
- Filters, sorting and data grids that need explaining.

## 3. Audience and localisation

- Filipino bettors on phones, often on mobile data: mobile-first, light pages, works on slow connections.
- English / Taglish toggle (remembered in the browser only).
- ₱ for stakes and payouts, decimal odds, all times in PHT (UTC+8).
- **21+** notice (PH legal gambling age), "picks are not guarantees", and the PAGCOR 24/7 problem-gambling helpline in the footer of every page.
- Donate: footer link opens the owner's GCash/Maya QR, labelled as a donation to keep the site running.

## 3b. Name and brand

**Name: PropsOwl** (owner's choice). propsowl.com showed no DNS records on 2026-12-13; confirm with a registrar and check trademarks before buying.

Brand direction (builder may refine, must stay inside the §8b quality bar):
- **Persona:** a calm, sharp-eyed night owl that "stays up watching the games so you don't have to." Wise, friendly, never hype. Short, honest lines in English or Taglish ("Ito ang nakita ko." / "Here's what I saw.").
- **Why an owl fits:** night owls match the night-before bettors and the late refreshes. Big eyes = watching the data. Wisdom = honest picks, losses included.
- **Mascot use:** a simple, flat, geometric owl mark (no 3D, no glossy AI-style illustration). Small in the header, in empty states ("Walang laro ngayon. Next game 7:30 AM."), on the refresh banner, and in guides. Never on every card.
- **Palette:** deep night navy base in dark mode, warm off-white in light mode, and **owl-eye amber** as the single accent (picks, primary buttons, confidence highlight). Green/red only for won/lost.
- **Type:** one characterful sans for headings, and a very legible sans with tabular figures for odds, %, and ₱.
- **Signature motion:** the owl blinks once when new data lands, and glances toward the Builder tab when a pick is added. Both tiny, both off under reduced motion.

## 4. Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| **A. Static site + scheduled data job** | Free hosting, fast, fixed API use; data is only as fresh as the last run | **Chosen** |
| B. Serverless functions fetching on each visit | Fresher, but every visit spends quota; free tiers run out | Rejected |
| C. Full server + database | Most flexible; costs money and upkeep, unneeded without accounts | Rejected |

Owner chose A, provided the site is upfront that data is not live and shows when it refreshes.

## 5. Data sources (all free tiers)

| Sport | Stats / results | Odds | Markets in v1 |
|---|---|---|---|
| NBA | BALLDONTLIE free tier, or `nba_api` (stats.nba.com) | The Odds API | Moneyline, total points; props: points, rebounds, assists, 3PM, PRA |
| Football (EPL + UCL) | API-Football free tier (~100 req/day) | The Odds API | 1X2, total goals, BTTS; props: anytime scorer |
| Dota 2 (major pro tournaments) | OpenDota | OddsPapi free tier | Match winner, total maps; props: player kills (map 1) |
| MLBB (MPL PH, M-Series, MSC) | PandaScore free tier (fixtures, results) | none free | Series winner, exact score (2-0/2-1). Users type in their own odds |

Free endpoints of The Odds API (`/sports`, `/events`) are used for schedules and cost no credits.

**Unverified, check first (build step 1):** BALLDONTLIE free limits and whether `nba_api` blocks automated runs from cloud servers; API-Football's daily cap and player-stat coverage on the free plan; OpenDota's current free limit; OddsPapi's free limits and Dota coverage; PandaScore's free MLBB coverage. If a source fails, use the fallback in the table above, or drop that market for v1.

## 6. Refresh schedule and odds budget

The Odds API free plan = 500 credits/month. Target ≤ 400. Cost per request = markets × regions.

- One request per sport per refresh, 1 region (`eu`, decimal odds), 2 markets (winner + totals) = **2 credits**.
- Each sport gets **3 refreshes a day**: 2 before its games, and 1 **after its games finish**, which records results and catches the next slate's opening lines for people who bet the night before.

| Sport | After-games / night-before | Pre-game | Pre-game | Typical games (PHT) |
|---|---|---|---|---|
| NBA | 9:00 PM | 12:00 AM | 7:00 AM | ~7 AM – 2 PM |
| Football | 8:00 AM | 4:00 PM | 10:00 PM | ~7 PM – 5 AM |

6 refreshes × 2 credits = 12/day ≈ **360/month**. The remaining ~40 cover extra UCL leagues on matchdays. The job reads the `x-requests-remaining` header and **skips odds fetches** (keeping the old odds, clearly labelled) if the month's budget would go over 400.

Stats, results, esports and prop projections use their own free quotas and refresh **every 3 hours**. Dota/MLBB odds and fixtures follow the same 3-hour cycle within OddsPapi/PandaScore limits.

Props never use The Odds API (per-game prop requests would use up the budget in about a week).

Refinements made while planning (2026-12-13):
- Each run is scheduled at **minute 7** (e.g. 9:07 PM) because GitHub delays on-the-hour schedules the most, and the red "outdated" banner triggers after 1 hour.
- Before paying for odds, the job checks the free events list and skips the paid call when no game starts within 36 hours.
- **Football stats refresh 4 times a day** (with the three football odds runs, plus 5:07 AM PHT after the overnight games), not every 3 hours, because API-Football's free plan allows about 100 requests/day.
- Runs with no data change skip the site build/deploy to stay within GitHub Actions free minutes.

## 7. How "not live" is shown

- A banner on every page: "Not live. Odds updated 7:00 AM PHT · Stats updated 6:00 AM · Next update 9:00 PM PHT. Check the odds at your sportsbook before you bet." (Taglish version too.)
- Every odds number shows its own fetch time ("1.55 as of 7:00 AM").
- If a scheduled refresh is missed by more than 1 hour, the banner turns red: "Outdated: last updated X hours ago."
- A "How our data works" guide explains the schedule in plain words.
- Every odds field in the builder can be edited so users can match their sportsbook.

## 8. Screens

Tabs along the bottom: **Picks · Builder · Guides · Record**. Footer on every page: 21+, not guarantees, helpline, Donate.

1. **Picks (home):** a Win picks / Player props switch and sport chips (All, NBA, Football, Dota 2, MLBB).
   - Win pick card: match, start time, pick, our %, confidence badge, odds and fetch time, "Good value" tag when our % beats the odds, 2–3 reasons, "+ Add to builder".
   - Props of the day: the best 5–10 props across sports, one line each (player · stat · line · %, plus "hit X of last 10").
2. **Match page:** main pick and total, then **at most 5 top props**, one line each.
3. **Prop detail:** our projection, an editable "your sportsbook's line" box, a last-10-games bar chart with the line drawn across, hit rate, model % for over, and 2–3 reasons (minutes, opponent, home/away). The % updates as the line changes.
4. **Builder:** picks added from anywhere, with editable odds and a ₱ stake. Modes: Singles, Parlay, System (2/3, Trixie, Yankee), Same-game. Shows total cost, best-case payout, chance everything wins, and for system bets the chance at least the minimum number win. Same-game slips carry a warning that their legs depend on each other. Kept in the browser only (localStorage).
5. **Guides:** Single, Parlay, System, Same-game builder, How our picks work, How our data refreshes, Bet responsibly.
6. **Record:** last 30 days hit rate, "if you'd bet ₱100 on every pick" profit/loss, and a full list of past picks with Won/Lost/Void, filterable by sport.

Mockups were reviewed in the conversation (4-screen mockup, then props/schedule mockup).

## 8b. UI/UX quality bar

The owner wants it **flawless, modern and not "AI slop"**. Concretely:

- **Has its own identity:** a deliberate type pairing, a restrained palette with one accent, and a voice that sounds local and direct. No generic SaaS hero, no purple gradients, no glassmorphism, no emoji-as-icons, no stock "AI" sparkles, no filler copy.
- **Content first:** the pick and its % are the biggest things on the card. Everything else is secondary. One primary action per screen.
- **Motion is minimal and has a purpose:**
  - cards fade/rise in once on load, staggered by a few tens of ms;
  - tab and screen changes use the View Transitions API (cross-fade/slide);
  - the builder's payout and % numbers tick to new values when inputs change;
  - prop chart bars grow in, and the line glides when the user edits it;
  - pressed states scale slightly; "+ Add to builder" briefly confirms and the Builder tab badge bumps.
  - Short durations (150–300 ms), ease-out, transform/opacity only. Everything respects `prefers-reduced-motion`.
- **Feels native on phones:** large tap targets, no sticky hover states, no tap flash, safe-area padding, no layout shift while data loads (skeletons sized like the real cards).
- **Accessible:** WCAG AA contrast in light and dark mode, full keyboard support, visible focus, screen-reader labels on charts and badges.
- **Robust to real data:** long player and team names, missing stats, no games today (a friendly empty state with the next game time), refresh failures (red banner).
- **Review gate:** before launch, the UI gets a design review against this list and a worst-case-data pass.

## 9. Prediction approach (v1, deliberately simple)

- **Who wins:** team rating (Elo-style, updated from results) blended with the bookmakers' implied probability (vig removed). Market weight is high so we never stray far from the market. For MLBB/Dota without odds: rating only.
- **Props:** projection = weighted recent form (last 10) + season average (only the season average is scaled for expected minutes, NBA, as the last 10 already reflect them), adjusted for opponent's defence against that stat, and home/away. Probability of over: normal distribution for points/PRA, Poisson for counts (goals, 3PM, kills, assists, rebounds).
- **Prop calibration:** those chances ran high in a walk-forward backtest, so the chance of over is rescaled, sigmoid(a + b·logit(p)), before the side is chosen (a prop whose side that would flip is not published); (a, b) per stat ships on each prop (`cal`) and the site applies it to an edited line too. Constants and fit: `config.py`, `pipeline/scripts/fit_calibration.py`.
- **Confidence:** High / Medium / Low, set by sample size and how far our % differs from the implied %.
- **"Good value":** our % > implied % by at least a set margin (builder's call, start at 3 points).
- The track record is the honesty check. Every published pick is frozen at publish time and graded after the match.

## 10. Architecture

- **Data job:** a scheduled GitHub Actions workflow (cron in UTC, mapped to the PHT times above). It fetches → models → writes JSON (`picks.json`, `props.json`, `record.json`, `meta.json` with refresh times and credit use) → commits → triggers deploy.
- **Site:** static pages on **Cloudflare Pages** (owner's choice: no bandwidth cap, Manila edge, no non-commercial restriction, so ads are possible later). The Actions job builds the site itself and deploys by direct upload (`wrangler pages deploy`), so ~14 refreshes a day don't run into Cloudflare's 500-builds/month limit. The only server code is the small analytics endpoints in §10b.

## 10b. Analytics and admin page

The public site stays account-free. Analytics are anonymous and cookieless, so no consent banner is needed (PH Data Privacy Act friendly).

- **Traffic:** Cloudflare Web Analytics (free, cookieless): visitors, page views, top pages, referrers, countries, devices, page speed.
- **Product events:** a tiny Pages Function `/api/e` writes anonymous events to Workers Analytics Engine (free tier): pick viewed, prop opened, line edited, added to builder, bet type chosen, guide read, language toggled, donate clicked. No IPs, no IDs, no personal data.
- **`/admin` page:** protected by Cloudflare Access (free; only the owner's email can sign in with a one-time code). It doesn't count as a public account. A Pages Function reads the Cloudflare analytics APIs with a server-side token and shows:
  - monthly visitors and page views with a daily trend;
  - share from the Philippines, share on mobile;
  - top sports and pages, top referrers;
  - builder usage (slips built, most-used bet type), props opened, donate clicks;
  - data health: last refresh per sport, odds credits used this month.
  - "Export for pitch" button: CSV and a one-page summary of the last 30/90 days.
- **Future ads (not v1):** many ad networks (e.g. Google AdSense) restrict gambling-related content, and the pending PH ad-ban bills may affect betting-adjacent sites. Check both before pitching. Ads must never be from gambling operators (anti-goal in §2).
- **History:** published picks are appended to a history file in the repo, which feeds the track record.
- **Secrets:** API keys stored as GitHub Actions secrets, never in the site.

## 11. Constraints

- ₱0 running cost; free tiers only.
- Respect each provider's terms; no scraping of sportsbooks.
- Content must stay analysis-only under PH advertising rules (no operator branding or links).
- The donation QR should be checked against the owner's e-wallet terms.
- Accessible: readable contrast, works with screen readers, large tap targets.

## 12. Left to the builder

- File layout and component structure (stack is fixed in §14).
- Exact model weights, value margin, confidence thresholds.
- Which UCL/other football leagues fit inside the spare credits.
- How the language toggle is built.
- Exact colour values, logo drawing and mascot illustrations, within the brand direction in §3b.

## 13. Calls made while writing this up (owner to check)

- **Which version of a pick counts:** picks can change between refreshes. The track record grades the version published at the **last refresh before the match starts**. Earlier versions aren't counted.
- **Dota 2 scope:** Tier 1 pro events only (as listed by Liquipedia/OpenDota pro matches).
- **Football scope:** EPL + UCL first; other leagues only if spare credits allow.
- **Hosting:** Cloudflare Pages, chosen by the owner (works with a private repo); the owner needs free GitHub and Cloudflare accounts.
- **Admin sign-in:** Cloudflare Access with a one-time email code, owner only.
- **Taglish copy:** builder drafts it, owner reviews before launch.
- **Owner supplies before launch:** domain purchase (propsowl.com, check availability with a registrar), e-wallet QR image, and the current PAGCOR helpline number.

## 14. Owner decisions recorded

- Daily-refresh static site, upfront about not being live.
- About 400 odds credits/month, spread across daily refreshes.
- One refresh per sport moved to after its games, for night-before bettors.
- v1 sports: NBA, football, MLBB, Dota 2.
- Player props included, using our projections plus an editable line.
- MLBB team markets only in v1.
- No accounts. Donation QR.
- Hosting: Cloudflare Pages. Admin analytics page behind Cloudflare Access.
- Name: PropsOwl.
- Stack: Astro + TypeScript + hand-written CSS (motion: CSS, View Transitions, Motion where needed); Python data job on GitHub Actions; tests with pytest, Vitest, Playwright.
