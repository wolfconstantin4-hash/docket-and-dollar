"""Methodology page, llms.txt and per-page sitemap dates. Called from build.py."""
import hashlib, json, os, re, datetime, html as H
import seo_pages, seo_meta

E = H.escape

def methodology(html, docs, dec, cal, coms, make_nav, site, signup_url, ix, updated):
    root = "../"
    n, press = len(dec), sum(1 for r in dec if r.get("src_type") == "press")
    tagged = sum(1 for r in dec if r.get("tags"))
    summ = sum(1 for r in dec if r.get("issues"))
    first = min(r["date"] for r in dec)[:4]
    d = datetime.date.fromisoformat(updated)
    body = f"""<h1>How Docket &amp; Dollar is built</h1>
<p class="sub">Our sources, what each figure means and how we check it. Last updated {d:%B} {d.day}, {d.year}.</p>
<p>Docket &amp; Dollar publishes a free database of US electric and gas rate case decisions. It holds {n:,} decisions from {first} on, in {len({r["state"] for r in dec}) - (1 if "DC" in {r["state"] for r in dec} else 0)} states and DC, and {len(cal)} pending cases. Every figure links to the document it comes from.</p>
<h2>Sources</h2>
<ul>
<li>We take figures from the commission's own order first, then from the commission's press release or yearly report. We do not copy figures from paid databases or other trackers.</li>
<li>Where no commission document could be read, a row may rest on a company filing (such as an SEC report), a news report or a similar source. The row then names that source, for example <span class="tag press">Source: company filing</span>, and we keep working through those rows against the commission's order. {press} of the {n:,} decisions are in that group today.</li>
<li>Where a single figure comes from a different document than the rest of its row, the notes link that document.</li>
</ul>
<h2>What each figure means</h2>
<ul>
<li><b>Date</b> is the day of the commission's decision.</li>
<li><b>Asked and granted</b> are the yearly revenue change the utility asked for and the change the commission allowed, in millions of dollars. For multi-year plans we show the first year and put later years in the notes. A negative granted figure is a rate cut and is labeled as one.</li>
<li><b>Share granted</b> is the granted amount divided by the amount asked. It is the only figure in a row that we work out ourselves, and only where the source states both amounts.</li>
<li><b>ROE asked and allowed</b> is the return on common equity the utility requested and the one the commission set. <b>Equity</b> is the common equity share of the capital structure used to set rates.</li>
<li><b>Home bill</b> is the monthly change for a typical residential customer, shown only where the commission or utility states it, with the usage it assumes. We do not estimate it.</li>
<li><b>Outcome</b> says whether the case was settled, partly settled or fully litigated, as the order describes it.</li>
<li>A dash (–) means the source does not state the figure, often because a settlement was "black box". We leave it blank rather than estimate it.</li>
</ul>
<h2>Averages and medians</h2>
<p>Headline figures, state scorecards and utility pages use the decisions that state the figure in question. An average allowed ROE counts only decisions that set an ROE. A median share granted counts only decisions that state both the amount asked and the amount granted.</p>
<h2>Topic labels and summaries</h2>
<ul>
<li>A decision gets a topic label, such as "Multi-year rate plan" or "Storm and wildfire costs", only when the case asked for, settled, ruled on or declined something on that topic in a document we link. A passing mention is not enough. {tagged} decisions carry at least one label.</li>
<li>Large decisions from 2024 on (an ask of $100M or more, or a grant of $75M or more) have a short summary in our own words, written from the order, the commission's release or the settlement. {summ} decisions have one.</li>
</ul>
<h2>Pending cases and predicted ROE</h2>
<p>The calendar lists cases filed and not yet decided, with the expected decision date from the procedural schedule or the legal deadline. The predicted ROE is a simple, transparent estimate, not advice. It averages up to three parts: the median allowed ROE of the five most recent decisions for the same state and service (falling back to the whole state, then the national figure, when there are fewer than three); the utility's requested ROE less the typical cut in that group; and the median of staff and intervenor recommendations once they are filed. The range is the middle half of past allowed ROEs in that group. We make no prediction for city-owned or member-owned utilities, whose rates are not set with an ROE. We keep each first estimate unchanged and will publish how close it came.</p>
<h2>Commissioners</h2>
<p>Commissioner rosters come from Ballotpedia's chart of state executive officers and the commissions' own pages, and are re-checked monthly. A commissioner's party is shown only where an official source states it.</p>
<h2>Corrections and updates</h2>
<p>We add decisions as commissions issue them, and the date of the last update is at the foot of every page. If you spot an error, write to us with the docket number and we will check it against the order. Corrections go into the next update.</p>
<h2>Using the data</h2>
<p>The full database is free to download as a <a href="{root}downloads/us-rate-case-decisions.csv">CSV of decisions</a>, a <a href="{root}downloads/us-pending-rate-cases.csv">CSV of pending cases</a> and an <a href="{root}downloads/docket-and-dollar-database.xlsx">Excel workbook</a>. It is free to use and quote with credit and a link to Docket &amp; Dollar. Please ask us before republishing the database, or a large part of it, or using it in a paid product.</p>
<p>This site is for information only and is not investment, legal or regulatory advice. Always rely on the official order before making a decision.</p>"""
    title = "Methodology: how Docket & Dollar is built | Docket & Dollar"
    desc = "How Docket & Dollar compiles US utility rate case data: sources, what each figure means, how rows are checked against commission orders, and how to report an error."
    canon = site + "methodology/"
    org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    ld = seo_meta._ld({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Docket & Dollar", "item": site},
                                                                       {"@type": "ListItem", "position": 2, "name": "Methodology", "item": canon}]},
                      {"@type": "WebPage", "name": "How Docket & Dollar is built", "url": canon, "description": desc, "dateModified": updated, "publisher": org, "author": org})
    out = seo_pages._shell(html, title, desc, canon, make_nav(root, "methodology"), root + ix, body, signup_url, root, ix, ld=ld)
    d_ = os.path.join(docs, "methodology"); os.makedirs(d_, exist_ok=True)
    open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out)
    return [canon]

