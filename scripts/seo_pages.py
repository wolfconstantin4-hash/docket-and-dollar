"""One static page per utility and per state, readable without scripts, for search engines.
Called from build.py. Pages: utilities/<key>/ and states/<state-name>/."""
import os, re, html as H, statistics, datetime
import seo_meta

def _slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def _d(s):
    try: d = datetime.date.fromisoformat(s); return f"{d:%b} {d.day}, {d.year}"
    except Exception: return s or "–"
def _ym(s):
    m = re.match(r"^(\d{4})-(\d{2})$", s or "")
    return datetime.date(int(m.group(1)), int(m.group(2)), 1).strftime("%b %Y") if m else s
def _m(v): return "–" if v is None else (f"{v:,.1f}" if v < 100 else f"{v:,.0f}")
def _dm(v): return "–" if v is None else ("-$" if v < 0 else "$") + _m(abs(v)) + "M"
def _p(v): return "–" if v is None else f"{v:.2f}%"
def _avg(xs): xs = [x for x in xs if x is not None]; return sum(xs) / len(xs) if xs else None
def _med(xs): xs = [x for x in xs if x is not None]; return statistics.median(xs) if xs else None
E = H.escape
PARENTS = set()  # parent companies with their own page

def _shell(html, title, desc, canon, nav, home, body, signup_url, root, ix, ld=None):
    head = html[:html.index("</head>")]
    head = (head.replace("__TITLE__", E(title)).replace("__DESC__", E(desc)).replace("__CANON__", canon)
                .replace("__PAGECSS__", "main#none").replace("__LD__", ld if ld is not None else seo_meta.crumbs(title, canon)).replace("__ROOT__", root).replace("__IX__", ix))
    head += "<style>.seo h1{margin:6px 0 4px}.seo .sub{color:var(--mute);margin:0 0 18px}.seo h2{margin-top:40px}.seo td small{display:block;color:var(--mute)}.seo .crumb{font-size:14px;margin:0 0 6px}.seo .crumb a{color:var(--mute)}.seo ul.cols{columns:3 220px;padding-left:18px}</style>\n</head>\n"
    hdr = html[html.index('<header class="top">'):html.index("</header>") + 9].replace("__NAV__", nav).replace("__HOME__", home)
    ebar = ('<div class="ebar" id="ebar"><div class="wrap"><p><b>Free weekly rate case email</b><span>: new decisions, filings and ROEs every Monday</span></p>'
            f'<a class="ebtn" href="{E(signup_url)}" rel="noopener">Sign up free</a></div></div>')
    foot = html[html.index("<footer>"):html.index("</footer>") + 9]
    i = html.index("<script>document.querySelectorAll('.dd')"); dd = html[i:html.index("</script>", i) + 9]
    return (head + '<body data-page="seo">\n' + ebar + "\n" + hdr + '\n<main class="seo"><section class="band"><div class="wrap">\n' + body +
            "\n</div></section></main>\n" + foot.replace("__ROOT__", root).replace("__IX__", ix) + "\n" + dd + "\n</body>\n</html>\n")

def _dec_table(rows, root, ix, show_utility=True, show_state=True):
    hd = "<th>Date</th>" + ("<th>Utility</th>" if show_utility else "") + ("<th>State</th>" if show_state else "") + \
         '<th>Service</th><th class="n">Asked $M</th><th class="n">Granted $M</th><th class="n">ROE asked / allowed</th><th class="n">Equity</th><th>Outcome</th><th>Docket and source</th>'
    out = []
    for r in sorted(rows, key=lambda r: r["date"], reverse=True):
        roe = f'{_p(r["req_roe"]) if r["req_roe"] is not None else "–"} / {_p(r["appr_roe"]) if r["appr_roe"] is not None else "–"}'
        eq = _p(r["appr_eq"]).replace(".00%", "%") if r.get("appr_eq") is not None else "–"
        src = f'<a href="{E(r["url"])}" rel="noopener">{E(r["src"])}</a>' if r.get("url") else E(r.get("src") or "–")
        ver = f" <small>Source: {E(r.get('src_kind', ''))}, not yet confirmed by the commission's order</small>" if r.get("src_type") == "press" else ""
        out.append("<tr><td>" + _d(r["date"]) + "</td>" +
                   (f'<td><a href="{root}utilities/{r["ukey"]}/{ix}">{E(r["utility"])}</a></td>' if show_utility else "") +
                   (f'<td><a href="{root}states/{_slug(r["_sn"])}/{ix}">{E(r["_sn"])}</a></td>' if show_state else "") +
                   f'<td>{E(r["service"])}</td><td class="n">{_m(r["req_rev"])}</td><td class="n">{_m(r["appr_rev"])}{"<small>Rate cut</small>" if r["appr_rev"] is not None and r["appr_rev"] < 0 else ""}</td><td class="n">{roe}</td><td class="n">{eq}</td>'
                   f'<td>{E(r["outcome"] or "–")}{"<small>Project step</small>" if "Project step" in (r.get("tags") or []) else ""}</td><td>{E(r["docket"] or "–")}<small>{src}{ver}</small></td></tr>')
    return f'<div class="scroll"><table class="stack"><thead><tr>{hd}</tr></thead><tbody>{"".join(out)}</tbody></table></div>'

