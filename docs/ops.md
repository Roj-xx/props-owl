# PropsOwl: setup and operations

Do the steps in order. Never paste a key or token into a chat or into a file that git tracks.
Cloudflare and GitHub rename menus now and then; if a label differs, look for the closest one.

Versions: Python 3.12 (installed by uv), Node 24 (wrangler needs 22.19 or newer).

## A. GitHub

1. Create a GitHub repository (public or private, see section F). Push this project to it.
2. Make sure the finished work is on the `main` branch and `main` is the default branch.
   Scheduled runs only work from the default branch.
3. Do not add a branch rule that requires pull requests on `main`: the refresh job pushes data to it.
   Before you edit files on your own computer, run `git pull` (the job commits to `data/` all day).
   Then go to Actions > **refresh** > the `...` menu > **Disable workflow**. It stays off until the
   past results are loaded (section C2).

## B. Cloudflare: project, tokens, analytics

4. Create a free Cloudflare account. Copy your **Account ID** (shown on the Workers & Pages overview page).
5. Create the Pages project. In PowerShell, inside the `site` folder:

       npx wrangler login
       npx wrangler pages project create propsowl --production-branch main

   Your site will be `https://propsowl.pages.dev` (use the address Cloudflare prints if it differs,
   everywhere below).
6. Create token 1, for **deploying**: My Profile > API Tokens > Create Token > Custom token,
   permission **Account > Cloudflare Pages > Edit**.
7. Create token 2, for the **admin page numbers**: a second custom token with only
   **Account > Account Analytics > Read**. Keep the two separate.
8. Web Analytics (visitor counts). Choose **one** of these, never both, or visits are counted twice:
   - **Recommended:** Analytics & Logs > Web Analytics > Add a site > `propsowl.pages.dev`.
     From the snippet it shows, copy only the `token` value. That is `CF_BEACON_TOKEN`.
     This way the `/admin` page is not counted.
   - Or: Workers & Pages > propsowl > Metrics > Enable Web Analytics, and do not set `CF_BEACON_TOKEN`.
     Cloudflare then adds the script to every page, including `/admin`.
9. Analytics Engine (tap counts) needs no dataset setup: `propsowl_events` is created on the first event.
   If a deploy fails saying Analytics Engine is not enabled, enable it under Workers & Pages > Analytics Engine
   and run the refresh again.

## C. GitHub secrets and variables

10. In the repository: Settings > Secrets and variables > Actions > **Secrets** > New repository secret.
    Add each one:

    | Secret | Value |
    |---|---|
    | `ODDS_API_KEY` | The Odds API key |
    | `API_FOOTBALL_KEY` | API-Football key |
    | `PANDASCORE_TOKEN` | PandaScore token |
    | `ODDSPAPI_KEY` | OddsPapi key |
    | `BALLDONTLIE_KEY` | BALLDONTLIE key |
    | `CLOUDFLARE_API_TOKEN` | token 1 (deploy) |
    | `CLOUDFLARE_ACCOUNT_ID` | your Account ID |

11. Same page, **Variables** tab > New repository variable:

    | Variable | Value |
    |---|---|
    | `HELPLINE_NUMBER` | optional: the site has the PAGCOR number built in. Set this only to override it. |
    | `CF_BEACON_TOKEN` | from step 8, recommended option only |
    | `SITE_URL` | the site address, for example `https://<project>.pages.dev`. Optional: without it, shared links show no picture. |

## C2. Load past results (once)

Without this, ratings start from only the last 7 to 60 days, and most teams have too few results to get a pick.
Every run works the ratings out again from all stored results, so this can be done at any time, and again if
results are missing. It runs on your own computer, because the workflow stops after 10 minutes. Football has
no past results on the free plan (see `docs/data-sources.md`): skip it.

In PowerShell, in the project folder (`Read-Host` keeps the keys out of your command history):

    $env:ODDSPAPI_KEY = Read-Host 'ODDSPAPI_KEY'
    $env:API_FOOTBALL_KEY = Read-Host 'API_FOOTBALL_KEY'
    $env:PANDASCORE_TOKEN = Read-Host 'PANDASCORE_TOKEN'
    $env:BALLDONTLIE_KEY = Read-Host 'BALLDONTLIE_KEY'
    uv run --frozen --project pipeline python -m propsowl.run --tasks stats:dota2 --backfill-elo 365

Then run the last line again with `stats:mlbb` and `stats:nba`, one at a time. A Dota run also spends
up to 2 of the 250 monthly OddsPapi requests.

- A failed source prints a line such as `dota2: stats: ...` and the command still finishes. Nothing is
  stored for a failed fetch: run it again, with fewer days if it fails the same way.

Then save the result:

    git add data
    git commit -m "data: load past results"
    git push

## D. First run

First turn the workflow back on: Actions > **refresh** > **Enable workflow**.

Football shows `error` and has no picks: the free API-Football plan has no current season
(`docs/data-sources.md`).

