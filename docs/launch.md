# PropsOwl: launch checklist

Checked 2026-12-17. Work top to bottom; details for each step are in [ops.md](ops.md).
Never paste a key or token into a chat or into a file that git tracks.

## What is blocking you now

**GitHub Actions is locked** ("account is locked due to a billing issue"), so no test or refresh run
starts, even though Billing shows $0. Only GitHub can fix it: contact GitHub Support (billing) with the
failed run's address. Until then the site cannot update itself.

**Stop-gap without Actions** (your own computer, PowerShell, project folder). It builds and deploys the
data you just fetched. Type keys with `Read-Host`, as in ops.md section C2:

    uv run --frozen --project pipeline python -m propsowl.run --tasks stats:nba,odds:nba,stats:dota2,stats:mlbb --data-dir data
    cd site
    $env:HELPLINE_NUMBER = Read-Host 'HELPLINE_NUMBER'
    $env:SITE_URL = Read-Host 'SITE_URL'
    $env:CF_BEACON_TOKEN = Read-Host 'CF_BEACON_TOKEN'
    npm run preflight
    npm run build
    $env:CLOUDFLARE_API_TOKEN = Read-Host 'CLOUDFLARE_API_TOKEN'
    $env:CLOUDFLARE_ACCOUNT_ID = Read-Host 'CLOUDFLARE_ACCOUNT_ID'
    npx --yes wrangler@4.173.1 pages deploy dist --project-name propsowl --branch main
    cd ..
    git add data
    git commit -m "data: manual refresh"
    git push

The last three lines save the results and ratings: without them the track record loses what happened
in between, and a later automatic run would start from older data.
The odds run spends credits (see `/admin`), so do it once or twice a day, not every few hours.

## Steps

1. [ ] GitHub unlocked (above), or the stop-gap in use.
2. [ ] Free API keys in `.env` (owner-guide.md, part 1), then as GitHub secrets (ops.md, section C).
3. [ ] Cloudflare: Pages project, deploy token, analytics, admin login (ops.md, sections B and E).
4. [ ] Load past results once, before the first refresh (ops.md, section C2).
5. [ ] Your own values: `HELPLINE_NUMBER` `SITE_URL`,
       `CF_BEACON_TOKEN` (unless you chose the Pages-wide Web Analytics, ops.md step 8), and your e-wallet QR saved over `site/public/donate-qr.png`.
6. [ ] `npm run preflight` (in `site`) shows no FIX line, with the same values the build gets.
7. [ ] Enable the refresh workflow and run it once (ops.md, section D).
8. [ ] Look at the live site on a phone and a computer: light and dark, add a pick, open the builder,
       open a player page and enter a sportsbook line, `/admin` asks for your login, `/tl/` reads well.
9. [ ] A native speaker reads the Taglish text (`site/src/i18n/tl.json`, `site/src/content/guides/tl/`),
       including the new privacy page.
10. [x] A contact method (an email or a social page) in the footer and on the privacy page, before you
        promote the site. The site has none yet.

## What the site does not do (be honest about it)

- **Player prop lines are our own estimates.** We have no sportsbook prop lines (the free odds plan
  cannot pay for them), so each prop starts from the player's season average. The site says so and asks
  users to enter their sportsbook's line. Real lines would be the biggest accuracy gain: the paid odds
  plan of The Odds API is the way, and the code would then use the book's line as the starting line.
- **Football has no picks** (the free results plan has no current season).
- **MLBB winners are rating-only.** A team with fewer than 5 stored results gets no pick.
- **Some days have no pick.** Only bets at 70% or more go out, at most 2 matches and 3 players a day.
- **Injuries** come from a free file that is about a day behind, and on 2026-12-17 the file for this season was
  missing upstream (the run just carries on without absences). Add known absences to `data/out.json`.
- **Nothing is a guarantee.** The track record page shows wins and losses.

## After launch

- Actions tab: a red run means read the failed step (ops.md, "Everyday tasks").
- `/admin`: odds credits remaining (the plan has 500 a month).
- A public repository's scheduled runs stop after 60 days without activity: if the banner says
  "Outdated", look at Actions first.
