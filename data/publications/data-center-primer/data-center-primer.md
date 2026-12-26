# Data Center Primer

How data centers get their power, and who pays for it

Docket & Dollar · Data as of Dec 26, 2026

A data center building usually takes [12 to 18 months](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/whitepaper-characteristics-and-risks-of-emerging-large-loads.pdf) to put up. The power line that feeds it can take up to ten years.

Most of what you read about data centers and electricity comes down to that gap, and to one question: who pays to close it? For most Americans the answer is worked out by a state commission, in a hearing called a rate case.

![Four links bring the power. The first two are shared, and so is the bill](1-power-path.svg)

*A simplified path from power plant to data center, with who usually pays for each link.*

## One customer the size of a city

A data center drawing 100 megawatts around the clock uses as much electricity in a year as about 80,000 [average American homes](https://www.eia.gov/tools/faqs/faq.php?id=97&t=3). Older ones are often under 30 megawatts. Meta’s planned site in Louisiana is [2,000 megawatts](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/whitepaper-characteristics-and-risks-of-emerging-large-loads.pdf).

Data centers used about 4.4% of US electricity in 2023. That could reach [6.7% to 12% by 2028](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf), according to Lawrence Berkeley National Laboratory. The range is wide because nobody knows how many planned sites will be built.

## Getting plugged in

1. **Ask.** The developer tells the local utility how much power it wants, where and when.
2. **Study.** Engineers check whether the grid can carry it, and what must be built.
3. **Sign.** The developer agrees to pay for some of the work, posts security and commits to a contract.
4. **Build.** The utility adds the substation and lines. This is usually the slow part.

Many requests never get past step one, because developers can ask several utilities about the same project. AEP Ohio said it faced [30,000 megawatts of requests](https://highlandcountypress.com/headlines/aep-ohio-says-new-data-center-tariff-working-critics-arent-buying-it), a figure Ohio manufacturers call speculative. Once data centers had to pay for a study and accept new terms, [about 13,000 megawatts](https://www.aepohio.com/lib/docs/ratesandtariffs/ohio/AEP-Ohio_DCT_Load_Study_Letter_25.11.7.pdf) formally applied. None of them can count on that power before about the end of 2031, because a major new line has to come first.

## Five ways to power a data center

| Route | How it works | Who pays | Real example |
| --- | --- | --- | --- |
| **1. Buy from the utility** | The local utility supplies and delivers, like for any customer | The data center, at a rate the state approves | Dominion’s new class for customers of 25 MW or more in [Virginia](https://npr.brightspotcdn.com/b6/ac/706130b64d2b8eee6a9832b97e48/20251125-virginiascc-dominionenergyruling.pdf) |
| **2. Have the utility build** | The utility builds plants for one customer | The data center, for as long as its contract lasts | Three gas plants in Louisiana, mainly for Meta, on a [15-year contract](https://lailluminator.com/2025/08/20/entergy-meta/) |
| **3. Pick a supplier** | The data center buys from a power company. The utility still delivers | A price the two agree, plus delivery | Amazon buys up to 1,920 MW of nuclear power from Talen in [Pennsylvania](https://ir.talenenergy.com/node/8671/pdf) |
| **4. Order a new clean plant** | A developer builds it and the utility passes the power on under a special rate | Set in the special rate | Google and 115 MW of geothermal power in [Nevada](https://blog.google/feed/nevada-clean-energy/) |
| **5. Make its own** | Gas turbines or other plants on site | The data center | More than [100 gas plants announced](https://www.technologyreview.com/2026/11/24/1149622/data-centers-natural-gas/) at US sites |

Location decides much of this. In [18 states and Washington, DC](https://www.epa.gov/green-power-markets/us-electricity-grid-markets), at least some customers can choose their supplier. In most of the Southeast and much of the West they cannot, so nearly everything runs through the utility and its regulators.

**Route 2 carries a long tail.** Louisiana approved the Meta plants 4 to 1. The commission’s consultant said Meta covers the full cost of the three turbines. Critics note that a gas plant lasts about twice as long as the contract, so other customers could inherit what is left.

**Route 5 is mostly still on paper.** Plans add up to more than 115,000 megawatts, but only 4,900 are running. Developers choose it for speed, and it usually costs more than the grid. Some see it as a bridge until the utility’s line arrives.

A sixth idea, building right next to an existing power plant, was slowed by unclear rules. In December 2025 federal regulators told PJM, the largest US grid operator, to [write clear ones](https://www.ferc.gov/news-events/news/fact-sheet-ferc-directs-nations-largest-grid-operator-create-new-rules-embrace).

## How a utility turns a substation into a bill

Most homes cannot shop around for the wires that serve them. In exchange for that monopoly, the utility lets a state commission set its prices. The basic sum is simple ([how Kansas explains it](https://kcc.ks.gov/electric/how-rates-are-set)):

> **What customers pay = running costs + wear and tear + a return on what the utility has built**

Take a $100 million substation. Suppose half is paid for with debt at 5%, and half with shareholders’ money at 9.68%, the average return commissions allowed electric utilities in 2026. Spread over 40 years, it costs customers roughly $10 million in the first year, before taxes and upkeep. Nearly $5 million of that is the shareholders’ return.

Two things follow:

- **Utilities earn more when they build more.** That is why commissions check whether each project is needed.
- **Somebody pays the $10 million, used or not.** If the data center never comes, the cost does not disappear. The rate case decides where it lands.

![A minimum payment decides who is left with a $10 million yearly bill](2-minimum-payment-example.svg)

*Illustration by Docket & Dollar. Rounded, and simplified to one $100 million project.*

## So who is paying? Two states, two answers

This is no longer a side issue in rate cases.

![Data centers came up in nearly half of the largest electric cases in 2026](3-share-of-cases.svg)

*Docket & Dollar database, decisions through December 17, 2026. Project step increases are left out.*


**Indiana: big tech moves in, rates go down.** Much of a grid costs the same however much it is used, so a giant customer that pays its way spreads the cost. [Indiana Michigan Power](https://aep-q.aep.com/news/stories/view/12206/) says revenue from large customers lets it cut bills by about $59 million in 2027 and freeze home rates for three years. A first cut of about [$8.08 a month](https://www.in.gov/iurc/files/ord_46454_120926.pdf) for a typical home starts January 1. The catch is that the company also backs [nearly $12 billion of investment](https://indianacapitalchronicle.com/2026/12/11/indianas-electricity-rate-cuts-touted-as-national-model-for-data-center-growth/), and says the savings last if growth does.

**Virginia: regulators ask for proof.** Dominion won a [$565.7 million increase](https://npr.brightspotcdn.com/b6/ac/706130b64d2b8eee6a9832b97e48/20251125-virginiascc-dominionenergyruling.pdf) for 2026, out of $822 million requested. The commission counted only data center projects with signed service agreements and signed or pending construction letters. New customers of 25 megawatts or more must also sign for 14 years and post $1.5 million per megawatt, less if their credit is strong.

How much of any increase is due to data centers? None of the rate decisions we read puts a dollar figure on it.

### The cost that skips the rate case

Some costs arrive through the market instead. PJM, which runs the grid in all or part of 13 states and Washington, DC, holds auctions to keep enough power plants available. Its market monitor says data centers have added [$29.4 billion](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf) to those costs so far. They generally reach customers through the supply part of the bill, where a base rate case does not touch them.

## The new deal works like a gym membership

Commissions increasingly put data centers on their own rate, often called a large load tariff. Sign a long contract, then pay every month whether or not you turn up. Across 37 states, there were [104 of these tariffs and rules](https://nccleantech.ncsu.edu/2026/07/14/delta-turns-1-100-tariffs-tracked-and-counting/) approved or proposed by July 2026.

![Reserve it, pay for it: most terms demand at least 70%, used or not](4-minimum-payments.svg)

*Commission orders, tariffs, company filings and, for Colorado, news reports. Sources are linked in the table at the end.*


Not everyone thinks it is enough. In Pennsylvania, the state’s Consumer Advocate has filed a [complaint](https://www.puc.pa.gov/pcdocs/1956828.pdf) against PPL’s new terms. It points to one data center campus that needs an estimated $178.4 million of grid upgrades. Under PPL’s plans, it says, the data center would pay 12% and existing customers 88%. These are the advocate’s claims, and the commission has not ruled. Public hearings are set for January.

## Six questions to ask when a data center comes to town

1. Has the data center signed, or only asked?
2. What must be built, and does it serve one site or everyone?
3. How much must it pay if it uses less than planned?
4. Does the contract last as long as the equipment?
5. What security has it posted, and what does it owe if it leaves?
6. If it brings in extra revenue, when do other customers see it?

The answers are usually in the utility’s rate case or its large load tariff. Decisions and open cases are free to search at [docketanddollar.com](https://docketanddollar.com).

## Words worth knowing

| Term | In plain English |
| --- | --- |
| Megawatt (MW) | A measure of power. 100 MW running all year equals about 80,000 homes |
| Load | The electricity customers draw. A “large load” is a very big customer |
| Rate case | The proceeding in which a commission sets a utility’s prices |
| Rate base | What the utility has built and not yet recovered. It earns a return on this |
| Return on equity (ROE) | The profit rate allowed on shareholders’ money |
| Tariff | The official price list and terms, approved by regulators |
| Capacity | Power plants being available when needed, paid for separately from the electricity itself |
| Behind the meter | Power made on the customer’s own site |
| Stranded cost | The unpaid cost of equipment nobody uses any more |

## About this primer

Case counts and the average return come from the Docket & Dollar database, with decisions through December 17, 2026. Step increases for single projects are left out. A decision counts when it addressed data centers or other very large customers, not when they were only mentioned. Everything else comes from the linked documents. The homes comparison is our calculation from average use in 2022. This is information, not investment or legal advice.

## The terms compared

| Utility | Applies to | Contract | Minimum payment |
| --- | --- | --- | --- |
| [Dominion Energy Virginia](https://npr.brightspotcdn.com/b6/ac/706130b64d2b8eee6a9832b97e48/20251125-virginiascc-dominionenergyruling.pdf) | 25 MW or more, steady use | 14 years | 85% of reserved grid capacity, 60% of generation |
| [Florida Power & Light](https://www.poweringflorida.com/content/dam/poweringflorida/us/en/pdf/FPL%20LLCS%20Overview.pdf) | 50 MW or more, steady use | At least 20 years | 70% of contract demand |
| [Kentucky Utilities](https://psc.ky.gov/tariffs/electric/Kentucky%20Utilities%20Company/Tariff.pdf) and [Louisville Gas and Electric](https://psc.ky.gov/tariffs/electric/louisville%20gas%20and%20electric%20company/tariff.pdf) | New customers over 50 MVA, steady use | At least 15 years | 80% of contract capacity |
| Duke Energy [Carolinas](https://www.sec.gov/Archives/edgar/data/1326160/000110465926128747/tm2629986d1_ex99-1.htm) and [Progress](https://www.sec.gov/Archives/edgar/data/1326160/000110465926128747/tm2629986d1_ex99-2.htm), North Carolina | Data centers over 100 MW | At least 15 years | 75% of contract demand |
| [Evergy Missouri Metro](https://www.efis.psc.mo.gov/Document/Display/902824) | 75 MW or more | Not stated in this order | 80% of contract capacity |
| [PPL Electric](https://www.puc.pa.gov/pcdocs/1934703.pdf), Pennsylvania | 50 MW or more at one site, or 75 MW within 10 miles | At least 10 years | 80% of agreed demand at first, then 50% in years 6 to 10. Lower if it agrees to be interrupted |
| [Xcel Energy Colorado](https://www.latitudemedia.com/news/what-colorados-new-large-load-tariff-means-for-its-data-center-pipeline/) (not final) | 50 MW or more, and some from 25 MW | 15 years | 80% |

**Colorado:** these terms rest on news reports, because we could not open the commission’s own documents. The final written order was still to come on December 26, 2026, and the tariff is due to start on January 8, 2027, so details may change.

**Florida:** the terms come from the utility’s summary and match a [commission staff memo](https://www.floridapsc.com/pscfiles/library/filings/2025/15095-2025/15095-2025.pdf) written before the vote. A [November 2026 order](https://www.floridapsc.com/pscfiles/library/filings/2026/08007-2026/08007-2026.pdf) says the tariffs were approved and that the utility is not asking to change them.
