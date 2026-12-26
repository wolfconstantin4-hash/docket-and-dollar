"""Build the static site into docs/: index.html plus CSV downloads.
Usage: python3 scripts/build.py"""
import csv, json, os, re, sys, datetime, statistics as st, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
from decisions_raw import D
from pending import CAL
import summaries as SM
from updates import UPD
import terms as TM
import commissions as CM
import extras as EX
from ratings import RATINGS
from settings import UPDATED, SIGNUP_EMBED_URL, SIGNUP_FORM_ID, SIGNUP_PAGE_URL, CONTACT_EMAIL, SITE_URL

slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
docs = os.path.join(ROOT, "docs"); os.makedirs(os.path.join(docs, "downloads"), exist_ok=True)

# ---- apply field updates (data/updates.py); fail loudly on any mismatch ----
for u in UPD:
    st_, sv_, dk_, dt_ = u["key"]
    hit = [r for r in D if r["state"] == st_ and r["service"] == sv_ and r["docket"] == dk_ and r["date"] == dt_ and (not u.get("utility") or r["utility"] == u["utility"])]
    if len(hit) != 1:
        raise SystemExit(f"updates.py: key {u['key']} matches {len(hit)} rows")
    r = hit[0]
    for f_, old in u.get("was", {}).items():
        if r.get(f_) != old:
            raise SystemExit(f"updates.py: {u['key']} {f_} is {r.get(f_)!r}, update expected {old!r}")
    for f_, v in u["set"].items():
        if r.get(f_) not in (None, "") and f_ not in u.get("was", {}) and r.get(f_) != v:
            raise SystemExit(f"updates.py: {u['key']} {f_} already {r.get(f_)!r}; add it to 'was' to correct it")
        r[f_] = v
    if u.get("fsrc"):
        r["fsrc"] = {**r.get("fsrc", {}), **u["fsrc"]}

def months_between(a, b):
    """Months from filing (YYYY-MM-DD or YYYY-MM) to decision date; approx when only the month is known."""
    if not a or not b: return None, False
    y0, m0, d0 = (a.split("-") + ["15"])[:3]
    y1, m1, d1 = b.split("-")[:3]
    days = (datetime.date(int(y1), int(m1), int(d1)) - datetime.date(int(y0), int(m0), int(d0))).days
    return (round(days / 30.44, 1) if days > 0 else None), len(a) == 7

dec = []
for i, r in enumerate(sorted(D, key=lambda r: r["date"], reverse=True)):
    r = dict(r)
    r["id"] = i
    r["ukey"] = slug(re.sub(r"\s*\(.*?\)", "", r["utility"]))
    r["recs"] = next((v for (dk, pre), v in EX.REC.items() if dk == r["docket"] and r["utility"].startswith(pre)), [])
    _key = r["docket"] if r["docket"] != "n/s" else f"{r['state']}|{r['date']}"
    r["issues"] = SM.ISSUES.get(_key) or EX.ISSUES.get(r["docket"]) or EX.ISSUES.get(_key, [])
    if _key in SM.ROE_WHY: r["roe_why"] = SM.ROE_WHY[_key]
    r["tags"] = EX.TAGS.get(_key, [])
    r["share"] = round(100 * r["appr_rev"] / r["req_rev"], 1) if r.get("appr_rev") is not None and (r.get("req_rev") or 0) > 0 else None
    if "Project step" in r["tags"]: r["share"] = None  # project steps stay out of share-granted figures
    r["months"], r["months_approx"] = months_between(r.get("filed"), r["date"])
    r["fsrc"] = {k: list(v) for k, v in r.get("fsrc", {}).items()}
    if _key in SM.SRC and _key in SM.ROE_WHY: r["fsrc"]["roe_why"] = list(SM.SRC[_key])
    r["fsrc"] = {k: v for k, v in r["fsrc"].items() if k not in r or r[k] not in (None, "")}  # no source link for a blank figure
    if _key in SM.SRC and _key in SM.ISSUES: r["sum_src"] = list(SM.SRC[_key])
    dec.append(r)