def _pend(cal, root, ix):
    if not cal: return ""
    li = "".join(f'<li><b>{E(c["utility"])}</b> ({E(c["service"])}, {E(c["state"])}): '
                 f'{_dm(c["req_rev"]) + " a year requested" if c.get("req_rev") is not None else "amount not stated"}'
                 f'{", ROE " + _p(c["req_roe"]) + " requested" if c.get("req_roe") is not None else ""}; filed {_d(c.get("filed"))}. {E(c.get("due_note") or "")}</li>' for c in cal)
    return f'<h2>Pending rate cases</h2><ul>{li}</ul><p><a href="{root}calendar/{ix}">Full rate case calendar &rarr;</a></p>'

def _figs(rows):
    roe = _avg([r["appr_roe"] for r in rows]); sh = _med([r.get("share") for r in rows])
    _shr = [r for r in rows if r.get("share") is not None]
    if len(_shr) == 1:
        _y = _shr[0]["date"][:4]
        shs = (f"in its {_y} decision, the only one with both amounts" if sh < 0 else f"of the request granted in its {_y} decision, the only one with both amounts")
    else:
        shs = "typical result where both amounts are stated" if sh is not None and sh < 0 else "of requested revenue granted (median)"
    return (f'<div class="figs" style="max-width:720px"><div><span class="big">{_p(roe) if roe is not None else "–"}</span><small>average allowed ROE</small></div>'
            f'<div><span class="big">{"–" if sh is None else "Rate cut" if sh < 0 else str(round(sh)) + "%"}</span><small>{shs}</small></div>'
            f'<div><span class="big">{len(rows)}</span><small>{"decision" if len(rows) == 1 else "decisions"} tracked</small></div></div>'), roe

def _pl(n, w): return f"{n} {w}" if n == 1 else f"{n} {w}s"
def _bm(v):
    """Money for running text: under $1M in whole dollars, so small amounts don't read as $0.0M."""
    if v is None: return "–"
    if abs(v) < 1: return ("-$" if v < 0 else "$") + f"{round(abs(v) * 1e6):,}"
    return _dm(v)
