"""Publications: /publications/ lists them, /publications/<slug>/ shows each one as a readable page with its PDF and the email sign-up beside it."""
import os, re, html as H, datetime
import seo_pages as S, seo_meta
E = H.escape

COLORS = {"#1a1a19": "var(--ink)", "#5c5b57": "var(--mute)", "#2a78d6": "var(--red)", "#c3c2b7": "var(--water)", "#a9a89f": "var(--mute)",
          "#e6e5e0": "var(--line)", "#e4eefa": "var(--soft)", "#fff": "var(--bg)"}

def _svg(path):
    """A figure inlined with the site's colors; its white background and file metadata are dropped."""
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"<metadata>.*?</metadata>", "", s, flags=re.S)
    s = re.sub(r'\s*xmlns:c2pa="[^"]*"', "", s)
    s = re.sub(r'<rect x="0" y="0" width="\d+" height="\d+" fill="#fff"/>', "", s, count=1)
    s = re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,6})"', lambda m: f'style="{m.group(1)}:{COLORS.get(m.group(2).lower(), m.group(2))}"', s)
    s = s.replace('font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif"', 'font-family="inherit"')
    return s

def _inline(t):
    t = E(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}" rel="noopener">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<i>\1</i>", t)
    return t

def md(text, folder, skip_head=True):
    """The small Markdown subset the publications use: headings, paragraphs, lists, tables, quotes, figures with captions."""
    lines = text.split("\n"); out = []; i = 0
    if skip_head:   # title, subtitle and date line are written by the page itself
        i = next(k for k, l in enumerate(lines) if l.startswith("Docket & Dollar ·")) + 1
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", l)
        if m:
            cap = ""
            j = i + 1
            while j < len(lines) and not lines[j].strip(): j += 1
            if j < len(lines) and re.match(r"^\*[^*].*\*$", lines[j].strip()): cap = lines[j].strip()[1:-1]; i = j
            f_ = os.path.join(folder, m.group(2)); nf = f_[:-4] + "-narrow.svg"
            pic = (f'<div class="pw">{_svg(f_)}</div><div class="pn">{_svg(nf)}</div>' if os.path.exists(nf) else _svg(f_))
            out.append(f'<figure class="pfig">{pic}' + (f"<figcaption>{_inline(cap)}</figcaption>" if cap else "") + "</figure>")
            i += 1; continue
        if l.startswith("### "): out.append(f"<h3>{_inline(l[4:])}</h3>"); i += 1; continue
        if l.startswith("## "):
            t = l[3:]; out.append(f'<h2 id="{S._slug(t)}">{_inline(t)}</h2>'); i += 1; continue
        if l.startswith("> "):
            out.append(f'<blockquote><p>{_inline(l[2:])}</p></blockquote>'); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells): rows.append(cells)
                i += 1
            hd = "".join(f"<th>{_inline(c)}</th>" for c in rows[0])
            bd = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="scroll"><table class="ptab"><thead><tr>{hd}</tr></thead><tbody>{bd}</tbody></table></div>'); continue
        if re.match(r"\d+\. ", l) or l.startswith("- "):
            tag = "ol" if l[0].isdigit() else "ul"; items = []
            while i < len(lines) and (re.match(r"\d+\. ", lines[i]) or lines[i].startswith("- ")):
                items.append(re.sub(r"^(\d+\. |- )", "", lines[i])); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + f"</{tag}>"); continue
        out.append(f"<p>{_inline(l)}</p>"); i += 1
    return "\n".join(out)

def _d(s): d = datetime.date.fromisoformat(s); return f"{d:%b} {d.day}, {d.year}"

CSS = (".seo .pwrap{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:48px;align-items:start}"
       ".seo .pbody{max-width:760px}.seo .pbody h2{margin-top:36px}.seo .pbody blockquote{margin:18px 0;padding:12px 18px;border-left:4px solid var(--red);background:var(--soft)}"
       ".seo .pfig{margin:24px 0}.seo .pfig svg{width:100%;height:auto;display:block}.seo .pfig figcaption{color:var(--mute);font-size:14px;margin-top:6px}"
       ".seo .ptab td,.seo .ptab th{padding:10px 12px;vertical-align:top}.seo .paside{position:sticky;top:90px;border:1px solid var(--line);padding:20px}"
       ".seo .paside h2{margin:0 0 8px;font-size:20px}.seo .paside p{margin:0 0 14px}.seo .pbtn{display:inline-block;background:var(--red);color:var(--redInk);padding:10px 16px;text-decoration:none;font-weight:600}"
       ".seo .pbtn.alt{background:none;color:var(--ink);border:1px solid var(--ink)}.seo .pmeta{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:0 0 24px}"
       ".seo .plist{list-style:none;padding:0;max-width:860px}.seo .plist li{border-top:1px solid var(--line);padding:22px 0}.seo .plist h2{margin:4px 0 6px;border:0;padding:0}.seo .plist small{color:var(--mute)}"
       ".seo .prel{columns:2 220px;padding-left:18px}"
       ".seo .pbody .scroll{margin-bottom:18px}.seo .pfig .pn{display:none}@media(max-width:640px){.seo .pfig .pw{display:none}.seo .pfig .pn{display:block}}"
       "@media(max-width:900px){.seo .pwrap{grid-template-columns:1fr;gap:24px}.seo .paside{position:static}}"
       "@media print{header.top,.ebar,footer,.paside,.pmeta{display:none!important}}")

