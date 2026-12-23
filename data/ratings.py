"""Credit ratings and outlooks, keyed by utility key (as used in #u-<key>).
Rule: take ratings ONLY from the utility's or parent's own disclosures (investor relations page,
10-K, investor presentation). Never copy from rating agency websites or databases.
Each entry: (moodys, sp, fitch) as short strings incl. outlook; basis = which rating is shown;
asof = date the company states (or when we read the page if it gives none); src/url = company source.
Kept on the page only (not in the Excel/CSV downloads) until redistribution is checked."""
_DUKE = dict(src="Duke Energy investor relations, credit ratings page", url="https://duke-energy.com/investor-relations/credit-ratings",
             asof="page read Dec 21, 2026 (no date stated)", basis="senior secured")
_EXC = dict(basis="senior secured", asof="Jul 15, 2026", src="Exelon investor relations, fixed income page", url="https://investors.exeloncorp.com/fixed-income-investors")
_AEP = dict(basis="senior unsecured", asof="AEP fixed-income sheet, Mar 2026", src="AEP investor relations, credit ratings sheet", url="https://docs.aep.com/docs/investors/fixedincome/CreditRatingsMarch26.pdf")
_XEL = dict(basis="senior secured (no outlook stated)", asof="Xcel investor fact book, Jul 2026", src="Xcel Energy investor fact book", url="https://s202.q4cdn.com/586283047/files/doc_downloads/2026/07/Xcel-Energy-Investor-Fact-Book-2025-July-Version.pdf")
RATINGS = {
 "duke-energy-carolinas": dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "duke-energy-progress":  dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "duke-energy-florida":   dict(_DUKE, moodys="A1, stable", sp="A, stable", fitch=""),
 "duke-energy-indiana":   dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "consumers-energy": dict(moodys="A1, negative", sp="A, stable", fitch="A+, stable", basis="senior secured",
     asof="last agency reviews Dec 2025 (S&P) and Mar 2026 (Moody's, Fitch)", src="CMS Energy Q1 2026 results presentation",
     url="https://s26.q4cdn.com/888045447/files/doc_financials/2026/q1/CMS-Energy-First-Quarter-2026-Results-Outlook.pdf"),
 "dominion-energy-virginia": dict(moodys="A3, stable", sp="BBB+, positive", fitch="A-, stable", basis="issuer",
     asof="page read Dec 21, 2026 (no date stated)", src="Dominion Energy investor relations, Virginia Power credit rating summary",
     url="https://investors.dominionenergy.com/fixed-income/vepco/default.aspx"),
 "niagara-mohawk": dict(moodys="Baa1, stable", sp="BBB+, stable", fitch="not rated", basis="long-term",
     asof="Nov 5, 2026", src="National Grid investor relations, credit ratings page",
     url="https://www.nationalgrid.com/investors/debt-investors/credit-ratings"),
 "commonwealth-edison": dict(_EXC, moodys="A1, stable", sp="A, stable", fitch=""),
 "peco-energy": dict(_EXC, moodys="A1, stable", sp="A, stable", fitch=""),
 "potomac-electric-power": dict(_EXC, moodys="A2, stable", sp="A, stable", fitch=""),
 "public-service-electric-gas": dict(moodys="A1", sp="A", fitch="", basis="senior secured (no outlook stated)",
     asof="company page information as of Nov 2, 2026", src="PSEG investor relations, fixed income page",
     url="https://investor.pseg.com/financial-information/fixed-income/default.aspx"),
 "appalachian-power": dict(_AEP, moodys="Baa1, negative (N)", sp="BBB+, stable", fitch="A-, stable"),
 "ohio-power": dict(_AEP, moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "indiana-michigan-power": dict(_AEP, moodys="A2, stable", sp="BBB+, stable", fitch="A, stable"),
 "public-service-co-of-oklahoma": dict(_AEP, moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "southwestern-electric-power": dict(_AEP, moodys="Baa2, stable", sp="BBB+, stable", fitch="BBB+, stable"),
 "duke-energy-kentucky": dict(moodys="Baa1, negative", sp="BBB+, stable", fitch="", basis="senior unsecured", asof="company page, read Dec 2026", src="Duke Energy investor relations, credit ratings page", url="https://duke-energy.com/investor-relations/credit-ratings"),
 "northern-states-power-minnesota": dict(_XEL, moodys="Aa3", sp="A", fitch="A+"),
 "public-service-co-of-colorado": dict(_XEL, moodys="A1", sp="A", fitch="A+"),
}
