"""Search engine extras: structured data, one h1 per page, and the shared data script."""
import hashlib, json, os, re

# First heading of each main page; it becomes that page's h1.
HEAD = {"calendar": "Rate case calendar", "decisions": "Decisions", "states": "State scorecards and map",
        "utilities": "Utilities", "tools": "Rate case planner: what would we get here?"}

def _ld(*items):
    return "\n".join('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **i}, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for i in items)

def _trail(site, *steps):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": name, "item": url}
            for n, (name, url) in enumerate([("Docket & Dollar", site), *steps], 1)]}

def _upd():
    from settings import UPDATED
    return UPDATED

def page(html, slug, title, desc, canon, site):
    """Structured data for a main page, and its own h1."""
    org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    if slug == "home":
        ld = _ld({"@type": "WebSite", "name": "Docket & Dollar", "alternateName": ["Docket and Dollar", "docketanddollar.com"], "url": site, "publisher": org}, org,
                 {"@type": "Dataset", "name": "Docket & Dollar US rate case database", "description": "US electric and gas utility rate case decisions and pending cases: revenue asked and granted, ROE asked and allowed, equity ratios and outcomes, each linked to its source.",
                  "url": site, "isAccessibleForFree": True, "license": site + "#data-terms", "creator": org, "publisher": org, "dateModified": _upd(), "spatialCoverage": "United States",
                  "keywords": ["rate case", "allowed ROE", "return on equity", "utility regulation", "public utility commission"],
                  "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": site + "downloads/us-rate-case-decisions.csv"},
                                   {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": site + "downloads/us-pending-rate-cases.csv"},
                                   {"@type": "DataDownload", "encodingFormat": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "contentUrl": site + "downloads/docket-and-dollar-database.xlsx"}]})
    else:
        items = [_trail(site, (title.split(" | ")[0], canon))]
        if slug in ("decisions", "calendar"):
            f = "us-rate-case-decisions.csv" if slug == "decisions" else "us-pending-rate-cases.csv"
            items.append({"@type": "Dataset", "name": title.split(" | ")[0], "description": desc, "url": canon, "isAccessibleForFree": True, "license": site + "#data-terms", "creator": org, "publisher": org, "dateModified": _upd(),
                          "spatialCoverage": "United States", "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": site + "downloads/" + f}]})
        ld = _ld(*items)
        a = f"<h2>{HEAD[slug]}</h2>"
        assert html.count(a) == 1, ("h1 heading not found", slug)
        html = re.sub(r"<h1>(Free US utility rate case data[^<]*)</h1>", r"<p>\1</p>", html, count=1)
        html = html.replace(a, f'<h1 class="ph">{HEAD[slug]}</h1>')
    return html.replace("__LD__", ld)

def crumbs(title, canon):
    """Breadcrumbs for a utility or state page, e.g. .../utilities/aep-texas/."""
    site, kind, _ = re.match(r"(https?://[^/]+/)(\w+)/([^/]+)/$", canon).groups()
    name = re.split(r" (?:utility )?rate cases", title)[0]
    return _ld(_trail(site, (kind.capitalize(), f"{site}{kind}/"), (name, canon)))

def move_data(out, docs, root):
    """Move the big data script, identical on every main page, to docs/assets/data.js."""
    i = re.search(r"<script>\s*\{\s*const DEC=", out).start()
    j = out.index("</script>", i)
    js = out[i + len("<script>"):j]
    os.makedirs(os.path.join(docs, "assets"), exist_ok=True)
    open(os.path.join(docs, "assets", "data.js"), "w", encoding="utf-8").write(js)
    v = hashlib.sha256(js.encode()).hexdigest()[:10]   # new address whenever the data changes, so nobody sees an old copy
    return out[:i] + f'<script src="{root}assets/data.js?v={v}">' + out[j:]

def settle_signup(out, slug):
    """Put the email sign-up box where the page shows it, so nothing jumps while the page loads."""
    m = re.search(r'<section class="band signup" id="email".*?</section>\n?', out, re.S)
    assert m, "settle_signup: sign-up box not found"
    box = m.group(0)
    if "bh-embed" in box or "<iframe" in box:
        box = box.replace('<form id="sform" novalidate>', '<form id="sform" novalidate hidden>').replace('<p class="msg" id="smsg" role="status">', '<p class="msg" id="smsg" role="status" hidden>')
    if slug == "home": return out[:m.start()] + box + out[m.end():]
    out = out[:m.start()] + out[m.end():]
    i = out.index("</main>", out.index('<main id="home"'))
    return out[:i] + box + out[i:]

def park_hidden(out, slug):
    """Every main page is built from one template. The sections that belong to other pages are parked as inert
    script text, so crawlers read only this page's content; a one-line script puts them back in place for the page's tools."""
    def park(m):
        if set(m.group(1).split()) & {slug, "all"}: return m.group(0)
        assert "<script" not in m.group(0), ("script inside a parked section", m.group(0)[:80])
        return '<script type="text/html" class="px">' + m.group(0) + "</script>"
    out, n = re.subn(r'<section\b[^>]*\bdata-pg="([^"]*)"[^>]*>.*?</section>', park, out, flags=re.S)
    assert n > 10, ("park_hidden: sections not found", slug, n)
    i = re.search(r"<script>\s*\{\s*const DEC=", out).start()
    return out[:i] + "<script>document.querySelectorAll('script.px').forEach(s=>{s.outerHTML=s.textContent})</script>\n" + out[i:]
