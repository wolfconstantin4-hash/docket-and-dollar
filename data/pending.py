"""Pending rate cases (calendar). Money $M. 'due' = expected decision; 'due_note' says how sure.
Schedule fields (shown in the case notes box): events = list of dict(d="YYYY-MM-DD", what=..., src=..., url=...),
taken only from the commission's schedule, docket or release (company filing if that is all there is; say so in src).
Past dates drop off on the page by themselves. sched_note = what to say when no upcoming date is published.
sched_checked = the date the schedule was last checked (re-check weekly; hearings move)."""
CAL = [
 dict(state="MI", utility="DTE Electric", service="Electric", docket="n/s", due_basis="10-month legal deadline", filed="2026-04-28", notes="Filed two months after DTE won a $242.4M increase. The Attorney General says no more than $134.5M (about 2% for homes instead of 10%) and wants data center costs kept off other customers, including a separate rate class for very large loads.", req_rev=474.3, req_roe=None,
      due="2027-02-28", due_note="Estimate: Michigan's 10-month deadline from filing", src="Michigan AG press release, Aug 28, 2026",
      url="https://www.michigan.gov/ag/news/press-releases/2026/08/28/ag-nessel-seeks-to-slash-dtes-474-million-rate-hike-request-by-71"),
 dict(state="MI", utility="Consumers Energy", service="Electric", docket="U-22070", notes="Most of the ask is grid reliability spending ($248M), plus cost of capital ($103M), lost sales and O&M. Seeks 10.25% ROE (9.9% now) and a 44.65% equity share. Proposal for decision due Jan 21, 2027, order by Apr 2, 2027.", due_basis="10-month legal deadline", filed="2026-06-02", req_rev=481.0, req_roe=10.25,
      due="2027-04-02", due_note="Order expected by Apr 2, 2027 (company filing summary)", src="Consumers Energy investor summary of initial filing",
      url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf"),
  dict(state="IA", utility="MidAmerican Energy", service="Gas", docket="RPU-2026-0001", filed="2026-07-07", req_rev=None, req_roe=None,
      due_basis="10-month legal deadline", cur_note="no recent Iowa gas rate case in our sources",
      notes="Delivery-rate increase to fund gas line replacement and inspection, 24 miles of transmission pipeline integrity work and technology upgrades, plus higher labor and material costs. Typical home bill up about 5% ($2.89 a month); temporary rates took effect Jul 17, 2026, refundable with interest if final rates are lower.",
      due="2027-05-07", due_note="Estimate: Iowa's 10-month deadline from filing; interim rates in effect", src="Iowa Utilities Commission news release, Jul 8, 2026",
      url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
 dict(state="MN", utility="Minnesota Power (ALLETE)", service="Electric", docket="E-015/GR-26-199", notes="Asks for 17.8% more revenue to run and upgrade its grid. Interim rates of about 15% (about $15 a month for a typical home) start Jan 1, 2027, largely offset by $120M+ of bill credits. The review covers affordability, keeping data center costs off existing customers, and executive pay.", due_basis="state timeline, from report", filed="2026-11-02", req_rev=134.4, req_roe=None,
      due="2027-12-31", due_note="Late 2027 expected; interim ~15% from Jan 1, 2027", src="Grand Rapids Herald-Review, Dec 2026",
      url="http://www.grandrapidsmn.com/news/interim-electric-rate-increase-approved-for-minnesota-power-customers/article_bda988bc-8f6b-4e45-ace2-e15cc64d55c5.html"),
 dict(state="MN", utility="Great Plains Natural Gas", service="Gas", docket="G-004/GR-26-335", cur_note="last case decided Oct 2020 (19-511); ROE not yet found", notes="Asks for about 12.7% more revenue. Interim rates of about 11.2% start Jan 1, 2027, refundable if final rates are lower. The case has gone to an administrative judge for hearings; a decision is expected in 2027.", due_basis="state timeline, from report", filed="2026-11-01", req_rev=4.5, req_roe=None,
      due="2027-10-31", due_note="2027 expected; interim 11.2% from Jan 1, 2027", src="KROX report of MN PUC action, Dec 4, 2026",
      url="https://kroxam.com/mn-public-utilities-commission-starts-review-of-great-plains-natural-gas-companys-rate-increase-request/"),
]

# ---- more pending cases (added Dec 22, 2026; dates from commission or company sources only) ----
CAL += [
 dict(state="MN", utility="Otter Tail Power", holding="Otter Tail Corporation", service="Electric", docket="E-017/GR-25-359", filed="2025-10-31", req_rev=44.8, req_roe=None,
      due_basis="commission schedule", due="2027-04-30", due_note="Expected: agenda meeting March 2027, final order due April 2027 (MN PUC rate case page)",
      notes="Asks for about $44.8M (17.7%) more in Minnesota retail electric rates. Interim rates of $28.6M (11.3%), less than the $33.1M asked, have applied since Jan 1, 2026 and are refundable with interest if final rates are lower.",
      src="MN PUC general rate case pages", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
 dict(state="OR", utility="Portland General Electric", holding="Portland General Electric", service="Electric", docket="UE 473", filed="2026-08", req_rev=178.8, req_roe=None,
      due_basis="commission release", due="2027-06-30", due_note="Expected: final decision in June 2027; changes in effect by Jul 4, 2027 (Oregon PUC release)",
      notes="Asks for $178.8M, about 4.8% across all customers. The company says an average home using 780 kWh a month would pay $8.33 more (3.9%).",
      src="Oregon PUC news release on UE 473", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf"),
 dict(state="OR", utility="Pacific Power (PacifiCorp)", holding="Berkshire Hathaway Energy", service="Electric", docket="UE 470", filed="2026-05", req_rev=170.7, req_roe=None,
      due_basis="10-month suspension", due="2027-03-31", due_note="Expected: final decision in March 2027 (Oregon PUC release)",
      notes="Asks for $170.7M (8.6%). The commission refused a 2.8% interim increase from Jun 4, 2026, saying PacifiCorp had not shown the need, and is reviewing the full case.",
      src="Oregon PUC news release on UE 470", url="https://www.oregon.gov/puc/news-events/Documents/PR-202611.pdf"),
 dict(state="CA", utility="Pacific Gas and Electric", holding="PG&E Corporation", service="Electric", docket="A.25-05-009", filed="2025-05-15", req_rev=1237.0, req_roe=None,
      due_basis="scoping memo", due="2027-05-31", due_note="Expected: new rates authorized in May 2027 (CPUC fact sheet and scoping memo)",
      cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2027 general rate case covering electric and gas. Asks for $16.637B in 2027, $1.237B (8%) more than 2026, then about 6.1% a year for 2028-2030. A typical non-CARE home would pay about $10.64 a month more in 2027 (+3.6%, electric and gas combined).",
      src="CPUC fact sheet, PG&E 2027 GRC", url="https://www.cpuc.ca.gov/-/media/cpuc-website/proceedings-and-rulemaking/documents/pge-2027-gre-pph/fact-sheet-pge-2027-grc-a2505009---final.pdf"),
 dict(state="MN", utility="CenterPoint Energy Minnesota Gas", holding="CenterPoint Energy", service="Gas", docket="n/s", filed="2026-11", req_rev=114.6, req_roe=None,
      due_basis="state timeline, from report", due="2027-12-31", due_note="Expected late 2027 (commission, as reported)",
      notes="Multi-year request: about $114.6M for 2027, then $91.2M more in 2028 and $46.6M in 2029. The commission accepted the case and approved $92.6M of interim rates, refundable if final rates are lower.",
      src="KTTC report of MN PUC action, Dec 4, 2026", url="https://www.kttc.com/2026/12/04/centerpoint-energys-natural-gas-rate-increase-proposal-be-reviewed-after-mpuc-approval/"),
 dict(state="MO", utility="Ameren Missouri", holding="Ameren", service="Electric", docket="ER-2026-0291", filed="2026-06-26", req_rev=343.0, req_roe=None,
      due_basis="11-month legal deadline", due="2027-05-26", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Asks for about $343M more a year in electric base rates, about $13 a month for an average home. Local public hearings run Jan 19–26, 2027.",
      src="MO PSC press releases PR-27-01 and PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Intervention_Deadline_for_Ameren_Missouri_General_Rate_Case_-_pr-27-01"),
 dict(state="MO", utility="Evergy Missouri West", holding="Evergy", service="Electric", docket="ER-2027-0077", filed="2026-11-03", req_rev=182.6, req_roe=None,
      due_basis="11-month legal deadline", due="2027-10-03", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Asks for about $182.6M more a year; Evergy estimates about $17.25 a month more for an average home. Local public hearings are not scheduled yet.",
      src="MO PSC press release PR-27-35", url="https://psc.mo.gov/Electric/PSC_Sets_Intervention_Deadline_in_Evergy_Missouri_West_Rate_Case_-_pr-27-35"),
 dict(state="NY", utility="New York State Electric & Gas", holding="Avangrid", service="Electric", docket="25-E-0375", filed="2025-06-30", req_rev=464.4, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; temporary rates in place since May 2026",
      notes="Asks for about $464.4M more in electric revenue (35% on delivery); a 600 kWh home would pay $33.12 a month more (+23.7%). Hearings ran Feb 9–Mar 6, 2026. On May 14, 2026 the PSC set temporary rates: +$52.6M (3.7%), keeping the 9.2% ROE, until a final decision.",
      src="NY DPS temporary rate case summary, May 2026", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf"),
 dict(state="NY", utility="Rochester Gas and Electric", holding="Avangrid", service="Electric", docket="25-E-0379", filed="2025-06-30", req_rev=220.2, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; temporary rates in place since May 2026",
      notes="Asks for about $220.2M more in electric revenue (36% on delivery); a 600 kWh home would pay $33.01 a month more (+26%). Heard together with NYSEG; temporary rates set in May 2026 until a final decision.",
      src="NY DPS pending electric rate cases page", url="https://dps.ny.gov/pending-and-recent-electric-rate-cases"),
]
_H = {"UGI Electric": "UGI Corporation", "DTE Electric": "DTE Energy", "Consumers Energy": "CMS Energy", "MidAmerican Energy": "Berkshire Hathaway Energy",
      "Minnesota Power (ALLETE)": "ALLETE", "Great Plains Natural Gas": "MDU Resources"}
for _c in CAL:
    _c.setdefault("holding", _H.get(_c["utility"], ""))

# ---- schedules (checked Dec 22, 2026) ----
_S = {
 "R-2025-3059430": dict(
    events=[dict(d="2026-08-12", stage="hearings", what="Evidentiary hearings (Aug 12–13)", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430"), dict(d="2026-10-16", stage="rec", what="Judges' recommended decision issued", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430"), dict(d="2026-12-17", stage="order", what="PUC Opinion and Order issued", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430")],
    sched_note="The PUC issued its Opinion and Order on Dec 17, 2026 after a judge's recommended decision (Oct 16) and exceptions. We are adding the outcome to the decisions table once the order text is read."),
 "n/s|DTE Electric": dict(
    events=[],
    sched_note="No hearing schedule found on the Michigan PSC pages we can read. Michigan law requires an order within 10 months of filing, so about end of February 2027."),
 "U-22070": dict(
    events=[dict(d="2027-01-21", stage="rec", what="Administrative law judge's proposal for decision due", src="Consumers Energy filing summary", url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf"),
            dict(d="2027-04-02", stage="order", what="Commission order expected by this date", src="Consumers Energy filing summary", url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf")],
    sched_note="Dates are from the company's summary of the case schedule; the Michigan PSC docket was not readable from our tools."),
 "RPU-2026-0001": dict(
    events=[dict(d="2026-07-17", stage="interim", what="Temporary (interim) rates take effect", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-08", stage="comment", what="Consumer comment meeting, Cedar Rapids", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-09", stage="comment", what="Consumer comment meetings, virtual and Des Moines", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-10", stage="comment", what="Consumer comment meeting, Sioux City", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled")],
    sched_note="The commission said a hearing date would be set later; we have not found it published yet."),
 "E-015/GR-26-199": dict(
    events=[dict(d="2027-01-01", stage="interim", what="Interim rates of about 15% start", src="MN PUC release, Dec 11, 2026", url="https://content.govdelivery.com/accounts/MNPUBUC/bulletins/4360718")],
    sched_note="Public hearing and evidentiary hearing dates are not published yet; the commission expects to decide in late 2027."),
 "G-004/GR-26-335": dict(
    events=[dict(d="2027-01-01", stage="interim", what="Interim rates of about 11.2% start", src="KROX report of MN PUC action, Dec 4, 2026", url="https://kroxam.com/mn-public-utilities-commission-starts-review-of-great-plains-natural-gas-companys-rate-increase-request/")],
    sched_note="Hearing dates are not published yet; a decision is expected in 2027."),
 "E-017/GR-25-359": dict(events=[
    dict(d="2026-01-01", stage="interim", what="Interim rates of $28.6M (11.3%) start", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-08-03", stage="hearings", what="Evidentiary hearings (Aug 3–4)", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-08-10", stage="comment", what="Public comment period closes", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-11-09", stage="rec", what="Administrative law judge's report due", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2027-03-15", stage="order", est=True, what="Commission agenda meeting (March 2027, day not set)", src="MN PUC rate case list", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case")]),
 "UE 473": dict(events=[
    dict(d="2026-11-10", stage="comment", what="Virtual public comment meeting", src="Oregon PUC release", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf"),
    dict(d="2027-07-04", stage="rates", what="Approved changes take effect by this date", src="Oregon PUC release", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf")],
    sched_note="Hearing dates are not in the commission's release; the final decision is expected in June 2027."),
 "UE 470": dict(events=[], sched_note="The commission's release gives no hearing dates; a final decision is expected in March 2027."),
 "A.25-05-009": dict(events=[
    dict(d="2025-10-22", stage="comment", what="Public participation hearings (Oct 22–23, Nov 7, 2025)", src="CPUC fact sheet", url="https://www.cpuc.ca.gov/-/media/cpuc-website/proceedings-and-rulemaking/documents/pge-2027-gre-pph/fact-sheet-pge-2027-grc-a2505009---final.pdf")],
    sched_note="The judge's proposed decision date is not published; the CPUC expects new rates to be authorized in May 2027."),
 "R-2026-3060855": dict(events=[], sched_note="The PUC's decision is due by Dec 26, 2026; hearing dates were announced separately and have passed."),
 "n/s|CenterPoint Energy Minnesota Gas": dict(events=[], sched_note="Hearing dates are not published yet; a final decision is expected in late 2027."),
 "ER-2026-0291": dict(events=[
    dict(d="2027-01-19", stage="comment", what="Local public hearing, Cape Girardeau (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-20", stage="comment", what="Local public hearings, St. Louis (noon) and St. Charles (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-21", stage="comment", what="Local public hearings, virtual (noon) and Jefferson City (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-25", stage="comment", what="Local public hearing, St. Louis (noon)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-26", stage="comment", what="Local public hearing, virtual (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38")],
    sched_note="Evidentiary hearing dates are not in the commission's releases."),
 "ER-2027-0077": dict(events=[], sched_note="Local public hearings are not scheduled yet (MO PSC, Nov 2026)."),
 "25-E-0375": dict(events=[
    dict(d="2026-02-09", stage="hearings", what="Evidentiary hearings (Feb 9–Mar 6)", src="NY DPS summary", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf"),
    dict(d="2026-05-14", stage="interim", what="Temporary rates ordered (+$52.6M)", src="NY DPS summary", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf")],
    sched_note="The PSC has not published a date for its final decision."),
 "25-E-0379": dict(events=[], sched_note="The PSC has not published a date for its final decision."),
}
# Pending cases batch 1, collected Dec 22, 2026.
# Paste the CAL block after the CAL list and the _S block after the _S dict, both ABOVE the final "for _c in CAL" loop.
# filed / due are only given where a source states them; "Estimate" in due_note marks our arithmetic.
CAL += [
 dict(state="IN", utility="Duke Energy Indiana", holding="Duke Energy", service="Electric", docket="Cause 46507", filed="2026-11-30", req_rev=431.3, req_roe=10.2,
      due_basis="date requested in agreed schedule", due="2027-09-22", due_note="Final order requested by Sep 22, 2027 in the schedule agreed by the parties",
      notes="Four steps: $275.1M around October 2027, then $71.1M, $42.6M and $42.5M each April to 2030, about 11% in all. Homes would pay about 13% more over the period. The money is for coal plants and grid upgrades; the governor has publicly opposed the request.",
      src="Duke Energy Indiana verified petition, Nov 30, 2026", url="https://indianacapitalchronicle.com/wp-content/uploads/2026/11/NEW-CAUSE_DEI_Verified-Petition_113026.pdf"),
 dict(state="OH", utility="Ohio Edison / Cleveland Electric Illuminating / Toledo Edison", holding="FirstEnergy", service="Electric", docket="26-0347-EL-AIR", filed="2026-05-22", req_rev=254.0, req_roe=10.2,
      due_basis="360 days once filing is complete", due=None, due_note="No date published; proposed rates would start Jul 1, 2027",
      notes="Ohio's first three-year plan for these utilities: $254.0M in year one, then $58.8M and $79.5M, with about 53% equity. A 1,000 kWh home would pay roughly $13 to $16 more a month by year three, depending on the utility. Comes months after rates set in November 2025.",
      src="PUCO bulletin on public hearings", url="https://content.govdelivery.com/accounts/OHPUC/bulletins/431ec3b"),
 dict(state="MD", utility="Baltimore Gas and Electric (electric)", holding="Exelon", service="Electric", docket="Case 9888", filed="2026-07-02", req_rev=156.1, req_roe=10.4,
      due_basis="180-day suspension", due="2027-01-28", due_note="Estimate: end of the initial 180-day suspension from Aug 1, 2026; the consumer advocate expects an order in early 2027",
      notes="About $8 more a month for the average home. The Office of People's Counsel wants rates cut by $43.9M instead, with a 7.3% ROE. BGE's current ROE is 9.5%.",
      positions=[("Office of People's Counsel", 7.3)],
      src="Maryland PSC Order No. 92503 (second errata)", url="https://psc.maryland.gov/wp-content/uploads/2026/07/Second_Errata-to-Order-No.-92503-9888.pdf"),
 dict(state="WA", utility="Puget Sound Energy", holding="Puget Energy", service="Electric", docket="UE-260005", filed="2026-02-27", req_rev=625.0, req_roe=None,
      due_basis="11-month review", due="2027-01-27", due_note="Estimate: Washington's 11-month review from filing; new rates proposed for February 2027",
      notes="Three-year plan: $625M in 2027 (15.2%), $179M in 2028 and $432M in 2029. An 800 kWh home would pay about $28 more a month in the first year. PSE says it funds over $3.2 billion of projects. Requested ROE is not in the documents we could read.",
      src="PSE customer notice, May 2026", url="https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf"),
 dict(state="WA", utility="Puget Sound Energy", holding="Puget Energy", service="Gas", docket="UG-260006", filed="2026-02-27", req_rev=192.0, req_roe=None,
      due_basis="11-month review", due="2027-01-27", due_note="Estimate: Washington's 11-month review from filing; new rates proposed for February 2027",
      notes="Heard together with PSE's electric case. Three-year plan: $192M in 2027 (14.2%), $48.8M in 2028 and $57.8M in 2029. A 64-therm home would pay about $14 more a month in the first year.",
      src="PSE customer notice, May 2026", url="https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf"),
 dict(state="WA", utility="Cascade Natural Gas", holding="MDU Resources", service="Gas", docket="UG-260127", filed="2026-05-29", req_rev=25.1, req_roe=None, cur_note="not stated in the last decision we hold",
      due_basis="proposed rate date", due="2027-05-01", due_note="Estimate: rates proposed for May 1, 2027, so an order is needed by then",
      notes="Two-year plan: $25.1M in May 2027 (13.9%) and $18.1M in May 2028 (8.8%). A 50-therm home would pay about $5.80 more a month in the first year. The commission is holding its January hearing date for a possible settlement.",
      src="Cascade cover letter to the UTC, May 29, 2026", url="https://www.cngc.com/wp-content/uploads/PDFs/Rates-Tariffs/Pending-Tariff-Changes/2026/260127-CNGC-GRC-Advice-W26-05-01-CLtr-5-29-26.pdf"),
 dict(state="AZ", utility="Southwest Gas (Arizona)", holding="Southwest Gas Holdings", service="Gas", docket="G-01551A-26-0018", filed="2026-02-27", req_rev=101.0, req_roe=10.25,
      due_basis="company's proposed schedule", due="2027-03-17", due_note="Estimate: open meeting date in the company's proposed schedule; the commission has set no vote date",
      notes="A 10.4% rise, about $5.18 a month for the average home, at 50.08% equity. The company first asked for yearly formula adjustments, then offered to drop them in December in return for keeping its existing billing adjustment. Last raised in 2025.",
      src="Southwest Gas public notice, Arizona docket", url="https://www.swgas.com/1409225713950/NOT-26-0018-SWG-Public-Notice.pdf"),
 dict(state="DE", utility="Delmarva Power (Delaware)", holding="Exelon", service="Electric", docket="25-1555", filed="2025-12-09", req_rev=75.83, req_roe=10.5, cur_note="last Delaware electric decision not yet in our database",
      due_basis="no date published", due=None, due_note="No decision date published; interim rates in effect, refundable",
      notes="First filed at $67.8M, raised to $75.8M in August 2026 (24.25% on distribution). An 834 kWh home would pay about $11.63 more a month. Interim rates now collect 75% of the June request, refundable with interest.",
      src="Delaware PSC public comment notice, Sep 2026", url="https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/09/25-1555-Delmarva-Power-Electric-Rate-Case-Notice-for-Public-Comment-Session-no.-2.pdf"),
 dict(state="VA", utility="Virginia Natural Gas", holding="Southern Company Gas", service="Gas", docket="n/s", filed="2026-08-04", req_rev=None, req_roe=None, due_basis="no date published", due=None, due_note="No decision date published; interim rates from Jan 1, 2027, refundable",
      notes="Filed eight months after its last increase was approved, to recover about $66M of system investment. Average home would pay about $10 more a month. The dollar increase is not in the company's public summary.",
      src="Virginia Natural Gas news release, Aug 4, 2026 (company)", url="https://www.virginianaturalgas.com/news/press-releases/virginia-natural-gas-files-rate-request-to-support-continued-investment-in-safe-reliable-and-resilient-energy-delivery.html"),
 dict(state="VA", utility="Columbia Gas of Virginia", holding="NiSource", service="Gas", docket="PUR-2026-00014", filed="2026-05-07", req_rev=64.3, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; interim rates since Oct 12, 2026, refundable",
      notes="Two steps: $64.3M from October 2026 and $14.6M a year later. The average home bill would go from $97.28 to $111.12. The first step is already being charged and would be refunded with interest if the commission approves less.",
      src="Cardinal News, Jun 30, 2026", url="https://cardinalnews.org/2026/06/30/cardinal-commerce-notes-share-your-thoughts-on-columbia-gas-rate-increase-request/"),
 dict(state="KY", utility="Columbia Gas of Kentucky", holding="NiSource", service="Gas", docket="2026-00099", filed="2026-05-20", req_rev=35.97, req_roe=None, cur_note="last decision not yet in our database",
      due_basis="end of rate suspension", due="2026-12-29", due_note="Suspension of the new rates ends Dec 29, 2026; the case was submitted for decision on Dec 5",
      notes="A 17.1% rise in base-rate revenue, though part of it moves existing pipe-replacement charges into base rates. Average home (5.4 Mcf) would pay $12.31 more a month. The Attorney General and large industrial users are taking part and have filed briefs.",
      src="Kentucky PSC case file 2026-00099", url="https://psc.ky.gov/Case/ViewCaseFilings/2026-00099"),
 dict(state="CT", utility="Connecticut Light & Power (Eversource)", holding="Eversource Energy", service="Electric", docket="26-05-10", filed="2026-07-14", req_rev=727.0, req_roe=None, cur_note="last reviewed in 2018, before our database starts",
      due_basis="commission timetable, from report", due="2027-06-30", due_note="Final decision expected by the end of June 2027",
      notes="First full review since 2018. The Attorney General puts the request at $727M a year; later reports say $757M including storm costs. The average home would pay about $33 more a month (18% on delivery). New rates are proposed for Jul 1, 2027.",
      src="Connecticut Attorney General statement, Jul 14, 2026", url="https://portal.ct.gov/ag/press-releases/2026-press-releases/attorney-general-tong-statement-regarding-eversource-rate-hike-filing"),
 dict(state="NM", utility="El Paso Electric (New Mexico)", holding="Infrastructure Investments Fund", service="Electric", docket="25-00082-UT", filed="2026-03-27", req_rev=70.5, req_roe=10.7, cur_note="last New Mexico decision not yet in our database",
      due_basis="no date published", due=None, due_note="No decision date published; company asked for rates from Jan 1, 2027",
      notes="Two steps in 2027: an average 26.8% in January and a further 18.7% in October. Asks for 55.5% equity to pay for $408M of New Mexico investment. The application was amended in August and heard in December.",
      src="New Mexico PRC case page", url="https://www.prc.nm.gov/?p=33054"),
 dict(state="OK", utility="Oklahoma Gas and Electric", holding="OGE Energy", service="Electric", docket="n/s", filed="2026-09-30", req_rev=395.0, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; the company says new rates would likely start about six months after filing",
      notes="About $23.88 more a month for the average home (17.5%), to strengthen the grid. Its previous request, $332.5M, was cut to $126.7M in 2025.",
      src="GCN, Oct 7, 2026", url="https://gcn.com/seeks-395-million-rate-hike-first/22232/"),
 dict(state="NJ", utility="New Jersey Natural Gas", holding="New Jersey Resources", service="Gas", docket="GR26060278", filed="2026-06-01", req_rev=158.33, req_roe=10.1,
      due_basis="end of rate suspension", due="2027-03-01", due_note="Rates are suspended until Mar 1, 2027 unless the board decides earlier or extends again",
      notes="Filed at $157.6M and updated to $158.3M in September. New Jersey gas cases usually settle; the state's recent settlements set the ROE at 9.5% to 9.6%.",
      src="NJ BPU second suspension order, Oct 14, 2026", url="https://www.nj.gov/bpu/pdf/boardorders/2026/20261014/IIA%20ORDER%20NJNG%20Base%20Rate%20Case%202nd%20Suspension.pdf"),
 dict(state="SD", utility="MidAmerican Energy (South Dakota gas)", holding="Berkshire Hathaway Energy", service="Gas", docket="NG26-006", filed="2026-08-19", req_rev=8.9, req_roe=10.5, cur_note="South Dakota settlements usually keep the ROE confidential",
      due_basis="no date published", due=None, due_note="No decision date published; company asked for rates from Feb 1, 2027, which the commission has suspended",
      notes="Covers about 115,000 South Dakota gas customers. The commission suspended the proposed rates in September and is hiring consultants to review the filing.",
      src="South Dakota PUC docket NG26-006", url="https://puc.sd.gov/Dockets/NaturalGas/2026/NG26-006.aspx"),
 dict(state="NH", utility="Liberty Utilities (EnergyNorth Natural Gas)", holding="Algonquin Power & Utilities", service="Gas", docket="DG 26-037", filed="2026-07-30", req_rev=35.81, req_roe=None, cur_roe=9.3,
      due_basis="date requested by company", due="2027-08-01", due_note="Company asked for an order by Aug 1, 2027; tariffs are suspended to Sep 1, 2027",
      notes="Would raise the average home heating bill by about 16.5% in total. The company also asked for temporary rates of about $10.9M from November 2026. The current 9.3% ROE comes from its last settlement.",
      src="New Hampshire PUC Order No. 28,244", url="https://new-hampshire.libertyutilities.com/uploads/26-037-2026-08-17-nhpuc-order-28244.pdf"),
 dict(state="CO", utility="Black Hills Colorado Electric", holding="Black Hills Corp.", service="Electric", docket="26AL-0232E", filed="2026-06-12", req_rev=26.7, req_roe=10.5, cur_note="not stated in the 2025 decision we hold",
      due_basis="commission timetable, from report", due="2027-03-15", due_note="Estimate: decision expected in mid-March 2027",
      notes="Homes would pay about 14.7% more, or about 8.8% after refunds from two clean-energy accounts. Asks for 51.02% equity. Its last increase was approved in March 2025.",
      src="GCN, 2026", url="https://gcn.com/black-hills-corp-seeks-million-rate/20399/"),
 dict(state="MI", utility="Consumers Energy", holding="CMS Energy", service="Gas", docket="n/s", filed="2026-12-18", req_rev=216.0, req_roe=None,
      due_basis="10-month legal deadline", due="2027-10-18", due_note="Estimate: Michigan's 10-month deadline from filing",
      notes="Filed two months after a $139M gas increase was approved. Homes would pay about 8.5% more. The Attorney General has criticized the timing.",
      src="Michigan AG press release, Dec 18, 2026", url="https://www.michigan.gov/ag/news/press-releases/2026/12/18/consumers-energy-files-yet-another-natural-gas-rate-hike-request"),
]
def _e(d, stage, what, src, url, est=False):
    r = dict(d=d, stage=stage, what=what, src=src, url=url)
    if est: r["est"] = True
    return r
_pet = ("Agreed schedule in Duke's petition", "https://indianacapitalchronicle.com/wp-content/uploads/2026/11/NEW-CAUSE_DEI_Verified-Petition_113026.pdf")
_puco = ("PUCO bulletin", "https://content.govdelivery.com/accounts/OHPUC/bulletins/431ec3b")
_pse = ("Washington UTC case page", "https://www.utc.wa.gov/puget-sound-energy-grc-ue-260005-and-ug-260006-consolidated-0")
_pse_n = ("PSE customer notice", "https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf")
_cng = ("Washington UTC case page", "https://www.utc.wa.gov/cascade-natural-gas-grc-ug-260127")
_swg = ("Southwest Gas public notice", "https://www.swgas.com/1409225713950/NOT-26-0018-SWG-Public-Notice.pdf")
_del = ("Delaware PSC Order 11037", "https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/08/Regular-Item-1a-Docket-25-1555-Order-11037-08-05-2026-2.pdf")
_ky = ("Kentucky PSC case file", "https://psc.ky.gov/Case/ViewCaseFilings/2026-00099")
_ct = ("NBC Connecticut", "https://www.nbcconnecticut.com/news/local/eversource-rate-hike-heres-how-connecticut-customers-can-weigh-in-on-the-proposed-increase/3803810/")
_nh = ("NH PUC Order No. 28,244", "https://new-hampshire.libertyutilities.com/uploads/26-037-2026-08-17-nhpuc-order-28244.pdf")
_psev = [_e("2026-09-29", "comment", "Public comment hearing, Lacey", *_pse), _e("2026-10-07", "comment", "Public comment hearing, virtual", *_pse),
         _e("2026-11-03", "hearings", "Evidentiary hearing (Nov 3–5)", *_pse), _e("2027-01-27", "order", "Decision due (11 months from filing)", *_pse_n, est=True),
         _e("2027-02-01", "rates", "New rates proposed to start (February 2027)", *_pse_n, est=True)]
_S.update({
 "Cause 46507": dict(events=[_e("2027-03-09", "comment", "Consumer advocate and intervenors file testimony", *_pet), _e("2027-04-26", "hearings", "Evidentiary hearing (Apr 26–May 7)", *_pet),
     _e("2027-09-22", "order", "Final order requested by this date", *_pet)], sched_note="Dates are from the schedule agreed by the parties; the commission can change them."),
 "26-0347-EL-AIR": dict(events=[_e("2026-12-02", "comment", "Public hearing, Cleveland", *_puco), _e("2026-12-09", "comment", "Public hearing, Akron", *_puco), _e("2026-12-17", "comment", "Public hearing, Toledo", *_puco),
     _e("2027-03-01", "hearings", "Evidentiary hearing starts, Columbus", *_puco)], sched_note="The commission has not published a decision date."),
 "Case 9888": dict(events=[_e("2026-11-06", "hearings", "Evidentiary hearings begin", "Maryland Office of People's Counsel", "https://content.govdelivery.com/accounts/MDOPC/bulletins/42c56f5"),
     _e("2027-01-28", "order", "Initial 180-day suspension ends", "Maryland PSC Order No. 92503", "https://psc.maryland.gov/wp-content/uploads/2026/07/Second_Errata-to-Order-No.-92503-9888.pdf", est=True)],
     sched_note="The commission can extend the suspension, so the order could come later."),
 "UE-260005": dict(events=list(_psev), sched_note="Heard together with the gas case, UG-260006."),
 "UG-260006": dict(events=list(_psev), sched_note="Heard together with the electric case, UE-260005."),
 "UG-260127": dict(events=[_e("2027-01-26", "hearings", "Hearing, Lacey and online (held for a possible settlement)", *_cng),
     _e("2027-05-01", "rates", "New rates proposed to start", "Cascade cover letter", "https://www.cngc.com/wp-content/uploads/PDFs/Rates-Tariffs/Pending-Tariff-Changes/2026/260127-CNGC-GRC-Advice-W26-05-01-CLtr-5-29-26.pdf", est=True)],
     sched_note="The schedule was revised twice in October 2026."),
 "G-01551A-26-0018": dict(events=[_e("2026-10-22", "comment", "Telephone comment meetings (Oct 22–28, Nov 3)", *_swg), _e("2026-12-07", "hearings", "Evidentiary hearing (Dec 7–14)", *_swg),
     _e("2027-03-17", "order", "Commission vote, on the company's proposed schedule", "Southwest Gas application", "https://swgas.com/1409225516460/2026-AZ-General-Rate-Case.pdf", est=True)],
     sched_note="The commission has not set a vote date; new rates are expected in spring 2027."),
 "25-1555": dict(events=[_e("2026-07-09", "interim", "Interim rates of $34.3M start", *_del), _e("2026-09-23", "comment", "Public comment session, Dover", "Delaware PSC notice", "https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/09/25-1555-Delmarva-Power-Electric-Rate-Case-Notice-for-Public-Comment-Session-no.-2.pdf"),
     _e("2026-12-09", "interim", "Interim rates rise to $51.5M", *_del)], sched_note="Evidentiary hearings will be announced in a further public notice."),
 "n/s|Virginia Natural Gas": dict(events=[_e("2027-01-01", "interim", "Interim rates start, refundable", "Company news release", "https://www.virginianaturalgas.com/news/press-releases/virginia-natural-gas-files-rate-request-to-support-continued-investment-in-safe-reliable-and-resilient-energy-delivery.html")],
     sched_note="No hearing dates found yet."),
 "PUR-2026-00014": dict(events=[_e("2026-10-12", "interim", "First step charged as interim rates", "Cardinal News, Sep 25, 2026", "https://cardinalnews.org/2026/09/25/as-temperatures-dip-columbia-gas-rates-set-to-rise/"),
     _e("2026-12-15", "hearings", "Public hearing, Richmond", "Cardinal News, Sep 25, 2026", "https://cardinalnews.org/2026/09/25/as-temperatures-dip-columbia-gas-rates-set-to-rise/")], sched_note="The commission has not published a decision date."),
 "2026-00099": dict(events=[_e("2026-11-02", "hearings", "Evidentiary hearing", *_ky), _e("2026-12-29", "order", "Rate suspension ends", *_ky, est=True)],
     sched_note="Final briefs were filed on Dec 4, 2026 and the case stood submitted for decision from Dec 5."),
 "26-05-10": dict(events=[_e("2026-12-09", "comment", "Final public hearing, online", *_ct), _e("2027-01-27", "comment", "Written comments close", *_ct),
     _e("2027-06-30", "order", "Final decision expected by this date", *_ct, est=True), _e("2027-07-01", "rates", "New rates proposed to start", *_ct, est=True)], sched_note="Dates are from a news report of the regulator's timetable."),
 "25-00082-UT": dict(events=[_e("2026-12-09", "hearings", "Evidentiary hearing (Dec 9–22), online", "New Mexico PRC case page", "https://www.prc.nm.gov/?p=33054")], sched_note="The commission has not published a decision date."),
 "n/s|Oklahoma Gas and Electric": dict(events=[], sched_note="No hearing schedule found yet."),
 "GR26060278": dict(events=[_e("2027-03-01", "order", "Current rate suspension ends", "NJ BPU suspension order", "https://www.nj.gov/bpu/pdf/boardorders/2026/20261014/IIA%20ORDER%20NJNG%20Base%20Rate%20Case%202nd%20Suspension.pdf", est=True)],
     sched_note="The case is before an administrative law judge."),
 "NG26-006": dict(events=[], sched_note="No hearing date published on the docket."),
 "DG 26-037": dict(events=[_e("2026-10-06", "hearings", "Hearing on temporary rates", *_nh), _e("2027-08-01", "order", "Order requested by the company", *_nh, est=True),
     _e("2027-09-01", "rates", "Tariff suspension ends", *_nh, est=True)], sched_note="Final hearing dates are not yet set."),
 "26AL-0232E": dict(events=[_e("2027-03-15", "order", "Decision expected (mid-March)", "GCN report", "https://gcn.com/black-hills-corp-seeks-million-rate/20399/", est=True)], sched_note="Timing is from a news report; hearing dates not found."),
 "n/s|Consumers Energy": dict(events=[_e("2027-10-18", "order", "10-month legal deadline", "Michigan AG press release", "https://www.michigan.gov/ag/news/press-releases/2026/12/18/consumers-energy-files-yet-another-natural-gas-rate-hike-request", est=True)], sched_note="Newly filed; no schedule yet."),
})

# Pending cases batch 2, collected Dec 22, 2026. Same placement as pending-01.
CAL += [
 dict(state="OH", utility="Duke Energy Ohio", holding="Duke Energy", service="Electric", docket="26-0132-EL-AIR", filed="2026-03", req_rev=90.2, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; settled rates would start in mid-2027 if approved",
      notes="A December settlement would add $6.16 a month for a typical home, down from the $8.32 first asked. Staff had supported 5.93% to 7.35% more distribution revenue. The commission still has to approve it. A separate gas case is also pending.",
      src="Ohio Consumers' Counsel fact sheet", url="https://occ.ohio.gov/factsheet/duke-energy-ohio-rate-increase-26-0132-el-air"),
]
_oc = ("Ohio Consumers' Counsel", "https://occ.ohio.gov/factsheet/duke-energy-ohio-rate-increase-26-0132-el-air")
_S.update({
 "26-0132-EL-AIR": dict(events=[
    dict(d="2026-12-01", stage="comment", what="Public hearing, Middletown", src=_oc[0], url=_oc[1]),
    dict(d="2026-12-10", stage="comment", what="Public hearings, Cincinnati and Hamilton", src=_oc[0], url=_oc[1]),
    dict(d="2027-01-20", stage="hearings", what="Evidentiary hearing on the settlement, Columbus", src="Fox19 report, Dec 18, 2026", url="https://www.fox19.com/2026/12/18/duke-energy-reduces-proposed-rate-hike-ohio-governor-rips-13-proposed-increase-hoosiers/")],
    sched_note="The $90.2M figure, the January hearing date and the settlement terms are from local news reports."),
})

# Pending cases batch 3, collected Dec 22, 2026. Same placement as pending-01.
_nd52 = ("North Dakota PSC scheduling order, Dec 2026", "https://www.psc.nd.gov/webdocs/case/26-0052/026-010.pdf")
_xq = ("Xcel Energy third-quarter 2026 earnings report", "https://www.sec.gov/Archives/edgar/data/72903/000007290326000178/xcelearningsreleaseq32026.htm")
_aq = ("AEP 10-Q, second quarter 2026", "https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm")
_ap = ("Cardinal News, Oct 1, 2026", "https://cardinalnews.org/2026/10/01/regulators-prepare-to-hear-appalachian-powers-case-for-raising-rates/")
_od = ("Cardinal News, Oct 16, 2026", "https://cardinalnews.org/2026/10/16/old-dominion-power-rate-increase-request-heads-to-state-regulators/")
_nd = ("Xcel Energy application, ND PSC", "https://www.psc.nd.gov/webdocs/case/26-0052/001-010.pdf")
CAL += [
 dict(state="VA", utility="Appalachian Power", holding="American Electric Power", service="Electric", docket="PUR-2026-00044", filed="2026-05", req_rev=61.4, req_roe=10.5,
      due_basis="legal deadline", due="2027-01-15", due_note="Final order due by Jan 15, 2027, per news report",
      notes="Homes would pay about $9.10 more a month. Commission staff want base revenue cut by $5.5M instead, with a 9.65% ROE; the Attorney General's witness proposed 9.325%. New rates would start no earlier than March 2027.",
      positions=[("Commission staff", 9.65), ("Attorney General", 9.325)], src=_ap[0], url=_ap[1]),
 dict(state="VA", utility="Kentucky Utilities (Old Dominion Power)", holding="PPL", service="Electric", docket="PUR-2026-00051", filed="2026-04", req_rev=19.0, req_roe=10.95,
      due_basis="no date published", due=None, due_note="No decision date found; company wants new rates from Feb 1, 2027",
      notes="A 22.4% rise: about $36.66 more a month for a 1,000 kWh home. Commission staff support $11.9M and a 9.8% ROE, or about $23 a month.",
      positions=[("Commission staff", 9.8)], src=_od[0], url=_od[1]),
 dict(state="NM", utility="Southwestern Public Service (New Mexico)", holding="Xcel Energy", service="Electric", docket="n/s", filed="2025-11", req_rev=168.0, req_roe=10.5,
      due_basis="company estimate", due=None, due_note="Decision was expected by the end of 2026; none found yet",
      notes="A June 2026 settlement would allow $90M (7.7%), a 9.5% ROE and 54.7% equity. Commission staff oppose parts of it. The hearing examiners recommended approval in October with minor changes.",
      src=_xq[0], url=_xq[1]),
 dict(state="TX", utility="Southwestern Electric Power (Texas)", holding="American Electric Power", service="Electric", docket="PUCT 58819", filed="2025-10-14", req_rev=95.0, req_roe=10.75,
      due_basis="no date published", due=None, due_note="AEP expected an order by the end of 2026; none found yet",
      notes="A settlement with staff and all intervenors would allow $47.5M net and a 9.53% ROE, raising a 1,000 kWh home's bill 7.7% to about $145.72 a month, plus a surcharge back to March 2026.",
      positions=[("Commission staff", 9.6)], src="Energy and Policy Institute report on the settlement", url="https://energyandpolicy.org/aep-swepco-customer-bills/"),
 dict(state="TX", utility="Electric Transmission Texas", holding="AEP / Berkshire Hathaway Energy", service="Electric", docket="PUCT 59642", filed="2026-04-20", req_rev=42.1, req_roe=10.5,
      due_basis="no date published", due=None, due_note="No decision date published; interim rates since Aug 1, 2026, refundable",
      notes="A transmission-only company. The parties signed an amended settlement on Aug 28, 2026: yearly revenue of $404.8M against $439.3M asked, a 9.60% ROE and 41% equity. The commission has not yet signed a final order. It asked for 45% equity.",
      src="PUCT Docket 59642, revised proposed order (item 100)", url="https://interchange.puc.texas.gov/search/documents/?controlNumber=59642&itemNumber=100"),
 dict(state="ND", utility="Northern States Power (North Dakota gas)", holding="Xcel Energy", service="Gas", docket="PU-26-52", filed="2026-01-30", req_rev=13.761, req_roe=10.85, cur_note="9.9% was approved in 2024, per the application",
      due_basis="no date published", due=None, due_note="No decision date set; the scheduling order sets testimony dates through Apr 30, 2027",
      notes="An 11.9% rise at 52.5% equity on a $235M rate base. Interim rates of about $12M have been charged since April 1, 2026.",
      src=_nd[0], url=_nd[1]),
]
_S.update({
 "PUR-2026-00044": dict(events=[_e("2026-10-19", "comment", "Public comment hearing", *_ap), _e("2026-10-20", "hearings", "Evidentiary hearing", *_ap), _e("2027-01-15", "order", "Final order due", *_ap), _e("2027-03-01", "rates", "Earliest start for new rates", *_ap)], sched_note="Dates are from a news report."),
 "PUR-2026-00051": dict(events=[_e("2026-11-12", "hearings", "Public hearing", *_od), _e("2027-02-01", "rates", "New rates proposed to start", *_od, est=True)], sched_note="The commission has not published a decision date."),
 "n/s|Southwestern Public Service (New Mexico)": dict(events=[_e("2026-10-23", "rec", "Hearing examiners recommended approving the settlement", *_xq)], sched_note="The last update we could read was from early November 2026."),
 "PUCT 58819": dict(events=[], sched_note="The settlement is awaiting a commission vote."),
 "PUCT 59642": dict(events=[_e("2026-08-01", "interim", "Interim rates start, refundable", *_aq)], sched_note="The hearing schedule was suspended in July 2026 because of the settlement."),
 "PU-26-52": dict(events=[_e("2026-04-01", "interim", "Interim rates start, refundable", *_xq),
    _e("2027-02-05", "comment", "PSC staff testimony due", *_nd52), _e("2027-03-26", "comment", "Company rebuttal testimony due", *_nd52),
    _e("2027-04-12", "comment", "Staff reply testimony due", *_nd52), _e("2027-04-30", "comment", "Company reply testimony due", *_nd52)],
    sched_note="The scheduling order sets testimony dates through Apr 30, 2027; no hearing or decision date is set yet.", sched_checked="2026-12-24"),
})

# Pending cases batch 4, collected Dec 22, 2026. Same placement as pending-01.
_rw = ("Rocky Mountain Power application, May 12, 2026", "https://wyofile.com/wp-content/uploads/RMP-rate-hike-request-to-WyPSC-May-2026.pdf")
CAL += [
 dict(state="WY", utility="Rocky Mountain Power (Wyoming)", holding="PacifiCorp (Berkshire Hathaway Energy)", service="Electric", docket="n/s", filed="2026-05-12", req_rev=70.5, req_roe=9.7,
      due_basis="no date published", due=None, due_note="No decision date found; company wants new rates from Mar 15, 2027",
      notes="An 8.8% rise overall: $68.3M from Mar 15, 2027 and a net $2.2M from Apr 1, 2027. The company asks for a 50% equity share and a 7.56% overall return. Its ROE today is 9.5%.",
      src=_rw[0], url=_rw[1]),
]
_S.update({
 "n/s|Rocky Mountain Power (Wyoming)": dict(events=[_e("2027-03-15", "rates", "Company's requested start for new rates", *_rw, est=True)],
      sched_note="Hearing dates not found yet."),
})

# Pending cases batch 5, collected Dec 22, 2026. Same placement as pending-01.
_ea = ("Entergy Arkansas rate case page", "https://www.entergyarkansas.com/ratecase2026")
_eb = ("Entergy filing summary, Oct 2026", "https://s201.q4cdn.com/714390239/files/doc_downloads/2026/10/v2/E-AR-base-rate-case-filing.pdf")
_sp = ("Spire 8-K, Nov 2, 2026", "https://www.sec.gov/Archives/edgar/data/0001126956/000119312526443825/sr-20261102.htm")
_se = ("Sempra 8-K, Jun 15, 2026", "https://www.sec.gov/Archives/edgar/data/0001032208/000103220826000037/sempra-20260615.htm")
_sd = ("SDG&E rate case page", "https://sdge.com/GRC")
_mi = ("Citizens Utility Board update, Dec 3, 2026", "https://www.citizensutilityboard.org/blog/2026/12/03/update-on-rate-hike-battles-before-the-illinois-commerce-commission-icc/")
_mf = "Filed Mar 20, 2026. The Citizens Utility Board argues for a 9.45%% ROE and a cut of about %s."
CAL += [
 dict(state="AR", utility="Entergy Arkansas", holding="Entergy", service="Electric", docket="26-001-U", filed="2026-02-27", req_rev=44.6, req_roe=9.7,
      due_basis="company target", due="2026-12-31", due_note="Company expected a decision in Dec 2026; none found by Dec 22, 2026",
      notes="First full rate case in ten years. It would also fold the yearly formula rate plan charges into base rates. The company shows almost no change for homes overall and about 7% more for small businesses.", src=_ea[0], url=_ea[1]),
 dict(state="CA", utility="San Diego Gas & Electric", holding="Sempra", service="Electric", docket="A.26-06-015", filed="2026-06-15", req_rev=280.0, req_roe=None,
      due_basis="company request", due="2027-12-31", due_note="Company asked for a proposed decision by the end of 2027", cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2028 general rate case covering electric and gas. Asks for about $3.8B in 2028, $280M (8.1%) more than its 2027 estimate. A typical home would pay about $14.03 more a month for electricity and $8.45 more for gas.", src=_sd[0], url=_sd[1]),
 dict(state="CA", utility="Southern California Gas", holding="Sempra", service="Gas", docket="A.26-06-014", filed="2026-06-15", req_rev=None, req_roe=None,
      due_basis="company request", due="2027-12-31", due_note="Company asked for a proposed decision by the end of 2027", cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2028 general rate case. Asks for a $5.096B revenue requirement in 2028, then 6.2%, 5.8% and 5.5% more in the next three years. An average home would pay about $5.67 more a month in 2028.", src=_se[0], url=_se[1]),
 dict(state="MO", utility="Spire Missouri", holding="Spire Inc.", service="Gas", docket="GR-2027-0075", filed="2026-11-02", req_rev=228.0, req_roe=10.5,
      due_basis="11-month legal deadline", due="2027-10-02", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Of the $228M, $57M would already be collected through a pipe replacement charge, so $171M is new. The company asks for a 55% equity share and a $5.1B rate base.", src=_sp[0], url=_sp[1]),
 dict(state="IL", utility="MidAmerican Energy (Illinois)", holding="Berkshire Hathaway Energy", service="Electric", docket="26-0331", filed="2026-03-20", req_rev=26.1, req_roe=10.25,
      due_basis="consumer group estimate", due="2027-02-15", due_note="Expected around mid-February 2027 (Citizens Utility Board)", notes=_mf % "28% ($7.25M)", src=_mi[0], url=_mi[1]),
 dict(state="IL", utility="MidAmerican Energy (Illinois gas)", holding="Berkshire Hathaway Energy", service="Gas", docket="26-0332", filed="2026-03-20", req_rev=7.5, req_roe=10.5,
      due_basis="consumer group estimate", due="2027-02-15", due_note="Expected around mid-February 2027 (Citizens Utility Board)", notes=_mf % "31% ($2.3M)", src=_mi[0], url=_mi[1]),
]
_S.update({
 "26-001-U": dict(events=[_e("2026-11-04", "hearings", "Evidentiary hearing (Nov 4–5), Little Rock", *_ea), _e("2027-01-01", "rates", "Company's target for new rates", *_eb, est=True)], sched_note="The commission has not published a decision date we could find."),
 "A.26-06-015": dict(events=[_e("2026-12-09", "comment", "Virtual public hearings (Dec 9–10)", *_sd), _e("2028-01-01", "rates", "Requested start for new rates", *_se, est=True)], sched_note="No commission schedule found yet."),
 "A.26-06-014": dict(events=[_e("2028-01-01", "rates", "Requested start for new rates", *_se, est=True)], sched_note="No commission schedule found yet."),
 "GR-2027-0075": dict(events=[_e("2027-10-01", "rates", "New rates expected by October 2027", *_sp, est=True)], sched_note="Hearings are not scheduled yet."),
 "26-0331": dict(events=[], sched_note="A decision is expected around mid-February 2027."),
 "26-0332": dict(events=[], sched_note="A decision is expected around mid-February 2027."),
})

# Pending cases batch 6, collected Dec 23, 2026. Same placement as pending-01.
_ew = ("WKTN, notice of public hearings", "https://wktn.com/featured/public-hearings-scheduled-on-enbridge-gas-ohio-rate-increase-application/")
_eq = ("Enbridge third quarter 2026 report", "https://newsfile.futunn.com/public/NN-PersistNoticeAttachment/7781/20261106/911_CSA_SEDAR_PLUS_NOTICE_RECORD_ID_2542608_en-us_0.pdf")
_cg = ("Brakey Energy, Ohio energy report, Oct 2026", "https://www.brakeyenergy.com/ohio-energy-report-october/")
CAL += [
 dict(state="OH", utility="Enbridge Gas Ohio", holding="Enbridge", service="Gas", docket="25-1097-GA-AIR", filed="2025-12-31", req_rev=163.1, req_roe=None,
      due_basis="company expectation", due="2027-03-31", due_note="Company expects a decision by the end of March 2027",
      notes="A September 2026 settlement with commission staff and business customers would raise rates by about $145M, with a 9.59% ROE and a 52.87% equity share. The state consumer advocate opposes it. Staff had supported $113M to $129M.", src=_ew[0], url=_ew[1]),
 dict(state="OH", utility="Columbia Gas of Ohio", holding="NiSource", service="Gas", docket="26-0965-GA-AIR", filed="2026-10-19", req_rev=158.8, req_roe=10.25,
      due_basis="no date published", due=None, due_note="No decision date published; the company wants new rates from January 2028",
      notes="A three-year plan: $158.8M (9.37%) in 2028, $103.2M in 2029 and $89.3M in 2030, after folding three surcharges into base rates.", src=_cg[0], url=_cg[1]),
]
_S.update({
 "25-1097-GA-AIR": dict(events=[dict(d="2026-09-29", stage="hearings", what="Evidentiary hearing, Columbus", src=_ew[0], url=_ew[1]), dict(d="2027-03-01", stage="rates", what="New rates expected to start", src=_eq[0], url=_eq[1], est=True)], sched_note="The commission has not published a decision date."),
 "26-0965-GA-AIR": dict(events=[dict(d="2028-01-01", stage="rates", what="Requested start for new rates", src=_cg[0], url=_cg[1], est=True)], sched_note="Hearings are not scheduled yet."),
})

# Pending cases batch 7, collected Dec 23, 2026. Same placement as pending-01.
_dn = ("Dominion Energy North Carolina, public notice", "https://www.dominionenergy.com/-/media/content/rates-and-tariffs/pdfs/north-carolina/notice-of-application-for-general-rate-increase-and-public-hearings.pdf")
_dh = ("North Carolina Utilities Commission hearing calendar", "https://www.ncuc.gov/hearings/hearings.html")
CAL += [
 dict(state="NC", utility="Dominion Energy North Carolina", holding="Dominion Energy", service="Electric", docket="E-22, Sub 765", filed="2026-04-30", req_rev=36.818, req_roe=10.5,
      due_basis="company expectation", due="2027-02-28", due_note="The company's notice expects a decision in January or February 2027",
      notes="The company asked for about 12% more. It planned to charge the new rates from December 1, 2026, with refunds if the commission allows less.", src=_dn[0], url=_dn[1]),
]
_S.update({
 "E-22, Sub 765": dict(events=[dict(d="2026-11-20", stage="hearings", what="Expert witness hearing, Raleigh", src=_dh[0], url=_dh[1]), dict(d="2027-03-01", stage="rates", what="Final rates expected to start", src=_dn[0], url=_dn[1], est=True)], sched_note="The commission has not published a decision date."),
})
# Pending cases batch 8, collected Dec 23, 2026. Same placement as pending-01.
_im = ("Indiana Utility Regulatory Commission interim order, Dec 9, 2026", "https://www.in.gov/iurc/files/ord_46454_120926.pdf")
CAL += [
 dict(state="IN", utility="Indiana Michigan Power", holding="American Electric Power", service="Electric", docket="Cause 46454", filed="2026-08-26", req_rev=-42.0, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published",
      notes="A three-year plan for 2027 to 2029 that starts with a cut of about $42M. Large load customers are left out of the cut. Homes would get an extra credit of about $17M a year. A temporary bill credit starts January 1, 2027, until the final order.", src=_im[0], url=_im[1]),
]
_S.update({
 "Cause 46454": dict(events=[dict(d="2027-01-01", stage="interim", what="Temporary bill credit starts", src=_im[0], url=_im[1])], sched_note="The commission has not published a decision date."),
})
# Pending cases batch 9, collected Dec 23, 2026. Same placement as pending-01.
CAL += [
 dict(state="FL", utility="Florida City Gas", holding="Chesapeake Utilities", service="Gas", docket="20260026-GU", filed="2026-04-20", req_rev=46.9, req_roe=11.25,
      due_basis="company target", due=None, due_note="New rates planned for early 2027",
      notes="The total is $63.3M, of which $16.4M moves from an existing pipe replacement charge into base rates. The company asks for 50.14% equity. The average home would pay $13.57 more a month (24.29%).", src="Company notice to customers", url="https://www.floridacitygas.com/wp-content/uploads/FCG26-118-Rate-Case-Notice-to-Customers_ADA2.pdf"),
 dict(state="IN", utility="Anderson Municipal Light & Power", holding="City of Anderson", service="Electric", docket="Cause 46397", filed="2026-04-24", req_rev=12.037433, req_roe=None,
      due_basis="no date published", due=None, due_note="Settled; final order not yet published",
      notes="City-owned utility, so no ROE is asked. The city and the state consumer counselor settled on $10.05M (10.50%).", src="Consumer counselor settlement testimony, Aug 28, 2026", url="https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/ba4d9a93-56a5-f111-b8de-001dd80673f1/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=46397_OUCC%20Public%20Exhibit%20No%201-S_Settlement%20Testimony%20of%20OUCC%20Witness%20Thomas%20W%20Malan_08-28-2026.pdf"),
]
# Pending cases batch 10, collected Dec 23, 2026. Same placement as pending-01.
_txp="https://interchange.puc.texas.gov/Documents/"
CAL += [
 dict(state="TX", utility="Pedernales Electric Cooperative", holding="Member-owned cooperative", service="Electric", docket="PUCT 59756", filed="2026-05-28", req_rev=89.591606, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The cooperative asks for $96.5M a year. The increase is measured from its last full case in 2001.", src="Texas PUC preliminary order, Aug 20, 2026", url=_txp+"59756_52_1675916.PDF"),
 dict(state="TX", utility="CPS Energy", holding="City of San Antonio", service="Electric", docket="PUCT 59968", filed="2026-07-17", req_rev=None, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The city-owned utility asks to raise its rate from $3.18 to $3.35 per kilowatt a year. Its last full case was in 2007.", src="Texas PUC preliminary order, Dec 3, 2026", url=_txp+"59968_70_1706730.PDF"),
 dict(state="TX", utility="Bryan Texas Utilities", holding="City of Bryan", service="Electric", docket="PUCT 58830", filed="2025-10-30", req_rev=-6.921315, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The city-owned utility asks for $31.8M a year, less than its 2023 rates bring in. Its last full case was in 2001.", src="Texas PUC preliminary order, May 7, 2026", url=_txp+"58830_31_1639510.PDF"),
]
# Pending cases batch 11, collected Dec 23, 2026. Same placement as pending-01.
CAL += [
 dict(state="AK", utility="Alaska Electric Light and Power", holding="Avista Corp.", service="Electric", docket="TA545-1", filed="2026-05", req_rev=10.0, req_roe=13.2,
      due_basis="company expectation", due=None, due_note="Company expects a decision by August 2027",
      notes="An increase of 25.1% in base rates in Juneau, with 58.33% equity. The company also asked for 12.5% from late June 2026 as a temporary, refundable step.", src="Avista investor presentation, May 2026", url="https://www.sec.gov/Archives/edgar/data/104918/000119312526221870/ava-ex99_1.htm"),
]
# Pending cases batch 12, collected Dec 24, 2026. Same placement as pending-01.
CAL += [
 dict(state="NM", utility="New Mexico Gas Company", holding="Bernhard Capital Partners", service="Gas", docket="n/s", filed="2026-12-21", req_rev=94.4, req_roe=10.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision during 2027 and new rates in January 2028",
      notes="A typical home bill would rise 25.5%, or $12.31 a month at 50 therms. The fixed monthly charge would go from $12.40 to $17.30. The current allowed ROE is 9.375%.", src="New Mexico Gas Company; Santa Fe New Mexican, Dec 21, 2026", url="https://www.nmgco.com/en/new_rates_proposed"),
]

# Pending cases batch 13, collected Dec 24, 2026. Same placement as pending-01.
_md=("MDU Resources third quarter 2026 slides","https://s25.q4cdn.com/697625600/files/content_files/Q3-2026-Earnings-Slide-Deck.pdf")
_ut=("Unitil third quarter 2026 earnings call","https://www.fool.com/earnings/call-transcripts/2026/11/03/unitil-corp-utl-q3-2026-earnings-call-transcript/")
CAL += [
 dict(state="ND", utility="Montana-Dakota Utilities (North Dakota)", holding="MDU Resources", service="Electric", docket="PU-26-241", filed="2026-06-30", req_rev=34.5, req_roe=10.8,
      due_basis="no date published", due=None, due_note="No decision date published; the review is expected to run into 2027",
      notes="A 14.5% rise overall and about $19.10 a month for a typical home. Interim rates of about $26.3M a year began Sep 1, 2026, refundable. The company asks for a 50.159% equity share.", src="Montana-Dakota Utilities testimony, North Dakota PSC", url="https://www.psc.nd.gov/webdocs/case/26-0241/001-020.pdf"),
 dict(state="MT", utility="Montana-Dakota Utilities (Montana)", holding="MDU Resources", service="Electric", docket="2025.09.072", filed="2025-09-30", req_rev=14.1, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; settlement awaiting a commission vote as of Nov 2026",
      notes="All parties settled on Jun 5, 2026 at $10.0M a year and a 9.65% ROE. Interim rates of $10.4M a year began Apr 1, 2026, refundable.", src=_md[0], url=_md[1]),
 dict(state="AK", utility="Golden Valley Electric Association", holding="Member-owned cooperative", service="Electric", docket="n/s", filed="2025-12-01", req_rev=10.7, req_roe=None,
      due_basis="commission deadline", due=None, due_note="The co-op expects the review to run through February 2027",
      notes="Member-owned, so there is no ROE. Asks for 6.7% more overall, or 8.3% on the home energy rate. An interim 7.4% rise began Jan 15, 2026, refundable.", src="Alaska Energy Transparency Project, Dec 13, 2025; Golden Valley Electric Association", url="https://www.akenergytransparency.org/news/gvea-files-rate-case-with-the-rca"),
 dict(state="NH", utility="Northern Utilities (New Hampshire)", holding="Unitil Corp.", service="Gas", docket="DG 26-008", filed="2026-04-01", req_rev=9.8, req_roe=None,
      due_basis="company expectation", due=None, due_note="Company expects permanent rates from Apr 1, 2027",
      notes="Temporary rates of $5.5M a year began Jun 1, 2026. The company also asks for two yearly step increases. The ROE allowed today is 9.3%.", src="Unitil investor presentation, May 5, 2026", url="https://investors.unitil.com/static-files/25065fc8-b4db-4d4a-9855-bd798a1395c3"),
 dict(state="ME", utility="Northern Utilities (Maine)", holding="Unitil Corp.", service="Gas", docket="2026-00049", filed="2026-06-01", req_rev=10.4, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published",
      notes="About $11 a month more on average in delivery charges. The ROE allowed today is 9.35%.", src=_ut[0], url=_ut[1]),
]

CAL += [
 dict(state="KY", utility="Navitas KY NG", holding="Navitas Utility", service="Gas", docket="2025-00332", filed="2026-08-26", req_rev=0.575149, req_roe=None,
      due_basis="commission deadline", due="2027-02-26", due_note="New rates can start on this day if the commission has not ruled",
      notes="First filed in October 2025 and amended on Aug 26, 2026. Commission staff found a need for $697,660. Interim rates approved Dec 22, 2025, refundable.", src="Kentucky PSC order, Oct 21, 2026", url="https://psc.ky.gov/pscscf/2025%20Cases/2025-00332//20261021_PSC_ORDER.pdf"),
]

for _c in CAL:
    _k = _c["docket"] if _c["docket"] != "n/s" else "n/s|" + _c["utility"]
    _c.update(sched_checked="2026-12-22", events=[], sched_note="")
    _c.update(_S.get(_k, {}))
