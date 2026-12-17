# PropsOwl: your steps

Ready to launch? Use [launch.md](launch.md): it lists what blocks you now and what is left.

Do them in order. At any step you can ask me to walk you through it.
Never paste a key or password into the chat.

**Where things stand:** the site, bet builder, guides, track record, admin page and refresh job are built.
The data connections work with your keys: NBA, Dota 2 and MLBB give picks. **Football does not** (see 5).

## 1. Get the free API keys (about 20 minutes)

1. Open `C:\Dev\props-owl\.env` in Notepad.
2. Sign up at each site below. Choose the free plan and do not enter a card.
3. Paste each key right after the `=` on its line, then save the file.

| Sign up at | Line in `.env` | What it unlocks |
|---|---|---|
| the-odds-api.com | `ODDS_API_KEY` | NBA and football odds |
| dashboard.api-football.com/register | `API_FOOTBALL_KEY` | football results (free plan: old seasons only) |
| app.balldontlie.io | `BALLDONTLIE_KEY` | NBA results (player stats come from SportsDataverse, no key) |
| app.pandascore.co/signup | `PANDASCORE_TOKEN` | MLBB matches and results |
| oddspapi.io | `ODDSPAPI_KEY` | Dota 2 upcoming matches and odds |

4. Tell me **"keys are in"**. I then test each source and connect it. If one free plan turns out not to
   cover what we need, I will tell you and drop only that part.

NBA player stats come from [SportsDataverse](https://github.com/sportsdataverse/sportsdataverse-data)
(CC BY 4.0). No sign-up. The licence requires the credit that is on the site: keep it.

## 2. Create the GitHub repository (about 5 minutes)

1. Go to github.com/new. Name it `props-owl`. Do **not** add a README or .gitignore.
2. Public or private: public gives free unlimited job minutes but anyone can read the code.
   Private also fits within the free minutes.
3. Send me the repository address and say whether I may push and merge into `main`.
   Nothing is pushed or merged until you say yes.

## 3. Cloudflare setup (about 30 minutes)

This is sections B to E of [ops.md](ops.md): account, hosting, tokens, visitor analytics, the secrets,
and the login on `/admin`. Say **"start Cloudflare"** and I will take you through it one step at a time.
The first real data run comes right after, once parts 1 and 2 are done.

## 4. Before launch

1. **Donation QR:** save your GCash/Maya QR over `site\public\donate-qr.png` (check your e-wallet's terms allow it).
2. **Helpline:** confirm the current PAGCOR 24/7 problem-gambling number yourself. It goes into GitHub as
   `HELPLINE_NUMBER`. The site will not build without it.
3. **Domain (optional):** check that propsowl.com is free at a registrar and that the name is not trademarked.
4. **Taglish:** have a native speaker read `site\src\content\guides\tl\` and `site\src\i18n\tl.json`.

## 5. Decisions only you can make

| Question | What happens if you do nothing |
|---|---|
| The planned Astro 5 and test tools have 3 "critical" npm warnings. Upgrade to Astro 7? | Stays on Astro 5. Low risk for a static site. |
| "Good value" compares against odds with the bookmaker's margin removed, so a tagged pick can be only break-even at the real odds. Tighten it? | Stays as written in the spec. |
| The admin page shows "Visits", because Cloudflare does not count unique people. | Stays. |
| Design direction in `site\DESIGN.md`. | Stays. |
| Football: the free API-Football plan has no current season. Pay for it, or have me try another free results source? | No football picks or props. |