def _brief(rows, name, pc):
    """A short plain-English summary of a utility's record, from the figures shown on the page."""
    last = rows[0]; nm = E(name); out = []
    a, g = last["req_rev"], last["appr_rev"]
    s = f"The most recent decision we track came on {_d(last['date'])}, in {"an" if last['service'].lower()[0] in "aeiou" else "a"} {last['service'].lower()} case in {E(last['_sn'])}"
    if g == 0 and a is not None and a > 0:
        s += f": {nm} asked for {_bm(a)} a year and got no change in revenue"
    elif g is not None and g < 0:
        s += f": revenue was cut by {_bm(abs(g))} a year" + (f", after {nm} had asked for {_bm(a)}" if a is not None and a > 0 else "")
    elif g is not None and a is not None and a > 0:
        s += f": {nm} asked for {_bm(a)} a year and was granted {_bm(g)}, or {round(g / a * 100)}% of the request"
    elif g is not None and g == 0:
        s += f": {nm} got no change in revenue"
    elif g is not None:
        s += f": {nm} was granted {_bm(g)} a year"
    elif a is not None:
        s += f": {nm} asked for {_bm(a)} a year; the source does not state the amount granted"
    elif last["appr_roe"] is None:
        s += "; the source does not state the amounts asked or granted"
    if last["appr_roe"] is not None:
        s += f". The allowed ROE was {_p(last['appr_roe'])}" + (f", against {_p(last['req_roe'])} requested" if last["req_roe"] is not None else "")
    s += "."
    if last["outcome"] in ("Settled", "Partly settled", "Fully litigated"):
        s += {"Settled": " The case was settled.", "Partly settled": " The case was partly settled.", "Fully litigated": " The case was fully litigated."}[last["outcome"]]
    if last.get("src_type") == "press":
        _k = last.get('src_kind') or 'non-commission source'
        _k = _doc(_k); s += f" This decision rests on {'an' if _k[0] in 'aeiou' else 'a'} {E(_k)} and is not yet confirmed by the commission's order."
    out.append(s)
    if len(rows) > 1:
        roes = [r["appr_roe"] for r in rows if r["appr_roe"] is not None]
        shs = [r["share"] for r in rows if r.get("share") is not None]
        first = min(r["date"] for r in rows)[:4]
        t = f"Across the {len(rows)} {nm} decisions we track since {first}"
        bits = []
        if len(roes) > 1: bits.append(f"the allowed ROE was {_p(roes[0])} each time one was set" if _p(min(roes)) == _p(max(roes)) else f"the allowed ROE averaged {_p(_avg(roes))}, ranging from {_p(min(roes))} to {_p(max(roes))}")
        elif len(roes) == 1: bits.append(f"one set an ROE, at {_p(roes[0])}")
        if len(shs) > 1 and _med(shs) >= 0: bits.append(f"the median share of the requested increase granted was {round(_med(shs))}%")
        st = sum(1 for r in rows if r["outcome"] in ("Settled", "Partly settled"))
        known = sum(1 for r in rows if r["outcome"] in ("Settled", "Partly settled", "Fully litigated"))
        if known == 1: bits.append("the one with a stated outcome was " + ("settled in whole or in part" if st else "not settled"))
        elif known == 2 and st == 2: bits.append("both with a stated outcome were settled in whole or in part")
        elif known: bits.append(f"none of the {known} with a stated outcome was settled" if st == 0 else
                              (f"all {known} with a stated outcome were settled in whole or in part" if st == known and known > 1 else
                               f"{st} of {known} with a stated outcome {'was' if st == 1 else 'were'} settled in whole or in part"))
        if bits: out.append(t + ", " + (", and ".join([", ".join(bits[:-1]), bits[-1]]) if len(bits) > 1 else bits[0]) + ".")
    for c in pc[:2]:
        due = c.get("due")
        out.append(f"{'An' if c['service'].lower()[0] in 'aeiou' else 'A'} {c['service'].lower()} case in {E(c['state'])} is pending" + (f", asking for {_bm(c['req_rev'])} a year" if c.get("req_rev") is not None else "")
                   + (f", with a decision expected by {_d(due) if len(due) == 10 else _ym(due)}" if due else "") + ".")
    iss = last.get("issues") or []
    li = ""
    if iss:
        src = last.get("sum_src")
        li = ("<h3>What the latest decision covered</h3><ul>" + "".join(f"<li>{E(i)}</li>" for i in iss) + "</ul>"
              + f'<p><small>Written by Docket &amp; Dollar from the <a href="{E(src[1] if src else last["url"])}" rel="noopener">{E(src[0]) if src else "cited source"}</a>.</small></p>')
    return '<h2>In brief</h2><p>' + " ".join(out) + "</p>" + li

