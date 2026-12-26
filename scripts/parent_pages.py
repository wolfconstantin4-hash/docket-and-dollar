"""One page per parent company with two or more utilities: every decision of its utilities and its average allowed ROE."""
import os, re
import seo_pages as S, seo_meta, tickers
E = S.E

ALIAS = {"Southern Company Gas": "Southern Company", "PPL": "PPL Corp.", "NW Natural Holding": "NW Natural Holdings", "Unitil": "Unitil Corp.",
         "PNM Resources": "TXNM Energy", "WGL Holdings": "AltaGas", "PacifiCorp": "Berkshire Hathaway Energy", "Puget Holdings": "Puget Energy",
         "Black Hills Corp.": "Bright Horizon Energy", "NorthWestern Energy Group": "Bright Horizon Energy"}   # merger closed Nov 16, 2026
# A state business sold apart from the rest of its utility: (utility key, state) -> current parent.
STATE_OWNER = {("piedmont-natural-gas", "TN"): "Spire Inc."}   # Spire closed the purchase of Piedmont's Tennessee business in 2026 (Spire release)
SKIP = re.compile(r"cooperative|member-owned|^city |^town |^village |municipal|board of public utilities|utility district|university|authority|department|commission", re.I)
def canon(h):
    """One name per parent: drop a bracketed owner note, fold subsidiaries and old names into the current parent."""
    h = re.sub(r"\s*\(.*?\)", "", h or "").strip()
    return ALIAS.get(h, h)
_LATEST = {}
def _latest(dec):
    """The holding named on each utility's newest decision in each state: its owner now, unless CURRENT says otherwise."""
    for r in sorted(dec, key=lambda r: r["date"]): _LATEST[(r["ukey"], r["state"])] = r["holding"]
def owner(r):
    k = (r["ukey"], r["state"])
    return canon(STATE_OWNER.get(k) or tickers.CURRENT.get(r["ukey"]) or _LATEST.get(k) or r["holding"])
def _poss(h): return E(h) + ("'" if h.endswith("s") and not h.endswith("Gas") else "'s")

OLD_SLUGS = {"black-hills-corp": "bright-horizon-energy"}   # old parent addresses that forward

def parents(dec):
    """Parent companies that get a page: two or more utilities."""
    _latest(dec); P = {}
    for r in dec:
        h = owner(r)
        if h and not SKIP.search(h): P.setdefault(h, set()).add(r["ukey"])
    return {h for h, ks in P.items() if len(ks) >= 2}

