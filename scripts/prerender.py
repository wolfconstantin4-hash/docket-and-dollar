"""Fill the main pages' headline numbers and tables in the static HTML, so readers and crawlers
that do not run JavaScript see the data. The page scripts replace the same elements on load
with identical content, so people with JavaScript see no change."""
import re, statistics, datetime, html as H

E = H.escape
def _r(x): return int(x + 0.5) if x >= 0 else -int(-x + 0.5)      # Math.round
def _fd(s):
    if not s: return "Not set"
    p = s.split("-")
    d = datetime.date(int(p[0]), int(p[1]), int(p[2]) if len(p) > 2 else 1)
    return f"{d:%b} {d.day}, {d.year}" if len(p) > 2 else f"{d:%b} {d.year}"
def _fx(v, n=1): return f"{v:,.{n}f}"
def _strip0(s): return s[:-2] if s.endswith(".0") else s
def M(v):
    a = abs(v); s = "-$" if v < 0 else "$"
    if a >= 1000: t = f"{a/1000:.2f}"; t = t[:-1] if t.endswith("0") else t; return s + t + "bn"
    if a >= 100: return s + str(_r(a)) + "M"
    return s + _strip0(f"{a:.1f}") + "M"
def _states(dec):
    n = {r["state"] for r in dec}
    return f"{len(n) - 1} states and DC" if "DC" in n else f"{len(n)} states"

def _set(out, el_id, inner, tag=None):
    """Replace the inner HTML of the element with this id (first match, element must be empty or hold a placeholder)."""
    m = re.search(r'(<(\w+)[^>]*\bid="' + re.escape(el_id) + r'"[^>]*>)(.*?)(</\2>)', out, re.S)
    assert m, ("prerender: element not found", el_id)
    return out[:m.start(3)] + inner + out[m.end(3):]

def latest_roe(dec):
    """Newest year with at least 10 decisions that set an ROE: (year, average, is it the current year)."""
    from settings import UPDATED
    by = {}
    for r in dec:
        if r.get("appr_roe") is not None and r["service"] in ("Electric", "Gas"): by.setdefault(r["date"][:4], []).append(r["appr_roe"])
    y = max(k for k, v in by.items() if len(v) >= 10)
    return y, sum(by[y]) / len(by[y]), y == UPDATED[:4]

def home(out, dec, cal, root):
    sh = [r["share"] for r in dec if r.get("share") is not None]
    ro = [r["appr_roe"] for r in dec if r.get("appr_roe") is not None]
    out = _set(out, "k1", f"{_r(statistics.median(sh))}%")
    out = _set(out, "k1s", f"median share of the ask granted ({len(sh)} decisions)")
    out = _set(out, "k2", f"{sum(ro) / len(ro):.2f}%")
    out = _set(out, "k3", str(len(dec)))
    out = _set(out, "k3s", "decisions in " + _states(dec))
    out = _set(out, "k4", str(len(cal)))
    first = min(r["date"] for r in dec)[:4]
    yr, avg, cur = latest_roe(dec)
    out = _set(out, "hline", f"See what utilities asked for, and what they got: <b>{len(dec):,} electric and gas decisions</b> since {first} and <b>{len(cal)} pending cases</b>, in {_states(dec)}. "
               f"The average allowed ROE in {yr}{' so far' if cur else ''} is <b>{avg:.2f}%</b>. Each figure links to its source.")
    out = _set(out, "k2s", f"average allowed ROE, {first} to {max(r['date'] for r in dec)[:4]} ({avg:.2f}% in {yr}{' so far' if cur else ''})")
    nx = sorted([c for c in cal if c.get("due")], key=lambda c: c["due"])[:5]
    out = _set(out, "hnext", "".join(
        f'<li><b><a href="{root}calendar/">{E(c["utility"])}</a></b><small>{E(c["state"])} · {E(c["service"])} · decision expected {_fd(c["due"])}'
        + (f' · asks ${_strip0(f"{float(c["req_rev"]):.1f}")}M' if c.get("req_rev") is not None else "") + "</small></li>" for c in nx))
    rows = sorted([r for r in dec if r.get("req_rev") is not None and r.get("appr_rev") is not None and r["req_rev"] > 0 and r.get("src_type") != "press"],
                  key=lambda r: r["date"], reverse=True)[:6]
    av = []
    for r in rows:
        s = r["appr_rev"] / r["req_rev"] * 100; w = max(0, min(100, s))
        roe = (f'<span class="ar-roe">ROE {r["appr_roe"]:.2f}%' + (f' vs {r["req_roe"]:.2f}% asked' if r.get("req_roe") is not None else "") + "</span>") if r.get("appr_roe") is not None else ""
        av.append(f'<div class="ar"><div class="ar-t"><a href="{root}utilities/#u-{E(r["ukey"])}">{E(re.sub(r"\s*\(.*?\)", "", r["utility"], count=1))}</a><small>{E(r["state"])} · {E(r["service"])} · {_fd(r["date"])}</small></div>'
                  f'<div class="ar-b" role="img" aria-label="Granted {M(r["appr_rev"])} of {M(r["req_rev"])} asked, {_r(s)} percent"><i style="width:{w:g}%"></i></div>'
                  f'<div class="ar-v"><b>{M(r["appr_rev"])}</b> of {M(r["req_rev"])} asked <span>({_r(s)}%)</span>{roe}</div></div>')
    return _set(out, "avg", "".join(av))