_sk = {r["docket"] if r["docket"] != "n/s" else f"{r['state']}|{r['date']}" for r in dec}
_so = sorted(k for k in set(SM.ISSUES) | set(SM.ROE_WHY) | set(SM.SRC) if k not in _sk)
if _so:
    sys.exit("Summaries in data/summaries/ have no matching decision (fix the key): " + ", ".join(_so))

# Every topic label key must match a decision row (docket, or STATE|date when the docket is n/s)
_keys = {r["docket"] if r["docket"] != "n/s" else f"{r['state']}|{r['date']}" for r in dec}
_orphan = sorted(k for k in EX.TAGS if k not in _keys)
if _orphan:
    sys.exit("Topic labels in data/extras.py _T have no matching decision (fix the key): " + ", ".join(_orphan))

# ---- Predicted ROE for pending cases (estimate, not advice) ----
# Central estimate = average of the parts we have:
#   A) median allowed ROE of the 5 most recent decisions in the same state and service
#      (falls back to the state, then to the national service pool, when fewer than 3);
#   B) the utility's requested ROE minus the typical cut (median ask-minus-allowed gap, same pools);
#   C) median ROE recommended by staff and intervenors, when the case file has them (c["positions"]).
# Range = 25th-75th percentile of the allowed ROEs in the pool, at least +/-0.15 points around the estimate.
# The first estimate for each docket is kept in data/predictions_log.json so accuracy can be scored later.
def q(xs, f):
    xs = sorted(xs); k = (len(xs) - 1) * f; i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)
def pool_for(c, need):
    recent = [r for r in dec if r["date"] >= "2021-01-01"]
    for label, rows in ((f"{c['state']} {c['service'].lower()}", [r for r in recent if r["state"] == c["state"] and r["service"] == c["service"]]),
                        (f"{c['state']}, all services", [r for r in recent if r["state"] == c["state"]]),
                        (f"US {c['service'].lower()}", [r for r in recent if r["service"] == c["service"]])):
        rows = [r for r in rows if all(r.get(k) is not None for k in need)]
        if len(rows) >= 3: return label, rows
    return None, []
for c in CAL:
    # current ROE = allowed ROE in this utility's latest decision in the database (same state and service)
    last = sorted([r for r in dec if r["state"] == c["state"] and r["service"] == c["service"] and r.get("appr_roe") is not None
                   and (r["utility"].startswith(c["utility"].split(" (")[0]) or c["utility"].startswith(r["utility"].split(" (")[0]))], key=lambda r: r["date"])
    if last:
        c.update(cur_roe=last[-1]["appr_roe"], cur_date=last[-1]["date"], cur_docket=last[-1]["docket"], cur_url=last[-1]["url"])
    elif c.get("cur_roe") is None:
        c.update(cur_roe=None)
    elif not c.get("cur_date"):
        # current ROE given in the case file without a decision we hold: show it as a note, not a linked figure
        c.update(cur_note=c.get("cur_note") or f"{c['cur_roe']:g}% per the case notes", cur_roe=None)
    # city-owned and member-owned utilities set no ROE, so no prediction (fix-05)
    c["no_roe"] = bool(re.search(r"\b(city-owned|member-owned|municipally owned)\b", c.get("notes") or "", re.I)
                       or re.search(r"Cooperative|Electric Association|Municipal", c["utility"]))
    if c["no_roe"]:
        c.update(pred=None, pred_lo=None, pred_hi=None, pred_basis="City-owned or member-owned utility: no ROE is set, so we make no prediction")
        continue
    parts, notes = [], []
    lab, rows = pool_for(c, ["appr_roe"])
    if rows:
        last = sorted(rows, key=lambda r: r["date"], reverse=True)[:5]
        a = st.median(r["appr_roe"] for r in last); parts.append(a)
        notes.append(f"recent allowed ROE, {lab}: {a:.2f}% (last {len(last)} decisions)")
        lo, hi = q([r["appr_roe"] for r in rows], .25), q([r["appr_roe"] for r in rows], .75)
    if c.get("req_roe"):
        glab, grows = pool_for(c, ["appr_roe", "req_roe"])
        if grows:
            gap = st.median(r["req_roe"] - r["appr_roe"] for r in grows)
            parts.append(c["req_roe"] - gap)
            notes.append(f"{c['req_roe']:.2f}% asked less typical cut of {gap*100:.0f} bp ({glab})")
    pos = [x for _, x in c.get("positions", [])]
    if pos:
        parts.append(st.median(pos)); notes.append(f"staff and intervenor recommendations, median {st.median(pos):.2f}%")
    if parts:
        p_ = round(sum(parts) / len(parts), 2)
        lo, hi = min(lo, p_ - .15), max(hi, p_ + .15)
        c.update(pred=p_, pred_lo=round(lo, 2), pred_hi=round(hi, 2), pred_basis="; ".join(notes))