12. Repository > Actions > **refresh** > Run workflow. Branch `main`, tasks
    `stats:nba,stats:dota2,stats:mlbb` (statistics only, so no odds credits are spent).
13. When it is green, open `https://propsowl.pages.dev` and check the "Stats updated" time in the banner.
    The run should take under 3 minutes.

## E. Protect the admin page

14. Cloudflare > Workers & Pages > propsowl > Settings > **Enable access policy**. This turns on Zero Trust
    (choose the free plan) and creates an Access application for preview addresses.
15. Zero Trust > Access controls > Applications > open that application > Configure. Under Public hostname:
    delete the `*` from the subdomain, set the path to `admin`, then add a second hostname entry that is the
    same with path `admin/*`. **Without a path, the whole site would ask for a login.**
16. In the same application, set the policy to **Allow > Emails > your email only**. Save.
    Then repeat step 14 if you also want preview addresses protected.
17. Note two values:
    - **Application Audience (AUD) Tag**, in that application's settings. This is `ACCESS_AUD`.
    - Your **team domain**, `yourteam.cloudflareaccess.com` (Zero Trust > Settings). This is `ACCESS_TEAM_DOMAIN`.
18. Workers & Pages > propsowl > Settings > Variables and Secrets > Add, for **Production**.
    Choose type **Secret** (encrypted) for every one:

    | Name | Value |
    |---|---|
    | `ACCESS_TEAM_DOMAIN` | step 17 |
    | `ACCESS_AUD` | step 17 |
    | `CF_API_TOKEN` | token 2 (analytics read), not the deploy token |
    | `CF_ACCOUNT_ID` | your Account ID |
    | `CF_SITE_TAG` | optional: the Web Analytics site tag (in the dashboard address bar after `siteTag` when the site is selected). Without it, every site on your account is counted. |

    If the dashboard will not accept one, run this in the `site` folder for that name instead:
    `npx wrangler pages secret put NAME --project-name propsowl`
19. Secrets only apply to new deployments: run the refresh workflow once more (step 12).
20. Test in a private window: `/` and `/record` open without a login; `/admin` and `/admin/api/stats`
    both ask for one. After logging in with your email, `/admin` shows numbers.

## F. GitHub Actions minutes

