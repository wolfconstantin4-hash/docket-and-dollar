"""Plain-English summaries, file 1. Our own words, from the order, commission release or settlement only.
ISSUES: docket -> 2-3 one-line bullets. ROE_WHY: docket -> 1-2 lines. For a docket that is exactly "n/s" the key is "STATE|date".
SRC: docket -> (label, url), given only where the summary uses a different document from the row's own url.
These replace any older ISSUES entry with the same key."""
ISSUES = {
 "A.23-05-010 (2025 GRC)": [
  "Approved $819M less than Southern California Edison asked for 2025, then set yearly increases of $544M, $522M and $447M for 2026 to 2028.",
  "Approved about $3.1B of wildfire prevention spending for 2025 to 2028, against $5.1B requested.",
  "Spread the amount owed since January 2025 over 24 months to soften the effect on bills."],
 "20250011-EI": [
  "Unanimously approved a settlement that cut the 2026 increase from $1,545M to $945M and the 2027 increase from $927M to $705M.",
  "Created rates for new customers of 50 megawatts or more, with minimum 20-year terms and charges for the new power supply they need.",
  "Lets the company add solar and battery costs to rates later in the plan. Public Counsel and other consumer groups opposed the deal."],
 "24-0181": [
  "Approved a revised grid plan with $1.5B of spending for 2024 to 2027, about 25% less than ComEd proposed.",
  "Cut the related rate request by 11%, for a total increase of $606M over four years."],
 "PUR-2025-00058": [
  "Created a separate rate class for customers of 25 megawatts or more, such as data centers, with 14-year contracts starting in 2027.",
  "Those customers must pay for at least 85% of the grid capacity and 60% of the power plant capacity they contract for.",
  "Kept the basic monthly charge for homes unchanged and trimmed several of Dominion's cost forecasts."],
 "PUCT 58306": [
  "Approved an unopposed settlement: $456.8M of the increase is for local distribution and $103.2M for transmission.",
  "Oncor must track what it spends on its plan to harden the grid against severe weather, and set money aside for customers if it spends less.",
  "The company may bill the difference between old and new rates back to January 1, 2026."],
 "ER-2024-0319 (to verify)": [
  "Approved two unopposed agreements that cut the request by $91M and kept the $9 monthly customer charge.",
  "Ameren agreed not to charge customers for pollution fixes ordered by a federal court in the Rush Island power plant case.",
  "Set funding and terms for several programs that help low-income customers."],
 "R-2024-3046931": [
  "Cut the electric request by nearly 24% and raised the monthly customer charge by $0.75 instead of the $3.78 PECO wanted.",
  "Gave customers a one-time credit of about $64M in 2025.",
  "PECO agreed not to ask for another electric increase before March 16, 2026."],
 "R-2024-3046932": [
  "Cut the gas request by nearly 30% and raised the monthly residential charge from $14.25 to $15.70.",
  "Refused PECO's plan to adjust gas bills for unusually warm or cold weather.",
  "PECO agreed not to ask for another gas increase before March 16, 2026."],
 "R-2025-3057164": [
  "Approved a changed settlement that cut the request by more than $80M.",
  "Raised from $10M to $11M the share of low-income program costs assigned to one class of large customers.",
  "Reconnection fees end for low-income households from July 2027, and PPL will wait two years before asking for another increase."],
 "ER23120924": [
  "Approved a settlement that cut the electric increase from about $462M to $341M.",
  "PSE&G may set aside costs of major storms for later recovery and withdrew its plan for a separate storm charge.",
  "About $460M of costs put off from earlier years will be collected over 5 to 30 years, electric and gas together."],
 "GR23120925": [
  "Approved a settlement that cut the gas increase from about $364M to $164M.",
  "A typical gas bill rises about 7.1%, or $6.54 a month."],
 "UE-240004": [
  "Approved a two-year electric plan that raises the ROE from 9.4% to 9.8% in 2025 and 9.9% in 2026.",
  "Refused separate cost trackers, some clean energy costs and a trial program to move customers from gas to electric.",
  "Let the company earn a return on certain power purchase contracts, a first under the state's clean energy law."],
 "UG-240005": [
  "Approved a two-year gas plan that raises the ROE from 9.4% to 9.8% in 2025 and 9.9% in 2026.",
  "Refused faster write-offs of gas pipes, pending more review after a 2024 state ballot measure on natural gas.",
  "Kept renewable gas and hydrogen projects out of rates."],
 "UE 433": [
  "Ordered new charges so that very large loads such as data centers pay for swings in their own demand.",
  "Made shareholders carry 10% of a sharp rise in wildfire liability insurance costs.",
  "Suspended winter shutoffs for customers on the bill discount and ordered a larger discount for the poorest households."],
 "Cause 46038": [
  "Cut the request from about $492M to $296M, phased in over two steps.",
  "Refused to let Duke recover coal ash costs from January 2019 to November 2021, citing a 2022 state supreme court ruling.",
  "Kept public fast chargers for electric cars and corporate aircraft costs out of rates."],
 "U-21870": [
  "Removed almost 40% of the original request.",
  "Approved $226M for grid reliability programs, $186M for tree trimming and $30M for work in vulnerable communities.",
  "A typical residential bill rises 6.1%, or $6.46 a month."],
 "U-21860": [
  "Cut the request by about 58%.",
  "Disallowed $63.7M of projects that lacked detail and $31.2M tied to the closed Trenton Channel coal plant.",
  "Approved continued tree trimming, pole replacement and trials of burying lines underground."],
 "Cause 46120": [
  "Approved a settlement that cut the request by about $112M, over the objection of the Citizens Action Coalition.",
  "Kept the residential customer charge at $14 and created an optional bill assistance program with $1.5M a year from shareholders.",
  "If NIPSCO signs up very large customers, it must propose a way to share what they pay toward the existing grid with other customers."],
 "Cause 45967": [
  "Approved a settlement that cut the gas request by about $41M, phased in over two steps.",
  "Set the monthly residential charge at $16.50 instead of the $25.50 NIPSCO proposed.",
  "Allowed a new adjustment that evens out bills when the weather is unusual."],
 "23-G-0225": [
  "Approved a three-year settlement in place of a one-year request that had grown to $504M by the time of rebuttal.",
  "Requires removing 152 miles of leak-prone pipe, with penalties if gas safety targets are missed.",
  "Ends gas marketing and asks for more use of alternatives to new pipes."],
 "23-G-0226": [
  "Approved a three-year settlement in place of a one-year request that had grown to $314M by the time of rebuttal.",
  "Requires removing 379 miles of leak-prone pipe, with penalties if gas safety targets are missed.",
  "Ends gas marketing and asks for more use of alternatives to new pipes."],
 "25-E-0072": [
  "Approved a three-year settlement that cut the first-year electric increase by 87% from about $1.6B.",
  "Total electric revenue rises 2.8% a year, close to the rate of inflation.",
  "Supports about $11.7B of electric investment, puts off projects that are not essential and counts on efficiency savings."],
 "25-G-0073": [
  "Approved a three-year settlement that cut the first-year gas increase from about $349M to $27.5M.",
  "Total gas revenue rises 2.0% a year, close to the rate of inflation.",
  "Supports about $2.8B of gas investment and encourages alternatives to new pipelines."],
 "R-2024-3047068": [
  "Cut the request by more than 55% and barred further base rate increases until at least January 1, 2027.",
  "Ordered a refund of $13.6M plus interest for lobbying costs wrongly charged to customers.",
  "Shareholders will add $2M a year for three years to a fund for customers in hardship."],
 "U-21534": [
  "Cut the request by 52% but added $87M for DTE's stepped-up tree trimming program.",
  "Refused to charge customers for outage credits caused by weather, animals or car crashes, or for corporate jet travel.",
  "Raised the monthly low-income credit from $40 to $50."],
 "MO|2025-09-03": [
  "Approved an unopposed agreement that cut the request by $79.5M.",
  "Added a critical needs program and a trial of lower monthly charges for customers with limited income."],
 "RPU-2023-0002": [
  "Approved a settlement that cut the electric increase from about $284M to $185M a year.",
  "Put a conditional hold on new electric rate cases through October 2029.",
  "Capped the increase at 15% for any customer class and refused a penalty for poor management efficiency."],
 "20240026-EI": [
  "Approved most of the request for 2025, with smaller added steps for 2026 and 2027.",
  "Refused a carbon capture project with an $18.2M capital cost and a microgrid that was not ready in time.",
  "Kept a separate way to recover storm costs. A later request by Public Counsel to lower the ROE was rejected."],
 "24-1009-EL-AIR": [
  "Approved an unopposed settlement that cut the request from $235M to $168M.",
  "Kept the $9.75 monthly customer charge and ended reconnection fees.",
  "Shareholders will fund more than $1M a year of help with bills."],
 "25-0055": [
  "Cut the request by nearly 47%, saying Nicor had not explained the need, timing and pace of some projects.",
  "Told Nicor to adjust its low-income discount so that energy costs stay near 3% of income."],
 "Cause 45990": [
  "Approved a settlement with industrial customers over the objections of the state consumer office and a citizens group.",
  "Capped the increase for most customer classes at 1.15 times the average.",
  "Phased the increase in over several steps."],
 "Cause 45911": [
  "Approved an uncontested settlement that cut the request from about $134M to $71M.",
  "Raised the main residential customer charge to $17.00 instead of the $25.00 requested.",
  "Added protections for customers whose power is shut off remotely for non-payment."],
 "Cause 46258": [
  "Cut a $90.7M settlement to about $71M by lowering the ROE and tree trimming costs.",
  "Kept shareholders from earning a profit on a new billing system that caused widespread customer complaints.",
  "Declined a proposed low-income discount for now, pointing to a new state law on assistance programs."],
 "Cause 45933": [
  "Approved a settlement backed by consumer, industrial and city groups, with rates phased in over two steps.",
  "Took fast chargers for electric cars out of rates, saying public charging is not a regulated utility service."],
 "PUCT 56165": [
  "Approved a unanimous settlement: $45.5M of the increase is for distribution and $24.5M for transmission.",
  "Cut the company's rate base by $7.5M and set aside $6.89M a year for storm repairs.",
  "Created separate rates for large substation customers and for battery storage sites."],
 "PUCT 54634": [
  "Approved a settlement that gives one total, $65M, without saying how each disputed cost was settled.",
  "Allowed a separate three-year charge for $17.7M of costs put off earlier, including COVID-19 and rate case costs."],
 "20250029-GU": [
  "Approved a settlement with a net $60M increase for 2026 and $25M more in 2027, lasting at least through 2028.",
  "Allowed a trial of advanced meters and kept the existing storm reserve."],
 "Case No. 9820": [
  "Decided on past costs after Pepco withdrew its request to set rates on forecasts.",
  "Refused costs of the White Flint substation, finding that restarting construction in 2023 was not prudent.",
  "Removed forecast property tax growth and wage increases from 2027 on, but allowed recovery of July 2023 storm costs."],
 "Case 9702": [
  "Approved rates for one year only, while a review of the state's first multi-year rate plans was still under way.",
  "Struck most of Pepco's proposed climate programs, saying such plans should be coordinated with the state.",
  "Removed the cost of rebuilding the Benning substation and of streetlight billing errors."],
}
ROE_WHY = {
 "20250011-EI": "Set by settlement between the 11.9% FPL asked and the 10.60% its opponents proposed. The deal kept the company's 59.6% equity share.",
 "24-0181": "Left at 8.905%, the level set in December 2023.",
 "PUR-2025-00058": "The commission found that 9.3% to 10.3% reflects the true cost of equity in the market, and chose the middle of that range.",
 "PUCT 58306": "Agreed in an unopposed settlement rather than argued out. It also applies to Oncor's filings between rate cases.",
 "ER23120924": "Set by settlement, below the 10.4% requested. The Board gave no separate reasoning for the figure.",
 "GR23120925": "Set by settlement, below the 10.4% requested. The Board gave no separate reasoning for the figure.",
 "UE 433": "Kept at 9.5%, the level in place since 2022. The commission drew on its staff's cash flow models and rejected part of both sides' methods.",
 "Cause 46038": "The commission weighed affordability against Duke's need to raise money for the grid, and noted that its separate cost trackers lower its risk.",
 "Cause 46120": "A compromise between the 10.6% NIPSCO asked and the 9.0% the state consumer office proposed. It is slightly below the earlier 9.80%.",
 "Cause 45967": "Set by settlement, down from 9.85%. The parties said it was within the range of the evidence.",
 "23-G-0225": "Set by settlement, between the company's 10.3% and the 9.1% commission staff proposed for a one-year plan.",
 "23-G-0226": "Set by settlement, between the company's 10.3% and the 9.1% commission staff proposed for a one-year plan.",
 "25-E-0072": "Set by settlement. The commission noted that it is below the national average for utilities.",
 "25-G-0073": "Set by settlement. The commission noted that it is below the national average for utilities.",
 "RPU-2023-0002": "Set by settlement, down from 10.0%.",
 "20240026-EI": "The witnesses' models averaged 10.27%. The commission went higher because of hurricane risk, the cost of issuing stock and higher interest rates.",
 "Cause 45990": "The commission accepted the settlement's 9.8%, noting that it had just allowed 9.75% for Duke Energy Indiana, a larger company with less size-related risk.",
 "Cause 45911": "Set by settlement, below the 10.6% requested. Consumer and other parties had backed 9.0% to 9.4%.",
 "Cause 46258": "The commission cut the settlement's 9.75% to 9.50% to give affordability more weight, finding this would not endanger the company's access to capital.",
 "Cause 45933": "Set by settlement, below the 10.5% requested. The commission said 9.85% was in line with other Indiana utilities.",
 "PUCT 56165": "Agreed in a unanimous settlement rather than argued out. It also applies to the company's filings between rate cases.",
 "PUCT 54634": "Agreed in the settlement only for certain uses, such as financing costs during construction and later filings. The $65M total does not rest on it.",
 "20250029-GU": "Set by settlement. The commission found the rise from 10.15% reasonable because long-term Treasury yields had gone up by a full point.",
 "Case No. 9820": "The commission saw 9.0% to 9.5% as the reasonable range and made a small cut, saying higher interest rates alone did not justify the 10.5% requested.",
}
SRC = {
 "A.23-05-010 (2025 GRC)": ("CPUC Decision 25-09-030", "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M580/K788/580788967.PDF"),
 "20250011-EI": ("Settlement filed Aug 20, 2025 (SEC copy); approval in FPSC Order PSC-2026-0117-FOF-EI", "https://www.sec.gov/Archives/edgar/data/0000753308/000075330825000047/exhibit99tonee-fpl8xkdated.htm"),
 "PUCT 58306": ("PUCT order, Apr 17, 2026", "https://interchange.puc.texas.gov/Documents/58306_755_1624444.PDF"),
 "Cause 46038": ("IURC order, Jan 29, 2025", "https://www.in.gov/iurc/files/ord_46038_012925.pdf"),
 "20240026-EI": ("FPSC Order PSC-2025-0038-FOF-EI (copy filed Mar 5, 2025)", "https://www.floridapsc.com/library/filings/2025/01328-2025/01328-2025.pdf"),
 "Cause 45990": ("IURC order, Feb 3, 2025", "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/4355f179-6be2-ef11-8eea-001dd8067cf7/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_45990_020325.pdf"),
 "Cause 45911": ("IURC order, Apr 17, 2024, and OUCC release", "https://www.in.gov/iurc/files/ord_45911_041724.pdf"),
 "Cause 46258": ("IURC order, Jun 17, 2026", "https://www.in.gov/iurc/files/ord_46258_061726.pdf"),
 "Cause 45933": ("IURC order, May 8, 2024", "https://www.in.gov/iurc/files/ord_45933_050824.pdf"),
 "PUCT 56165": ("PUCT order, Oct 3, 2024", "https://interchange.puc.texas.gov/Documents/56165_431_1432658.PDF"),
 "PUCT 54634": ("PUCT order in Docket 54634, Apr 11, 2024", "https://interchange.puc.texas.gov/Documents/54634_569_1382374.PDF"),
}