def llms(docs, site, dec, cal, updated):
    t = f"""# Docket & Dollar

> Free database of US electric and gas utility rate case decisions: revenue asked and granted, return on equity (ROE) asked and allowed, equity ratios and outcomes, each figure linked to the commission order or other document it comes from. Also pending cases, state commission scorecards and commissioners.

{len(dec):,} decisions and {len(cal)} pending cases as of {updated}. Published by Docket & Dollar. Free to use and quote with credit and a link to {site}; please ask before republishing the database or a large part of it.

## Main pages
- [Decisions]({site}decisions/): every decision in one table, with ROE charts
- [Rate case calendar]({site}calendar/): pending cases, expected decision dates and predicted ROE
- [States]({site}states/): scorecards, how commissions compare and commissioners
- [Utilities]({site}utilities/): each utility's rate case history
- [Methodology]({site}methodology/): sources, definitions and how rows are checked

## Downloads
- [Decisions, CSV]({site}downloads/us-rate-case-decisions.csv)
- [Pending cases, CSV]({site}downloads/us-pending-rate-cases.csv)
- [Full database, Excel]({site}downloads/docket-and-dollar-database.xlsx)
"""
    open(os.path.join(docs, "llms.txt"), "w", encoding="utf-8").write(t)

def _main_hash(path):
    s = open(path, encoding="utf-8").read()
    i, j = s.find("<main"), s.rfind("</main>")
    s = s[i:j] if i >= 0 and j > i else s
    s = re.sub(r"Last updated [A-Z][a-z]+ \d+, \d{4}", "", s)
    s = re.sub(r"\?v=[0-9a-f]+", "", s)
    return hashlib.sha256(s.encode()).hexdigest()[:16]

def sitemap(root_dir, docs, site, urls, updated, seed):
    """lastmod per page: the date its main content last changed, kept in data/page_dates.json.
    seed(url) gives the first date for a page not yet in the file."""
    fn = os.path.join(root_dir, "data", "page_dates.json")
    old = json.load(open(fn)) if os.path.exists(fn) else {}
    new = {}
    for u in urls:
        rel = u[len(site):]
        h = _main_hash(os.path.join(docs, rel, "index.html"))
        if u in old and old[u][0] == h: new[u] = old[u]
        elif u in old: new[u] = [h, updated]
        else: new[u] = [h, seed(u)]
    json.dump(new, open(fn, "w"), indent=0, sort_keys=True)
    open(os.path.join(docs, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc><lastmod>{new[u][1]}</lastmod></url>" for u in urls) + "</urlset>\n")