21. Public repository: standard runners are free.
    Private repository on GitHub Free: about 2,000 Linux minutes a month (GitHub words it as $12 of usage;
    checked 2026-12-13, verify at
    https://docs.github.com/en/billing/concepts/product-billing/github-actions).
    The refresh runs 13 times a day; at 3 minutes or less that is at most about 1,170 minutes a month.
    Test runs (`ci`) on your pushes use minutes too. Keep your Actions spending budget at $0.
22. In a public repository GitHub switches scheduled workflows off after 60 days without activity.
    If the banner turns "Outdated", look at the Actions tab first.

## G. Suggestions inbox

Visitors can send you ideas and problems from the feedback page. They are kept 90 days, and only the message,
its type and the language are stored. No IP address, no headers. Run these in PowerShell, in the `site` folder.

23. Create the storage: `npx wrangler kv namespace create FEEDBACK`. It prints an `id`. Copy it.
24. Open `site/wrangler.toml`, remove the `# ` at the start of the three `FEEDBACK` lines, and paste the id
    in place of the `<paste ...>` text. (`FEEDBACK` is a binding, not a secret, so it is not in the
    step 18 table.)
25. Commit and push the change.
26. Deploy again: run the refresh workflow (step 12), or in the `site` folder run
    `npm run build` then `npx wrangler pages deploy`.
27. Test: send a suggestion from the feedback page, then open `/admin` and look under Suggestions.
    Until step 24 is done, the form shows an error and `/admin` shows a hint pointing here.

The free KV plan allows about 1,000 writes a day. A flood of spam could use them up for that day, and the form
then shows an error until the next day. Delete spam from `/admin` (the delete button next to each message).
The endpoint only accepts posts from your own site, but a script can still fake that. To cap it, add a free
Cloudflare rate-limiting rule: Security > WAF > Rate limiting rules > path equals `/api/feedback`, 5 requests per
10 seconds per IP, action Block. Optional, and only possible once the site has its own domain on Cloudflare.

### How to open the admin page

The address is `https://<your-site>/admin`, for example `https://propsowl.pages.dev/admin`. Sign in with your
email: Cloudflare Access sends you a one-time code. It only works after section E is done. The page shows
Analytics and Suggestions.

## H. Custom domain (after you own it)

28. Add the domain to Cloudflare, then Workers & Pages > propsowl > Custom domains > Set up a domain.
29. **Protect admin on the new domain too:** in the Access application from step 15, add the domain with
    path `admin`, and again with path `admin/*`. Repeat the step 20 test on the new domain.
30. If you use the recommended analytics option, add the new domain in Web Analytics and update
    `CF_BEACON_TOKEN` (and `CF_SITE_TAG`).
31. Rate limit for the event endpoint (only possible on your own domain, not on `pages.dev`):
    your domain > Security > WAF > Rate limiting rules > Create rule. If **URI Path equals** `/api/e`,
    count by IP, **50 requests per 10 seconds**, action Block for 10 seconds. The free plan allows one rule.

## Everyday tasks

### Mark NBA players as out

Each NBA run already reads a free injury file, but it is about a day behind. For late news, edit `data/out.json`, then run a refresh. Use the date the site shows for the game (Philippine time) and the
player's name as on the site. Add only players you know are not playing: their props are removed and their
teammates' projections adjust. Old dates are ignored.

```json
{ "2026-12-14": ["Jaylen Brown", "Dean Wade"] }
```

A name the site does not know is reported in the refresh log.

**Odds credits.** Open `/admin`: "Odds credits remaining", as of the last data update. The free plan has
500 a month; the job stops paying for odds before fewer than 100 would remain.

**No picks today?** Normal. Only bets at 70% or more go out, at most 2 matches and 3 players a day. The limits are
`BEST_*` in `pipeline/propsowl/config.py`; the site states the same numbers, and a test fails if they differ.

**Refit the player model** (once a season is enough). Download the season files named in
`pipeline/scripts/fit_model.py`, run it, and compare "said" with "won" before you copy anything.

**Run a slot again.** Actions > refresh > Run workflow, and type the tasks:

| You want | Tasks | Spends odds credits |
|---|---|---|
| NBA odds and stats | `odds:nba,stats:nba,stats:dota2,stats:mlbb` | yes |
| Football odds and all stats | `odds:football,stats:nba,stats:football,stats:dota2,stats:mlbb` | yes |
| Statistics only | `stats:nba,stats:dota2,stats:mlbb` | no |

Add `stats:football` sparingly: its free API allows about 100 requests a day, and no current season.

**Refresh rules.** GitHub drops or delays scheduled runs, so an hourly watchdog (`:37`) runs only what a missed
slot left overdue: stats older than 4 hours, and NBA odds older than 6 hours. It does nothing, and commits
nothing, when all is fresh. It skips a sport that is failing, unavailable, out of budget or has no games (the
next slot retries those), so it cannot burn quota. Scheduled and watchdog runs never make two paid odds calls
for the same sport within 2.5 hours, so with the 6-hour rule paid NBA calls stay near 4 a day. A run you start
by hand ignores that spacing but still obeys the credit floor of 100. The limits live in
`pipeline/propsowl/config.py`.
GitHub drops the watchdog too: on 2026-12-18/19 it started 6 scheduled runs in 17 hours, 1.4 to 4 hours apart. So the
banner turns red only when an update is more than 4 hours late (`LATE_HOURS` in `site/src/lib/freshness.ts`). The timer
below makes the updates themselves punctual.

### Timer

A Cloudflare Worker (`timer/`) starts each slot on time through the `refresh` workflow. GitHub's own schedule stays on
as a backup: a late duplicate respects the same 2.5-hour odds spacing. Worst case that is 6 paid NBA calls a day,
still under 200 a month. Set it up once:

1. GitHub > Settings > Developer settings > Personal access tokens > **Fine-grained tokens** > Generate new token.
   Repository access: **Only select repositories > props-owl**. Permissions: **Actions: Read and write**, nothing else.
   Note the expiry date: when it passes, updates fall back to GitHub's late schedule until you renew it.
2. In a terminal, from the `timer` folder: `npx --yes wrangler@4.173.1 login`, then
   `npx --yes wrangler@4.173.1 deploy`, then `npx --yes wrangler@4.173.1 secret put GITHUB_TOKEN`
   and paste the token there when it asks.
3. After the next slot (minute 7), Actions > refresh shows a run marked `workflow_dispatch`.

No such run? Cloudflare > Workers & Pages > propsowl-timer > Logs. `GitHub answered 401` means the token expired:
make a new one and repeat the `secret put` command.

**OddsPapi requests.** 250 a month. The job fetches Dota odds at most once per 7.5 hours, however often
it runs.

**When do changes go live?** A push to `main` that changes `site/` or `pipeline/` runs the refresh job with
statistics only (no odds credits), which builds and deploys. It also runs the tests (`ci`) in parallel, but the
deploy does not wait for them: a failing build stops the deploy, a failing test does not. A new QR image or a
changed `HELPLINE_NUMBER` variable goes live on the next push of that kind, the next scheduled run, or when you
run the workflow by hand.

**Odds stay "skipped_budget" although credits are left.** Until an odds call reports the balance
(a new month, or the first run), the job tries at most 2 paid calls per sport and then waits for the next
month. After fixing the cause, set `blind_calls` to `0` in `data/state/nba.json` and
`data/state/football.json`, commit and push.

**A warning "no results for 'Team'" in a run log.** The odds source and the stats source spell that team
differently (or it is new). It gets no pick until it has 5 stored results under the same name.

**A run is red.** Open it and read the failed step. If only the deploy failed, the data is already saved;
the next run deploys it.