# ---- Topic labels for pending cases (data/pending_topics.py) ----
from pending_topics import PENDING_TOPICS
_pk = {(c["state"], c["utility"], c["service"]) for c in CAL}
_porph = sorted(str(k) for k in PENDING_TOPICS if k not in _pk)
if _porph:
    sys.exit("Topic labels in data/pending_topics.py have no matching pending case (fix the key): " + ", ".join(_porph))
_pbad = sorted({t for v in PENDING_TOPICS.values() for t in v if t not in EX.TAG_ORDER})
if _pbad:
    sys.exit("Unknown topic names in data/pending_topics.py: " + ", ".join(_pbad))
for c in CAL:
    _t = PENDING_TOPICS.get((c["state"], c["utility"], c["service"]), [])
    c["tags"] = [t for t in EX.TAG_ORDER if t in _t]
log_path = os.path.join(ROOT, "data", "predictions_log.json")
log = json.load(open(log_path)) if os.path.exists(log_path) else {}
for c in CAL:
    if c.get("pred") is not None and c["docket"] != "n/s":
        log.setdefault(f"{c['state']}|{c['utility']}|{c['docket']}", dict(made=UPDATED, pred=c["pred"], lo=c["pred_lo"], hi=c["pred_hi"], basis=c["pred_basis"]))
    elif c.get("pred") is not None:
        log.setdefault(f"{c['state']}|{c['utility']}|filed {c['filed']}", dict(made=UPDATED, pred=c["pred"], lo=c["pred_lo"], hi=c["pred_hi"], basis=c["pred_basis"]))
json.dump(log, open(log_path, "w"), indent=1)

coms = []
for code, (state, name, web, sel, seats) in sorted(CM.C.items(), key=lambda kv: kv[1][0]):
    people = []
    if code == "AK":
        for n, start, end in CM.AK:
            people.append(dict(name=n.rstrip("*"), chair=n.endswith("*"), party="Not published", party_src="", by="Gov. Mike Dunleavy (in office since Dec 2018; all current terms began after)", by_party="Republican", by_src=CM.AK_SRC[1], start=start, end=end, term_src=CM.AK_SRC[1], term_note="", src=CM.AK_SRC[1]))
    else:
        for n in CM.R.get(code, []):
            chair = n.endswith("*"); n = n.rstrip("*")
            m = re.match(r"(.*) \((R|D)\)$", n)
            party = {"R": "Republican", "D": "Democrat"}[m.group(2)] if m else ("Seat vacant" if n == "Vacant" else "Not published")
            nm = m.group(1) if m else n
            x = dict(CM.PEOPLE.get((code, nm), {}))
            if not x.get("by") and "General Assembly" in sel and nm != "Vacant": x["by"] = sel
            people.append(dict(name=nm, chair=chair, party=x.get("party") or party, party_src=x.get("party_src", ""), role=x.get("role", ""), role_src=x.get("role_src", ""), by=x.get("by", ""),
                               by_party=x.get("by_party", ""), by_src=x.get("by_src", ""), start=TM.T.get((code, nm), ("",))[0], end=(TM.T[(code, nm)][1] if (code, nm) in TM.T else "") or CM.TERMS.get((code, nm), ""), term_src=TM.T[(code, nm)][2] if (code, nm) in TM.T else (web if (code, nm) in CM.TERMS else ""), term_note=TM.T[(code, nm)][3] if (code, nm) in TM.T else "", src=CM.ROSTER_SRC[1]))
            _t = TM.T.get((code, nm))
            if _t and len(_t) > 4 and _t[4]:
                people[-1].update(end_est=True, term_law=_t[4])
    coms.append(dict(code=code, state=state, name=name, web=web, sel=sel, seats=seats, people=people))