def build(html, docs, data_root, pubs, make_nav, site, signup_url, ix, sn_by_code):
    urls = []; org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    # each publication
    for p in pubs:
        root = "../../"; slug = p["slug"]; url = f"{site}publications/{slug}/"
        pdf = f"{slug}.pdf"; folder = os.path.join(data_root, "publications", slug)
        body_md = open(os.path.join(folder, f"{slug}.md"), encoding="utf-8").read()
        rel = ""
        if p.get("related_states") or p.get("related_utils") or p.get("topic"):
            li = []
            if p.get("topic"): li.append(f'<li><a href="{root}decisions/{ix}?topic={H.escape(p["topic"]).replace(" ", "+")}#decisions">Every decision labeled &ldquo;{E(p["topic"])}&rdquo;</a></li>')
            li += [f'<li><a href="{root}states/{S._slug(s)}/{ix}">{E(s)} rate cases</a></li>' for s in p.get("related_states", [])]
            for k in p.get("related_utils", []):
                f_ = os.path.join(docs, "utilities", k, "index.html")
                if os.path.exists(f_):
                    nm = re.search(r"<h1>(.*?)</h1>", open(f_, encoding="utf-8").read()).group(1)
                    li.append(f'<li><a href="{root}utilities/{k}/{ix}">{nm}</a></li>')
            rel = f'<h2 id="related">Related data on Docket &amp; Dollar</h2><ul class="prel">{"".join(li)}</ul>'
        body = (f'<p class="crumb"><a href="{root}publications/{ix}">Publications</a></p><h1>{E(p["title"])}</h1>'
                f'<p class="sub">{E(p["sub"])}</p>'
                f'<div class="pmeta"><span>Docket &amp; Dollar · {E(p["kind"])} · Published {_d(p["date"])}</span>'
                f'<a class="pbtn" href="{pdf}" download>Download the PDF ({p["pages"]} pages)</a></div>'
                f'<div class="pwrap"><article class="pbody">{md(body_md, folder)}{rel}</article>'
                f'<aside class="paside"><h2>Get the next one by email</h2><p>New publications and a short weekly note on rate case decisions, filings and allowed ROEs. Free.</p>'
                f'<p><a class="pbtn" href="{E(signup_url)}" rel="noopener">Sign up free</a></p><p><a class="pbtn alt" href="{pdf}" download>Download the PDF</a></p></aside></div>')
        ld = seo_meta._ld(seo_meta._trail(site, ("Publications", site + "publications/"), (p["title"], url)),
                          {"@type": "Article", "headline": p["seo_title"], "description": p["desc"], "url": url, "mainEntityOfPage": url,
                           "datePublished": p["date"], "dateModified": p.get("modified", p["date"]), "author": org, "publisher": org,
                           "isAccessibleForFree": True, "inLanguage": "en-US", "image": site + "assets/og-image.png",
                           "associatedMedia": {"@type": "MediaObject", "encodingFormat": "application/pdf", "contentUrl": url + pdf}})
        out = S._shell(html, p["seo_title"] + " | Docket & Dollar", p["desc"], url, make_nav(root, "publications"), root + ix, body, signup_url, root, ix, ld=ld)
        out = out.replace("</style>\n</head>", CSS + "</style>\n</head>", 1).replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        d_ = os.path.join(docs, "publications", slug); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out); urls.append(url)
        # links back from the state and utility pages the publication names
        back = [os.path.join(docs, "states", S._slug(x)) for x in p.get("related_states", [])] + [os.path.join(docs, "utilities", k) for k in p.get("related_utils", [])]
        for b in back:
            f_ = os.path.join(b, "index.html")
            if not os.path.exists(f_): continue
            t = open(f_, encoding="utf-8").read()
            r = "../../"
            add = f'<p class="pubref">Read more: <a href="{r}publications/{slug}/{ix}">{E(p["title"])}</a>, {E(p["sub"][0].lower() + p["sub"][1:])}.</p>'
            if add not in t:
                t = t.replace("\n</div></section></main>", "\n" + add + "\n</div></section></main>", 1)
                open(f_, "w", encoding="utf-8").write(t)
        if not os.path.exists(os.path.join(d_, pdf)): raise SystemExit(f"Publication PDF missing: docs/publications/{slug}/{pdf}")
    # the list
    root = "../"; url = site + "publications/"
    li = "".join(f'<li><small>{E(p["kind"])} · {_d(p["date"])}</small><h2><a href="{p["slug"]}/{ix}">{E(p["title"])}</a></h2><p class="sub" style="margin:0 0 8px">{E(p["sub"])}</p>'
                 f'<p>{E(p["blurb"])}</p><p><a href="{p["slug"]}/{ix}">Read online</a> · <a href="{p["slug"]}/{p["slug"]}.pdf" download>PDF, {p["pages"]} pages</a></p></li>' for p in pubs)
    body = (f'<h1>Publications</h1><p class="sub">Primers and reports on US utility rate cases from Docket &amp; Dollar, free to read and download.</p>'
            f'<ul class="plist">{li}</ul><p>New publications go out in our <a href="{E(signup_url)}" rel="noopener">free weekly email</a>.</p>')
    ld = seo_meta._ld(seo_meta._trail(site, ("Publications", url)),
                      {"@type": "CollectionPage", "name": "Publications", "url": url, "publisher": org,
                       "hasPart": [{"@type": "Article", "headline": p["seo_title"], "url": f"{url}{p['slug']}/", "datePublished": p["date"]} for p in pubs]})
    out = S._shell(html, "Publications: rate case primers and reports | Docket & Dollar",
                   "Free primers and reports on US utility rate cases from Docket & Dollar, to read online or download as PDF.", url,
                   make_nav(root, "publications"), root + ix, body, signup_url, root, ix, ld=ld)
    out = out.replace("</style>\n</head>", CSS + "</style>\n</head>", 1)
    d_ = os.path.join(docs, "publications"); os.makedirs(d_, exist_ok=True)
    open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out); urls.append(url)
    return urls
