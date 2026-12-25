# Docket & Dollar

Free tracker of US electric and gas utility rate case decisions, pending cases, state scorecards, utility pages and state commissioners.
Static site served by GitHub Pages from `/docs`.

- Data: `data/decisions_raw.py` (decisions), `data/pending.py` (calendar), `data/commissions.py` (commissions and rosters), `data/settings.py` (update date, email embed).
- Build: `python3 scripts/build.py` writes `docs/index.html`, one folder per page (calendar, decisions, states, utilities, tools) and CSVs in `docs/downloads/`.
- Rules: figures come from commission orders, commission releases and company filings, each linked to its source; rows from press or company summaries are `src_type="press"` and show "verify".

## Custom domain: docketanddollar.com

`scripts/build.py` writes `docs/CNAME` (from `SITE_URL` in `data/settings.py`), `docs/robots.txt` and `docs/sitemap.xml`, and puts a canonical link in the page.

DNS at Namecheap (Domain List > Manage > Advanced DNS). Remove only the @ URL redirect and the www parking record. Leave the mail records (MX, SPF TXT, DKIM TXT) alone: the hello@ mailbox depends on them. Then add:

| Type | Host | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | wolfconstantin4-hash.github.io. |

Then in the repo: Settings > Pages > Source "Deploy from a branch", main, /docs. Custom domain "docketanddollar.com", and tick "Enforce HTTPS" once the certificate is issued (can take up to an hour). Optionally verify the domain under GitHub account Settings > Pages to stop anyone else claiming it.

## IndexNow

`.github/workflows/indexnow.yml` runs `scripts/indexnow.py` after each push that changes `data/page_dates.json`, and reports the changed pages to Bing and other IndexNow search engines. The key is the 32-character `.txt` file in `docs/`: do not delete it. To report every page, use Actions > Tell Bing about changed pages > Run workflow.
