"""Plain-English summaries, file 04, Dec 24, 2026. From orders, settlements, commission releases, city ordinances and (labeled in SRC) company or state agency documents."""
ISSUES = {
 "2023-388-E": [
  "Raises base rates by $234M of the $323M requested. Faster tax refunds cut the net increase to $150M a year for the first two years.",
  "Allowed $184M of coal ash costs over 7 years, less than requested.",
  "Shareholders give a one-time $2M to low-income and energy efficiency programs."],
 "2025-325-E": [
  "Settlement with state consumer advocates, environmental groups, AARP, Google, Walmart and others.",
  "A typical home using 1,000 kWh a month pays just under $12 more (7.62%).",
  "Shareholders fund $6M of customer aid: a one-time $3M bill credit, plus $1M a year for three years for low-income customers."],
 "2025-172-E": [
  "Settlement: base rates rise $74M of the $151M requested, but $100M of tax credits returned over 22 months cuts the net rise to about $19M.",
  "Doubles yearly funding of the storm reserve, from $5M to $10M.",
  "Backs a separate charge that tracks changes in pension costs."],
 "DE 24-070": [
  "Set total yearly revenue at $519M, a figure no party had proposed, according to the state Department of Energy, which has appealed to the state's top court.",
  "Rates then rise each year by a formula through July 2029.",
  "On rehearing, two split commissioners left most of the order in place but set a review of 2025 and 2026 spending for mid-2027."],
 "25-02016": [
  "Approved an increase of $118M of the $224M requested.",
  "Lets half of the money being spent on the Greenlink power line project into rates before it is finished.",
  "After a request to reconsider, a November 2025 order kept most of the September decision."],
 "20000-671-ER-24": [
  "Approved $85.5M (10.2%) of the $123.5M (14.7%) requested, after the company settled with the consumer advocate and industrial customers.",
  "Put $23.5M a year of extra liability insurance costs into base rates.",
  "Another $12M of past insurance costs is collected over three years through a separate charge."],
 "n/s (Mon Power 2023 case)": [
  "Settlement with commission staff, the consumer advocate, large users and others. A home using 1,000 kWh a month pays $9.94 (8%) more.",
  "Starts a trial program for reliability projects in rural areas and a team to enroll low-income customers in bill help.",
  "Lets the companies recover major storm costs and updates depreciation rates last set in 2007."],
 "26-0508-E-42T": [
  "The companies dropped a full rate case for two $38M steps, in August 2026 and June 2027. Home bills rise about 3% each time.",
  "No new base rate case before April 1, 2028.",
  "Two separate charges, for wastewater rules and renewable power, move into base rates."],
 "PUD 2023-000087": [
  "A 2-1 vote made permanent the rates customers had paid since July 2024, less than half of what the company first asked for.",
  "Home rates had risen 6.6% on July 1, 2024."],
 "n/s (OCC, approved Jan 15, 2025)": [
  "Approved a settlement reached in late 2024, with no change to the interim rates in place since October 23, 2024.",
  "Those rates added about $12 a month for a home using 1,100 kWh."],
 "n/s (Atmos Cities 2024 rate review)": [
  "Atmos asked for $196.8M. The cities' consultants found $149.6M was justified, and the two sides settled at $164.7M.",
  "The average home bill rises about $5.52 a month (6.84%)."],
 "n/s (Atmos Cities 2025 rate review)": [
  "Atmos asked for $245.2M. The cities' consultants found $185.6M was justified, and the two sides settled at $205.6M.",
  "The average home bill rises $7.83 a month (9.27%).",
  "The cities may still challenge costs tied to gas leaks in later cases."],
 "n/s (Atmos Cities 2026 rate review)": [
  "The cities' committee, lawyers and consultants backed a settlement of $260.5M a year.",
  "The cities may still challenge costs tied to gas leaks in later cases, and Atmos pays the cities' costs of the review."],
 # Corrections to file 01 after the source check
 "23-G-0225": [
  "Approved a three-year settlement. The company's request had grown to $504M by the time of rebuttal.",
  "Requires removing 152 miles of leak-prone pipe, with penalties if gas safety targets are missed.",
  "Ends the company's gas marketing."],
 "23-G-0226": [
  "Approved a three-year settlement. The company's request had grown to $314M by the time of rebuttal.",
  "Requires removing 379 miles of leak-prone pipe, with penalties if gas safety targets are missed.",
  "Ends the company's gas marketing."],
 "R-2025-3057164": [
  "Approved a changed settlement that cut the request by more than $80M.",
  "Raised from $10M to $11M the share of low-income program costs assigned to one customer class, Rate LP-6.",
  "Reconnection fees end for low-income households from July 2027, and PPL will wait two years before asking for another increase."],
 "RPU-2023-0002": [
  "Approved a settlement that cut the electric increase from about $284M to $185M a year.",
  "Put a conditional hold on electric base rates through October 2029.",
  "Capped the increase at 15% for any customer class and refused a penalty for poor management efficiency."],
}
ROE_WHY = {
 "2023-388-E": "The order used the settlement's 9.94%. The company had asked for 10.5%, and the lower return took $28M off the increase.",
 "2025-325-E": "Set by settlement.",
 "2025-172-E": "Set by settlement. Going from the 10.85% requested to 9.99% took $50M off the increase.",
 "25-02016": "Set by a separate settlement on the cost of capital in May 2025, which kept the return at 9.5%.",
 "26-0508-E-42T": "Not changed in this case.",
}
SRC = {
 "2023-388-E": ("Duke Energy summary of the order, filed with the SEC, July 2024", "https://www.sec.gov/Archives/edgar/data/30371/000110465924078218/tm2419006d1_ex99-1.htm"),
 "2025-325-E": ("Company release on the settlement, May 8, 2026", "https://s205.q4cdn.com/611413639/files/doc_news/Dominion-Energy-South-Carolina-Files-Comprehensive-Settlements-of-General-Electric-Rate-Case-for-Approval-by-Public-Service-Commissio-UESOG.pdf"),
 "DE 24-070": ("NH Department of Energy appeal, Jan 30, 2026", "https://npr.brightspotcdn.com/fa/df/61c7e9934f54ad1cc5f7472fdd13/24-070-2026-01-30-nhdoe-appeal-supreme-court.pdf"),
 "25-02016": ("Nevada Power 2025 annual report to FERC (Form 1)", "https://www.brkenergy.com/assets/upload/regulatory-filing/20251231_npc_annual_form1.pdf"),
 "20000-671-ER-24": ("Rocky Mountain Power testimony in its 2026 Wyoming case", "https://www.rockymountainpower.net/content/dam/pcorp/documents/en/rockymountainpower/rates-regulation/wyoming/filings/docket-20000-710-er-26/03_Direct_Testimony_of_Joelle_R_Steward.pdf"),
 "n/s (Mon Power 2023 case)": ("Company release on the settlement, January 2024", "https://www.firstenergycorp.com/newsroom/news_articles/mp-and-pe-reach-settlement-in-rate-review.html"),
 "PUD 2023-000087": ("Oklahoma Corporation Commission release, Mar 27, 2025", "https://oklahoma.gov/occ/news/news-feed/2025/corporation-commissioners-affirm-interim-og-e-rates.html"),
 "n/s (OCC, approved Jan 15, 2025)": ("PSO rate review page", "https://www.psoklahoma.com/ratereview.aspx"),
 "n/s (Atmos Cities 2024 rate review)": ("City of Hurst, Texas, Resolution 1867 and staff report, Sept 2024", "https://hursttx.gov/home/showpublisheddocument/13214/638614658527630000"),
}