import src_kinds as SK
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from src_kind import kind as _kind
_sk_orph = sorted(k for k in SK.KINDS if k not in _keys)
if _sk_orph:
    sys.exit("Source labels in data/src_kinds.py have no matching decision (fix the key): " + ", ".join(_sk_orph))
for r in dec:
    _k = r["docket"] if r["docket"] != "n/s" else f"{r['state']}|{r['date']}"
    r["src_kind"] = _kind(r["src"], r["url"], SK.KINDS.get(_k)) if r["src_type"] == "press" else ("city ordinance" if re.search(r"ordinance", r["src"] or "", re.I) else "city council resolution" if re.search(r"resolution", r["src"] or "", re.I) else "city council document" if re.search(r"council paper", r["src"] or "", re.I) else "city council minutes" if re.search(r"(city|town) of .*minutes|council minutes", r["src"] or "", re.I) else "commission order" if r["src_type"] == "order" else "commission release")
    r["docket"] = r["docket"].replace(" (to verify)", " (number unconfirmed)")
for c in CAL:
    for _f in ("docket", "cur_docket"):
        if isinstance(c.get(_f), str): c[_f] = c[_f].replace(" (to verify)", " (number unconfirmed)")

def fsrc_text(r):
    return "; ".join(f"{k}: {v[0]} {v[1]}" for k, v in r.get("fsrc", {}).items())
