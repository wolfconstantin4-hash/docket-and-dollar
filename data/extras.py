"""Per-decision extras, keyed by (docket, utility-prefix) or docket.
REC: who recommended what (ROE %, equity % or None, witness or ""). Only from the cited order.
ISSUES: 2-4 key issues in our own words, from the cited source."""
CV = "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M591/K833/591833054.PDF"
CV22 = "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M500/K015/500015851.PDF"
REC = {
 ("PUR-2025-00058", ""): [("Dominion (utility)", 10.40, None, "Nelson"), ("Commission Staff", 9.80, 52.035, "Gereaux"),
   ("Consumer Counsel (Attorney General)", 9.25, 52.1, "Woolridge"), ("Va. Committee for Fair Utility Rates", 9.50, None, "Gomian"),
   ("Data Center Coalition", 8.90, 42.38, "Garrett"), ("Clean Virginia", 6.01, 57.8, "M. Ellis")],
 ("A.25-03-010 et al. (D.25-12-043)", "Pacific"): [("PG&E (utility)", 11.30, None, ""), ("Cal Advocates", 9.625, None, ""), ("TURN", 9.50, None, ""), ("SBUA", 9.60, None, ""), ("Wild Tree", 8.30, None, ""), ("Sierra Club/PCF", 6.22, None, "")],
 ("A.25-03-010 et al. (D.25-12-043)", "Southern California Edison"): [("SCE (utility)", 11.75, None, ""), ("Cal Advocates", 9.25, None, ""), ("TURN", 9.50, None, ""), ("Wild Tree", 8.30, None, ""), ("Sierra Club/PCF", 6.11, None, "")],
 ("A.25-03-010 et al. (D.25-12-043)", "San Diego"): [("SDG&E (utility)", 11.25, None, ""), ("Cal Advocates", 9.25, None, ""), ("TURN", 9.50, None, ""), ("UCAN", 8.87, None, ""), ("Wild Tree", 8.30, None, ""), ("Sierra Club/PCF", 6.15, None, "")],
 ("A.25-03-010 et al. (D.25-12-043)", "Southern California Gas"): [("SoCalGas (utility)", 11.00, None, ""), ("Cal Advocates", 9.125, None, ""), ("TURN", 9.50, None, ""), ("Wild Tree", 8.01, None, ""), ("Sierra Club/PCF", 6.21, None, "")],
 ("A.22-04-008 et al. (D.22-12-031)", "Pacific"): [("PG&E (utility)", 11.00, 52.0, ""), ("Cal Advocates", 9.40, None, ""), ("EPUC/IS/TURN", 9.50, None, ""), ("FEA", 9.75, None, ""), ("Wild Tree", 8.08, None, "")],
 ("A.22-04-008 et al. (D.22-12-031)", "Southern California Edison"): [("SCE (utility)", 10.53, 52.0, ""), ("Cal Advocates", 9.15, None, ""), ("EPUC/IS/TURN", 9.50, None, ""), ("FEA", 9.50, None, ""), ("EDF", 8.70, None, ""), ("Wild Tree", 8.08, None, "")],
 ("A.22-04-008 et al. (D.22-12-031)", "San Diego"): [("SDG&E (utility)", 10.55, 54.0, ""), ("Cal Advocates", 8.90, None, ""), ("EPUC/IS/TURN", 9.50, None, ""), ("FEA", 9.50, None, ""), ("UCAN", 9.70, None, ""), ("Wild Tree", 7.81, None, "")],
 ("A.22-04-008 et al. (D.22-12-031)", "Southern California Gas"): [("SoCalGas (utility)", 10.75, 54.0, ""), ("Cal Advocates", 8.75, None, ""), ("EPUC/IS/TURN", 9.50, None, ""), ("EDF", 8.70, None, "")],
 ("Cause 46120", ""): [("NIPSCO (utility)", 10.60, None, "Whitehead, Parisi"), ("OUCC (consumer counselor)", 9.00, None, "Latham"), ("Industrial Group", 9.15, None, "Gorman"), ("Settlement", 9.75, 53.0, "")],
 ("R-2026-3060855", ""): [("Peoples Natural Gas (utility)", 11.25, None, ""), ("Administrative Law Judge", 10.20, None, "")],
 ("E-01345A-22-0144", ""): [("APS (utility)", 10.25, None, "")],
}
ISSUES = {
 "22-0486 (to verify)": ["Commission rejected ComEd's multi-year grid plan for not meeting the state's clean energy law tests, including affordability and benefits to low-income communities.", "Allowed ROE set at 8.905%, well below the 10.5% asked; consumer advocates had proposed 9.4%."],
 "23-0069 (to verify)": ["Commission paused Peoples Gas's pipe replacement program for 2024 pending a review.", "Fixed monthly charge cut, with more of the bill moved to the per-therm charge."],
 "PUCT 53601": ["Commission set a 9.7% ROE, trimming 25 basis points for slow interconnection of new customers.", "Excluded an acquisition premium and $65M of capitalized benefit costs, leading to a write-off."],
 "PUR-2025-00058": ["Created a separate rate class for very large customers such as data centers, so they carry more of the cost of new capacity.",
                    "Approved the Chesterfield gas plant in a parallel ruling.", "Adopted Staff's 9.8% ROE and 52.035% equity ratio against Dominion's 10.4% request."],
 "U-21870": ["Removed almost 40% of the original request.", "Kept ROE at 9.9% against a 10.25% request and set a 50/50 capital structure."],
 "U-21860": ["Cut the request by about 58% and disallowed some costs.", "Held ROE at 9.9% vs 10.75% sought; 50/50 capital structure."],
 "UE-240004": ["Two-year rate plan with ROE stepping from 9.8% to 9.9%.", "Denied separate trackers, some clean generation costs, an electrification pilot and faster depreciation of gas plant."],
 "UE-240006": ["Declined certain Colstrip plant costs.", "Rejected a $19.1M forecast error adjustment."],
 "24-10-04": ["Started from a 9.45% ROE and cut 20 basis points for performance and management issues.", "Revenue requirement set 8% below UI's proposal."],
 "PUCT 56211": ["Unopposed settlement turned a requested increase into a $46.6M revenue cut.", "Removed $2.4M of CEO compensation from rates."],
 "25AL-0494E": ["Commission declined a $225M non-unanimous settlement and approved $157M instead."],
 "PUD2025-000075": ["Commission did not adopt the settlement in full; residential increase set at 3.55%.", "Approved a new data center tariff alongside the case."],
 "E-01345A-25-0105 (to verify)": ["Approved a formula rate plan on a 3-2 vote.", "Denied any return on the fair value increment."],
 "5-UR-112": ["Cut the allowed ROE from 9.8% to 9.5% against a 9.9% request."],
 "Case No. 9820": ["Pepco withdrew its fully forecasted test year request; case decided on a historic test year.", "Authorized overall return 7.22% vs 7.85% requested (Staff 7.28%, People's Counsel 6.18%)."],
 "Cause 46120": ["Settlement at 9.75% ROE, opposed by Citizens Action Coalition.", "Residential bills about 16.75% higher after the second step."],
 "R-2026-3060855": ["Commission set ROE at 9.95%, below both the company's 11.25% and the judge's 10.20%.", "Approved about 52% of the requested revenue on a 4-1 vote."],
 "24-12-01": ["On reconsideration PURA raised the increase from about $83M to $87M.", "Kept ROE at 9.48% and ordered a $40.2M refund over three years."],
 "2025-00113": ["Commission modified a non-unanimous stipulation; the utilities then withdrew from it.", "Set 9.775% ROE for base rates and 9.675% for riders."],
 "U-20963": ["Granted about 12% of the request after disallowing several cost categories."],
 "U-20836": ["Granted $30.6M of a $388M request."],
}