def build(html, docs, dec, cal, coms, make_nav, site, signup_url, ix, updated, only=None):
    root = "../../"; urls = []
    sn = {c["code"]: c["state"] for c in coms}
    dec = [dict(r, _sn=sn.get(r["state"], r["state"])) for r in dec]
    P = {}
    for r in dec:
        h = owner(r)
        if h and not SKIP.search(h): P.setdefault(h, []).append(r)
    for h, rows in P.items():
        if only and h not in only: continue
        if len({r["ukey"] for r in rows}) < 2: continue
        rows = sorted(rows, key=lambda r: r["date"], reverse=True); slug = S._slug(h)
        U = {}
        for r in rows: U.setdefault(r["ukey"], []).append(r)
        states = sorted({r["_sn"] for r in rows}); first = min(r["date"] for r in rows)[:4]
        tk = next((tickers.TICKERS[x][0] for x in [h] + sorted({r["holding"] for r in rows} | set(tickers.TICKERS)) if x in tickers.TICKERS and canon(x) == h), "")
        figs, roe = S._figs(rows)
        # utilities table
        ut = []
        for k, rs in sorted(U.items(), key=lambda kv: -len(kv[1])):
            nm = re.sub(r"\s*\(.*?\)", "", rs[0]["utility"]).strip(); last = rs[0]
            ut.append(f'<tr><td><a href="{root}utilities/{k}/{ix}">{E(nm)}</a></td><td>{E(", ".join(sorted({r["state"] for r in rs})))}</td>'
                      f'<td class="n">{len(rs)}</td><td>{S._d(last["date"])}</td><td class="n">{S._p(last["appr_roe"])}</td><td class="n">{S._p(S._avg([r["appr_roe"] for r in rs]))}</td></tr>')
        # by year
        yrs = sorted({r["date"][:4] for r in rows if r["appr_roe"] is not None}, reverse=True)
        yt = "".join(f'<tr><td>{y}</td><td class="n"><b>{S._p(S._avg([r["appr_roe"] for r in rows if r["date"][:4] == y]))}</b><small>{S._pl(sum(1 for r in rows if r["date"][:4] == y and r["appr_roe"] is not None), "decision")}</small></td></tr>' for y in yrs)
        last = rows[0]
        brief = (f'We track {S._pl(len(rows), "rate case decision")} for {_poss(h)} {len(U)} utilities in {S._pl(len(states), "state")} since {first}.'
                 + (f" Across the decisions that set one, the average allowed return on equity (ROE) is {S._p(roe)}." if roe is not None else "")
                 + f' The most recent came on {S._d(last["date"])}, for {E(re.sub(r"\s*\(.*?\)", "", last["utility"]).strip())} in {E(last["_sn"])}'
                 + (f', with an allowed ROE of {S._p(last["appr_roe"])}' if last["appr_roe"] is not None else "") + ".")
        pc = [c for c in cal if c.get("holding") == h]
        press = sum(1 for r in rows if r.get("src_type") == "press")
        body = (f'<p class="crumb"><a href="{root}utilities/{ix}">Utilities</a></p><h1>{E(h)} rate cases</h1>'
                f'<p class="sub">Parent company{" (" + E(tk) + ")" if tk else ""} · {S._pl(len(U), "utility").replace("utilitys", "utilities")} · {", ".join(f"<a href=\"{root}states/{S._slug(s)}/{ix}\">{E(s)}</a>" for s in states)}</p>'
                f'{figs}<h2>In brief</h2><p>{brief}</p>'
                f'<h2>Its utilities</h2><div class="scroll"><table class="pt"><thead><tr><th>Utility</th><th>State</th><th class="n">Decisions</th><th>Latest decision</th><th class="n">Latest allowed ROE</th><th class="n">Average allowed ROE</th></tr></thead><tbody>{"".join(ut)}</tbody></table></div>'
                f'<h2>Average allowed ROE by year</h2><div class="scroll"><table class="pt py"><thead><tr><th>Year</th><th class="n">{E(h)}</th></tr></thead><tbody>{yt}</tbody></table></div>'
                f'<p class="fn"><small>Simple average of the ROE allowed in each decision that sets one. Utilities sold to another owner are listed under their current parent. {press} of these {len(rows)} decisions rest on a source other than the commission\'s own documents and are labeled below. <a href="{root}allowed-roe/{ix}">US average allowed ROE by year</a> · <a href="{root}methodology/{ix}">How the data is built</a></small></p>'
                f'<h2>Rate case decisions</h2>{S._dec_table(rows, root, ix)}{S._pend(pc, root, ix)}')
        title = f"{h} rate cases: allowed ROE by utility | Docket & Dollar"
        desc = f"{h}{' (' + tk + ')' if tk else ''} rate case history: {len(rows)} decisions for {len(U)} utilities since {first}" + (f", average allowed ROE {S._p(roe)}" if roe is not None else "") + ". Free, with links to each source."
        url = f"{site}parents/{slug}/"
        ld = seo_meta._ld(seo_meta._trail(site, ("Utilities", site + "utilities/"), (h, url)))
        out = S._shell(html, title, desc, url, make_nav(root, "utilities"), root + ix, body, signup_url, root, ix, ld=ld)
        out = out.replace("</style>\n</head>", ".seo .pt td,.seo .pt th{padding:10px 12px}.seo .py{max-width:420px}.seo .py td b{font-size:18px}.seo .fn{margin-top:10px;color:var(--mute)}@media(max-width:600px){.seo .pt td,.seo .pt th{padding:8px 5px;font-size:13px}.seo .pt td:nth-child(2){white-space:nowrap}.seo .pt:not(.py) td:nth-child(4),.seo .pt:not(.py) th:nth-child(4),.seo .pt:not(.py) td:nth-child(5),.seo .pt:not(.py) th:nth-child(5){display:none}}</style>\n</head>", 1)
        d_ = os.path.join(docs, "parents", slug); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out); urls.append(url)
    for old, new in OLD_SLUGS.items():
        d_ = os.path.join(docs, "parents", old); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(
            f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{site}parents/{new}/">'
            f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../{new}/{ix}"></head>'
            f'<body><p>This page has moved to <a href="../{new}/{ix}">{site}parents/{new}/</a>.</p></body></html>\n')
    return urls
