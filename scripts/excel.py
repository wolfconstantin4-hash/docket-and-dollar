"""Write the full database as one formatted Excel workbook (docs/downloads/docket-and-dollar-database.xlsx)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HEAD = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="111111")
RED = Font(bold=True, color="FF4A1C", size=16)

def sheet(wb, title, cols, rows, widths=None, links=()):
    ws = wb.create_sheet(title)
    ws.append([c[1] for c in cols])
    for c in ws[1]:
        c.font, c.fill, c.alignment = HEAD, FILL, Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append([r.get(k) if not callable(k) else k(r) for k, _ in cols])
    for i, (k, label) in enumerate(cols, 1):
        L = get_column_letter(i)
        ws.column_dimensions[L].width = (widths or {}).get(label, max(10, min(45, len(label) + 4)))
        if label in links:
            for cell in ws[L][1:]:
                if cell.value: cell.hyperlink, cell.style = cell.value, "Hyperlink"
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
    return ws

def write(path, dec, cal, coms, updated, site):
    wb = Workbook(); rm = wb.active; rm.title = "Read me"
    lines = [(site, RED), ("Free database of US electric and gas rate case decisions", Font(bold=True)), ("", None),
             (f"Last updated: {updated}", None),
             ("Sheets: Decisions (one row per decision), ROE positions (who recommended what), Pending cases (calendar with our predicted ROE), Commissioners.", None),
             ("Money is $ millions a year (first year for multi-year plans unless the note says totals). ROE and equity are percentages.", None),
             ("Source type: order or release = commission document; press = news or company report, still to verify against the order.", None),
             ("Predicted ROE is our own estimate, not advice.", None), ("", None),
             (f"Terms: free to use and quote with credit and a link to {site}. Please ask us before republishing the database, or a large part of it, or using it in a paid product.", None),
             ("Disclaimer: compiled from public sources and provided as is, without warranty. Check the cited order before relying on any figure.", None)]
    for t, f in lines:
        rm.append([t]);
        if f: rm.cell(rm.max_row, 1).font = f
    rm.column_dimensions["A"].width = 120
    sheet(wb, "Decisions", [("date", "Decision date"), ("state", "State"), ("utility", "Utility"), ("holding", "Parent"), ("service", "Service"),
        ("docket", "Docket"), ("req_rev", "Asked $M"), ("appr_rev", "Granted $M"), ("share", "Granted % of ask"), ("req_roe", "ROE asked %"),
        ("appr_roe", "ROE allowed %"), ("req_eq", "Equity asked %"), ("appr_eq", "Equity allowed %"), ("bill", "Home bill $/month"), ("bill_note", "Bill basis"),
        ("filed", "Filed"), (lambda r: r["months"] if r["months"] else None, "Months to decision"), (lambda r: "approximate: filing month only" if r["months"] and r["months_approx"] else None, "Months basis"),
        ("req_rb", "Rate base asked $M"), ("appr_rb", "Rate base allowed $M"), ("rb_basis", "Rate base basis"),
        ("req_ror", "Rate of return asked %"), ("appr_ror", "Rate of return allowed %"), ("req_cod", "Cost of debt asked %"), ("appr_cod", "Cost of debt allowed %"),
        ("eq_basis", "Equity basis"), ("roe_why", "What decided the ROE"),
        ("outcome", "Outcome"), (lambda r: "; ".join(r["tags"]), "Hot topics"), ("note", "Note"), (lambda r: " | ".join(r["issues"]), "Key issues"),
        (lambda r: r["src_kind"] + (" (not yet confirmed by the commission's order)" if r["src_type"] == "press" else ""), "Source type"), ("src", "Source"), ("url", "Source link"), (lambda r: "; ".join(f"{k}: {v[0]} {v[1]}" for k, v in r.get("fsrc", {}).items()) or None, "Other field sources")],
        dec, {"What decided the ROE": 60, "Other field sources": 50, "Utility": 30, "Note": 60, "Key issues": 60, "Source": 40, "Source link": 50, "Hot topics": 30, "Bill basis": 30}, links=("Source link",))
    pos = [dict(date=r["date"], state=r["state"], utility=r["utility"], docket=r["docket"], party=p, roe=roe, eq=eq, witness=w, allowed=r["appr_roe"], url=r["url"])
           for r in dec for (p, roe, eq, w) in r["recs"]]
    sheet(wb, "ROE positions", [("date", "Decision date"), ("state", "State"), ("utility", "Utility"), ("docket", "Docket"), ("party", "Party"),
        ("witness", "Witness"), ("roe", "ROE recommended %"), ("eq", "Equity recommended %"), ("allowed", "ROE allowed %"), ("url", "Source link")],
        pos, {"Utility": 30, "Party": 36, "Source link": 50}, links=("Source link",))
    sheet(wb, "Pending cases", [("utility", "Utility"), ("state", "State"), ("service", "Service"), ("docket", "Docket"), ("filed", "Filed"),
        ("due", "Expected decision"), ("due_note", "Decision date basis"), ("req_rev", "Asked $M"), ("cur_roe", "Current ROE %"), ("req_roe", "ROE asked %"),
        ("pred", "Predicted ROE % (estimate)"), ("pred_lo", "Range low %"), ("pred_hi", "Range high %"), ("pred_basis", "How estimated"), (lambda c: "; ".join(c.get("tags", [])), "Topics"), ("notes", "Notes"),
        ("src", "Source"), ("url", "Source link")], cal, {"Utility": 28, "Notes": 70, "How estimated": 50, "Decision date basis": 40, "Topics": 30, "Source link": 50}, links=("Source link",))
    ppl = [dict(state=c["state"], commission=c["name"], sel=c["sel"], seats=c["seats"], name=p["name"], chair="yes" if p["chair"] else "",
                party=p["party"], party_src=p.get("party_src", ""), role=p.get("role", ""), role_src=p.get("role_src", ""), by=p.get("by", ""), by_party=p.get("by_party", ""), by_src=p.get("by_src", ""), start=p["start"], end=(p["end"] + " (est.)" if p.get("end_est") else p["end"]), term_note=((p.get("term_note", "") + "; " if p.get("term_note") else "") + "end estimated from start and legal term length: " + p["term_law"] if p.get("end_est") else p.get("term_note", "")), term_src=p.get("term_src", ""), src=p["src"]) for c in coms for p in c["people"]]
    sheet(wb, "Commissioners", [("state", "State"), ("commission", "Commission"), ("sel", "Selection"), ("seats", "Seats"), ("name", "Commissioner"),
        ("chair", "Chair"), ("party", "Party"), ("party_src", "Party source"), ("role", "Past party role"), ("role_src", "Past role source"), ("by", "Appointed by"), ("by_party", "Appointer's party"), ("by_src", "Appointment source"), ("start", "Term start"), ("end", "Term end"), ("term_note", "Term note"), ("term_src", "Term source"), ("src", "Source")], ppl, {"Commission": 40, "Commissioner": 28, "Source": 50})
    wb.save(path)