# Hot-topic tags, keyed by docket (or "STATE|date" where the docket is n/s). Tag only where the order or release itself
# addresses the topic. Keep the labels short; the page builds its filter from them.
_T = {
    "Data centers and large loads": ["PUR-2025-00058", "PUD2025-000075", "E-7, Sub 1320", "E-2, Sub 1350"],
    "Multi-year rate plan": ["UE-240004", "UG-240005", "UE-240006", "UG-240007", "UE-230172",
        "25-E-0072", "25-G-0073", "24-E-0322", "24-E-0461", "24-G-0462", "E-7, Sub 1276",
        "E-7, Sub 1320", "E-2, Sub 1350", "20250011-EI", "20240025-EI", "44280",
        "E-002/GR-24-320", "E-002/GR-21-630", "22-0486 (to verify)", "22-0486", "22-0487 (to verify)", "22-0487", "5-UR-111", "5-UR-112", "6690-UR-129", "6680-UR-124"],
    "Future test year": ["5-UR-111", "5-UR-112", "6690-UR-129", "6680-UR-124", "Case No. 9820"],
    "Riders and surcharges": ["U-21973", "U-21291", "U-20940", "R-2024-3046523", "2025-00113",
        "2025-00114", "UE-240004", "U-21585"],
    "Formula rates and annual adjusters": ["E-01345A-25-0105 (to verify)", "G-04204A-24-0237"],
    "Cost of capital only": ["A.25-03-010 et al. (D.25-12-043)", "A.22-04-008 et al. (D.22-12-031)"],
    "Settlement changed by commission": ["25AL-0494E", "2025-00113", "2025-00114", "PUD2025-000075",
        "R-2024-3046931", "R-2025-3057164", "44280"],
    "Storm and wildfire costs": ["GA|2025-07-01", "PUCT 53601"],
    "Low-income customers": ["PUR-2023-00002", "E-002/GR-21-630"],
}
TAGS = {}
for _tag, _dks in _T.items():
    for _dk in _dks:
        TAGS.setdefault(_dk, []).append(_tag)
TAG_ORDER = list(_T)