COLS = ["date", "state", "utility", "holding", "service", "docket", "req_rev", "appr_rev", "share", "req_roe", "appr_roe", "req_eq", "appr_eq", "bill", "bill_note", "filed", "months_to_decision", "req_rb", "appr_rb", "rb_basis", "req_ror", "appr_ror", "req_cod", "appr_cod", "eq_basis", "roe_why", "outcome", "topics", "note", "src_type", "src_kind", "src", "url", "field_sources"]
with open(os.path.join(docs, "downloads", "us-rate-case-decisions.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, COLS, extrasaction="ignore"); w.writeheader(); w.writerows([{**r, "topics": "; ".join(r["tags"]), "months_to_decision": (("about " if r["months_approx"] else "") + str(r["months"])) if r["months"] else "", "field_sources": fsrc_text(r)} for r in dec])
with open(os.path.join(docs, "downloads", "us-utility-commissioners.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["state", "commission", "selection", "seats", "commissioner", "chair", "party", "party_source", "past_party_role", "past_party_role_source", "appointed_by", "appointer_party", "appointment_source", "term_start", "term_end", "term_note", "term_source", "source"])
    for c in coms:
        for p in c["people"]:
            w.writerow([c["state"], c["name"], c["sel"], c["seats"], p["name"], "yes" if p["chair"] else "", p["party"], p.get("party_src", ""), p.get("role", ""), p.get("role_src", ""), p.get("by", ""), p.get("by_party", ""), p.get("by_src", ""), p["start"], (p["end"] + " (est.)" if p.get("end_est") else p["end"]), ((p.get("term_note", "") + "; " if p.get("term_note") else "") + "end estimated from start and legal term length: " + p["term_law"] if p.get("end_est") else p.get("term_note", "")), p.get("term_src", ""), p["src"]])
with open(os.path.join(docs, "downloads", "us-pending-rate-cases.csv"), "w", newline="", encoding="utf-8") as f:
    k = ["state", "utility", "service", "docket", "filed", "req_rev", "cur_roe", "req_roe", "pred", "pred_lo", "pred_hi", "pred_basis", "topics", "notes", "next_dates", "sched_checked", "due", "due_note", "src", "url"]
    _today = datetime.date.today().isoformat()
    w = csv.DictWriter(f, k, extrasaction="ignore"); w.writeheader(); w.writerows([dict(c, topics="; ".join(c["tags"]), next_dates="; ".join(f"{e['d']}: {e['what']}" for e in c.get("events", []) if e["d"] >= _today)) for c in CAL])

j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
d = datetime.date.fromisoformat(UPDATED)
html = open(os.path.join(ROOT, "templates", "page.html"), encoding="utf-8").read()
if SIGNUP_FORM_ID:
    signup = (f'<div class="bh-embed"><script async src="https://subscribe-forms.beehiiv.com/v3/loader.js" data-beehiiv-form="{H.escape(SIGNUP_FORM_ID)}"></script></div>'
              f'<p class="bh-alt">Form not showing? <a href="{H.escape(SIGNUP_PAGE_URL)}" rel="noopener">Sign up on our newsletter page</a>.</p>')
elif SIGNUP_EMBED_URL:
    signup = f'<iframe src="{H.escape(SIGNUP_EMBED_URL)}" title="Subscribe to the weekly rate case email" loading="lazy"></iframe>'
else:
    signup = ""
contact = (f'<a href="mailto:{H.escape(CONTACT_EMAIL)}">{H.escape(CONTACT_EMAIL)}</a>' if CONTACT_EMAIL else "Contact address coming soon.")
html = (html.replace("__CONTACT__", contact).replace("__SIGNUP_EMBED__", signup).replace("__DEC__", j(dec)).replace("__TAGS__", j(EX.TAG_ORDER)).replace("__MAP__", j({next(k for k,(st,*_) in CM.C.items() if st==n): v for n,v in json.load(open(os.path.join(ROOT,"data","us_states_albers.json"))).items() if any(st==n for st,*_ in CM.C.values())})).replace("__RAT__", j(RATINGS)).replace("__TK__", j({k: list(v) for k, v in __import__("tickers").TICKERS.items()})).replace("__CUR__", j(__import__("tickers").CURRENT)).replace("__CAL__", j(sorted(CAL, key=lambda c: c["due"] or "9999")))
        .replace("__COM__", j(coms)).replace("__UPDATED_LONG__", f"{d:%B} {d.day}, {d.year}").replace("__YEAR__", str(d.year)).replace("__SITE_URL__", SITE_URL).replace("__TSY__", j(__import__("treasury").TSY)))
# One page per tool. PREVIEW=1 links to index.html files so the preview can browse them.
PAGES = [
    ("home", "", "Docket & Dollar: free US utility rate case data",
     "Your free source for US utility rate cases. Data on electric and gas rate cases, allowed returns and the commissioners who decide them."),
    ("calendar", "Calendar", "Rate case calendar: pending US utility rate cases | Docket & Dollar",
     "Pending electric and gas rate cases across the US: expected decision dates, what each utility is asking for, the next hearings and our estimate of the allowed ROE."),
    ("decisions", "Decisions", "US rate case decisions: allowed ROE and revenue granted | Docket & Dollar",
     "Every recent US electric and gas rate case decision in one free table: revenue asked and granted, ROE asked and allowed, equity ratio, home bill impact and the source behind each figure."),
    ("states", "States", "State utility commissions, scorecards and commissioners | Docket & Dollar",
     "State by state: how each utility commission rules on rate cases, average allowed ROE, and who the commissioners are, how they were chosen and when their terms end."),
    ("utilities", "Utilities", "Utility rate case histories | Docket & Dollar",
     "Rate case history for each US electric and gas utility: allowed ROE, share of the request granted, credit ratings and every decision with its source."),
    ("tools", "Tools", "Rate case planner, ROE impact calculator and exhibit builder | Docket & Dollar",
     "Free tools for rate case work: estimate what a commission is likely to allow, see what an ROE change is worth in dollars, and build a comparable-decisions exhibit you can download as a spreadsheet."),
]
PREVIEW = os.environ.get("PREVIEW") == "1"
IX = "index.html" if PREVIEW else ""
BLURB = {"calendar": "Pending cases and the next hearings", "decisions": "Every decision, with ROE charts", "states": "Map, scorecards and commissioners",
         "utilities": "Each utility's rate case history", "tools": "Planner, ROE impact calculator and exhibit builder"}
import html as _h
# Tools menu: (anchor id on the tools page, name, what it does). Add a tool here and give its section that id.
TOOLS = [
    ("calc", "Rate case planner", "What a commission is likely to allow: share granted, ROE range, peers"),
    ("roecalc", "ROE impact calculator", "What a change in allowed ROE is worth a year and per customer"),
    ("billcalc", "Bill impact calculator", "What an increase means per customer for homes, businesses and industry"),
    ("exhibit", "Exhibit builder", "Allowed ROE peer table to copy or download as Excel"),
]
STATES_MENU = [
    ("scorecards", "Map and scorecards", "Allowed ROE, share granted and case counts by state, on a map"),
    ("compare", "How commissions compare", "All 51 commissions side by side: ROE, cuts, time to decide"),
    ("commissions", "Commissioners", "Who sits on each commission, how they got the seat, when terms end"),
    ("dcrules", "Data center rules", "What each state requires of very large new electricity users"),
]
def states_menu(root, on):
    base = f"{root}states/{IX}"
    items = "".join(f'<a role="menuitem" href="{base}#{i}"><b>{n}</b><span>{d}</span></a>' for i, n, d in STATES_MENU if f'id="{i}"' in html)
    items += f'<a role="menuitem" class="all" href="{base}"><b>All states</b></a>'
    cls = ' on" aria-current="page' if on else ''
    return (f'<span class="dd"><a class="ddb{cls}" href="{base}" aria-haspopup="true" aria-expanded="false" aria-controls="ddm-states">States<i aria-hidden="true"></i></a>'
            f'<span class="ddm" id="ddm-states" role="menu" aria-label="States" hidden>{items}</span></span>')
def tools_menu(root, on):
    base = f"{root}tools/{IX}"
    items = "".join(f'<a role="menuitem" href="{base}#{i}"><b>{n}</b><span>{d}</span></a>' for i, n, d in TOOLS)
    items += f'<a role="menuitem" class="all" href="{base}"><b>All tools</b></a>'
    cls = ' on" aria-current="page' if on else ''
    return (f'<span class="dd"><a class="ddb{cls}" href="{base}" aria-haspopup="true" aria-expanded="false" aria-controls="ddm-tools">Tools<i aria-hidden="true"></i></a>'
            f'<span class="ddm" id="ddm-tools" role="menu" aria-label="Tools" hidden>{items}</span></span>')
_sl = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
_uu = sorted({(re.sub(r"\s*\(.*?\)", "", r["utility"]).strip(), r["ukey"]) for r in dec}, key=lambda t: t[0].lower())
html = html.replace("__SEO_UL__", "".join(f'<li><a href="__ROOT__utilities/{k}/{IX}">{_h.escape(n)}</a></li>' for n, k in _uu))
import parent_pages
_PAR = sorted(parent_pages.parents(dec), key=str.lower)
html = html.replace("__SEO_PL__", "".join(f'<li><a href="__ROOT__parents/{_sl(p)}/{IX}">{_h.escape(p)}</a></li>' for p in _PAR))
html = html.replace("__SEO_SL__", "".join(f'<li><a href="__ROOT__states/{_sl(c["state"])}/{IX}">{_h.escape(c["state"])}</a></li>' for c in sorted(coms, key=lambda c: c["state"])))
pages_out = []
import seo_meta
def make_nav(root, slug):
    on = ' class="on" aria-current="page"'
    n = "".join(tools_menu(root, s2 == slug) if s2 == "tools" else states_menu(root, s2 == slug) if s2 == "states" else '<a href="' + root + s2 + '/' + IX + '"' + (on if s2 == slug else "") + '>' + l2 + '</a>' for s2, l2, *_ in PAGES if s2 != "home")
    n += '<a href="' + root + 'publications/' + IX + '"' + (on if slug == "publications" else "") + '>Publications</a>'
    return n + '<a href="#contact">Contact</a>'
for slug, label, title, desc in PAGES:
    root = "" if slug == "home" else "../"
    home = (root + IX) if (root or IX) else "./"
    nav = "".join(tools_menu(root, s2 == slug) if s2 == "tools" else states_menu(root, s2 == slug) if s2 == "states" else f'<a href="{root}{s2}/{IX}"{" class=\"on\" aria-current=\"page\"" if s2 == slug else ""}>{l2}</a>' for s2, l2, *_ in PAGES if s2 != "home")
    nav += f'<a href="{root}publications/{IX}">Publications</a><a href="#contact">Contact</a>'
    links = "".join(f'<a href="{root}{s2}/{IX}"><b>{l2}</b><span>{BLURB[s2]}</span></a>' for s2, l2, *_ in PAGES if s2 != "home")
    sel = ",".join(f'main#home>section[data-pg~="{x}"]' for x in (slug, "all"))
    canon = SITE_URL + ("" if slug == "home" else slug + "/")
    out = (seo_meta.page(html, slug, title, desc, canon, SITE_URL).replace("__NAV__", nav).replace("__HOME__", home).replace("__HOMELINKS__", links).replace("__PAGECSS__", sel)
           .replace("__PAGE__", slug).replace("__TITLE__", _h.escape(title)).replace("__DESC__", _h.escape(desc)).replace("__CANON__", canon)
           .replace("__ROOT__", root).replace("__IX__", IX))
    d_ = docs if slug == "home" else os.path.join(docs, slug)
    os.makedirs(d_, exist_ok=True)
    out = __import__("prerender").fill(out, slug, dec, CAL, root)
    out = seo_meta.settle_signup(out, slug)
    out = seo_meta.park_hidden(out, slug)
    if not PREVIEW: out = seo_meta.move_data(out, docs, root)
    open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out)
    pages_out.append(canon)
open(os.path.join(docs, ".nojekyll"), "w").close()
print(f"Built {len(dec)} decisions, {len(CAL)} pending cases, {len(coms)} commissions, {sum(len(c['people']) for c in coms)} commissioners")

# Full database as one Excel workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from settings import SITE_NAME
import excel
excel.write(os.path.join(docs, "downloads", "docket-and-dollar-database.xlsx"), dec, sorted(CAL, key=lambda c: c["due"] or "9999"), coms, UPDATED, SITE_NAME)

# One static page per utility and per state (search engines read these without scripts).
import seo_pages
import parent_pages
seo_pages.PARENTS = parent_pages.parents(dec)
pages_out += seo_pages.build(html, docs, dec, CAL, coms, make_nav, SITE_URL, SIGNUP_PAGE_URL, IX)
pages_out += parent_pages.build(html, docs, dec, CAL, coms, make_nav, SITE_URL, SIGNUP_PAGE_URL, IX, UPDATED)
import publications
sys.path.insert(0, os.path.join(ROOT, "data")); from publication_list import PUBS
pages_out += publications.build(html, docs, os.path.join(ROOT, "data"), PUBS, make_nav, SITE_URL, SIGNUP_PAGE_URL, IX, None)
# Custom domain for GitHub Pages, plus robots and sitemap.
from urllib.parse import urlparse
open(os.path.join(docs, "CNAME"), "w").write(urlparse(SITE_URL).netloc + "\n")
open(os.path.join(docs, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
import site_extras
pages_out += site_extras.methodology(html, docs, dec, CAL, coms, make_nav, SITE_URL, SIGNUP_PAGE_URL, IX, UPDATED)
pages_out += site_extras.roe_page(html, docs, dec, make_nav, SITE_URL, SIGNUP_PAGE_URL, IX, UPDATED)
site_extras.llms(docs, SITE_URL, dec, CAL, UPDATED, _PAR, PUBS)
# First sitemap date for a page not seen before: the newest decision or filing it shows, but not before launch (Dec 23, 2026).
def _seed(u):
    rel = u[len(SITE_URL):].strip("/").split("/")
    ds = []
    if len(rel) == 2 and rel[0] == "utilities":
        ds = [r["date"] for r in dec if r["ukey"] == rel[1]] + [c.get("filed") or "" for c in CAL if _sl(re.sub(r"\s*\(.*?\)", "", c["utility"])) == rel[1]]
    elif len(rel) == 2 and rel[0] == "states":
        code = next((c["code"] for c in coms if _sl(c["state"]) == rel[1]), None)
        ds = [r["date"] for r in dec if r["state"] == code] + [c.get("filed") or "" for c in CAL if c["state"] == code]
    else:
        return UPDATED
    return min(UPDATED, max(["2026-12-23"] + [x for x in ds if re.match(r"^\d{4}-\d{2}-\d{2}$", x)]))
site_extras.sitemap(ROOT, docs, SITE_URL, pages_out, UPDATED, _seed)