def _state_brief(rows, st, pc):
    """A short plain-English summary of a state's record, from the figures shown on the page."""
    if not rows: return ""
    rows = sorted(rows, key=lambda r: r["date"], reverse=True); last = rows[0]; first = min(r["date"] for r in rows)[:4]
    out = [f"We track {_pl(len(rows), 'electric and gas rate case decision')} in {'the ' if st == 'District of Columbia' else ''}{E(st)} since {first}."]
    roes = [r["appr_roe"] for r in rows if r["appr_roe"] is not None]
    if len(roes) == 1: out.append(f"One of them set a return on equity (ROE), at {_p(roes[0])}.")
    elif roes:
        by = [(n, [r["appr_roe"] for r in rows if r["service"] == s and r["appr_roe"] is not None]) for s, n in (("Electric", "electric"), ("Gas", "gas"))]
        parts = [f"{_p(_avg(v))} in {n} cases ({_pl(len(v), 'decision')})" for n, v in by if v]
        out.append(f"The average allowed return on equity (ROE) is {_p(_avg(roes))}" + (f": {' and '.join(parts)}" if len(parts) == 2 else f", from {_pl(len(roes), 'decision')} that set one") + ".")
    shs = [r["share"] for r in rows if r.get("share") is not None]
    if len(shs) > 1 and _med(shs) >= 0: out.append(f"Utilities were granted a median {round(_med(shs))}% of the increase they asked for.")
    a, g = last["req_rev"], last["appr_rev"]; s = f"The most recent decision came on {_d(last['date'])}: {E(re.sub(r'\s*\(.*?\)', '', last['utility']).strip())} ({last['service'].lower()})"
    if g is None: s += "; the source does not state the amount granted"
    elif g == 0: s += " got no change in revenue"
    elif g < 0: s += f" had its revenue cut by {_bm(abs(g))} a year"
    else: s += f" was granted {_bm(g)} a year" + (f" of the {_bm(a)} it asked for" if a is not None and a > 0 else "")
    if last["appr_roe"] is not None: s += f", with an allowed ROE of {_p(last['appr_roe'])}"
    if last.get("src_type") == "press": _k = _doc(last.get("src_kind") or "non-commission source"); s += ". This rests on " + ("an " if _k[0] in "aeiou" else "a ") + E(_k) + " and is not yet confirmed by the commission's order"
    out.append(s + ".")
    if pc: out.append(f"{_pl(len(pc), 'rate case')} {'is' if len(pc) == 1 else 'are'} pending.")
    return "<h2>In brief</h2><p>" + " ".join(out) + "</p>"

def _doc(k):
    """Source kinds that name a party, not a document, get "'s document"."""
    return k + "'s document" if k in ("consumer advocate", "advocacy group") else k

def _seat(p):
    if p["name"] == "Vacant": return "Seat vacant"
    b = p.get("by") or ""
    if not b: return f'Elected, {p["party"]}' if p["party"] in ("Republican", "Democrat") else "–"
    if b.startswith("Elected by "): return b
    if re.fullmatch(r"(SC|Virginia) General Assembly", b): return "Elected by the " + b
    t = b if b.startswith("Appointed") else ("Appointed " + b[0].lower() + b[1:] if b.startswith("Jointly") else "Appointed by " + b)
    return t + (f' ({p["by_party"]})' if p.get("by_party") else "")