N_DEC = 100
def decisions(out, dec):
    """The newest decisions as plain rows; the script replaces them with the full, filterable table."""
    def n(v, d=1): return "–" if v is None else _fx(v, d)
    def p(v): return "–" if v is None else f"{v:.2f}%"
    rows = []
    for r in sorted(dec, key=lambda r: r["date"], reverse=True)[:N_DEC]:
        cut = f'<br><small class="cut">{"Rate cut" if r["share"] < 0 else str(_r(r["share"])) + "%"}</small>' if r.get("share") is not None else ""
        roe = '<span class="dash">–</span>' if r.get("req_roe") is None and r.get("appr_roe") is None else f'{p(r.get("req_roe"))} / <b>{p(r.get("appr_roe"))}</b>'
        bill = (f'{"-" if r["bill"] < 0 else "+"}${abs(r["bill"]):,.2f}/mo' if r.get("bill") is not None else "Not stated")
        lab = f' <span class="tag press">Source: {E(r.get("src_kind") or "")}</span>' if r.get("src_type") == "press" else ""
        rows.append(f'<tr><td class="dd8">{_fd(r["date"])}</td><td><a class="un" href="../utilities/{E(r["ukey"])}/">{E(r["utility"])}</a>'
                    + (f'<small class="dn">{E(r["note"])}</small>' if r.get("note") else "") + "</td>"
                    f'<td>{E(r["state"])}</td><td>{E(r["service"])}</td><td class="n">{n(r.get("req_rev"))}</td><td class="n">{n(r.get("appr_rev"))}{cut}</td>'
                    f'<td class="n">{roe}</td><td class="n">{n(r.get("appr_eq")) + "%" if r.get("appr_eq") is not None else "–"}</td><td class="n bl">{bill}</td>'
                    f'<td>{E(r.get("outcome") or "–")}</td><td class="src"><a href="{E(r.get("url") or "")}">{E(r.get("docket") or "–")}</a>{lab}</td></tr>')
    rows.append(f'<tr><td colspan="11">Showing the newest {N_DEC} of {len(dec)} decisions. All of them are in the '
                f'<a href="../downloads/us-rate-case-decisions.csv">CSV download</a> and on each utility page.</td></tr>')
    m = re.search(r'(<table class="stack" id="dt">.*?<tbody>)(</tbody>)', out, re.S)
    assert m, "prerender: decisions table not found"
    out = out[:m.end(1)] + "".join(rows) + out[m.end(1):]
    return _set(out, "dcount", f"{N_DEC} of {len(dec)} decisions") if 'id="dcount"' in out else out

def calendar(out, cal):
    def p(v): return "–" if v is None else f"{v:.2f}%"
    rows = []
    for c in sorted(cal, key=lambda c: c.get("due") or "9999"):
        rows.append(f'<tr><td><b>{E(c["utility"])}</b></td><td class="due"><b>{_fd(c.get("due"))}</b></td><td class="tlc">{E(c.get("due_note") or "")}</td>'
                    f'<td>{E(c["state"])}</td><td>{E(c["service"])}</td><td>{_fd(c.get("filed"))}</td><td class="n">{"–" if c.get("req_rev") is None else _fx(c["req_rev"])}</td>'
                    f'<td class="n">{p(c.get("cur_roe"))}</td><td class="n">{p(c.get("req_roe"))}</td><td class="n pr">{p(c.get("pred"))}</td>'
                    f'<td><a href="{E(c.get("url") or "")}">{E(c.get("docket") or "–")}</a></td></tr>')
    out = _set(out, "cal", "".join(rows))
    return _set(out, "ccount", f"{len(cal)} of {len(cal)} pending cases") if 'id="ccount"' in out else out

def fill(out, slug, dec, cal, root):
    if slug == "home": return home(out, dec, cal, root)
    if slug == "decisions": return decisions(out, dec)
    if slug == "calendar": return calendar(out, cal)
    return out