def build(html, docs, dec, cal, coms, make_nav, site_url, signup_url, ix):
    sn = {c["code"]: c["state"] for c in coms}
    for r in dec: r["_sn"] = sn.get(r["state"], r["state"])
    root = "../../"; home = root + ix; urls = []
    # utilities
    U = {}
    for r in dec: U.setdefault(r["ukey"], []).append(r)
    for k, rows in U.items():
        rows = sorted(rows, key=lambda r: r["date"], reverse=True); name = re.sub(r"\s*\(.*?\)", "", rows[0]["utility"]).strip(); hold = __import__("tickers").CURRENT.get(k, rows[0]["holding"])
        states = sorted({r["_sn"] for r in rows}); first = min(r["date"] for r in rows)[:4]
        figs, roe = _figs(rows); last = rows[0]
        lastt = (f'Latest decision: {_d(last["date"])}, {last["service"].lower()}, {last["_sn"]}'
                 + (f', allowed ROE {_p(last["appr_roe"])}' if last["appr_roe"] is not None else "")
                 + ("" if last["appr_rev"] is None else ", no change in revenue" if last["appr_rev"] == 0 else f', {_bm(last["appr_rev"])} granted')
                 + (f' of {_bm(last["req_rev"])} asked' if last["appr_rev"] and last["req_rev"] is not None else "") + ".")
        title = f"{name} rate cases: allowed ROE and decisions | Docket & Dollar"
        desc = (f"{name} rate case history: {len(rows)} decision{'s' if len(rows) > 1 else ''} since {first}"
                + (f", average allowed ROE {_p(roe)}" if roe is not None else "") + f". {lastt} Free, with links to each source.")
        pc = [c for c in cal if _slug(re.sub(r"\s*\(.*?\)", "", c["utility"])) == k]
        body = (f'<p class="crumb"><a href="{root}utilities/{ix}">Utilities</a></p><h1>{E(name)}</h1>'
                f'<p class="sub">{(f'<a href="{root}parents/{_slug(__import__("parent_pages").canon(hold))}/{ix}">' + E(hold) + '</a>') if __import__("parent_pages").canon(hold) in PARENTS else E(hold)}{" (" + E(__import__("tickers").TICKERS[hold][0]) + ")" if hold in __import__("tickers").TICKERS else ""} · {", ".join(f"<a href=\"{root}states/{_slug(s)}/{ix}\">{E(s)}</a>" for s in states)}</p>{figs}{_brief(rows, name, pc)}'
                f'<h2>Rate case decisions</h2>{_dec_table(rows, root, ix, show_utility=len({r["utility"] for r in rows}) > 1, show_state=len(states) > 1)}{_pend(pc, root, ix)}'
                f'<p style="margin-top:28px"><a href="{root}utilities/{ix}#u-{k}">Open {E(name)} in the interactive database, with credit ratings &rarr;</a></p>')
        canon = f"{site_url}utilities/{k}/"
        d_ = os.path.join(docs, "utilities", k); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(_shell(html, title, desc, canon, make_nav(root, "utilities"), home, body, signup_url, root, ix))
        urls.append(canon)
    # states
    for c in coms:
        code, st = c["code"], c["state"]; rows = [r for r in dec if r["state"] == code]; s = _slug(st)
        figs, roe = _figs(rows) if rows else ("", None)
        ut = sorted({(re.sub(r"\s*\(.*?\)", "", r["utility"]).strip(), r["ukey"]) for r in rows})
        title = f"{st} utility rate cases, allowed ROE and commissioners | Docket & Dollar"
        desc = (f"{st} electric and gas rate cases: {len(rows)} decisions tracked"
                + (f", average allowed ROE {_p(roe)}" if roe is not None else "") + f", pending cases and the commissioners of the {c['name']}. Free, with links to each source.")
        ppl = "".join(f'<tr><td>{E(p["name"])}{" (chair)" if p["chair"] else ""}</td><td>{E(_seat(p))}</td><td>{E(("Term ends " + _d(p["end"])) if p.get("end") and re.match(r"^\d{4}-\d{2}-\d{2}$", p["end"]) else (("Term ends " + _ym(p["end"]) + (" (est.)" if p.get("end_est") else "")) if p.get("end") else "–"))}</td></tr>' for p in c["people"])
        body = (f'<p class="crumb"><a href="{root}states/{ix}">States</a></p><h1>{E(st)} utility rate cases</h1>'
                f'<p class="sub">{E(c["name"])} · {E(c["sel"])} · {c["seats"]} seats · <a href="{E(c["web"])}" rel="noopener">commission website</a></p>'
                + (figs + _state_brief(rows, st, [k for k in cal if k["state"] == code]) + f'<h2>Rate case decisions</h2>{_dec_table(rows, root, ix, show_state=False)}' if rows else "<p>No decisions in our database yet for this state.</p>")
                + _pend([k for k in cal if k["state"] == code], root, ix)
                + (f'<h2>Utilities</h2><ul class="cols">{"".join(f"<li><a href=\"{root}utilities/{k}/{ix}\">{E(n)}</a></li>" for n, k in ut)}</ul>' if ut else "")
                + f'<h2>Commissioners</h2><div class="scroll"><table class="stack"><thead><tr><th>Commissioner</th><th>How they got the seat</th><th>Term</th></tr></thead><tbody>{ppl}</tbody></table></div>'
                + f'<p style="margin-top:28px"><a href="{root}states/{ix}#s-{code}">Open the {E(st)} scorecard in the interactive database &rarr;</a></p>')
        canon = f"{site_url}states/{s}/"
        d_ = os.path.join(docs, "states", s); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(_shell(html, title, desc, canon, make_nav(root, "states"), home, body, signup_url, root, ix))
        urls.append(canon)
    for r in dec: r.pop("_sn", None)
    return urls
