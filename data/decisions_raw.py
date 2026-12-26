"""Rate case decisions. One entry per decision; build.py derives ids, tags and shares.
Rebuilt Dec 22, 2026 from the last good build as one flat list. Add new rows at the end with d(), pr(), rel() or mi().
src_type: "order" or "release" = commission document; "press" = news/company source, shown as "verify"."""
D = []
def d(**k): D.append(k)
def pr(st, u, h, s, dk, dt, rq, ap, rr, ar, re_, ae, oc, nt, src, url, t="press"):
    d(state=st, utility=u, holding=h, service=s, docket=dk, date=dt, req_rev=rq, appr_rev=ap, req_roe=rr, appr_roe=ar, req_eq=re_, appr_eq=ae, outcome=oc, note=nt, src_type=t, src=src, url=url)
def rel(st, u, h, s, dk, dt, rq, ap, rr, ar, re_, ae, oc, nt, src, url):
    pr(st, u, h, s, dk, dt, rq, ap, rr, ar, re_, ae, oc, nt, src, url, "release")
def mi(u, h, s, dk, dt, rq, ap, rr, ar, re_, ae, oc, nt, url):
    pr("MI", u, h, s, dk, dt, rq, ap, rr, ar, re_, ae, oc, nt, f"MPSC news release, {dt}", url, "release")

d(state='OK', utility='Public Service Co. of Oklahoma', holding='American Electric Power', service='Electric', docket='n/s', date='2019-03-14', req_rev=88.0, appr_rev=46.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Settlement approved; about $2.38/month more for the average home (vs $7 asked).', src_type='release', src='OCC news release, Mar 14, 2019', url='https://content.govdelivery.com/accounts/OKOCC/bulletins/236a80d', bill=2.38, bill_note='average residential customer')
d(state='IN', utility='Duke Energy Indiana', holding='Duke Energy', service='Electric', docket='45253', date='2020-06-29', req_rev=395.0, appr_rev=146.0, req_roe=10.4, appr_roe=9.7, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Ask later revised to $362M; increase phased in over two steps.', src_type='release', src='IURC press release, Jun 29, 2020', url='https://secure.in.gov/iurc/files/06292020_IURC-Issues-Order-in-Duke-Energy-Indiana-Rate-Case-45253.pdf')
d(state='KY', utility='Kentucky Utilities', holding='PPL Corp.', service='Electric', docket='2020-00349', date='2021-06-30', req_rev=170.1, appr_rev=None, req_roe=10.0, appr_roe=9.425, req_eq=None, appr_eq=None, outcome='Partly settled', note="Commission rejected the stipulation's 9.55% ROE and cut the $115.9M stipulated increase further; final dollar total is in the order's rate appendix. Residential bill +6.58% ($7.92/month).", src_type='order', src='KY PSC order and press release, Jun 30, 2021', url='https://psc.ky.gov/order_vault/Orders_2021/202000349_06302021.pdf', bill=7.92, bill_note='average residential customer, +6.58%')
d(state='KY', utility='Louisville Gas and Electric', holding='PPL Corp.', service='Electric', docket='2020-00350', date='2021-06-30', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.425, req_eq=None, appr_eq=None, outcome='Partly settled', note='Commission set rates below the application and the settlement; ROE 9.425% for electric and gas.', src_type='release', src='KY PSC press release, Jun 30, 2021', url='https://psc.ky.gov/agencies/psc/press/062021/0630_r01.pdf', bill=6.75, bill_note='average residential electric customer, +6.79%')
d(state='KY', utility='Louisville Gas and Electric (gas)', holding='PPL Corp.', service='Gas', docket='2020-00350 (gas)', date='2021-06-30', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.425, req_eq=None, appr_eq=None, outcome='Partly settled', note='Same order as LG&E electric.', src_type='release', src='KY PSC press release, Jun 30, 2021', url='https://psc.ky.gov/agencies/psc/press/062021/0630_r01.pdf', bill=3.55, bill_note='average residential gas customer, +5.40%')
d(state='PA', utility='PECO Energy', holding='Exelon', service='Electric', docket='R-2021-3024601', date='2021-11-18', req_rev=246.0, appr_rev=132.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Approved 3-0. ROE not stated.', src_type='release', src='PA PUC press release, Nov 18, 2021', url='https://www.puc.pa.gov/press-release/2021/puc-approves-lower-than-requested-rate-increase-for-peco-energy', bill=6.66, bill_note='700 kWh residential bill, +6.6%')
d(state='MI', utility='DTE Gas', holding='DTE Energy', service='Gas', docket='U-20940', date='2021-12-09', req_rev=195.0, appr_rev=84.173, req_roe=None, appr_roe=9.9, req_eq=None, appr_eq=51.0, outcome='Fully litigated', note='Both figures include $38M infrastructure surcharge.', src_type='release', src='MPSC news release, 2021-12-09', url='https://www.michigan.gov/mpsc/commission/news-releases/2021/12/09/mpsc-approves-84m-rate-increase-for-dte-gas-co--57-lower-than-company-sought')
d(state='PA', utility='Duquesne Light', holding='Duquesne Light Holdings', service='Electric', docket='R-2021-3024750', date='2021-12-16', req_rev=115.0, appr_rev=74.2, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Joint petition for settlement approved. ROE not stated.', src_type='release', src='PA PUC press release, Dec 16, 2021', url='https://www.puc.pa.gov/press-release/2021/puc-approves-settlement-for-substantially-smaller-than-requested-increase-in-duquesne-light-customer-rates', bill=4.23, bill_note='600 kWh residential bill, +4.23%')
d(state='PA', utility='Columbia Gas of Pennsylvania', holding='NiSource', service='Gas', docket='R-2021-3024296', date='2021-12-16', req_rev=98.3, appr_rev=58.5, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Not stated', note='Rates effective Dec 29, 2021. ROE not stated.', src_type='release', src='PA PUC press release, Dec 16, 2021', url='https://www.puc.pa.gov/press-release/2021/puc-approves-lower-than-requested-rate-increase-by-columbia-gas-of-pennsylvania-inc', bill=8.33, bill_note='70-therm residential bill, +8.27%')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Electric', docket='U-20963', date='2021-12-22', req_rev=225.0, appr_rev=27.118, req_roe=10.5, appr_roe=9.9, req_eq=None, appr_eq=51.02, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, 2021-12-22', url='https://www.michigan.gov/mpsc/commission/news-releases/2021/12/22/mpsc-approves-$27m-rate-increase-for-electric-customers-of-consumers-energy')
d(state='AR', utility='Southwestern Electric Power (SWEPCO)', holding='American Electric Power', service='Electric', docket='21-070-U', date='2022-05-23', req_rev=None, appr_rev=None, req_roe=10.35, appr_roe=None, req_eq=None, appr_eq=None, outcome='Not stated', note='Revenue requirement $172.5M approved vs $264.2M asked (increase amounts not stated); allowed ROE not stated in the report. Rehearing denied Jul 2022. Average residential bill about +2.7%.', src_type='order', src='Arkansas PSC quarterly reports, Q2-Q3 2022', url='https://apsc.arkansas.gov/wp-content/uploads/QR_9-30-22.pdf')
d(state='PA', utility='UGI Utilities (gas)', holding='UGI Corp.', service='Gas', docket='R-2021-3030218', date='2022-09-15', req_rev=82.7, appr_rev=49.45, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Two-step increase (Oct 2022, Oct 2023). ROE not stated.', src_type='release', src='PA PUC press release, Sep 15, 2022', url='https://www.puc.pa.gov/press-release/2022/puc-approves-settlement-for-substantially-smaller-rate-increase-for-ugi-utilities-gas-division', bill=5.71, bill_note='73.1 Ccf residential bill after both steps, +6.2%')
d(state='PA', utility='PECO Energy', holding='Exelon', service='Gas', docket='R-2022-3031113', date='2022-10-27', req_rev=81.2, appr_rev=54.8, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Approved 5-0. ROE not stated.', src_type='release', src='PA PUC press release, Oct 27, 2022', url='https://www.puc.pa.gov/press-release/2022/puc-approves-settlement-for-substantially-smaller-rate-increase-for-peco-energy-company-gas-division', bill=8.57, bill_note='80 Ccf residential bill, +9.0%')
d(state='MI', utility='DTE Electric', holding='DTE Energy', service='Electric', docket='U-20836', date='2022-11-18', req_rev=388.0, appr_rev=30.557, req_roe=None, appr_roe=9.9, req_eq=None, appr_eq=50.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, 2022-11-18', url='https://www.michigan.gov/mpsc/commission/news-releases/2022/11/18/mpsc-approves-rate-increase-for-dte-electric-co')
d(state='MO', utility='Spire Missouri', holding='Spire Inc.', service='Gas', docket='GR-2022-0179 (to verify)', date='2022-12-01', req_rev=151.9, appr_rev=78.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Agreement approved; winter usage charges rose in both Spire East and West.', src_type='release', src='Missouri PSC news release PR-23-90', url='https://psc.mo.gov/NaturalGas/PSC_Approves_Agreement_Reached_in_Spire_Missouri_Natural_Gas_Rate_Case--pr-23-90')
d(state='PA', utility='Columbia Gas of Pennsylvania', holding='NiSource', service='Gas', docket='R-2022-3031211', date='2022-12-08', req_rev=82.2, appr_rev=44.5, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='About 54% of the ask granted. ROE not stated.', src_type='release', src='PA PUC press release, Dec 8, 2022', url='https://www.puc.pa.gov/press-release/2022/puc-approves-settlement-for-substantially-smaller-increase-in-rates-for-columbia-gas-of-pennsylvania', bill=5.72, bill_note='70-therm residential bill, +4.6%')
d(state='OH', utility='Duke Energy Ohio', holding='Duke Energy', service='Electric', docket='21-887-EL-AIR', date='2022-12-14', req_rev=54.7, appr_rev=22.6, req_roe=10.3, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Settlement signed late Sep 2022; PUCO approved mid-December 2022 (exact order date still to confirm). Residential 1,000 kWh bill about +2.4%.', src_type='press', src="Ohio Manufacturers' Association briefing, Dec 16, 2022; OCC fact sheet (ask, 10.3% ROE)", url='https://www.ohiomfg.com/wp-content/uploads/2024/03/12_16_2022_OMA_EnergyWeeklyBriefing.pdf', bill=2.77, bill_note='1,000 kWh residential bill, as reported')
d(state='CA', utility='Pacific Gas and Electric', holding='PG&E Corp.', service='Electric', docket='A.22-04-008 et al. (D.22-12-031)', date='2022-12-15', req_rev=None, appr_rev=None, req_roe=11.0, appr_roe=10.0, req_eq=52.0, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2023-25 (not a revenue case).', src_type='order', src='CPUC Decision 22-12-031', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M500/K015/500015851.PDF')
d(state='CA', utility='Southern California Edison', holding='Edison International', service='Electric', docket='A.22-04-008 et al. (D.22-12-031)', date='2022-12-15', req_rev=None, appr_rev=None, req_roe=10.53, appr_roe=10.05, req_eq=52.0, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2023-25 (not a revenue case).', src_type='order', src='CPUC Decision 22-12-031', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M500/K015/500015851.PDF')
d(state='CA', utility='San Diego Gas & Electric', holding='Sempra', service='Electric', docket='A.22-04-008 et al. (D.22-12-031)', date='2022-12-15', req_rev=None, appr_rev=None, req_roe=10.55, appr_roe=9.95, req_eq=54.0, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2023-25 (not a revenue case).', src_type='order', src='CPUC Decision 22-12-031', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M500/K015/500015851.PDF')
d(state='CA', utility='Southern California Gas', holding='Sempra', service='Gas', docket='A.22-04-008 et al. (D.22-12-031)', date='2022-12-15', req_rev=None, appr_rev=None, req_roe=10.75, appr_roe=9.8, req_eq=54.0, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2023-25 (not a revenue case).', src_type='order', src='CPUC Decision 22-12-031', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M500/K015/500015851.PDF')
d(state='GA', utility='Georgia Power', holding='Southern Company', service='Electric', docket='44280', date='2022-12-20', req_rev=2900.0, appr_rev=1800.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='3-year total; 4-1 vote; Commission modified the staff stipulation.', src_type='press', src='WABE / GPB report, Dec 20, 2022', url='https://www.wabe.org/state-regulators-approve-1-8b-georgia-power-rate-increase/')
d(state='MI', utility='Northern States Power-Wisconsin (MI gas)', holding='Xcel Energy', service='Gas', docket='U-21226', date='2022-12-21', req_rev=0.989, appr_rev=0.733, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Settled', note='Plus $120k/yr in 2024 and 2025.', src_type='release', src='MPSC news release, 2022-12-21', url='https://www.michigan.gov/mpsc/commission/news-releases/2022/12/21/commission-approves-settlement-agreement-for-northern-states-power-company')
d(state='MO', utility='Evergy Missouri Metro', holding='Evergy', service='Electric', docket='ER-2022-0129 (to verify)', date='2023-01-04', req_rev=47.0, appr_rev=25.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='Several partial agreements; rates effective Jan 9, 2023 (date shown is the tariff approval release).', src_type='release', src='MO PSC press release PR-23-111', url='https://psc.mo.gov/Electric/PSC_Approves_Tariffs_in_Evergy_Electric_Rate_Cases--pr-23-111', bill=3.75, bill_note='about 1,000 kWh/month residential')
d(state='MO', utility='Evergy Missouri West', holding='Evergy', service='Electric', docket='ER-2022-0130 (to verify)', date='2023-01-04', req_rev=59.8, appr_rev=30.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='Several partial agreements; rates effective Jan 9, 2023 (date shown is the tariff approval release).', src_type='release', src='MO PSC press release PR-23-111', url='https://psc.mo.gov/Electric/PSC_Approves_Tariffs_in_Evergy_Electric_Rate_Cases--pr-23-111', bill=4.5, bill_note='about 1,000 kWh/month residential')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Electric', docket='U-21224', date='2023-01-19', req_rev=272.0, appr_rev=155.0, req_roe=None, appr_roe=9.9, req_eq=None, appr_eq=50.75, outcome='Settled', note='Request later raised to $293.5M.', src_type='release', src='MPSC news release, 2023-01-19', url='https://www.michigan.gov/mpsc/commission/news-releases/2023/01/19/mpsc-approves-settlement-agreement-allowing-rate-increase-for-consumers-energy-electric-customers')
d(state='SC', utility='Duke Energy Progress', holding='Duke Energy', service='Electric', docket='2022-254-E', date='2023-02-10', req_rev=89.0, appr_rev=52.3, req_roe=10.2, appr_roe=9.6, req_eq=None, appr_eq=52.43, outcome='Settled', note="Settlement with ORS and most parties; ROE confirmed in the ORS approved-ROE table. Date is the company's approval release; equity share from the company.", src_type='release', src='SC ORS settlement summary + ORS ROE table; Duke release Feb 10, 2023', url='https://ors.sc.gov/sites/scors/files/Documents/DEP%20Rate%20Increase%20Request%202022-254-E%20SETTLEMENT%20SUMMARY.pdf', bill=10.95, bill_note='1,000 kWh residential bill, +8.2%')
d(state='MI', utility='Upper Peninsula Power', holding='Axium Infrastructure', service='Electric', docket='U-21286', date='2023-03-24', req_rev=25.3, appr_rev=10.8, req_roe=None, appr_roe=9.9, req_eq=None, appr_eq=51.5, outcome='Settled', note='', src_type='release', src='MPSC news release, 2023-03-24', url='https://www.michigan.gov/mpsc/commission/news-releases/2023/03/24/commission-approves-upper-peninsula-power-co-settlement-agreement-increasing-rates')
d(state='TX', utility='Oncor Electric Delivery', holding='Sempra', service='Electric', docket='PUCT 53601', date='2023-04-06', req_rev=251.0, appr_rev=79.0, req_roe=None, appr_roe=9.7, req_eq=None, appr_eq=42.5, outcome='Fully litigated', note='ROE cut 25 bp from baseline for slow interconnections; acquisition premium and $65M capitalized benefit costs excluded.', src_type='press', src='Oncor Q1 2023 results release', url='https://www.oncor.com/content/oncorwww/wire/en/home/newsroom/oncor-reports-first-quarter-2023-results.html')
d(state='MN', utility='Northern States Power-Minnesota (Xcel)', holding='Xcel Energy', service='Electric', docket='E-002/GR-21-630', date='2023-06-01', req_rev=677.72, appr_rev=306.0, req_roe=None, appr_roe=9.25, req_eq=None, appr_eq=None, outcome='Fully litigated', note='3-year totals (2022-24): +$92M, +$93M, +$121M. Executive pay denied; low-income rate required; refund of interim rates.', src_type='release', src='Minnesota PUC news release, Jun 1, 2023', url='https://content.govdelivery.com/accounts/MNPUBUC/bulletins/35dbd7f')
d(state='MO', utility='Ameren Missouri', holding='Ameren', service='Electric', docket='ER-2022-0337 (to verify)', date='2023-06-15', req_rev=316.0, appr_rev=140.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unanimous agreement; increase spread to all classes on an equal-percentage basis. $9 residential customer charge unchanged.', src_type='release', src='MO PSC press release PR-23-193', url='https://psc.mo.gov/Electric/PSC_Approves_Unanimous_Agreement_in_Ameren_Missouri_Electric_Rate_Case--pr-23-193')
d(state='NY', utility='Consolidated Edison (electric)', holding='Consolidated Edison', service='Electric', docket='22-E-0064', date='2023-07-20', req_rev=None, appr_rev=1342.0, req_roe=None, appr_roe=9.25, req_eq=None, appr_eq=48.0, outcome='Settled', note='Three-year joint proposal 2023-25; granted figure is the sum of yearly base-rate steps ($442M, $518M, $382M; levelized $457M/yr). Total bill +4.2%, +4.0%, +3.8%.', src_type='press', src='Con Edison investor presentation and news release, Jul 20, 2023', url='https://investor.conedison.com/static-files/8a38af9c-31a6-47a7-9ed6-792e722d66eb')
d(state='NY', utility='Consolidated Edison (gas)', holding='Consolidated Edison', service='Gas', docket='22-G-0065', date='2023-07-20', req_rev=None, appr_rev=512.0, req_roe=None, appr_roe=9.25, req_eq=None, appr_eq=48.0, outcome='Settled', note='Three-year joint proposal 2023-25; granted figure is the sum of yearly steps ($217M, $173M, $122M; levelized $187M/yr). Total bill +6.7%, +6.3%, +5.9%.', src_type='press', src='Con Edison investor presentation and news release, Jul 20, 2023', url='https://investor.conedison.com/static-files/8a38af9c-31a6-47a7-9ed6-792e722d66eb')
d(state='IN', utility='NIPSCO', holding='NiSource', service='Electric', docket='Cause 45772', date='2023-08-02', req_rev=395.009, appr_rev=291.805, req_roe=10.4, appr_roe=9.8, req_eq=None, appr_eq=51.6, outcome='Settled', note="Settlement among most parties; base rates plus riders. Equity share worked out from the settlement's forecast capital structure.", src_type='order', src='IURC order, Cause 45772, Aug 2, 2023', url='https://www.in.gov/iurc/files/ord_45772_080223.pdf', bill=12.37, bill_note='668 kWh residential bill, fully phased in (OUCC)')
d(state='TX', utility='Entergy Texas', holding='Entergy', service='Electric', docket='PUCT 53719', date='2023-08-03', req_rev=131.4, appr_rev=54.0, req_roe=None, appr_roe=9.57, req_eq=None, appr_eq=51.21, outcome='Settled', note='Unopposed settlement on all but EV-charging issues (severed). Ask includes rider amounts; granted is base-rate only, excluding costs moved from riders.', src_type='order', src='PUCT draft final order, Docket 53719 (Aug 2023 open meeting)', url='https://interchange.puc.texas.gov/Documents/53719_537_1324176.PDF')
d(state='AZ', utility='Tucson Electric Power', holding='Fortis', service='Electric', docket='E-01933A-22-0107', date='2023-08-08', req_rev=None, appr_rev=None, req_roe=10.25, appr_roe=9.55, req_eq=None, appr_eq=None, outcome='Fully litigated', note='0% return on fair value increment (0.66% requested). Docket number to verify.', src_type='release', src='ACC Commissioner news release, Aug 9, 2023', url='https://azcc.gov/nick-myers/news/2023/08/09/acc-adopts-commissioner-myers-amendments-reducing-tep-rate-increase')
d(state='NC', utility='Duke Energy Progress', holding='Duke Energy', service='Electric', docket='E-2, Sub 1300', date='2023-08-18', req_rev=615.0, appr_rev=494.0, req_roe=10.2, appr_roe=9.8, req_eq=53.0, appr_eq=53.0, outcome='Partly settled', note='Performance-based rate plan, three yearly steps (Year 1 $233M incl. $136M base); ask later revised to $692M and ROE to 10.4%. Overall rates +11.9% over three years.', src_type='press', src='Duke Energy 8-K exhibit 99.1 (Aug 2023) on the NCUC order', url='https://www.sec.gov/Archives/edgar/data/17797/000110465923093663/tm2324190d1_ex99-1.htm')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Gas', docket='U-21308', date='2023-08-30', req_rev=212.0, appr_rev=95.0, req_roe=None, appr_roe=9.9, req_eq=None, appr_eq=50.75, outcome='Settled', note='', src_type='release', src='MPSC news release, 2023-08-30', url='https://www.michigan.gov/mpsc/commission/news-releases/2023/08/30/mpsc-approves-rate-increases-for-natural-gas-customers')
d(state='MI', utility='Michigan Gas Utilities', holding='WEC Energy Group', service='Gas', docket='U-21366', date='2023-08-30', req_rev=19.1, appr_rev=9.9, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=51.0, outcome='Settled', note='', src_type='release', src='MPSC news release, 2023-08-30', url='https://www.michigan.gov/mpsc/commission/news-releases/2023/08/30/mpsc-approves-rate-increases-for-natural-gas-customers')
d(state='PA', utility='UGI Electric', holding='UGI Corp.', service='Electric', docket='R-2022-3037368', date='2023-09-21', req_rev=11.4, appr_rev=8.5, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Black-box settlement approved 5-0; ROE not stated.', src_type='release', src='PA PUC news release, Sep 21, 2023', url='https://www.puc.pa.gov/press-release/2023/puc-approves-lower-than-requested-rate-increase-by-ugi-electric-division')
d(state='OK', utility='Public Service Co. of Oklahoma', holding='American Electric Power', service='Electric', docket='n/s', date='2023-11-03', req_rev=294.497, appr_rev=131.208, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Not stated', note='Commission order; OCC estimated an average residential decrease of $11.73/month from January as other charges rolled off.', src_type='release', src='OCC news release, Nov 3, 2023', url='https://oklahoma.gov/occ/news/news-feed/2023/commission-takes-action-on-pso-rate-case.html')
d(state='CA', utility='Pacific Gas and Electric', holding='PG&E Corp.', service='Electric', docket='A.21-06-021 (2023 GRC)', date='2023-11-16', req_rev=3200.0, appr_rev=1300.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2023 test year GRC (electric and gas combined); 2023 revenue requirement $13.5B vs $15.4B requested.', src_type='release', src='CPUC news release, Nov 16, 2023', url='https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-prioritizes-safety-reliability-and-affordability-in-pge-rate-case-2023')
d(state='IL', utility='Peoples Gas Light & Coke', holding='WEC Energy Group', service='Gas', docket='23-0069', date='2023-11-16', req_rev=403.98, appr_rev=302.9, req_roe=9.9, appr_roe=9.38, req_eq=None, appr_eq=None, outcome='Fully litigated', note="ICC paused Peoples' pipe replacement program (SMP) for 2024 pending review.", src_type='release', src='ICC news release, Nov 16, 2023 (granted = request less disallowed amount)', url='https://ltgov.illinois.gov/news/press-release.27314.html')
d(state='IL', utility='North Shore Gas', holding='WEC Energy Group', service='Gas', docket='23-0068', date='2023-11-16', req_rev=16.59, appr_rev=11.02, req_roe=9.9, appr_roe=9.38, req_eq=None, appr_eq=None, outcome='Fully litigated', note='', src_type='release', src='ICC news release, Nov 16, 2023 (granted = request less disallowed amount)', url='https://ltgov.illinois.gov/news/press-release.27314.html')
d(state='IL', utility='Nicor Gas', holding='Southern Company Gas', service='Gas', docket='23-0066 (to verify)', date='2023-11-16', req_rev=320.0, appr_rev=223.0, req_roe=10.35, appr_roe=9.51, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Rehearing petition rejected.', src_type='press', src='Citizens Utility Board summary of ICC orders', url='https://www.citizensutilityboard.org/blog/2023/12/19/qa-on-icc-gas-rulings-and-how-they-impact-customers/')
d(state='IL', utility='Ameren Illinois', holding='Ameren', service='Gas', docket='23-0067', date='2023-11-16', req_rev=71.57, appr_rev=35.23, req_roe=10.3, appr_roe=9.44, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Ameren appealed to the Illinois Appellate Court.', src_type='release', src='ICC news release, Nov 16, 2023 (granted = request less $36.34M disallowed)', url='https://ltgov.illinois.gov/news/press-release.27313.html')
d(state='KS', utility='Evergy Kansas Central', holding='Evergy', service='Electric', docket='n/s (2023 Evergy Kansas case)', date='2023-11-21', req_rev=204.0, appr_rev=74.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unanimous settlement approved; ROE not stated in the release.', src_type='release', src='KCC news release, Nov 21, 2023', url='https://www.kcc.ks.gov/news-11-21-23', bill=4.64, bill_note='average residential customer, monthly')
d(state='KS', utility='Evergy Kansas Metro', holding='Evergy', service='Electric', docket='n/s (2023 Evergy Kansas case)', date='2023-11-21', req_rev=14.0, appr_rev=-32.9, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Same settlement: Metro rates went DOWN by $32.9M (4.53%).', src_type='release', src='KCC news release, Nov 21, 2023', url='https://www.kcc.ks.gov/news-11-21-23', bill=-6.07, bill_note='average residential customer, monthly decrease')
d(state='VA', utility='Appalachian Power', holding='American Electric Power', service='Electric', docket='PUR-2023-00002', date='2023-11-30', req_rev=212.6, appr_rev=127.3, req_roe=None, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Settled', note='Triennial review; low-income exemption rejected.', src_type='order', src='VA SCC Final Order, Nov 30, 2023', url='https://scc.virginia.gov/docketsearch/DOCS/7vvq01!.PDF')
d(state='MI', utility='DTE Electric', holding='DTE Energy', service='Electric', docket='U-21297', date='2023-12-01', req_rev=622.0, appr_rev=368.115, req_roe=10.25, appr_roe=9.9, req_eq=50.0, appr_eq=50.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, 2023-12-01', url='https://www.michigan.gov/mpsc/commission/news-releases/2023/12/01/mpsc-approves-368m-rate-increase-for-dte')
d(state='AR', utility='Entergy Arkansas', holding='Entergy', service='Electric', docket='16-036-FR (2023 FRP)', date='2023-12-04', req_rev=130.3, appr_rev=None, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Annual formula rate plan review; settlement approved (Order No. 62). Plan target rate of return 9.65%.', src_type='order', src='Arkansas PSC quarterly report, Q4 2023', url='https://apsc.arkansas.gov/wp-content/uploads/QR_12-31-2023.pdf', bill=5.49, bill_note='1,000 kWh residential bill, about +4.25%')
d(state='AR', utility='Empire District Electric (Liberty)', holding='Algonquin Power & Utilities', service='Electric', docket='22-085-U', date='2023-12-07', req_rev=18.342, appr_rev=16.328, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Joint settlement approved (Order No. 8).', src_type='order', src='Arkansas PSC quarterly report, Q4 2023', url='https://apsc.arkansas.gov/wp-content/uploads/QR_12-31-2023.pdf')
d(state='IL', utility='Commonwealth Edison (ComEd)', holding='Exelon', service='Electric', docket='22-0486', date='2023-12-14', req_rev=1470.0, appr_rev=506.0, req_roe=10.5, appr_roe=8.905, req_eq=None, appr_eq=None, outcome='Fully litigated', note='4-year totals (2024-27); 4-1 vote. ICC rejected the multi-year grid plan and ordered a refiling.', src_type='press', src='Citizens Utility Board summary of ICC orders', url='https://www.citizensutilityboard.org/blog/2023/12/18/qa-on-historic-icc-electric-rulings/')
d(state='IL', utility='Ameren Illinois', holding='Ameren', service='Electric', docket='22-0487 (to verify)', date='2023-12-14', req_rev=448.0, appr_rev=56.3, req_roe=10.5, appr_roe=8.72, req_eq=None, appr_eq=None, outcome='Fully litigated', note='4-year totals (2024-27); 4-1 vote. ICC rejected the multi-year grid plan and ordered a refiling.', src_type='press', src='Citizens Utility Board summary of ICC orders', url='https://www.citizensutilityboard.org/blog/2023/12/18/qa-on-historic-icc-electric-rulings/')
d(state='MD', utility='Baltimore Gas and Electric (electric)', holding='Exelon', service='Electric', docket='Case 9692', date='2023-12-14', req_rev=313.0, appr_rev=179.085, req_roe=None, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Not stated', note="Three-year multi-year plan 2024-26; figures are the three-year totals (2024 step $92.8M). Ask was 'more than $313M'.", src_type='order', src='MD PSC Order No. 90948 and news release, Dec 14, 2023', url='https://psc.maryland.gov/wp-content/uploads/Order-No.-90948-BGE-Rate-Order-.pdf', bill=4.08, bill_note='average residential electric bill, 2024 step')
d(state='MD', utility='Baltimore Gas and Electric (gas)', holding='Exelon', service='Gas', docket='Case 9692 (gas)', date='2023-12-14', req_rev=289.0, appr_rev=228.698, req_roe=None, appr_roe=9.45, req_eq=None, appr_eq=None, outcome='Not stated', note='Three-year multi-year plan 2024-26; figures are the three-year totals (2024 step $147.5M).', src_type='order', src='MD PSC Order No. 90948 and news release, Dec 14, 2023', url='https://psc.maryland.gov/wp-content/uploads/Order-No.-90948-BGE-Rate-Order-.pdf', bill=10.43, bill_note='average residential gas bill, 2024 step')
d(state='MD', utility='Washington Gas Light (Maryland)', holding='AltaGas', service='Gas', docket='Case 9704', date='2023-12-14', req_rev=45.2, appr_rev=10.051, req_roe=None, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Not stated', note='Ask filed at $49.4M, later adjusted to $45.2M. Overall rate of return 7.04%.', src_type='release', src='MD PSC news release, Dec 14, 2023 (Order No. 90943)', url='https://psc.maryland.gov/wp-content/uploads/Maryland-PSC-Denies-Large-Portion-of-WGL-Rate-Increase-Request_12142023.pdf', bill=0.35, bill_note='average residential heating customer')
d(state='NC', utility='Duke Energy Carolinas', holding='Duke Energy', service='Electric', docket='E-7, Sub 1276', date='2023-12-15', req_rev=823.0, appr_rev=436.0, req_roe=10.4, appr_roe=10.1, req_eq=53.0, appr_eq=53.0, outcome='Partly settled', note='3-year plan: +$436M, +$174M, +$159M ($768M total).', src_type='press', src='Duke Energy 8-K summary of NCUC order', url='https://www.sec.gov/Archives/edgar/data/30371/000110465923126586/tm2333093d1_ex99-1.htm')
d(state='WI', utility='Wisconsin Power and Light', holding='Alliant Energy', service='Electric', docket='6680-UR-124', date='2023-12-20', req_rev=None, appr_rev=49.4, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=53.87, outcome='Fully litigated', note='2024-25: +$49.4M then +$59.7M.', src_type='order', src='PSCW written decision 6680-UR-124 (copy hosted by Alliant)', url='https://s201.q4cdn.com/991130938/files/doc_presentations/2023/Dec/21/pscw-written-decision.pdf')
d(state='WI', utility='Wisconsin Power and Light', holding='Alliant Energy', service='Gas', docket='6680-UR-124', date='2023-12-20', req_rev=None, appr_rev=12.8, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=53.87, outcome='Fully litigated', note='2025: -$0.6M.', src_type='order', src='PSCW written decision 6680-UR-124 (copy hosted by Alliant)', url='https://s201.q4cdn.com/991130938/files/doc_presentations/2023/Dec/21/pscw-written-decision.pdf')
d(state='WI', utility='Wisconsin Electric Power (We Energies)', holding='WEC Energy Group', service='Electric', docket='5-UR-110 (2024 reopener)', date='2023-12-20', req_rev=86.3, appr_rev=84.3, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Not stated', note='Reopened two-year case setting 2024 rates (+2.48%); 2023 rates were set by the Dec 29, 2022 final decision.', src_type='order', src='PSCW Final Decision on Reopening, Dec 20, 2023 (copy hosted by We Energies)', url='https://www.we-energies.com/payment-bill/pdf/PSC-REF-487244-Order-Docket-5-UR-110.pdf')
d(state='WI', utility='Wisconsin Electric Power (gas)', holding='WEC Energy Group', service='Gas', docket='5-UR-110 (2024 reopener, gas)', date='2023-12-20', req_rev=23.9, appr_rev=23.9, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Not stated', note='2024 gas step for WEPCO (+4.53%); Wisconsin Gas got $21.6M of $22.2M asked in the same decision.', src_type='order', src='PSCW Final Decision on Reopening, Dec 20, 2023 (copy hosted by We Energies)', url='https://www.we-energies.com/payment-bill/pdf/PSC-REF-487244-Order-Docket-5-UR-110.pdf')
d(state='KY', utility='Kentucky Power', holding='American Electric Power', service='Electric', docket='2023-00159', date='2024-01-19', req_rev=93.9, appr_rev=60.032, req_roe=9.9, appr_roe=9.75, req_eq=41.62, appr_eq=None, outcome='Partly settled', note='Commission modified the $74.67M settlement. Company said 10.60% was warranted but asked 9.90% to soften the increase. Settlement equity share 41.25%.', src_type='order', src='KY PSC order and press release, Jan 19, 2024', url='https://psc.ky.gov/order_vault/Orders_2024/202300159_01192024.pdf', bill=None, bill_note=None)
d(state='AZ', utility='Arizona Public Service', holding='Pinnacle West Capital', service='Electric', docket='E-01345A-22-0144', date='2024-02-22', req_rev=None, appr_rev=None, req_roe=10.25, appr_roe=9.55, req_eq=None, appr_eq=None, outcome='Fully litigated', note='4-1 vote; about 8% bill impact; plus 0.25% return on fair value increment.', src_type='release', src='ACC news release, Feb 23, 2024', url='https://azcc.gov/news/home/2024/02/23/acc-votes-on-arizona-public-service-company-rate-case')
d(state='VA', utility='Dominion Energy Virginia', holding='Dominion Energy', service='Electric', docket='PUR-2023-00101', date='2024-02-28', req_rev=None, appr_rev=0.0, req_roe=None, appr_roe=9.7, req_eq=None, appr_eq=None, outcome='Settled', note='2023 biennial review: no base rate change for 2024-25, one-time $15M credit.', src_type='order', src='VA SCC report to the General Assembly (RD717, 2024)', url='https://rga.lis.virginia.gov/Published/2024/RD717/PDF')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Electric', docket='U-21389', date='2024-03-01', req_rev=170.8, appr_rev=92.009, req_roe=10.25, appr_roe=9.9, req_eq=51.5, appr_eq=None, outcome='Fully litigated', note='Request cut from $216M during the case.', src_type='release', src='MPSC news release, 2024-03-01', url='https://www.michigan.gov/mpsc/commission/news-releases/2024/03/01/mpsc-approves-92m-rate-increase-for-consumers-energy-electric-customers', bill=1.53, bill_note='500 kWh/month, +1.61%')
d(state='WA', utility='Pacific Power (PacifiCorp)', holding='Berkshire Hathaway Energy', service='Electric', docket='UE-230172', date='2024-03-19', req_rev=None, appr_rev=12.68, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Year 2 +$21.1M.', src_type='release', src='WA UTC news release, Mar 19, 2024', url='https://utc.wa.gov/news/2024/state-regulators-approve-pacificorps-first-general-rate-case-settlement')
d(state='TX', utility='Southwestern Public Service (Xcel)', holding='Xcel Energy', service='Electric', docket='n/s (PUCT, approved Apr 11, 2024)', date='2024-04-11', req_rev=158.0, appr_rev=65.0, req_roe=10.65, appr_roe=9.55, req_eq=54.6, appr_eq=54.51, outcome='Settled', note='Black-box settlement approved without changes; rates relate back to Jul 13, 2023.', src_type='press', src='Xcel Energy 8-K, Apr 11, 2024', url='https://www.sec.gov/Archives/edgar/data/0000092521/000007290324000089/xel-20240411.htm')
d(state='IN', utility='AES Indiana', holding='AES Corp.', service='Electric', docket='Cause 45911', date='2024-04-17', req_rev=134.2, appr_rev=71.0, req_roe=10.6, appr_roe=9.9, req_eq=None, appr_eq=None, outcome='Settled', note='Uncontested settlement.', src_type='release', src='Indiana OUCC news release, Apr 17, 2024', url='https://secure.in.gov/oucc/files/NR_45911_SettlementApproved_4.17.24.pdf', bill=9.36, bill_note='1,000 kWh/month, fully phased in ($17.49 requested)')
d(state='MD', utility='Potomac Electric Power (Pepco)', holding='Exelon', service='Electric', docket='Case 9702', date='2024-06-10', req_rev=117.2, appr_rev=44.6, req_roe=None, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Not stated', note='Multi-year plan asked ($213.6M through 2027); only one year approved, on forecast data. Ask shown is the first-year amount.', src_type='release', src='MD PSC news release, Jun 10, 2024 (Order No. 91181)', url='https://psc.maryland.gov/wp-content/uploads/MD-PSC-Decision-in-Pepco-Rate-Case-9702_061024.pdf', bill=5.72, bill_note='average residential customer, about +3.5%')
d(state='MI', utility='Indiana Michigan Power', holding='American Electric Power', service='Electric', docket='U-21461', date='2024-07-02', req_rev=34.0, appr_rev=17.329, req_roe=10.5, appr_roe=9.86, req_eq=50.62, appr_eq=48.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, 2024-07-02', url='https://www.michigan.gov/mpsc/commission/news-releases/2024/07/02/mpsc-oks-rate-increase-for-indiana-michigan-power-co')
d(state='SC', utility='Duke Energy Carolinas', holding='Duke Energy', service='Electric', docket='2023-388-E', date='2024-07-08', req_rev=323.0, appr_rev=None, req_roe=None, appr_roe=9.94, req_eq=None, appr_eq=51.21, outcome='Settled', note='Settlement approved except recovery of some environmental compliance costs. Two-step increase (Aug 2024, Aug 2026). Granted dollar total not stated in the sources found. Date is the approval release.', src_type='press', src='SC ORS case summary + ORS ROE table; Duke release Jul 8, 2024', url='https://ors.sc.gov/sites/scors/files/Documents/News%20Archive/dec-rate-increase-request-2023-388-e-final-e4.pdf', bill=12.06, bill_note='1,000 kWh residential bill, first step (+8.7%)')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Gas', docket='U-21490', date='2024-07-23', req_rev=136.0, appr_rev=35.0, req_roe=10.25, appr_roe=9.9, req_eq=51.5, appr_eq=50.0, outcome='Settled', note='', src_type='release', src='MPSC news release, 2024-07-23', url='https://www.michigan.gov/mpsc/commission/news-releases/2024/07/23/mpsc-approves-settlement-agreements-for-new-gas-rates-for-consumers-energy-co')
d(state='MI', utility='Alpena Power', holding='Alpena Power', service='Electric', docket='U-21488', date='2024-07-23', req_rev=3.96, appr_rev=2.5, req_roe=11.91, appr_roe=9.85, req_eq=None, appr_eq=None, outcome='Settled', note='', src_type='release', src='MPSC news release, 2024-07-23', url='https://www.michigan.gov/mpsc/commission/news-releases/2024/07/23/mpsc-approves-settlement-agreements-for-new-gas-rates-for-consumers-energy-co')
d(state='IN', utility='NIPSCO (gas)', holding='NiSource', service='Gas', docket='Cause 45967', date='2024-07-31', req_rev=161.897, appr_rev=120.948, req_roe=10.7, appr_roe=9.75, req_eq=None, appr_eq=52.39, outcome='Settled', note='All formal parties signed or did not oppose. Average 72-therm bill about +7.1% after Step 2.', src_type='order', src='IURC order, Cause 45967, Jul 31, 2024', url='https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/95354eac-4c4f-ef11-a316-001dd8086f20/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_45967_073124.pdf')
d(state='FL', utility='Duke Energy Florida', holding='Duke Energy', service='Electric', docket='20240025-EI', date='2024-08-21', req_rev=503.0, appr_rev=203.0, req_roe=11.15, appr_roe=10.3, req_eq=None, appr_eq=None, outcome='Settled', note='Multi-year: +$59M 2026; ROE range 9.3-11.3% (both confirmed in FPSC order PSC-2024-0264-PCO-EI); request and requested ROE still from press.', src_type='press', src='WUSF report, Aug 22, 2024', url='https://www.wusf.org/economy-business/2024-08-22/florida-commission-approves-duke-energy-settlement-increase-base-electric-rates')
d(state='PA', utility='Peoples Natural Gas', holding='Essential Utilities', service='Gas', docket='R-2023-3044549', date='2024-09-12', req_rev=156.0, appr_rev=93.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Non-unanimous settlement, 5-0 vote.', src_type='release', src='PA PUC press release, Sep 12, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-settlement-substantially-reducing-rate-changes-for-peoples-natural-gas-company-09122024')
d(state='MA', utility='Massachusetts Electric (National Grid)', holding='National Grid', service='Electric', docket='D.P.U. 23-150', date='2024-09-30', req_rev=131.233, appr_rev=None, req_roe=10.5, appr_roe=9.35, req_eq=None, appr_eq=None, outcome='Fully litigated', note="Department cut the initial revenue deficiency by about 40%; exact granted figure is in the order's Schedule 1. Five-tier low-income discount approved.", src_type='order', src='MA DPU final order and order summary, Sep 30, 2024', url='https://www.mass.gov/doc/national-grid-electric-rate-case-final-order-summary-dpu-23-150/download')
d(state='NJ', utility='Public Service Electric & Gas', holding='PSEG', service='Electric', docket='ER23120924', date='2024-10-09', req_rev=462.0, appr_rev=341.0, req_roe=10.4, appr_roe=9.6, req_eq=None, appr_eq=55.0, outcome='Settled', note='Stipulation with Board Staff, Rate Counsel, NJLEUC and Walmart; first base increase since 2018.', src_type='order', src='NJ BPU Order, Oct 9, 2024 (Item 2A)', url='https://nj.gov/bpu/pdf/boardorders/2024/20241009/2A%20ORDER%20PS%2023%20BRC.pdf', bill=8.93, bill_note='typical residential electric bill, +7.1%')
d(state='NJ', utility='Public Service Electric & Gas', holding='PSEG', service='Gas', docket='GR23120925', date='2024-10-09', req_rev=364.0, appr_rev=164.0, req_roe=10.4, appr_roe=9.6, req_eq=None, appr_eq=55.0, outcome='Settled', note='Same stipulation as electric.', src_type='order', src='NJ BPU Order, Oct 9, 2024 (Item 2A)', url='https://nj.gov/bpu/pdf/boardorders/2024/20241009/2A%20ORDER%20PS%2023%20BRC.pdf', bill=6.54, bill_note='typical residential gas bill, +7.1%')
d(state='MN', utility='Minnesota Power (ALLETE)', holding='ALLETE', service='Electric', docket='E-015/GR-23-155 (to verify)', date='2024-10-24', req_rev=89.1, appr_rev=34.0, req_roe=None, appr_roe=9.78, req_eq=None, appr_eq=None, outcome='Settled', note="Settlement with state agencies and large power customers: about +4.9% for homes (about $5/month); interim rates of 8.6% refunded down to final rates. ROE from ALLETE's release.", src_type='release', src='Minnesota PUC news release, Oct 24, 2024; ALLETE release', url='https://content.govdelivery.com/accounts/MNPUBUC/bulletins/3be0fa8', bill=5.0, bill_note='average residential customer, about +4.9%')
d(state='MI', utility='DTE Gas', holding='DTE Energy', service='Gas', docket='U-21291', date='2024-11-07', req_rev=160.0, appr_rev=113.788, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=50.0, outcome='Fully litigated', note='Net of $106M IRM already in rates (gross $266M). ROE cut from 9.9%.', src_type='release', src='MPSC news release, 2024-11-07', url='https://www.michigan.gov/mpsc/commission/news-releases/2024/11/07/mpsc-approves-increase-in-bills-for-customers-of-dte', bill=1.98, bill_note='100 ccf/month, +2.28%')
d(state='PA', utility='Duquesne Light', holding='Duquesne Light Holdings', service='Electric', docket='R-2024-3046523', date='2024-11-07', req_rev=101.0, appr_rev=53.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='$85.1M incl. $32.1M moved from surcharges; net $53M.', src_type='release', src='PA PUC press release, Nov 7, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-settlement-for-substantially-smaller-rate-changes-by-duquesne-light-company-11-07-24')
d(state='PA', utility='FirstEnergy Pennsylvania Electric', holding='FirstEnergy', service='Electric', docket='R-2024-3047068', date='2024-11-21', req_rev=502.0, appr_rev=225.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='5-0 vote.', src_type='release', src='PA PUC press release, Nov 21, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-settlement-for-substantially-smaller-rate-changes-for-firstenergy-s-electric-distribution-services-11212024')
d(state='PA', utility='Columbia Gas of Pennsylvania', holding='NiSource', service='Gas', docket='R-2024-3046519', date='2024-11-21', req_rev=124.1, appr_rev=74.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='', src_type='release', src='PA PUC press release, Nov 21, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-settlement-for-significantly-smaller-rate-changes-for-columbia-gas-customers-11212024')
d(state='AR', utility='Summit Utilities Arkansas', holding='Summit Utilities', service='Gas', docket='23-079-U', date='2024-11-21', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.85, req_eq=None, appr_eq=46.0, outcome='Not stated', note='Order No. 12: revenue requirement $261.4M approved vs $279.9M asked (increase amounts not stated in the report).', src_type='order', src='Arkansas PSC quarterly report, Q4 2024', url='https://apsc.arkansas.gov/wp-content/uploads/QR_12-31-24.pdf')
d(state='PA', utility='PECO Energy', holding='Exelon', service='Electric', docket='R-2024-3046931', date='2024-12-12', req_rev=464.0, appr_rev=354.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Modified non-unanimous settlement; ROE not stated.', src_type='release', src='PA PUC press release, Dec 12, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-smaller-than-requested-rate-changes-for-peco-s-electric-and-natural-gas-distribution-services-12122024')
d(state='PA', utility='PECO Energy', holding='Exelon', service='Gas', docket='R-2024-3046932', date='2024-12-12', req_rev=111.0, appr_rev=78.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='Weather normalization adjustment rejected.', src_type='release', src='PA PUC press release, Dec 12, 2024', url='https://www.puc.pa.gov/press-release/2024/puc-approves-smaller-than-requested-rate-changes-for-peco-s-electric-and-natural-gas-distribution-services-12122024')
d(state='AR', utility='Entergy Arkansas', holding='Entergy', service='Electric', docket='16-036-FR (2024 FRP)', date='2024-12-13', req_rev=102.6, appr_rev=82.7, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Not stated', note='Annual formula rate plan review (Order No. 70). Target rate of return under the plan 9.65% (not a rate-case allowed ROE, so left out of ROE figures).', src_type='order', src='Arkansas PSC quarterly report, Q4 2024', url='https://apsc.arkansas.gov/wp-content/uploads/QR_12-31-24.pdf')
d(state='WI', utility='Wisconsin Electric Power (We Energies)', holding='WEC Energy Group', service='Electric', docket='5-UR-111', date='2024-12-19', req_rev=None, appr_rev=144.0, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=57.06, outcome='Fully litigated', note='2025-26 test years: +$144.0M (2025), +$313.5M (2026). Equity is regulatory capital structure (53% financial target).', src_type='order', src='PSCW Final Decision 5-UR-111 (copy hosted by We Energies)', url='https://www.we-energies.com/pdfs/etariffs/wisconsin/electric-final-order.pdf')
d(state='WA', utility='Avista Utilities', holding='Avista Corp.', service='Electric', docket='UE-240006', date='2024-12-20', req_rev=77.1, appr_rev=11.9, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2-year plan: +$11.9M then +$44.4M (Dec 2025) vs $77.1M/$53.7M requested.', src_type='release', src='WA UTC news release, Dec 23, 2024', url='https://www.utc.wa.gov/news/2024/state-regulators-approve-new-rates-avista')
d(state='WA', utility='Avista Utilities', holding='Avista Corp.', service='Gas', docket='UG-240007', date='2024-12-20', req_rev=17.3, appr_rev=14.2, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Year 2 +$4M vs $4.6M requested.', src_type='release', src='WA UTC news release, Dec 23, 2024', url='https://www.utc.wa.gov/news/2024/state-regulators-approve-new-rates-avista')
d(state='OR', utility='Portland General Electric', holding='Portland General Electric', service='Electric', docket='UE 435', date='2024-12-20', req_rev=None, appr_rev=None, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='General rate increase about 3.3% vs 7.4% requested; Commission decided 60+ disputed issues.', src_type='release', src='Oregon PUC press release PR-2024-26', url='https://oregon.gov/puc/news-events/Documents/PR-202426.pdf')
d(state='WA', utility='Puget Sound Energy', holding='Puget Energy', service='Electric', docket='UE-240004', date='2025-01-15', req_rev=None, appr_rev=326.6, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2-year plan: +$326.6M 2025, +$203.3M 2026; ROE 9.9% from Jan 2026.', src_type='release', src='WA UTC news release, Jan 2025', url='https://www.utc.wa.gov/news/2025/state-regulators-approve-new-rates-pse', bill=13.08, bill_note='800 kWh/month, +12% in 2025; +$7.67 more in 2026')
d(state='WA', utility='Puget Sound Energy', holding='Puget Energy', service='Gas', docket='UG-240005', date='2025-01-15', req_rev=None, appr_rev=109.8, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2-year plan: +$109.8M 2025, +$21.1M 2026.', src_type='release', src='WA UTC news release, Jan 2025', url='https://www.utc.wa.gov/news/2025/state-regulators-approve-new-rates-pse', bill=7.56, bill_note='64 therms/month, +9.4% in 2025')
d(state='MI', utility='DTE Electric', holding='DTE Energy', service='Electric', docket='U-21534', date='2025-01-23', req_rev=456.4, appr_rev=217.38, req_roe=10.5, appr_roe=9.9, req_eq=None, appr_eq=50.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, 2025-01-23', url='https://www.michigan.gov/mpsc/commission/news-releases/2025/01/23/mpsc-authorizes-217-million-in-additional-revenue-for-dte', bill=4.61, bill_note='500 kWh/month, +4.65%')
d(state='IN', utility='Duke Energy Indiana', holding='Duke Energy', service='Electric', docket='Cause 46038', date='2025-01-29', req_rev=492.0, appr_rev=296.0, req_roe=10.5, appr_roe=9.75, req_eq=53.0, appr_eq=53.0, outcome='Fully litigated', note='Equity share includes ADIT in capital structure. Amounts confirmed by the state Consumer Counselor (OUCC): $491.5M asked, $295.7M approved; ROE still from company summary.', src_type='press', src='Duke Energy 8-K summary of IURC order', url='https://www.sec.gov/Archives/edgar/data/1326160/000132616025000013/dei2024ratecaseorder_irfac.htm')
d(state='IN', utility='CenterPoint Energy Indiana South', holding='CenterPoint Energy', service='Electric', docket='Cause 45990', date='2025-02-03', req_rev=118.8, appr_rev=80.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='Settlement with industrial customers; the OUCC was not a party and argued $48.3M was warranted and for cutting the 10.4% ROE to 8.8%.', src_type='release', src='OUCC case page (IURC order Feb 3, 2025)', url='https://www.in.gov/oucc/electric/key-cases-by-utility/vectren-electric-rates/centerpoint-energy-electric-rate-case/')
d(state='WA', utility='Cascade Natural Gas', holding='MDU Resources', service='Gas', docket='n/s', date='2025-02-24', req_rev=43.8, appr_rev=29.8, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Year 2 +$10.8M vs $11.7M requested.', src_type='release', src='WA UTC news release, Feb 24, 2025', url='https://utc.wa.gov/news/2025/state-regulators-approve-new-rates-cascade-natural-gas')
d(state='TX', utility='CenterPoint Energy Houston Electric', holding='CenterPoint Energy', service='Electric', docket='PUCT 56211', date='2025-02-25', req_rev=57.0, appr_rev=-46.58, req_roe=None, appr_roe=9.65, req_eq=None, appr_eq=43.25, outcome='Settled', note='Unopposed settlement cut revenue by $46.6M (incl. $2.4M CEO pay removed). Date is the revised proposed order.', src_type='order', src='PUCT revised proposed order, Feb 25, 2025', url='https://interchange.puc.texas.gov/Documents/56211_510_1472316.PDF')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Electric', docket='U-21585', date='2025-03-21', req_rev=303.0, appr_rev=153.809, req_roe=10.25, appr_roe=9.9, req_eq=50.75, appr_eq=50.0, outcome='Fully litigated', note='Plus $22M deferral surcharge requested.', src_type='release', src='MPSC news release, 2025-03-21', url='https://www.michigan.gov/mpsc/commission/news-releases/2025/03/21/commission-approves-$153-8m-for-consumers-energy-to-improve-grid-reliability', bill=2.78, bill_note='500 kWh/month, +2.79%')
d(state='MO', utility='Ameren Missouri', holding='Ameren', service='Electric', docket='ER-2024-0319 (to verify)', date='2025-04-23', req_rev=446.0, appr_rev=355.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Two unopposed agreements; request derived ($91M less than requested). $9 customer charge unchanged.', src_type='release', src='MO PSC press release PR-25-33', url='https://psc.mo.gov/Electric/PSC_Approves_Agreement_in_Ameren_Missouri_Electric_Rate_Case--pr-25-33')
d(state='NM', utility='Public Service Co. of New Mexico (PNM)', holding='TXNM Energy', service='Electric', docket='n/s', date='2025-05-15', req_rev=None, appr_rev=105.0, req_roe=None, appr_roe=9.45, req_eq=None, appr_eq=51.0, outcome='Settled', note='Unopposed stipulation approved by the NMPRC; phased in 50% from Jul 1, 2025 and the rest from Apr 1, 2026. Prior authorized ROE 9.26%.', src_type='press', src='TXNM Energy news release, May 15, 2025', url='https://www.stocktitan.net/news/TXNM/pnm-tnmp-receive-rate-aoup1ju5qm6j.html')
d(state='IN', utility='NIPSCO', holding='NiSource', service='Electric', docket='Cause 46120', date='2025-06-26', req_rev=368.7, appr_rev=257.04, req_roe=10.6, appr_roe=9.75, req_eq=None, appr_eq=53.0, outcome='Settled', note='Settlement opposed by CAC; equity share calculated from Step 2 capital structure. Residential bill about +16.75% after Step 2.', src_type='order', src='IURC order in Cause 46120 (copy hosted by NIPSCO)', url='https://www.nipsco.com/docs/librariesprovider11/rates-and-tariffs/electric-rates/46120_june-26-2025-rate-case-order.pdf')
d(state='GA', utility='Georgia Power', holding='Southern Company', service='Electric', docket='n/s', date='2025-07-01', req_rev=None, appr_rev=0.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note="Base rates frozen through at least 2028 under a stipulation with PSC Public Interest Advocacy Staff; Hurricane Helene and other storm costs left to a 2026 filing. The PSC's Dec 2025 advisory confirms the freeze runs to end-2028.", src_type='release', src='Georgia PSC media advisory, Dec 19, 2025; Southern Company release, Jul 1, 2025', url='https://psc.ga.gov/site/assets/files/9176/media_advisory_dec_19_decision.pdf')
d(state='MO', utility='Ameren Missouri', holding='Ameren', service='Gas', docket='n/s', date='2025-07-16', req_rev=39.6, appr_rev=31.5, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unopposed agreement.', src_type='release', src='MO PSC press release', url='https://psc.mo.gov/NaturalGas/PSC_Approves_Agreement_in_Ameren_Missouri_Natural_Gas_Case--pr-26-04')
d(state='NY', utility='Niagara Mohawk (National Grid)', holding='National Grid', service='Electric', docket='24-E-0322', date='2025-08-14', req_rev=None, appr_rev=167.3, req_roe=10.0, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Settled', note='3-year joint proposal: +$167.3M, +$297.4M, +$243.4M.', src_type='release', src='NY DPS post-order rate case summary', url='https://dps.ny.gov/system/files/documents/2025/08/national-grid-electric-post-order-rate-case-summary_0.pdf', bill=14.32, bill_note='625 kWh/month, +11.5% total bill in year 1 ($18.91 requested)')
d(state='NY', utility='Central Hudson Gas & Electric', holding='Fortis', service='Electric', docket='24-E-0461', date='2025-08-14', req_rev=47.2, appr_rev=29.7, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='3-year joint proposal: +$29.7M, +$31.6M, +$34.5M.', src_type='release', src='NY PSC press release, Aug 14, 2025', url='https://dps.ny.gov/news/psc-cuts-central-hudsons-rate-request')
d(state='NY', utility='Central Hudson Gas & Electric', holding='Fortis', service='Gas', docket='24-G-0462', date='2025-08-14', req_rev=15.3, appr_rev=14.5, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='3-year joint proposal: +$14.5M, +$15.9M, +$17.5M.', src_type='release', src='NY PSC press release, Aug 14, 2025', url='https://dps.ny.gov/news/psc-cuts-central-hudsons-rate-request')
d(state='MO', utility='Spire Missouri', holding='Spire Inc.', service='Gas', docket='n/s', date='2025-09-03', req_rev=289.5, appr_rev=210.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unopposed agreement; low-income programs approved.', src_type='release', src='Missouri PSC news release PR-26-15', url='https://psc.mo.gov/NaturalGas/PSC_Approves_Agreement_in_Spire_Missouri_Natural_Gas_Case--pr-26-15')
d(state='KS', utility='Evergy Kansas Central', holding='Evergy', service='Electric', docket='25-EKCE-294-RTS (to verify)', date='2025-09-25', req_rev=196.4, appr_rev=128.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unanimous settlement; 9.7% ROE for transmission delivery charge only (partial dissent).', src_type='release', src='KCC news release, Sep 25, 2025', url='https://www.kcc.ks.gov/news-9-25-25', bill=8.47, bill_note='900 kWh/month residential')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Gas', docket='U-21806', date='2025-09-30', req_rev=217.0, appr_rev=157.495, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Initial request $248M.', src_type='release', src='MPSC news release, 2025-09-30', url='https://www.michigan.gov/mpsc/commission/news-releases/2025/09/30/commission-approves-consumers-energy-gas-rate-increase-to-upgrade-system', bill=6.44, bill_note='75 ccf/month, +8.1%')
d(state='KY', utility='Duke Energy Kentucky', holding='Duke Energy', service='Electric', docket='2024-00354', date='2025-10-02', req_rev=70.0, appr_rev=43.7, req_roe=10.85, appr_roe=9.8, req_eq=52.73, appr_eq=None, outcome='Fully litigated', note="Hearing May 2025; ROE in the earnings-sharing mechanism set at 9.70%. Equity figure shown is the company's proposal.", src_type='order', src='KY PSC order and press release, Oct 2, 2025', url='https://psc.ky.gov/pscscf/2024%20Cases/2024-00354//20251002_PSC_ORDER.pdf', bill=12.51, bill_note='1,000 kWh/month residential, +10.04%')
d(state='CT', utility='United Illuminating', holding='Avangrid', service='Electric', docket='24-10-04', date='2025-10-28', req_rev=105.4, appr_rev=65.9, req_roe=10.5, appr_roe=9.25, req_eq=None, appr_eq=None, outcome='Fully litigated', note='9.45% base ROE less 20bp performance penalty. Approved increase derived from revenue requirement ($450.8M vs $384.9M).', src_type='release', src='PURA press release, Oct 28, 2025', url='https://portal.ct.gov/pura/press-releases/2025/pura-issues-final-decision-in-united-illuminating-rate-case')
d(state='OH', utility='AES Ohio', holding='AES Corp.', service='Electric', docket='24-1009-EL-AIR', date='2025-11-05', req_rev=235.0, appr_rev=168.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unopposed settlement.', src_type='release', src='PUCO news release, Nov 5, 2025', url='https://content.govdelivery.com/accounts/OHPUC/bulletins/3fa2d6d')
d(state='FL', utility='Florida Power & Light', holding='NextEra Energy', service='Electric', docket='20250011-EI', date='2025-11-20', req_rev=1545.0, appr_rev=945.0, req_roe=11.9, appr_roe=10.95, req_eq=59.6, appr_eq=59.6, outcome='Settled', note='4-year settlement opposed by Public Counsel (which proposed 10.60%); +$705M in 2027 vs $927M requested. ROE range 9.95-11.95%.', src_type='release', src='FPSC staff memorandum on the settlement, Doc. 15095-2025 (approved Nov 20, 2025)', url='https://www.psc.state.fl.us/library/filings/2025/15095-2025/15095-2025.pdf')
d(state='VA', utility='Dominion Energy Virginia', holding='Dominion Energy', service='Electric', docket='PUR-2025-00058', date='2025-11-25', req_rev=822.0, appr_rev=565.7, req_roe=10.4, appr_roe=9.8, req_eq=None, appr_eq=52.035, outcome='Fully litigated', note='Biennial review; plus $209.9M for 2027 (requested $345M). New data-center rate class.', src_type='order', src='VA SCC Final Order, Nov 25, 2025 (copy hosted by NPR)', url='https://npr.brightspotcdn.com/b6/ac/706130b64d2b8eee6a9832b97e48/20251125-virginiascc-dominionenergyruling.pdf')
d(state='PA', utility='Columbia Gas of Pennsylvania', holding='NiSource', service='Gas', docket='R-2025-3053499', date='2025-12-04', req_rev=110.5, appr_rev=55.6, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='', src_type='release', src='PA PUC press release, Dec 4, 2025', url='https://www.puc.pa.gov/press-release/2025/puc-approves-substantially-reduced-rate-changes-for-columbia-gas-of-pennsylvania-12042025')
d(state='CA', utility='Pacific Gas and Electric', holding='PG&E Corp.', service='Electric', docket='A.25-03-010 et al. (D.25-12-043)', date='2025-12-18', req_rev=None, appr_rev=None, req_roe=11.3, appr_roe=9.98, req_eq=None, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2026-28 (not a revenue case).', src_type='order', src='CPUC Decision 25-12-043', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M591/K833/591833054.PDF')
d(state='CA', utility='Southern California Edison', holding='Edison International', service='Electric', docket='A.25-03-010 et al. (D.25-12-043)', date='2025-12-18', req_rev=None, appr_rev=None, req_roe=11.75, appr_roe=10.03, req_eq=None, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2026-28 (not a revenue case).', src_type='order', src='CPUC Decision 25-12-043', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M591/K833/591833054.PDF')
d(state='CA', utility='San Diego Gas & Electric', holding='Sempra', service='Electric', docket='A.25-03-010 et al. (D.25-12-043)', date='2025-12-18', req_rev=None, appr_rev=None, req_roe=11.25, appr_roe=9.93, req_eq=None, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2026-28 (not a revenue case).', src_type='order', src='CPUC Decision 25-12-043', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M591/K833/591833054.PDF')
d(state='CA', utility='Southern California Gas', holding='Sempra', service='Gas', docket='A.25-03-010 et al. (D.25-12-043)', date='2025-12-18', req_rev=None, appr_rev=None, req_roe=11.0, appr_roe=9.78, req_eq=None, appr_eq=52.0, outcome='Fully litigated', note='Cost of capital decision for 2026-28 (not a revenue case).', src_type='order', src='CPUC Decision 25-12-043', url='https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M591/K833/591833054.PDF')
d(state='NY', utility='Consolidated Edison (electric)', holding='Consolidated Edison', service='Electric', docket='25-E-0072', date='2026-01-22', req_rev=1600.0, appr_rev=234.0, req_roe=None, appr_roe=9.4, req_eq=None, appr_eq=None, outcome='Settled', note='3-year joint proposal: $234M, $409.7M, $421.1M in years 1-3.', src_type='release', src='NY PSC press release, Jan 22, 2026', url='https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B107FE79B-0000-CE56-84B1-F2E562CE4E92%7D&DocTitle=PRESS+RELEASE+-+PSC+Dramatically+Reduces+Con+Edison')
d(state='NY', utility='Consolidated Edison (gas)', holding='Consolidated Edison', service='Gas', docket='25-G-0073', date='2026-01-22', req_rev=349.0, appr_rev=27.5, req_roe=None, appr_roe=9.4, req_eq=None, appr_eq=None, outcome='Settled', note='3-year joint proposal: $27.5M, $68.8M, $70.3M in years 1-3.', src_type='release', src='NY PSC press release, Jan 22, 2026', url='https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B107FE79B-0000-CE56-84B1-F2E562CE4E92%7D&DocTitle=PRESS+RELEASE+-+PSC+Dramatically+Reduces+Con+Edison')
d(state='AR', utility='Southwestern Electric Power (SWEPCO)', holding='American Electric Power', service='Electric', docket='25-003-U', date='2026-01-23', req_rev=135.9, appr_rev=63.4, req_roe=10.9, appr_roe=9.65, req_eq=None, appr_eq=44.27, outcome='Settled', note="Joint settlement approved (Order No. 17). Granted figure worked out from the order's revenue requirement ($329.69M approved vs $402.18M asked, i.e. $266.3M current). Equity share is of an imputed capital structure.", src_type='order', src='Arkansas PSC quarterly report, Q1 2026', url='https://media.ark.org/psc/QR_03-31-26.pdf')
d(state='KY', utility='Kentucky Utilities', holding='PPL Corp.', service='Electric', docket='2025-00113', date='2026-02-16', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.775, req_eq=None, appr_eq=None, outcome='Partly settled', note='Commission modified a non-unanimous stipulation; 9.675% ROE for riders. Rehearing order Mar 27, 2026.', src_type='order', src='KY PSC rehearing order, Mar 27, 2026', url='https://psc.ky.gov/pscscf/2025%20Cases/2025-00113/20260327_PSC_ORDER.pdf')
d(state='KY', utility='Louisville Gas and Electric', holding='PPL Corp.', service='Electric', docket='2025-00114', date='2026-02-16', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.775, req_eq=None, appr_eq=None, outcome='Partly settled', note='Electric and gas case; 9.675% ROE for riders.', src_type='order', src='KY PSC rehearing order, Mar 27, 2026', url='https://psc.ky.gov/pscscf/2025%20Cases/2025-00113/20260327_PSC_ORDER.pdf')
d(state='MI', utility='DTE Electric', holding='DTE Energy', service='Electric', docket='U-21860', date='2026-02-19', req_rev=574.1, appr_rev=242.406, req_roe=10.75, appr_roe=9.9, req_eq=50.75, appr_eq=50.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, Feb 19, 2026', url='https://www.michigan.gov/mpsc/commission/news-releases/2026/02/19/commission-approves-additional-242m-for-dte-electric-grid-upgrades', bill=4.93, bill_note='500 kWh/month, +4.6%')
d(state='AZ', utility='UNS Gas', holding='Fortis', service='Gas', docket='G-04204A-24-0237', date='2026-02-19', req_rev=None, appr_rev=None, req_roe=None, appr_roe=9.61, req_eq=None, appr_eq=None, outcome='Fully litigated', note='4-1 vote; first annual rate adjustment mechanism; fair value increment 0%.', src_type='release', src='ACC news release, Feb 20, 2026', url='https://azcc.gov/news/home/2026/02/20/uns-gas--inc.-is-the-first-utility-approved-by-acc-to-implement-anannual-rate-adjustment-mechanism-methodology-in-rate-case')
d(state='KS', utility='Atmos Energy (Kansas)', holding='Atmos Energy', service='Gas', docket='n/s', date='2026-02-26', req_rev=19.1, appr_rev=12.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Unanimous settlement.', src_type='release', src='KCC news release, Feb 26, 2026', url='https://www.kcc.ks.gov/news-2-26-26')
d(state='CT', utility='Yankee Gas (Eversource)', holding='Eversource Energy', service='Gas', docket='24-12-01', date='2026-03-11', req_rev=193.0, appr_rev=87.0, req_roe=None, appr_roe=9.48, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Decision on reconsideration; original decision Nov 5, 2025 ($83M).', src_type='release', src='PURA press release, Mar 11, 2026', url='https://portal.ct.gov/pura/press-releases/2026/pura-issues-final-decision-in-reconsideration-of-yankee-gas-rate-case')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Electric', docket='U-21870', date='2026-03-27', req_rev=None, appr_rev=276.607, req_roe=10.25, appr_roe=9.9, req_eq=50.75, appr_eq=50.0, outcome='Fully litigated', note='Commission removed almost 40% of the request.', src_type='release', src='MPSC news release, Mar 27, 2026', url='https://www.michigan.gov/mpsc/commission/news-releases/2026/03/27/commission-approves-additional-reliability-investments', bill=6.46, bill_note='500 kWh/month, +6.1%')
d(state='OH', utility='Ohio Power (AEP Ohio)', holding='American Electric Power', service='Electric', docket='25-0392-EL-AIR', date='2026-04-01', req_rev=97.0, appr_rev=11.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Settlement; with a temporary rate reduction, the average home bill fell $1.22/month vs Dec 2024 rates.', src_type='press', src="Ohio Consumers' Counsel fact sheet", url='https://www.occ.ohio.gov/factsheet/aep-ohio-rate-increase-25-0392-el-air')
d(state='TX', utility='Oncor Electric Delivery', holding='Sempra', service='Electric', docket='PUCT 58306', date='2026-04-17', req_rev=834.0, appr_rev=560.0, req_roe=10.55, appr_roe=9.75, req_eq=None, appr_eq=43.5, outcome='Settled', note='Unopposed settlement; residential impact about $4.64/month vs $7 requested.', src_type='press', src='Oncor rate case page (company)', url='https://www.oncor.com/ratecase', bill=4.64, bill_note='1,000 kWh/month, about +3% (vs $7 requested)')
d(state='PA', utility='PPL Electric Utilities', holding='PPL Corp.', service='Electric', docket='R-2025-3057164', date='2026-06-04', req_rev=356.3, appr_rev=275.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Settled', note='Joint settlement approved with modification; ROE not stated (black-box).', src_type='release', src='PA PUC press release, Jun 4, 2026', url='https://www.puc.pa.gov/press-release/2026/puc-issues-decision-in-ppl-electric-rate-proceeding-06042026')
d(state='SC', utility='Dominion Energy South Carolina', holding='Dominion Energy', service='Electric', docket='2025-325-E', date='2026-06-11', req_rev=334.0, appr_rev=219.3, req_roe=10.5, appr_roe=9.99, req_eq=None, appr_eq=None, outcome='Settled', note='Settlement approved by vote on Jun 11, 2026; written order to follow. Residential increase before a one-time bill credit.', src_type='press', src='AARP South Carolina case summary', url='https://www.aarp.org/states/south-carolina/how-aarp-helped-reduce-dominion-energys-rate-increase/', bill=11.97, bill_note='1,000 kWh residential bill, +7.62% before one-time credit')
d(state='MN', utility='Northern States Power-Minnesota', holding='Xcel Energy', service='Electric', docket='E-002/GR-24-320', date='2026-06-24', req_rev=353.0, appr_rev=82.9, req_roe=None, appr_roe=9.6, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2025: $82.9M of $353M; 2026: $127.3M of $137.5M. 9.6% ROE kept (challenged by AG and CUB).', src_type='release', src='MN PUC news release, Jun 24, 2026', url='https://content.govdelivery.com/accounts/MNPUBUC/bulletins/41d2eb6')
d(state='MD', utility='Washington Gas Light (Maryland)', holding='AltaGas', service='Gas', docket='Case 9849', date='2026-07-27', req_rev=82.5, appr_rev=38.134, req_roe=10.85, appr_roe=9.4, req_eq=None, appr_eq=None, outcome='Not stated', note='Commission granted under half of the ask.', src_type='order', src='MD PSC Order No. 92541, Jul 27, 2026', url='https://psc.maryland.gov/wp-content/uploads/2026/07/Order_WGL_App_GasRateInc-9849.pdf', bill=4.01, bill_note='average residential heating customer')
d(state='CO', utility='Public Service Co. of Colorado', holding='Xcel Energy', service='Electric', docket='25AL-0494E', date='2026-08-24', req_rev=356.0, appr_rev=157.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='56% cut from the request. Press reports say the Commission cut a $225M non-unanimous settlement.', src_type='release', src='Colorado PUC newsletter, Sep 14, 2026', url='https://content.govdelivery.com/accounts/CODORA/bulletins/42a8336', bill=5.0, bill_note='average residential bill, +4.77%')
d(state='MD', utility='Potomac Electric Power (Pepco)', holding='Exelon', service='Electric', docket='Case No. 9820', date='2026-08-28', req_rev=119.876, appr_rev=50.946, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Order No. 92607. Authorized overall rate of return 7.22% vs 7.85% requested.', src_type='order', src='MD PSC Order No. 92607, Aug 28, 2026', url='https://psc.maryland.gov/wp-content/uploads/2026/08/Order_PepcoRateAdj-9820.pdf')
d(state='CO', utility='Public Service Co. of Colorado', holding='Xcel Energy', service='Gas', docket='25AL-0538G', date='2026-09-04', req_rev=None, appr_rev=122.7, req_roe=None, appr_roe=9.2, req_eq=None, appr_eq=54.5, outcome='Settled', note='PUC confirms date, 35% cut from request and bill impact; amount, ROE and equity still from press.', src_type='press', src='Report of CO PUC decision, Sep 2026 (PUC newsletter Sep 14, 2026 confirms bill impact)', url='https://gcn.com/colorado-puc-approves-xcel-energy-gas/21450/', bill=5.16, bill_note='average residential bill, +8.6%')
d(state='MI', utility='DTE Gas', holding='DTE Energy', service='Gas', docket='U-21973', date='2026-09-10', req_rev=162.7, appr_rev=74.52, req_roe=10.25, appr_roe=9.8, req_eq=50.75, appr_eq=50.0, outcome='Fully litigated', note='Net of $74.8M IRM charge already in rates (gross request $237.5M).', src_type='release', src='MPSC news release, Sep 10, 2026', url='https://www.michigan.gov/mpsc/commission/news-releases/2026/09/10/mpsc-approves-dte-gas-co-infrastructure-investments', bill=2.87, bill_note='75 ccf/month, +3.34%')
d(state='MI', utility='Consumers Energy', holding='CMS Energy', service='Gas', docket='U-21981', date='2026-10-15', req_rev=240.0, appr_rev=139.176, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=50.0, outcome='Fully litigated', note='', src_type='release', src='MPSC news release, Oct 15, 2026', url='https://www.michigan.gov/mpsc/commission/news-releases/2026/10/15/mpsc-approves-continued-safety-investments-for-consumers-natural-gas-system', bill=3.92, bill_note='75 ccf/month, +4.33%')
d(state='IL', utility='Nicor Gas', holding='Southern Company Gas', service='Gas', docket='26-0099', date='2026-10-15', req_rev=221.0, appr_rev=82.0, req_roe=10.35, appr_roe=9.48, req_eq=None, appr_eq=None, outcome='Settled', note='Settlement; consumer groups had sought 8.95% ROE. Fixed charge cut from $21 to $15.', src_type='press', src='WTTW News, Oct 15, 2026', url='https://news.wttw.com/node/55243', bill=2.0, bill_note='about $2/month, residential (press report)')
d(state='OR', utility='NW Natural', holding='NW Natural Holding', service='Gas', docket='UG 527', date='2026-10-30', req_rev=None, appr_rev=13.0, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='Partial stipulation; +7.3% typical residential bill. Decision date approximate.', src_type='release', src='Oregon PUC press release PR-2026-25', url='https://www.oregon.gov/puc/news-events/Documents/PR-202625.pdf', bill=6.3, bill_note='54 therms/month, +7.3%')
d(state='OK', utility='Public Service Co. of Oklahoma', holding='American Electric Power', service='Electric', docket='PUD2025-000075', date='2026-11-05', req_rev=None, appr_rev=None, req_roe=None, appr_roe=None, req_eq=None, appr_eq=None, outcome='Partly settled', note='2-1 vote; 3.55% increase vs about 15% requested; Commission did not adopt the settlement in full. Order No. 761871.', src_type='press', src='Report of OCC order, Nov 2026', url='https://gcn.com/oklahoma-regulators-approve-pso-rate-hike/23300/')
d(state='WI', utility='Wisconsin Electric Power (We Energies)', holding='WEC Energy Group', service='Electric', docket='5-UR-112', date='2026-11-06', req_rev=None, appr_rev=None, req_roe=9.9, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Fully litigated', note='2027-28 test years: base electric +3.9% (2027) and +3.5% (2028) vs +4.6%/+4.5% requested. ROE cut from 9.8%.', src_type='press', src='Wisconsin Public Radio report, Nov 2026', url='https://www.wpr.org/energy/regulators-rate-hikes-we-energies-wisconsin-public-service')
d(state='WI', utility='Wisconsin Public Service', holding='WEC Energy Group', service='Electric', docket='6690-UR-129', date='2026-11-06', req_rev=None, appr_rev=None, req_roe=9.9, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Fully litigated', note='Electric +0.3% (2027), +2.9% (2028).', src_type='press', src='Wisconsin Public Radio report, Nov 2026', url='https://www.wpr.org/energy/regulators-rate-hikes-we-energies-wisconsin-public-service')
d(state='NC', utility='Duke Energy Carolinas', holding='Duke Energy', service='Electric', docket='E-7, Sub 1320', date='2026-11-17', req_rev=1000.0, appr_rev=496.0, req_roe=10.95, appr_roe=9.8, req_eq=None, appr_eq=53.0, outcome='Settled', note='Two-year plan total. Docket number to verify.', src_type='press', src='Press reports of NCUC orders, Nov 2026', url='https://www.panabee.com/news/duke-energy-north-carolina-rate-orders-set-834-million-in-two-year-revenue-increases', bill=9.62, bill_note='residential, first-year step (2027), as reported; second step +$5.89')
d(state='NC', utility='Duke Energy Progress', holding='Duke Energy', service='Electric', docket='E-2, Sub 1350', date='2026-11-17', req_rev=729.0, appr_rev=338.0, req_roe=None, appr_roe=9.8, req_eq=None, appr_eq=53.0, outcome='Settled', note='Two-year plan total. Docket number to verify.', src_type='press', src='Press reports of NCUC orders, Nov 2026', url='https://www.panabee.com/news/duke-energy-north-carolina-rate-orders-set-834-million-in-two-year-revenue-increases', bill=6.53, bill_note='residential, first-year step (2027), as reported; second step +$4.66')
d(state='IL', utility='Peoples Gas Light & Coke', holding='WEC Energy Group', service='Gas', docket='26-0065', date='2026-11-19', req_rev=144.0, appr_rev=40.3, req_roe=10.1, appr_roe=9.48, req_eq=None, appr_eq=None, outcome='Fully litigated', note='', src_type='press', src='Capitol News Illinois / NPR Illinois, Nov 19, 2026', url='https://www.northernpublicradio.org/illinois/2026-11-19/regulators-struck-103m-from-peoples-gas-rate-hike-request')
d(state='PA', utility='Peoples Natural Gas', holding='Essential Utilities', service='Gas', docket='R-2026-3060855', date='2026-12-03', req_rev=163.96, appr_rev=84.99, req_roe=11.25, appr_roe=9.95, req_eq=None, appr_eq=None, outcome='Fully litigated', note='4-1 vote; ALJ had recommended 10.20% ROE.', src_type='release', src='PA PUC press release, Dec 3, 2026', url='https://www.puc.pa.gov/press-release/2026/puc-approves-peoples-gas-rate-changes-significantly-smaller-than-companys-original-request-12032026')
d(state='AZ', utility='Arizona Public Service', holding='Pinnacle West Capital', service='Electric', docket='E-01345A-25-0105 (to verify)', date='2026-12-17', req_rev=None, appr_rev=453.4, req_roe=None, appr_roe=9.5, req_eq=None, appr_eq=None, outcome='Fully litigated', note='3-2 vote after 15-hour meeting; formula rate approved; no return on fair value increment. Figures from company 8-K summary: verify against decision.', src_type='press', src='KJZZ / company 8-K summary, Dec 2026', url='https://www.kjzz.org/politics/2026-12-18/arizona-regulators-approve-aps-rate-increase-after-15-hour-hearing')

pr("KY", "Kentucky Power", "American Electric Power", "Electric", "2020-00174", "2021-01-13", 70.1, 52.4, 10.0, 9.3, None, None, "Not stated",
   "Riders set at 9.1% ROE. Bill rise largely offset in winter by a $24.05 surcredit.", "KY PSC order and press release, Jan 13, 2021", "https://psc.ky.gov/agencies/psc/press/012021/0113_r01.pdf", "release")
D[-1].update(bill=18.59, bill_note="1,100 kWh residential bill before credits, +15.46%")
pr("KY", "Duke Energy Kentucky", "Duke Energy", "Electric", "2022-00372", "2023-10-12", 75.177, 47.498, 10.35, 9.75, 52.145, 52.145, "Fully litigated",
   "Ask later amended to $68.8M. Earnings-sharing ROE set at 9.65%. Residential class about +15%.", "KY PSC final order, Case 2022-00372", "https://psc.ky.gov/PSCSCF/2022%20cases/2022-00372/20231012_PSC_ORDER.pdf", "order")
pr("MO", "Ameren Missouri", "Ameren", "Electric", "ER-2021-0240 (to verify)", "2022-02-28", 299.0, 220.0, None, None, None, None, "Settled",
   "Unanimous agreements; date shown is when new rates took effect (release date not shown). First general electric increase since Mar 2017.", "MO PSC press release PR-22-96", "https://psc.mo.gov/Electric/PSC_Approves_Unanimous_Agreements_in_Ameren_Missouri_Rate_Cases--pr-22-96", "release")
pr("MO", "Ameren Missouri (gas)", "Ameren", "Gas", "GR-2021-0241 (to verify)", "2022-02-28", 9.4, 5.0, None, None, None, None, "Settled",
   "Unanimous agreement; date shown is when new rates took effect. First general gas increase since Jan 2011.", "MO PSC press release PR-22-96", "https://psc.mo.gov/Electric/PSC_Approves_Unanimous_Agreements_in_Ameren_Missouri_Rate_Cases--pr-22-96", "release")
pr("IN", "Indiana Michigan Power", "American Electric Power", "Electric", "Cause 45576", "2022-02-23", 104.0, -94.7, None, None, None, None, "Settled",
   "Settlement among nearly all parties removed about $141M of Rockport Unit 2 costs from base rates, so revenues FELL 5.9%. ROE not stated in the release.", "IURC press release, Feb 23, 2022", "https://secure.in.gov/iurc/files/IURC-Issues-Order-in-IM-Rate-Case-02232022.pdf", "release")
D[-1].update(bill=-9.43, bill_note="1,000 kWh residential bill after both phases (-$1.48 then -$7.95)")
pr("MN", "CenterPoint Energy Minnesota Gas", "CenterPoint Energy", "Gas", "G-008/GR-21-435", "2022-08-18", 67.0, 48.5, None, None, None, None, "Settled",
   "Settlement adopted (+4.2% vs 6.5% asked); interim rates had been +3.9% for residential customers.", "MN PUC news release, Aug 19, 2022", "https://content.govdelivery.com/accounts/MNPUBUC/bulletins/328d37d", "release")
pr("MN", "Northern States Power-Minnesota", "Xcel Energy", "Gas", "n/s (2023-24 gas case)", "2025-02-13", 59.03, 46.31, None, None, None, None, "Settled",
   "Settlement approved (+7.5% vs 9.6% asked); interim +8.5% from Jan 2024 to be partly refunded.", "MN PUC news release, Feb 13, 2025", "https://content.govdelivery.com/accounts/MNPUBUC/bulletins/3d23622", "release")
pr("OK", "Oklahoma Gas and Electric", "OGE Energy", "Electric", "PUD 202100164", "2022-09-08", 163.5, 30.0, None, 9.5, None, None, "Settled",
   "Unanimous approval of settlement; ROE kept at the existing 9.5%.", "Oklahoma Corporation Commission news release, Sep 8, 2022", "https://oklahoma.gov/occ/news/news-feed/2022/oklahoma-gas-and-electric-rate-case-settlement.html", "release")
D[-1].update(bill=2.07, bill_note="average residential customer, monthly")
pr("AZ", "Arizona Public Service", "Pinnacle West Capital", "Electric", "E-01345A-19-0236", "2021-11-02", 184.0, -119.0, None, None, None, None, "Fully litigated",
   "3-2 vote cut revenues by about $119M and reduced the ROE; APS later sued. ROE figure to be added from the decision.", "Southwest Energy Efficiency Project release, Nov 3, 2021", "https://www.swenergy.org/acc-slashes-aps-rates/")
pr("NC", "Duke Energy Carolinas", "Duke Energy", "Electric", "E-7, Sub 1214", "2021-03-31", 291.0, 29.0, None, 9.6, None, 52.0, "Partly settled",
   "Net figures after excess deferred tax give-backs (gross $446M asked, about $325M approved).", "Duke Energy 8-K exhibit 99.1 (Apr 2021) on the NCUC order", "https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm")
pr("NC", "Duke Energy Progress", "Duke Energy", "Electric", "E-2, Sub 1219", "2021-04-16", 464.0, 180.0, 10.3, 9.6, 53.0, 52.0, "Partly settled",
   "Stipulations approved without change. Net of tax and rider give-backs; granted rises to $248M in years 3-5.", "Duke Energy 8-K exhibit 99.1 (Apr 2021) on the NCUC order", "https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm")
pr("VA", "Dominion Energy Virginia", "Dominion Energy", "Electric", "PUR-2021-00058", "2021-11-18", None, -50.0, None, 9.35, None, None, "Not stated",
   "2021 triennial review: statutory maximum $50M/yr rate cut plus $330M refunds; ROE for 2021-23.", "VA SCC report to the General Assembly (RD418, 2022)", "https://rga.lis.virginia.gov/Published/2022/RD418/PDF", "order")
D[-1].update(bill=-0.90, bill_note="typical residential customer, monthly")
pr("VA", "Appalachian Power", "American Electric Power", "Electric", "PUR-2020-00015", "2020-11-24", None, None, None, 9.2, None, None, "Not stated",
   "2020 triennial review (2017-19); partly reversed by the Supreme Court of Virginia in Aug 2022.", "VA SCC report to the General Assembly (RD418, 2022)", "https://rga.lis.virginia.gov/Published/2022/RD418/PDF", "order")
pr("CA", "Southern California Gas", "Sempra", "Gas", "A.22-05-015 (2024 GRC)", "2024-12-19", 952.0, 323.6, None, None, None, None, "Not stated",
   "Test-year 2024 general rate case: $3.806B revenue requirement approved vs $4.434B asked ($3.482B in 2023). Ask and grant shown as increases over 2023. ROE is set in the separate cost-of-capital case.", "CPUC Sempra GRC fact sheet", "https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/general-rate-cases/sempra-grc-fact-sheet.pdf", "release")
pr("CA", "San Diego Gas & Electric", "Sempra", "Electric", "A.22-05-016 (2024 GRC)", "2024-12-19", 497.0, 188.6, None, None, None, None, "Not stated",
   "Test-year 2024 GRC, electric and gas combined: $2.699B approved ($2.193B electric, $506M gas) vs $3.007B asked ($2.510B in 2023). ROE is set in the cost-of-capital case.", "CPUC Sempra GRC fact sheet", "https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/general-rate-cases/sempra-grc-fact-sheet.pdf", "release")
pr("NJ", "Elizabethtown Gas", "South Jersey Industries", "Gas", "GR21121254", "2022-08-17", 76.62, 40.0, 10.75, 9.6, None, 52.0, "Settled",
   "Stipulation of company, Board Staff and Rate Counsel adopted; granted figure includes taxes. Overall return 6.83%.", "NJ BPU order, Aug 17, 2022 (Item 2D)", "https://www.nj.gov/bpu/pdf/boardorders/2022/20220817/2D ORDER ETG Base Rate Case.pdf", "order")
D[-1].update(bill=10.38, bill_note="100-therm residential bill, +9.4%")
pr("NJ", "South Jersey Gas", "South Jersey Industries", "Gas", "GR22040253", "2022-12-21", 81.5, 25.0, 10.75, 9.6, None, 54.0, "Settled",
   "Stipulation adopted (+3.4%). Overall return 6.93%.", "NJ BPU order, Dec 21, 2022 (Item 2E)", "https://www.nj.gov/bpu/pdf/boardorders/2022/20221221/2E ORDER SJG 2022 Base Rate Case.pdf", "order")
D[-1].update(bill=6.75, bill_note="100-therm residential bill, +3.4%")
pr("WI", "Wisconsin Public Service", "WEC Energy Group", "Electric", "6690-UR-128", "2024-12-19", None, 55.1, 10.0, 9.8, None, 54.39, "Not stated",
   "Two-year plan: granted shown is the 2025 step (+4.48%); 2026 step $85.1M (+6.82%). Asked +8.7% for 2025. Equity share is the regulatory capital structure (target 53%).", "PSCW Final Decision 6690-UR-128 (copy hosted by WPS)", "https://www.wisconsinpublicservice.com/company/wi_tariffs/wpsc-electric-final-order.pdf", "order")
pr("WI", "Wisconsin Public Service (gas)", "WEC Energy Group", "Gas", "6690-UR-128 (gas)", "2024-12-19", None, 14.9, 10.0, 9.8, None, 54.39, "Not stated",
   "Granted shown is the 2025 step (+3.75%); 2026 step $28.4M (+6.81%).", "PSCW Final Decision 6690-UR-128 (copy hosted by WPS)", "https://www.wisconsinpublicservice.com/company/wi_tariffs/wpsc-electric-final-order.pdf", "order")
pr("WI", "Wisconsin Electric Power (gas)", "WEC Energy Group", "Gas", "5-UR-111 (gas)", "2024-12-19", None, 41.3, None, 9.8, None, 57.06, "Not stated",
   "WEPCO gas, 2025 step (+7.10%); 2026 step $71.1M. Wisconsin Gas got $34.5M (2025) and $58.0M (2026) in the same decision.", "PSCW Final Decision 5-UR-111 (copy hosted by We Energies)", "https://www.we-energies.com/pdfs/etariffs/wisconsin/electric-final-order.pdf", "order")
pr("NJ", "New Jersey Natural Gas", "New Jersey Resources", "Gas", "GR21030679", "2021-11-17", 162.462, 79.269, 10.5, 9.6, None, 54.0, "Settled",
   "Settlement adopted: $79.0M base plus $0.269M SAFE II/NJ RISE, excluding sales tax. Overall return 6.84%.", "NJ BPU order, Nov 17, 2021 (Item 2K)", "https://nj.gov/bpu/pdf/boardorders/2021/20211117/2K ORDER NJNG 2021 BRC.pdf", "order")
D[-1].update(bill=11.62, bill_note="100-therm residential bill, +9.9%")
pr("TX", "CenterPoint Energy Houston Electric", "CenterPoint Energy", "Electric", "PUCT 49421", "2020-02-14", 161.0, 13.0, 10.4, 9.4, None, 42.5, "Settled",
   "Non-unanimous settlement approved at the Feb 14, 2020 open meeting; written order signed March 2020 (day not shown on the order).", "PUCT order, Docket 49421", "https://interchange.puc.texas.gov/Documents/49421_792_1054963.PDF", "order")
pr("FL", "Florida Power & Light", "NextEra Energy", "Electric", "20210015-EI", "2021-12-02", None, 692.0, None, 10.6, None, None, "Settled",
   "Four-year settlement (Order PSC-2021-0446-S-EI; vote Oct 26, 2021). Granted shown is the 2022 step; a further $560M from Jan 1, 2023. ROE range 9.7-11.7%, with a possible 20bp Treasury trigger. Typical 1,000 kWh bill about $113.85 in 2022 per the company.", "Settlement filed with NextEra 8-K; FPSC amendatory order PSC-2021-0446A-S-EI", "https://www.sec.gov/Archives/edgar/data/37634/000075330821000152/exhibit99tonee-fpl8xkdated.htm")
rel("IL", "Ameren Illinois", "Ameren", "Gas", "25-0084", "2025-11-19", 128.8, 73.0, 10.7, 9.6, None, None, "Not stated",
   "ICC cut $55.8M from the request; granted shown is the request less that cut.", "ICC news release, Nov 19, 2025", "https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/31936-11.19.25-ameren-25-0084.pdf.pdf")
rel("IL", "Nicor Gas", "Southern Company Gas", "Gas", "25-0055", "2025-11-19", 314.3, 167.8, 10.35, 9.6, None, None, "Not stated",
   "ICC cut $146.5M (nearly 47%) from the request; granted shown is the request less that cut.", "ICC news release, Nov 19, 2025", "https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/31934-11.19.25-nicor-25-0055.pdf.pdf")
pr("NJ", "Jersey Central Power & Light", "FirstEnergy", "Electric", "ER20020146", "2020-10-28", 185.34, 94.0, 10.15, 9.6, None, 51.44, "Settled",
   "Stipulation adopted. Bill change takes effect Nov 1, 2021.", "NJ BPU order, Oct 28, 2020 (Item 2B)", "https://www.nj.gov/bpu/pdf/boardorders/2020/20201028/2B%20-%20ORDER%20JCP&L%202020%20Base%20Rate%20Filing.pdf", "order")
D[-1].update(bill=4.02, bill_note="768 kWh residential bill, +4.0%")
pr("NJ", "Atlantic City Electric", "Exelon", "Electric", "ER23020091", "2023-11-17", 91.08, 45.0, 10.5, 9.6, None, 50.2, "Settled",
   "Two phases: $36M, then up to $9M tied to smart meter activation; excludes sales tax. Overall return 6.68%.", "NJ BPU order, Nov 17, 2023 (Item 2A)", "https://www.nj.gov/bpu/pdf/boardorders/2023/20231117/2A%20ORDER%20ACE%20Base%20Rate%20Case.pdf", "order")
D[-1].update(bill=5.16, bill_note="643 kWh residential bill, Phase One")
pr("NJ", "Rockland Electric", "Consolidated Edison", "Electric", "ER21050823", "2021-12-15", 19.5, 9.65, 10.0, 9.6, None, 48.51, "Settled",
   "Stipulation adopted (+4.6% overall revenue); rates from Jan 1, 2022. Asked shown is the final 12+0 update.", "NJ BPU order, Dec 15, 2021 (Item 2B)", "https://nj.gov/bpu/pdf/boardorders/2021/20211215/2B ORDER RECO 2021 BRC.pdf", "order")
D[-1].update(bill=7.65, bill_note="925 kWh residential bill, +4.5%")
pr("NJ", "Public Service Electric & Gas", "PSEG", "Electric", "ER18010029", "2018-10-29", None, 8.4, 10.1, 9.6, None, 54.0, "Settled",
   "Net of tax-reform credits: base increase $88.9M offset by Tax Adjustment Credits. Typical annual electric bill +$5.36 (0.45%). Combined request about $272M.", "NJ BPU order, Oct 29, 2018 (Item 2K)", "https://www.nj.gov/bpu/pdf/boardorders/2018/20181029/10-29-18-2K.pdf", "order")
pr("NJ", "Public Service Electric & Gas", "PSEG", "Gas", "GR18010030", "2018-10-29", None, -21.8, 10.1, 9.6, None, 54.0, "Settled",
   "Net of tax-reform credits: base increase $123.1M offset by Tax Adjustment Credits. Typical annual gas bill -$7.02 (0.78%).", "NJ BPU order, Oct 29, 2018 (Item 2K)", "https://www.nj.gov/bpu/pdf/boardorders/2018/20181029/10-29-18-2K.pdf", "order")
rel("MD", "Baltimore Gas and Electric (electric)", "Exelon", "Electric", "Case 9645", "2020-12-16", 109.0, 59.3, None, 9.5, None, None, "Not stated",
   "Three-year plan (Order 89678): +$59.3M 2021, +$39.2M 2022, +$41.4M 2023. Asked shown is BGE's 2021 step. No 2021 bill increase because tax credits offset it.", "MD PSC news release, Dec 16, 2020", "https://psc.maryland.gov/wp-content/uploads/MD-PSC-Decision-in-BGE-MRP-9645_1216220-FINAL.pdf")
rel("MD", "Baltimore Gas and Electric (gas)", "Exelon", "Gas", "Case 9645 (gas)", "2020-12-16", 65.9, 53.2, None, 9.65, None, None, "Not stated",
   "Three-year plan (Order 89678): +$53.2M 2021, +$8.9M 2022, +$11.8M 2023. Asked shown is BGE's 2021 step.", "MD PSC news release, Dec 16, 2020", "https://psc.maryland.gov/wp-content/uploads/MD-PSC-Decision-in-BGE-MRP-9645_1216220-FINAL.pdf")
pr("MD", "Potomac Electric Power (Pepco)", "Exelon", "Electric", "Case 9655", "2021-06-28", 44.0, 20.6, None, None, None, None, "Not stated",
   "Three-year plan (Order 89868, two commissioners dissenting): +$20.6M year one (offset by tax credits), +$16.3M year two, +$15.3M year three. Pepco asked $44M, $78M, $110M.", "MD PSC 2021 Annual Report", "https://psc.maryland.gov/wp-content/uploads/2021-MD-PSC-Annual-Report.pdf", "order")
pr("MD", "Delmarva Power & Light (MD)", "Exelon", "Electric", "Case 9681", "2022-12-14", 37.5, 16.94, None, 9.6, None, 50.5, "Settled",
   "Three-year settlement (Order 90445): $16.94M 2023, $5.97M 2024, $6.01M 2025 ($28.9M total, against $37.5M asked over the plan). Asked shown is the full-plan request.", "MD PSC Order No. 90445", "https://psc.maryland.gov/wp-content/uploads/Order-No.-90445-DPL-Multi-Year-Rate-Plan.pdf", "order")
D[-1].update(bill=5.10, bill_note="1,004 kWh residential bill, year one (+2.98%)")
rel("SC", "Dominion Energy South Carolina", "Dominion Energy", "Electric", "2020-125-E", "2021-08-16", 178.0, 35.6, 10.25, 9.5, None, None, "Settled",
   "PSC order approving the settlement, Aug 16, 2021. Net increase; bill rise about 82% below the request.", "SC Office of Regulatory Staff report to the PUR Committee, Sept 2021", "https://www.scstatehouse.gov/CommitteeInfo/PublicUtilitiesReviewComm/9-10-21 ORS Performance Summary PURC Report FY 20-21-FINAL.pdf")
D[-1].update(bill=1.81, bill_note="average residential bill, +1.46%")
rel("CA", "Southern California Edison", "Edison International", "Electric", "A.19-08-013", "2021-08-19", None, None, None, None, None, None, "Not stated",
   "2021 GRC: revenue requirement $6.899B, +7.63% against +19.03% asked ($730M less than requested). ROE is set in the separate cost-of-capital case.", "CPUC news release, Aug 19, 2021", "https://webproda.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-decision-in-sce-2021-rate-case")
D[-1].update(bill=12.41, bill_note="typical non-CARE residential, +8.9%")
pr("MD", "Delmarva Power & Light (MD)", "Exelon", "Electric", "Case 9670", "2022-03-02", 28.8, 12.5, None, 9.6, None, None, "Settled",
   "Order No. 90099 approved a settlement (not appealed).", "MD PSC 2022 Annual Report", "https://psc.maryland.gov/wp-content/uploads/2022-MD-PSC-Annual-Report.pdf", "order")
pr("MD", "Columbia Gas of Maryland", "NiSource", "Gas", "Case 9680", "2022-11-17", 7.12, 4.8, None, 9.65, None, None, "Not stated",
   "Final order after a proposed order of Nov 3, 2022. Asked equalled an 11.52% revenue increase.", "MD PSC 2022 Annual Report", "https://psc.maryland.gov/wp-content/uploads/2022-MD-PSC-Annual-Report.pdf", "order")
pr("NJ", "Atlantic City Electric", "Exelon", "Electric", "ER20120746", "2021-07-14", 71.3, 41.0, None, 9.6, None, 50.21, "Settled",
   "Stipulation adopted at the Jul 14, 2021 agenda; granted excludes sales tax ($43.7M with it); new rates from Jan 1, 2022. Asked includes sales tax. Overall return 6.99%.", "NJ BPU order (Item 2B, Jul 14, 2021 agenda)", "https://nj.gov/bpu/pdf/boardorders/2021/20210714/2B ORDER ACE 2020 BRC.pdf", "order")
D[-1].update(bill=4.22, bill_note="680 kWh residential bill, +3.27%")
rel("MN", "Northern States Power-Minnesota", "Xcel Energy", "Gas", "G-002/GR-25-356", "2026-11-06", 63.4, 36.9, 10.65, 9.3, None, None, "Partly settled",
   "Partial settlement (AG did not join); Commission changed the ROE and cut the request by more than 40% (+4.8%). Interim rates of $51.5M (6.8%) were higher, so customers get a refund. Asked ROE from the MN PUC case page.", "MN PUC news release, Nov 6, 2026", "https://content.govdelivery.com/accounts/MNPUBUC/bulletins/43151be")
# Batch 1, collected Dec 22, 2026. Paste into data/decisions_raw.py above the "new rows go above this line" marker.
# Same helpers: pr(st, utility, holding, service, docket, date, req_rev, appr_rev, req_roe, appr_roe, req_eq, appr_eq, outcome, note, src, url, src_type)
pr("PA", "UGI Electric", "UGI Corp.", "Electric", "R-2025-3059430", "2026-12-17", 17.283, 13.201, 10.85, None, None, None, "Fully litigated",
   "Commission rejected a contested $10.7M black-box settlement and set rates itself (+9.08%). The authorized ROE is not yet confirmed from the order text.", "PA PUC Opinion and Order, Dec 17, 2026", "https://www.puc.pa.gov/pcdocs/1965014.pdf", "order")
pr("MO", "Evergy Missouri Metro", "Evergy", "Electric", "ER-2026-0143", "2026-12-16", 137.9, None, 10.5, 9.73, None, None, "Partly settled",
   "Commission adopted staff's 9.73% ROE and called 10.5% excessive. Revenue settled by unopposed agreement; the total increase is not confirmed from the order text. Ask is before fuel rebasing ($140.4M with it). Effective Dec 26, 2026.", "MO PSC Report and Order, Dec 16, 2026", "https://www.efis.psc.mo.gov/Document/Display/902824", "order")
pr("FL", "Tampa Electric", "Emera", "Electric", "20240026-EI", "2024-12-03", 296.6, 184.9, 11.5, 10.5, None, None, "Fully litigated",
   "First-year figures; ask reduced to $287.9M in Aug 2024. Further steps of $86.6M in 2026 and $9.1M in 2027. Date is the Commission vote.", "FL PSC Order PSC-2025-0203-FOF-EI and staff memorandum of Dec 13, 2024", "https://floridapsc.com/library/Orders/2025/04417-2025.pdf", "order")
D[-1].update(bill=9.14, bill_note="1,000 kWh residential bill, all clauses included")
pr("UT", "Rocky Mountain Power (Utah)", "Berkshire Hathaway Energy", "Electric", "24-035-04", "2025-04-25", 330.2, 87.2, 9.65, 9.375, None, 44.43, "Fully litigated",
   "Asked figures are the final request; the original ask was $667M. A review order of Jul 3, 2025 corrected an insurance item (+$7.0M).", "UT PSC order on review, Jul 3, 2025; Utah Dept. of Commerce release, Apr 28, 2025", "https://pscdocs.utah.gov/electric/24docs/2403504/3405532403504,2303540,and2303544odrfr7-3-2025.pdf", "order")
pr("ID", "Idaho Power", "IDACORP", "Electric", "IPC-E-23-11", "2023-12-28", 111.305, 54.7, None, 9.6, None, None, "Settled",
   "Settlement approved, +4.25% on average; overall return 7.247%, capital structure not specified.", "ID PUC Order No. 36042", "https://puc.idaho.gov/Fileroom/PublicFiles/ELEC/IPC/IPCE2311/OrdNotc/20231228Final_Order_No_36042.pdf", "order")
pr("ID", "Idaho Power", "IDACORP", "Electric", "IPC-E-25-16", "2025-12-30", 199.1, 110.0, None, 9.6, None, None, "Settled",
   "Settlement approved (Order No. 36892), +7.48%. ROE and 7.410% overall return are from the settlement as set out in Order No. 36832.", "ID PUC news release, Dec 30, 2025", "https://puc.idaho.gov/Fileroom/PublicFiles/Press/20251231Idaho Power 1230 Release.pdf.pdf", "release")
D[-1].update(bill=12.13, bill_note="900 kWh residential bill")
_u = "https://puc.idaho.gov/Fileroom/PublicFiles/ELEC/AVU/AVUE2501/OrdNotc/20250829Final_Order_No_36741.pdf"
pr("ID", "Avista Utilities (Idaho)", "Avista Corp.", "Electric", "AVU-E-25-01", "2025-08-29", 43.0, 19.487, 10.4, 9.6, 50.0, 50.0, "Settled",
   "First-year figures of a two-year plan; second step from Sep 1, 2026 (+4.6%).", "ID PUC Order No. 36741", _u, "order")
pr("ID", "Avista Utilities (Idaho gas)", "Avista Corp.", "Gas", "AVU-G-25-01", "2025-08-29", 8.8, 4.58, 10.4, 9.6, 50.0, 50.0, "Settled",
   "First-year figures of a two-year plan; second year is a $0.2M decrease.", "ID PUC Order No. 36741", _u, "order")
_u = "https://psc.mt.gov/News/Special/FinalOrder7860y_DOC-26058.pdf"
pr("MT", "NorthWestern Energy", "NorthWestern Energy Group", "Electric", "2022.07.078", "2023-10-27", 105.127, 67.377, 10.6, 9.65, None, 48.02, "Settled",
   "Ask is the company's rebuttal figure. Granted is base revenue; property taxes add $14.5M.", "MT PSC Final Order 7860y", _u, "order")
pr("MT", "NorthWestern Energy (gas)", "NorthWestern Energy Group", "Gas", "2022.07.078 (gas)", "2023-10-27", 26.589, 14.06, 10.6, 9.55, None, 48.02, "Settled",
   "Ask is the company's rebuttal figure. Granted is base revenue; property taxes add $4.2M.", "MT PSC Final Order 7860y", _u, "order")
pr("MT", "Montana-Dakota Utilities (Montana)", "MDU Resources", "Electric", "2022.11.099", "2023-08-08", 10.499, 6.1, 10.5, 9.65, None, None, "Settled",
   "Approved 3-2; ask later updated to $11.5M. Order dated Aug 8, 2023, served Sep 21, 2023.", "MT PSC final order", "https://www.montana-dakota.com/wp-content/uploads/PDFs/Rates-Tariffs/Montana/Electric/2023/MT-PSC-Final-Order.pdf", "order")
rel("DC", "Potomac Electric Power (Pepco DC)", "Exelon", "Electric", "FC 1176", "2024-11-26", 190.7, 123.4, None, 9.5, None, None, "Fully litigated",
   "Total over the two years 2025-26. Modified multiyear plan, approved as an extended pilot. Date is the Commission's release.", "DC PSC news release, Nov 26, 2024", "https://www.globenewswire.com/de/news-release/2024/11/26/2987638/0/en/dcpsc-approves-modified-multiyear-rate-plan-for-pepco-on-extended-pilot-basis.html")
D[-1].update(bill=7.54, bill_note="average residential customer, 2025 step; $3.80 more in 2026")
rel("DC", "Washington Gas Light (DC)", "AltaGas", "Gas", "FC 1180", "2025-11-19", 45.6, 33.4, None, 9.65, None, None, "Fully litigated",
   "Approved 2-1. Includes $12.5M moved from the pipe-replacement surcharge. Overall return 7.43%.", "DC PSC case page and news release, Nov 19, 2025", "https://dcpsc.org/Newsroom/HotTopics/Rate-Case-Applications/FC1180.aspx")
D[-1].update(bill=11.24, bill_note="average residential heating customer, +12.87%")
pr("OR", "Pacific Power (PacifiCorp)", "Berkshire Hathaway Energy", "Electric", "UE 433", "2024-12-19", 322.3, None, 10.3, 9.5, 50.0, 50.0, "Fully litigated",
   "About +8.5% against +17.9% first asked; dollar amount not stated. The company cut its ask to $208.8M and 9.65% ROE during the case.", "OR PUC Order No. 24-447", "https://apps.puc.state.or.us/orders/2024ords/24-447.pdf", "order")
pr("OR", "Portland General Electric", "Portland General Electric", "Electric", "UE 416", "2023-10-30", 208.2, 174.6, 9.8, 9.5, None, 50.0, "Settled",
   "General rates only (+7.3%); higher power costs were added separately.", "OR PUC Order No. 23-386", "https://apps.puc.state.or.us/orders/2023ords/23-386.pdf", "order")
_u = "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=3215&year=2022&docketNumber=220066"
pr("WA", "Puget Sound Energy", "Puget Holdings", "Electric", "UE-220066", "2022-12-22", 310.5, 223.0, 9.9, 9.4, 49.0, 49.0, "Settled",
   "First-year figures; second step of $38M in 2024.", "WA UTC Final Order 24/10", _u, "order")
D[-1].update(bill=7.75, bill_note="800 kWh residential bill, 2023 step, +8.7%")
pr("WA", "Puget Sound Energy", "Puget Holdings", "Gas", "UG-220067", "2022-12-22", 143.0, 70.6, 9.9, 9.4, 49.0, 49.0, "Settled",
   "First-year figures; second step of $18.8M in 2024.", "WA UTC Final Order 24/10", _u, "order")
D[-1].update(bill=4.87, bill_note="64-therm residential bill, 2023 step, +6.4%")
pr("NV", "Southwest Gas (Nevada)", "Southwest Gas Holdings", "Gas", "21-09001", "2022-03-22", 30.5, None, 9.9, 9.4, None, None, "Settled",
   "Settlement without a stated increase. The company's updated filing supported more than the original ask.", "PUCN 2023 Biennial Report", "https://puc.nv.gov/uploadedFiles/pucnvgov/Content/About/2023BiennialReport.pdf", "order")
pr("NH", "Public Service Co. of New Hampshire (Eversource)", "Eversource Energy", "Electric", "DE 24-070", "2025-07-25", 181.9, None, 10.8, 9.5, None, None, "Fully litigated",
   "Order No. 28,170; ROE ask later cut to 10.3%. Order set total revenue of $519M rather than a stated increase. Reheard and largely affirmed Dec 31, 2025.", "InDepthNH, Jul 28, 2025; NH Dept. of Energy appeal filing, Jan 30, 2026", "https://indepthnh.org/2025/07/28/distant-dome-your-electric-bill-is-about-to-increase-substantially/")
_u = "https://portal.ct.gov/-/media/pura/1---website-media/pura-2024-annual-report---complete.pdf"
pr("CT", "Connecticut Natural Gas", "Avangrid", "Gas", "23-11-02 (CNG)", "2024-11-18", 19.8, -24.6, 10.2, 9.15, None, None, "Fully litigated",
   "Rates cut instead of raised. Dollar changes from the Office of Consumer Counsel. Cut confirmed on review in Sep 2026.", "PURA 2024 Annual Report; CT OCC summary", _u, "order")
D[-1].update(bill=-8.18, bill_note="average residential heating customer")
pr("CT", "Southern Connecticut Gas", "Avangrid", "Gas", "23-11-02 (SCG)", "2024-11-18", 43.0, -10.7, 10.2, 9.15, None, None, "Fully litigated",
   "Rates cut instead of raised. Dollar changes from the Office of Consumer Counsel. Cut slightly reduced on review in Sep 2026.", "PURA 2024 Annual Report; CT OCC summary", _u, "order")
D[-1].update(bill=-3.25, bill_note="average residential heating customer")
_u = "https://ripuc.ri.gov/sites/g/files/xkgbur841/files/2026-11/RI%20Energy%2025-45-GE%20Ord25873%20Final%2011-20-26%20v2%20w-seal.pdf"
pr("RI", "Rhode Island Energy", "PPL Corp.", "Electric", "25-45-GE", "2026-08-21", 77.351, 44.265, 10.75, 9.275, 57.0, 52.0, "Fully litigated",
   "Commission kept the existing 9.275% ROE and refused a second-year increase. Date is the open-meeting vote; written order Nov 20, 2026.", "RI PUC Order No. 25873; minutes of Aug 21, 2026", _u, "order")
pr("RI", "Rhode Island Energy (gas)", "PPL Corp.", "Gas", "25-45-GE (gas)", "2026-08-21", 130.288, 93.693, 10.75, 9.275, 57.0, 52.0, "Fully litigated",
   "Same order as electric; second-year increase refused.", "RI PUC Order No. 25873; minutes of Aug 21, 2026", _u, "order")
pr("VT", "Green Mountain Power", "Energir", "Electric", "22-0175-TF", "2022-08-31", None, 14.223, None, 8.57, None, 50.0, "Not stated",
   "+2.18% against +2.34% asked, set with a new multi-year plan the state's Department of Public Service supported.", "VT PUC order, Aug 31, 2022 (company copy)", "https://gmpsnapshot.greenmountainpower.com/wp-content/uploads/2025/10/2022-08-31-PUC-Order-Approving-FY23-Base-Rates.pdf", "order")
pr("VT", "Green Mountain Power", "Energir", "Electric", "25-1069-TF", "2025-08-29", None, None, None, 9.94, None, None, "Not stated",
   "Annual step under the multi-year plan: +7.35% asked and approved. ROE set by the plan's formula (9.97% the year before).", "VT PUC order, Aug 29, 2025 (company copy)", "https://gmpsnapshot.greenmountainpower.com/wp-content/uploads/2025/10/2025-08-29-PUC-Order-Approving-FY26-Base-Rates.pdf", "order")
pr("WV", "Appalachian Power / Wheeling Power", "American Electric Power", "Electric", "24-0854-E-42T", "2026-02-20", 250.5, 91.0, None, 9.75, None, None, "Fully litigated",
   "Figures after reconsideration. The first order (Aug 28, 2025) allowed $76.1M and a 9.25% ROE. Overall return 7.07%.", "WV PSC order of Apr 16, 2026, reciting the case history (WVPB copy)", "https://wvpublic.org/wp-content/uploads/2026/04/Appy-cases.pdf", "order")
pr("ND", "Otter Tail Power (North Dakota)", "Otter Tail Corp.", "Electric", "PU-23-342", "2024-12-30", 17.358, 13.1, 10.6, 10.1, None, 53.5, "Settled",
   "Ask rose to $21.5M during the case. Earnings above a 10.2% ROE are shared, 70% to customers.", "ND PSC order, Dec 30, 2024", "https://www.psc.nd.gov/webdocs/case/23-0342/140-010.pdf", "order")
pr("ND", "Montana-Dakota Utilities (North Dakota)", "MDU Resources", "Electric", "PU-22-194", "2023-06-06", 25.366, 15.276, 10.5, 9.75, None, 50.81, "Settled",
   "+7.4% against +12.3% asked.", "ND PSC order, Jun 6, 2023", "https://www.psc.nd.gov/webdocs/case/22-0194/151-030.pdf", "order")
pr("ND", "Montana-Dakota Utilities (North Dakota gas)", "MDU Resources", "Gas", "PU-23-341", "2024-11-07", 11.64, 9.444, 10.5, 9.9, None, 50.185, "Settled",
   "+6.05% against +7.45% asked.", "ND PSC order, Nov 7, 2024", "https://www.psc.nd.gov/webdocs/case/23-0341/067-010.pdf", "order")
pr("ND", "Northern States Power-Minnesota (North Dakota)", "Xcel Energy", "Electric", "PU-24-376", "2026-02-05", 44.56, 23.86, 10.3, 9.8, None, 52.5, "Settled",
   "Earnings above a 10.1% ROE are shared, 70% to customers. Customers get a refund because interim rates were higher.", "ND PSC Order on Settlement, Feb 5, 2026", "https://www.psc.nd.gov/webdocs/case/24-0376/106-010.pdf", "order")
D[-1].update(bill=11.94, bill_note="750 kWh residential bill")
rel("SD", "Northern States Power-Minnesota (South Dakota)", "Xcel Energy", "Electric", "EL22-017", "2023-06-06", 44.1, 14.4, 10.75, None, None, None, "Settled",
   "Settlement ROE is confidential; overall return 6.82%. Granted includes 2023 infrastructure rider projects.", "SD PUC news release, Jun 6, 2023; staff memo", "https://puc.sd.gov/News/2023/06062023.aspx")
D[-1].update(bill=4.67, bill_note="750 kWh residential bill")
rel("SD", "Northern States Power-Minnesota (South Dakota)", "Xcel Energy", "Electric", "EL25-024", "2026-05-08", 43.6, 25.6, 10.3, None, 53.21, 53.94, "Settled",
   "ROE not disclosed; overall return 7.01%. Rider amounts moved into base rates are excluded.", "SD PUC news release, May 8, 2026; staff memo", "https://puc.sd.gov/News/2026/05082026.aspx")
D[-1].update(bill=13.48, bill_note="750 kWh residential bill")
rel("SD", "NorthWestern Energy (South Dakota)", "NorthWestern Energy Group", "Electric", "EL23-016", "2024-01-09", 30.9, 21.52, 10.7, None, 50.5, None, "Settled",
   "Settlement ROE not disclosed; overall return 6.81%.", "SD PUC news release, Jan 9, 2024; staff memo", "https://puc.sd.gov/News/2024/01092024.aspx")
D[-1].update(bill=13.67, bill_note="750 kWh residential bill")
rel("SD", "MidAmerican Energy (South Dakota gas)", "Berkshire Hathaway Energy", "Gas", "NG22-005", "2023-03-28", 7.037, 5.947, None, None, None, None, "Settled",
   "+20.1% on base rates, about +5.4% on the total bill. ROE not stated.", "SD PUC news release, Mar 29, 2023", "https://puc.sd.gov/News/2023/03292023.aspx")
pr("SD", "Black Hills Power (South Dakota)", "Black Hills Corp.", "Electric", "n/s (SD PUC, approved Nov 2026)", "2026-11-04", None, 27.3, None, None, None, None, "Settled",
   "New rates from December 2026. A separate surcharge for the Lange II gas plant is still under review.", "Dakota News Now, Nov 7, 2026", "https://www.dakotanewsnow.com/2026/11/07/south-dakota-regulators-approve-273-million-electric-rate-increase-black-hills-energy/")
D[-1].update(bill=16.34, bill_note="650 kWh residential bill")
_u = "https://iuc.iowa.gov/news/2024-09-17/order-approves-settlement-agreement"
rel("IA", "Interstate Power and Light", "Alliant Energy", "Electric", "RPU-2023-0002", "2024-09-17", 284.0, 185.0, 10.0, 9.65, None, None, "Settled",
   "Partial, non-unanimous settlement approved. The order also opened a review of management efficiency.", "Iowa Utilities Commission news release, Sep 17, 2024", _u)
rel("IA", "Interstate Power and Light (gas)", "Alliant Energy", "Gas", "RPU-2023-0002 (gas)", "2024-09-17", 14.0, 10.0, 10.0, 9.65, None, None, "Settled",
   "Same order as electric. In Aug 2026 the Commission cut gas rates by more than $2.5M after a review of actual results.", "Iowa Utilities Commission news release, Sep 17, 2024", _u)
_u = "https://rga.lis.virginia.gov/Published/2025/RD716/PDF"
pr("VA", "Appalachian Power", "American Electric Power", "Electric", "PUR-2024-00024", "2024-11-20", 95.1, 9.768, 10.8, 9.75, None, None, "Fully litigated",
   "2024 biennial review; annual increase for 2025-26.", "Virginia SCC report to the General Assembly, 2025 (RD716)", _u, "order")
pr("VA", "Kentucky Utilities (Old Dominion Power, Virginia)", "PPL Corp.", "Electric", "PUR-2024-00052", "2025-01-25", 9.4, 8.3, 10.5, None, None, None, "Settled",
   "Stipulated increase, later adjusted slightly down. No single ROE for rates: 9.95% for earnings tests, 9.50%-10.50% range for later reviews.", "Virginia SCC report to the General Assembly, 2025 (RD716)", _u, "order")
pr("VA", "Columbia Gas of Virginia", "NiSource", "Gas", "PUR-2024-00030", "2025-05-15", 52.56, 40.7, 10.85, 9.75, None, None, "Not stated",
   "Ask and requested ROE match the SCC's hearing order; result from press until the final order is read.", "Cardinal News, May 19, 2025", "https://cardinalnews.org/2025/05/19/state-regulators-approve-columbia-gas-increase/")
# Batch 2, collected Dec 22, 2026. Paste into data/decisions_raw.py above the "new rows go above this line" marker.
pr("MA", "NSTAR Electric (Eversource)", "Eversource Energy", "Electric", "D.P.U. 22-22", "2022-11-30", 89.4, 64.26, None, None, None, None, "Fully litigated",
   "Includes a performance-based ratemaking plan. ROE not stated in the report.", "MA DPU 2022 Annual Report", "https://www.mass.gov/doc/dpu-annual-report-2022/download", "order")
_u = "https://www.mass.gov/doc/dpu-23-8023-81-rate-case-order-summary/download"
pr("MA", "Fitchburg Gas and Electric (Unitil)", "Unitil", "Electric", "D.P.U. 23-80", "2024-06-28", None, None, 10.5, 9.4, None, None, "Fully litigated",
   "Department cut the claimed revenue shortfall by about 43%; dollar amounts not in the summary.", "MA DPU order summary, D.P.U. 23-80/23-81", _u, "order")
D[-1].update(bill=15.01, bill_note="600 kWh residential bill, +5.8% (company figure)")
pr("MA", "Fitchburg Gas and Electric (Unitil gas)", "Unitil", "Gas", "D.P.U. 23-81", "2024-06-28", None, None, 10.75, 9.4, None, None, "Fully litigated",
   "Department cut the claimed revenue shortfall by about 16%; dollar amounts not in the summary.", "MA DPU order summary, D.P.U. 23-80/23-81", _u, "order")
D[-1].update(bill=34.41, bill_note="70-therm residential bill (company figure)")
_u = "https://www.maine.gov/meopa/sites/maine.gov.meopa/files/inline-files/OPA Annual Report_2022-2023_0.pdf"
pr("ME", "Central Maine Power", "Avangrid", "Electric", "2022-00152", "2023-06-06", 98.8, 67.0, None, None, None, None, "Settled",
   "Both figures are totals over the plan: asked in three yearly steps, granted in four equal steps of about $16.75M from Jul 2023 to Jan 2025. ROE not stated.", "Maine Office of the Public Advocate Annual Report 2022-23", _u)
D[-1].update(bill=1.25, bill_note="average residential customer, each of four steps, about $5 in total")
pr("ME", "Summit Natural Gas of Maine", "Summit Utilities", "Gas", "2022-00025", "2023-06-15", 16.2, 5.8, None, None, None, None, "Settled",
   "Seven-year plan asked, three-year plan approved: +12%, +9% and +9%. Figures are plan totals and approximate.", "Maine Office of the Public Advocate Annual Report 2022-23", _u)
_u = "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=1433&year=2022&docketNumber=220053"
pr("WA", "Avista Utilities", "Avista Corp.", "Electric", "UE-220053", "2022-12-12", 52.9, 38.0, None, None, None, None, "Settled",
   "First-year figures; $12.5M more in Dec 2023. Settlement sets a 7.03% overall return and no explicit ROE. Tax credits offset part.", "WA UTC Final Order 10/04", _u, "order")
D[-1].update(bill=4.47, bill_note="932 kWh residential bill, first year, after tax credits")
pr("WA", "Avista Utilities", "Avista Corp.", "Gas", "UG-220054", "2022-12-12", 10.9, 7.5, None, None, None, None, "Settled",
   "First-year figures; $1.5M more in Dec 2023. No explicit ROE. Tax credits offset most of it at first.", "WA UTC Final Order 10/04", _u, "order")
D[-1].update(bill=0.20, bill_note="67-therm residential bill, first year, after tax credits")
_u = "https://archive.legmt.gov/content/Committees/Administration/Consumer%20Counsel/Reports/2026-02-04-Status-of-Cases.pdf"
pr("MT", "NorthWestern Energy", "NorthWestern Energy Group", "Electric", "2024.05.053", "2025-12-24", 156.5, 105.5, None, 9.65, None, 47.84, "Partly settled",
   "Final Order 7968t. Base-rate figures; lower supply costs offset most of the increase. Part of the Yellowstone County gas plant's cost was disallowed. Dollar and equity figures from the company.", "Montana Consumer Counsel status report, Feb 2026; NorthWestern 2025 results", _u)
pr("MT", "NorthWestern Energy (gas)", "NorthWestern Energy Group", "Gas", "2024.05.053 (gas)", "2025-12-24", 28.9, 18.1, None, 9.6, None, 47.84, "Settled",
   "Final Order 7968t approved the gas settlement.", "Montana Consumer Counsel status report, Feb 2026; NorthWestern 2025 results", _u)
pr("MT", "Montana-Dakota Utilities (Montana gas)", "MDU Resources", "Gas", "2024.05.061", "2025-10-09", None, 7.3, None, 9.6, None, None, "Settled",
   "Final Order 7972f; refunds settled on reconsideration in Nov 2025.", "Montana Consumer Counsel status report, Feb 2026", _u)
rel("DC", "Potomac Electric Power (Pepco DC)", "Exelon", "Electric", "FC 1156", "2021-06-08", 147.0, 108.6, None, None, None, None, "Fully litigated",
   "Total over three years under DC's first multiyear plan. ROE not stated in the release.", "DC PSC case page", "https://dcpsc.org/Newsroom/HotTopics/Rate-Case-Applications/FC1156.aspx")
D[-1].update(bill=5.25, bill_note="average residential customer, total of three yearly steps")
rel("CO", "Black Hills Colorado Electric", "Black Hills Corp.", "Electric", "24AL-0275E", "2025-03-12", 37.0, 17.0, None, None, None, None, "Fully litigated",
   "Ask reduced to $25M in rebuttal. ROE not stated in the release.", "CO PUC news release, Mar 2025", "https://puc.colorado.gov/press-release/colorado-public-utilities-commission-announces-new-black-hills-electric-rates")
D[-1].update(bill=7.40, bill_note="typical residential bill, upper end of a $3.50-$7.40 range")
pr("NM", "Southwestern Public Service (New Mexico)", "Xcel Energy", "Electric", "22-00286-UT", "2023-10-19", 77.637, 33.0, None, None, None, None, "Settled",
   "Contested settlement adopted in full. ROE not stated in the order.", "NM PRC final order, Oct 19, 2023 (Sierra Club copy)", "https://www.sierraclub.org/sites/default/files/2023-10/22-00286-UT-2023-10-19-Order%20Adopting%20Certification%20of%20Stipulation%20in%20its%20Entirety.pdf", "order")
pr("NM", "Public Service Co. of New Mexico (PNM)", "TXNM Energy", "Electric", "22-00270-UT", "2024-01-03", 63.8, 15.3, None, 9.26, None, 50.0, "Fully litigated",
   "Ask confirmed by the commission's release; granted amount, ROE and equity ratio from the company. PNM also had to return $38.4M to customers.", "PNM news release, Jan 4, 2024", "https://stocktitan.net/news/PNM/nmprc-issues-decision-in-pnm-rate-ffcbksp53b55.html")
pr("TX", "AEP Texas", "American Electric Power", "Electric", "PUCT 49494", "2020-02-27", None, None, 10.5, 9.4, 45.0, 42.5, "Settled",
   "Date is the vote; order signed Apr 3, 2020. Overall return 6.45%.", "PUCT order, Docket 49494 (filed in Docket 51415)", "https://interchange.puc.texas.gov/Documents/51415_594_1129657.PDF", "order")
rel("KY", "Kentucky Power", "American Electric Power", "Electric", "2025-00257", "2026-02-28", 95.558, 55.046, 10.0, None, None, None, "Partly settled",
   "Commission cut a contested $77.4M settlement (9.8% ROE). Final allowed ROE not yet confirmed from the order text. Rehearing followed in 2026.", "KY PSC press release and order, Feb 28, 2026", "https://psc.ky.gov/agencies/psc/press/022026/0228_r01.pdf")
D[-1].update(bill=10.76, bill_note="1,208 kWh residential bill, first year, +5.87%")
pr("IL", "Ameren Illinois", "Ameren", "Electric", "24-0238", "2024-12-19", 334.0, 309.0, 9.27, 8.715, None, None, "Fully litigated",
   "Refiled multi-year grid and rate plan; totals through 2027.", "ICC final order, Dec 19, 2024 (CUB copy)", "https://www.citizensutilityboard.org/wp-content/uploads/2024/10/20241219-Ameren-Electric-Final-Order.pdf", "order")
rel("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "24-0181", "2024-12-19", None, 606.0, None, 8.905, None, None, "Fully litigated",
   "Refiled multi-year grid and rate plan; total over 2024-27, 11% below the ask. ROE unchanged from the Dec 2023 order.", "ICC news release, Dec 19, 2024", "https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/30763-122024-12.19.24-corrected-comed-grid-plan-2024-release-final.pdf.pdf")
_u = "https://dps.ny.gov/system/files/documents/2025/01/101_kedny-kedli-session-power-point-final.pdf"
rel("NY", "Brooklyn Union Gas (KEDNY, National Grid)", "National Grid", "Gas", "23-G-0225", "2024-08-15", 414.0, 256.9, 10.3, 9.35, None, None, "Settled",
   "Levelized first-year figure; $287.5M and $320.1M follow. Requested ROE is from the company's rebuttal.", "NY PSC session presentation and news release, Aug 15, 2024", _u)
rel("NY", "KeySpan Gas East (KEDLI, National Grid)", "National Grid", "Gas", "23-G-0226", "2024-08-15", 228.0, 147.1, 10.3, 9.35, None, None, "Settled",
   "Levelized first-year figure; $163.1M and $180.4M follow. Requested ROE is from the company's rebuttal.", "NY PSC session presentation and news release, Aug 15, 2024", _u)
rel("NY", "National Fuel Gas Distribution (New York)", "National Fuel Gas", "Gas", "23-G-0627", "2024-12-19", 88.8, 37.1, None, None, None, None, "Not stated",
   "Levelized first-year figure; $35.7M and $36.5M follow. ROE not stated in the release.", "NY PSC news release, Dec 19, 2024", "https://dps.ny.gov/news/psc-cuts-nfg-utility-rate-increase-request")
D[-1].update(bill=6.57, bill_note="average residential heating customer, first year, +8%")
pr("NJ", "New Jersey Natural Gas", "New Jersey Resources", "Gas", "GR24010071", "2024-11-21", 222.6, 157.0, 10.42, 9.6, None, 54.0, "Settled",
   "Both figures exclude sales tax. Overall return 7.08%.", "NJ BPU order (Item 2B, Nov 21, 2024 agenda)", "https://www.nj.gov/bpu/pdf/boardorders/2024/20241121/2B ORDER NJNG Base Rate Case.pdf", "order")
D[-1].update(bill=23.94, bill_note="100-therm residential bill, +15.8%")
pr("NJ", "Elizabethtown Gas", "South Jersey Industries", "Gas", "GR24020158", "2024-11-21", 75.6, 38.0, 10.75, 9.6, None, 55.0, "Settled",
   "New rates from Dec 1, 2024. Overall return 7.58%.", "NJ BPU order (Item 2C, Nov 21, 2024 agenda)", "https://nj.gov/bpu/pdf/boardorders/2024/20241121/2C ORDER ETG Base Rate Case.pdf", "order")
D[-1].update(bill=9.43, bill_note="100-therm residential bill, +6.5%")
pr("NJ", "Jersey Central Power & Light", "FirstEnergy", "Electric", "ER23030144", "2024-02-14", None, None, None, 9.6, None, 51.9, "Settled",
   "ROE and equity ratio as recited in a later Board order; dollar amounts not stated there.", "NJ BPU order, Apr 23, 2025 (EnergizeNJ), citing the rate case", "https://nj.gov/bpu/pdf/boardorders/2025/20250423/2A ORDER JCP&L EnergizeNJ.pdf", "order")
rel("AZ", "Southwest Gas (Arizona)", "Southwest Gas Holdings", "Gas", "G-01551A-23-0341", "2025-03-27", 126.0, 80.0, None, None, None, None, "Not stated",
   "Ask lowered to about $96M during the case. ROE not stated in the release.", "ACC news release, Mar 28, 2025", "https://www.azcc.gov/news/home/2025/03/28/acc-approves-southwest-gas-corporation-reduced-rate-increase-along-with-a-monthly-bill-credit")
D[-1].update(bill=3.60, bill_note="average single-family home, +7.5%")
pr("AZ", "Tucson Electric Power", "Fortis", "Electric", "n/s (ACC, approved Nov 17, 2026)", "2026-11-17", None, None, None, None, None, None, "Not stated",
   "+10% approved against +14% asked; annual formula rates also approved. Dollar amounts and ROE to be added from the decision.", "Sierra Club, Nov 18, 2026", "https://www.sierraclub.org/press-releases/2026/11/acc-approves-gas-plants-rate-hike-and-allows-annual-rate-increase")
pr("OK", "Public Service Co. of Oklahoma", "American Electric Power", "Electric", "n/s (OCC, approved Jan 15, 2025)", "2025-01-15", 217.6, 119.5, None, 9.5, None, 51.12, "Not stated",
   "Made permanent an interim increase in effect since Oct 23, 2024.", "Southwest Ledger, Jan 2025", "https://www.southwestledger.news/node/20058")
D[-1].update(bill=12.0, bill_note="1,100 kWh residential bill, approximate")
pr("NV", "Nevada Power (NV Energy)", "Berkshire Hathaway Energy", "Electric", "25-02016", "2025-09-16", 224.0, None, None, None, None, None, "Fully litigated",
   "Regulators cut more than a third of the ask; exact amount not stated. Also approved a daily demand charge from Apr 2026.", "The Nevada Independent, Sept 2025", "https://thenevadaindependent.com/es/article/nv-energys-bill-pricing-switch-greenlink-construction-costs-okd-by-regulators")
pr("HI", "Hawaii Gas", "Hawaii Gas", "Gas", "2024-0158", "2025-10-14", 24.346, 23.223, None, None, None, None, "Not stated",
   "Interim rates from Jul 2025 adopted as final (Decision and Order No. 42016); +17.25% against +17.67% asked.", "HI PUC Annual Report, fiscal 2025", "https://puc.hawaii.gov/wp-content/uploads/2026/01/PUC-Annual-Report-Fiscal-Year-2025.pdf", "order")
pr("OH", "Ohio Edison / Cleveland Electric Illuminating / Toledo Edison", "FirstEnergy", "Electric", "24-0468-EL-AIR", "2025-11-19", None, 34.0, None, 9.63, None, 51.2, "Fully litigated",
   "Net increase for the three FirstEnergy Ohio utilities together; previous ROE was 10.5%.", "FirstEnergy summary of the PUCO order, Nov 19, 2025", "https://s27.q4cdn.com/655807321/files/doc_downloads/2025/11/OH-Base-Rate-Case_11-19-25_Final.pdf")
# Batch 3, collected Dec 22, 2026. Paste into data/decisions_raw.py above the "new rows go above this line" marker.
_u = "https://www.einpresswire.com/article/963287072/utc-approves-avista-electric-and-natural-gas-rates-for-two-years"
rel("WA", "Avista Utilities", "Avista Corp.", "Electric", "UE-260007", "2026-12-15", 111.0, 84.8, 10.2, 9.55, 48.5, None, "Fully litigated",
    "Commission approved two years (a further $35.1M in 2028) and rejected years three and four of Avista's four-year plan. ROE cut from 9.8%. Dollar amounts are from Avista's own release.", "Washington UTC release, Dec 17, 2026", _u)
D[-1].update(bill=14.58, bill_note="925 kWh/month home, from Jan 2027; +$5.43 more in 2028")
rel("WA", "Avista Utilities", "Avista Corp.", "Gas", "UG-260008", "2026-12-15", 12.4, 6.3, 10.2, 9.55, 48.5, None, "Fully litigated",
    "Two-year plan, with a further $7.3M in 2028; ROE cut from 9.8%. Dollar amounts are from Avista's own release.", "Washington UTC release, Dec 17, 2026", _u)
D[-1].update(bill=2.18, bill_note="61 therms/month home, from Jan 2027; +$2.61 more in 2028")
pr("MA", "Boston Gas (National Grid)", "National Grid", "Gas", "D.P.U. 26-50", "2026-11-30", 144.0, 28.0, 10.25, 9.2, None, None, "Fully litigated",
   "Covers the former Boston Gas and Colonial Gas areas. Net figures; the gross request was $342M including costs already collected elsewhere. The approved net figure is from National Grid's announcement. The department refused a new multi-year performance plan.",
   "MA DPU final order, D.P.U. 26-50", "https://www.mass.gov/doc/dpu-26-50-final-order-113026/download", "order")
pr("NJ", "South Jersey Gas", "South Jersey Industries", "Gas", "GR25110627", "2026-09-23", 74.71, 35.0, 10.0, 9.5, None, 53.5, "Settled",
   "Request was later updated to $71.7M. The company agreed to propose 52% equity in its next case. Approved figure includes taxes.",
   "NJ BPU order, Sep 23, 2026 agenda", "https://www.nj.gov/bpu/pdf/boardorders/2026/20260923/2N%20ORDER%20SJG%2025%20BRC.pdf", "order")
D[-1].update(bill=6.86, bill_note="100-therm residential heating bill, +3.4%")
pr("TX", "Texas Gas Service", "ONE Gas", "Gas", "OS-25-00028202", "2026-02-05", 41.1, 14.426, 10.4, 9.8, None, 59.92, "Partly settled",
   "Railroad Commission order. Revenue and ROE were settled; merging the three service areas into one was decided separately.",
   "Railroad Commission of Texas final order (posted by ONE Gas)", "https://s23.q4cdn.com/945657003/files/doc_downloads/2026/02/TGS-Consolidation-Rate-Case-Feb-2026.pdf", "order")
pr("TX", "El Paso Electric (Texas)", "Infrastructure Investments Fund", "Electric", "PUCT 57568", "2026-02-20", 93.0, None, 10.7, 9.4, 56.4, None, "Fully litigated",
   "Commission raised the ROE slightly from 9.35%. The approved dollar total was not published on the day.",
   "City of El Paso news release, Feb 20, 2026", "https://www.elpasotexas.gov/assets/Press-Releases/2026.02.20-NEWS-RELEASE_City-of-El-Paso-Secures-Key-Savings-for-Customers-in-El-Paso-Electric-Rate-Case.pdf")
pr("TX", "El Paso Electric (Texas)", "Infrastructure Investments Fund", "Electric", "PUCT 52195", "2022-09-15", 41.8, 5.149, 10.3, 9.35, 51.0, 51.0, "Settled",
   "Unopposed settlement. Net increase in base revenue, back-dated to November 2021.",
   "PUCT final order, Docket 52195", "https://interchange.puc.texas.gov/Documents/52195_620_1238994.PDF", "order")

# Batch 4, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
pr("KY", "Louisville Gas and Electric (gas)", "PPL", "Gas", "2025-00114 (gas)", "2026-02-16", 59.5, 46.0, 10.95, 9.775, None, None, "Partly settled",
   "The commission changed a settlement that would have allowed 9.90% and $44.8M. Capital-cost riders get 9.675%. Rates run from Jan 1, 2026.",
   "Kentucky PSC order, Feb 16, 2026", "https://psc.ky.gov/pscscf/2025%20Cases/2025-00114/20260216_PSC_ORDER.pdf", "order")
_k = ("LG&E and KU 8-K, Feb 17, 2026, filed with the Kentucky PSC", "https://psc.ky.gov/pscecf/2010-00205/mike.hornung@lge-ku.com/02202026031830/Closed/02-LGE_8-K_2026-02-17.pdf")
D[-1].update(filed="2025-05-30", fsrc=dict(appr_rev=_k, appr_roe=_k))

# Batch 5, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
_ed = ("Consolidated Edison 10-K rate plan table, 2024", "https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm")
_exl = ("Exelon presentation, May 6, 2026", "https://www.sec.gov/Archives/edgar/data/8192/000110935726000061/exc-20260506ex992.htm")
pr("NJ", "Atlantic City Electric", "Exelon", "Electric", "ER24110854", "2025-11-21", 120.0, 54.0, 10.7, 9.6, None, 50.24, "Settled",
   "Before sales tax. A further $11.1M already collected through a separate charge also moves into base rates; the request figure includes it.",
   "NJ BPU order, Nov 21, 2025", "https://nj.gov/bpu/pdf/boardorders/2025/20251121/2F%20ORDER%20ACE%20BRC.pdf", "order")
D[-1].update(filed="2024-11-21", appr_rb=2284.688, appr_ror=6.80, appr_cod=3.97, bill=6.77, bill_note="649 kWh/month home, +3.55%")
pr("NJ", "Rockland Electric", "Consolidated Edison", "Electric", "ER25060374", "2026-06-30", 31.82, 15.25, 10.3, 9.6, None, 48.51, "Settled",
   "Before sales tax. The company first asked for $18.7M and raised it twice as the test year filled in; the later figure is shown.",
   "NJ BPU order, Jun 30, 2026", "https://nj.gov/bpu/pdf/boardorders/2026/20260630/2D%20ORDER%20RECO%20Base%20Rate%20Case.pdf", "order")
D[-1].update(filed="2025-06-30", appr_rb=330.314, appr_ror=7.14, appr_cod=4.82, bill=14.03, bill_note="925 kWh/month home, +5.7%")
pr("NE", "Black Hills Energy (Nebraska gas)", "Black Hills Corp.", "Gas", "NG-124", "2025-12-09", 34.9, 23.908, 10.5, 9.85, None, 50.52, "Settled",
   "The commission approved a settlement with the state's Public Advocate.",
   "Nebraska PSC order, Dec 9, 2025", "https://psc.nebraska.gov/sites/default/files/doc/2025-12-09%20NG-124%20Order%20Approving%20Settlement%20Agreements.pdf", "order")
D[-1].update(filed="2025-05-01", req_ror=7.63, appr_ror=7.29, appr_cod=4.67, bill=2.85, bill_note="average residential customer, per month")
pr("CO", "Public Service Co. of Colorado", "Xcel Energy", "Electric", "n/s (PSCo 2022 electric case)", "2023-08-16", 262.0, 95.0, 10.25, 9.3, 55.7, 55.69, "Settled",
   "Net of costs moved from separate charges. Date is the commission's oral approval; the written decision came later. The ask was trimmed in rebuttal.",
   "Xcel Energy 8-K, Aug 16, 2023", "https://www.sec.gov/Archives/edgar/data/72903/000007290323000118/xel-20230816.htm")
D[-1].update(filed="2022-11", req_rb=11300, rb_basis="2023 average, rounded")
pr("NY", "Orange and Rockland Utilities (electric)", "Consolidated Edison", "Electric", "24-E-0060", "2025-03-20", None, -13.1, None, 9.75, None, 48.0, "Settled",
   "First-year change, followed by $24.8M and $44.1M; customers see it smoothed to no rise in 2025 and about $17.7M in each of 2026 and 2027.",
   "O&R release on the approval, Mar 20, 2025", "https://www.oru.com/en/about-us/media-center/news/2025/03-20/new-orange-rockland-utilities-electric-and-gas-delivery-rates-approved-by-nyspsc")
D[-1].update(appr_rb=1293, rb_basis="average, first year of three", appr_ror=7.25, appr_cod=4.95, fsrc={k: _ed for k in ("appr_rev", "appr_roe", "appr_eq", "appr_rb", "appr_ror", "appr_cod")})
pr("NY", "Orange and Rockland Utilities (gas)", "Consolidated Edison", "Gas", "24-G-0061", "2025-03-20", None, 10.4, 10.25, 9.75, None, 48.0, "Settled",
   "Smoothed to $10.4M in each of three years.",
   "NY DPS gas rate case summary", "https://dps.ny.gov/system/files/documents/2025/03/or-gas-rate-case-web-post-gas-rate-case-order-3-20-25.pdf", "order")
D[-1].update(filed="2024-01-26", appr_rb=720, rb_basis="average, first year of three", appr_ror=7.25, appr_cod=4.95, fsrc={k: _ed for k in ("appr_eq", "appr_rb", "appr_ror", "appr_cod")})
_o22 = ("O&R release on the approval, Apr 14, 2022", "https://www.oru.com/en/about-us/media-center/news/2022/04-14/nyspsc-approves-new-oru-electric-gas-delivery-rates")
for _s, _d, _a, _l, _rb, _n in (("Electric", "21-E-0074", 4.9, "11.7", 1021, "then $16.2M and $23.1M"), ("Gas", "21-G-0073", 0.7, "4.4", 566, "then $7.4M and $9.9M")):
    pr("NY", "Orange and Rockland Utilities (%s)" % _s.lower(), "Consolidated Edison", _s, _d, "2022-04-14", None, _a, None, 9.2, None, 48.0, "Settled",
       "First-year change, %s; may be smoothed to $%sM a year." % (_n, _l), *_o22)
    D[-1].update(filed="2021-01-29", appr_rb=_rb, rb_basis="average, first year of three", appr_ror=6.77, appr_cod=4.58, fsrc={k: _ed for k in ("appr_rev", "appr_roe", "appr_eq", "appr_rb", "appr_ror", "appr_cod")})
pr("TX", "Southwestern Electric Power (Texas)", "American Electric Power", "Electric", "PUCT 51415", "2022-01-14", 105.0, 39.0, 10.35, 9.25, 49.37, None, "Fully litigated",
   "The ask was later lowered to $100M. The company's own customer fact sheet puts the approved rise at $41.6M. Rates were back-dated to March 2021.",
   "AEP 10-K, 2025", "https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm")
_sf = ("SWEPCO fact sheet, Feb 2022", "https://www.swepco.com/lib/docs/ratesandtariffs/texas/SWEPCOTexasRates-factsheet-2-28-2022.pdf")
_st = ("PUCT staff proposed findings, Docket 51415", "https://interchange.puc.texas.gov/Documents/51415_637_1137313.PDF")
D[-1].update(filed="2020-10-13", req_ror=7.22, req_cod=4.18, bill=8.31, bill_note="1,000 kWh/month home, +8.48%", fsrc=dict(filed=_sf, bill=_sf, req_eq=_st, req_ror=_st, req_cod=_st))
pr("PA", "Philadelphia Gas Works", "City of Philadelphia", "Gas", "R-2025-3053112", "2025-10-09", 105.0, 62.0, None, None, None, None, "Settled",
   "City-owned, so no ROE is set. The monthly customer charge rises $1 to $17.25.",
   "PA PUC press release, Oct 9, 2025", "https://www.puc.pa.gov/press-release/2025/puc-approves-rate-case-settlement-with-philadelphia-gas-works-10092025", "release")
D[-1].update(bill=6.10, bill_note="61 Mcf/year home, about +6.6%")
pr("PA", "Philadelphia Gas Works", "City of Philadelphia", "Gas", "R-2023-3037933", "2023-11-09", 85.0, 26.201, None, None, None, None, "Not stated",
   "City-owned, so no ROE is set. The commission granted roughly 70% less than asked.",
   "PA PUC press release, Nov 9, 2023", "https://www.puc.pa.gov/press-release/2023/puc-approves-substantially-lower-rate-increase-than-requested-by-philadelphia-gas-works", "release")
D[-1].update(filed="2023-02-27")
pr("VA", "Virginia Natural Gas", "Southern Company Gas", "Gas", "n/s (2024 filing)", "2025-12-17", 63.0, 40.0, None, 9.85, None, 49.35, "Settled",
   "Includes costs of the pipe replacement program. Customers get refunds for the higher interim rates charged since January 2025.",
   "Southern Company 10-K, 2025", "https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm")
D[-1].update(filed="2024-08")
pr("CO", "Public Service Co. of Colorado", "Xcel Energy", "Gas", "24AL-0049G", "2024-10-25", 171.0, 130.76, None, None, None, None, "Fully litigated",
   "Date is when the commission finished deliberating; rates started on Nov 5, 2024.",
   "Colorado PUC press release", "https://puc.colorado.gov/press-release/colorado-public-utilities-commission-concludes-deliberations-on-xcel-energys-gas-rate", "release")
D[-1].update(filed="2024-01", bill=4.57, bill_note="residential, per month", fsrc=dict(filed=("PSCo 10-K, 2024", "https://s202.q4cdn.com/586283047/files/doc_downloads/2025/03/PSCo-12-31-24-10-K-As-Filed-2-27-25.pdf")))

# Batch 6, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
_S = "https://www.sec.gov/Archives/edgar/data/"
_k19 = ("Exelon 10-K rate case table, 2019", _S + "8192/000110935720000053/R10.htm")
_k18 = ("Exelon 10-K rate case table, 2018", _S + "8192/000162828019001107/R11.htm")
_k20 = ("Exelon 10-K rate case table, 2020", "https://sec.gov/Archives/edgar/data/79732/000110935721000022/R35.htm")
_n17 = ("Exelon presentation, Nov 2, 2017", _S + "1168165/000162828017010601/exc20171102992.htm")
_f18 = ("Exelon presentation, Feb 7, 2018", _S + "8192/000162828018001163/exc20180207992.htm")
_n18 = ("Exelon presentation, Nov 1, 2018", _S + "78100/000162828018013229/exc20181101992.htm")
_f19 = ("Exelon presentation, Feb 8, 2019", _S + "8192/000162828019001096/exc20190208992.htm")
_m19 = ("Exelon presentation, May 2, 2019", _S + "8192/000162828019005619/exc20190502992.htm")
_f20 = ("Exelon presentation, Feb 11, 2020", _S + "1109357/000110935720000050/exc20200211992.htm")
_m20 = ("Exelon presentation, May 8, 2020", _S + "1109357/000110935720000106/exc20200508992.htm")
_a20 = ("Exelon presentation, Aug 4, 2020", _S + "1109357/000110935720000161/exc20200804992.htm")
def _u(req=None, app=None, **kw):
    """Set the extra fields on the last row; req/app = source for the asked/allowed deck figures."""
    fs = kw.pop("fsrc", {})
    for k in ("req_roe", "req_eq", "req_rb", "req_ror"):
        if req and (kw.get(k) is not None or D[-1].get(k) is not None): fs.setdefault(k, req)
    for k in ("appr_eq", "appr_rb", "appr_ror"):
        if app and (kw.get(k) is not None or D[-1].get(k) is not None): fs.setdefault(k, app)
    D[-1].update(kw)
    if fs: D[-1]["fsrc"] = fs

# --- Exelon utilities, 2017-2022
pr("DC", "Potomac Electric Power (Pepco DC)", "Exelon", "Electric", "FC 1139", "2017-07-25", 77.5, 36.9, 10.6, 9.5, 49.14, 49.14, "Not stated", "", *_n17)
_u(filed="2016-06-30", req_rb=1700, appr_rb=1600, rb_basis="rounded", req_ror=8.00, appr_ror=7.46)
pr("NJ", "Atlantic City Electric", "Exelon", "Electric", "ER17030308", "2017-09-22", 72.6, 43.0, 10.1, 9.6, 50.14, 50.47, "Settled", "", *_n17)
_u(filed="2017-03-30", req_rb=1400, appr_rb=1300, rb_basis="rounded", req_ror=7.83, appr_ror=7.60)
pr("MD", "Potomac Electric Power (Pepco)", "Exelon", "Electric", "Case 9443", "2017-10-20", 67.0, 32.4, 10.1, 9.5, 50.15, 50.15, "Not stated", "", *_n17)
_u(filed="2017-03-24", req_rb=1700, appr_rb=1600, rb_basis="rounded", req_ror=7.74, appr_ror=7.43)
_form = "Yearly formula rate update: the ROE follows a set formula tied to Treasury yields, so it is not argued case by case."
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "17-0196", "2017-12-06", 95.6, 95.6, None, 8.40, None, 45.89, "Not stated", _form, *_f18)
_u(filed="2017-04-13", appr_rb=9700, rb_basis="rounded", appr_ror=6.50)
pr("MD", "Delmarva Power & Light (MD)", "Exelon", "Electric", "Case 9455", "2018-02-09", 19.0, 13.0, 10.1, 9.5, 50.68, None, "Settled",
   "The settlement sets the 9.5% ROE only for construction financing and carrying costs.", *_k18)
_u(_f18, filed="2017-07-14", req_rb=741, req_ror=7.05)
pr("MD", "Potomac Electric Power (Pepco)", "Exelon", "Electric", "Case 9472", "2018-05-31", 3.0, -15.0, 10.1, 9.5, 50.28, None, "Not stated",
   "The ask was $10.7M in early 2018 and was later lowered; the final figure is shown.", *_k18)
_u(_f18, filed="2018-01-02", req_rb=1800, rb_basis="rounded, as of the February 2018 update", req_ror=7.74)
pr("DC", "Potomac Electric Power (Pepco DC)", "Exelon", "Electric", "FC 1150", "2018-08-09", 66.0, -24.0, 10.1, 9.525, 50.28, 50.44, "Settled",
   "The settlement did not state a rate base.", *_k18)
_u(_f18, _n18, filed="2017-12-19", req_rb=1900, rb_basis="rounded", req_ror=7.74, appr_ror=7.45)
pr("DE", "Delmarva Power & Light (Delaware)", "Exelon", "Electric", "17-0977", "2018-08-21", 12.0, -7.0, 10.1, 9.7, 50.52, 50.52, "Settled",
   "The request was first $31.2M and was later lowered to $12M. The settlement did not state a rate base.", *_k18)
_u(_f18, _n18, filed="2017-08-17", req_rb=805, rb_basis="as first requested", req_ror=6.98, appr_ror=6.78)
pr("DE", "Delmarva Power & Light (Delaware gas)", "Exelon", "Gas", "17-0978", "2018-11-08", 4.0, -4.0, 10.1, 9.7, 50.52, 50.52, "Settled",
   "The request was $11.0M in early 2018 and was later lowered to $4M. The settlement did not state a rate base.", *_k18)
_u(_f18, _f19, filed="2017-08-17", req_rb=345, rb_basis="as of the February 2018 update", req_ror=6.98, appr_ror=6.78)
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "18-0808", "2018-12-04", -23.0, -24.0, None, 8.69, None, 47.11, "Not stated", _form, *_k18)
_u(None, _f19, filed="2018-04-16", appr_rb=10675, appr_ror=6.52)
pr("PA", "PECO Energy", "Exelon", "Electric", "R-2018-3000164", "2018-12-20", 82.0, 25.0, None, None, None, None, "Settled",
   "Both figures are net of 2019 savings from the 2017 federal tax cut; before those, $153M was asked and $96M approved. The settlement stated no ROE, equity share or rate base.", *_k18)
_u(filed="2018-03-29")
pr("MD", "Baltimore Gas and Electric (gas)", "Exelon", "Gas", "Case 9484", "2019-01-04", 61.0, 43.0, 10.5, 9.8, 52.85, 52.85, "Not stated",
   "Excludes $21.7M already collected through a pipe replacement charge that moved into base rates.", *_k19)
_u(_n18, _f19, filed="2018-06-08", req_rb=1700, appr_rb=1600, rb_basis="rounded", req_ror=7.46, appr_ror=7.09)
pr("NJ", "Atlantic City Electric", "Exelon", "Electric", "ER18080925", "2019-03-13", 122.0, 70.0, 10.1, 9.6, 50.22, 49.94, "Settled", "", *_k19)
_u(_f19, _m19, filed="2018-08-21", req_rb=1600, appr_rb=1500, rb_basis="rounded", req_ror=7.35, appr_ror=7.08)
pr("MD", "Potomac Electric Power (Pepco)", "Exelon", "Electric", "Case 9602", "2019-08-12", 27.0, 10.0, 10.3, 9.6, 50.46, None, "Not stated", "", *_k19)
_u(_m19, filed="2019-01-15", req_rb=2000, rb_basis="rounded", req_ror=7.81)
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "19-0387", "2019-12-04", -6.0, -17.0, None, 8.91, None, 47.97, "Not stated", _form, *_k19)
_u(None, _f20, filed="2019-04-08", appr_rb=11355, appr_ror=6.51)
_bg = "The settlement states the ROE only for construction financing and certain carrying costs."
pr("MD", "Baltimore Gas and Electric (electric)", "Exelon", "Electric", "Case 9610", "2019-12-17", 74.0, 18.0, None, 9.7, None, None, "Settled", _bg, *_k19)
_u(None, _f20, filed="2019-05-24", appr_ror=6.94)
pr("MD", "Baltimore Gas and Electric (gas)", "Exelon", "Gas", "Case 9610 (gas)", "2019-12-17", 59.0, 45.0, None, 9.75, None, None, "Settled", _bg, *_k19)
_u(None, _f20, filed="2019-05-24", appr_ror=6.97)
pr("MD", "Delmarva Power & Light (MD)", "Exelon", "Electric", "Case 9630", "2020-07-14", 17.0, 12.0, 10.3, 9.6, 50.53, 50.53, "Not stated",
   "A law judge's proposed order, adopted by the commission.", *_k20)
_u(_m20, _a20, filed="2019-12-05", req_rb=852.6, appr_rb=844.6, req_ror=7.19, appr_ror=6.84)
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "20-0393", "2020-12-09", -11.0, -14.0, None, 8.38, 48.61, None, "Not stated", _form, *_k20)
_u(_a20, filed="2020-04-16", req_rb=12051, req_ror=6.28)
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "n/s (ComEd 2022 formula update)", "2022-11-17", 199.0, 199.0, None, 7.85, None, None, "Not stated", _form,
   "Exelon 10-K rate case table, 2023", "https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm")

# --- New York
_cr = ("NY PSC release, Jan 16, 2020", "https://cdn.shopify.com/s/files/1/0326/2837/files/PSC_Con_Ed_rate_2020_approval.pdf?716")
_cf = ("Con Edison summary of its January 2019 filing", "https://conedison.gcs-web.com/static-files/25556f87-c7a2-439f-8720-5c5752e6b608")
_ce = ("Consolidated Edison presentation, Q1 2020", _S + "23632/000104786220000104/ed-20200331ex992.htm")
for _nm, _sv, _d, _q, _a, _rq, _ra, _b, _bn, _nt in (
    ("electric", "Electric", "19-E-0065", 485.0, 113.3, 22203, 21660, 5.46, "600 kWh/month home, +4.2%", "First-year change, then $370.3M and $326.4M."),
    ("gas", "Gas", "19-G-0066", 210.0, 47.2, 7096, 7171, 11.37, "100 therms/month home, +7.5%", "First-year change as smoothed for bills, then $176.3M and $170.3M. Before smoothing: $84M, $122M and $167M.")):
    pr("NY", "Consolidated Edison (%s)" % _nm, "Consolidated Edison", _sv, _d, "2020-01-16", _q, _a, 9.75, 8.8, 50.0, 48.0, "Settled", _nt, *_cr, t="release")
    D[-1].update(filed="2019-01-31", req_rb=_rq, appr_rb=_ra, rb_basis="2020 average", bill=_b, bill_note=_bn,
                 fsrc=dict(req_roe=_cf, req_eq=_cf, req_rb=_cf, appr_roe=_ce, appr_eq=_ce, appr_rb=_ce))
_ag = ("Avangrid 10-K regulatory note, 2023", "https://sec.gov/Archives/edgar/data/1634997/000163499724000031/R15.htm")
_ud = ("Utility Dive report on the PSC decision, Oct 2023", "https://www.utilitydive.com/news/new-york-psc-approves-big-rate-increases-avangrid-utilities/696523/")
for _nm, _sv, _d, _q, _a, _nt in (
    ("New York State Electric & Gas (NYSEG)", "Electric", "22-E-0317", 274.0, 137.3, "then $160.7M and $200.6M"),
    ("New York State Electric & Gas (NYSEG gas)", "Gas", "n/s (NYSEG 2022 gas case)", 43.4, 11.7, "then $12.4M and $12.9M"),
    ("Rochester Gas and Electric (RG&E)", "Electric", "22-E-0319", 93.8, 50.9, "then $56.6M and $65.3M")):
    pr("NY", _nm, "Avangrid (Iberdrola)", _sv, _d, "2023-10-12", _q, _a, None, 9.2, None, 48.0, "Settled", "First-year change, %s." % _nt, *_ud)
    D[-1].update(filed="2022-05-26", fsrc=dict(appr_roe=_ag, appr_eq=_ag, filed=_ag))
_ch = ("NY PSC release, Jul 18, 2024", "https://publicnow.com/view/6EAB946384C932C8B4E356059AC97190D751D5C1")
for _nm, _sv, _d, _q, _a, _net, _b, _bn in (
    ("electric", "Electric", "23-E-0418", 139.5, 74.418, "58.1", 12.65, "average home, +7.85%"),
    ("gas", "Gas", "23-G-0419", 41.5, 27.307, "21.2", 12.25, "average home, +9.19%")):
    pr("NY", "Central Hudson Gas & Electric", "Fortis", _sv, _d, "2024-07-18", _q, _a, 9.8, None, 50.0, None, "Fully litigated",
       "One-year order. Credits owed to customers cut the rise to $%sM." % _net, *_ch, t="release")
    D[-1].update(filed="2023-07-31", bill=_b, bill_note=_bn)
pr("NY", "Liberty Utilities (St. Lawrence Gas)", "Algonquin Power & Utilities", "Gas", "n/s (Liberty St. Lawrence 2024 gas case)", "2026-01-22", 2.17, 1.06, None, 9.3, None, None, "Not stated", "",
   "NY DPS release, Jan 2026", "https://dps.ny.gov/news/psc-cuts-liberty-gas-rate-request", "release")

# --- Duke Energy
_dk = ("Duke Energy 10-Q regulatory note, Q2 2019", _S + "37637/000132616019000189/R11.htm")
_d21 = ("Duke Energy 10-Q regulatory note, 2021", _S + "17797/000132616021000216/R11.htm")
pr("NC", "Duke Energy Progress", "Duke Energy", "Electric", "E-2, Sub 1142", "2018-02-23", 477.0, 151.0, 10.75, 9.9, 53.0, 52.0, "Not stated",
   "Approved figure is the company's estimate on the day of the order for the first four years; $193M a year after that.",
   "Duke Energy 8-K order summary, Feb 2018", _S + "0001326160/000110465918011899/a18-7072_1ex99d1.htm")
D[-1].update(filed="2017-06-01", req_rb=8100, appr_rb=8148, rb_basis="NC retail, company's preliminary figure", req_ror=7.66, fsrc=dict(filed=_d21))
pr("NC", "Duke Energy Carolinas", "Duke Energy", "Electric", "E-7, Sub 1146", "2018-06-22", 647.0, None, 10.75, 9.9, 53.0, 52.0, "Not stated",
   "The company estimated a net cut of $4M a year for four years, then a $56M rise, before the commission's review of the figures.",
   "Duke Energy 8-K order summary, June 2018", _S + "1326160/000110465918041915/a18-16012_1ex99d1.htm")
D[-1].update(filed="2017-08-25", req_rb=13800, appr_rb=14100, rb_basis="NC retail, company's preliminary figure", req_ror=7.93)
pr("OH", "Duke Energy Ohio", "Duke Energy", "Electric", "n/s (Duke Ohio 2017 electric case)", "2018-12-19", 15.0, -19.0, 10.4, 9.84, None, None, "Settled",
   "The settlement kept the ROE at its earlier level.", *_dk)
D[-1].update(filed="2017-03")
pr("KY", "Duke Energy Kentucky (gas)", "Duke Energy", "Gas", "n/s (Duke Kentucky 2018 gas case)", "2019-03-27", 11.0, 7.0, None, 9.7, None, None, "Settled", "", *_dk)
D[-1].update(filed="2018-08-31")
pr("SC", "Duke Energy Carolinas", "Duke Energy", "Electric", "2018-319-E", "2019-05-21", 168.0, None, 10.5, 9.5, None, 53.0, "Not stated",
   "The commission voted on May 1, 2019. It refused about $470M of coal ash costs it tied to a North Carolina law.", *_dk)
D[-1].update(filed="2018-11-08", fsrc=dict(req_roe=("SC PSC release, May 2, 2019", "https://psc.sc.gov/sites/psc/files/Documents/Press%20Release--Commission%20Directive%202018-319-E.pdf")))
pr("SC", "Duke Energy Progress", "Duke Energy", "Electric", "2018-318-E", "2019-05-21", 59.0, None, None, 9.5, None, 53.0, "Not stated",
   "The commission voted on May 8, 2019. It refused about $333M of coal ash costs.", *_dk)
D[-1].update(filed="2018-11-08")
pr("FL", "Duke Energy Florida", "Duke Energy", "Electric", "n/s (Duke Florida 2021 settlement)", "2021-05-04", None, 67.0, None, 9.85, None, 53.0, "Settled",
   "First-year change (2022), then $49M and $79M. The ROE is the midpoint of an allowed range of 8.85% to 10.85%.", *_d21)
D[-1].update(filed="2021-01-14")
pr("TN", "Piedmont Natural Gas (Tennessee)", "Duke Energy", "Gas", "n/s (Piedmont Tennessee 2020 case)", "2021-05-06", 30.0, 16.0, None, 9.8, None, None, "Not stated",
   "The ask was later lowered to about $26M.", *_d21)
D[-1].update(filed="2020-07-02")

# --- Xcel Energy and AEP
pr("NM", "Southwestern Public Service (New Mexico)", "Xcel Energy", "Electric", "n/s (SPS New Mexico 2019 case)", "2020-05-20", 51.0, 31.0, 10.35, 9.45, 54.77, 54.77, "Settled",
   "The ask was later lowered to $47M with a 10.10% ROE.",
   "Xcel Energy filing on the settlement, 2020", "https://sec.gov/Archives/edgar/data/92521/000007290320000003/spsnewmexicoelectricra.htm")
D[-1].update(filed="2019-07", req_rb=1300, rb_basis="rounded")
pr("CO", "Public Service Co. of Colorado", "Xcel Energy", "Electric", "n/s (PSCo 2021 electric case)", "2022-03-16", 343.0, 177.0, 10.0, 9.3, 55.64, 55.69, "Settled",
   "Net of costs moved from separate charges. Date is the commission's decision as reported by the company.",
   "Xcel Energy 8-K, Mar 16, 2022", _S + "72903/000007290322000014/xel-20220316.htm")
D[-1].update(filed="2021-07", req_rb=10300, rb_basis="rounded")
pr("TX", "Southwestern Public Service (Xcel)", "Xcel Energy", "Electric", "n/s (SPS Texas 2021 case)", "2022-05-12", 140.0, 89.0, 10.35, 9.35, 54.60, None, "Settled",
   "The settlement gives no breakdown; the 9.35% ROE applies only to construction financing.",
   "Xcel Energy 8-K, May 12, 2022", _S + "72903/000007290322000029/xel-20220512.htm")
D[-1].update(filed="2021-02", req_rb=3300, rb_basis="rounded")
_aep = ("AEP 10-K rate matters note, 2022", _S + "1702494/000000490423000011/R10.htm")
pr("LA", "Southwestern Electric Power (Louisiana)", "American Electric Power", "Electric", "U-35441", "2023-01-18", 134.0, 27.0, 10.35, 9.5, None, None, "Settled",
   "The ask was later lowered to $95M. The commission accepted an uncontested partial settlement unanimously.", *_aep)
D[-1].update(filed="2020-12", fsrc=dict(date=("Louisiana PSC minutes, Jan 18, 2023", "https://lpsc.louisiana.gov/docs/minutes/January%2018%202023%20BE%20Minutes.pdf")))

# Batch 7, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
_S = "https://www.sec.gov/Archives/edgar/data/"

# --- Alaska
pr("AK", "ENSTAR Natural Gas", "TriSummit Utilities", "Gas", "n/s (ENSTAR 2016 case)", "2017-09-26", None, None, 12.55, 11.875, None, None, "Not stated",
   "The commission also adjusted the capital structure and the cost of debt.", "Petroleum News report on the RCA order", "https://www.petroleumnews.com/pnarchpop/354266940.shtml")
D[-1].update(filed="2016-06")
pr("AK", "Alaska Electric Light and Power", "Avista Corp.", "Electric", "n/s (AEL&P 2016 case)", "2017-11-15", None, None, 13.8, 11.95, None, None, "Settled",
   "The commission signed off on an agreement that made a temporary rise permanent. The report calls the figure an allowable rate of return.",
   "KTOO report, Nov 16, 2017", "https://www.ktoo.org/2017/11/16/alaska-regulators-make-permanent-aelps-temporary-rate-hike/")

# --- Wyoming
_bh = ("Black Hills 8-K, Feb 2024", _S + "1130464/000095017024012259/bkh-ex99.htm")
pr("WY", "Black Hills Energy (Cheyenne Light, Fuel and Power)", "Black Hills Corp.", "Electric", "n/s (Cheyenne Light 2022 case)", "2023-01-26", None, 8.7, None, 9.75, None, 52.0, "Settled", "", *_bh)
pr("WY", "Black Hills Energy (Wyoming gas)", "Black Hills Corp.", "Gas", "n/s (Black Hills Wyoming Gas 2023 case)", "2024-01-17", 19.3, 13.9, 10.49, 9.85, 52.0, 51.0, "Settled", "", *_bh)
_bq = ("Black Hills 8-K, Aug 2023", _S + "1130464/000095017023037221/bkh-ex99.htm")
D[-1].update(filed="2023-05-18", fsrc={k: _bq for k in ("req_rev", "req_roe", "req_eq", "filed")})
pr("WY", "Rocky Mountain Power (Wyoming)", "PacifiCorp (Berkshire Hathaway Energy)", "Electric", "n/s (Rocky Mountain Power 2023 Wyoming case)", "2023-11-28", 140.2, None, 10.3, 9.35, None, None, "Fully litigated",
   "Date is the commission's vote; the increase was still being calculated. In Dec 2026 a federal appeals court ruled the commission was wrong to leave out $23.5M of reserve costs.",
   "WyoFile report, Nov 29, 2023", "https://wyofile.com/state-slashes-rocky-mountain-powers-controversial-rate-hike/")
_rm = ("Rocky Mountain Power application, May 2026", "https://wyofile.com/wp-content/uploads/RMP-rate-hike-request-to-WyPSC-May-2026.pdf")
pr("WY", "Rocky Mountain Power (Wyoming)", "PacifiCorp (Berkshire Hathaway Energy)", "Electric", "20000-671-ER-24", "2025-04-15", 123.5, 85.5, None, 9.5, None, None, "Settled",
   "The ROE is the one the company says is now in force.",
   "Cowboy State Daily report, Apr 16, 2025", "https://cowboystatedaily.com/2025/04/16/another-double-digit-rocky-mountain-power-rate-hike-approved-more-likely-ahead")
D[-1].update(appr_ror=7.269, bill=14.0, bill_note="average home, approximate, +10.2%", fsrc={k: _rm for k in ("req_rev", "appr_roe", "appr_ror")})

# --- Hawaii
_he = ("Hawaiian Electric Industries 10-Q regulatory note, Q3 2020", _S + "46207/000035470720000122/R12.htm")
pr("HI", "Hawaii Electric Light", "Hawaiian Electric Industries", "Electric", "2018-0368", "2020-07-28", None, 0.0, None, 9.5, None, 58.0, "Partly settled", "No change in rates.", *_he)
D[-1].update(appr_rb=534, rb_basis="2019 average, from the interim decision", appr_ror=7.52)
pr("HI", "Hawaiian Electric (Oahu)", "Hawaiian Electric Industries", "Electric", "n/s (Hawaiian Electric 2020 case)", "2020-10-22", None, 0.0, None, 9.5, None, 58.0, "Settled",
   "The settlement kept revenue at the level set in the 2017 case.", *_he)
D[-1].update(appr_ror=7.37)

# --- Utah
pr("UT", "Rocky Mountain Power (Utah)", "PacifiCorp (Berkshire Hathaway Energy)", "Electric", "20-035-04", "2020-12-30", 95.8, 31.41, 10.2, 9.65, 53.67, 52.5, "Fully litigated",
   "In rebuttal the ask fell to $72.05M and a 9.8% ROE.",
   "Utah PSC order, Dec 30, 2020", "https://pscdocs.utah.gov/electric/20docs/2003504/3168662003504ro12-30-2020.pdf", "order")
D[-1].update(filed="2020-05-08", req_ror=7.70, appr_ror=7.34, req_cod=4.79, appr_cod=4.79, bill=1.45, bill_note="700 kWh/month single-family home, +1.92% in 2021, then +$1.33 in 2022",
             roe_why="Started from the 9.8% set in 2014. Lower Treasury yields supported a cut, but it kept the cut small because of the pandemic's effect on markets.")
pr("UT", "Enbridge Gas Utah (formerly Dominion Energy Utah)", "Dominion Energy", "Gas", "22-057-03", "2022-12-23", 70.5, 47.756, 10.3, 9.6, 53.21, 51.0, "Fully litigated",
   "The ask was revised to $67.3M at hearing.",
   "Utah PSC order, Dec 23, 2022", "https://pscdocs.utah.gov/gas/22docs/2205703/3264942205703o12-23-2022.pdf", "order")
D[-1].update(filed="2022-05-02", appr_ror=6.856, appr_cod=4.0,
             roe_why="Raised the ROE slightly from 9.5% because inflation and interest rates had gone up. It called the company's 15.06% market return assumption unreasonably high.")
pr("UT", "Enbridge Gas Utah", "Enbridge", "Gas", "25-057-06", "2025-12-24", 114.76, 60.2, 10.6, None, None, None, "Partly settled",
   "The revenue settlement states no ROE. Cost allocation and rate design were litigated.",
   "Utah PSC order, Dec 24, 2025", "https://pscdocs.utah.gov/gas/25docs/2505706/3431682505706o12-24-2025.pdf", "order")
D[-1].update(filed="2025-05-01")

# --- Nebraska, New Hampshire, Maine, Connecticut
pr("NE", "Black Hills Energy (Nebraska gas)", "Black Hills Corp.", "Gas", "NG-109", "2021-01-26", 17.3, 10.688, 10.0, 9.5, None, 50.0, "Settled",
   "Part of the rise was already being collected; the state's Public Advocate put the effect on customers at about $6.55M.",
   "Nebraska PSC order, Jan 26, 2021", "https://www.nebraska.gov/psc/orders/natgas/2021-01-26%20NG-109%20Order%20Approving%20Stipulation%20And%20Settlement%20Agreement.pdf", "order")
D[-1].update(filed="2020-06-01", req_ror=7.06, appr_ror=6.71, appr_cod=3.91)
pr("NH", "Liberty Utilities (EnergyNorth Natural Gas)", "Algonquin Power & Utilities", "Gas", "DG 20-105", "2021-07-30", 13.497, 6.294, None, 9.3, None, 52.0, "Settled",
   "The company also asked for a $5.7M follow-up step, which was not approved in this order.",
   "NH PUC Order No. 26,505", "https://www.puc.nh.gov/Regulatory/Orders/2021Orders/26-505.pdf", "order")
D[-1].update(filed="2020-07-31", appr_cod=4.42)
pr("NH", "Unitil Energy Systems", "Unitil Corp.", "Electric", "DE 21-030", "2022-05-03", 11.99, 6.326, None, 9.2, None, 52.0, "Settled",
   "The commission approved the settlement in part and rejected its electric vehicle and arrears programs.",
   "NH PUC Order No. 26,623", "https://www.puc.nh.gov/regulatory/Orders/2022orders/Documents/26-623.pdf", "order")
D[-1].update(appr_rb=223.633, appr_ror=7.42, appr_cod=5.49, bill=5.0, bill_note="typical home, about +4.1%, including earlier temporary rates")
pr("ME", "Central Maine Power", "Avangrid (Iberdrola)", "Electric", "n/s (CMP 2018 case)", "2020-02-19", None, 17.0, None, 9.25, None, 50.0, "Not stated", "",
   "Avangrid 10-K regulatory note, 2023", "https://sec.gov/Archives/edgar/data/1634997/000163499724000031/R15.htm")
pr("CT", "Connecticut Light & Power (Eversource)", "Eversource Energy", "Electric", "17-10-46", "2018-04-18", 336.8, 124.661, None, 9.25, None, 53.0, "Settled",
   "Both figures are totals over three years, 2018 to 2020.",
   "Connecticut PURA decision, Apr 18, 2018", "https://psc.ky.gov/pscecf/2020-00174/fitzkrc@aol.com/11022020095204/Attachment_3.10_to_PSC_DR_1_2018-ct-final-decision.pdf", "order")
D[-1].update(filed="2017-11-22", appr_ror=7.15, appr_cod=4.80)

# --- Southeast
pr("AL", "Spire Alabama", "Spire Inc.", "Gas", "n/s (Spire Alabama 2026 RSE review)", "2026-09-01", None, None, 10.5, 9.4, None, None, "Not stated",
   "Resets the yearly rate plan rather than a dollar increase: the ROE target drops from 9.7% to 9.4%, inside a 9.2% to 9.6% band. The fixed monthly charge rises $2.50 in Oct 2026 and again in Oct 2027.",
   "ABC 33/40 report, Sep 2026", "https://abc3340.com/news/local/ala-regulators-reject-spires-bid-for-higher-profits-change-how-customers-pay-gas-bills")
_mp = ("Mississippi Power 8-K, Mar 2020", _S + "66904/000006690420000004/ms8-kpscapprovalrateca.htm")
pr("MS", "Mississippi Power", "Southern Company", "Electric", "n/s (Mississippi Power 2019 case)", "2020-03-17", None, -16.7, None, None, None, 53.0, "Settled",
   "A 1.85% cut. The settlement states a 7.57% return on investment, not an ROE.", *_mp)
D[-1].update(filed="2019-11-26", fsrc=dict(filed=("Mississippi Power 8-K, Feb 2020", _S + "66904/000006690420000002/ms8-ksettlementagreeme.htm")))
pr("MS", "Mississippi Power", "Southern Company", "Electric", "2019-UN-219 (2025 plan)", "2025-06-17", None, 41.0, None, None, None, None, "Settled",
   "Yearly performance-based rate plan, about +4.0%.",
   "Southern Company 10-K regulatory note, 2025", _S + "3153/000009212226000006/R53.htm")
D[-1].update(bill=6.57, bill_note="1,000 kWh/month home", fsrc=dict(bill=("Mississippi Public Utilities Staff report, 2025", "https://www.psc.ms.gov/sites/default/files/Documents/MPUS-2025-Annual-Report.pdf")))
pr("MS", "Atmos Energy (Mississippi)", "Atmos Energy", "Gas", "n/s (Atmos Mississippi 2025 case)", "2025-11-04", None, None, None, 9.4, None, 50.0, "Fully litigated",
   "The commission sided with its staff on most issues, including a historic test year and a cap on pipe replacement spending.",
   "Mississippi PSC press release, Nov 2025", "https://www.psc.ms.gov/sites/default/files/2025-11/PressRelease_MPSCIssuesFinalOrderAtmosEnergyRateCase.pdf", "release")
D[-1].update(filed="2025-06-02")
pr("LA", "Entergy Louisiana", "Entergy", "Electric", "U-36959", "2024-08-14", None, 120.0, None, 9.7, None, None, "Settled",
   "Extends the yearly rate plan. The ROE target rises from 9.5% to 9.7%, with a band of 0.4 points either side, and later increases are capped at $140M in total for 2024 and 2025.",
   "Entergy 10-K rate note, 2025", _S + "7323/000006598426000174/R11.htm")
D[-1].update(filed="2023-08", fsrc=dict(date=("Louisiana PSC minutes, Aug 14, 2024", "https://lpsc.louisiana.gov/docs/minutes/August%2014%202024%20Minutes.pdf")))
pr("TN", "Chattanooga Gas", "Southern Company", "Gas", "23-00029", "2023-10-06", None, 11.937, None, None, None, None, "Settled",
   "Yearly rate review. Recovery is capped at $6.8M a year.",
   "Tennessee PUC order, Oct 6, 2023", "https://tpucdockets.tn.gov/archive/filings/2023/2300029am.pdf", "order")
D[-1].update(appr_ror=7.12)
pr("TN", "Piedmont Natural Gas (Tennessee)", "Duke Energy", "Gas", "24-00036", "2024-12-04", 25.374, 20.329, None, 9.8, None, None, "Settled",
   "Yearly rate review; includes $14.9M to make up for the past year.",
   "Tennessee PUC order, Dec 4, 2024", "https://tpucdockets.tn.gov/archive/filings/2024/2400036af.pdf", "order")
D[-1].update(appr_rb=1167.428, rb_basis="13-month average, past year", appr_ror=7.04)
pr("TN", "Chattanooga Gas", "Southern Company", "Gas", "25-00028", "2025-09-29", None, 3.835, None, None, None, None, "Settled",
   "Yearly rate review, about +5.7% on base rates.",
   "Tennessee PUC order, Sep 29, 2025", "https://tpucdockets.tn.gov/archive/filings/2025/2500028aa.pdf", "order")
D[-1].update(appr_ror=7.12)
pr("WV", "Mon Power / Potomac Edison (West Virginia)", "FirstEnergy", "Electric", "n/s (Mon Power 2023 case)", "2024-03-26", 207.5, 105.0, None, None, None, None, "Settled", "",
   "WV MetroNews report, Mar 27, 2024", "https://wvmetronews.com/2024/03/27/psc-approves-settlements-involving-mon-power-net-metering-cases/")
D[-1].update(filed="2023-05", bill=9.94, bill_note="average home, +7.9%")

# --- Kansas, Oklahoma, Indiana, Pennsylvania, Colorado
_k20r = ("Kansas Corporation Commission report to the legislature, 2020", "https://kcc.ks.gov/images/PDFs/legislative-reports/2020%20Utilities%20&%20Common%20Carriers%20Report.pdf")
pr("KS", "Empire District Electric (Liberty, Kansas)", "Algonquin Power & Utilities", "Electric", "19-EPDE-223-RTS", "2019-07-30", 2.506, 0.0, None, None, None, None, "Settled", "No change in base rates.", *_k20r, t="release")
pr("KS", "Atmos Energy (Kansas)", "Atmos Energy", "Gas", "19-ATMG-525-RTS", "2020-02-24", 7.2, -0.224, 10.25, 9.1, None, None, "Fully litigated",
   "The commission also turned down the company's pipe replacement program as proposed.",
   "Kansas Corporation Commission release, Feb 24, 2020", "https://kcc.ks.gov/news-2-24-20", "release")
D[-1].update(fsrc=dict(docket=_k20r))
pr("KS", "Black Hills Energy (Kansas gas)", "Black Hills Corp.", "Gas", "25-BHCG-298-RTS", "2025-07-24", 17.2, 10.8, None, None, None, None, "Settled", "Net of amounts already collected through a surcharge.",
   "Kansas Corporation Commission release, Jul 24, 2025", "https://www.kcc.ks.gov/news-7-24-25", "release")
D[-1].update(filed="2025-02-03", bill=5.96, bill_note="53.6 therms/month home",
             fsrc=dict(filed=("Kansas Corporation Commission report to the legislature, 2026", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2026%20Utilities%20%20Common%20Carriers%20Report.pdf")))
_ogs = ("OG&E settlement agreement, June 2024", _S + "0001021635/000095017024072718/oge-ex99_01.htm")
pr("OK", "Oklahoma Gas and Electric", "OGE Energy", "Electric", "PUD 2023-000087", "2025-03-27", 332.54, 126.66, None, 9.5, None, None, "Settled",
   "Final order, 2-1, confirming rates first allowed on an interim basis in Nov 2024.",
   "OK Energy Today report, Mar 2025", "https://www.okenergytoday.com/2025/03/regulators-affirm-interim-oge-rates-adopted-last-summer")
D[-1].update(filed="2023-12", fsrc=dict(appr_roe=_ogs, docket=_ogs))
pr("IN", "Indiana Michigan Power", "American Electric Power", "Electric", "Cause 45933", "2024-05-08", 116.4, 56.9, None, None, None, None, "Settled",
   "With revenue moved in from surcharges, both the net ask and the total approved are given as $61.8M.",
   "Indiana OUCC case page", "https://www.in.gov/oucc/featured-topics/indiana-michigan-power-i-and-m-rates/indiana-michigan-power-2023-rate-case/", "release")
pr("PA", "Columbia Gas of Pennsylvania", "NiSource", "Gas", "R-2020-3018835", "2021-02-19", 100.4, 63.5, None, None, None, None, "Not stated", "ROE not stated in the release. The $16.75 customer charge was kept; the company asked for $23.",
   "PA PUC press release, Feb 19, 2021", "https://www.puc.pa.gov/press-release/2021/puc-approves-smaller-than-requested-rate-increase-for-columbia-gas-of-pennsylvania", "release")
pr("PA", "PECO Energy", "Exelon", "Gas", "R-2020-3018929", "2021-06-17", 68.7, 29.118, None, None, None, None, "Not stated", "Approved 4-0. ROE not stated in the release.",
   "PA PUC press release, Jun 22, 2021", "https://www.puc.pa.gov/press-release/2021/puc-approves-substantially-smaller-rate-increase-for-peco-natural-gas-distribution-services", "release")
pr("CO", "Rocky Mountain Natural Gas (Black Hills)", "Black Hills Corp.", "Gas", "n/s (Rocky Mountain Natural Gas 2022 case)", "2023-07-12", 12.3, 8.2, None, None, None, None, "Settled",
   "The settlement gives ranges: ROE 9.5% to 9.7%, equity share 50% to 52%. The ask was $10.3M on a historic test year.", *_bq)
D[-1].update(filed="2022-10-07")

# --- Southwest: Southwest Gas history and Sierra Pacific
_sw = ("Southwest Gas statistical report, 2023", _S + "92416/000169211524000084/a202310-yearstatisticalrep.htm")
_ed = "Date shown is when new rates took effect."
for _st, _nm, _dk, _dt, _fl, _rq, _ap, _re, _eq, _rr in (
    ("AZ", "Southwest Gas (Arizona)", "G-01551A-19-0055", "2021-01-01", "2019-05-01", 80.7, 36.8, 9.1, 51.1, 7.03),
    ("AZ", "Southwest Gas (Arizona)", "G-01551A-21-0368", "2023-02-01", "2021-12-03", 90.7, 54.3, 9.3, 50.0, 6.73),
    ("CA", "Southwest Gas (Southern California)", "A.19-08-015", "2021-04-01", "2019-08-30", 6.8, 3.0, 10.0, 52.0, 7.11),
    ("CA", "Southwest Gas (Northern California and South Lake Tahoe)", "A.19-08-015 (north)", "2021-04-01", "2019-08-30", 6.0, 3.4, 10.0, 52.0, 7.44),
    ("NV", "Southwest Gas (Southern Nevada)", "23-09012", "2024-04-15", "2023-09-11", 63.5, 50.4, 9.5, 50.0, 7.00),
    ("NV", "Southwest Gas (Northern Nevada)", "23-09012 (north)", "2024-04-15", "2023-09-11", 10.5, 8.7, 9.5, 50.0, 7.01)):
    pr(_st, _nm, "Southwest Gas Holdings", "Gas", _dk, _dt, _rq, _ap, None, _re, None, _eq, "Not stated", _ed, *_sw)
    D[-1].update(filed=_fl, appr_ror=_rr)
pr("NV", "Sierra Pacific Power (NV Energy)", "Berkshire Hathaway Energy", "Electric", "24-02026", "2024-09-17", None, None, 10.4, 9.65, None, None, "Fully litigated",
   "Up from 9.5%. The commission refused a jump in the monthly service charge from $16.50 to $45.30 and allowed about $2.",
   "Nevada Independent report, Sep 18, 2024", "https://thenevadaindependent.com/article/utility-regulators-shoot-down-nv-energys-proposed-rate-change-for-northern-nevada")
pr("IN", "AES Indiana", "AES Corp.", "Electric", "Cause 46258", "2026-06-17", 192.9, 71.0, None, None, None, None, "Partly settled",
   "The commission cut a $90.7M settlement, 3-1. In Sep 2026 it agreed to reconsider the case; new hearings start in Mar 2027.",
   "AES Indiana press release, Jun 17, 2026", "https://www.aesindiana.com/press-release/aes-indiana-receives-iurc-approval-adjust-base-rates-enable-continued-investment")
_oc = ("Indiana OUCC case page", "https://www.in.gov/oucc/electric/key-cases-by-utility/ipl-rates/aes-2025-rate-case")
D[-1].update(filed="2025-06-03", fsrc=dict(req_rev=_oc, filed=_oc))

# Batch 8, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
_S = "https://www.sec.gov/Archives/edgar/data/"

# --- Top-50 utilities that had no decision, or an older one
pr("AL", "Alabama Power", "Southern Company", "Electric", "n/s (Alabama Power 2026 rate review)", "2026-12-01", None, -160.0, None, None, None, None, "Not stated",
   "Yearly rate plan. Base rates fall for 2027 and stay at or below that level through Dec 2028. The plan uses a weighted return of 5.75% to 6.15%, which is not comparable to an ROE, so none is shown.",
   "Company news on the PSC action, Dec 2026", "https://finviz.com/news/428751/alabama-power-rates-fall-in-january-as-psc-extends-freeze-on-other-charges-through-2028")
D[-1].update(filed="2026-11-20", fsrc=dict(filed=("States Newsroom report, Dec 9, 2026", "https://www.newsfromthestates.com/node/441668")))
_ds = ("Atmos Energy analyst update, Sep 2026", "https://s201.q4cdn.com/158157484/files/doc_presentations/2026/Sep/11/Sep26-Analyst-Update.pdf")
pr("TX", "Atmos Energy (Mid-Tex)", "Atmos Energy", "Gas", "n/s (Atmos Cities 2025 rate review)", "2025-10-01", 245.2, 205.6, None, 9.8, None, 58.0, "Settled",
   "Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began.",
   "City of Bellmead ordinance, 2025", "https://bellmeadtx.gov/DocumentCenter/View/2022/Ordinance-2025-009---Atmos-Steering")
D[-1].update(appr_rb=8300, bill=7.83, bill_note="average home, +9.27%", fsrc={k: _ds for k in ("appr_roe", "appr_eq", "appr_rb")})
pr("TX", "Atmos Energy (Mid-Tex)", "Atmos Energy", "Gas", "n/s (Atmos Cities 2026 rate review)", "2026-10-01", 291.0, 260.5, None, None, None, None, "Settled",
   "Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began.",
   "KERA News report, Aug 20, 2026", "https://www.keranews.org/news/2026-08-20/denton-residents-will-see-atmos-gas-rates-increase-on-oct-1")
D[-1].update(filed="2026-04-01", bill=13.37, bill_note="average home, +14.15%", fsrc=dict(filed=_ds))
pr("OH", "Columbia Gas of Ohio", "NiSource", "Gas", "21-637-GA-AIR", "2023-01-26", 221.4, 68.19, None, None, None, None, "Settled",
   "Homes were expected to pay about $3 to $4 more a month at first. The state supreme court upheld the order on Jun 25, 2026.",
   "PUCO bulletin, Jan 31, 2023", "https://content.govdelivery.com/accounts/OHPUC/bulletins/3449cdf", "release")
pr("TX", "AEP Texas", "American Electric Power", "Electric", "PUCT 56165", "2024-10-03", 164.0, 70.0, 10.6, 9.76, 45.0, 42.5, "Settled",
   "Unanimous settlement. New rates applied from Oct 1, 2024.",
   "AEP presentation, Q3 2024", "https://docs.aep.com/docs/newsroom/resources/earnings/2024-11/3Q24EarningsReleasePresentation.pdf")
D[-1].update(filed="2024-02-29", req_rb=9300)
pr("CA", "Southern California Edison", "Edison International", "Electric", "A.23-05-010 (2025 GRC)", "2025-09-18", None, 1082.0, None, None, None, None, "Not stated",
   "2025 general rate case: $9.664B revenue requirement approved vs $10.483B asked ($8.582B in 2024). Grant shown as the increase over 2024. ROE is set in the separate cost-of-capital case.",
   "CPUC fact sheet, Sep 18, 2025", "https://webproda.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/general-rate-cases/sce/fact-sheet-sce-grc-091825.pdf", "release")
D[-1].update(filed="2023-05-12", bill=15.52, bill_note="500 kWh/month home, +9.1%")
pr("NV", "Nevada Power (NV Energy)", "Berkshire Hathaway Energy", "Electric", "n/s (Nevada Power 2017 case)", "2017-12-29", None, None, 10.0, 9.4, None, None, "Not stated",
   "ROE cut from 9.8%. The order lowered what the company collects through usage charges by $30M; earnings above a set level are shared with customers.",
   "Nevada Independent report, Jan 8, 2018", "https://thenevadaindependent.com/article/about-last-week-nv-energy-likely-wont-protest-puc-rate-ruling-marijuana-food-drive-fosters-a-whole-lot-of-goodwill")
D[-1].update(fsrc=dict(req_roe=("Nevada Independent report, Dec 29, 2017", "https://thenevadaindependent.com/article/energy-regulators-propose-electric-rate-decrease-lower-profits-for-nv-energy")))

# --- States still gray on the map
_ev = ("Evergy 10-Q, Q3 2018", _S + "54476/000171126918000022/evrg-09302018x10q.htm")
pr("KS", "Evergy Kansas Central", "Evergy", "Electric", "18-WSEE-328-RTS", "2018-09-27", None, -66.0, 9.85, 9.3, 51.6, 51.46, "Settled",
   "Then called Westar Energy. It had asked for a cut of about $2M in 2018, then a rise of about $54M in Feb 2019. The cut is before property tax changes.", *_ev)
D[-1].update(filed="2018-02")
pr("KS", "Evergy Kansas Metro", "Evergy", "Electric", "18-KCPE-480-RTS", "2018-12-13", 26.2, -10.7, 9.85, 9.3, 49.8, 49.09, "Settled",
   "Then called KCP&L. Customers also got a one-time $36.9M bill credit. Figures are before property tax changes.", *_ev)
D[-1].update(filed="2018-05", bill=-0.40, bill_note="average home, approximate",
             fsrc=dict(bill=("Salina Post report, Dec 13, 2018", "https://archive.salinapost.com/2018/12/13/kcc-approves-settlement-agreement-lowering-rates-for-kcpl-customers/")))
pr("MO", "Spire Missouri", "Spire Inc.", "Gas", "GR-2021-0108", "2021-11-12", 111.0, 72.0, None, 9.37, None, 49.86, "Not stated",
   "Date is the amended order. The grant includes $47M already collected through a pipe replacement charge.",
   "Spire 8-K, Nov 19, 2021", _S + "1126956/000156459021057724/sr-8k_20211119.htm")
D[-1].update(appr_rb=2900, appr_ror=6.37, eq_basis="also 41.99% long-term and 8.15% short-term debt")
pr("WV", "Mon Power / Potomac Edison (West Virginia)", "FirstEnergy", "Electric", "26-0508-E-42T", "2026-07-31", 188.0, 76.0, 10.85, 9.8, 54.5, 49.6, "Not stated",
   "The state approved a smaller inflation-based rise in place of a full rate case: $38M in Aug 2026 and $38M in Jun 2027. ROE and equity share carry over from the 2024 case. No new rate case before Apr 2028.",
   "FirstEnergy fact sheet, Jul 31, 2026", "https://s27.q4cdn.com/655807321/files/doc_downloads/2026/07/31/WV-2026-Rate-Filing_7-31-26-Update.pdf")
_wv = ("FirstEnergy filing summary, May 2026", "https://s27.q4cdn.com/655807321/files/doc_downloads/2026/05/18/WV-2026-BRC-Final.pdf")
D[-1].update(filed="2026-05-15", appr_rb=4300, fsrc={k: _wv for k in ("req_rev", "req_roe", "req_eq")})
pr("MS", "Atmos Energy (Mississippi)", "Atmos Energy", "Gas", "n/s (Atmos Mississippi 2023 yearly review)", "2023-12-01", None, None, None, 10.34, None, 61.0, "Not stated",
   "Yearly rate plan review. Date is when the new rates began.", "Atmos Energy 10-K, fiscal 2024", _S + "731802/000073180224000030/ato-20240930.htm")
D[-1].update(appr_rb=591.882, appr_ror=7.82)
pr("AL", "Spire Alabama", "Spire Inc.", "Gas", "n/s (Spire Alabama 2022 RSE review)", "2022-10-01", None, None, None, 9.7, None, None, "Not stated",
   "Resets the yearly rate plan: a 9.7% ROE target inside a 9.5% to 9.9% band, with equity capped at 55.5%. Date is when the band took effect.",
   "Spire regulatory note, fiscal 2025", _S + "57183/000119312525282583/R27.htm")

# --- South Dakota and Kentucky
pr("SD", "Otter Tail Power (South Dakota)", "Otter Tail Corp.", "Electric", "EL18-021", "2019-05-30", 5.98, None, 10.0, 8.75, None, None, "Partly settled",
   "Most issues were settled; the ROE was decided on May 14, 2019. Commission staff had recommended 8.25%.",
   "SD PUC news release, May 14, 2019", "https://puc.sd.gov/News/2019/051419.aspx", "release")
D[-1].update(filed="2018-04-20", fsrc=dict(filed=("SD PUC docket EL18-021", "https://puc.sd.gov/Dockets/Electric/2018/el18-021.aspx")),
             roe_why="Set as a balance between customers and investors, citing the company's coming expansion and its service record.")
pr("SD", "Otter Tail Power (South Dakota)", "Otter Tail Corp.", "Electric", "EL25-022", "2026-03-10", 5.7, 3.33, None, None, None, None, "Settled",
   "ROE not stated.", "SD PUC 2025 highlights", "https://puc.sd.gov/Highlights/2025highlights.aspx", "release")
_ot = ("Otter Tail Power rate case page", "https://www.otpco.com/pricing/south-dakota/south-dakota-rate-case/")
D[-1].update(filed="2025-06-04", bill=8.97, bill_note="typical home", fsrc=dict(appr_rev=_ot, filed=_ot))
pr("KY", "Atmos Energy (Kentucky)", "Atmos Energy", "Gas", "2024-00276", "2025-08-11", 33.001, 15.728, 10.95, 9.75, 60.88, 53.5, "Not stated",
   "ROE is 9.65% for riders. The commission refused to reopen the case on Sep 18, 2025.",
   "KY PSC order, Aug 11, 2025", "https://psc.ky.gov/pscscf/2024%20Cases/2024-00276//20250811_PSC_ORDER.pdf", "order")
D[-1].update(filed="2024-09-27", req_rb=628.233, appr_rb=610.96, rb_basis="13-month average", appr_ror=7.15, req_cod=4.11, appr_cod=4.11, bill=6.38, bill_note="5.2 Mcf/month home, +23.34%",
             fsrc=dict(appr_rev=("KY PSC press release, Aug 11, 2025", "https://psc.ky.gov/agencies/psc/press/082025/0811_r02.pdf")),
             roe_why="Gave most weight to cash flow and risk models run on similar regulated companies. Rejected add-ons for size, stock-issue costs and financial risk.")

# Batch 9, collected Dec 22, 2026. Paste above the "new rows go above this line" marker.
_S = "https://www.sec.gov/Archives/edgar/data/"
_il = "https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/"
_cn = ("Capitol News Illinois report, Dec 19, 2025", "https://capitolnewsillinois.com/news/regulators-strike-millions-from-ameren-comed-electric-rate-hike-requests/")
_rc = "Yearly true-up of 2024 costs under the multi-year rate plan, not a full rate case. "
pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "25-0383", "2025-12-18", 268.5, 243.0, None, None, None, None, "Not stated",
   _rc + "The commission cut $25.4M.", "Citizens Utility Board statement, Dec 18, 2025", "https://www.citizensutilityboard.org/blog/2025/12/18/cub-statement-on-comeds-243m-reconciliation-rate-hike/")
D[-1].update(bill=3.10, bill_note="typical home, approximate", fsrc=dict(req_rev=("ICC news release, Dec 18, 2025", _il + "32031-121825-12.18.25-comed-reconciliation.pdf.pdf"), bill=_cn))
pr("IL", "Ameren Illinois", "Ameren", "Electric", "25-0382", "2025-12-18", 59.6, None, None, None, None, None, "Not stated",
   _rc + "The commission cut $11.2M; its release does not state the amount granted.", "ICC news release, Dec 18, 2025", _il + "32032-121825-12.18.25-ameren-reconciliation.pdf.pdf", "release")
pr("IL", "North Shore Gas", "WEC Energy Group", "Gas", "26-0066", "2026-11-19", 8.7, 1.9, 10.1, None, None, None, "Fully litigated",
   "Granted amount is approximate.", "WTTW News report, Nov 19, 2026", "https://news.wttw.com/2026/11/19/regulators-strike-103m-peoples-gas-rate-hike-request")
D[-1].update(filed="2026-01", fsrc={k: ("Citizens Utility Board release, Jul 2026", "https://www.citizensutilityboard.org/wp-content/uploads/2026/07/North-Shore-Gas-News-Release_Final.pdf") for k in ("req_roe", "filed")})
pr("UT", "Rocky Mountain Power (Utah)", "Berkshire Hathaway Energy", "Electric", "24-035-04 (2026 settlement)", "2026-07-31", None, 93.0, None, None, None, None, "Settled",
   "Settles the appeal of the Apr 2025 order: 4.2% more on general rates, on top of the 4.7% granted then. The company agreed to seek no more increases through 2028.",
   "KSL report, Jul 6, 2026; Utah PSC list of 2026 orders", "https://www.ksl.com/article/51594549/rocky-mountain-power-proposes-settlement-in-utah-rate-conflict")
D[-1].update(bill=3.44, bill_note="average home, general rates only")
pr("AR", "Black Hills Energy (Arkansas gas)", "Black Hills Corp.", "Gas", "25-064-U", "2026-10-12", 29.35, 17.9, None, 9.8, None, 47.5, "Not stated",
   "Date is when the new rates began.", "Black Hills news release, Oct 13, 2026", "https://finviz.com/news/402064/black-hills-corp-gas-utility-receives-approval-for-new-rates-in-arkansas")
_qr = ("Arkansas PSC quarterly report, Q4 2025", "https://media.ark.org/psc/QR_12-31-25.pdf")
D[-1].update(bill=6.0, bill_note="49 Ccf/month home, +8%", fsrc=dict(req_rev=_qr, bill=("Talk Business & Politics report, Oct 2026", "https://talkbusiness.net/2026/10/black-hills-energy-rates-rise-8-for-arkansas-customers/")))
pr("AR", "Entergy Arkansas", "Entergy", "Electric", "16-036-FR (2025 FRP)", "2025-12-12", 117.7, 93.9, None, None, None, None, "Not stated",
   "Yearly formula rate plan review (Order No. 74). Target return under the plan is 9.65%, not a rate-case ROE, so it is left out.", *_qr, t="order")
D[-1].update(fsrc=dict(appr_rev=("Entergy 10-K regulatory note, 2025", _S + "7323/000006598426000174/R11.htm")))
_md = ("SD PUC news release, Aug 13, 2024", "https://puc.sd.gov/News/2024/08132024.aspx")
for _u, _sv, _d, _q, _a, _b, _bn in [("Montana-Dakota Utilities (South Dakota)", "Electric", "EL23-020", 2.98, 1.29, 8.26, "900 kWh/month home"),
                                 ("Montana-Dakota Utilities (South Dakota gas)", "Gas", "NG23-014", 7.42, 5.37, 4.45, "66.3 dekatherms/year home")]:
    pr("SD", _u, "MDU Resources", _sv, _d, "2024-08-13", _q, _a, 10.5, None, 50.392, None, "Settled", "ROE not stated.", *_md, t="release")
    _m = ("SD PUC staff memo", "https://puc.sd.gov/commission/dockets/%s/Staff/StaffMemo.pdf" % ("electric/2023/el23-020" if _sv == "Electric" else "naturalgas/2023/NG23-014"))
    D[-1].update(filed="2023-08-15", bill=_b, bill_note=_bn, fsrc=dict(req_roe=_m, req_eq=_m))
    if _sv == "Electric": D[-1].update(req_ror=7.60); D[-1]["fsrc"]["req_ror"] = _m
    else: D[-1].update(appr_ror=7.01); D[-1]["fsrc"]["appr_ror"] = _m
pr("SD", "NorthWestern Energy (South Dakota gas)", "NorthWestern Energy Group", "Gas", "NG24-005", "2024-12-17", 6.0, 4.599, None, None, None, None, "Settled",
   "Asked amount is approximate. ROE not stated. First gas increase in 13 years.", "SD PUC news release, Dec 17, 2024", "https://puc.sd.gov/News/2024/12172024.aspx", "release")
D[-1].update(filed="2024-06-21", bill=6.47, bill_note="100 therms/month home")

pr("IL", "Commonwealth Edison (ComEd)", "Exelon", "Electric", "26-0215", "2026-11-05", None, 204.8, None, None, None, None, "Settled",
   "Yearly true-up of 2025 costs under the multi-year rate plan, not a full rate case. ComEd had asked for more than $230M.", "Citizens Utility Board report, Nov 13, 2026", "https://www.citizensutilityboard.org/blog/2026/11/13/comed-receives-204-8-million-reconciliation-rate-hike/")
for _u, _d in [("Brooklyn Union Gas (KEDNY, National Grid)", "23-G-0225 (2026 rate freeze)"), ("KeySpan Gas East (KEDLI, National Grid)", "23-G-0226 (2026 rate freeze)")]:
    pr("NY", _u, "National Grid", "Gas", _d, "2026-11-19", None, 0.0, None, None, None, None, "Not stated",
       "Extends the 2024 plan's rates for a year, to Mar 31, 2028. A bill surcharge of 2% to 3% is planned after that.", "States Newsroom report, Nov 20, 2026", "https://www.newsfromthestates.com/node/439375")
    D[-1].update(filed="2026-05-29", fsrc=dict(filed=("National Grid news release, May 29, 2026", "https://www.nationalgrid.com/news/national-grid-seeks-freeze-gas-delivery-rates-customers-new-york-city-and-long-island")))
_xd = ("Exelon presentation, Q3 2026", "https://investors.exeloncorp.com/static-files/88efb612-4b9f-411f-a70f-2cf3506493ac")
_xn = "Date is when the new rates began."
pr("DE", "Delmarva Power & Light (Delaware)", "Exelon", "Electric", "22-0897", "2024-04-24", None, 27.8, None, 9.6, None, 50.5, "Not stated", _xn, *_xd)
pr("DE", "Delmarva Power & Light (Delaware gas)", "Exelon", "Gas", "24-1044", "2026-01-01", None, 21.5, None, 9.6, None, 50.51, "Not stated", _xn, *_xd)

# Batch 10, collected Dec 23, 2026: Texas, North Carolina, California and New York decisions, all read from the commission orders themselves.
_px = "https://interchange.puc.texas.gov/Documents/"
def _tx(u, h, k, date, q, a, rr, ar, re_, ae, note, doc, filed, dt, outcome="Settled", **kw):
    pr("TX", u, h, "Electric", "PUCT " + k, date, q, a, rr, ar, re_, ae, outcome, note, "PUCT order, Docket %s, %s" % (k, dt), _px + doc, "order")
    D[-1].update(filed=filed, **kw)
_af = "% ROE was agreed only for the allowance on funds used during construction, so it is not shown as the allowed ROE."
_tx("Oncor Electric Delivery", "Sempra", "46957", "2017-10-13", 317.0, None, None, 9.8, None, 42.5,
    "New rates set revenues at $4.332B, about 3.4% more, and $198.8M less than Oncor's original request. Asked amount is approximate. The order was tied to a swap of assets with Sharyland Utilities.",
    "46957_452_957944.PDF", "2017-03-17", "Oct 13, 2017", appr_ror=7.44, appr_cod=5.7, appr_rb=10991.993, rb_basis="with the Sharyland assets")
_tx("Southwestern Electric Power (Texas)", "American Electric Power", "46449", "2018-03-19", 69.0, 50.001, None, 9.6, 48.46, 48.46,
    "Date and figures are from the order on rehearing; the first order was signed Jan 11, 2018. The case was mainly about paying for environmental upgrades at coal plants.",
    "46449_825_973078.PDF", "2016-12-16", "Mar 19, 2018 (rehearing)", "Fully litigated", appr_ror=7.18, req_cod=4.90, appr_cod=4.90,
    roe_why="The commission said its cash flow and risk premium results supported 9.60% and that this fit the company's business and regulatory risk.")
_tx("El Paso Electric (Texas)", "El Paso Electric", "46831", "2017-12-18", 42.547, 14.5, None, 9.65, None, 48.348, None,
    "46831_839_964694.PDF", "2017-02-13", "Dec 18, 2017", appr_ror=7.725, appr_cod=5.922)
_tx("El Paso Electric (Texas)", "El Paso Electric", "44941", "2016-08-25", 71.484, 37.0, None, None, None, None,
    "A further $3.7M a year was granted for the company's share of the Four Corners power plant. A 9.7" + _af,
    "44941_766_908135.PDF", "2015-08-10", "Aug 25, 2016")
_tx("Southwestern Public Service (Xcel)", "Xcel Energy", "45524", "2017-01-26", 71.9, 35.25, None, None, None, None,
    "The ask was later lowered to $61.5M. A 9.6" + _af, "45524_542_927175.PDF", "2016-02-16", "Jan 26, 2017")
_tx("Southwestern Public Service (Xcel)", "Xcel Energy", "47527", "2018-12-10", 80.95, 0.0, None, None, None, None,
    "The settlement left base rates unchanged. The ask fell to $69.2M after an update, then to $37.5M after the 2017 federal tax cut and $32.0M on rebuttal. A 9.5" + _af,
    "47527_719_1001583.PDF", "2017-08-21", "Dec 10, 2018")
_tx("Southwestern Public Service (Xcel)", "Xcel Energy", "49831", "2020-08-27", 141.285, 88.0, None, None, None, 54.62,
    "The net increase is $73.2M once a transmission charge is reset to zero. A 9.45" + _af,
    "49831_799_1082982.PDF", "2019-08-08", "Aug 27, 2020", appr_ror=7.13)
_tx("Texas-New Mexico Power", "PNM Resources", "48401", "2018-12-20", 31.3, 10.0, None, 9.65, None, 45.0, None,
    "48401_368_1002914.PDF", "2018-05-30", "Dec 20, 2018", appr_ror=7.89, appr_cod=6.44)
_tx("Texas-New Mexico Power", "TXNM Energy", "58964", "2026-07-30", 34.0, 4.5, 10.4, 9.65, 47.54, 45.0,
    "Asked and granted amounts are approximate.", "58964_621_1669787.PDF", "2025-11-14", "Jul 30, 2026", appr_ror=7.40, appr_cod=5.56)
_tx("Entergy Texas", "Entergy", "48371", "2018-12-20", 117.5, 53.2, 10.65, 9.65, 50.9, 50.9,
    "The increase takes in amounts already collected through two riders, which reset to zero. Customers also got back $185.2M through a separate tax credit rider after the 2017 federal tax cut.",
    "48371_439_1002938.PDF", "2018-05-15", "Dec 20, 2018", req_ror=8.23, appr_ror=7.73, req_cod=5.73, appr_cod=5.73)

_nc = "https://www.ncuc.gov/documents/orders%d.pdf"
pr("NC", "Dominion Energy North Carolina", "Dominion Energy", "Electric", "E-22, Sub 532", "2016-12-22", 51.073, 25.79, 10.5, 9.9, 53.36, 51.75, "Settled",
   "Net of a cut in fuel rates: $34.7M more in base rates, $8.9M less for fuel.", "NCUC orders and decisions, 2016 (page 298)", _nc % 2016, "order")
D[-1].update(filed="2016-03-31", req_ror=7.88, appr_ror=7.367, req_cod=4.889, appr_rb=1040.035, rb_basis="North Carolina retail, original cost")
pr("NC", "Dominion Energy North Carolina", "Dominion Energy", "Electric", "E-22, Sub 562", "2020-02-24", 26.958, None, 10.75, 9.75, 53.01, 52.0, "Partly settled",
   "The ask was later lowered to $24.9M. The order decided coal ash costs that the settlement left open.", "NCUC orders and decisions, 2020 (page 382)", _nc % 2020, "order")
D[-1].update(filed="2019-03-29", req_ror=7.79, appr_ror=7.20, req_cod=4.451, appr_cod=4.442)
pr("NC", "Public Service Co. of North Carolina", "SCANA", "Gas", "G-5, Sub 565", "2016-10-28", 41.583, 19.054, 10.6, 9.7, 53.5, 52.0, "Settled",
   None, "NCUC orders and decisions, 2016 (page 622)", _nc % 2016, "order")
D[-1].update(filed="2016-03-31", req_ror=8.14, appr_ror=7.53, appr_cod=5.52)

_cp = "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/"
_c20 = [("Pacific Gas and Electric", "PG&E Corp.", "Electric", 12.0, 10.25, 52.0, 7.81, 5.16, "9.65% to 10.45%", 1),
        ("Southern California Edison", "Edison International", "Electric", 11.45, 10.3, 52.0, 7.68, 4.74, "9.8% to 10.6%", 1),
        ("San Diego Gas & Electric", "Sempra", "Electric", 12.38, 10.2, 56.0, 7.55, 4.59, "9.60% to 10.40%", 1),
        ("Southern California Gas", "Sempra", "Gas", 10.7, 10.05, 56.0, 7.30, 4.23, "9.40% to 10.30%", 0)]
for _u, _h, _s, _q, _a, _e, _r, _d, _rg, _w in _c20:
    pr("CA", _u, _h, _s, "A.19-04-014 et al. (D.19-12-056)", "2019-12-19", None, None, _q, _a, _e, 52.0, "Fully litigated",
       "Cost of capital decision for test year 2020 (not a revenue case).",
       "CPUC Decision 19-12-056", _cp + "M322/K633/322633896.PDF", "order")
    D[-1].update(filed="2019-04-22", appr_ror=_r, req_cod=_d, appr_cod=_d,
       roe_why="Set at the upper end of the commission's reasonable range of %s." % _rg + (" It refused a separate wildfire premium because a 2019 state law, AB 1054, had eased that risk." if _w else ""))
for _u, _h, _s, _a, _was in [("Pacific Gas and Electric", "PG&E Corp.", "Electric", 10.25, "10.40%"), ("Southern California Edison", "Edison International", "Electric", 10.3, "10.45%"),
                       ("San Diego Gas & Electric", "Sempra", "Electric", 10.2, "10.30%"), ("Southern California Gas", "Sempra", "Gas", 10.05, "10.10%")]:
    pr("CA", _u, _h, _s, "A.12-04-015 et al. (D.17-07-005)", "2017-07-13", None, None, None, _a, None, None, "Settled",
       "Cost of capital decision (not a revenue case). ROE cut from %s for 2018, as the utilities and consumer advocates jointly asked, in return for putting off the next full review by two years." % _was,
       "CPUC Decision 17-07-005", _cp + "M192/K079/192079690.PDF", "order")
    D[-1].update(filed="2017-02-07")
_sc = "ROE is set in the separate cost of capital case."
def _ca(u, h, s, k, date, q, a, rr, ar, re_, ae, outcome, note, dn, doc, filed, **kw):
    pr("CA", u, h, s, k, date, q, a, rr, ar, re_, ae, outcome, note, "CPUC Decision " + dn, _cp + doc, "order"); D[-1].update(filed=filed, **kw)
_ca("Pacific Gas and Electric", "PG&E Corp.", "Electric", "A.18-12-009 (2020 GRC)", "2020-12-03", 1058.0, 584.0, None, None, None, None, "Settled",
    "Electric and gas combined, test year 2020: $9.102B approved. The commission changed parts of the settlement. Further increases of $316M in 2021 and $364M in 2022. " + _sc,
    "20-12-005", "M354/K486/354486687.PDF", "2018-12-13", bill=13.44, bill_note="average home, electric and gas, from March 2021, including the 2021 increase and back-billing")
_ca("Pacific Gas and Electric", "PG&E Corp.", "Electric", "A.15-09-001 (2017 GRC)", "2017-05-11", 457.0, 88.0, None, None, None, None, "Settled",
    "Electric and gas combined, test year 2017. The ask was later lowered to $319M. Further increases of $444M in 2018 and $361M in 2019. " + _sc, "17-05-013", "M186/K836/186836115.pdf", "2015-09-01")
_ca("Pacific Gas and Electric (gas transmission)", "PG&E Corp.", "Gas", "A.17-11-009", "2019-09-12", None, None, None, None, None, None, "Fully litigated",
    "Gas transmission and storage only: $1.332B for 2019 against $1.48B asked and $1.3B then in effect. " + _sc, "19-09-025", "M314/K894/314894934.pdf", "2017-11-17", bill=0.68, bill_note="residential gas bill, 2019")
_ca("Southern California Edison", "Edison International", "Electric", "A.16-09-001 (2018 GRC)", "2019-05-16", 221.0, None, None, None, None, None, "Fully litigated",
    "Test year 2018: $5.117B approved. After the 2017 federal tax cut the final ask was $5.534B, a $22M cut from rates then in effect. Further increases of $335M in 2019 and $410M in 2020. " + _sc,
    "19-05-020", "M293/K008/293008003.PDF", "2016-09-01")
_sm = ("19-09-051", "M316/K704/316704666.PDF", "2017-10-06")
_ca("San Diego Gas & Electric", "Sempra", "Electric", "A.17-10-007 (2019 GRC)", "2019-09-26", 218.0, 107.378, None, None, None, None, "Fully litigated",
    "Electric and gas combined, test year 2019: $1.990B approved ($1.590B electric, $0.400B gas). Further increases of $134.2M in 2020 and $102.5M in 2021. " + _sc, *_sm,
    bill=1.10, bill_note="typical inland home, 500 kWh/month, electric only")
_ca("Southern California Gas", "Sempra", "Gas", "A.17-10-008 (2019 GRC)", "2019-09-26", 480.0, 314.356, None, None, None, None, "Fully litigated",
    "Test year 2019: $2.770B approved. Further increases of $219.5M in 2020 and $149.6M in 2021. " + _sc, *_sm, bill=3.98, bill_note="average home, 35 therms/month")
_s6 = ("16-06-054", "M164/K606/164606603.pdf", "2014-11-14")
_ca("San Diego Gas & Electric", "Sempra", "Electric", "A.14-11-003 (2016 GRC)", "2016-06-23", None, 50.0, None, None, None, None, "Settled",
    "Electric and gas combined, test year 2016: $1.791B approved against $1.895B in the final ask. Granted amount is the rise in base margin. " + _sc, *_s6)
_ca("Southern California Gas", "Sempra", "Gas", "A.14-11-004 (2016 GRC)", "2016-06-23", None, 138.801, None, None, None, None, "Settled",
    "Test year 2016: $2.204B approved against $2.331B in the final ask. Granted amount is the rise in base margin. " + _sc, *_s6)
_ca("Pacific Power (California)", "Berkshire Hathaway Energy", "Electric", "A.22-05-006", "2023-12-14", 27.9, 18.99, 10.5, 10.0, 52.25, 52.25, "Fully litigated",
    "The ask was later lowered to $21.9M.", "23-12-016", "M521/K538/521538754.PDF", "2022-05-05", req_ror=7.59, appr_ror=7.34, req_cod=4.41, appr_cod=4.41, bill=26.09, bill_note="average home, 850 kWh/month")
_ca("Pacific Power (California)", "Berkshire Hathaway Energy", "Electric", "A.18-04-002", "2020-02-06", 0.8, None, 10.6, 10.0, 51.96, 51.96, "Fully litigated",
    "Test year 2019: $71.95M approved, $6.6M less than asked.", "20-02-025", "M327/K565/327565618.PDF", "2018-04-12", req_cod=5.05, appr_cod=5.05)
_ca("Liberty Utilities (CalPeco Electric)", "Algonquin Power & Utilities", "Electric", "A.21-05-017", "2023-04-27", 35.681, None, 10.5, 10.0, 54.0, 52.5, "Partly settled",
    "Test year 2022: $136.8M approved against $151.1M asked. ROE was the one point left for the commission.", "23-04-043", "M507/K581/507581365.PDF", "2021-05-28", req_ror=7.42, bill=28.10, bill_note="average home, 669 kWh/month")
_ca("Liberty Utilities (CalPeco Electric)", "Algonquin Power & Utilities", "Electric", "A.18-12-001", "2020-08-27", 6.718, 1.89, 14.6, 10.0, 52.5, 52.5, "Fully litigated",
    "Test year 2019. The company first asked for a 10.3% ROE, then added 4.3 points for wildfire risk.", "20-08-030", "M346/K225/346225663.PDF", "2018-12-03", req_ror=10.05, appr_ror=7.63)
_ca("Bear Valley Electric Service", "American States Water", "Electric", "A.22-08-010", "2025-01-16", 10.5, None, 11.25, 10.0, 61.8, 57.0, "Settled",
    "Test year 2023: $45.3M agreed against $50.3M asked and $39.75M in 2022. Asked amount is approximate.", "25-01-007", "M555/K442/555442117.PDF", "2022-08-30", req_ror=9.05, appr_ror=8.07, req_cod=5.51, appr_cod=5.51)
_ca("Bear Valley Electric Service", "American States Water", "Electric", "A.17-05-004", "2019-08-15", None, -2.075, 11.0, 9.6, 57.0, 57.0, "Settled",
    "Test year 2018. Total revenues fell because supply costs dropped; base revenues rose from $20.9M to $22.5M.", "19-08-027", "M311/K496/311496182.PDF", "2017-05-01", appr_ror=8.31, appr_rb=47.227)
pr("NY", "Rochester Gas and Electric (RG&E gas)", "Avangrid", "Gas", "22-G-0320", "2023-10-12", 33.1, 18.2, None, 9.2, None, 48.0, "Settled",
   "Three-year plan: $18.2M, then $20.1M and $22.4M, smoothed over the three years.", "NY PSC order, Cases 22-E-0317 et al. (copy filed at the Texas PUC)", _px + "56211_263_1399022.PDF", "order")
D[-1].update(bill=5.29, bill_note="typical home, year 1, +4.6%")

# Batch 11, collected Dec 23, 2026. Florida, Indiana, Maryland and Georgia history plus Southwest Gas Nevada 2026. All rows rest on commission orders, releases or annual reports unless marked press.
_fl = "https://floridapsc.com/library/Orders/"
def _f(u, h, s, k, date, q, a, rr, ar, re_, ae, oc, note, no, path, filed, **kw):
    pr("FL", u, h, s, k, date, q, a, rr, ar, re_, ae, oc, note, "Florida PSC Order " + no, path if path.startswith("http") else _fl + path, "order")
    D[-1].update(filed=filed, **kw)
_inv = "share of investor capital"
_f("Peoples Gas System", "Emera", "Gas", "20230023-GU", "2023-12-27", 139.3, 117.84, 11.0, 10.15, 54.7, 54.7, "Fully litigated",
   "Granted amount includes $11.2M moved into base rates from the pipe replacement surcharge.", "PSC-2023-0388-FOF-GU", "2023/06755-2023.pdf", "2023-04-04",
   req_ror=7.42, appr_ror=7.02, req_cod=5.54, appr_cod=5.54, appr_rb=2357.328, eq_basis=_inv,
   roe_why="The commission lowered the ROE because the company carries more equity, and so less financial risk, than its peers, but weighed that against rising interest rates.")
_f("Florida City Gas", "NextEra Energy", "Gas", "20220069-GU", "2023-06-09", 29.0, 23.308, 10.75, 9.5, 59.6, 59.6, "Fully litigated",
   "The ask was later lowered to $28.3M. New money is $14.1M; the rest was already approved or moved in from a surcharge.", "PSC-2023-0177-FOF-GU", "2023/03568-2023.pdf", "2022-05-31",
   req_ror=7.09, req_cod=4.28, appr_cod=4.28, appr_rb=487.258, eq_basis=_inv,
   roe_why="The commission called 9.5% a middle ground between the models and recommendations of the company and the consumer side.")
_f("Florida City Gas", "Southern Company", "Gas", "20170179-GU", "2018-04-20", 19.3, 11.5, None, 10.19, None, 48.0, "Settled",
   "A further $3.8M was allowed once a liquefied natural gas facility was finished.", "PSC-2018-0190-FOF-GU", "2018/03112-2018.pdf", "2017-10-23")
_f("Florida Public Utilities (gas)", "Chesapeake Utilities", "Gas", "20220067-GU", "2023-03-15", 43.8, 36.909, 11.25, 10.25, 55.1, 55.1, "Fully litigated",
   "Four gas utilities merged into one. New money is $17.3M; the rest was moved into base rates from a pipe replacement surcharge. The ask was later lowered to $42.1M.", "PSC-2023-0103-FOF-GU",
   "https://floridapsc.com/library/filings/2023/02233-2023/02233-2023.pdf", "2022-05-24", appr_ror=5.97, req_cod=3.48, appr_cod=3.48, appr_rb=455.512, eq_basis=_inv,
   roe_why="The company's models ran high and the consumer advocate's ran low, so the commission chose a figure between their 11.25% and 9.25%.")
_f("Florida Public Utilities (electric)", "Chesapeake Utilities", "Electric", "20240099-EI", "2025-07-24", 12.593, 8.4, 11.3, 10.2, 50.04, 50.04, "Settled",
   "$7.4M from March 20, 2025, rising to $8.4M a year later. The settlement replaced a proposed order that consumers and local governments had contested.", "PSC-2025-0287-AS-EI", "2025/06830-2025.pdf", "2024-08-22")
_f("Tampa Electric", "Emera", "Electric", "20210034-EI", "2021-10-21", None, 191.0, None, 9.95, None, 54.0, "Settled",
   "Granted amount is for 2022: $123M in base rates and $68M in a new charge for retiring plants. Further increases of $90M in 2023 and $21M in 2024.", "PSC-2021-0423-S-EI",
   "https://www.psc.state.fl.us/library/filings/2021/12617-2021/12617-2021.pdf", "2021-04-09", eq_basis=_inv,
   fsrc={k: ("Tampa Electric 10-Q, third quarter 2021", "https://www.sec.gov/Archives/edgar/data/96271/000156459021055844/ck96271-10q_20210930.htm") for k in ("appr_rev", "appr_eq")})
_f("Tampa Electric", "Emera", "Electric", "20170210-EI", "2017-11-27", None, None, None, 10.25, None, 54.0, "Settled",
   "Extended the 2013 settlement through 2021. Base rates were frozen except for step increases tied to new solar plants.", "PSC-2017-0456-S-EI", "2017/10089-2017.pdf", "2017-09-27",
   eq_basis="used for the solar step increases")
_f("Gulf Power", "Southern Company", "Electric", "160186-EI", "2017-05-16", 106.8, 61.99, 11.0, 10.25, None, 52.5, "Settled",
   "Net increase of about $54.3M after a $7.7M credit on another part of the bill. Gulf Power has since become part of Florida Power & Light.", "PSC-17-0178-S-EI", "2017/04873-2017.pdf", "2016-10-12",
   eq_basis="maximum", fsrc={k: ("Florida PSC Order PSC-17-0099-PHO-EI", _fl + "2017/03543-2017.pdf") for k in ("req_rev", "req_roe")})
_f("Duke Energy Florida", "Duke Energy", "Electric", "20170183-EI", "2017-11-20", None, 67.0, None, 10.5, None, None, "Settled",
   "Granted amount is for 2019, with $67M more in each of 2020 and 2021. Separate step increases for a new gas plant and solar.", "PSC-2017-0451-AS-EU", "2017/09951-2017.pdf", None)

_ip = "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/%s/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=%s"
_all = "share of all capital, including zero-cost items"
def _i(u, h, s, c, date, q, a, rr, ar, ae, oc, note, url, filed, **kw):
    pr("IN", u, h, s, "Cause " + c, date, q, a, rr, ar, None, ae, oc, note, "IURC order, Cause " + c, url, "order")
    D[-1].update(filed=filed, **kw)
    if ae: D[-1].update(eq_basis=_all)
_i("AES Indiana", "AES Corp.", "Electric", "45029", "2018-10-31", 124.491, 43.877, 10.32, 9.99, 39.67, "Settled",
   "Then called Indianapolis Power & Light. The ask was lowered to $96.7M after the 2017 federal tax cut.", _ip % ("f29e360c-3fdd-e811-8145-1458d04e2938", "45029_ord_20181031142623112.pdf"),
   "2017-12-21", appr_ror=6.59, appr_cod=5.03, appr_rb=3339.565, bill=5.18, bill_note="average residential customer, per company testimony",
   fsrc={"bill": ("IURC press release, Oct 31, 2018", "https://www.in.gov/iurc/files/10312018_IURC-Issues-Order-in-IPL-Rate-Case.pdf")})
_r9 = ("IURC press release, Dec 4, 2019", "https://www.in.gov/iurc/files/IURC-Issues-Order-in-NIPSCO-Electric-Rate-Case-12.4.19.pdf")
_i("NIPSCO", "NiSource", "Electric", "45159", "2019-12-04", 111.4, 42.7, 10.8, 9.75, 47.85, "Settled",
   "The commission cut the settlement's 9.90% ROE, lowering its $46.6M increase by about $3.9M.", _ip % ("ac4c36e7-ae16-ea11-a997-001dd800b582", "45159%20ORDER%2020191204101716836.pdf"),
   "2018-10-31", appr_cod=4.97, appr_rb=4115.502, fsrc={"req_rev": _r9, "appr_rev": _r9},
   roe_why="A companion settlement tied the largest industrial customers to firm load. The commission said that made the company less risky and cut the agreed ROE by 0.15 points.")
_i("Indiana Michigan Power", "American Electric Power", "Electric", "45235", "2020-03-11", 172.0, 84.138, 10.5, 9.7, 37.55, "Fully litigated",
   "Amounts include changes in surcharges. The granted figure is before a phase-in credit.", _ip % ("4ed746b1-a863-ea11-a99f-001dd800951b", "45235_ORD_031120.pdf"),
   "2019-05-14", appr_ror=5.61, appr_cod=4.54, appr_rb=4896.42, rb_basis="Indiana share, original cost",
   roe_why="The commission's range was 9.50% to 10.00%. It went a little below the midpoint because a surcharge for regional grid costs lowers the company's risk.")
rel("IN", "Indiana Michigan Power", "American Electric Power", "Electric", "Cause 44967", "2018-05-30", 263.2, 96.8, None, None, None, None, "Settled",
    "The ask was lowered to $191.5M in January 2018 after the federal tax cut. ROE not stated in the release.", "IURC press release, May 30, 2018", "https://www.in.gov/iurc/files/IURC-Issues-Order-in-IM-Rate-Case-Release.pdf")
_i("NIPSCO (gas)", "NiSource", "Gas", "45621", "2022-07-27", 109.7, 71.8, 10.5, 9.85, 49.47, "Settled", "Two steps.",
   _ip % ("d6df5e2b-bc0d-ed11-82e3-001dd8041beb", "ord_45621_072722.pdf"), "2021-09-29", req_ror=6.87, appr_ror=6.55, appr_cod=4.52, appr_rb=2418.669)
_i("CenterPoint Energy Indiana North (gas)", "CenterPoint Energy", "Gas", "45468", "2021-11-17", 20.8, -5.967, 10.15, 9.8, 46.21, "Settled",
   "Formerly Vectren North. The company asked for an increase; the settlement cut rates.", "https://www.in.gov/iurc/files/ord_45468_111721.pdf", "2020-12-18", appr_ror=6.16, appr_cod=4.36, appr_rb=1610.799)
_i("CenterPoint Energy Indiana South (gas)", "CenterPoint Energy", "Gas", "45447", "2021-10-06", 28.5, 20.49, 10.15, 9.7, 45.74, "Settled",
   "Formerly Vectren South. Two steps.", _ip % ("3b6f518e-a426-ec11-b6e6-001dd802dae5", "ord_45447_100621.pdf"), "2020-10-30", appr_ror=5.78, appr_cod=3.59, appr_rb=469.328)

_md = "https://psc.maryland.gov/wp-content/uploads/"
def _m(u, h, s, k, date, q, a, rr, ar, re_, ae, oc, note, no, path, filed, **kw):
    pr("MD", u, h, s, "Case " + k, date, q, a, rr, ar, re_, ae, oc, note, no, _md + path, "order")
    D[-1].update(filed=filed, **kw)
_bp = ("MD PSC press release, Jun 3, 2016", _md + "BGE-9406-Order-Press-Release1_06032016.pdf")
_bo = ("MD PSC Order 87591", "Order-No.-87591-Case-No.-9406-BGE-Rate-Case.pdf", "2015-11-06")
_m("Baltimore Gas and Electric (electric)", "Exelon", "Electric", "9406", "2016-06-03", 115.6, 41.762, 10.6, 9.75, 51.9, 51.9, "Fully litigated",
   "The commission refused a separate surcharge for higher Baltimore City conduit fees. A July 2016 rehearing order added $2.4M.", *_bo, req_ror=7.74, appr_ror=7.28, req_cod=4.95, appr_rb=2915.925,
   bill=2.67, bill_note="average residential customer", fsrc={"bill": _bp})
_m("Baltimore Gas and Electric (gas)", "Exelon", "Gas", "9406 (gas)", "2016-06-03", 78.2, 47.776, 10.5, 9.65, 51.9, 51.9, "Fully litigated",
   "A July 2016 rehearing order added $0.1M.", *_bo, req_ror=7.69, appr_ror=7.23, req_cod=4.95, appr_rb=1225.25,
   bill=4.86, bill_note="average residential customer", fsrc={"bill": _bp})
_m("Potomac Electric Power (Pepco)", "Exelon", "Electric", "9418", "2016-11-15", 126.8, 52.535, 10.6, 9.55, 49.55, 49.55, "Fully litigated",
   "The ask was later lowered to $102.8M.", "MD PSC Order 87884", "Order-No.-87884-Case-No.-9418-Pepco-Rate-Case.pdf", "2016-04-19",
   req_ror=8.01, appr_ror=7.49, req_cod=5.48, appr_cod=5.48, appr_rb=1636.944, bill=6.96, bill_note="average residential customer, +4.76%",
   fsrc={k: ("MD PSC press release, Nov 15, 2016", _md + "Pepco-9418-Order-Press-Release_11152016-1.pdf") for k in ("req_rev", "bill")},
   roe_why="The commission cut the ROE because interest rates and the economy had improved since 2014 and the merger with Exelon made the company less risky.")
D[-1]["fsrc"]["roe_why"] = D[-1]["fsrc"]["req_rev"]
_m("Delmarva Power & Light (MD)", "Exelon", "Electric", "9424", "2017-02-15", 66.0, 38.268, 10.6, 9.6, None, None, "Fully litigated",
   "The ask was later lowered to about $57M. Changed a judge's proposed order.", "MD PSC Order 88033", "Order-No.-88033-Case-No.-9424-Delmarva-Power-Rate-Case.pdf", "2016-07-20",
   bill=10.84, bill_note="average residential customer, +7.36%",
   fsrc=dict({k: ("MD PSC press release, Feb 15, 2017", _md + "Delmarva-Power-9424-Order-release_02152017.pdf") for k in ("req_rev", "bill")}, filed=("MD PSC 2016 annual report", _md + "2016-MD-PSC-Annual-Report.pdf")),
   roe_why="The judge had proposed 9.48%. The commission agreed the ROE should fall from 9.81% but wanted a more gradual cut.")
_m("Potomac Edison (Maryland)", "FirstEnergy", "Electric", "9490", "2019-03-22", 19.691, 6.199, 10.8, 9.65, 52.82, 52.82, "Fully litigated",
   "The company's first rate case in 25 years. Its first filing asked for $19.2M.", "MD PSC Order 89072", "Order-No.-89072-Case-No.-9490-Potomac-Edison-Rate-Case-2.pdf", "2018-08-24",
   req_ror=7.75, appr_ror=7.15, req_cod=4.335, appr_cod=4.335, appr_rb=461.681, bill=2.13, bill_note="average residential customer")
_m("Washington Gas Light (Maryland)", "AltaGas", "Gas", "9481", "2018-12-11", 56.3, 28.602, 10.3, 9.7, None, None, "Fully litigated", None,
   "MD PSC Order 88944", "Order-No.-88944-Case-No.-9481-WGL-Rate-Case-1.pdf", "2018-05-15", req_ror=7.6, appr_ror=7.3, bill=4.08, bill_note="average residential customer, +5.69%")
def _ma(u, h, k, date, q, a, rr, ar, oc, note, yr, filed, **kw):
    _m(u, h, "Gas", k, date, q, a, rr, ar, None, None, oc, note, "MD PSC %s annual report" % yr, yr + "-MD-PSC-Annual-Report.pdf", filed, **kw)
_ma("Washington Gas Light (Maryland)", "AltaGas", "9605", "2019-09-30", 35.9, 27.0, 10.4, 9.7, "Settled", "Judge's proposed order approving the settlement; no one appealed and it became Order 89303.", "2019", "2019-04-22", req_ror=7.85)
_m("Washington Gas Light (Maryland)", "AltaGas", "Gas", "9651", "2021-04-09", 28.4, None, None, 9.7, None, None, "Fully litigated",
   "Affirmed in part and denied in part a judge's proposed order. In February 2022 a Baltimore court sent the decision back to the commission. Amount granted not stated in the order on appeal.",
   "MD PSC Order 89799", "Order-No.-89799-Case-No.-9651-WGL-Rate-Case-Order-on-Appeal.pdf", "2020-08-28",
   fsrc={k: ("MD PSC 2021 annual report", _md + "2021-MD-PSC-Annual-Report.pdf") for k in ("req_rev", "filed")})
_ma("Columbia Gas of Maryland", "NiSource", "9609", "2019-12-19", 3.65, None, 10.95, 9.6, "Fully litigated",
    "A judge proposed $1.8M; the commission then changed one part of that order, and the final amount is not stated.", "2019", "2019-05-22")
_ma("Columbia Gas of Maryland", "NiSource", "9480", "2018-11-21", 6.0, 3.7, 10.9, None, "Partly settled",
    "Settled except for environmental cleanup costs, which the commission allowed. ROE not stated.", "2018", "2018-04-13")
_ma("Columbia Gas of Maryland", "NiSource", "9644", "2020-10-07", 6.534, 3.3, 10.95, None, "Settled",
    "Judge's proposed order approving the settlement; no one appealed and it became Order 89665. ROE not stated.", "2020", "2020-05-15", req_ror=7.867)

_ga = "https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/"
_gr = ("Georgia PSC 2019 annual report", "https://psc.ga.gov/site/downloads/annual_reports/2019_GAPSC_Annual_Report.pdf")
pr("GA", "Georgia Power", "Southern Company", "Electric", "42516", "2019-12-17", 2200.0, 1770.0, 10.9, 10.5, 56.0, 56.0, "Partly settled",
   "Three-year totals for 2020 to 2022. The company and several customer groups settled most points; the commission set the ROE and equity share. Earnings band 9.5% to 12.0%.",
   "Georgia PSC order, Docket 42516", _ga + "179856/62308", "order")
D[-1].update(filed="2019-06-28", fsrc={"req_rev": _gr, "appr_rev": _gr},
   roe_why="Commission staff backed 9.2% and the company 10.9%. The commission said 10.5% would keep borrowing costs competitive while the company builds and meets environmental rules.")
pr("GA", "Atlanta Gas Light", "Southern Company", "Gas", "42315", "2019-12-19", 96.3, 65.3, 10.75, 10.25, 55.0, 56.0, "Not stated",
   "The ask was later lowered to $90.3M. Commission staff had argued for a $42M cut and a 9.0% ROE.", *_gr, "release")
_gn = ("Georgia PSC news release, Dec 19, 2019", "https://psc.ga.gov/site/assets/files/5058/news_release_agl_rate_case_vote_12-19-19.pdf")
D[-1].update(filed="2019-06-03", bill=2.54, bill_note="typical bill, company estimate", fsrc={"bill": _gn})

_sw = ("Southwest Gas Nevada rate page", "https://www.swgas.com/en/nevada-grc")
_se = ("Southwest Gas Holdings third-quarter 2026 release", "https://www.sec.gov/Archives/edgar/data/1692115/000169211526000119/swx110426-earningsrelease.htm")
pr("NV", "Southwest Gas (Nevada)", "Southwest Gas Holdings", "Gas", "26-03021", "2026-10-14", None, 47.8, 10.0, 9.5, None, 51.35, "Fully litigated",
   "Southern and northern Nevada together. Overall return is 7.02% on $1,781M of rate base in the south and 7.01% on $227M in the north. The company has asked the commission to reconsider about $50M of plant it left out.",
   "PUCN order, Docket 26-03021 (copy hosted by Southwest Gas)", "https://www.swgas.com/1409226881544/PUCN-Order-in-Southwest-Gas-Docket-No.-26-03021-.pdf", "order")
D[-1].update(filed="2026-03", bill=5.84, bill_note="average home, southern Nevada; $2.56 in northern Nevada", fsrc={"appr_rev": _sw, "bill": _sw, "note": _se},
   roe_why="The commission found its staff's 9.50% best supported and said the company's risk-based model results were inflated.")

# Batch 12, collected Dec 23, 2026. New Hampshire, Maine, DC, North Carolina, Florida, Indiana and Ohio, 2016-2025. Rows rest on commission orders or releases unless marked press.
_nh = "https://www.puc.nh.gov/regulatory/Orders/"
def _h(u, h, s, k, date, q, a, rr, ar, re_, ae, oc, note, no, path, filed, **kw):
    pr("NH", u, h, s, k, date, q, a, rr, ar, re_, ae, oc, note, "NH PUC Order " + no, _nh + path, "order")
    D[-1].update(filed=filed, **kw)
_h("Public Service Co. of New Hampshire (Eversource)", "Eversource Energy", "Electric", "DE 19-057", "2020-12-15", 69.254, 44.987, 10.4, 9.3, 54.85, 54.4, "Settled",
   "Up to three later step increases, capped at $11M, $18M and $9.3M. The commission took rate case costs out of the settled amount.", "26,433", "2020Orders/26433e.pdf", "2019-05-28",
   req_ror=7.62, appr_ror=6.87, req_cod=4.37, bill=1.82, bill_note="residential customer using 600 kWh, +1.6%",
   roe_why="The commission said 9.3% was within the range of returns it had recently approved and reflected a compromise among many parties.")
_gs = "Liberty Utilities (Granite State Electric)"
_h(_gs, "Algonquin Power & Utilities", "Electric", "DE 19-064", "2020-06-30", 5.683, 4.15, 10.0, 9.1, 55.0, 52.0, "Settled",
   "Later step increases were approved separately.", "26,376", "2020Orders/26376e.pdf", "2019-04-30", req_ror=8.19, req_cod=5.97)
_h(_gs, "Algonquin Power & Utilities", "Electric", "DE 16-383", "2017-04-12", 5.329, 3.75, 10.3, 9.4, 55.0, 50.0, "Settled",
   "A $2.5M step increase took effect the same day, with two more steps in 2018 and 2019.", "26,005", "2017orders/26005e.pdf", "2016-04-29",
   req_ror=8.32, appr_ror=7.64, req_cod=5.88, bill=5.41, bill_note="typical residential customer, +5.31%")
_h("Unitil Energy Systems", "Unitil Corp.", "Electric", "DE 16-384", "2017-04-20", 6.26, 4.109, 10.3, 9.5, None, 50.97, "Settled",
   "A $0.9M step increase took effect the same day, with two more steps in 2018 and 2019.", "26,007", "2017orders/26007e.pdf", "2016-04-29",
   appr_ror=8.34, appr_cod=7.15)
_h("Northern Utilities (New Hampshire)", "Unitil Corp.", "Gas", "DG 17-070", "2018-05-02", 4.728, 2.603, 10.3, 9.5, None, None, "Settled",
   "After savings from the 2017 federal tax cut, the net increase was $0.9M. A $2.3M step increase took effect May 1, 2018.", "26,129", "2018orders/26129g.pdf", "2017-06-05", req_ror=8.3)
_h("Northern Utilities (New Hampshire)", "Unitil Corp.", "Gas", "DG 21-104", "2022-07-20", 7.783, 6.091, 10.3, 9.3, 52.47, 52.0, "Settled",
   "The commission approved the settlement in part and voiced concern about its ROE, equity share and debt cost.", "26,650", "2022orders/Documents/26-650.pdf", "2021-08-02",
   req_ror=7.75, appr_ror=7.2, appr_cod=4.93)
_h("Liberty Utilities (EnergyNorth Natural Gas)", "Algonquin Power & Utilities", "Gas", "DG 17-048", "2018-04-27", 13.749, 8.06, 10.3, 9.3, 50.0, None, "Fully litigated",
   "The commission rejected a settlement and set its own figures. A step increase of about $4.7M and a $2.4M tax cut credit took effect the same day.", "26,122", "2018orders/26122g.pdf", "2017-04-28",
   req_ror=7.36, appr_ror=6.8,
   roe_why="The commission trimmed the settlement's 9.4% by 0.1 point because separating revenue from sales volumes shields the company from weather swings.")
pr("NH", _gs, "Algonquin Power & Utilities", "Electric", "DE 23-039", "2025-04-24", 15.487, None, 10.35, 9.1, 55.0, 52.0, "Settled",
   "Approved in Order 28,135, which we could not open; figures are from the settlement it approved. The settlement sets $53.4M in yearly base revenue but gives no dollar increase.",
   "Settlement agreement, DE 23-039", "https://puc.nh.gov/Regulatory/Docketbk/2023/23-039/LETTERS-MEMOS-TARIFFS/23-039-2024-11-18-GSEC-SETTLEMENT-AGREEMENT.PDF")
D[-1].update(filed="2023-05-05", appr_ror=7.708, appr_cod=6.199, appr_rb=182.1, fsrc={"date": ("NH PUC Order 28,162", "https://new-hampshire.libertyutilities.com/uploads/25-039-2025-06-27-nhpuc-order-28162%20.pdf")})

# Maine
_nm = "Northern Utilities (Maine)"
pr("ME", _nm, "Unitil Corp.", "Gas", "2017-00065", "2018-02-28", 5.981, -0.087, 10.3, 9.5, 51.7, 50.0, "Fully litigated",
   "The commission found that savings from the 2017 federal tax cut outweighed the increase. The ask had been lowered to $3.5M for the same reason.", "Maine PUC order, Feb 28, 2018 (SEC copy)",
   "https://www.sec.gov/Archives/edgar/data/755001/000119312518072247/d547378dex991.htm", "order")
D[-1].update(filed="2017-05-31", appr_ror=7.53, req_cod=6.16, appr_cod=5.55)
_n8 = ("Unitil 8-K, Apr 7, 2020", "https://www.sec.gov/Archives/edgar/data/755001/000119312520100003/d913633d8k.htm")
pr("ME", _nm, "Unitil Corp.", "Gas", "2019-00092", "2020-03-26", 7.033, 3.605, None, 9.5, None, 50.0, "Fully litigated",
   "Issued in two parts, on March 26 and April 1, 2020.", "Maine PUC order, Part II (SEC copy)", "https://sec.gov/Archives/edgar/data/755001/000119312520100003/d913633dex992.htm", "order")
D[-1].update(req_ror=8.15, fsrc={k: _n8 for k in ("appr_roe", "appr_eq", "date")})
_op = ("Maine Public Advocate annual report, 2022-2023", "https://www.maine.gov/meopa/sites/maine.gov.meopa/files/inline-files/OPA%20Annual%20Report_2022-2023_0.pdf")
pr("ME", _nm, "Unitil Corp.", "Gas", "2023-00051", "2023-09-20", 11.757, 7.6, None, 9.35, None, 52.01, "Settled", "",
   "Unitil 10-K, regulatory note", "https://app.edgar.tools/companies/UTL/disclosures/commitments-contingencies")
D[-1].update(filed="2023-05-01", appr_ror=7.22, fsrc={"req_rev": _op, "filed": _op})
pr("ME", "Versant Power", "Enmax", "Electric", "2022-00255", "2023-05-31", 33.5, 15.1, 9.35, None, None, None, "Settled",
   "Granted amount is the first step, on July 1, 2023. A second step of the same size followed in January 2024.", _op[0], _op[1], "release")
D[-1].update(filed="2022-10-03", bill=5.0, bill_note="residential customer using 500 kWh, first step",
   fsrc={"date": ("Maine Public, May 31, 2023", "https://www.mainepublic.org/business-and-economy/2023-05-31/maine-utilities-commission-approves-versant-rate-hike")})
pr("ME", "Versant Power (formerly Emera Maine)", "Emera", "Electric", "2017-00198", "2018-06-28", 10.0, 4.5, None, 9.35, None, None, "Fully litigated", "",
   "Maine PUC 2018 annual report", "https://www.maine.gov/mpuc/sites/maine.gov.mpuc/files/inline-files/2018AnnualReportFinalReport4-Submitted-February2019.pdf", "release")
D[-1].update(filed="2017-10-02")
_em = ("Emera 2016 annual filing (40-F)", "https://www.sec.gov/Archives/edgar/data/0001127248/000119312517076922/d360590dex992.htm")
pr("ME", "Versant Power (formerly Emera Maine)", "Emera", "Electric", "2015-00360", "2016-12-21", 7.0, 3.0, None, 9.0, None, 49.0, "Fully litigated",
   "Dollar figures are rounded in the source. The date is when new rates began.", "Maine Public, Dec 15, 2016", "https://www.mainepublic.org/business-and-economy/2016-12-15/puc-slashes-emeras-proposed-electricity-rate-increase")
_e6 = ("Maine PUC 2016 annual report", "https://www.maine.gov/mpuc/sites/maine.gov.mpuc/files/inline-files/2016AnnualReportFinalJanuary192017-Submitted-February2017.pdf")
D[-1].update(filed="2016-03-21", bill=1.10, bill_note="typical monthly bill, company estimate",
   roe_why="The commission set a lower ROE partly because of management shortcomings.",
   fsrc={"date": _em, "appr_roe": _em, "appr_eq": _em, "filed": _e6, "docket": _e6, "roe_why": _e6})

# Washington, DC
_wg = "Washington Gas Light (DC)"
pr("DC", _wg, "WGL Holdings", "Gas", "FC 1137", "2017-03-01", 17.408, 8.51, 10.25, 9.25, None, None, "Fully litigated",
   "Order 18712. The return rests on an adjusted capital structure.", "DC PSC open meeting script, Mar 1, 2017", "https://dcpsc.org/getmedia/ae13fde7-1e9e-4bae-af97-46b48e077997/OpenMeetingScriptcl_01Mar17.aspx", "release")
D[-1].update(filed="2016-02-26", req_ror=8.23, appr_ror=7.57, appr_rb=255.674)
pr("DC", _wg, "AltaGas", "Gas", "FC 1162", "2021-02-24", 35.2, 19.5, None, 9.25, None, 52.1, "Settled",
   "The ask included $9.1M already collected through a pipe replacement surcharge.", "DC PSC Order 20705",
   "https://edocket.dcpsc.org/apis/api/filing/download?attachId=112475&guidFileName=34453791-4d22-42cf-bf68-4a18004c6ba4.pdf", "order")
D[-1].update(appr_ror=7.05, appr_cod=4.66, bill=5.25, bill_note="average residential heating customer",
   fsrc={k: ("DC PSC release, Feb 25, 2021", "https://dcpsc.org/Newsroom/Press-Releases/DCPSC-Approves-Settlement-Agreement-Limiting-Rate.aspx") for k in ("bill",)})
_ag = ("AltaGas 2023 results, Mar 8, 2024", "https://boereport.com/2024/03/08/altagas-reports-fourth-quarter-and-full-year-2023-results")
_o9 = ("DC PSC Order 21942", "https://edocket.dcpsc.org/apis/api/Filing/download?attachId=198365&guidFileName=05a44819-296c-47d4-a783-e11ff430bd78.pdf")
pr("DC", _wg, "AltaGas", "Gas", "FC 1169", "2023-12-22", 53.0, 24.6, None, 9.65, None, 52.0, "Fully litigated",
   "Order 21939. Includes $4.7M moved into base rates from a pipe replacement surcharge.", "DC PSC case page", "https://dcpsc.org/Newsroom/HotTopics/Rate-Case-Applications/FC1169.aspx", "release")
D[-1].update(filed="2022-04-04", bill=7.63, bill_note="average residential heating customer, +7.9%", fsrc={"date": _o9, "filed": _o9, "appr_roe": _ag, "appr_eq": _ag})

# North Carolina
_ps = ("NC Public Staff 2019 annual report", "https://publicstaff.nc.gov/media/305/open")
pr("NC", "Piedmont Natural Gas (North Carolina)", "Duke Energy", "Gas", "G-9, Sub 743", "2019-10-31", 83.0, 82.82, 10.6, 9.7, None, 52.0, "Settled",
   "Phased in: $28.1M in the first year, $64.8M in the second, then $82.8M. The net figures reflect credits for federal and state tax cuts.", _ps[0], _ps[1], "release")
D[-1].update(filed="2019-04-01", appr_cod=4.41)
_rr = ("NC Public Staff table of approved returns", "https://publicstaff.nc.gov/economic-research/approved-rate-return")
_p1 = ("NC Public Staff 2021 annual report", "https://publicstaff.nc.gov/public-staffs-2021-annual-reportpdf/open")
pr("NC", "Piedmont Natural Gas (North Carolina)", "Duke Energy", "Gas", "G-9, Sub 781", "2022-01-06", 109.0, 67.0, 10.25, 9.6, None, 51.6, "Settled",
   "The ask was later lowered to $97M. Part of the increase depended on finishing a gas storage plant and a pipeline project.", _p1[0], _p1[1], "release")
D[-1].update(filed="2021-03-22", appr_ror=6.9, appr_cod=4.08, fsrc=dict({k: _rr for k in ("appr_eq", "appr_ror", "appr_cod")},
   appr_rev=("Duke Energy 10-Q, third quarter 2021", "https://sec.gov/Archives/edgar/data/78460/000132616021000231/R11.htm")))
pr("NC", "Public Service Co. of North Carolina", "Dominion Energy", "Gas", "G-5, Sub 632", "2022-01-21", 53.145, 29.464, None, 9.6, None, 51.6, "Settled", "", _p1[0], _p1[1], "release")
D[-1].update(filed="2021-04-01", appr_ror=7.07, appr_cod=4.48)

# Florida
_fs = ("Settlement text (SEC copy)", "https://www.sec.gov/Archives/edgar/data/37634/000075330816000426/stipulationandsettlement.htm")
pr("FL", "Florida Power & Light", "NextEra Energy", "Electric", "160021-EI", "2016-12-15", 866.0, 400.0, None, 10.55, None, None, "Settled",
   "Both figures are for 2017. The company also won $211M more in 2018 and $200M when a new gas plant opened. It had asked for $262M and $209M.", "Florida PSC Order PSC-16-0560-AS-EI",
   "https://www.floridapsc.com/library/FILINGS/2017/00538-2017/00538-2017.pdf", "order")
D[-1].update(filed="2016-03-15", fsrc={"req_rev": _fs})
_ph = ("Florida PSC Order PSC-2020-0394-PHO-GU", "https://www.floridapsc.com/library/Orders/2020/11383-2020.pdf")
pr("FL", "Peoples Gas System", "Emera", "Gas", "20200051-GU", "2020-12-10", 61.7, 58.0, 10.75, 9.9, 54.7, None, "Settled",
   "First base rate increase in 12 years. The ask is net of $23.6M moved in from a pipe replacement surcharge; the source for the $58M does not say whether that is included.", "Florida PSC Order PSC-2023-0388-FOF-GU",
   "https://floridapsc.com/library/Orders/2023/06755-2023.pdf", "order")
D[-1].update(filed="2020-06-08", bill=2.48, bill_note="residential customer using 100 to 249 therms a year",
   fsrc={"req_rev": _ph, "req_roe": _ph, "req_eq": _ph, "filed": _ph,
         "date": ("Florida PSC Order PSC-2020-0507-TRF-GU", "https://floridapsc.com/library/Orders/2020/13625-2020.pdf"),
         "bill": ("Peoples Gas release, 2020", "https://peoplesgas.com/mediacenter/2020/Regulators-approve-TECO-Peoples-Gas-settlement-for-customer-rates")})

# Indiana
pr("IN", "AES Indiana", "AES Corp.", "Electric", "Cause 44576", "2016-03-16", 67.8, 29.6, None, 9.85, None, None, "Fully litigated",
   "Then called Indianapolis Power & Light. A correction a week later put the increase at nearly $31M. Decided with a review of its downtown network.", "IURC press release, Mar 16, 2016",
   "https://www.in.gov/iurc/files/IPL_Release_Final_3_16_161.pdf", "release")
D[-1].update(fsrc={"appr_roe": ("IURC order, Cause 45253", "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/7b316e6f-1bba-ea11-a812-001dd8018831/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=45253%20ORDER%20062920.pdf")},
   roe_why="Later commission orders say this ROE included a cut meant to push the company to improve its management.")
_n4 = ("IURC order, Cause 45621", "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/d6df5e2b-bc0d-ed11-82e3-001dd8041beb/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_45621_072722.pdf")
pr("IN", "NIPSCO (gas)", "NiSource", "Gas", "Cause 44988", "2018-09-19", None, 107.3, 10.7, 9.85, None, None, "Settled",
   "Phased in over three steps to January 2020. The settlement took $48.9M off the original ask.", "Indiana consumer counselor release, Sep 20, 2018", "https://events.in.gov/event/nipsco-gas-rate-settlement-approved", "release")
D[-1].update(filed="2017-09-27", fsrc={"date": _n4, "filed": _n4, "appr_rev": ("NiSource 2018 results", "https://www.sec.gov/Archives/edgar/data/1111711/000111171119000006/ni-ex991_20181231.htm")})

# Ohio
_eo = ("East Ohio Gas financial statements, second quarter 2025", "https://www.enbridge.com/~/media/Enb/Documents/Investor-Relations/Enbridge-Ohio-Gas/EOG_2025_Q2_financials.pdf?rev=070c4f1b5f734079bb4c80ea6dad18d1&hash=5C1BEECB89AA07A1E9BF01B809303D8B")
pr("OH", "Enbridge Gas Ohio", "Enbridge", "Gas", "23-894-GA-AIR", "2025-06-26", 212.0, -26.3, 10.4, 9.79, None, None, "Fully litigated",
   "Formerly Dominion Energy Ohio. On rehearing in August 2025 the cut was reduced to $14.3M. A new case is pending.", "PUCO release, Jun 26, 2025", "https://content.govdelivery.com/accounts/OHPUC/bulletins/3e6d116", "release")
D[-1].update(filed="2023-10-31", appr_ror=6.6, fsrc={k: _eo for k in ("req_rev", "req_roe", "appr_roe")})

# Batch 13, collected Dec 23, 2026. Washington, Oregon, Idaho, Arizona, Utah and Wisconsin, 2016-2026. Rows rest on commission orders or releases unless marked press.
_tx = "https://interchange.puc.texas.gov/Documents/56211_263_%s.PDF"
_wu = "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=%s&year=%s&docketNumber=%s"
_id = "https://puc.idaho.gov/Fileroom/PublicFiles/"
_oo = "https://apps.puc.state.or.us/orders/%sords/%s.pdf"

# Arizona
pr("AZ", "UNS Electric", "Fortis", "Electric", "E-04204A-22-0251", "2024-01-30", 15.7, 9.764, 10.25, 9.75, 53.72, 53.72, "Fully litigated",
   "Non-fuel revenue; the ask was later cut to $12.4M. No extra return on the fair value increment.", "ACC Decision 79277 (copy filed at the Texas PUC)", _tx % "1398999", "order")
D[-1].update(filed="2022-11-18", appr_ror=7.18, req_cod=4.19, appr_cod=4.19, appr_rb=388.2, rb_basis="original cost; fair value is $568.8M",
   fsrc={k: ("ACC Decision 79277, first part (copy filed at the Texas PUC)", _tx % "1398998") for k in ("req_rev", "req_roe", "filed")},
   roe_why="The commission set 9.75% because its new system reliability charge lowers the company's risk and its credit rating is already higher than those of similar utilities.")

# Idaho
_ai = "Avista Utilities (Idaho)"; _ag = "Avista Utilities (Idaho gas)"
_rm = "Rocky Mountain Power (Idaho)"
pr("ID", _rm, "Berkshire Hathaway Energy", "Electric", "PAC-E-21-07", "2021-12-30", 19.0, 8.0, 10.2, None, None, None, "Settled",
   "The settlement did not set a specific ROE. Base rates rose 2.9%.", "Idaho PUC Order 35277 (copy filed at the Texas PUC)", _tx % "1399001", "order")
D[-1].update(filed="2021-05-27")
pr("ID", _rm, "Berkshire Hathaway Energy", "Electric", "PAC-E-24-04", "2025-01-31", 92.4, 57.94, 10.3, None, None, None, "Settled",
   "The settlement did not set a specific ROE. A lower power cost charge cut the net increase to $25.4M (7.4%).", "Idaho PUC Order 36452", _id + "ELEC/PAC/PACE2404/OrdNotc/20250131Final_Order_No_36452.pdf", "order")
D[-1].update(filed="2024-05-31", appr_ror=7.25)
_o23 = ("Idaho PUC Order 35909", _id + "GAS/AVU/AVUG2301/OrdNotc/20230831Final_Order_35909.pdf")
pr("ID", _ai, "Avista Corp.", "Electric", "AVU-E-23-01", "2023-08-31", 37.5, 22.134, 10.25, 9.4, None, 50.0, "Settled",
   "First of two steps. The second, $4.3M, took effect on Sept 1, 2024; the company had asked for $13.2M.", *_o23, "order")
D[-1].update(filed="2023-02-01", appr_ror=7.19, appr_cod=4.97)
pr("ID", _ag, "Avista Corp.", "Gas", "AVU-G-23-01", "2023-08-31", 2.8, 1.252, 10.25, 9.4, None, 50.0, "Settled",
   "First of two steps. The second, on Sept 1, 2024, was only $3,000.", *_o23, "order")
D[-1].update(filed="2023-02-01", appr_ror=7.19, appr_cod=4.97)
_s21 = ("Settlement approved by Idaho PUC Order 35156", _id + "ELEC/AVU/AVUE2101/Company/20210614Stipulation and Settlement.pdf".replace(" ", "%20"))
_d21 = ("Idaho PUC Order 35169", _id + "ELEC/AVU/AVUE2101/OrdNotc/20210920Final_Order_No_35169.pdf")
for _u1, _sv, _dk, _q, _a, _n in [(_ai, "Electric", "AVU-E-21-01", 24.8, 10.6, "First of two steps. The second, $8.0M, took effect on Sept 1, 2022."),
                                  (_ag, "Gas", "AVU-G-21-01", 0.052, -1.6, "First of two steps. The second, a $0.9M increase, took effect on Sept 1, 2022.")]:
    pr("ID", _u1, "Avista Corp.", _sv, _dk, "2021-09-01", _q, _a, None, 9.4, None, 50.0, "Settled", _n, *_s21, "order")
    D[-1].update(filed="2021-01-29", appr_ror=7.05, appr_cod=4.7, fsrc={"date": _d21, "outcome": _d21},
                 bill=0.49 if _sv == "Electric" else -2.30, bill_note="residential customer using %s, first step" % ("892 kWh" if _sv == "Electric" else "63 therms"))
    D[-1]["fsrc"]["bill"] = ("Idaho PUC news release, Sept 8, 2021", _id + "GAS/AVU/AVUG2101/Staff/20210908News%20Release.pdf")
_r19 = ("Idaho PUC news release, Nov 29, 2019", "https://puc.webstg.idaho.gov/Fileroom/PublicFiles/Press/191129PUC%20Approves%20Settlement.pdf")
pr("ID", _ai, "Avista Corp.", "Electric", "AVU-E-19-04", "2019-11-29", 5.255, -7.188, 9.9, 9.5, None, 50.0, "Settled", "Electric rates only; no gas change was requested.",
   "Settlement approved by Idaho PUC Order 34499", _id + "ELEC/AVU/AVUE1904/Company/20191015Stipulation%20and%20Settlement.pdf", "order")
D[-1].update(filed="2019-06-10", appr_ror=7.35, appr_cod=5.2, bill=-0.86, bill_note="residential customer using 900 kWh", fsrc={"req_roe": _r19, "bill": _r19,
   "date": ("Idaho PUC Order 34507", _id + "ELEC/AVU/AVUE1904/OrdNotc/20191216final_order_no_34507.pdf")})
_o17 = ("Idaho PUC Order 33953", _id + "GAS/AVU/AVUG1701/OrdNotc/20171228final_order_no_33953.pdf")
pr("ID", _ai, "Avista Corp.", "Electric", "AVU-E-17-01", "2017-12-28", 18.6, 12.9, 9.9, 9.5, None, 50.0, "Settled",
   "First of two steps. The second, $4.5M, took effect on Jan 1, 2019; the company had asked for $9.9M.", *_o17, "order")
D[-1].update(filed="2017-06-09", appr_ror=7.61, appr_cod=5.72)
pr("ID", _ag, "Avista Corp.", "Gas", "AVU-G-17-01", "2017-12-28", 3.5, 1.2, 9.9, 9.5, None, 50.0, "Settled",
   "First of two steps. The second, $1.1M, took effect on Jan 1, 2019; the company had asked for $2.1M.", *_o17, "order")
D[-1].update(filed="2017-06-09", appr_ror=7.61, appr_cod=5.72)
_ig = "Intermountain Gas"
pr("ID", _ig, "MDU Resources", "Gas", "INT-G-16-02", "2017-04-28", 10.2, 4.119, 9.9, 9.5, None, 50.0, "Fully litigated", "The ask was lowered to about $9.4M at the hearing.",
   "Idaho PUC Order 33757", "https://puc.idaho.gov/fileroom/PublicFiles/gas/INT/INTG1602/ordnotc/20170428FINAL_ORDER_NO_33757.PDF", "order")
D[-1].update(filed="2016-08-12", req_ror=7.42, appr_ror=7.3, appr_cod=4.94, req_rb=236.926, appr_rb=235.527,
   roe_why="The commission found 9.0% to 9.9% supported by the evidence and chose 9.5% to protect credit ratings while balancing customer costs.")
pr("ID", _ig, "MDU Resources", "Gas", "INT-G-22-07", "2023-06-30", 11.3, 3.05, 10.3, 9.5, None, None, "Settled", "",
   "Idaho PUC Order 35836", _id + "GAS/INT/INTG2207/OrdNotc/20230630Final_Order_No_35836.pdf", "order")
D[-1].update(filed="2022-12-01", req_ror=7.37, appr_rb=385.289)
_n25 = ("Idaho PUC Order 36824 (settlement terms)", _id + "GAS/INT/INTG2502/OrdNotc/20251030Notice_of_Proposed_Settlement_Order_No_36824.pdf")
_i25 = ("Idaho PUC Order 36639", _id + "GAS/INT/INTG2502/OrdNotc/20250613Notice_of_Application_Order_No_36639.pdf")
rel("ID", _ig, "MDU Resources", "Gas", "INT-G-25-02", "2025-12-30", 26.5, 13.0, None, 9.5, None, 50.0, "Settled", "Approved in Order 36889; dollar and return figures are from the settlement it approved.",
   "Idaho PUC news release, Dec 31, 2025", _id + "Press/20251231Intermountain%20Gas%201231%20Release.pdf.pdf")
D[-1].update(filed="2025-05-30", req_ror=7.86, appr_ror=7.23, appr_cod=4.956, appr_rb=524.773, bill=2.45, bill_note="average residential customer, +6.02%",
   fsrc={**{k: _n25 for k in ("appr_rev", "appr_roe", "appr_eq", "appr_ror", "appr_cod", "appr_rb")}, **{k: _i25 for k in ("req_rev", "req_ror", "filed")}})
pr("ID", "Idaho Power", "IDACORP", "Electric", "IPC-E-24-07", "2024-12-31", 99.293, 50.605, None, None, None, None, "Fully litigated", "A limited case covering mainly new plant and labor costs; it did not reset the ROE.",
   "Idaho PUC Order 36438", _id + "ELEC/IPC/IPCE2407/OrdNotc/20241231Final_Order_No_36438.pdf", "order")
D[-1].update(filed="2024-05-31")

# Washington
_ps = ("WA UTC Order 08, Docket UE-190529", _wu % (5926, 2019, 190529))
_pn = "A correction order on July 31, 2020 raised the granted amount slightly. Most of the increase was offset at first to ease the effect of COVID-19."
_pw = "The commission found 8.9% to 9.5% reasonable and moved down gradually from 9.5%, noting that other Washington utilities had recently received 9.4%."
for _sv, _dk, _q, _a in [("Electric", "UE-190529", 140.0, 29.5), ("Gas", "UG-190530", 65.5, 36.5)]:
    pr("WA", "Puget Sound Energy", "Puget Energy", _sv, _dk, "2020-07-08", _q, _a, 9.8, 9.4, 48.5, 48.5, "Fully litigated", _pn, *_ps, "order")
    D[-1].update(filed="2019-06-20", req_ror=7.62, appr_ror=7.39, appr_cod=5.51, roe_why=_pw)
_p7 = ("WA UTC Order 08, Docket UE-170033", "https://earthjustice.org/wp-content/uploads/ue-170033_ug-170034-final-order-08.pdf")
for _sv, _dk, _q, _a in [("Electric", "UE-170033", 86.694, 20.0), ("Gas", "UG-170034", -22.323, -35.0)]:
    pr("WA", "Puget Sound Energy", "Puget Energy", _sv, _dk, "2017-12-05", _q, _a, 9.8, 9.5, 48.5, 48.5, "Partly settled",
       "Granted amount is rounded in the order. " + ("The ask was later lowered to $57.9M." if _sv == "Electric" else "The company later proposed a larger cut of $29.4M."), *_p7, "order")
    D[-1].update(filed="2017-01-13", req_ror=7.74, appr_ror=7.6)
_a1 = ("WA UTC news release, Sept 27, 2021", "https://utc.wa.gov/news/2021/state-regulators-maintain-current-rates-avista-customers")
_a1c = ("Avista news release, Sept 28, 2021", "https://investor.avistacorp.com/node/25586")
for _sv, _dk, _q, _a in [("Electric", "UE-200900", 44.2, 13.6), ("Gas", "UG-200901", 12.8, 8.1)]:
    rel("WA", "Avista Utilities", "Avista Corp.", _sv, _dk, "2021-09-27", _q, _a, None, 9.4, None, 48.5, "Partly settled", "Tax credits offset the increase, so bills did not rise.", *_a1)
    D[-1].update(appr_ror=7.12, fsrc={k: _a1c for k in ("appr_roe", "appr_eq", "appr_ror")})
_a0 = ("WA UTC news release, Mar 25, 2020", "https://utc.wa.gov/news/2020/state-regulators-fast-track-51-million-refunds-keep-avista-customer-rates-steady")
_a0c = ("Avista news release on the settlement, Nov 21, 2019", "https://investor.avistacorp.com/node/22011")
for _sv, _dk, _a in [("Electric", "UE-190334", 28.5), ("Gas", "UG-190335", 8.0)]:
    rel("WA", "Avista Utilities", "Avista Corp.", _sv, _dk, "2020-03-25", None, _a, None, 9.4, None, 48.5, "Partly settled",
        "Refunds kept electric rates flat in the first year." if _sv == "Electric" else "Refunds offset more than half of the increase.", *_a0)
    D[-1].update(appr_ror=7.21, fsrc={k: _a0c for k in ("appr_roe", "appr_eq", "appr_ror")})
_a7 = ("WA UTC Order 07, Docket UE-170485", _wu % (1814, 2017, 170485))
for _sv, _dk, _q, _a, _t in [("Electric", "UE-170485", 61.4, 10.8, 81.8), ("Gas", "UG-170486", 8.3, -2.1, 14.2)]:
    pr("WA", "Avista Utilities", "Avista Corp.", _sv, _dk, "2018-04-26", _q, _a, 9.9, 9.5, 50.0, 48.5, "Partly settled",
       "The commission rejected a three-year rate plan that would have raised $%.1fM in total; the ask shown is the first year." % _t, *_a7, "order")
    D[-1].update(filed="2017-05-26", req_ror=7.76, appr_ror=7.5, req_cod=5.62, appr_cod=5.62)
_cg = "Cascade Natural Gas"
pr("WA", _cg, "MDU Resources", "Gas", "UG-210755", "2022-08-23", 13.7, 7.2, 9.4, 9.4, None, 47.0, "Settled",
   "The parties had settled at $10.7M. The commission cut the equity share and other costs before approving it.", "WA UTC Order 09, Docket UG-210755", _wu % (685, 2021, 210755), "order")
D[-1].update(filed="2021-09-30", appr_ror=6.85, appr_cod=4.59, bill=1.51, bill_note="residential customer using 54 therms",
   fsrc={"bill": ("WA UTC news release, Aug 23, 2022", "https://utc.wa.gov/news/2022/state-regulators-conditionally-approve-cascade-natural-gas-settlement-revenue-increase")})
pr("WA", _cg, "MDU Resources", "Gas", "UG-200568", "2021-05-18", 13.8, -0.39, 10.3, 9.4, 50.4, 49.1, "Fully litigated", "The ask was lowered to $7.4M and a 9.8% ROE in rebuttal.",
   "WA UTC Order 05, Docket UG-200568", _wu % (1072, 2020, 200568), "order")
D[-1].update(filed="2020-06-19", appr_ror=6.95, req_cod=4.745, bill=-0.08, bill_note="residential customer using 58 therms",
   roe_why="The commission leaned on the discounted cash flow results and set aside another model whose results varied too widely.",
   fsrc={"bill": ("WA UTC news release, May 18, 2021", "https://utc.wa.gov/news/2021/utc-orders-slight-rate-decrease-cascade-natural-gas-customers")})
rel("WA", _cg, "MDU Resources", "Gas", "UG-190210", "2020-02-03", 12.7, 6.5, None, None, None, None, "Settled", "ROE not stated in the release.",
   "WA UTC news release, Feb 3, 2020", "https://utc.wa.gov/news/2020/utc-approves-new-rates-cascade-natural-gas-customers")
D[-1].update(filed="2019-03-29", req_ror=7.7, appr_ror=7.2, bill=1.45, bill_note="residential customer using 57 therms",
   fsrc={"filed": ("WA UTC docket UG-190210", "https://utc.wa.gov/casedocket/2019/190210")})
_nw = "NW Natural (Washington)"
pr("WA", _nw, "NW Natural Holdings", "Gas", "UG-250610", "2026-07-29", 25.6, 20.1, 10.1, 9.5, 51.0, 50.0, "Settled",
   "First year of three. Two more increases follow in Aug 2027 and Aug 2028. The commission took a pilot heating project out of rates.", "WA UTC Order 05, Docket UG-250610", _wu % (1497, 2025, 250610), "order")
D[-1].update(filed="2025-08-29", req_ror=7.505, appr_ror=7.15, req_cod=4.79, appr_cod=4.806, appr_rb=328.0, bill=12.81, bill_note="residential customer using 54 therms, first year",
   fsrc={"appr_rb": ("NW Natural Holdings second quarter 2026 release", "https://www.businesswire.com/news/home/20260805536560/en/"),
         "bill": ("WA UTC news release, July 29, 2026", "https://www.utc.wa.gov/news/2026/state-regulators-approve-nw-natural-gas-multi-year-rate-plan-conditions")})
pr("WA", _nw, "NW Natural Holdings", "Gas", "UG-200994", "2021-10-21", 6.3, 5.0, 9.4, None, 49.0, None, "Settled",
   "First of two steps; the second was capped at $3.0M. The settlement did not disclose an ROE.", "WA UTC Order 05, Docket UG-200994", _wu % (582, 2020, 200994), "order")
D[-1].update(filed="2020-12-18", req_ror=6.913, appr_ror=6.814, bill=2.89, bill_note="residential customer using 57 therms, first step",
   fsrc={"bill": ("WA UTC news release, Oct 21, 2021", "https://utc.wa.gov/news/2021/northwest-natural-customer-rates-increasing-nov-1")})
rel("WA", "Pacific Power (PacifiCorp)", "Berkshire Hathaway Energy", "Electric", "UE-191024", "2020-12-14", 11.0, -4.15, None, 9.5, None, None, "Settled", "Savings from the 2017 federal tax cut account for part of the decrease.",
   "WA UTC news release, Dec 14, 2020", "https://utc.wa.gov/news/2020/pacificorp-settlements-decrease-customer-rates")
D[-1].update(bill=-0.55, bill_note="residential customer using 1,200 kWh",
   fsrc={"appr_roe": ("WA UTC Order 08, Docket UE-230172 (copy filed at the Texas PUC)", _tx % "1399029")})

# Oregon
_no = "NW Natural"; _nh8 = "https://www.sec.gov/Archives/edgar/data/"
pr("OR", _no, "NW Natural Holdings", "Gas", "UG 344", "2018-10-26", 40.38, 23.4, 10.0, 9.4, 50.0, 50.0, "Partly settled", "Granted amount is rounded in the order.", "Oregon PUC Order 18-419", _oo % ("2018", "18-419"), "order")
D[-1].update(filed="2017-12-29", req_ror=7.62, appr_ror=7.317, req_cod=5.233, appr_cod=5.233)
pr("OR", _no, "NW Natural Holdings", "Gas", "UG 388", "2020-10-16", 71.4, 45.8, 10.0, 9.4, None, 50.0, "Settled", "A further $3.15M covers a new state business tax.", "Oregon PUC Order 20-364", _oo % ("2020", "20-364"), "order")
D[-1].update(filed="2019-12-30", appr_ror=6.965, appr_cod=4.529)
pr("OR", _no, "NW Natural Holdings", "Gas", "UG 435", "2022-10-24", None, 62.65, None, 9.4, None, 50.0, "Settled", "",
   "NW Natural Holdings 8-K, Oct 24, 2022", _nh8 + "1733998/000173399822000042/nwn-20221024.htm")
_r22 = ("Oregon PUC news release, Oct 27, 2022", "https://www.oregon.gov/puc/news-events/Documents/PR-202222.pdf")
D[-1].update(filed="2021-12-17", appr_ror=6.836, appr_rb=1770, rb_basis="average, rounded", fsrc={"docket": _r22})
pr("OR", _no, "NW Natural Holdings", "Gas", "UG 490", "2024-10-25", 154.9, 93.3, None, 9.4, None, 50.0, "Partly settled", "The ask included $34.0M for updated depreciation.",
   "NW Natural Holdings 8-K, Oct 25, 2024", _nh8 + "0000073020/000173399824000118/nwn-20241025.htm")
D[-1].update(filed="2023-12-29", appr_ror=7.056, appr_cod=4.712, appr_rb=2090, rb_basis="average, rounded",
   fsrc={"docket": ("Oregon PUC news release, Oct 30, 2024", "https://oregon.gov/puc/news-events/Documents/PR-202422.pdf")})
_r25 = ("Oregon PUC news release, Oct 29, 2025", "https://www.oregon.gov/puc/news-events/Documents/PR-202514.pdf")
_q25 = ("NW Natural Holdings third quarter 2025 release", _nh8 + "1733998/000173399825000174/a2025q3ex991pressreleasedo.htm")
rel("OR", _no, "NW Natural Holdings", "Gas", "UG 520", "2025-10-24", 59.4, 24.74, None, 9.5, None, 50.0, "Settled", "The company reported the same decision as $20.7M over current rates.", *_r25)
D[-1].update(appr_ror=7.12, appr_rb=2300, rb_basis="rounded", bill=4.38, bill_note="typical residential customer, including gas costs and other filings",
   fsrc={k: _q25 for k in ("date", "appr_roe", "appr_eq", "appr_ror", "appr_rb")})
_pg = "Portland General Electric"
pr("OR", _pg, "Portland General Electric", "Electric", "UE 335", "2018-12-14", 85.9, 8.96, None, 9.5, None, 50.0, "Partly settled",
   "The commission first estimated $32.7M; an updated sales forecast brought it down to $8.96M.", "Oregon PUC Order 18-464", _oo % ("2018", "18-464"), "order")
D[-1].update(filed="2018-02-15", appr_cod=5.1)
pr("OR", _pg, "Portland General Electric", "Electric", "UE 319", "2017-12-18", 99.9, 15.9, 9.75, 9.5, 50.0, 50.0, "Settled", "", "Oregon PUC Order 17-511", _oo % ("2017", "17-511"), "order")
D[-1].update(filed="2017-02-28", req_cod=5.17)
_pc = "Pacific Power (PacifiCorp)"
rel("OR", _pc, "Berkshire Hathaway Energy", "Electric", "UE 374", "2020-12-18", 78.0, -20.9, 10.2, 9.5, None, None, "Fully litigated", "The ask was later lowered to $46.3M. Power costs were cut separately.",
   "Oregon PUC news release, Dec 18, 2020", "https://www.oregon.gov/puc/news-events/Documents/PR-202025.pdf")
_bl = ("Energy News Digest, Dec 23, 2020", "https://energynewsdigest.blogspot.com/2020/12/oregon-regulators-turn-pacificorp-rate.html")
D[-1].update(fsrc={"req_roe": _bl, "appr_roe": _bl})
rel("OR", _pc, "Berkshire Hathaway Energy", "Electric", "UE 399", "2022-12-29", 84.4, 46.7, None, None, None, None, "Not stated", "Date is that of the release. ROE not stated in it. Higher power costs were added separately.",
   "Oregon PUC news release, Dec 29, 2022", "https://oregon.gov/puc/news-events/Documents/PR-202226.pdf")
_ao = "Avista Utilities (Oregon)"
def _av(dk, date, q, a, rr, ar, no, y, filed, oc="Settled", note="", **kw):
    pr("OR", _ao, "Avista Corp.", "Gas", dk, date, q, a, rr, ar, 50.0, 50.0, oc, note, "Oregon PUC Order " + no, _oo % (y, no), "order")
    D[-1].update(filed=filed, **kw)
_av("UG 461", "2023-10-26", 10.991, 6.944, 10.25, 9.5, "23-384", "2023", "2023-03-01", req_ror=7.59, appr_ror=7.235, req_cod=4.92, appr_cod=4.969, appr_rb=340.336, note="Granted amount is the increase in billed revenue.")
_av("UG 433", "2022-08-02", 3.774, 1.6, 9.9, 9.4, "22-291", "2022", "2021-10-22", req_ror=7.35, appr_ror=7.05, req_cod=4.8, appr_cod=4.7, appr_rb=315.957, note="After tax credits, bills fell 1.1% overall.")
_av("UG 366", "2019-10-08", 6.677, 3.616, 9.9, 9.4, "19-331", "2019", "2019-03-15", req_ror=7.55, appr_ror=7.24, req_cod=5.2, appr_cod=5.07, req_rb=287.338, appr_rb=283.14)
_av("UG 288", "2016-02-29", 8.557, 4.46, 9.9, 9.4, "16-109", "2016", "2015-05-01", oc="Partly settled", req_ror=7.72, appr_ror=7.46, req_cod=5.53, appr_cod=5.515, note="Decided in Order 16-076; the March 15, 2016 order linked here gives the reasons.")
_av("UG 325", "2017-09-13", 8.539, 3.5, 9.9, 9.4, "17-344", "2017", "2016-11-30", req_ror=7.83, appr_ror=7.35, req_cod=5.75, appr_cod=5.3, req_rb=243.424, appr_rb=229.932,
    note="Took effect in two steps, $2.6M in October and $0.9M in November 2017.", fsrc={"note": ("Avista news release, Sept 22, 2017", "https://investor.avistacorp.com/node/19941")})
pr("OR", "Cascade Natural Gas (Oregon)", "MDU Resources", "Gas", "UG 390", "2021-01-06", 4.508, 3.23, 9.4, 9.4, 50.0, 50.0, "Settled", "", "Oregon PUC Order 21-001", _oo % ("2021", "21-001"), "order")
D[-1].update(filed="2020-03-31", req_ror=7.075, appr_ror=7.071, req_cod=4.75, appr_cod=4.741, req_rb=132.614, appr_rb=130.095)

# Utah
pr("UT", "Enbridge Gas Utah (formerly Dominion Energy Utah)", "Enbridge", "Gas", "19-057-02", "2020-02-25", 19.25, 2.68, 10.5, 9.5, 55.0, 55.0, "Fully litigated", "The ask was lowered to $17.2M by the hearing.",
   "Utah PSC Report and Order, Feb 25, 2020", "https://pscdocs.utah.gov/gas/19docs/1905702/3122301905702rao2-25-2020.pdf", "order")
D[-1].update(filed="2019-07-01", appr_ror=7.178, req_cod=4.34, appr_cod=4.34,
   roe_why="The commission lowered the prior 9.85% by 0.35 point, weighing the federal tax cut and approval of a gas storage plant that reduces the company's risk.")

# Wisconsin
_w1 = ("PSC of Wisconsin final decision on reopening, Dec 20, 2023", "https://accel.wisconsinpublicservice.com/company/wi_tariffs/wpsc-electric-final-order.pdf")
pr("WI", "Wisconsin Public Service", "WEC Energy Group", "Electric", "6690-UR-127 (2024 reopener)", "2023-12-20", None, -32.8, None, 9.8, None, None, "Fully litigated",
   "Wisconsin retail share; the total company cut was $36.7M, driven by lower fuel costs. The company had proposed a total company cut of $28.3M.", *_w1, "order")
D[-1].update(filed="2023-05-15", appr_ror=7.55)
_w2 = ("Wisconsin Public Service 10-K, 2022", "https://sec.gov/Archives/edgar/data/107833/000010781523000104/wps-20221231.htm")
for _u1, _sv, _dk in [("Wisconsin Public Service", "Electric", "6690-UR-127"), ("Wisconsin Public Service (gas)", "Gas", "6690-UR-127 (gas)")]:
    pr("WI", _u1, "WEC Energy Group", _sv, _dk, "2022-12-22", None, None, None, 9.8, None, 53.0, "Not stated", "Set 2023 rates. The dollar increase is not given in the sources we could open.", *_w2)
    D[-1].update(filed="2022-04-28", fsrc={k: _w1 for k in ("date", "docket", "filed")})
pr("WI", "Wisconsin Electric Power (We Energies)", "WEC Energy Group", "Electric", "5-UR-109", "2019-12-19", None, None, None, 10.0, None, 52.5, "Settled", "Set 2020 and 2021 rates. The dollar increase is not given in the sources we could open.",
   "PSC of Wisconsin financing order 6630-ET-101 (SEC copy)", "https://www.sec.gov/Archives/edgar/data/107815/000110465921005731/tm213205d2_ex99-1.htm", "order")
D[-1].update(filed="2019-03", appr_cod=4.49, fsrc={k: ("WEC Energy Group 8-K, Aug 26, 2019", "https://www.sec.gov/Archives/edgar/data/783325/000010781519000272/form8-k8262019.htm") for k in ("appr_eq", "filed")})

# Batch 14, collected Dec 23, 2026. Michigan and Minnesota, 2016-2026. Rows rest on commission orders, releases or reports unless marked press.
_mp = "https://www.michigan.gov/mpsc/commission/news-releases/"
_lo = "https://adms.apps.lara.state.mi.us/Mpsc/ViewCommissionOrderDocument/%s"
_mm = "https://adms.apps.lara.state.mi.us/Mpsc/ViewMeetingMinutesDocument/%s"
_ar17 = ("MPSC 2017 annual report", "https://www.michigan.gov/documents/mpsc/MPSC_Annual_Report_with_Cover_Letter_2017_Final_616391_7.pdf")
_dt = "https://www.sec.gov/Archives/edgar/data/936340/"
_ce17 = ("Consumers Energy 2017 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000110465918009493/R11.htm")
_ce18 = ("Consumers Energy 2018 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000081115619000003/R11.htm")
_ce20 = ("Consumers Energy 2020 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000081115621000016/R11.htm")
_all = lambda s, *k: {x: s for x in k}

# Michigan: DTE
_s = ("DTE summary of the MPSC order, Case U-18014 (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/28385/000093634017000028/ratecaseu18014draftsummary.htm")
pr("MI", "DTE Electric", "DTE Energy", "Electric", "U-18014", "2017-01-31", 344.0, 184.336, 10.5, 10.1, 50.0, 50.0, "Fully litigated",
   "The company had put a $245M increase into effect in August 2016. Its request was $325M by the end of the case.", *_ar17, "release")
D[-1].update(req_rb=14482.0, appr_rb=14244.0, rb_basis="excludes renewable energy plants", fsrc=_all(_s, "req_roe", "appr_roe", "req_eq", "appr_eq", "req_rb", "appr_rb"))
pr("MI", "DTE Electric", "DTE Energy", "Electric", "U-18255", "2018-04-18", 231.0, 65.0, 10.5, 10.0, 51.0, 50.0, "Fully litigated",
   "The request was $212M by the end of the case.", "DTE summary of the MPSC order, Case U-18255 (8-K exhibit)", _dt + "000093634018000117/ratecaseu-18255ordersummar.htm")
D[-1].update(req_rb=15391.0, appr_rb=15259.0)
_s = ("DTE summary of the MPSC order, Case U-20162 (8-K exhibit)", _dt + "000093634019000145/u-20162ratecaseirordersumm.htm")
pr("MI", "DTE Electric", "DTE Energy", "Electric", "U-20162", "2019-05-02", 328.0, 125.097, 10.5, 10.0, 51.0, 50.0, "Fully litigated",
   "A $148M tax credit to customers ended at the same time. The request was $249M by the end of the case.", "MPSC order of July 2, 2019, Case U-20162 (rehearing)", _lo % "25131", "order")
D[-1].update(filed="2018-07-06", req_rb=17200.0, appr_rb=17000.0, rb_basis="rounded by the company", fsrc=_all(_s, "req_roe", "appr_roe", "req_eq", "appr_eq", "req_rb", "appr_rb"))
_s = ("DTE investor presentation, 2020 (8-K exhibit)", _dt + "000093634020000156/ubseuropendrpresentation.htm")
pr("MI", "DTE Electric", "DTE Energy", "Electric", "U-20561", "2020-05-08", 351.0, 188.285, 10.5, 9.9, 50.0, 50.0, "Fully litigated",
   "", "MPSC news release, May 8, 2020, reprinted by Michigan Environmental News", "https://mi-environmental-news.blogspot.com/2020/05/mpsc-decision-on-dtes-rate-case.html")
D[-1].update(filed="2019-07", appr_ror=5.46, bill=3.93, bill_note="residential customer using 500 kWh, +4.7%", fsrc=dict(_all(_s, "req_roe", "req_eq", "filed"),
   date=("DTE Electric 8-K, May 2020", _dt + "000093634020000186/a8-kelectricrateorder2.htm")))
pr("MI", "DTE Gas", "DTE Energy", "Gas", "U-17999", "2016-12-09", 183.0, 122.3, 10.75, 10.1, None, 52.0, "Fully litigated",
   "$41M of the increase replaced an existing surcharge, so customers paid about $81M more.", "DTE summary of the MPSC order, Case U-17999 (8-K exhibit)", _dt + "000093634016000444/ratecaseu17999finalsummary.htm")
D[-1].update(appr_rb=3715.0)
pr("MI", "DTE Gas", "DTE Energy", "Gas", "U-18999", "2018-09-13", 85.0, 9.0, 10.5, 10.0, None, 52.0, "Fully litigated",
   "The 2017 federal tax cut lowered the request to $38M during the case.", "DTE summary of the MPSC order, Case U-18999 (8-K exhibit)", _dt + "000093634018000213/u-18999gasratecaseirorders.htm")
D[-1].update(appr_rb=4200.0, rb_basis="rounded by the company")
_s = ("DTE summary of its filing, Case U-20642 (8-K exhibit)", _dt + "000093634019000279/u-20642gasratecaseinit.htm")
pr("MI", "DTE Gas", "DTE Energy", "Gas", "U-20642", "2020-08-20", 204.0, 110.0, 10.5, 9.9, 52.0, None, "Settled",
   "An existing surcharge moved into base rates, so customers paid $51M more.", "DTE Gas quarterly report, Sept 30, 2020 (8-K exhibit)", _dt + "000093634020000264/dtegas-exhibit991x93020.htm")
_n = ("WWJ Newsradio, Aug 20, 2020", "https://www.audacy.com/wwjnewsradio/articles/news/rate-hike-for-dte-gas-customers-takes-effect-oct-1")
D[-1].update(filed="2019-11-25", req_rb=5100.0, rb_basis="rounded by the company", bill=2.97, bill_note="residential customer using 100 ccf, +3.9%",
   fsrc=dict(_all(_s, "req_eq", "req_rb"), date=_n, bill=_n))

# Michigan: Consumers Energy
_s = ("MPSC release on Case U-17990, reprinted by RealEstateRama", "https://michigan.realestaterama.com/mpsc-authorizes-consumers-energy-to-increase-rates-ID01887.html")
pr("MI", "Consumers Energy", "CMS Energy", "Electric", "U-17990", "2017-02-28", 225.0, 113.277, 10.7, 10.1, None, 52.87, "Fully litigated",
   "The company had put a $170M increase into effect in September 2016 and refunded the difference.", *_ar17, "release")
D[-1].update(filed="2016-03", appr_ror=5.94, eq_basis="share of permanent capital", fsrc=dict(_all(_s, "appr_roe", "appr_eq", "appr_ror"), **_all(_ce17, "req_roe", "filed")))
pr("MI", "Consumers Energy", "CMS Energy", "Gas", "U-18124", "2017-07-31", 90.483, 29.211, 10.6, 10.1, None, None, "Fully litigated",
   "Plus $18M a year in 2018 and 2019 for pipeline investment.", *_ar17, "release")
D[-1].update(filed="2016-08", fsrc=_all(_ce17, "req_roe", "appr_roe", "filed"))
pr("MI", "Consumers Energy", "CMS Energy", "Electric", "U-18322", "2018-03-29", 173.0, 66.0, 10.5, 10.0, None, None, "Fully litigated",
   "Raised to $72M on rehearing in June 2018. The request was cut to $148M during the case.", *_ce18)
D[-1].update(filed="2017-03", fsrc=dict(date=("MPSC proposal for decision, Case U-20697", "https://adms.apps.lara.state.mi.us/Mpsc/ViewProposalForDecisionsDocument/283")))
pr("MI", "Consumers Energy", "CMS Energy", "Gas", "U-18424", "2018-08-28", 178.0, 11.0, 10.5, 10.0, None, None, "Settled",
   "The 2017 federal tax cut lowered the request to $60M during the case. A $49M tax credit ended at the same time.", *_ce18)
D[-1].update(filed="2017-10", fsrc=dict(date=("MPSC meeting minutes, Aug 28, 2018", _mm % "211")))
pr("MI", "Consumers Energy", "CMS Energy", "Electric", "U-20134", "2019-01-09", 58.0, -24.0, 10.75, 10.0, None, None, "Settled",
   "A $113M tax credit ended at the same time, so customers paid $89M more.", *_ce18)
D[-1].update(filed="2018-05-14", fsrc=_all(("MPSC order of May 19, 2020, Case U-20134", _lo % "25533"), "date", "filed"))
pr("MI", "Consumers Energy", "CMS Energy", "Gas", "U-20322", "2019-09-26", 229.0, 143.531, 10.75, 9.9, None, None, "Fully litigated",
   "The request was cut to $204M during the case.", "MPSC corrected order, Case U-20322", _lo % "25295", "order")
D[-1].update(filed="2018-11", fsrc=_all(("Consumers Energy management report for 2019, on MarketScreener", "https://www.marketscreener.com/CMS-ENERGY-CORPORATION-12117/news/CMS-Energy-CONSUMERS-ENERGY-CO-Management-s-Discussion-and-Analysis-of-Financial-Condition-and-Res-29952508/"), "req_rev", "req_roe", "appr_roe", "filed"))
pr("MI", "Consumers Energy", "CMS Energy", "Gas", "U-20650", "2020-09-10", 245.0, 144.0, 10.5, 9.9, None, None, "Settled",
   "The request was cut to $229M during the case.", "MPSC order, Case U-20650", _lo % "25627", "order")
D[-1].update(filed="2019-12-16", fsrc=_all(_ce20, "req_roe", "appr_roe"))
pr("MI", "Consumers Energy", "CMS Energy", "Electric", "U-20697", "2020-12-17", 244.0, 90.0, 10.5, 9.9, None, None, "Fully litigated",
   "After a $36M tax refund to customers. The request was cut to $230M during the case.", *_ce20)
D[-1].update(filed="2020-02-27", fsrc=dict(date=("MPSC meeting minutes, Dec 17, 2020", _mm % "261"),
   filed=("MPSC proposal for decision, Case U-20697", "https://adms.apps.lara.state.mi.us/Mpsc/ViewProposalForDecisionsDocument/283")))

# Michigan: others
_a18 = ("AEP 2018 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/6879/000000490419000009/R12.htm")
pr("MI", "Indiana Michigan Power", "American Electric Power", "Electric", "U-18370", "2018-04-12", 61.4, 49.118, 10.6, 9.9, None, None, "Fully litigated",
   "AEP's annual report puts the request at $52M.", "Renewable Energy World, Apr 12, 2018", "https://www.renewableenergyworld.com/?p=8079813000")
D[-1].update(filed="2017-05-15", fsrc=_all(_a18, "req_roe", "appr_roe"))
pr("MI", "Indiana Michigan Power", "American Electric Power", "Electric", "U-20359", "2020-01-23", None, 36.4, None, 9.86, None, None, "Settled",
   "", "AEP 2019 annual report", "https://docs.aep.com/docs/investors/AnnualReportsProxies/docs/19annrep/2019AnnualReportAppendixAtoProxy.pdf")
D[-1].update(filed="2019-06", fsrc=dict(date=("MPSC meeting minutes, Jan 23, 2020", _mm % "242"), filed=("Daily Energy Insider, Jan 27, 2020", "https://dailyenergyinsider.com/?p=23981"),
   outcome=("Daily Energy Insider, Jan 27, 2020", "https://dailyenergyinsider.com/?p=23981")))
_up = "Upper Peninsula Power"
pr("MI", _up, "Axium Infrastructure", "Electric", "U-17895", "2016-09-08", 6.681312, 4.647975, None, 10.0, None, 55.3, "Not stated",
   "", "MPSC release, reprinted by RealEstateRama, Sept 19, 2016", "https://michigan.realestaterama.com/mpsc-approves-upper-peninsula-power-company-electric-rate-increase-customers-to-see-refund-ID01711.html")
D[-1].update(appr_ror=7.47)
pr("MI", _up, "Axium Infrastructure", "Electric", "U-20276", "2019-05-23", 10.0, 1.8, None, None, None, None, "Settled",
   "The request was \"nearly $10 million.\" Residential base rates fell 4.5%.", "Michigan Attorney General release, May 23, 2019",
   "https://www.michigan.gov/ag/news/press-releases/2019/05/23/ag-nessel-reverses-rate-increase-trend-for-michigan-utility-customers")
D[-1].update(filed="2018-09", fsrc=dict(date=("MPSC meeting minutes, May 23, 2019", _mm % "229")))
_r = ("MPSC news release, Sept 26, 2024", _mp + "2024/09/26/commission-approves-rate-case-settlement-agreements-for-upper-peninsula-power-co")
pr("MI", _up, "Axium Infrastructure", "Electric", "U-21555", "2024-09-26", 16.9, 9.0, None, 9.86, None, 50.0, "Settled", "", *_r, "release")
D[-1].update(filed="2024-03-21", appr_rb=372.1, bill=7.52, bill_note="residential customer using 500 kWh",
   fsrc=_all(("MPSC order, Case U-21555", "https://www.uppco.com/wp-content/uploads/2024/09/U-21555_09.26.24.pdf"), "filed", "appr_rb"))
pr("MI", "Michigan Gas Utilities", "WEC Energy Group", "Gas", "U-21540", "2024-09-26", 17.575013, 7.0, None, 9.86, None, 50.0, "Settled", "", *_r, "release")
D[-1].update(bill=0.59, bill_note="residential customer using 100 ccf")
pr("MI", "Upper Michigan Energy Resources", "WEC Energy Group", "Electric", "U-21541", "2024-10-10", 11.162357, 6.6, None, 9.86, None, 50.0, "Settled",
   "Former Wisconsin Public Service customers pay $10.48 more a month.", "MPSC news release, Oct 10, 2024", _mp + "2024/10/10/mpsc-oks-settlement-agreement-approving-6-6m-rate-increase-for-umerc", "release")
D[-1].update(bill=10.51, bill_note="residential customer using 500 kWh in the former Wisconsin Electric area")
pr("MI", "SEMCO Energy Gas", "AltaGas", "Gas", "U-20479", "2019-12-06", 38.0, 19.9, 10.5, 9.87, None, None, "Settled",
   "", "Michigan Attorney General release, Dec 13, 2019", "https://www.michigan.gov/ag/news/press-releases/2019/12/13/ag-nessel-instrumental-in-helping-cut-semco-energy-gas")
D[-1].update(fsrc=_all(("The Mining Journal, December 2019", "https://www.miningjournal.net/news/front-page-news/2019/12/semco-reaches-rate-hike-settlement-with-state"), "appr_rev", "date"))
pr("MI", "SEMCO Energy Gas", "AltaGas", "Gas", "U-22002", "2026-10-15", 61.251, 33.0, 10.75, 9.85, None, 50.0, "Not stated",
   "", "MPSC news release, Oct 15, 2026", _mp + "2026/10/15/mpsc-approves-continued-pipeline-upgrades-infrastructure-investments-for-semco-energy-gas-co", "release")
D[-1].update(bill=2.80, bill_note="residential customer using 10 dekatherms, +3.16%, from Jan 1, 2027")
pr("MI", "Northern States Power-Wisconsin (MI gas)", "Xcel Energy", "Gas", "U-18140", "2017-03-28", 0.346762, 0.26, None, None, None, None, "Not stated", "", *_ar17, "release")
pr("MI", "Alpena Power", "Alpena Power", "Electric", "U-18324", "2017-11-21", 1.930057, 1.35, None, None, None, None, "Not stated", "", *_ar17, "release")

# Minnesota
_ln = "https://content.govdelivery.com/accounts/MNPUBUC/bulletins/"
_lg = lambda y, u: ("Minnesota Commerce Department report to the legislature, " + y, "https://www.lrl.mn.gov/docs/" + u)
_c21 = _lg("2021", "2021/Mandated/210387.pdf"); _c19 = _lg("2019", "2019/mandated/190367.pdf")
_bk = ("Testimony citing the Minnesota PUC order (copy filed at the Texas PUC)", "https://interchange.puc.texas.gov/Documents/56211_263_1399012.PDF")
_ot = "Otter Tail Power (Minnesota)"
pr("MN", _ot, "Otter Tail Corp.", "Electric", "E-017/GR-15-1033", "2017-05-01", 14.6, 10.471, None, 9.41, None, 52.5, "Fully litigated",
   "The request is the company's lowered one.", "Otter Tail 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/0001466593/000143774918002843/ottr20171231_10k.htm")
D[-1].update(appr_ror=7.5056, appr_rb=471.0, fsrc=dict(req_rev=("Otter Tail Power news release, March 2017", "https://otpco.com/newsroom/posts/minnesota-public-utilities-commission-approves-increase-in-otter-tail-power-company-rates")))
_s = ("Otter Tail first quarter 2022 results (8-K exhibit)", "https://sec.gov/Archives/edgar/data/1466593/000146659322000027/q12022earningsreleaseex991.htm")
pr("MN", _ot, "Otter Tail Corp.", "Electric", "E-017/GR-20-719", "2022-02-01", 14.5, 0.1, None, 9.48, None, 52.5, "Fully litigated",
   "The commission decided the case in November 2021 and issued the order in February 2022.", "Daily Energy Insider, Nov 9, 2021", "https://dailyenergyinsider.com/news/32644-minnesota-puc-approves-significantly-reduced-annual-otter-tail-power-rate-increase-of-100000/")
D[-1].update(filed="2020-11-02", bill=0.04, bill_note="average residential customer", fsrc=dict(_all(_s, "date", "appr_roe", "appr_eq"), filed=_c21))
_me = "Minnesota Energy Resources"
_s = ("MERC 2018 annual report", "https://s22.q4cdn.com/994559668/files/doc_financials/subsidiary_financial_statements/2018/q4/2018-MERC-Annual-Report.pdf")
pr("MN", _me, "WEC Energy Group", "Gas", "G-011/GR-15-736", "2016-10-31", None, 6.8, None, 9.11, None, 50.32, "Fully litigated", "", *_s)
D[-1].update(filed="2015-09", fsrc=dict(date=_c19, outcome=_bk))
pr("MN", _me, "WEC Energy Group", "Gas", "G-011/GR-17-563", "2018-12-26", None, 3.1, None, 9.7, None, 50.9, "Fully litigated",
   "The Attorney General asked the commission to reconsider the ROE; it declined in February 2019.", *_s)
D[-1].update(filed="2017-10", fsrc=dict(date=_c21, outcome=_bk))
_s = ("MERC 2023 annual report", "https://s22.q4cdn.com/994559668/files/doc_financials/2023/q4/2023-MERC-Annual-Report.pdf")
_f = ("MERC rate case testimony, Nov 1, 2022", "https://www.minnesotaenergyresources.com/company/rate-case/2022_12.pdf")
pr("MN", _me, "WEC Energy Group", "Gas", "G-011/GR-22-504", "2023-10-26", 32.76, 21.24, 10.3, 9.65, None, 53.0, "Settled",
   "Excludes charges moved into base rates; with them, the company reports a $28.8M increase.", "Minnesota PUC news release, Oct 26, 2023", _ln + "377ce25", "release")
D[-1].update(filed="2022-11-01", fsrc=dict(_all(_s, "appr_roe", "appr_eq"), **_all(_f, "req_roe", "filed")))
pr("MN", "Great Plains Natural Gas (Minnesota)", "MDU Resources", "Gas", "G-004/GR-19-511", "2020-10-26", None, 2.6, None, None, None, None, "Fully litigated",
   "", "MDU Resources third quarter 2020 results (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/67716/000006771620000051/a2020q3ex99.htm")
D[-1].update(fsrc=dict(outcome=_bk))
_mpw = "Minnesota Power (ALLETE)"
_n = ("Star Tribune, Feb 1, 2018", "https://www.startribune.com/state-regulators-approve-13-million-rate-hike-for-minnesota-power/472023713")
pr("MN", _mpw, "ALLETE", "Electric", "E-015/GR-16-664", "2018-03-12", 55.0, 13.0, 10.25, 9.25, 53.81, 53.81, "Fully litigated",
   "The company cut its request to $39M and then $32M during the case.", "ALLETE 2018 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/66756/000006675619000023/ale12312018-10k.htm")
D[-1].update(filed="2016-11", fsrc=dict(req_rev=_n, outcome=_bk))
pr("MN", _mpw, "ALLETE", "Electric", "E-015/GR-21-335", "2023-01-23", 108.3, 58.0, None, 9.65, None, None, "Fully litigated",
   "", "Minnesota PUC news release, Jan 24, 2023", _ln + "34497a0", "release")
D[-1].update(filed="2021-11", fsrc=dict(outcome=_bk, filed=("Minnesota Power news release, Jan 24, 2023", "https://www.businesswire.com/news/home/20230124006070/en")))
_s = ("Xcel Energy 8-K, Aug 16, 2016", "https://www.sec.gov/Archives/edgar/data/1123852/000007290316000161/nspm8-kmnratecase.htm")
pr("MN", "Northern States Power-Minnesota", "Xcel Energy", "Electric", "E-002/GR-15-826", "2017-05-11", None, 244.72, 10.0, 9.2, 52.5, 52.5, "Settled",
   "Total over four years, 2016 to 2019. The request covered three years: $194.6M, $52.1M and $50.4M.", "Xcel Energy 8-K, May 2017", "https://sec.gov/Archives/edgar/data/81018/000007290317000022/nspm2016ratecasetcrfsettle.htm")
D[-1].update(filed="2015-11", fsrc=_all(_s, "req_roe", "req_eq", "filed", "note"))
_cp = "CenterPoint Energy Minnesota Gas"
pr("MN", _cp, "CenterPoint Energy", "Gas", "G-008/GR-15-424", "2016-06-03", 54.1, 27.5, None, None, None, None, "Fully litigated",
   "", "Star Tribune, June 2016", "https://m.startribune.com/centerpoint-energy-gets-3-5-percent-rate-increase/381829041/")
D[-1].update(filed="2015-08", fsrc=_all(_bk, "date", "outcome"))
pr("MN", _cp, "CenterPoint Energy", "Gas", "G-008/GR-17-285", "2018-07-20", 56.5, 3.9, None, None, None, None, "Settled",
   "", "Star Tribune, May 11, 2018", "https://www.startribune.com/regulators-approve-centerpoint-rate-hike/482305891")
D[-1].update(bill=0.27, bill_note="average residential customer", fsrc=dict(date=_c19))
pr("MN", _cp, "CenterPoint Energy", "Gas", "G-008/GR-19-524", "2021-03-01", 62.0, 38.5, None, None, None, None, "Settled",
   "", "Star Tribune, Jan 15, 2021", "https://www.startribune.com/centerpoint-energy-residential-customers-in-minnesota-will-see-5-rate-hike/600010581")
D[-1].update(filed="2019-10", bill=2.70, bill_note="typical residential customer, +5.1%", fsrc=dict(date=_c21))
pr("MN", _cp, "CenterPoint Energy", "Gas", "G-008/GR-23-173", "2025-05-29", 84.6, 60.8, None, None, None, None, "Settled",
   "First of two years. The second year adds $42.7M; the company asked for $51.8M.", "Minnesota PUC news release, May 30, 2025", _ln + "3e2cc90", "release")
D[-1].update(filed="2023-11", fsrc=dict(filed=("CenterPoint Energy news release", "https://www.centerpointenergy.com/en-us/corporate/about-us/news/1907")))

# Batch 15, collected Dec 23, 2026. Wisconsin, North Dakota, New Mexico, Nevada and Colorado, 2016-2025. Rows resting on company or press sources are marked press.
_x = "https://www.sec.gov/Archives/edgar/data/72903/"
_nd = "https://www.psc.nd.gov/webdocs/case/"

# Wisconsin: Northern States Power-Wisconsin (Xcel)
_u = ("NSP-Wisconsin 8-K, Dec 2017", _x + "000007290317000074/nspw2018ratecase-pscwdecis.htm")
_n = "Set rates for 2018. The commission's order was issued Dec 21, 2017."
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Electric", "n/s (NSPW 2018 rates)", "2017-12-21", 24.7, 9.4, 10.0, 9.8, 52.53, 51.45, "Not stated", _n, *_u)
D[-1].update(filed="2017-05", req_rb=1200.0, rb_basis="rounded by the company")
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Gas", "n/s (NSPW 2018 gas rates)", "2017-12-21", 12.0, 9.9, 10.0, 9.8, 52.53, 51.45, "Not stated", _n, *_u)
D[-1].update(filed="2017-05", req_rb=138.4)
_u = ("Xcel Energy 8-K, Nov 18, 2021", "https://www.sec.gov/Archives/edgar/data/72909/000007290321000090/xel-20211118.htm")
_n = "Settlement for 2022 and 2023, filed July 2, 2021 and approved without changes. The ROE rises to 10.0%% in 2023, with a further $%dM increase that year."
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Electric", "n/s (NSPW 2022-23 rates)", "2021-11-18", None, 35.0, None, 9.8, None, 52.5, "Settled", _n % 18, *_u)
D[-1].update(filed="2021-07-02")
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Gas", "n/s (NSPW 2022-23 gas rates)", "2021-11-18", None, 10.0, None, 9.8, None, 52.5, "Settled", _n % 3, *_u)
D[-1].update(filed="2021-07-02")
_u = ("Xcel Energy 8-K, Nov 9, 2023", _x + "000007290323000168/xel-20231109.htm")
_n = "Date of the commission's vote; the written order followed in December 2023. The request shown is the revised one. Commission staff had proposed a 9.7% ROE."
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Electric", "n/s (NSPW 2024 rates)", "2023-11-09", 25.0, 1.0, 10.25, 9.8, 52.5, 52.5, "Not stated", _n, *_u)
D[-1].update(filed="2023-04-28")
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Gas", "n/s (NSPW 2024 gas rates)", "2023-11-09", 7.0, 5.0, 10.25, 9.8, 52.5, 52.5, "Not stated", _n, *_u)
D[-1].update(filed="2023-04-28")
_u = ("Xcel Energy 8-K, Nov 6, 2025", _x + "000007290325000259/xel-20251106.htm")
_n = "Date of the commission's vote. The increase shown is for 2026, with $%dM more in 2027. The company had asked for $%dM over the two years and got $%dM."
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Electric", "n/s (NSPW 2026-27 rates)", "2025-11-06", None, 68.0, 10.0, 9.8, 53.5, 52.5, "Not stated", _n % (58, 151, 126), *_u)
D[-1].update(filed="2025-03")
pr("WI", "Northern States Power-Wisconsin", "Xcel Energy", "Gas", "n/s (NSPW 2026-27 gas rates)", "2025-11-06", None, 18.0, 10.0, 9.8, 53.5, 52.5, "Not stated", _n % (4, 24, 22), *_u)
D[-1].update(filed="2025-03")

# Wisconsin: Madison Gas and Electric
_u = ("MGE Energy 2016 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/61339/000116172817000004/f10k_2016.htm")
_f = ("MGE Energy quarterly report, Sept 30, 2016 (10-Q)", "https://www.sec.gov/Archives/edgar/data/61339/000116172816000042/f10q_20160930.htm")
pr("WI", "Madison Gas and Electric", "MGE Energy", "Electric", "n/s (MGE 2017 rates)", "2016-12-15", None, -3.3, None, 9.8, None, 57.2, "Not stated",
   "Rates for 2017 fell 0.8%, reflecting lower fuel and purchased power costs. The company had asked for a 1.7% increase.", *_u)
D[-1].update(filed="2016-04", fsrc=dict(filed=_f, note=_f))
pr("WI", "Madison Gas and Electric", "MGE Energy", "Gas", "n/s (MGE 2017 gas rates)", "2016-12-15", None, 3.1, None, 9.8, None, 57.2, "Not stated",
   "Rates for 2017 rose 1.9% to pay for gas system work. The company had asked for a 3.7% increase.", *_u)
D[-1].update(filed="2016-04", fsrc=dict(filed=_f, note=_f))
pr("WI", "Madison Gas and Electric", "MGE Energy", "Electric", "n/s (MGE 2024-25 rates)", "2023-11-03", None, None, 9.8, 9.7, None, None, "Not stated",
   "Date of the commission's vote. Electric rates rise 5.7% over 2024 and 2025; the company asked for 7.3%. The dollar amount is not in the source.",
   "Wisconsin Examiner, Nov 5, 2023", "https://wisconsinexaminer.com/2023/11/05/psc-reduces-mge-electric-rate-increase-wont-change-how-home-solar-users-are-compensated/")

_u = ("News report on the decision, Nov 2025 (AOL)", "https://www.aol.com/articles/31-3m-electical-rate-increases-150000419.html")
_m = ("MGE page on its 2026 and 2027 rates", "https://www.mge.com/my-account/rates/mge-rate-requests-for-2026-and-2027")
_n = "Settlement for 2026 and 2027. The two-year increase is $%sM; the 2026 part in dollars is not in the source. Overall %s rates rise %s in 2026."
pr("WI", "Madison Gas and Electric", "MGE Energy", "Electric", "3270-UR-126", "2025-11-20", None, None, None, None, None, None, "Settled", _n % ("19.2", "electric", "0.04%"), *_u)
D[-1].update(filed="2025-04", fsrc=dict(filed=_m, note=_m))
pr("WI", "Madison Gas and Electric", "MGE Energy", "Gas", "3270-UR-126 (gas)", "2025-11-20", None, None, None, None, None, None, "Settled", _n % ("12.1", "gas", "2.77%"), *_u)
D[-1].update(filed="2025-04", fsrc=dict(filed=_m, note=_m))

# North Dakota: Xcel, company compliance filings posted by the commission
pr("ND", "Northern States Power-Minnesota (North Dakota)", "Xcel Energy", "Electric", "PU-20-441", "2021-08-18", 22.2, 7.069, 10.2, 9.5, 52.5, 52.5, "Settled",
   "Settlement. The company had lowered its request to $19.2M during the case. Earnings above a 9.75% ROE are shared with customers.",
   "Xcel compliance filing on the order, Case PU-20-441", _nd + "20-0441/185-010.pdf")
D[-1].update(filed="2020-11-06", req_rb=676.917, appr_rb=664.269, appr_ror=6.97, appr_cod=4.22,
   fsrc=dict(note=("Xcel testimony on the settlement, Case PU-20-441", _nd + "20-0441/125-010.pdf")))
pr("ND", "Northern States Power-Minnesota (North Dakota)", "Xcel Energy", "Gas", "PU-21-381", "2022-10-27", 7.059, 5.074, 10.5, 9.8, 52.54, 52.54, "Settled",
   "Settlement. The company had lowered its request to $5.993M during the case.",
   "Xcel compliance filing on the order, Case PU-21-381", _nd + "21-0381/147-010.pdf")
_p = ("Proposed order, Case PU-21-381", _nd + "21-0381/143-010.pdf")
D[-1].update(filed="2021-09-02", req_rb=124.2, appr_rb=115.4, req_ror=7.45, appr_ror=7.08, appr_cod=4.10, fsrc=dict(filed=_p, note=_p))

# New Mexico: Southwestern Public Service (Xcel)
_h = "Xcel Energy"
_v = ("SPS 8-K, Feb 15, 2019", _x + "000007290319000006/sps-newmexicoratecasefeb20.htm")
pr("NM", "Southwestern Public Service (New Mexico)", _h, "Electric", "n/s (SPS New Mexico 2017 case)", "2018-09-05", 43.0, 8.0, 10.25, 9.1, 53.97, 51.0, "Fully litigated",
   "The company lowered its request to $27M during the case and appealed the order. In February 2019 it agreed with the commission to seek a revised order at a 9.56% ROE and 53.97% equity.",
   "Xcel Energy earnings release, third quarter 2018", "https://www.sec.gov/Archives/edgar/data/0000072903/000007290318000053/xcelearningsreleaseq32018.htm")
D[-1].update(filed="2017-10", req_rb=885.0, rb_basis="rounded by the company", fsrc=dict(note=_v))
_q = ("Xcel Energy earnings release, third quarter 2021", _x + "000007290321000081/xcelearningsreleaseq32021.htm")
pr("NM", "Southwestern Public Service (New Mexico)", _h, "Electric", "n/s (SPS New Mexico 2021 case)", "2022-02-16", 84.0, 62.0, 10.35, None, 54.72, 54.72, "Settled",
   "The commission voted 3-2 to approve the settlement unchanged, after first voting to modify it. The settlement states a 9.35% ROE for certain purposes only, so no allowed ROE is shown.",
   "SPS 2021 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/92521/000009252122000003/sps-20211231.htm")
D[-1].update(filed="2021-01", req_rb=1900.0, rb_basis="rounded by the company", fsrc=dict(req_roe=_q, req_eq=_q, req_rb=_q, note=_q))

# Colorado: Public Service Co. of Colorado (Xcel)
_c = ("Colorado Politics, Oct 26, 2022", "https://www.coloradopolitics.com/2022/10/26/xcel-energys-natural-gas-rate-hike-proposal-slashed-by-regulators-saving-customers-millions-1abe9190-e42b-532f-90dc-1affd91cb8d8")
pr("CO", "Public Service Co. of Colorado", "Xcel Energy", "Gas", "n/s (PSCo 2022 gas case)", "2022-10-25", 107.0, 64.0, 10.25, None, 55.66, None, "Fully litigated",
   "Net of costs moved from a pipeline surcharge. The commission set an overall return of 6.7% and gave ranges, not single figures: ROE 9.2% to 9.5%, equity 52% to 55%. It denied further step increases for 2023 and 2024.",
   "Xcel Energy earnings release, third quarter 2022", _x + "000007290322000060/xcelearningsreleaseq32022.htm")
D[-1].update(filed="2022-01-24", req_rb=3600.0, rb_basis="rounded by the company", appr_ror=6.7, bill=2.09, bill_note="average residential customer, +2.9%",
   fsrc=dict(date=_c, bill=_c, filed=("Xcel Energy earnings release, fourth quarter 2021", _x + "000007290322000007/xcelearningsreleaseq42021.htm")))

# Nevada
_b = ("PUCN 2021 biennial report", "https://puc.nv.gov/uploadedFiles/pucnvgov/Content/About/BiennialReportPUCN2021.pdf")
_i = ("The Nevada Independent, Oct 7, 2020", "https://thenevadaindependent.com/article/nv-energy-plan-to-issue-120-million-bill-credit-lower-rates-approved-by-utility-regulators")
pr("NV", "Nevada Power (NV Energy)", "Berkshire Hathaway Energy", "Electric", "20-06003", "2020-10-07", None, None, None, 9.4, None, None, "Settled",
   "Customers received a $120M one-time bill credit in October 2020, and rates went down. The report does not state the yearly change in base rates. A final order followed in December 2020.", *_b, "release")
D[-1].update(filed="2020-06", appr_ror=7.14, fsrc=dict(filed=_i, appr_ror=_i))
for _d, _k, _r in (("Southern Nevada", "20-02023", 35.2), ("Northern Nevada", "20-02023 (north)", 3.1)):
    pr("NV", "Southwest Gas (%s)" % _d, "Southwest Gas Holdings", "Gas", _k, "2020-09-25", _r, None, 10.0, 9.25, None, None, "Fully litigated",
       "Granted in part and denied in part. The report does not state the amount granted.", *_b, "release")

# Batch 16, collected Dec 23, 2026. States with few decisions so far: CT, MA, RI, HI, IA, OK, LA, TN, WY, VT, SD; plus Upper Peninsula Power, Dec 2026.
_u = "https://portal.ct.gov/-/media/occ/"

# Michigan
pr("MI", "Upper Peninsula Power", "Axium Infrastructure", "Electric", "U-22032", "2026-12-17", 17.3, 10.0, None, 9.85, None, 50.0, "Settled",
   "The company agreed not to file another rate case for 36 months. New rates start Jan 1, 2027, with a $12 fixed monthly charge.",
   "MPSC news release, Dec 17, 2026", "https://www.michigan.gov/mpsc/commission/news-releases/2026/12/17/mpsc-rejects-consumers-energy-bid-to-sell-hydroelectric-dams", "release")
D[-1].update(bill=13.93, bill_note="residential customer using 500 kWh, +9.82%")

# South Dakota
pr("SD", "Montana-Dakota Utilities (South Dakota)", "MDU Resources", "Electric", "EL15-024", "2016-06-15", 2.7, 1.376, 10.0, None, 49.515, None, "Settled",
   "The amount granted includes riders and a tax credit; base rates alone rose $0.63M. The settlement ROE is confidential.",
   "SD PUC staff memo on the settlement, Docket EL15-024", "https://puc.sd.gov/commission/dockets/electric/2015/el15-024/memo.pdf", "release")
D[-1].update(filed="2015-06-30", appr_rb=33.493, req_ror=7.588, appr_ror=7.216, appr_cod=5.949,
   fsrc={k: ("SD PUC docket page, EL15-024", "https://puc.sd.gov/Dockets/Electric/2015/EL15-024.aspx") for k in ("filed", "date")})

# Connecticut
_e18 = ("Eversource 2018 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/72741/000007274119000017/a201810kdocument.htm")
_hb = ("Hartford Business Journal, Dec 2018", "https://hartfordbusiness.com/article/regulator-trims-eversource-gas-rate-request/")
pr("CT", "Yankee Gas (Eversource)", "Eversource Energy", "Gas", "18-05-10", "2018-12-12", 49.0, 1.4, None, 9.3, None, None, "Settled",
   "Three-year settlement. The amounts are for the first year; increases of $15.8M and $13M follow in years two and three.", *_hb)
D[-1].update(fsrc=dict(appr_roe=_e18, docket=("PURA list of rate cases", "https://portal.ct.gov/PURA/Industries/Rates")))
pr("CT", "Southern Connecticut Gas", "Avangrid", "Gas", "17-05-42", "2017-12-13", 8.139, 1.931, 9.95, 9.25, None, None, "Settled",
   "Three-year settlement. The amounts are for 2018; increases of $4.826M and $4.941M follow in 2019 and 2020.",
   "Connecticut Consumer Counsel summary of the settlement, Sept 2017", _u + "scgratecasesettlementblurbrespdf.pdf", "release")
_a17 = ("Avangrid 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/1634997/000156459018006767/agr-10k_20171231.htm")
D[-1].update(filed="2017-06-30", fsrc=dict(filed=_a17, date=_a17, req_roe=_a17))
pr("CT", "United Illuminating", "Avangrid", "Electric", "16-06-04", "2016-12-14", None, 43.0, None, 9.1, None, 50.0, "Not stated",
   "Three-year plan. The amount is for 2017 and is rounded; about $11.5M and $2.9M follow in 2018 and 2019. The company asked for $98M in all. The ROE was 9.15% before.",
   "Environment + Energy Leader, Dec 16, 2016", "https://www.environmentenergyleader.com/articles/18399-pura-issues-final-ruling-on-ui-rate-request")
D[-1].update(fsrc=dict(appr_eq=_a17))
pr("CT", "United Illuminating", "Avangrid", "Electric", "22-08-08", "2023-08-25", None, 22.957, 10.2, 9.1, None, None, "Fully litigated",
   "The regulator cut the 9.1% ROE by 0.47 points for performance and management problems, to 8.63%. The company asked for $131M over three years.",
   "PURA summary of the final decision, Docket 22-08-08", "https://portal.ct.gov/-/media/pura/22-08-08-decision-summary.pdf", "release")
D[-1].update(filed="2022-09-09")

# Massachusetts
pr("MA", "NSTAR Electric (Eversource)", "Eversource Energy", "Electric", "D.P.U. 17-05", "2017-11-30", None, 37.0, None, 10.0, None, None, "Fully litigated",
   "New rates started Feb 1, 2018.", "Eversource 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/13372/000007274118000028/a201710kdocument.htm")
D[-1].update(fsrc=dict(docket=("Massachusetts DPU, D.P.U. 17-05-B", "https://www.mass.gov/doc/dpu-17-05-b/download")))
pr("MA", "Massachusetts Electric (National Grid)", "National Grid", "Electric", "D.P.U. 18-150", "2019-09-30", 132.2, None, None, None, None, None, "Fully litigated",
   "The regulator cut the request by about $41.8M. The release does not state the amount granted or the ROE.",
   "Massachusetts DPU news release, Oct 2019", "https://www.mass.gov/news/department-of-public-utilities-announces-final-order-for-energy-rates", "release")
_fh = ("Foley Hoag summary of the order, Oct 8, 2019", "https://foleyhoag.com/news-and-insights/blogs/energy-and-climate-counsel/2019/october/highlights-from-the-massachusetts-department-of-public-utilities-order-in-the-national-grid-rate-cas/")
D[-1].update(filed="2018-11", fsrc=dict(date=_fh, docket=_fh, filed=_fh))

# Rhode Island
_o = ("Rhode Island PUC Order 23823, Docket 4770", "https://ripuc.ri.gov/sites/g/files/xkgbur841/files/eventsactions/docket/4770-4780-NGrid-Ord23823-%285-5-20%29.pdf")
_n = "Three-year settlement, approved at the Aug 24, 2018 meeting. The amount is for the first year; increases of $%sM and $%sM follow. The request was later cut to $%sM. The utility was then owned by National Grid."
pr("RI", "Rhode Island Energy (formerly Narragansett Electric)", "PPL Corp.", "Electric", "4770", "2018-08-24", 41.295, 12.0, None, 9.275, None, 51.0, "Settled", _n % ("3.9", "2.5", "18.878"), *_o, "order")
D[-1].update(filed="2017-11-27", fsrc=dict(appr_eq=("Settlement agreement, Docket 4770, June 6, 2018", "https://ripuc.ri.gov/sites/g/files/xkgbur841/files/eventsactions/docket/4770-4780-NGrid-SettlementAgreement-Signed(6-6-18).pdf")))
pr("RI", "Rhode Island Energy (gas)", "PPL Corp.", "Gas", "4770 (gas)", "2018-08-24", 30.323, 5.8, None, 9.275, None, None, "Settled", _n % ("5.7", "3.4", "15.451"), *_o, "order")
D[-1].update(filed="2017-11-27")

# Hawaii
pr("HI", "Hawaiian Electric (Oahu)", "Hawaiian Electric Industries", "Electric", "2016-0328", "2018-06-22", 106.383, -0.603, None, None, None, None, "Not stated",
   "The release does not state the ROE.", "Hawaii PUC news release, June 22, 2018", "https://puc.hawaii.gov/wp-content/uploads/2018/06/2016-0328.Press-Release.mk_.06-22-2018.Final_.pdf", "release")

# Iowa
_w = ("Associated Press, Jan 10, 2020", "https://m.washingtontimes.com/news/2020/jan/10/iowa-board-oks-lower-rate-increase-for-alliant-ene/")
pr("IA", "Interstate Power and Light", "Alliant Energy", "Electric", "n/s (IPL 2019 case)", "2020-01-09", 203.6, 127.0, None, 9.5, None, None, "Settled",
   "Customers got about $7.5M back because interim rates were higher.", *_w)
D[-1].update(filed="2019-03", fsrc=dict(appr_roe=("KJAN, Jan 2020", "https://kjan.com/index.php/2020/01/final-electric-rate-increase-approved-by-iub")))
pr("IA", "MidAmerican Energy (gas)", "Berkshire Hathaway Energy", "Gas", "RPU-2023-0001", "2024-03-29", 39.351, 29.645, None, None, None, None, "Settled",
   "The release does not state the ROE.", "Iowa Utilities Board news release, Apr 1, 2024", "https://iuc.iowa.gov/press-release/2024-04-01/iub-approves-settlement-gas-case", "release")
D[-1].update(bill=1.86, bill_note="average residential customer, +2.4%")

# Oklahoma
pr("OK", "Oklahoma Gas and Electric", "OGE Energy", "Electric", "n/s (OG&E 2015 case)", "2017-03-20", 92.5, 8.9, None, 9.5, None, None, "Fully litigated",
   "The ROE was 10.2% before.", "Daily Energy Insider, Mar 23, 2017", "https://dailyenergyinsider.com/news/3851-oklahoma-commission-issues-final-order-gas-electric-rate-case/")
_g = ("OG&E news release, Mar 20, 2017", "https://www.streetinsider.com/Press+Releases/OG%26amp%3BE+disappointed+by+Oklahoma+rate+case+order/12688689.html")
D[-1].update(bill=0.71, bill_note="residential customer", fsrc=dict(date=_g, bill=_g))
pr("OK", "Oklahoma Gas and Electric", "OGE Energy", "Electric", "n/s (OG&E 2018 case)", "2018-06-19", None, -64.0, None, None, None, None, "Settled",
   "A rate cut after the 2017 federal tax cut, with an $18.5M refund as well.", "News On 6, June 19, 2018", "https://newson6.com/story/38456984/oge-settlement-goes-to-oklahoma-corporation-commission-vote")
D[-1].update(bill=-4.40, bill_note="average residential customer")

# Louisiana
pr("LA", "Cleco Power", "Cleco", "Electric", "n/s (Cleco 2021 rate plan)", "2021-06-16", None, 49.0, None, 9.5, None, 52.0, "Settled",
   "Target ROE of a yearly rate plan. Customers get 60% of earnings between 10% and 10.5%, and everything above that.",
   "Cleco 8-K, June 16, 2021", "https://www.sec.gov/Archives/edgar/data/18672/000108981921000020/cnl-20210616.htm")
_r = ("New Orleans City Council Resolution R-19-457, Nov 7, 2019 (copy posted by the Alliance for Affordable Energy)", "https://www.all4energy.org:443/uploads/1/0/5/6/105637723/2019_11_07_cno_r-19-457_res.___order_on_eno_rate_case.pdf")
_n = "Decided by the New Orleans City Council, which regulates this utility. Equity is set at 50% or the actual share, whichever is lower. The dollar change granted is not shown in the part of the order we could read."
pr("LA", "Entergy New Orleans", "Entergy", "Electric", "UD-18-07", "2019-11-07", -20.0, None, 10.75, 9.35, 52.2, 50.0, "Fully litigated", _n, *_r, "order")
pr("LA", "Entergy New Orleans (gas)", "Entergy", "Gas", "UD-18-07 (gas)", "2019-11-07", -0.142, None, 10.75, 9.35, 52.2, 50.0, "Fully litigated", _n, *_r, "order")

# Tennessee
_t = ("Tennessee commission amended order, Jan 15, 2019, Docket 18-00017", "https://tpucdockets.tn.gov/archive/filings/2018/1800017dp.pdf")
pr("TN", "Chattanooga Gas", "Southern Company", "Gas", "18-00017", "2018-10-15", 6.1, 1.4, None, None, None, None, "Fully litigated",
   "The company first asked for $6.995M. A written order followed in January 2019.",
   "Tennessee Public Utility Commission news release, Oct 17, 2018", "https://tn.gov/tpuc/news/2018/10/17/tpuc-rules-on-chattanooga-gas-co--rate-increase-request.html", "release")
D[-1].update(filed="2018-02-15", req_rb=157.8, appr_rb=149.74, req_ror=7.83, bill=1.0, bill_note="residential customer", fsrc=dict(req_rb=_t, appr_rb=_t, req_ror=_t, docket=_t, note=_t))

# Wyoming
pr("WY", "Black Hills Energy (Wyoming gas)", "Black Hills Corp.", "Gas", "n/s (Black Hills Wyoming Gas 2019 case)", "2019-12-11", None, 13.3, None, 9.4, None, 50.23, "Settled",
   "New rates started Mar 1, 2020. The date is that of the company's announcement.", "Black Hills Energy news release, Dec 11, 2019", "https://www.blackhillsenergy.com/node/1424")

# Vermont
pr("VT", "Green Mountain Power", "Energir", "Electric", "n/s (Green Mountain Power 2018 rates)", "2017-12-21", None, 29.8, None, 9.1, None, None, "Settled",
   "Rates rose 5.02% for 2018. The agreement raises the ROE to 9.3% for 2019.", "Vermont Business Magazine, Dec 21, 2017", "https://vermontbiz.com/node/177072")
D[-1].update(bill=5.0, bill_note="average homeowner, from $97 to $102")
pr("VT", "Green Mountain Power", "Energir", "Electric", "21-1963-TF", "2021-08-31", None, None, None, 8.57, None, None, "Not stated",
   "Base rates rose 4.69%. The order does not state the dollar amount.", "Vermont PUC order, Aug 31, 2021, Case 21-1963-TF", "https://gmppreview.greenmountainpower.com/wp-content/uploads/2021/09/PUC-rate-order.pdf", "order")

# Batch 17, collected Dec 23, 2026. History 2016-2022 for NY, IL, MO, KS, AR, OK, VA; plus Delaware and Nebraska gas, 2025.
# New York
_ce = ("NY PSC order, Jan 25, 2017", "https://conedison.gcs-web.com/static-files/96346027-4c4d-4393-a1fe-d8d1d29dd450")
_ck = ("Con Edison 2021 annual report (10-K), rate plan tables", "https://www.sec.gov/Archives/edgar/data/23632/000104786222000039/R24.htm")
def _k(src, *f): return {x: src for x in f}
pr("NY", "Consolidated Edison (electric)", "Consolidated Edison", "Electric", "16-E-0060", "2017-01-25", 482.0, 195.0, 9.75, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount, then $155M and $155M. An expiring $47.8M customer credit comes on top in the first year. The ask was later updated to $498.2M.", *_ce, "order")
D[-1].update(filed="2016-01", appr_rb=18902, rb_basis="2017 average", appr_ror=6.82, appr_cod=4.93, fsrc=_k(_ck, "appr_rev", "appr_rb", "appr_ror", "appr_cod"))
pr("NY", "Consolidated Edison (gas)", "Consolidated Edison", "Gas", "16-G-0061", "2017-01-25", 154.0, -5.4, 9.75, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount, then $92M and $90M. Customers still paid about $35.5M more in the first year because a $40.86M credit expired. The ask was later updated to $124.6M.", *_ce, "order")
D[-1].update(filed="2016-01", appr_rb=4841, rb_basis="2017 average", appr_ror=6.82, appr_cod=4.93, fsrc=_k(_ck, "appr_rb", "appr_ror", "appr_cod"))
_or = ("NY PSC news release, Mar 14, 2019", "https://cdn.shopify.com/s/files/1/0326/2837/files/2019_03_14_PSC_press_release.pdf?17")
pr("NY", "Orange and Rockland Utilities (electric)", "Consolidated Edison", "Electric", "18-E-0067", "2019-03-14", 30.0, 8.6, None, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount, then $12.1M and $12.2M. The company's annual report shows base rates alone rising $13.4M, $8.0M and $5.8M.", *_or, "release")
D[-1].update(appr_rb=878, rb_basis="2019 average", appr_ror=6.97, appr_cod=5.17, bill=2.90, bill_note="typical residential customer, +2.4% in the first year", fsrc=_k(_ck, "appr_roe", "appr_eq", "appr_rb", "appr_ror", "appr_cod"))
pr("NY", "Orange and Rockland Utilities (gas)", "Consolidated Edison", "Gas", "18-G-0068", "2019-03-14", 2.2, -5.9, None, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount, then increases of $1M and $1M. The company's annual report shows base rates alone changing by -$7.5M, $3.6M and $0.7M.", *_or, "release")
D[-1].update(appr_rb=454, rb_basis="2019 average", appr_ror=6.97, appr_cod=5.17, bill=-1.99, bill_note="average heating customer, -1.5% in the first year", fsrc=_k(_ck, "appr_roe", "appr_eq", "appr_rb", "appr_ror", "appr_cod"))
_ct = ("New York appeals court decision, 2019", "https://caselaw.findlaw.com/court/ny-supreme-court/1983453.html")
pr("NY", "National Fuel Gas Distribution (New York)", "National Fuel Gas", "Gas", "n/s (National Fuel 2016 New York case)", "2017-04-20", 41.7, 5.9, None, 8.7, None, 42.9, "Fully litigated",
   "The company challenged the order in court, arguing that it should have been allowed a 48% equity share like other New York utilities.",
   "National Fuel statement, Apr 20, 2017", "https://wellsvilleregionalnews.blogspot.com/2017/04/rate-hike-approved-for-national-fuel-gas.html")
D[-1].update(filed="2016-04", fsrc=_k(_ct, "req_rev", "appr_eq", "filed"))
_nm = ("National Grid summary of the joint proposal, Oct 2021", "https://www.nationalgridus.com/media/pdfs/ny/2021-october-uny-joint-proposal-summary.pdf")
_nr = ("National Grid news release, Jan 20, 2022", "https://www.publicnow.com/view/7B01F22C4B319BB1D011DFBC58042FB9D7DB9CD2")
pr("NY", "Niagara Mohawk (National Grid)", "National Grid", "Electric", "20-E-0380", "2022-01-20", None, 22.546, None, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount as smoothed for bills and before customer credits, then $62.3M and $63.3M. The company's investor summary shows $49M, $96M and $110M.", *_nm)
D[-1].update(bill=1.88, bill_note="600 kWh/month home, first year", fsrc=_k(_nr, "date", "bill"))
pr("NY", "Niagara Mohawk (National Grid)", "National Grid", "Gas", "n/s (Niagara Mohawk 2020 gas case)", "2022-01-20", None, 8.954, None, 9.0, None, 48.0, "Settled",
   "Three-year plan; first-year amount as smoothed for bills and before customer credits, then $15.7M and $16.3M. The company's investor summary shows $13M, $29M and $33M.", *_nm)
D[-1].update(bill=1.51, bill_note="82 therms/month home, first year", fsrc=_k(_nr, "date", "bill"))

# Illinois
_cb = "https://www.citizensutilityboard.org/"
_c1 = ("Citizens Utility Board, Jan 15, 2021", _cb + "blog/2021/01/15/breaking-rate-hike-news-nicors-record-request-amerens-rate-hike-north-shore-gas-wants-one-too/")
pr("IL", "Nicor Gas", "Southern Company Gas", "Gas", "n/s (Nicor 2021 case)", "2021-11-18", 293.4, 240.2, 10.35, 9.75, None, None, "Not stated", "",
   "Citizens Utility Board, Nov 19, 2021", _cb + "blog/2021/11/19/cub-executive-director-david-kolatas-statement-on-nicor-rate-hike/")
D[-1].update(filed="2021-01-14", fsrc=_k(_c1, "req_roe", "filed"))
pr("IL", "North Shore Gas", "WEC Energy Group", "Gas", "20-0810", "2021-09-08", 10.6, 4.084, 10.0, 9.67, None, None, "Not stated",
   "The company lowered its ask to $6M during the case.", "Citizens Utility Board, Sept 2021", _cb + "wp-content/uploads/2021/03/20210915_NorthShoreGasStatement.pdf")
pr("IL", "Ameren Illinois", "Ameren", "Gas", "n/s (Ameren Illinois 2020 gas case)", "2021-01-13", 102.031, 76.129, None, 9.67, None, None, "Not stated",
   "The Citizens Utility Board argued for an ROE of about 9.3%.", *_c1)
D[-1].update(filed="2020-02")
pr("IL", "Ameren Illinois", "Ameren", "Electric", "17-0197", "2017-12-06", -16.338, -17.339, None, 8.399, None, 50.0, "Not stated",
   "Yearly formula rate update. The ROE comes from a formula set in state law, not from a contested finding.",
   "ICC final order, Docket 17-0197", "https://psc.ky.gov/pscecf/2017-00179/rateintervention@ky.gov/12222017030524/ICC_17-0197_Final_Order_(Ameren)_w_Appendices.pdf", "order")
D[-1].update(filed="2017-04-13", appr_rb=2738.545, appr_ror=7.04, appr_cod=5.619)

# Missouri
_mu = "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports"
_m18 = ("Missouri PSC annual report 2018", _mu + "%20-%20By%20Decade/Annual%20Reports%202010-2019/2018%20PSC%20Annual%20Report.pdf")
_m19 = ("Missouri PSC annual report 2019", _mu + "%20-%20By%20Decade/Annual%20Reports%202010-2019/2019%20PSC%20Annual%20Report.pdf")
_m20 = ("Missouri PSC annual report 2020", _mu + "/2020%20PSC%20Annual%20Report.pdf")
pr("MO", "Spire Missouri East", "Spire Inc.", "Gas", "GR-2017-0215", "2018-03-22", 58.1, 18.0, None, None, None, None, "Not stated",
   "Customers saw a net cut of about $14.6M, because a pipe replacement charge was reset to zero.", *_m18, "release")
pr("MO", "Spire Missouri West", "Spire Inc.", "Gas", "GR-2017-0216", "2018-03-22", 50.4, 15.2, None, None, None, None, "Not stated",
   "Customers saw a net cut of about $1.2M, because a pipe replacement charge was reset to zero.", *_m18, "release")
pr("MO", "Liberty Utilities (Midstates, Missouri gas)", "Algonquin Power & Utilities", "Gas", "GR-2018-0013", "2018-06-06", 7.5, 4.6, None, None, None, None, "Settled",
   "New rates took effect Jul 1, 2018.", *_m18, "release")
D[-1].update(filed="2017-09-29")
pr("MO", "Evergy Missouri Metro (formerly Kansas City Power & Light)", "Evergy", "Electric", "ER-2018-0145", "2018-11-26", 16.4, -21.0, None, None, None, None, "Settled",
   "The date is the tariff approval. New rates took effect Dec 6, 2018.", *_m19, "release")
D[-1].update(filed="2018-01-30", fsrc=_k(_m18, "filed"))
pr("MO", "Evergy Missouri West (formerly KCP&L Greater Missouri Operations)", "Evergy", "Electric", "ER-2018-0146", "2018-11-26", 19.3, -24.0, None, None, None, None, "Settled",
   "The date is the tariff approval. New rates took effect Dec 6, 2018.", *_m19, "release")
D[-1].update(filed="2018-01-30", fsrc=_k(_m18, "filed"))
pr("MO", "Ameren Missouri (gas)", "Ameren", "Gas", "GR-2019-0077", "2019-08-21", 4.26, 0.94, None, None, None, None, "Settled",
   "The increase is measured from a lower interim rate set in January 2019. Compared with rates before the filing, it is a $1M cut.", *_m19, "release")
pr("MO", "Ameren Missouri", "Ameren", "Electric", "ER-2019-0335", "2020-03-18", -0.8, -32.0, None, None, None, None, "Not stated",
   "New rates took effect Apr 1, 2020.", *_m20, "release")
D[-1].update(filed="2019-07", fsrc=_k(_m19, "filed"))
pr("MO", "Empire District Electric (Liberty, Missouri)", "Algonquin Power & Utilities", "Electric", "ER-2019-0374", "2020-07-23", 26.5, 0.9924, None, None, None, None, "Not stated",
   "The date is the amended order.", *_m20, "release")
D[-1].update(filed="2019-08", fsrc=_k(_m19, "filed"))

# Kansas
pr("KS", "Kansas Gas Service", "ONE Gas", "Gas", "n/s (Kansas Gas Service 2018 case)", "2019-02-05", 45.6, 21.5, None, None, None, None, "Partly settled", "",
   "KCC news release, Feb 5, 2019", "https://www.kcc.ks.gov/news-2-5-19", "release")
D[-1].update(bill=2.40, bill_note="average residential customer, +4.23%")
pr("KS", "Kansas Gas Service", "ONE Gas", "Gas", "24-KGSG-610-RTS", "2024-10-03", 58.1, 35.0, None, None, None, None, "Not stated",
   "The date is the commission's news release.", "KCC news release, Oct 3, 2024", "https://www.kcc.ks.gov/news-10-3-24", "release")
D[-1].update(bill=3.83, bill_note="residential customer with average use", fsrc=dict(docket=("Kansas consumer counsel list of gas cases", "https://curb.kansas.gov/cases_gas.php")))

# Arkansas
pr("AR", "Black Hills Energy (Arkansas gas)", "Black Hills Corp.", "Gas", "17-071-U", "2018-10-05", None, None, 10.2, 9.61, None, None, "Settled",
   "The source gives total yearly revenue, not the increase: $121.0M asked and $105.3M approved. Arkansas returns include some zero-cost items.",
   "Arkansas PSC quarterly report, Dec 2018", "https://apsc.arkansas.gov/wp-content/uploads/QR_12-31-2018.pdf", "release")
D[-1].update(filed="2017-12-15", req_ror=6.1756, appr_ror=5.6153)

# Oklahoma
pr("OK", "Oklahoma Natural Gas", "ONE Gas", "Gas", "n/s (Oklahoma Natural Gas 2015 case)", "2016-01-06", None, 29.995, None, 9.5, None, None, "Not stated",
   "The 9.5% is the middle of an allowed range of 9.0% to 10.0%.", "ONE Gas filing (8-K), Jan 6, 2016", "https://www.sec.gov/Archives/edgar/data/1587732/000158773216000074/a8-kogsokratecaseapproval.htm")

# Virginia
pr("VA", "Dominion Energy Virginia", "Dominion Energy", "Electric", "PUR-2019-00050", "2019-11-21", None, None, 10.75, 9.2, None, None, "Not stated",
   "A case to set the ROE only, so there is no base rate change.", "Virginia SCC final order, Nov 21, 2019", "https://scc.virginia.gov/docketsearch/DOCS/4jx901!.PDF", "order")

# Delaware
pr("DE", "Chesapeake Utilities (Delaware)", "Chesapeake Utilities", "Gas", "24-0906", "2025-06-18", 12.1, 6.1, None, None, None, None, "Not stated",
   "The ask was later raised to $12.8M. Order No. 10753.", "Delaware state news release, 2025", "https://news.delaware.gov/?p=227740", "release")
D[-1].update(filed="2024-08-12", bill=5.37, bill_note="typical heating customer, about +6%",
   fsrc=_k(("Public notice, Docket 24-0906", "https://www.chpkgas.com/wp-content/uploads/2025/10/25-Oct_DocketNo24-0906_PublicNoticeHearing.pdf"), "filed", "req_rev", "docket"))

# Nebraska
pr("NE", "NorthWestern Energy (Nebraska gas)", "NorthWestern Energy Group", "Gas", "NG-122", "2025-06-24", 3.561, 2.436, 10.7, 9.55, 53.13, None, "Settled", "",
   "Settlement agreement, NG-122", "https://psc.nebraska.gov/sites/default/files/doc/NG-122%20Executed%20Settlement%20Agreement%20and%20Exhibits%204-28-25.pdf", "order")
D[-1].update(filed="2024-06-06", req_ror=7.75, fsrc=dict(date=("Nebraska PSC minutes, Jun 24, 2025", "https://psc.nebraska.gov/sites/default/files/doc/administration/Minutes/2025_Minutes/2025-06-24.pdf")))

# Batch 18, collected Dec 23, 2026. History 2016-2024: NJ 10, NY 6, HI 2, AK, AR, OH, OK.
# New Jersey: all from Board of Public Utilities orders
_b = "https://www.nj.gov/bpu/pdf/boardorders/"
def _nj(u, h, s, dk, dt, rq, ap, rr, ar, ae, nt, f, **k):
    pr("NJ", u, h, s, dk, dt, rq, ap, rr, ar, None, ae, "Settled", nt, "NJ BPU order, " + dk, _b + f, "order")
    D[-1].update(**k)
_nj("New Jersey Natural Gas", "New Jersey Resources", "Gas", "GR15111304", "2016-09-23", 147.6, 45.0, None, 9.75, 52.5, "The ask was later lowered to about $112.9M.",
    "2016/20160923/9-23-16-2A.pdf", filed="2015-11-13", appr_ror=6.90, appr_cod=3.89, appr_rb=1374, bill=7.11, bill_note="home heating customer using 100 therms in a winter month, +7.4%")
_nj("New Jersey Natural Gas", "New Jersey Resources", "Gas", "GR19030420", "2019-11-13", 128.224, 62.2, 10.875, 9.6, 54.0, "The ask was later raised to $134.3M.",
    "2019/20191113/11-13-19-2D.pdf", filed="2019-03-29", appr_ror=6.95, appr_cod=3.83, appr_rb=1765, bill=10.04, bill_note="100 therms/month home, +9.6%")
_nj("Elizabethtown Gas", "South Jersey Industries", "Gas", "GR16090826", "2017-06-30", 19.0, 13.3, None, 9.6, 46.0, "The ask was later raised to about $20.1M. The company belonged to Southern Company Gas at the time.",
    "2017/20170630/6-30-17-2E.pdf", filed="2016-09-01", appr_ror=6.707, appr_cod=4.59, appr_rb=720, bill=5.65, bill_note="100 therms/month home heating customer, +6.9%")
_nj("Elizabethtown Gas", "South Jersey Industries", "Gas", "GR19040486", "2019-11-13", 65.03, 34.0, 10.4, 9.6, 51.5, "",
    "2019/20191113/11-13-19-2C.pdf", filed="2019-04-18", appr_ror=7.131, appr_cod=4.51, appr_rb=988.31, bill=9.38, bill_note="100 therms/month home, +9.8%")
_nj("South Jersey Gas", "South Jersey Industries", "Gas", "GR17010071", "2017-10-20", 74.9, 39.5, None, 9.6, 52.5, "The ask was later raised to about $86.7M.",
    "2017/20171020/10-20-17-2E.pdf", filed="2017-01-27", appr_ror=6.7975, appr_cod=3.70, appr_rb=1612.091, bill=14.73, bill_note="home using 100 therms in a winter month, +11.9%")
_nj("South Jersey Gas", "South Jersey Industries", "Gas", "GR20030243", "2020-09-23", 75.3, 39.5, 10.4, 9.6, 54.0, "The ask was later lowered to about $73.3M.",
    "2020/20200923/2K%20-%20ORDER%20South%20Jersey%20Gas%202020%20BRC.pdf", filed="2020-03-13", appr_ror=6.90, appr_cod=3.731, appr_rb=2133.631, bill=10.70, bill_note="100 therms/month home, +7.5% after a credit")
_nj("Jersey Central Power & Light", "FirstEnergy", "Electric", "ER16040383", "2016-12-12", 142.1, 80.0, 10.2, 9.6, 45.0, "The equity share is a set figure for rates, not the company's actual one. The ask was later raised to $146.6M.",
    "2016/20161212/12-12-16-2E.pdf", filed="2016-04-28", appr_ror=7.47, appr_cod=5.732, appr_rb=2217.125, bill=3.98, bill_note="768 kWh/month home, +3.6%")
_nj("Atlantic City Electric", "Exelon", "Electric", "ER16030252", "2016-08-24", 79.395, 45.0, 10.6, 9.75, 49.48, "The ask is the May 2016 update, before sales tax.",
    "2016/20160824/8-24-16-LSA.pdf", filed="2016-03-22", appr_ror=7.64, appr_cod=5.58, appr_rb=1205.956, bill=7.05, bill_note="1,000 kWh/month home, +3.89%")
_nj("Rockland Electric", "Consolidated Edison", "Electric", "ER16050428", "2017-02-22", 9.6, 1.7, None, 9.6, 49.7, "The ask was later lowered to $8.76M.",
    "2017/20170222/2-22-17-2B.pdf", filed="2016-05-13", req_rb=190.117, req_ror=7.79, appr_ror=7.47, appr_cod=5.37, appr_rb=178.727, bill=2.10, bill_note="925 kWh/month home, +1.2%")
_nj("Rockland Electric", "Consolidated Edison", "Electric", "ER19050552", "2020-01-22", 19.9, 12.0, 10.4, 9.5, 48.32, "The ask was later raised to $20.3M.",
    "2020/20200122/1-22-20-2D.pdf", filed="2019-05-03", req_rb=253.3, req_ror=7.37, appr_ror=7.11, appr_cod=4.88, appr_rb=229.875, bill=10.08, bill_note="925 kWh/month home, +6.1%")

# New York
def _k(src, *f): return {x: src for x in f}
_ch = ("Hudson Valley Press, June 20, 2018", "https://hudsonvalleypress.com/2018/06/20/psc-dramatically-lowers-central-hudsons-rate-request/")
_cr = ("P.U.R. summary of the order, 2018", "https://www.purinc.com/blogs/news/north-carolina-and-new-york-rate-rulings")
for _s, _d, _q, _a, _b1, _n in (("Electric", "17-E-0459", 63.4, 13.7, 1.46, "625 kWh/month home, +1.3% in the first year"), ("Gas", "17-G-0460", 22.2, 3.2, 2.54, "typical home heating customer, +2.1% in the first year")):
    pr("NY", "Central Hudson Gas & Electric", "Fortis", _s, _d, "2018-06-14", _q, _a, 9.5, 8.8, None, 48.0, "Settled",
       "Three-year plan; first-year amount. The equity share rises to 50% by the third year. Commission staff had suggested an 8.3% ROE.", *_ch)
    D[-1].update(bill=_b1, bill_note=_n, fsrc=_k(_cr, "date", "req_roe", "appr_roe", "appr_eq"))
_n18 = ("Niagara Mohawk financial statements, July 2018", "https://nationalgrid.com/document/139896/download")
for _s, _t in (("Electric", "$240.8M"), ("Gas", "$60.8M")):
    pr("NY", "Niagara Mohawk (National Grid)", "National Grid", _s, "n/s (Niagara Mohawk 2017 %s case)" % _s.lower(), "2018-03-15", None, None, None, 9.0, None, 48.0, "Settled",
       "Three-year plan. The source gives only the total added over the three years, %s." % _t, *_n18)
    D[-1].update(filed="2017-04-28")
_kd = ("National Grid summary of the joint proposal, 2021", "https://nationalgrid.com/document/141696/download")
_ko = ("National Grid filing citing the PSC order of Aug 12, 2021", "https://www.nationalgrid.com/document/558296/download")
for _u, _d, _a, _l in (("Brooklyn Union Gas (KEDNY, National Grid)", "19-G-0309", 18.0, "$47M and $73M"), ("KeySpan Gas East (KEDLI, National Grid)", "19-G-0310", -3.0, "$29M and $26M")):
    pr("NY", _u, "National Grid", "Gas", _d, "2021-08-12", None, _a, None, 8.8, None, 48.0, "Settled",
       "Three-year plan; first-year amount from the joint proposal, then %s. The commission changed parts of the proposal and kept bills frozen in the first year." % _l, *_kd)
    D[-1].update(fsrc=_k(_ko, "date", "docket"))

# Hawaii
_hr = ("Hawaii PUC yearly report to the legislature, 2019", "https://data.capitol.hawaii.gov/sessions/session2020/Bills/DC383_.pdf")
pr("HI", "Hawaii Electric Light", "Hawaiian Electric Industries", "Electric", "2015-0170", "2018-06-29", None, -4.841, None, 9.5, None, None, "Not stated",
   "The source gives the ask only as total yearly revenue: $314.8M, against $290.7M approved.", "Hawaii PUC news release, June 29, 2018",
   "https://puc.hawaii.gov/wp-content/uploads/2018/06/Docket-No.-2015-0170-HELCO-Rate-Case_06.29.2018.pdf", "release")
D[-1].update(fsrc=_k(_hr, "appr_rev", "appr_roe"))
_mn = ("The Maui News, Mar 2019", "https://www.mauinews.com/news/local-news/2019/03/meco-to-pay-for-some-fossil-fuel-cost/")
pr("HI", "Maui Electric", "Hawaiian Electric Industries", "Electric", "2017-0150", "2019-03-18", 30.0, 12.199, None, 9.5, None, None, "Not stated", "", *_hr, "release")
D[-1].update(filed="2017-10", appr_ror=7.43, fsrc=_k(_mn, "date", "req_rev", "filed", "appr_ror"))

# Alaska
pr("AK", "ENSTAR Natural Gas", "TriSummit Utilities", "Gas", "U-22-081", "2024-04-08", None, None, None, 11.875, None, None, "Not stated",
   "This order settled only the ROE. The state's consumer advocate called it the highest of any investor-owned utility in Alaska.",
   "RCA order in Docket U-25-004, Apr 22, 2025, citing the 2024 order", "https://www.akleg.gov/basis/get_documents.asp?docid=7574", "order")

# Arkansas
pr("AR", "Oklahoma Gas and Electric (Arkansas)", "OGE Energy", "Electric", "16-052-U", "2017-05-18", 16.5, 7.1, 10.25, 9.5, None, 50.0, "Settled",
   "The settlement also set up a yearly formula rate review.", "OGE Energy filing (8-K), May 19, 2017", "https://www.sec.gov/Archives/edgar/data/0001021635/000102163517000052/ogeenergy8-k5x19x17.htm")
D[-1].update(filed="2016-08-25", fsrc=dict(docket=("Arkansas PSC quarterly report, June 2017", "https://apsc.arkansas.gov/wp-content/uploads/QR_06-30-2017.pdf")))

# Ohio
_oc = ("Ohio Consumers' Counsel annual report 2021", "https://www.occ.ohio.gov/Annual-Report-2021.pdf")
pr("OH", "Ohio Power (AEP Ohio)", "American Electric Power", "Electric", "20-585-EL-AIR", "2021-11-17", 36.0, -68.1, None, 9.7, None, None, "Settled",
   "The ask was reported as over $36M. Part of the cut came from moving costs such as tree trimming into separate charges.",
   "AEP 2021 annual report", "https://docs.aep.com/docs/investors/AnnualReportsProxies/docs/21annrep/2022ProxyAppendixA.pdf")
D[-1].update(fsrc=dict(req_rev=_oc, docket=_oc, date=("AEP Ohio news release, Nov 17, 2021", "https://prnewswire.com/news-releases/aep-ohio-rate-case-settlement-with-13-others-approved-by-puco-301427279.html")))

# Oklahoma
_og = ("ONE Gas 2021 results release", "https://www.sec.gov/Archives/edgar/data/1587732/000158773222000015/ogsye2021ernewsrelease.htm")
pr("OK", "Oklahoma Natural Gas", "ONE Gas", "Gas", "PUD 202100063", "2021-11-30", 28.69, 15.25, None, 9.4, None, 58.55, "Settled",
   "The date is when Order No. 721916 took effect. A $10.6M tax credit cut the first year's bill increase to $0.34 a month.",
   "Oklahoma Corporation Commission bulletin, Dec 2, 2021", "https://content.govdelivery.com/accounts/OKOCC/bulletins/2fee3de", "release")
D[-1].update(filed="2021-05", bill=1.27, bill_note="average home, before the tax credit",
   fsrc=dict(date=("Oklahoma Natural Gas tariff", "https://www.oklahomanaturalgas.com/media/ONG/Tariffs/1001.pdf"), **_k(_og, "appr_roe", "appr_eq", "filed")))
# Batch 19, collected Dec 23, 2026. History 2016-2025: KY 15, PA 13, MA 2, MT 2, NM 2, AZ, OK, SC.
# Kentucky: from Kentucky PSC orders and news releases
_ky = "https://psc.ky.gov/"
def _k(src, *f): return {x: src for x in f}
def _kr(u, h, s, dk, dt, rq, ap, rr, ar, ae, oc, nt, f, **k):
    pr("KY", u, h, s, dk, dt, rq, ap, rr, ar, None, ae, oc, nt, "Kentucky PSC order, Case No. " + dk.replace(" (gas)", ""), _ky + f, "order")
    D[-1].update(**k)
_r17 = ("Kentucky PSC news release, June 22, 2017", _ky + "agencies/psc/press/062017%5C0622_r01.pdf")
_r19 = ("Kentucky PSC news release, Apr 30, 2019", _ky + "agencies/psc/press/042019/0430_r01.pdf")
_o17 = "PSCSCF/2016%20cases/2016-00371/20170629_PSC_ORDER.pdf"
_fix = "The commission cut the 9.75% ROE in the settlement. The amount granted is the corrected figure from its June 29, 2017 order."
_kr("Kentucky Utilities", "PPL Corp.", "Electric", "2016-00370", "2017-06-22", 103.1, 51.583, 10.23, 9.7, None, "Settled", _fix,
    "pscscf/2016%20Cases/2016-00370/20170622_PSC_ORDER.pdf", filed="2016-11-23", bill=3.85, bill_note="typical home, from the first order",
    fsrc=dict(appr_rev=("Kentucky PSC corrected order, June 29, 2017", _ky + "PSCSCF/2016%20cases/2016-00370/20170629_PSC_ORDER.pdf"), bill=_r17))
_kr("Louisville Gas and Electric", "PPL Corp.", "Electric", "2016-00371", "2017-06-22", 93.6, 57.098, None, 9.7, None, "Settled", _fix,
    _o17, filed="2016-11-23", bill=6.42, bill_note="typical home, from the first order", fsrc=_k(_r17, "req_rev", "filed", "date", "bill"))
_kr("Louisville Gas and Electric (gas)", "PPL Corp.", "Gas", "2016-00371 (gas)", "2017-06-22", 13.8, 6.784, None, 9.7, None, "Settled", _fix,
    _o17, filed="2016-11-23", bill=6.98, bill_note="typical home, from the first order; a lower surcharge offset nearly $5 of it", fsrc=_k(_r17, "req_rev", "filed", "date", "bill"))
_s19 = "The commission lowered the settlement amount by taking out some retirement plan costs."
_kr("Kentucky Utilities", "PPL Corp.", "Electric", "2018-00294", "2019-04-30", 112.46, 55.88, None, 9.725, None, "Settled", _s19,
    "PSCSCF/2018%20cases/2018-00294/20190430_PSC_ORDER.pdf", filed="2018-09-28")
_kr("Louisville Gas and Electric", "PPL Corp.", "Electric", "2018-00295", "2019-04-30", 34.89, 2.1, None, 9.725, None, "Settled", _s19,
    "PSCSCF/2018%20cases/2018-00295/20190430_PSC_ORDER.pdf", filed="2018-09-28", bill=0.27, bill_note="typical home, base bill", fsrc=dict(bill=_r19))
_kr("Louisville Gas and Electric (gas)", "PPL Corp.", "Gas", "2018-00295 (gas)", "2019-04-30", 24.92, 18.64, None, 9.725, None, "Settled", _s19,
    "PSCSCF/2018%20cases/2018-00295/20190430_PSC_ORDER.pdf", filed="2018-09-28", bill=3.70, bill_note="typical home, base bill", fsrc=_k(_r19, "req_rev", "bill"))
_kr("Kentucky Power", "American Electric Power", "Electric", "2017-00179", "2018-01-18", 60.4, 12.35, 10.31, 9.7, 41.68, "Partly settled",
    "The settlement with most parties was for $31.8M and a 9.75% ROE. About $13.9M of the further cut came from the federal tax cut.",
    "pscscf/2017%20Cases/2017-00179/20180118_PSC_ORDER.pdf", filed="2017-06", appr_rb=1194.099, appr_ror=6.44, appr_cod=4.36, bill=-6.38, bill_note="average home using about 1,300 kWh/month, -4%",
    fsrc=_k(("Kentucky PSC news release, Jan 18, 2018", _ky + "agencies/psc/press/012018/0118_r01.pdf"), "filed", "bill"))
_kr("Duke Energy Kentucky", "Duke Energy", "Electric", "2017-00321", "2018-04-13", 48.6, 8.429, 10.3, 9.725, 49.25, "Not stated",
    "The ask was later lowered to $30.1M.", "Order_Vault/Orders_2018/201700321_04132018.pdf", filed="2017-09", req_eq=48.89, req_rb=700.205, appr_rb=652.005, appr_ror=6.83, appr_cod=4.24,
    bill=2.56, bill_note="typical home, +3.2%", fsrc=_k(("Kentucky PSC news release, Apr 13, 2018", _ky + "agencies/psc/press/042018/0413_r01.pdf"), "req_rev", "filed"))
_kr("Duke Energy Kentucky", "Duke Energy", "Electric", "2019-00271", "2020-04-27", 45.634, 24.124, 9.8, 9.25, 48.23, "Not stated",
    "The ask was later lowered to $44.2M.", "order_vault/Orders_2020/201900271_04272020.pdf", filed="2019-09-03", req_eq=48.23, req_rb=946.428, appr_rb=881.003, appr_ror=6.41, req_cod=4.07, appr_cod=4.03)
_kr("Duke Energy Kentucky (gas)", "Duke Energy", "Gas", "2021-00190", "2021-12-28", 15.228, 9.171, 10.3, 9.375, 51.344, "Settled",
    "The commission changed parts of the settlement with the Attorney General. A 9.3% ROE applies to pipe replacement charges.",
    "PSCSCF/2021%20cases/2021-00190/20211228_PSC_ORDER.pdf", filed="2021-06-01", appr_rb=466.487, appr_ror=6.541, appr_cod=3.656)
_kr("Columbia Gas of Kentucky", "NiSource", "Gas", "2021-00183", "2021-12-28", 26.695, 18.311, 10.3, 9.35, 52.64, "Settled",
    "The commission changed parts of the settlement. A 9.275% ROE applies to pipe replacement charges.",
    "PSCSCF/2021%20cases/2021-00183/20211228_PSC_ORDER.pdf", filed="2021-05-28", appr_rb=431.14, appr_ror=6.89, appr_cod=4.37)
_kr("Atmos Energy (Kentucky)", "Atmos Energy", "Gas", "2017-00349", "2018-05-03", 10.416, -1.891, 10.3, 9.7, 52.57, "Fully litigated",
    "The company later lowered its ask to $1.8M.", "PSCSCF/2017%20cases/2017-00349/20180503_PSC_ORDER.pdf",
    filed="2017-09-28", req_eq=52.57, req_rb=430.095, appr_rb=427.646, req_ror=7.73, appr_ror=7.41, req_cod=5.11, appr_cod=5.09)
_kr("Atmos Energy (Kentucky)", "Atmos Energy", "Gas", "2018-00281", "2019-05-07", 14.456, 0.0, 10.4, 9.65, 58.06, "Fully litigated",
    "No net increase. The commission accepted the company's equity share but warned that it is high next to similar utilities.", "pscscf/2018%20Cases/2018-00281//20190507_PSC_ORDER.pdf",
    filed="2018-09-28", req_rb=496.111, appr_rb=424.929, appr_ror=7.49, appr_cod=4.56)
_kr("Atmos Energy (Kentucky)", "Atmos Energy", "Gas", "2021-00214", "2022-05-19", 16.39, 2.613, 10.35, 9.23, 54.5, "Fully litigated",
    "The ask was later lowered to about $15.1M. A 9.13% ROE applies to pipe replacement charges.", "order_vault/orders_2022/202100214_05192022.pdf",
    filed="2021-06-30", req_eq=57.79, req_rb=596.13, appr_rb=568.506, req_ror=7.66, appr_ror=6.82, appr_cod=3.84)
_kr("Delta Natural Gas", "Essential Utilities", "Gas", "2021-00185", "2022-01-03", 9.135, 5.238, 10.95, 9.25, 51.72, "Settled",
    "The commission lowered the settlement amount of $5.6M. A 9.175% ROE applies to pipe replacement charges.", "order_vault/Orders_2022/202100185_01032022.pdf",
    filed="2021-05-28", appr_rb=133.835, bill=5.58, bill_note="average home, about +9%",
    fsrc=_k(("Kentucky PSC news release, Jan 4, 2022", _ky + "agencies/psc/press/012022/0104_r01.pdf"), "appr_rev", "bill"))

# Pennsylvania: Public Utility Commission news releases. None states an ROE.
_pp = "https://www.puc.pa.gov/press-release/"
def _pa(u, h, s, dk, dt, rq, ap, oc, nt, lab, f, **k):
    pr("PA", u, h, s, dk, dt, rq, ap, None, None, None, None, oc, nt, "Pennsylvania PUC news release, " + lab, _pp + f, "release")
    D[-1].update(**k)
for _u, _d, _a, _b, _n in (("Metropolitan Edison (Met-Ed)", "R-2016-2537349", 90.5, 13.91, "$139.91 to $153.82, +9.94%"), ("Pennsylvania Electric (Penelec)", "R-2016-2537352", 94.6, 17.63, "$145.86 to $163.49, +12.08%"),
                           ("Pennsylvania Power (Penn Power)", "R-2016-2537355", 27.5, 13.51, "$141.24 to $154.75, +9.56%"), ("West Penn Power", "R-2016-2537359", 60.6, 8.09, "$113.27 to $121.36, +7.14%")):
    _pa(_u, "FirstEnergy", "Electric", _d, "2017-01-19", None, _a, "Partly settled", "The company is now part of FirstEnergy Pennsylvania Electric.", "Jan 19, 2017",
        "2017/puc-approves-lower-rate-increases-than-requested-by-penn-power-west-penn-power-met-ed-and-penelec", bill=_b, bill_note="1,000 kWh/month home, " + _n)
_pa("Columbia Gas of Pennsylvania", "NiSource", "Gas", "R-2016-2529660", "2016-10-27", 55.3, 35.0, "Settled", "", "Oct 27, 2016", "2016/puc-approves-lower-rate-increase-than-requested-by-columbia-gas",
    bill=5.72, bill_note="average home using about 70 therms/month, $77.33 to $83.05, +7.34%")
_pa("UGI Utilities (gas)", "UGI Corp.", "Gas", "R-2015-2518438", "2016-09-01", 58.6, 27.0, "Settled", "About $2.7M of the increase pays for an energy efficiency plan.", "Sept 1, 2016",
    "2016/puc-approves-lower-rate-increase-than-requested-by-ugi-gas", filed="2016-01-19", bill=4.34, bill_note="57.3 ccf/month home, $51.77 to $56.11, +8.4%")
_pa("UGI Penn Natural Gas", "UGI Corp.", "Gas", "R-2016-2580030", "2017-08-31", 21.7, 11.25, "Settled", "", "Aug 31, 2017",
    "2017/puc-approves-lower-rate-increase-than-requested-by-ugi-penn-natural-gas-inc", filed="2017-01-19", bill=4.46, bill_note="91.2 ccf/month home, +5.7%")
_pa("Philadelphia Gas Works", "City of Philadelphia", "Gas", "R-2017-2586783", "2017-11-08", 70.0, 42.0, "Settled", "", "Nov 8, 2017",
    "2017/puc-approves-lower-rate-increase-than-requested-by-philadelphia-gas-works", bill=5.88, bill_note="typical home, $94.06 to $99.94, +6.25%")
_pa("Duquesne Light", "Duquesne Light Holdings", "Electric", "R-2018-3000124", "2018-12-20", 81.6, 40.5, "Partly settled", "The company also refunded $24M of federal tax savings.", "Dec 20, 2018",
    "2018/puc-approves-settlement-with-substantially-lower-rate-increase-for-duquesne-light-utility-to-refund-24-million-in-federal-tax-savings", bill=4.36, bill_note="600 kWh/month home, $98.15 to $102.51, +4.44%")
_pa("UGI Utilities (gas)", "UGI Corp.", "Gas", "R-2019-3015162", "2020-10-08", 74.6, 20.0, "Settled", "The increase came in three steps.", "Oct 8, 2020",
    "2020/puc-approves-lower-rate-increase-than-requested-by-ugi-utilities-inc-gas-division", filed="2020-01-28", bill=3.13, bill_note="73.5 ccf/month home heating customer, +3.8% after all steps")
_pa("Philadelphia Gas Works", "City of Philadelphia", "Gas", "R-2020-3017206", "2020-11-19", 70.0, 35.0, "Partly settled", "The increase came in three steps, ending Jan 1, 2022.", "Nov 19, 2020",
    "2020/puc-approves-lower-rate-increase-than-requested-by-pgw", filed="2020-02-28", bill=5.26, bill_note="home using 75 Mcf a year, $99.52 to $104.78, +5.2% after all steps")
_pa("UGI Electric", "UGI Corp.", "Electric", "R-2021-3023618", "2021-10-28", 8.7, 6.15, "Settled", "", "Oct 28, 2021", "2021/puc-approves-joint-settlement-in-rate-case-for-ugi-electric",
    bill=9.51, bill_note="1,000 kWh/month home, $110.18 to $119.69, +8.6%")
_pa("UGI Utilities (gas)", "UGI Corp.", "Gas", "R-2024-3052716", "2025-09-11", 110.4, 69.5, "Settled", "New rates took effect Oct 28, 2025.", "Sept 11, 2025", "2025/puc-approves-rate-case-settlement-with-ugi-gas-9-11-25",
    bill=6.94, bill_note="72.9 ccf/month home, $103.57 to $110.51, +6.7%")

# Massachusetts
pr("MA", "NSTAR Gas (Eversource)", "Eversource Energy", "Gas", "D.P.U. 19-120", "2020-10-30", 38.0, None, None, None, None, None, "Fully litigated",
   "The company later lowered its ask to $35.0M. The state says the order cut that by about $12.2M.", "Massachusetts DPU news release, Oct 30, 2020",
   "https://www.mass.gov/news/department-of-public-utilities-announces-final-order-on-eversource-gas-rates", "release")
D[-1].update(filed="2019-11-08", fsrc=_k(("DPU order, D.P.U. 19-120", "https://in.marketscreener.com/quote/stock/EVERSOURCE-ENERGY-20814111/news/Eversource-Energy-NSTAR-Gas-Rate-Order-October-30-31678183/"), "req_rev", "filed", "docket"))
pr("MA", "Boston Gas (National Grid)", "National Grid", "Gas", "D.P.U. 20-120", "2021-09-30", None, 72.0, None, 9.7, None, 53.4, "Not stated",
   "Five-year plan with yearly adjustments, starting Oct 1, 2021.", "National Grid summary of the order, Oct 2021", "https://nationalgrid.com/document/143806/download")
D[-1].update(appr_cod=3.86, fsrc=_k(("Massachusetts list of gas rate cases", "https://www.mass.gov/info-details/rate-cases-for-natural-gas-utilities"), "docket", "date"))

# Montana
pr("MT", "NorthWestern Energy", "NorthWestern Energy Group", "Electric", "2018.02.012", "2019-12-20", 34.862, 6.5, 10.65, 9.65, None, 49.38, "Settled",
   "The Colstrip Unit 4 power plant keeps its own 10.0% ROE.", "Montana PSC Order No. 7604u", "https://montanafreepress.org/wp-content/uploads/2023/04/Last_NorthWestern_Energy_rate_increase.pdf", "order")
D[-1].update(filed="2018-09-28", appr_rb=2330, req_ror=7.42, appr_ror=6.92, appr_cod=4.26)
pr("MT", "NorthWestern Energy (gas)", "NorthWestern Energy Group", "Gas", "n/s (NorthWestern 2016 gas case)", "2017-07-21", 10.9, 5.1, None, 9.55, None, None, "Settled",
   "The date is the commission's news release.", "Montana PSC news release, July 21, 2017", "https://www.psc.mt.gov/News/Old-News/Archive/PSC-Approves-Settlement-Between-NorthWestern-Consumer-Advocates-in-Natural-Gas-Rate-Case", "release")

# New Mexico
_pn = ("PNM Resources quarterly report, 2020", "https://www.sec.gov/Archives/edgar/data/81023/000110842620000067/R20.htm")
pr("NM", "Public Service Co. of New Mexico (PNM)", "TXNM Energy", "Electric", "n/s (PNM 2015 case)", "2016-09-28", 123.5, 61.2, 10.5, None, None, None, "Fully litigated",
   "New Mexico's top court upheld most of the order in May 2019.", *_pn)
D[-1].update(filed="2015-08", fsrc=dict(req_roe=("PNM Resources quarterly report, Q3 2016", "https://sec.gov/Archives/edgar/data/1108426/000110842616000210/R20.htm")))
pr("NM", "Public Service Co. of New Mexico (PNM)", "TXNM Energy", "Electric", "n/s (PNM 2016 case)", "2018-01-10", 99.2, 10.3, 10.125, 9.575, None, None, "Partly settled",
   "The amount granted reflects the federal tax cut. The company earns only a debt return on about $148.1M spent at the Four Corners coal plant.", *_pn)
D[-1].update(filed="2016-12-07")

# Arizona
_t17 = ("Tucson Electric Power quarterly report, Q1 2017", "https://www.sec.gov/Archives/edgar/data/0000100122/000010012217000006/tep10q03312017.htm")
pr("AZ", "Tucson Electric Power", "Fortis", "Electric", "n/s (Decision No. 75975)", "2017-02-24", None, 81.5, None, 9.75, None, None, "Not stated",
   "The amount leaves out fuel costs.", "Tucson Electric Power 2016 annual report", "https://www.sec.gov/Archives/edgar/data/100122/000010012217000003/tep10k12312016.htm")
D[-1].update(filed="2015-11", appr_ror=7.04, appr_cod=4.32, rb_basis="original cost",
   fsrc=dict(date=("Arizona appeals court opinion, 2018", "https://www.leagle.com/decision/inazco20180405000"), **_k(_t17, "appr_roe", "appr_ror", "appr_cod")))

# Oklahoma
_sl = ("Southwest Ledger, 2021", "https://www.southwestledger.news/news/increase-pso-electric-rates-okd")
pr("OK", "Public Service Co. of Oklahoma", "American Electric Power", "Electric", "n/s (PSO 2021 case)", "2021-12-28", None, 50.7, None, 9.4, None, None, "Partly settled",
   "AARP and a labor union did not sign the settlement.", "PSO rate review page", "https://psoklahoma.com/company/about/rates/2021-step")
D[-1].update(appr_ror=6.74, appr_cod=3.73, bill=5.07, bill_note="1,100 kWh/month home, under +5%", fsrc=_k(_sl, "appr_roe", "appr_ror", "appr_cod"))

# South Carolina
pr("SC", "Dominion Energy South Carolina (gas)", "Dominion Energy", "Gas", "n/s (Order No. 2023-737)", "2023-10-02", None, None, None, 9.49, None, None, "Settled",
   "The source states only the ROE.", "South Carolina Office of Regulatory Staff ROE table, Q4 2023",
   "https://ors.sc.gov/sites/scors/files/Documents/Regulatory/electricNaturalGas/Electricity/return-on-equity-table-q4-2023.pdf", "release")
# Batch 20, collected Dec 23, 2026: OH, WI gas 3, VA 5, WV 3, LA 2, DE, WY, KY.
pr("OH", "AES Ohio", "AES Corp.", "Electric", "25-0958-EL-AIR", "2026-12-16", 170.0, 123.952, None, 9.5, None, 53.37, "Settled",
   "Three-year plan, trued up each year. Granted is the 2027 step, with $30.5M more in 2028 and $21.3M in 2029. Several separate charges move into base rates, so bills rise far less. The equity share falls to 50.5% by 2029. The ask is described as nearly $170M.",
   "DPL Inc. 8-K, Dec 16, 2026", "https://www.sec.gov/Archives/edgar/data/27430/000078725026000065/dpl-20261216.htm")
_st = ("Settlement filed July 21, 2026, approved unchanged (SEC copy)", "https://www.sec.gov/Archives/edgar/data/787250/000078725026000033/exhibit101stipulationandre.htm")
D[-1].update(filed="2025-11-10", appr_rb=1801.832, appr_ror=7.30, appr_cod=4.79, bill=2.43, bill_note="typical home, +1.17% in 2027, then +1.49% and +0.96%",
   fsrc=dict(filed=_st, appr_rev=_st, appr_ror=_st, req_rev=("Peak of Ohio report on the PUCO hearings, 2026", "https://www.peakofohio.com/local-news/puco-schedules-public-hearings-on-proposed-aes-ohio-rate-increase/"),
             bill=("AES Ohio page on its three-year plan", "https://aes-ohio.com/multi-year-reliability-plan-2025")))

_wec = ("WEC Energy Group investor update, Dec 2026", "https://www.sec.gov/Archives/edgar/data/783325/000078332526000117/a122026decemberupdatedfi.htm")
_wps = ("Wisconsin Public Service customer notice, 2026", "https://fox11online.com/resources/pdf/3563917a-2539-4f51-9a44-afdca7f037de-viewdoc.aspx.pdf")
_we = ("We Energies customer notice, May 2026", "https://www.we-energies.com/olb/26/2026-05-we-rr.pdf")
_psc = ("PSC of Wisconsin news release, Nov 6, 2026", "https://psc.wi.gov/Documents/PressReleases/11.06.2026PressRelease.PDF")
for _u, _d, _a, _g, _n, _f in (
    ("Wisconsin Electric Power (gas)", "5-UR-112 (gas)", 2.0, -4.1, "Granted is for 2027. Rates then rise $156.4M in 2028, about 80% of it paid by power plants that burn gas.", _we),
    ("Wisconsin Gas", "5-UR-112 (Wisconsin Gas)", 59.4, 45.2, "Granted is for 2027, with $34.1M more in 2028.", _we),
    ("Wisconsin Public Service (gas)", "6690-UR-129 (gas)", 21.7, 7.2, "Granted is for 2027, with $3.8M more in 2028.", _wps)):
    pr("WI", _u, "WEC Energy Group", "Gas", _d, "2026-11-05", _a, _g, None, 9.5, None, 53.0, "Fully litigated", _n + " Date is the commission's vote.", *_wec)
    D[-1].update(filed="2026-04-01", fsrc=dict(req_rev=_f, filed=_f, date=_psc))

# Virginia
pr("VA", "Columbia Gas of Virginia", "NiSource", "Gas", "n/s (Columbia Gas of Virginia 2016 case)", "2017-03-17", 37.0, 28.5, 11.25, 9.5, None, None, "Settled", "",
   "GreeneHurlocker law firm summary, 2017", "https://greenehurlocker.com/virginia-commission-approves-settlement-in-columbia-gas-rate-case/")
pr("VA", "Columbia Gas of Virginia", "NiSource", "Gas", "PUR-2022-00036", "2023-05-15", 58.0, 40.0, None, 9.7, None, None, "Settled", "The amount granted is approximate.",
   "ReisingerGooch law firm update, June 2023", "https://reisingergooch.com/virginia-energy-regulatory-updates-june-2023/")
D[-1].update(filed="2022-04-29")
pr("VA", "Washington Gas Light (Virginia)", "AltaGas", "Gas", "n/s (Washington Gas 2018 Virginia case)", "2019-12-20", 38.0, 13.0, 10.6, 9.2, None, None, "Not stated",
   "The ROE is the middle of an allowed range of 8.7% to 9.7%. The ask included $15M already collected through a pipe replacement charge. Customers also got $26M back from the federal tax cut.",
   "AltaGas yearly filing, 2021", "https://www.sec.gov/Archives/edgar/data/1695519/000169551922000007/altagasaif-2021.htm")
D[-1].update(filed="2018-07-31")
pr("VA", "Washington Gas Light (Virginia)", "AltaGas", "Gas", "n/s (Washington Gas 2022 Virginia case)", "2023-08-29", None, 41.0, None, 9.65, None, None, "Not stated",
   "Another $32M already collected through a pipe replacement charge also moved into rates. The ask is not in the source we could read.",
   "AltaGas third quarter 2023 results", "https://www.altagas.ca/sites/default/files/2023-11/AltaGas_Q3%202023%20Press%20Release%20and%20MD&A.pdf")
_od = ("ReisingerGooch law firm update, Dec 2019", "https://reisingergooch.com/virginia-energy-regulatory-update-december-2019/")
pr("VA", "Kentucky Utilities (Old Dominion Power, Virginia)", "PPL Corp.", "Electric", "PUR-2019-00060", "2020-04-06", 12.7, 9.0, 10.5, None, None, None, "Not stated", "",
   "Virginia Mercury, Apr 16, 2020", "https://virginiamercury.com/2020/04/16/regulators-approve-electric-rate-increase-for-old-dominion-power/")
D[-1].update(bill=21.40, bill_note="average home using about 1,250 kWh/month, +15.4%", fsrc=dict(req_roe=_od, docket=_od))

# West Virginia
pr("WV", "Appalachian Power / Wheeling Power", "American Electric Power", "Electric", "n/s (Appalachian Power 2018 West Virginia case)", "2019-02-28", 114.0, 44.0, None, None, None, None, "Settled",
   "Date is the news report. The ask is described as upwards of $114M.", "WV MetroNews, Feb 28, 2019", "https://wvmetronews.com/2019/02/28/psc-approves-base-rate-hikes-for-appalachian-power-wheeling-power/")
D[-1].update(filed="2018-05", bill=4.47, bill_note="average home, about +4%")
pr("WV", "Hope Gas", "Hope Utilities", "Gas", "n/s (Hope Gas 2025 case)", "2026-02-25", 79.6, 41.2, None, None, None, None, "Settled",
   "Date is when new rates began.", "Charleston Gazette-Mail, 2026",
   "https://www.wvgazettemail.com/news/energy_and_environment/psc-oks-hope-gas-multimillion-dollar-rate-hike-gets-mountaineer-gas-request-for-one/article_571b55be-7363-411e-8fb9-fe0435a0f62a.html")
D[-1].update(filed="2025-04-30", bill=18.22, bill_note="average home in the original Hope area, about +20%",
   fsrc=dict(filed=("The Dominion Post, Dec 15, 2025", "https://www.dominionpost.com/2025/12/15/hope-gas-reaches-rate-case-agreement-seeks-psc-approval/")))
pr("WV", "Mountaineer Gas", "UGI Corp.", "Gas", "n/s (Mountaineer Gas 2026 case)", "2026-11-06", 26.8, 17.3, None, None, None, None, "Settled",
   "Date is the first news report. The company agreed not to file again before Feb 1, 2028.", "Charleston Gazette-Mail, Nov 11, 2026",
   "https://www.wvgazettemail.com/news/energy_and_environment/psc-approves-17-3-million-annual-base-rate-revenue-increase-for-mountaineer-gas/article_6ebb0617-0ff8-4eb6-9a9d-9e9b38029e7b.html")
D[-1].update(filed="2026-02", bill=5.35, bill_note="average home, +5.82%",
   fsrc=dict(date=("WDTV, Nov 6, 2026", "https://www.wdtv.com/2026/11/06/mountaineer-gas-rate-increase-approved-set-take-effect-dec-1/")))

# Louisiana
_lp = "https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
pr("LA", "Entergy Louisiana", "Entergy", "Electric", "U-35565", "2021-05-19", None, 63.0, None, 9.5, None, None, "Settled",
   "Extends the yearly rate plan. The ROE target fell from 9.8%, with a band of 0.5 points either side. Later increases were capped at $70M in total for 2021 and 2022. Date is the vote.",
   "Louisiana PSC Order U-35565, June 4, 2021", _lp + "s5YNChT4KlA%3D", "order")
D[-1].update(filed="2020-05-29")
pr("LA", "Cleco Power", "Cleco", "Electric", "U-36923", "2024-06-19", None, None, None, 9.7, None, 52.0, "Settled",
   "Target ROE of a yearly rate plan. Customers get 60% of earnings above 10.3% and all of them above 10.9%. The order gives total revenues, not the change. Date is the vote.",
   "Louisiana PSC Order U-36923, July 17, 2024", _lp + "otFANS9o6Js%3D", "order")
D[-1].update(filed="2023-06-30")

# Delaware, Wyoming, Kentucky
_dp = ("Exelon presentation, May 5, 2021", "https://www.sec.gov/Archives/edgar/data/1109357/000110935721000047/exc-20210505992.htm")
pr("DE", "Delmarva Power & Light (Delaware)", "Exelon", "Electric", "20-0149", "2021-09-15", 22.9, 14.0, 10.3, 9.6, 50.37, None, "Not stated",
   "The ask leaves out $3.4M moved from a separate charge.", "Exelon third quarter 2021 results", "https://www.sec.gov/Archives/edgar/data/1109357/000110935721000104/exc-20211103991.htm")
D[-1].update(filed="2020-03-06", fsrc={x: _dp for x in ("req_rev", "req_roe", "req_eq", "filed", "docket")})
pr("WY", "Rocky Mountain Power (Wyoming)", "PacifiCorp (Berkshire Hathaway Energy)", "Electric", "20000-578-ER-20", "2021-07-15", 7.1, None, None, None, None, None, "Not stated",
   "The sources we could read do not clearly state the amount granted or the ROE.", "Rocky Mountain Power application, Mar 2023", "https://wyofile.com/wp-content/uploads/2023/07/Rocky-Mountain-Power-general-rate-case-2023.pdf")
D[-1].update(appr_ror=7.192, fsrc=dict(req_rev=("Wyoming PSC suspension order, Apr 12, 2021", "https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/edc30307-ec51-41b5-bf51-6da4780f422e")))
pr("KY", "Columbia Gas of Kentucky", "NiSource", "Gas", "2016-00162", "2016-12-22", 25.408, 13.086, 11.0, None, None, None, "Settled",
   "The commission lowered the settlement amount of $13.4M. It set a 9.5% ROE only for pipe replacement charges and construction financing.",
   "Kentucky PSC order, Case No. 2016-00162", "https://psc.ky.gov/pscscf/2016%20Cases/2016-00162//20161222_PSC_ORDER.pdf", "order")
D[-1].update(filed="2016-05-27")
# Batch 21, collected Dec 23, 2026: MA gas and electric 6, CO 4, NC 3, AR 2, SC, WV.
_o = "order"
pr("MA", "Boston Gas (National Grid)", "National Grid", "Gas", "n/s (National Grid 2017 gas case)", "2018-10-01", 87.0, 12.0, None, 9.5, None, 53.0, "Not stated",
   "Covers Boston Gas and Colonial Gas. The state granted $56M, then took off $44M, mostly for the federal tax cut. Date is when new rates began.",
   "National Grid announcement, Oct 2, 2018", "https://www.lse.co.uk/rns/national-grid-ma-gas-2018-rate-case-order-g5m3yeptzxzv1y8.html")
pr("MA", "Fitchburg Gas and Electric (Unitil gas)", "Unitil", "Gas", "D.P.U. 19-131", "2020-02-28", 7.3, 3.677, None, 9.7, None, 52.45, "Settled",
   "Another $0.9M followed in March 2021. The ask included $3.4M moved from a pipe replacement charge.", "Massachusetts DPU order, D.P.U. 19-131 (SEC copy)",
   "https://www.sec.gov/Archives/edgar/data/755001/000119312520058812/d872681dex991.htm", _o)
D[-1].update(filed="2019-12-17", appr_ror=7.99, appr_cod=6.09)
pr("MA", "Fitchburg Gas and Electric (Unitil)", "Unitil", "Electric", "D.P.U. 19-130", "2020-04-17", 2.7, 1.067, None, 9.7, None, 52.45, "Settled",
   "New rates began Nov 1, 2020.", "Massachusetts DPU order, D.P.U. 19-130 (SEC copy)", "https://www.sec.gov/Archives/edgar/data/755001/000119312520112979/d928023dex991.htm", _o)
D[-1].update(filed="2019-12-17", appr_ror=7.99, appr_cod=6.09)
_ag = ("Massachusetts Attorney General news release, Dec 5, 2018", "https://www.mass.gov/news/ag-healey-secures-rate-reduction-for-berkshire-gas-customers")
pr("MA", "Berkshire Gas", "Avangrid", "Gas", "n/s (Berkshire Gas 2018 case)", "2019-01-18", 3.1, 1.4, None, 9.7, None, 54.0, "Settled",
   "Amounts are from the settlement the state approved, and the grant is approximate.", "Berkshire Gas audited financial statements", "https://www.avangrid.com/documents/5400118/a7d414ea-efac-1916-385a-9c5c5e3cfa30")
D[-1].update(fsrc=dict(req_rev=_ag, appr_rev=_ag))
_be = ("The Berkshire Eagle, Nov 3, 2022", "https://www.berkshireeagle.com/news/local/ags-office-approves-lower-rate-increase-for-berkshire-gas-company/article_a5e6827c-5af3-11ed-89b0-e75241007386.html")
pr("MA", "Berkshire Gas", "Avangrid", "Gas", "D.P.U. 22-20", "2022-10-27", 7.4, 5.7, None, 9.7, None, 54.0, "Settled",
   "The amount granted is spread over two years, starting Jan 1, 2023.", "Berkshire Gas financial statements", "https://www.avangrid.com/documents/5400118/ec8619f2-fc8b-7570-4464-0129b96f4068")
D[-1].update(bill=6.99, bill_note="average home in winter months, and $1.32 in other months",
   fsrc=dict(req_rev=_be, appr_rev=_be, bill=_be, docket=("Massachusetts list of gas rate cases", "https://www.mass.gov/info-details/rate-cases-for-natural-gas-utilities")))
pr("MA", "Liberty Utilities (New England Natural Gas)", "Algonquin Power & Utilities", "Gas", "D.P.U. 15-75", "2016-02-10", 11.779, 7.8, None, 9.6, None, 50.0, "Settled",
   "Up to $0.5M more could follow in March 2017 if staffing goals were met.", "Massachusetts DPU order, D.P.U. 15-75", "https://www.mass.gov/files/documents/2017/08/30/15-75.pdf", _o)
D[-1].update(filed="2015-07-15", appr_cod=6.38)

# Colorado
pr("CO", "Black Hills Colorado Electric", "Black Hills Corp.", "Electric", "16AL-0326E", "2017-01-01", None, None, None, 9.37, None, 52.4, "Not stated",
   "The source shows only that these terms took effect in January 2017. A gas power plant recovered through a separate rider has its own capital structure, with 32.7% equity.",
   "Black Hills 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/1130464/000113046418000014/bkh10k122017.htm")
D[-1].update(appr_ror=7.43, appr_rb=539.6, fsrc=dict(docket=("Conservation Colorado report on utility profits, 2026", "https://conservationco.org/wp-content/uploads/2026/05/The_Growth_of_Utility_Profits_for_Colorado_Electric_Investor_Owned_Utilities.pdf")))
pr("CO", "Black Hills Energy (Colorado gas)", "Black Hills Corp.", "Gas", "21AL-0236G", "2022-01-01", None, 6.49, None, 9.2, None, 50.3, "Settled",
   "Amounts are from the settlement, and the grant is an estimate. Date is when new rates were due to begin.", "Black Hills news release, Oct 5, 2021",
   "https://finance.yahoo.com/news/black-hills-corp-colorado-gas-215700204.html?_guc_consent_skip=1633475280")
D[-1].update(fsrc=dict(docket=("Colorado consumer advocate report to the legislature, fiscal 2021", "https://content.leg.colorado.gov/sites/default/files/images/fy21_uca_smart_act_report_0.pdf")))
pr("CO", "Black Hills Energy (Colorado gas)", "Black Hills Corp.", "Gas", "n/s (Black Hills Colorado gas 2023 case)", "2024-02-13", None, 20.2, None, 9.3, None, 50.87, "Settled",
   "Date is when new rates began.", "Black Hills news release on the settlement", "https://ir.blackhillscorp.com/static-files/f76534e4-e38c-4218-98e6-19ce03bf7ac5")
D[-1].update(filed="2023-05", fsrc=dict(outcome=("Black Hills 2024 results, Feb 5, 2025", "https://ir.blackhillscorp.com/node/26296/pdf")))
_cp = ("Colorado PUC newsletter, March 2026", "https://content.govdelivery.com/accounts/CODORA/bulletins/40e1e0f")
pr("CO", "Atmos Energy (Colorado)", "Atmos Energy", "Gas", "25AL-0499G", "2026-07-01", 17.56, 10.8, None, None, None, None, "Settled",
   "The settlement gives ranges: ROE 9.25% to 9.45%, equity share 53% to 55%. Date is when new rates began.", "Atmos Energy analyst update, July 2026",
   "https://s201.q4cdn.com/158157484/files/doc_presentations/2026/Jul/02/Jul26-Analyst-Update.pdf")
_cn = ("Colorado PUC newsletter, May 2026", "https://content.govdelivery.com/accounts/CODORA/bulletins/419089d")
D[-1].update(filed="2025-11-25", appr_rb=319.6, fsrc=dict(req_rev=_cp, docket=_cp, filed=_cn, outcome=_cn))

# North Carolina
_nc = ("North Carolina Utilities Commission overview, 2026", "https://www.ncuc.gov/documents/overview.pdf")
_n1 = ("North Carolina Public Staff report to the legislature", "https://webservices.ncleg.gov/ViewDocSiteFile/100750")
_n2 = ("North Carolina Public Staff report to the legislature, 2026", "https://webservices.ncleg.gov/ViewDocSiteFile/120376")
_pd = ("Duke Energy news release, Sept 16, 2024", "https://news.duke-energy.com/releases/piedmont-natural-gas-reaches-rate-case-agreement-with-key-consumer-and-industrial-groups-in-north-carolina")
pr("NC", "Piedmont Natural Gas (North Carolina)", "Duke Energy", "Gas", "G-9, Sub 837", "2025-01-07", 149.0, 88.0, 10.5, 9.8, None, None, "Settled",
   "The amount granted is from the settlement the commission approved. Both amounts are approximate.", *_n1, "release")
D[-1].update(filed="2024-04", fsrc=dict(appr_rev=_pd, filed=_pd))
pr("NC", "Dominion Energy North Carolina", "Dominion Energy", "Electric", "E-22, Sub 694", "2025-01-14", None, None, 10.6, None, 53.85, None, "Settled",
   "The commission granted part of the increase. The source does not state the amount or the ROE it set. The state's consumer advocate had recommended a 9.6% ROE.", *_n1, "release")
pr("NC", "Public Service Co. of North Carolina", "Enbridge", "Gas", "G-5, Sub 686", "2025-12-09", 84.944, None, 10.6, 9.65, None, None, "Settled",
   "The commission approved part of the settlement, then a corrected version on Jan 15, 2026. The source does not state the amount granted.", *_n2, "release")
D[-1].update(filed="2025-04-01")

# South Carolina, Arkansas, West Virginia
pr("SC", "Piedmont Natural Gas (South Carolina)", "Duke Energy", "Gas", "2026-61-G", "2026-09-30", 16.0, 6.0, 10.8, 9.8, 55.09, 53.0, "Not stated",
   "Date is the end of the quarter in the company's report, which does not give the day of the order.", "Duke Energy quarterly report, Q3 2026", "https://www.sec.gov/Archives/edgar/data/1326160/000132616026000051/R92.htm")
D[-1].update(filed="2026-04-01", fsrc=dict(docket=("South Carolina PSC docket page", "https://dms.psc.sc.gov/Web/Dockets/Detail/119642"),
   filed=("The Post and Courier, Apr 9, 2026", "https://www.postandcourier.com/greenville/news/piedmont-natural-gas-rates-greenville/article_2dfe8a8d-1e43-4400-b21c-73e76d9d25a4.html")))
_ar = ("Arkansas PSC rate case report, Q1 2024", "https://www.arkleg.state.ar.us/Home/FTPDocument?path=%2FAssembly%2FMeeting+Attachments%2F000%2F26476%2FExhibit+H.16.a+-+PSC+-+1Q24+Rate+Case+Report.pdf")
pr("AR", "Black Hills Energy (Arkansas gas)", "Black Hills Corp.", "Gas", "23-074-U", "2024-10-01", None, 25.0, None, 9.85, None, 46.0, "Settled",
   "Date is when new rates began.", "Black Hills 2024 results, Feb 5, 2025", "https://ir.blackhillscorp.com/node/26296/pdf")
D[-1].update(filed="2023-12-04", fsrc=dict(docket=_ar, filed=_ar))
pr("AR", "Oklahoma Gas and Electric (Arkansas)", "OGE Energy", "Electric", "18-046-FR (2023 filing)", "2024-03-07", 4.738, None, None, None, None, None, "Settled",
   "Yearly formula rate plan review (Order No. 27). The report does not state the amount granted.", *_ar, "order")
D[-1].update(filed="2023-10-02", bill=1.89, bill_note="1,000 kWh/month home, about +1.40%")
pr("WV", "Mountaineer Gas", "UGI Corp.", "Gas", "n/s (Mountaineer Gas 2023 case)", "2023-12-21", 19.7, 13.9, None, None, None, None, "Settled",
   "New rates began Jan 1, 2024.", "WCHS-TV, Dec 21, 2023",
   "https://wchstv.com/news/local/wva-psc-approves-settlement-agreement-with-mountaineer-gas-to-raise-general-rates-net-revenue-increase-hike-regulation-public-service-commission-consumer-advocate-division-interstate-supply-oil-association-west-virginia")
D[-1].update(filed="2023-03-06", bill=4.20, bill_note="average home, +5.09%", fsrc=dict(filed=("WV MetroNews, Dec 21, 2023", "https://wvmetronews.com/2023/12/21/general-rate-increases-approved-for-mountaineer-gas-customers/")))
# Batch 22, collected Dec 23, 2026: TX gas 9, NY 4, GA 5, VA 4, NM 3, CA, KS, CO. 2021 to 2026 comes first from this batch on.
_o = "order"
# Texas gas (Railroad Commission of Texas)
_ogs = ("ONE Gas 2022 results, Feb 2023", "https://www.onegas.com/news/press-release-details/2023/ONE-Gas-Announces-Fourth-Quarter-and-Full-Year-2022-Financial-Results/default.aspx")
pr("TX", "Texas Gas Service (West-North)", "ONE Gas", "Gas", "OS-22-00009896", "2023-01-18", 13.0, 8.8, None, 9.6, 59.74, 59.74, "Fully litigated",
   "Merged the West Texas, North Texas and Borger-Skellytown areas into one. The return and equity share are from the order; the dollar amounts are the company's.",
   "Railroad Commission of Texas final order (copy filed in PUCT 56211)", "https://interchange.puc.texas.gov/Documents/56211_13_1372832.PDF", _o)
D[-1].update(filed="2022-06-30", appr_ror=7.38, appr_cod=4.09, fsrc=dict(req_rev=_ogs, appr_rev=_ogs))
_rgv = ("ONE Gas 2023 results, Feb 2024", "https://www.onegas.com/news/press-release-details/2024/ONE-Gas-Announces-Fourth-Quarter-and-Full-Year-2023-Financial-Results/default.aspx")
pr("TX", "Texas Gas Service (Rio Grande Valley)", "ONE Gas", "Gas", "OS-23-00014399", "2024-01-30", None, 5.9, None, 9.7, None, 59.07, "Settled",
   "The Railroad Commission approved a settlement filed in November 2023.", "Texas Gas Service filing with the Railroad Commission, 2025", "https://www.texasgasservice.com/media/TGS/Tariffs/RGV/2025%20RGVSA%20OS%20GRIP%20TYE%202024.pdf")
D[-1].update(filed="2023-06", appr_ror=7.42, appr_cod=4.14, fsrc=dict(appr_rev=_rgv, filed=_rgv))
_cg = ("ONE Gas third-quarter 2024 results", "https://www.onegas.com/news/press-release-details/2024/ONE-Gas-Announces-Third-Quarter-2024-Financial-Results-Increases-2024-Financial-Guidance/default.aspx")
pr("TX", "Texas Gas Service (Central-Gulf)", "ONE Gas", "Gas", "OS-24-00017471", "2024-11-19", 25.8, 19.3, None, 9.7, None, 59.58, "Settled",
   "The $19.3M is the amount in the settlement filed on Sep 27, 2024.", "Texas Gas Service filing with the Railroad Commission, 2025", "https://texasgasservice.com/media/TGS/RateNotices/CGSA_GRIP/2025-CGSA-GRIP-Env.pdf")
D[-1].update(filed="2024-06", appr_ror=7.55, appr_cod=4.39, fsrc=dict(req_rev=_cg, appr_rev=_cg, filed=_cg))
pr("TX", "SiEnergy", "NW Natural Holdings", "Gas", "OS-26-00031317", "2026-11-17", 12.0, 8.6, None, 9.8, None, 59.75, "Settled",
   "Merged SiEnergy Gas, Pines Gas and Pines Gas Development into one set of rates. New rates began the day of the order.", "NW Natural Holdings 8-K, Nov 17, 2026",
   "https://www.sec.gov/Archives/edgar/data/0001733998/000173399826000161/nwn-20261117.htm")
D[-1].update(appr_rb=343.0, appr_ror=8.0, fsrc=dict(docket=("Railroad Commission of Texas bulletin 1281", "https://www.rrc.state.tx.us/media/jn3jkigs/1281bu.pdf")))
_cpf = ("CenterPoint Energy questions and answers on Texas gas rates, 2025", "https://www.centerpointenergy.com/en-us/Documents/2025-TX-Grip-Filing/FAQs_Texas_GRIP_Filing.pdf")
pr("TX", "CenterPoint Energy Texas Gas", "CenterPoint Energy", "Gas", "OS-23-00015513", "2024-06-25", None, None, None, None, None, None, "Not stated",
   "Covers Houston, Texas Coast, South Texas and Beaumont/East Texas. The commission's bulletin confirms the final order but gives no figures.",
   "Railroad Commission of Texas bulletin 1230", "https://www.rrc.texas.gov/media/csffuyuk/1230bu.pdf", _o)
D[-1].update(filed="2023-10-30", appr_ror=7.82, fsrc=dict(filed=_cpf, appr_ror=("CenterPoint Energy 2025 earnings report to the Railroad Commission", "https://www.centerpointenergy.com/en-us/Documents/2025-TX-Grip-Filing/2025_Earnings_Monitoring_Report.pdf")))
_at = ("Atmos Energy 2025 annual report", "https://s201.q4cdn.com/158157484/files/doc_financials/2025/ar/2025-Annual-Report.pdf")
_at3 = ("Atmos Energy 2023 annual report (10-K)", "https://atmosenergy.com/static/142f792d07021286793599a2372f39e4/Atmos%20Energy%2010-K%202023.pdf")
_oi = "The amount granted is the company's figure for added yearly operating income"
pr("TX", "Atmos Pipeline-Texas", "Atmos Energy", "Gas", "OS-23-00013758", "2023-12-13", 107.4, 27.024, None, 11.45, None, 60.0, "Not stated",
   _oi + ". A pipeline that serves gas utilities, not homes. Date is when new rates began.", *_at)
D[-1].update(filed="2023-05-19", fsrc=dict(req_rev=_at3, filed=_at3, docket=("Railroad Commission of Texas list of rate cases", "https://rrc.texas.gov/hearings/dockets/gas-utility-dockets/oversight-safety-rrc-cases-dockets/")))
pr("TX", "Atmos Energy (West Texas)", "Atmos Energy", "Gas", "OS-24-00018879", "2025-06-01", None, 30.615, None, 9.8, None, 61.0, "Not stated",
   _oi + ". Date is when new rates began.", *_at)
D[-1].update(appr_rb=1231.651, fsrc=dict(docket=("Railroad Commission of Texas list of rate cases", "https://rrc.texas.gov/hearings/dockets/gas-utility-dockets/oversight-safety-rrc-cases-dockets/")))
pr("TX", "Atmos Energy (Mid-Tex)", "Atmos Energy", "Gas", "n/s (Atmos Cities 2022 rate review)", "2022-10-01", None, 81.402, None, 9.8, None, 58.0, "Not stated",
   "Yearly rate review agreed with a group of cities, not decided by the state. " + _oi + ". Date is when new rates began.", *_at3)
D[-1].update(appr_rb=5234.981, appr_ror=7.28)
pr("TX", "Atmos Energy (Mid-Tex)", "Atmos Energy", "Gas", "n/s (Atmos Cities 2024 rate review)", "2024-10-01", None, 112.144, None, 9.8, None, 58.0, "Not stated",
   "Yearly rate review agreed with a group of cities, not decided by the state. " + _oi + ". Date is when new rates began.", *_at)
D[-1].update(appr_rb=7146.843)

# Virginia
pr("VA", "Atmos Energy (Virginia)", "Atmos Energy", "Gas", "n/s (Atmos Virginia 2023 case)", "2023-12-01", None, 2.434, None, 9.9, None, 61.0, "Not stated",
   _oi + ". Date is when new rates began.", *_at)
D[-1].update(appr_rb=71.45)
pr("VA", "Roanoke Gas", "RGC Resources", "Gas", "n/s (Roanoke Gas 2018 case)", "2020-01-24", None, 7.25, None, 9.44, None, None, "Not stated",
   "The increase is a gross figure, as the company states it.", "RGC Resources news release, Jan 28, 2020", "https://www.roanokegas.com/2020/01/28/rgc-resources-subsidiary-roanoke-gas-receives-rate-case-final-order/")
pr("VA", "Roanoke Gas", "RGC Resources", "Gas", "n/s (Roanoke Gas 2022 case)", "2023-12-19", 8.55, 7.45, None, None, None, None, "Settled",
   "Of the amount asked, $4.05M was already collected through a pipe replacement charge.", "RGC Resources 10-Q, Feb 2024", "https://sec.gov/Archives/edgar/data/1069533/000143774924003248/rgco20231231_10q.htm")
D[-1].update(filed="2022-12-02")
pr("VA", "Roanoke Gas", "RGC Resources", "Gas", "n/s (Roanoke Gas 2024 case)", "2025-04-10", 4.33, 4.08, 10.35, 9.9, None, None, "Settled",
   "The commission approved the settlement with its staff in full.", "RGC Resources 10-Q, May 2025", "https://www.sec.gov/Archives/edgar/data/1069533/000143774925015081/rgco20250331_10q.htm")
D[-1].update(filed="2024-02-02", bill=4.02, bill_note="average home", fsrc=dict(bill=("Cardinal News, Dec 10, 2024", "https://cardinalnews.org/?p=113424")))

# New Mexico
pr("NM", "New Mexico Gas Company", "Emera", "Gas", "21-00267-UT", "2022-11-30", 40.7, 19.3, 10.1, 9.375, 53.0, 52.0, "Settled",
   "The settlement was unopposed. The company dropped a proposed charge for pipeline safety work.", "New Mexico PRC order, Nov 30, 2022",
   "https://www.nmgco.com/userfiles/files/121222%20Order%20Adopting%20and%20Approving%20Certification%20of%20Stipulation.pdf", _o)
D[-1].update(filed="2021-12", req_ror=6.89, appr_ror=6.44, req_cod=3.27, appr_cod=3.27, bill=2.67, bill_note="average home using 53 therms")
pr("NM", "New Mexico Gas Company", "Emera", "Gas", "23-00255-UT", "2024-07-25", 48.97, 30.0, 10.5, 9.375, 53.0, 52.0, "Settled",
   "All parties joined the settlement. The company later lowered its ask to $48.43M.", "New Mexico PRC final order, Jul 25, 2024",
   "https://prod.nmgco.com/userfiles/files/23-00255-UT%20-%202024-07-25%20-%20Final%20Order.pdf", _o)
D[-1].update(filed="2023-09-14", req_ror=7.38, appr_ror=6.79, req_cod=3.86, appr_cod=3.99, bill=4.21, bill_note="average home using 53 therms")
pr("NM", "El Paso Electric (New Mexico)", "Infrastructure Investments Fund", "Electric", "20-00104-UT", "2021-06-23", None, None, None, 9.0, None, None, "Not stated",
   "The company said it would appeal to the New Mexico Supreme Court.", "Expert testimony citing the order (PUCT 52195)", "https://interchange.puc.texas.gov/Documents/52195_286_1161408.PDF")

# New York
_ch = ("CH Energy Group third-quarter 2021 report", "https://chenergygroup.com/financial%20information/CHEnergyGroup_2021_Q3.pdf")
_mh = ("MidHudson News, Nov 2021", "https://midhudsonnews.com/?p=111198")
for _s, _d, _r, _a, _b, _n in (("Electric", "20-E-0428", 32.8, -1.1, -0.33, "3-year plan: -$1.1M, +$8.0M, +$8.7M."), ("Gas", "20-G-0429", 14.4, 3.9, 1.64, "3-year plan: +$3.9M, +$3.9M, +$4.0M.")):
    pr("NY", "Central Hudson Gas & Electric", "Fortis", _s, _d, "2021-11-18", _r, _a, None, 9.0, None, 50.0, "Settled",
       _n + " ROE and equity share are from the settlement the commission approved; the equity share falls to 49%, then 48%.", *_mh)
    D[-1].update(filed="2020-08-27", bill=_b, bill_note="typical home, first year", fsrc=dict(appr_roe=_ch, appr_eq=_ch, filed=_ch, docket=_ch))
pr("NY", "Corning Natural Gas", "Corning Natural Gas Holding", "Gas", "20-G-0101", "2021-05-19", None, None, None, 8.8, None, None, "Not stated",
   "The company sued over four cuts that the commission made because of the pandemic.", "Corning Natural Gas 8-K, July 2021", "https://www.sec.gov/Archives/edgar/data/1582244/000117494721000673/form8k-26440_cng.htm")
pr("NY", "Corning Natural Gas", "Corning Natural Gas Holding", "Gas", "24-G-0447", "2025-06-12", None, 2.279, 10.6, 9.5, None, None, "Settled",
   "4-year plan: +$2.279M, +$2.441M, +$2.615M, +$2.802M.", "New York DPS summary of the order, Jun 13, 2025", "https://dps.ny.gov/system/files/documents/2025/06/corning-gas-post-rate-order-memo-june-13-2025.pdf", "release")
D[-1].update(filed="2024-07-31", bill=6.91, bill_note="home using 80 therms, first year")

# Georgia
_gs = "https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/"
pr("GA", "Liberty Utilities (Peach State Natural Gas)", "Algonquin Power & Utilities", "Gas", "42959 (2022 review)", "2022-01-27", 5.241, 4.598, None, None, None, None, "Settled",
   "Yearly formula review. It uses a 10.20% target ROE that was not reset here, so no ROE is shown.", "Georgia PSC order, Jan 27, 2022", _gs + "188466/70276", _o)
D[-1].update(filed="2021-10-01", bill=4.96, bill_note="average home")
pr("GA", "Liberty Utilities (Peach State Natural Gas)", "Algonquin Power & Utilities", "Gas", "42959 (2026 review)", "2025-12-16", None, 3.767, None, None, None, None, "Not stated",
   "Yearly formula review, with no new ROE set. The rest of a new $120M transmission line is recovered through a separate charge.", "Georgia PSC order, Dec 16, 2025", _gs + "224884/106097", _o)
D[-1].update(filed="2025-11-03", bill=3.38, bill_note="average home")
pr("GA", "Atlanta Gas Light", "Southern Company", "Gas", "42315 (2024 review)", "2023-12-19", None, 52.9, None, None, None, None, "Not stated",
   "Yearly formula review, with no new ROE set.", "Atlanta Gas Light news release, Dec 19, 2023", "https://atlantagaslight.com/company/press-room/georgia-public-service-commission-approves-atlanta-gas-lights-annual-gram-filing.html")
D[-1].update(bill=2.22, bill_note="typical home")
pr("GA", "Atlanta Gas Light", "Southern Company", "Gas", "42315 (2025-2027 review)", "2024-12-12", None, None, None, None, None, None, "Settled",
   "Sets yearly steps for 2025 to 2027 and caps how much home bills can rise each year. The 2026 step was $65.2M. No new ROE was set; the formula uses 10.25%.", "Georgia PSC order, Dec 12, 2024", _gs + "220673/101845", _o)
D[-1].update(filed="2024-07-31", bill=2.99, bill_note="home in a peaking pool, 2025 step", fsrc=dict(bill=("Georgia PSC staff report, Dec 16, 2025", _gs + "224900/106129")))

# California
pr("CA", "Liberty Utilities (CalPeco Electric)", "Algonquin Power & Utilities", "Electric", "A.24-09-010", "2026-03-19", 39.773, None, 11.0, 9.75, 52.5, 52.5, "Partly settled",
   "Test year 2025: $231.9M approved, up 11.4% from $208.1M. The parties settled the revenue; the commission decided the ROE.", "CPUC decision D.26-03-017", "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M603/K838/603838660.PDF", _o)
D[-1].update(filed="2024-09-20", req_rb=247.92, req_ror=8.568, appr_ror=7.91, req_cod=5.87, appr_cod=5.87,
   roe_why="The commission preferred the consumer advocate's evidence and rejected an extra 0.4 points for the company's small size and wildfire risk.")

# Kansas, Colorado
pr("KS", "Atmos Energy (Kansas)", "Atmos Energy", "Gas", "n/s (Atmos Kansas 2022 case)", "2023-05-09", None, 2.027, None, None, None, None, "Not stated",
   _oi + ". Date is when new rates began.", *_at3)
D[-1].update(appr_rb=295.07)
pr("CO", "Atmos Energy (Colorado)", "Atmos Energy", "Gas", "n/s (Atmos Colorado 2022 case)", "2023-05-14", None, 0.913, None, None, None, None, "Not stated",
   _oi + ". The company gives ranges only: ROE 9.3% to 9.6%, equity share 55% to 58%. Date is when new rates began.", *_at3)
D[-1].update(appr_rb=229.565, appr_ror=7.0)
# Batch 23, collected Dec 23, 2026: South Dakota, for the launch (second public allowed ROE in the state).
_sm = ("South Dakota PUC staff memo on the settlement, Docket NG17-009", "https://puc.sd.gov/commission/dockets/naturalgas/2017/NG17-009/stipulation/memo.pdf")
pr("SD", "South Dakota Intrastate Pipeline", "South Dakota Intrastate Pipeline", "Gas", "NG17-009", "2018-06-26", 1.8, -0.279, 10.0, 10.0, None, 49.7, "Settled",
   "A small pipeline with one main customer, Montana-Dakota Utilities, so not a typical utility. The commission approved the settlement 3-0. The company cut its ask to $0.25M in November 2017.",
   "South Dakota PUC 2018 highlights; staff memo", "https://puc.sd.gov/Highlights/2018highlights.aspx", "release")
D[-1].update(filed="2017-06-01", req_ror=8.91, appr_ror=7.22, req_cod=3.9, appr_cod=4.47, appr_rb=0.319,
   roe_why="Commission staff accepted the company's figure because it barely changed the rates. It also matched a level used for small telephone companies.",
   fsrc={k: _sm for k in ("req_rev", "req_roe", "appr_roe", "appr_eq", "req_ror", "appr_ror", "req_cod", "appr_cod", "appr_rb", "filed", "docket")})
# Batch 24, collected Dec 23, 2026: IN gas 11, MD 9, PA 5, CA 2, WY 2, NY 1. 2021 to 2026 first; smaller utilities.
_o = "order"; _r = "release"
_iu = "https://www.in.gov/iurc/files/"
_dt = "Equity share counts deferred taxes that carry no cost."
_part = "The return on equity was agreed in an early partial settlement."
def _in(ut, hold, cause, date, rr, ar, rroe, aroe, req, aeq, out, note, url, **k):
    pr("IN", ut, hold, "Gas", "Cause " + cause, date, rr, ar, rroe, aroe, req, aeq, out, note, "Indiana IURC order, " + k.pop("lab"), url, _o)
    D[-1].update(**k)
_in("Community Natural Gas", "Community Natural Gas", "45690", "2022-10-12", 1.255, 0.773, None, 10.1, None, 76.43, "Settled",
    _part + " " + _dt, _iu + "ord_45690_101222.pdf", lab="Oct 12, 2022", filed="2022-03-04", appr_rb=17.31, appr_ror=7.95)
_in("Westfield Gas (Citizens Gas of Westfield)", "Citizens Energy Group", "45761", "2023-04-12", 1.29, 0.752, 10.9, 10.0, 75.0, 75.0, "Settled",
    "The 10.0% was cut to 8.077% for inflation because rate base is at fair value, not original cost.", _iu + "ord_45761_041223.pdf",
    lab="Apr 12, 2023", filed="2022-08-26", appr_rb=20.146, req_ror=8.426, appr_ror=6.95, appr_cod=3.59)
_in("Fountaintown Gas", "Ohio Valley Gas", "45802 U", "2023-05-03", 0.604, 0.576, 10.0, 10.0, None, None, "Fully litigated",
    "+30.84% on revenue other than gas costs. The state consumer office agreed with the 10.0% return; two cost items were contested.", _iu + "ord_45802U_050323.pdf",
    lab="May 3, 2023", filed="2022-11-07", appr_rb=6.993, req_ror=8.87, appr_ror=8.85)
_in("Midwest Natural Gas (Indiana)", "Midwest Natural Gas", "45888", "2024-01-10", 1.99, 1.847, None, 10.1, None, 71.84, "Settled",
    _part + " " + _dt, _iu + "ord_45888_011024.pdf", lab="Jan 10, 2024", filed="2023-05-17", appr_rb=22.282, appr_ror=8.15, appr_cod=4.75)
_in("Indiana Natural Gas", "Indiana Natural Gas", "45889", "2024-01-17", None, 0.727, None, 10.1, None, 94.02, "Settled",
    _part + " Serves about 8,086 customers. " + _dt, _iu + "ord_45889_011724.pdf", lab="Jan 17, 2024", filed="2023-05-17", appr_rb=6.775, appr_ror=9.64)
_in("Boonville Natural Gas", "Boonville Natural Gas", "45985 U", "2024-09-18", 1.038, 0.735, 10.1, 10.1, None, 75.27, "Settled",
    "+33.02% on revenue other than gas costs. The asked amount is from the order's table. " + _dt, _iu + "ord_45985U_091824.pdf",
    lab="Sep 18, 2024", filed="2023-11-22", req_rb=8.416, appr_rb=6.961, req_ror=7.57, appr_ror=7.79)
_in("Ohio Valley Gas", "Ohio Valley Gas", "46011", "2024-11-06", 12.062, 11.059, 11.0, 10.0, None, 83.18, "Settled",
    "Phased in over two steps. The state consumer office had recommended 9.0%. " + _dt, _iu + "ord_46011_110624.pdf",
    lab="Nov 6, 2024", filed="2024-02-07", appr_rb=68.078, appr_ror=8.61, appr_cod=4.5)
_in("South Eastern Indiana Natural Gas", "South Eastern Indiana Natural Gas", "46074 U", "2024-12-11", 0.405, 0.301, None, 10.1, None, None, "Settled",
    "+24.26% on revenue other than gas costs, against +33.09% asked.", _iu + "ord_46074U_121124.pdf",
    lab="Dec 11, 2024", filed="2024-05-17", req_rb=2.692, appr_rb=2.688, req_ror=8.27, appr_ror=8.27)
_in("Indiana Utilities Corporation", "Indiana Utilities Corporation", "46086", "2025-02-12", 1.047, 1.043, None, 10.1, None, 86.01, "Settled",
    _part + " " + _dt, _iu + "ord_46086_021225.pdf", lab="Feb 12, 2025", filed="2024-06-13", req_rb=9.919, appr_rb=9.9, req_ror=8.71, appr_ror=8.71)
_ip = "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/"
_ig = "/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file="
_in("Indiana Utilities Corporation", "Indiana Utilities Corporation", "45116", "2019-02-20", 0.27, 0.221, 10.25, 10.1, 91.08, 89.34, "Settled",
    _dt, _ip + "93163b3f-2e35-e911-814d-1458d04e2938" + _ig + "45116_ord_20190220103537970.pdf", lab="Feb 20, 2019", filed="2018-06-26", appr_rb=7.471, appr_ror=9.04)
_in("South Eastern Indiana Natural Gas", "South Eastern Indiana Natural Gas", "45027", "2018-10-03", 0.33, 0.251, 10.25, 10.1, None, 59.5, "Settled",
    "The state consumer office had recommended 9.1%. " + _dt, _ip + "d711a74d-3cc7-e811-8263-1458d04e1b18" + _ig + "45027_ord_20181003141022317.pdf",
    lab="Oct 3, 2018", filed="2017-12-20", appr_rb=2.111, appr_ror=7.1, appr_cod=6.5)

# Maryland
_md = "https://psc.maryland.gov/wp-content/uploads/"
_a21 = ("MD PSC 2021 annual report", _md + "2025/11/2021-MD-PSC-Annual-Report.pdf")
_a23 = ("MD PSC 2023 annual report", _md + "MD-PSC-2023-Annual-Report.pdf")
_a24 = ("MD PSC 2024 annual report", _md + "MD-PSC-2024-Annual-Report.pdf")
_pe = ("Potomac Edison 2023 financial report", "https://s27.q4cdn.com/655807321/files/non-sec_docs/2023/12/PE-12-31-2023-FINAL.pdf")
pr("MD", "Potomac Edison (Maryland)", "FirstEnergy", "Electric", "Case 9695", "2023-10-18", 50.4, 28.038, None, 9.5, None, 53.0, "Fully litigated",
   "A judge proposed $31.4M; the commission cut it on appeal, then added $0.7M in Jan 2024 to fix an error.", "MD PSC Order 90847, Oct 18, 2023", _md + "Order-90847-Order-on-PE-and-OPC-Appeals-2.pdf", _o)
D[-1].update(filed="2023-03-22", appr_rb=681.954, fsrc=dict(appr_roe=_pe, appr_eq=_pe))
_cga = ("Columbia Gas of Maryland 2021 report to the commission", _md + "2026/06/2021-Columbia-Gas-of-Maryland-Inc.pdf")
pr("MD", "Columbia Gas of Maryland", "NiSource", "Gas", "Case 9664", "2021-12-03", 6.301, 2.562, 10.85, None, None, None, "Fully litigated",
   "The $2.562M is the judge's proposed amount; the commission then changed two pay items, and the final figure is not stated. ROE not stated.", "MD PSC Order 90001, Dec 3, 2021",
   _md + "Order-No.-90001-Case-No.-9664-Order-on-Appeal-of-Proposed-Order.pdf", _o)
D[-1].update(filed="2021-05-14", req_ror=7.7, appr_ror=7.06, fsrc=dict(req_rev=_a21, appr_rev=_a21, req_roe=_a21, filed=_a21, req_ror=_a21, appr_ror=_cga))
pr("MD", "Columbia Gas of Maryland", "NiSource", "Gas", "Case 9701", "2023-10-26", 8.1, 5.2, None, None, None, None, "Settled",
   "Judge's proposed order approving the settlement became final. A renewable gas term was struck out. ROE not stated.", *_a23, _o)
D[-1].update(filed="2023-05-12")
_cgw = ("Columbia Gas of Maryland, regulatory information", "https://www.columbiagasmd.com/our-company/about-us/regulatory-information")
_cg25 = ("Columbia Gas of Maryland 2025 report to the commission", _md + "2026/05/Columbia-Gas-of-Maryland-Annual-Report-for-2025.pdf")
pr("MD", "Columbia Gas of Maryland", "NiSource", "Gas", "Case 9754", "2025-04-22", 8.7, 7.8, None, None, None, None, "Not stated",
   "Date is when the final order and new rates took effect. ROE not stated.", *_cgw)
D[-1].update(filed="2024-09-24", appr_ror=7.35, fsrc=dict(req_rev=_a24, appr_ror=_cg25))
_co = "A customer-owned cooperative, so no return on equity is set."
_mu = "A city-owned utility, so no return on equity is shown."
pr("MD", "Southern Maryland Electric Cooperative (SMECO)", "Southern Maryland Electric Cooperative", "Electric", "Case 9688", "2023-05-15", 15.75, 11.2, None, None, None, None, "Settled",
   _co + " Also recovers $41.4M of smart meter costs over 15 years.", *_a23, _o)
D[-1].update(filed="2022-12-01")
pr("MD", "Southern Maryland Electric Cooperative (SMECO)", "Southern Maryland Electric Cooperative", "Electric", "Case 9738", "2024-11-27", 37.9, 22.794, None, None, None, None, "Fully litigated",
   _co + " Rates were set on earning 1.80 times its debt costs, against 2.0 asked.", *_a24, _o)
D[-1].update(filed="2024-05-01")
pr("MD", "Easton Utilities (electric)", "Town of Easton", "Electric", "Case 9719", "2024-06-24", 4.4, 4.3, None, None, None, None, "Settled", _mu, *_a24, _o)
D[-1].update(filed="2024-01-25")
pr("MD", "Easton Utilities (gas)", "Town of Easton", "Gas", "Case 9719 (gas)", "2024-06-24", 0.52, 0.47, None, None, None, None, "Settled", _mu, *_a24, _o)
D[-1].update(filed="2024-01-25")
pr("MD", "Hagerstown Light Department", "City of Hagerstown", "Electric", "Case 9744", "2024-12-27", 2.359, 1.983, None, None, None, None, "Settled", _mu, *_a24, _o)
D[-1].update(filed="2024-06-13")

# Pennsylvania (settlements that state no ROE)
_pa = "https://www.puc.pa.gov/press-release/"
_p26 = ("PA PUC release, Jan 15, 2026", _pa + "2026/puc-approves-rate-case-settlements-with-wellsboro-electric-valley-energy-and-citizens-electric-company-of-lewisburg-1-15-26")
_nr = "The settlement states no return on equity."
pr("PA", "Citizens' Electric Company of Lewisburg", "Citizens' Electric Company", "Electric", "R-2022-3032369", "2022-12-08", 0.999, 0.93, None, None, None, None, "Settled",
   _nr + " A 1,250 kWh/month home's bill goes from $137.15 to about $147.69.", "PA PUC release, Dec 8, 2022", _pa + "2022/puc-approves-smaller-electric-rate-settlement-for-citizens-electric-company-of-lewisburg", _r)
pr("PA", "Valley Energy", "Valley Energy", "Gas", "R-2022-3032300", "2022-12-08", 1.0, 0.958, None, None, None, None, "Settled",
   _nr + " A 76 ccf/month home's bill goes from $65.35 to $72.27.", "PA PUC release, Dec 8, 2022", _pa + "2022/puc-approves-smaller-natural-gas-rate-increase-settlement-for-valley-energy", _r)
pr("PA", "Wellsboro Electric", "Wellsboro Electric", "Electric", "R-2025-3054392", "2026-01-15", 2.9, 1.8, None, None, None, None, "Settled",
   _nr + " A second step of $0.7M follows on Jan 29, 2027.", *_p26, _r)
pr("PA", "Valley Energy", "Valley Energy", "Gas", "R-2025-3054393", "2026-01-15", 1.6, 1.1, None, None, None, None, "Settled", _nr, *_p26, _r)
pr("PA", "Citizens' Electric Company of Lewisburg", "Citizens' Electric Company", "Electric", "R-2025-3054394", "2026-01-15", 1.79, 1.39, None, None, None, None, "Settled",
   "Not every party joined the settlement. " + _nr, *_p26, _r)

# California: Southwest Gas
_sw = ("CPUC D.26-08-002, dated Aug 13, 2026", "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M615/K529/615529806.PDF")
_sn = "A settlement covered costs (D.26-05-013, May 14, 2026); the commission decided the returns. The dollar increase granted is not stated."
_why = "The commission weighed bills and Southern California Gas's recent 9.78%, and allowed a bit more equity (50%) than the company actually holds (49.4%) to offset the lower return."
pr("CA", "Southwest Gas (Southern California)", "Southwest Gas Holdings", "Gas", "A.24-09-001", "2026-08-13", 36.61, None, 11.35, 10.0, 50.0, 50.0, "Partly settled",
   _sn + " Rates rise 22.36%; the ask fell to $33.4M in the settlement.", *_sw, _o)
D[-1].update(filed="2024-09", req_ror=7.74, appr_ror=7.07, roe_why=_why)
pr("CA", "Southwest Gas (Northern California and South Lake Tahoe)", "Southwest Gas Holdings", "Gas", "A.24-09-001 (north)", "2026-08-13", None, None, 11.35, 10.0, 50.0, 50.0, "Partly settled",
   _sn + " The two areas now share one set of rates, up 5.17%. First asked: a $2.79M cut in the north and +$9.85M in South Lake Tahoe.", *_sw, _o)
D[-1].update(filed="2024-09", req_ror=7.85, appr_ror=7.17, roe_why=_why)

# Wyoming: Montana-Dakota Utilities
_wy = "https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/"
pr("WY", "Montana-Dakota Utilities (Wyoming gas)", "MDU Resources", "Gas", "30013-415-GR-24", "2025-08-29", 2.588, 2.124, 10.8, 9.65, None, 50.177, "Settled",
   "+11.68%. The commission voted on Jun 24, 2025; rates began Aug 1.", "Wyoming PSC order, Aug 29, 2025", _wy + "d91d1e8f-4cd1-464e-8e5d-5631e0f07348", _o)
D[-1].update(filed="2024-10-31", appr_rb=30.793, req_ror=7.823, appr_ror=7.246, appr_cod=4.728, bill=8.12, bill_note="home using 89 dekatherms a year")
pr("WY", "Montana-Dakota Utilities (Wyoming)", "MDU Resources", "Electric", "20004-174-ER-25", "2026-04-30", 7.507, 5.848, 10.8, 9.7, None, 51.085, "Settled",
   "+18.63%. The commission voted on Mar 12, 2026; rates began Apr 1.", "Wyoming PSC order, Apr 30, 2026", _wy + "565562ab-6ce9-4d64-817b-e1a71d73e010", _o)
D[-1].update(filed="2025-06-30", appr_rb=99.445, req_ror=7.985, appr_ror=7.423, appr_cod=5.06)

# New York
pr("NY", "Corning Natural Gas", "Corning Natural Gas Holding", "Gas", "21-G-0394", "2022-06-16", None, 1.7, None, 9.25, None, None, "Settled",
   "3-year plan: +$1.7M, +$1.8M, +$1.7M, evened out across the years.", "Corning Natural Gas 8-K, June 2022", "https://www.sec.gov/Archives/edgar/data/1582244/000110465922072432/tm2218804d1_8k.htm")
D[-1].update(filed="2021-07-16")
# Batch 25 (round 22): KY, IA, IL, MA, MO, KS, HI, NH, SC
KO="https://psc.ky.gov/pscscf/"
pr("KY","Columbia Gas of Kentucky","NiSource","Gas","2024-00092","2024-12-30",23.773,14.293,10.8,9.75,52.64,52.64,"Settled","Commission approved the joint settlement. New rates from January 1, 2025. A January 2025 order struck wording on pipeline safety planning but left the rates in place.","KY PSC order, Dec 30, 2024",KO+"2024%20Cases/2024-00092//20241230_PSC_ORDER.pdf","order")
D[-1].update(filed="2024-05-23",appr_rb=509.471,req_ror=8.01,appr_ror=7.41,req_cod=4.88,appr_cod=4.8)
pr("KY","Delta Natural Gas","Essential Utilities","Gas","2024-00346","2025-07-01",10.91,7.773,10.95,9.75,52.76,52.76,"Settled","Commission approved the settlement. A lower 9.65% ROE applies to the pipe replacement program.","KY PSC order, Jul 1, 2025",KO+"2024%20Cases/2024-00346//20250701_PSC_ORDER.pdf","order")
D[-1].update(filed="2024-11-25",appr_rb=178.287,req_ror=7.91,appr_ror=7.27,appr_cod=4.51,bill=11.11,bill_note="residential customer using 4.56 Mcf a month")
pr("KY","Duke Energy Kentucky (gas)","Duke Energy","Gas","2025-00125","2025-12-23",26.387,21.549,10.75,9.8,None,52.649,"Settled","Commission accepted the joint stipulation, less $75,154 of rate case expense. A 9.7% ROE applies to capital riders. New rates from January 3, 2026.","KY PSC order, Dec 23, 2025",KO+"2025%20Cases/2025-00125//20251223_PSC_ORDER.pdf","order")
D[-1].update(filed="2025-06-02",appr_rb=548.954,appr_ror=7.511,appr_cod=5.051,bill=11.61,bill_note="residential customer using 5.1 Mcf a month, before gas costs")
pr("KY","East Kentucky Power Cooperative","East Kentucky Power Cooperative","Electric","2025-00208","2026-04-23",79.757,63.67,None,None,None,None,"Settled","Wholesale power cooperative, so no ROE is set. Rates are based on earning 1.5 times yearly interest costs. Commission accepted the joint settlement with changes and rejected an earnings-sharing mechanism.","KY PSC order, Apr 23, 2026","https://psc.ky.gov/order_vault/Orders_2026/202500208_04232026.pdf","order")
D[-1].update(filed="2025-08-01")
pr("KY","East Kentucky Power Cooperative","East Kentucky Power Cooperative","Electric","2021-00103","2021-09-30",43.0,36.35,None,None,None,None,"Settled","Wholesale power cooperative, so no ROE is set. The parties had agreed on $38.3M; the Commission approved less. Average home bills rise about $3.32 to $4.40 a month, depending on the local cooperative.","KY PSC news release, Sep 30, 2021","https://psc.ky.gov/agencies/psc/press/092021/0930_r01.pdf","release")
D[-1].update(filed="2021-04-01")
B21="https://www.sec.gov/Archives/edgar/data/1130464/000113046422000002/ex-99q42021earningsrelease.htm"
B24="https://www.sec.gov/Archives/edgar/data/1130464/000095017025014567/bkh-ex99.htm"
B24a="https://www.sec.gov/Archives/edgar/data/1130464/000095017024055713/bkh-ex99.htm"
pr("IA","Black Hills Energy (Iowa gas)","Black Hills Corp.","Gas","n/s (Black Hills Iowa 2021 case)","2021-12-28",None,3.7,None,9.6,None,50.0,"Settled","Another $2.2M moved from a rider into base rates. The safety and integrity rider was renewed for five years. New rates from January 1, 2022.","Black Hills Corp. earnings release (SEC), Q4 2021",B21)
pr("IA","Black Hills Energy (Iowa gas)","Black Hills Corp.","Gas","n/s (Black Hills Iowa 2024 case)","2025-01-01",20.7,15.0,10.5,None,51.0,None,"Settled","Date is when final rates took effect; the approval date was not found. The settlement states no ROE or equity share.","Black Hills Corp. earnings release (SEC), Q4 2024",B24)
_s=("Black Hills Corp. earnings release (SEC), Q1 2024",B24a)
D[-1].update(filed="2024-05-01",appr_ror=7.21,fsrc=dict(req_rev=_s,req_roe=_s,req_eq=_s))
A24="https://s25.q4cdn.com/253745149/files/doc_financials/2024/q1/2023_Q1-5_9d.pdf"
A25="https://s25.q4cdn.com/253745149/files/doc_financials/2025/q3/AQN-2025-Q3-Financials.pdf"
A26="https://s25.q4cdn.com/253745149/files/doc_financials/2026/q2/AQN-Q2-Financials-8_7b.pdf"
AQ="Algonquin Power & Utilities"
pr("IL","Liberty Utilities (Midstates, Illinois gas)",AQ,"Gas","24-0043","2024-10-31",4.1,3.2,10.8,9.9,54.0,None,"Fully litigated","The company first asked for $5.3M. The state calls the increase \"nearly $3.2 million.\"","Illinois Commerce Commission release, Nov 1, 2024","https://ltgov.illinois.gov/news/press-release.30593.html","release")
_s=("Algonquin quarterly report, Q1 2024",A24)
D[-1].update(filed="2023-12-20",fsrc=dict(req_eq=_s,filed=_s))
pr("MA","Liberty Utilities (New England Natural Gas)",AQ,"Gas","D.P.U. 25-85","2026-03-27",55.8,45.3,9.9,9.3,53.0,52.9,"Settled","New rates from April 1, 2026.","Algonquin quarterly report, Q2 2026",A26)
D[-1].update(filed="2025-06",fsrc=dict(docket=("Massachusetts DPU rate case list","https://www.mass.gov/info-details/rate-cases-for-natural-gas-utilities"),filed=("North Star Reporter, Feb 9, 2026","https://northstarreporter.com/2026/02/09/settlement-reached-in-liberty-utilities-gas-rate-increase/")))
pr("MA","Eversource Gas Company of Massachusetts (formerly Columbia Gas of Massachusetts)","Eversource Energy","Gas","D.P.U. 20-59","2020-10-07",None,13.0,None,9.7,None,53.25,"Settled","Eight-year rate plan approved with Eversource's purchase of the company. The $13M increase started November 1, 2021, and another $10M on November 1, 2022. Rate base is reset in November 2024 and November 2027.","Eversource 8-K exhibit (SEC), Oct 2020","https://www.sec.gov/Archives/edgar/data/72741/000110465920120985/tm2034838d1_ex99-3.htm")
_s=("Algonquin quarterly report, Q3 2025",A25)
pr("MO","Liberty Utilities (Midstates, Missouri gas)",AQ,"Gas","GR-2024-0106","2025-01-02",13.2,9.1,10.8,None,52.92,None,"Settled","The settlement states no ROE for base rates. New rates from January 8, 2025.","MO PSC order, Jan 2, 2025","https://efis.psc.mo.gov/Document/Display/812684","order")
D[-1].update(filed="2024-02-09",fsrc=dict(req_rev=_s,req_roe=_s,req_eq=_s))
pr("MO","Empire District Electric (Liberty, Missouri)",AQ,"Electric","ER-2021-0312","2022-03-09",79.9,35.516,None,None,None,None,"Settled","Commission approved four partial settlements. No ROE found in the parts of the order we could read.","MO PSC order, Mar 9, 2022","https://efis.psc.mo.gov/Document/Display/91049","order")
D[-1].update(filed="2021-05-28",fsrc=dict(req_rev=("MO PSC suspension order, Jun 2, 2021","https://efis.psc.mo.gov/Document/Display/374660")))
pr("MO","Empire District Electric (Liberty, Missouri)",AQ,"Electric","ER-2024-0261","2026-01-14",152.8,97.0,10.0,None,53.0,None,"Settled","The increase is phased in over three years and was held back until billing and service targets were met; rates started August 3, 2026. The order cites larger asks from other stages of the case. The settlement sets no ROE or equity share.","MO PSC order, Jan 14, 2026","https://efis.psc.mo.gov/Document/Display/862899","order")
D[-1].update(filed="2024-11-06",fsrc=dict(req_rev=("MO PSC news release, 2026","https://psc.mo.gov/Electric/PSC_Approves_Tariffs_in_Empire_Electric_Rate_Case_with_Additional_Required_Reporting_-_pr-27-07"),filed=("Algonquin quarterly report, Q2 2026",A26)))
pr("KS","Empire District Electric (Liberty, Kansas)",AQ,"Electric","26-EPDE-0180-RTS","2026-07-21",15.8,8.775,None,None,None,None,"Settled","Phased in over two years from August 1, 2026. The settlement states no ROE.","Kansas Reflector, Jul 21, 2026","https://kansasreflector.com/2026/07/21/southeast-kansas-empire-district-customers-to-see-28-average-monthly-rate-hike/")
D[-1].update(filed="2025-12",bill=14.73,bill_note="home using about 1,000 kWh a month, first year; another $12.98 in the second",fsrc=dict(docket=("KCC case page","https://kcc-connect.kcc.ks.gov/s/case/500cr00000d8PJ3AAM/26epde0180rts?tabset-d4b00=2")))
pr("HI","Kauai Island Utility Cooperative","Kauai Island Utility Cooperative","Electric","2022-0208","2025-05-09",16.7,None,None,None,None,None,"Settled","Member-owned cooperative, so no ROE is set. The final order kept the interim rates in place since late 2023, about 7.95% higher than before; the ask was 9.42%.","KIUC rate case page","https://kiuc.coop/2023-rate-case-information")
D[-1].update(filed="2022-12-28")
pr("NH","Liberty Utilities (EnergyNorth Natural Gas)",AQ,"Gas","DG 23-067","2025-08-26",27.5,8.7,10.35,None,55.0,None,"Settled","The settlement kept the temporary rates in place since October 2023. No new ROE is stated. New rates from September 1, 2025.","Algonquin quarterly report, Q3 2025",A25)
D[-1].update(filed="2023-07-27")
ORS="https://www.scstatehouse.gov/reports/ORS/ORS%20Study%20of%20the%20Natural%20Gas%20Rate%20Stabilization%20Act%20of%202005%20(December%202021)%20Final.pdf"
_oday={"2019-730":"2019-10-15","2020-701":"2020-10-14"}  # order dates the study states; the rest have only the start date of rates
def _sc(u,h,dk,o,y,a,g,roe,new,out):
    n="Yearly review under the state's gas rate law, Order No. %s."%o
    n+=(" New rates from November 1, %d."%y if o in _oday else " Date is when rates took effect.")
    n+=(" The ROE was settled in this review." if new else " It used the existing %.2f%% ROE."%roe)
    pr("SC",u,h,"Gas",dk,_oday.get(o,"%d-11-01"%y),a,g,None,roe if new else None,None,None,out,n,"SC Office of Regulatory Staff study, Dec 2021",ORS,"release")
for a in [("2016-7-G","2016-705",2016,14.910,7.655,10.2,0),("2017-7-G","2017-624",2017,17.553,5.829,10.2,0),("2018-7-G","2018-679",2018,-5.687,-13.856,10.2,0),("2019-7-G","2019-730",2019,16.964,10.127,9.9,1),("2020-7-G","2020-702(A)",2020,12.446,4.101,9.8,1),("2021-7-G","2021-664",2021,20.606,10.765,9.8,1)]:
    _sc("Piedmont Natural Gas (South Carolina)","Duke Energy",*a,"Settled")
for a in [("2016-6-G","2016-704",2016,4.387,4.086,10.25,0),("2017-6-G","2017-623",2017,9.022,8.634,10.25,0),("2018-6-G","2018-678",2018,-18.737,-19.717,10.25,0),("2019-6-G","2019-729",2019,7.107,6.273,10.25,0),("2020-6-G","2020-701",2020,8.631,6.327,9.9,1),("2021-6-G","2021-663(A)",2021,8.774,6.993,10.25,0)]:
    _sc("Dominion Energy South Carolina (gas)","Dominion Energy",*a,"Settled" if a[6] else "Not stated")
# Batch 26 (round 23), Dec 23, 2026: TN 10, WI 9, MN 3, VT 2
TP="https://tpucdockets.tn.gov/archive/filings/"
_cad=("Tennessee Consumer Advocate filing, Docket 26-00009, Apr 24, 2026","https://tpucdockets.tn.gov/filings/2026/2600009z.pdf")
_co=" The review uses the existing 9.80% ROE."
def _tn(u,h,s,dk,dt,rr,ar,rq,aq,ae,out,note,lab,url,**k):
    pr("TN",u,h,s,dk,dt,rr,ar,rq,aq,None,ae,out,note,"Tennessee PUC order, "+lab,url,"order"); D[-1].update(**k)
_tn("Kingsport Power (AEP Appalachian Power)","American Electric Power","Electric","21-00107","2022-10-25",6.9,5.75,10.2,9.5,48.9,"Settled","Commission approved the settlement on August 8, 2022. Residential total bills rise 2.92% on average.","Oct 25, 2022",TP+"2021/2100107dq.pdf",filed="2021-11-17",req_rb=147.0,appr_rb=134.543,req_ror=6.36,appr_ror=6.02,appr_cod=3.14)
def _at(dk,dt,rr,ar,ae,ror,out,note,lab,url,filed):
    _tn("Atmos Energy (Tennessee)","Atmos Energy","Gas",dk,dt,rr,ar,None,None,ae,out,"Yearly rate review. "+note+_co,lab,url)
    if filed: D[-1].update(filed=filed)
    if ror: D[-1].update(appr_ror=ror,fsrc=dict(appr_eq=_cad,appr_ror=_cad))
_at("22-00010","2022-09-14",3.662,2.466,60.59,7.53,"Fully litigated","Approved at the amount in the company's rebuttal, June 20, 2022.","Sep 14, 2022",TP+"2022/2200010ab.pdf","2022-02-01")
_at("23-00008","2023-06-22",0.027,-1.157,62.2,7.58,"Settled","Commission vote May 8, 2023.","Jun 22, 2023",TP+"2023/2300008z.pdf",None)
_at("24-00006","2024-07-29",20.39,19.416,62.38,7.64,"Settled","Includes $5.1M to make up a past shortfall. Commission vote May 20, 2024.","Jul 29, 2024",TP+"2024/2400006x.pdf","2024-01-30")
_at("25-00007","2025-07-15",1.718,1.432,61.05,7.63,"Settled","Commission vote May 29, 2025.","Jul 15, 2025",TP+"2025/2500007y.pdf","2025-01-31")
_at("26-00009","2026-07-22",14.678,11.861,58.0,None,"Settled","The settlement caps the equity share at 58%; the company's actual share was 60.47%. Commission vote June 1, 2026.","Jul 22, 2026","https://tpucdockets.tn.gov/filings/2026/2600009ao.pdf",None)
_tn("Chattanooga Gas","Southern Company","Gas","22-00032","2022-10-28",8.021,7.912,None,None,None,"Not stated","Yearly rate review. Rates can rise by no more than $6.8M a year. Commission vote August 8, 2022. The order states no ROE.","Oct 28, 2022",TP+"2022/2200032ap.pdf",filed="2022-04-20",appr_ror=7.12)
_tn("Chattanooga Gas","Southern Company","Gas","24-00024","2025-01-16",8.423,8.778,None,None,None,"Settled","Yearly rate review. The company updated its figure to $8.778M during the case. Rates can rise by no more than $6.8M a year. Commission vote August 12, 2024. The order states no ROE.","Jan 16, 2025",TP+"2024/2400024v.pdf",filed="2024-04-19",appr_ror=7.12)
_tn("Piedmont Natural Gas (Tennessee)","Duke Energy","Gas","23-00035","2023-12-04",41.561,40.209,None,None,50.09,"Settled","Yearly rate review. Commission vote September 11, 2023."+_co,"Dec 4, 2023",TP+"2023/2300035an.pdf",filed="2023-05-19",appr_rb=1067.764)
_tn("Piedmont Natural Gas (Tennessee)","Duke Energy","Gas","25-00036","2025-11-26",None,10.416,None,None,47.89,"Settled","Yearly rate review: $8.5M for the coming year and $1.9M for the past one. Commission vote September 15, 2025."+_co,"Nov 26, 2025",TP+"2025/2500036ah.pdf",filed="2025-05-20",appr_rb=1379.891,appr_ror=6.95,appr_cod=4.27)

pr("VT","Vermont Gas Systems (VGS)","Energir","Gas","24-2137-TF","2024-08-12",None,None,None,9.66,None,50.0,"Not stated","Base rates rise 9.42% from November 1, 2024. The order gives no dollar amount. The ROE is reset each year from Treasury yields.","Vermont PUC order, Aug 12, 2024","https://vgsvt.com/wp-content/uploads/2024/08/2024-08-12-PUC-Order-re-Annual-Base-Rate-effective-November-2024.pdf","order")
_vg=("VGS filing to the Vermont PUC, Jun 30, 2025","https://vgsvt.com/wp-content/uploads/2026/06/2025-06-30-VGS-Compliance-Filing.pdf")
D[-1].update(appr_rb=272.778,appr_cod=4.77,fsrc=dict(appr_roe=_vg,appr_rb=_vg,appr_cod=_vg))
pr("VT","Vermont Electric Cooperative","Vermont Electric Cooperative","Electric","24-3432-TF","2025-08-13",None,4.514,None,None,None,None,"Not stated","Member-owned cooperative, so no ROE is set. Rates rise 4.84% from January 1, 2025, and are based on earning twice its yearly interest costs.","Vermont PUC order, Aug 13, 2025","https://vermontelectric.coop/client_media/files/Final_2025_Rate_Order.pdf","order")

_a24=("ALLETE 2024 annual report","https://allete.blob.core.windows.net/allete/Documents/Investors/AnnualReports/2024AR.pdf")
_n17=("Wisconsin PSC notice, Apr 18, 2024","https://apps.psc.wi.gov/ERF/ERFview/viewdoc.aspx?docid=498379")
SW="Superior Water, Light and Power"
for s,g,rr,ar in [("Electric","",2.031,1.3),("Gas"," (gas)",3.444,3.1)]:
    pr("WI",SW,"ALLETE",s,"5820-UR-117"+g,"2024-12-12",rr,ar,10.0,9.8,55.0,55.0,"Fully litigated","New rates from January 1, 2025. Water rates were decided in the same case.","Superior Telegram, Dec 13, 2024","https://finance.yahoo.com/news/regulators-set-superior-utility-rate-045900483.html")
    D[-1].update(filed="2024-03-29",fsrc=dict(req_rev=_n17,docket=_n17,req_roe=_a24,appr_roe=_a24,req_eq=_a24,appr_eq=_a24,filed=_a24))
for s,g in [("Electric",""),("Gas"," gas")]:
    pr("WI",SW,"ALLETE",s,"n/s (Superior 2022%s case)"%g,"2022-12-20",None,None,10.4,10.0,55.0,55.0,"Not stated","Electric, gas and water together: $3.3M granted of $4.3M asked. No split in dollars is given. New rates from January 1, 2023.","ALLETE 2022 annual report","https://www.allete.com/Content/Documents/Investors/AnnualReports/2022AR.pdf")
for s,g in [("Electric",""),("Gas"," gas")]:
    pr("WI",SW,"ALLETE",s,"n/s (Superior 2018%s case)"%g,"2018-12-20",None,None,10.5,10.4,55.41,55.0,"Not stated","Electric, gas and water together: about $1.3M a year. No split in dollars is given. New rates from January 1, 2019.","ALLETE 10-K for 2018 (SEC)","https://www.sec.gov/Archives/edgar/data/66756/000006675619000023/ale12312018-10k.htm")
_cb=("Citizens Utility Board of Wisconsin","https://cubwi.org/alliant-energy-rate-hike-for-2026-2027/")
_rw=("RENEW Wisconsin","https://www.renewwisconsin.org/psc-approves-rate-case-settlement-with-alliant/")
for s,g,rr,ar,y2,rb in [("Electric","",120.0,79.0,73,6200.0),("Gas"," (gas)",8.5,7.0,5,600.0)]:
    pr("WI","Wisconsin Power and Light","Alliant Energy",s,"6680-UR-125"+g,"2025-11-06",rr,ar,9.9,9.8,None,None,"Settled","Another $%dM in 2027. The commission approved the settlement without changes; the figures are the settlement's. Equity share is 53%%, or about 54.5%% as counted for rates."%y2,"Alliant Energy settlement summary, Sep 2025","https://s201.q4cdn.com/991130938/files/doc_presentations/2025/Sep/03/WPL-Rate-Review-Settlement-Sept2025.pdf")
    D[-1].update(filed="2025-04",appr_rb=rb,fsrc=dict(req_rev=_cb,req_roe=_cb,filed=_cb,date=_rw))
_mg="https://www.mgeenergy.com/MGEEnergy/media/Library/documents/financial-updates/20251107-financial-update.pdf"
_cm=("Citizens Utility Board of Wisconsin","https://cubwi.org/mge-rate-hike-for-2024/")
pr("WI","Madison Gas and Electric","MGE Energy","Gas","3270-UR-125 (gas)","2023-11-03",6.0,None,9.8,9.7,None,56.13,"Not stated","Date of the commission's vote. Gas rates rise 2.44% in 2024 and 1.32% in 2025. The dollar amount granted is not in the source.","MGE Energy investor update, Nov 2025",_mg)
D[-1].update(filed="2023-04",appr_rb=335.5,fsrc=dict(req_rev=_cm,req_roe=_cm,filed=_cm,date=_cm,docket=_cm))

_pl=("Minnesota PUC rate case list","https://mn.gov/puc/activities/financial-analysis/general-rate-case/")
_gj=("Judge's report, GR-24-350","https://mn.gov/cah/assets/71-2500-40492-itm-application-of-greater-minnesota-gas-inc-for-authority-to-increase-rates-for-natural-gas-utility-service-in-minnesota_tcm19-697175.pdf")
pr("MN","Greater Minnesota Gas","Greater Minnesota Gas","Gas","G-022/GR-24-350","2025-11-26",1.4,1.3,10.15,10.0,51.08,None,"Fully litigated","The company later trimmed its ask to $1.36M. New rates from January 1, 2026.","Minnesota PUC news release, Oct 13, 2025","https://content.govdelivery.com/accounts/MNPUBUC/bulletins/3f68d78","release")
D[-1].update(filed="2024-11-01",fsrc=dict(date=_pl,docket=_pl,req_rev=_gj,req_roe=_gj,req_eq=_gj,filed=_gj))
_dj=("Judge's report, GR-24-400","https://mn.gov/cah/assets/65-2500-40635-itm-application-of-dakota-electric-association-for-authority-to-increase-rates-for-electric-service-in-minnesota_w-appendix-a_tcm19-709911.pdf")
pr("MN","Dakota Electric Association","Dakota Electric Association","Electric","E-111/GR-24-400","2026-01-16",23.8,20.9,None,None,None,None,"Settled","Member-owned cooperative, so no investor ROE is set.","Minnesota PUC news release, Dec 12, 2025","https://content.govdelivery.com/accounts/MNPUBUC/bulletins/3ff96fe","release")
D[-1].update(filed="2024-12-30",req_ror=5.3,appr_ror=5.14,fsrc=dict(date=_pl,docket=_dj,filed=_dj,req_ror=_dj,appr_ror=_dj))
_xj=("Judge's report on the settlement, GR-21-678","https://mn.gov/cah/assets/2500-38002-northern-states-power-xcel-energy-puc-recommendation-approve-settlement_tcm19-552919.pdf")
pr("MN","Northern States Power-Minnesota","Xcel Energy","Gas","G-002/GR-21-678","2023-03-23",35.629,20.888,10.5,9.57,None,None,"Settled","Rates rise 2.7%, against 6.6% asked. The final rates were below the interim ones, so customers got $4.0M back.","Minnesota PUC news release, Mar 24, 2023","https://content.govdelivery.com/accounts/MNPUBUC/bulletins/350bbd6","release")
D[-1].update(filed="2021-11-01",req_ror=7.46,appr_ror=6.97,bill=2.56,bill_note="residential gas customer",fsrc={k:_xj for k in("docket","filed","req_roe","appr_roe","req_ror","appr_ror")})
# Batch 27 (round 24), Dec 23, 2026: SC 4, NV 1, VA 1, IL 1. Orders on blocked sites; figures from other public sources.
_ccl=("Coastal Conservation League, Sep 17, 2024","https://coastalconservationleague.org/blog/19512")
_ors=("South Carolina Office of Regulatory Staff ROE table, Q4 2024","https://ors.sc.gov/sites/scors/files/Documents/Regulatory/electricNaturalGas/Electricity/Electric%20and%20Gas%20Utility%20ROE%20Q4%202024.pdf")
_dar=("Duke Energy 2025 annual report","https://s201.q4cdn.com/583395453/files/doc_downloads/2026/Duke-Energy-2025-Annual-Report-vFINAL.pdf")
pr("SC","Dominion Energy South Carolina","Dominion Energy","Electric","2024-34-E","2024-08-29",303.0,219.0,None,9.94,None,52.51,"Settled","Amounts are from the settlement of July 12, 2024, which the commission approved on August 29, 2024.","Dominion Energy South Carolina release, Jul 12, 2024","https://s205.q4cdn.com/611413639/files/doc_news/Dominion-Energy-South-Carolina-South-Carolina-Office-of-Regulatory-Staff-Intervenors-File-Comprehensive-Settlement-of-General-Electri-DL1PX.pdf")
D[-1].update(filed="2024-03-01",fsrc=dict(date=_ccl,appr_roe=_ors,filed=("South Carolina Office of Regulatory Staff","https://ors.sc.gov/sites/scors/files/Documents/Regulatory/electricNaturalGas/Electricity/DESC-Rate-Increase-Request-2024-34-E-Final.pdf")))
pr("SC","Duke Energy Progress","Duke Energy","Electric","2025-154-E","2026-02-01",75.0,40.0,10.85,9.99,53.0,53.0,"Settled","The date is when new rates took effect; approval came shortly before. The increase is $51M before $10M of tax credits returned to customers.","Duke Energy 8-K exhibit, Oct 2025","https://www.sec.gov/Archives/edgar/data/1326160/000110465925103832/tm2529676d1_ex99-1.htm")
D[-1].update(filed="2025-06-12",req_rb=2300.0,appr_rb=2200.0,req_ror=7.65,appr_ror=7.2,fsrc=dict(date=_dar,appr_rev=_dar,appr_roe=_dar,appr_eq=_dar))
pr("SC","Duke Energy Carolinas","Duke Energy","Electric","2025-172-E","2026-03-01",151.0,19.0,10.85,9.99,53.0,53.0,"Settled","The date is when new rates took effect; approval came shortly before. The increase is about $74M before tax credits returned to customers.","Duke Energy 8-K exhibit, 2025","https://www.sec.gov/Archives/edgar/data/1326160/000110465925109638/tm2530955d1_ex99-1.htm")
D[-1].update(filed="2025-07-01",req_rb=8100.0,appr_rb=7900.0,req_ror=7.87,appr_ror=7.41,fsrc=dict(date=_dar,appr_rev=_dar,appr_roe=_dar,appr_eq=_dar))
pr("SC","Piedmont Natural Gas (South Carolina)","Duke Energy","Gas","2022-89-G","2022-09-15",None,None,None,9.3,None,None,"Not stated","The date is the commission's directive; new rates were due November 1, 2022. The source states only the ROE.","South Carolina Office of Regulatory Staff ROE table, Q2 2022","https://ors.sc.gov/sites/scors/files/Documents/Regulatory/electricNaturalGas/Electricity/ROE%20Table%202022Q2.pdf","release")
D[-1].update(filed="2022-04-01")
pr("NV","Nevada Power (NV Energy)","Berkshire Hathaway Energy","Electric","23-06007","2023-12-18",93.0,37.1,10.2,9.5,None,None,"Not stated","New rates from January 1, 2024.","Las Vegas Review-Journal, Jan 5, 2024","https://www.reviewjournal.com/?p=2975747")
_nv=("Nevada Power 2025 rate filing, Volume 2","https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/south/grc/NPC-Volume-2.pdf")
D[-1].update(fsrc=dict(date=("Western Resource Advocates, Dec 19, 2023","https://westernresourceadvocates.org/?p=18340"),docket=_nv,appr_roe=_nv))
pr("VA","Virginia Natural Gas","Southern Company Gas","Gas","PUR-2020-00095","2021-09-14",50.0,43.0,None,9.5,None,51.9,"Settled","Includes $14M for pipe replacement already being collected under the SAVE program. The request is stated as about $50M.","Southern Company 10-K for 2021 (SEC)","https://www.sec.gov/Archives/edgar/data/3153/000009212222000003/R54.htm")
D[-1].update(filed="2020-06")
pr("IL","Commonwealth Edison (ComEd)","Exelon","Electric","n/s (ComEd 2021 formula update)","2021-12-01",51.0,46.0,None,7.36,None,None,"Not stated","Yearly formula rate update for 2022: a $37M increase plus $9M to true up 2020. The ROE is set by formula from Treasury yields.","Exelon 10-K for 2021 (SEC)","https://www.sec.gov/Archives/edgar/data/8192/000110935722000039/R9.htm")
D[-1].update(filed="2021-04-16",appr_ror=5.72)
# Batch 28 (round 25), Dec 23, 2026: TX transmission and city utilities, LA yearly reviews, PA small utilities, OH, OK. LABELS at the end.
_P="https://www.puc.pa.gov/press-release/"
_u=_P+"2025/puc-approves-rate-case-settlements-with-pike-county-light-power-for-electric-and-natural-gas-distribution-services-8-28-25"
pr("PA","Pike County Light & Power","Corning Natural Gas Holding","Electric","R-2024-3052359","2025-08-28",1.8746,1.59,None,None,None,None,"Settled","The request was $2.1439M counting $269,300 already collected through the system improvement charge.","PA PUC release, Aug 28, 2025",_u,"release")
D[-1].update(bill=8.28,bill_note="674 kWh a month: $146.31 to $154.59")
pr("PA","Pike County Light & Power (gas)","Corning Natural Gas Holding","Gas","R-2024-3052357","2025-08-28",0.9059,0.825,None,None,None,None,"Settled","In two steps: $0.495M from October 15, 2025, and $0.330M from October 15, 2026. A weather adjustment clause was not adopted.","PA PUC release, Aug 28, 2025",_u,"release")
D[-1].update(bill=25.91,bill_note="80 Ccf a month: $127.00 to $152.91 in the first step, then $172.35")
pr("PA","Pike County Light & Power","Corning Natural Gas Holding","Electric","R-2020-3022135","2021-07-15",1.933,1.4,None,None,None,None,"Settled","","PA PUC release, Jul 15, 2021",_P+"2021/puc-approves-lower-rate-increase-than-requested-for-pike-county-light-power-co","release")
D[-1].update(filed="2020-10",bill=12.59,bill_note="Average home: $103.90 to $116.49 a month")
pr("PA","Pike County Light & Power (gas)","Corning Natural Gas Holding","Gas","R-2020-3022134","2021-06-17",0.262,0.225,9.75,None,None,None,"Settled","","PA PUC release, Jun 17, 2021",_P+"2021/puc-approves-settlement-for-pike-county-light-power-s-natural-gas-rate-increase-request","release")
_pk=("PA PUC judge's recommended decision","https://www.puc.pa.gov/pcdocs/1702432.pdf")
D[-1].update(filed="2020-10-26",bill=14.92,bill_note="Average home: $109.93 to $124.85 a month",fsrc=dict(req_roe=_pk,filed=_pk))
pr("PA","National Fuel Gas Distribution (Pennsylvania)","National Fuel Gas","Gas","R-2022-3035730","2023-06-15",28.1,23.0,None,None,None,None,"Settled","","PA PUC release, Jun 15, 2023",_P+"2023/puc-approves-settlement-for-smaller-than-requested-increase-in-rates-for-national-fuel-gas","release")
D[-1].update(bill=6.84,bill_note="84 ccf a month: $99.93 to $106.77")
pr("PA","Leatherstocking Gas","Corning Natural Gas Holding","Gas","R-2022-3032764","2023-02-09",0.7012,0.645,None,None,None,None,"Settled","In two steps: $0.520M from April 1, 2023, and $0.125M from April 1, 2024.","PA PUC release, Feb 9, 2023",_P+"2023/puc-approves-rate-settlement-with-leatherstocking-gas-company-llc-for-natural-gas-services-in-susquehanna-and-bradford-counties","release")
D[-1].update(filed="2022-07-01",bill=46.59,bill_note="79 Ccf a month: $95.21 to $141.80 in the first year")
# Ohio
_so=("Ohio Consumers' Counsel fact sheet","https://www.occ.ohio.gov/index.php/factsheet/suburban-natural-gas-25-0553-ga-air")
pr("OH","Suburban Natural Gas","","Gas","25-0553-GA-AIR","2026-03-18",1.64,1.19,11.7,9.75,None,None,"Settled","Includes $8,000 a year of bill payment assistance.","PUCO bulletin, Mar 2026","https://content.govdelivery.com/accounts/OHPUC/bulletins/40ee92c","release")
D[-1].update(bill=4.73,bill_note="Average home, per month",fsrc=dict(req_rev=_so,req_roe=_so))
pr("OH","Duke Energy Ohio (gas)","Duke Energy","Gas","22-507-GA-AIR","2023-11-01",49.0,32.0,None,9.6,None,52.32,"Partly settled","The Ohio Consumers' Counsel opposed the settlement; the state supreme court upheld the order in 2026. It also changed the caps on the rider for capital spending.","Duke Energy 10-K for 2023, as filed in Florida","https://www.floridapsc.com/library/filings/2024/01488-2024/01488-2024.pdf")
D[-1].update(filed="2022-06",fsrc=dict(docket=("Ohio Supreme Court, 2026-Ohio-2064","https://www.supremecourt.ohio.gov/rod/docs/pdf/0/2026/2026-Ohio-2064.pdf")))
# Oklahoma
pr("OK","Summit Utilities Oklahoma","Summit Utilities","Gas","PUD2025-000028","2026-01-01",4.937453,4.4,10.75,None,None,None,"Not stated","The date is when new rates took effect; approval came shortly before.","Southwest Ledger, 2025","https://www.southwestledger.news/node/21546")
D[-1].update(filed="2025-06-27",req_ror=7.77)
# Louisiana
_L="https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
_K="Yearly review under the rate stabilization plan. The ROE range of 9.45% to 10.45% was set earlier and did not change."
_ce="CenterPoint Energy"
for _un,_dk,_dt,_amt,_n,_sl,_f,_t in [
 ("CenterPoint Energy Arkla (Louisiana)","U-35740","2021-01-04",2.488707," The company had earned 6.21%.","LPSC order U-35740","p%2Fc1CstDNLo%3D","order"),
 ("CenterPoint Energy Entex (Louisiana)","U-35739","2021-01-12",-0.936242," The company had earned 10.79%.","LPSC order U-35739","McFVTVP7dhk%3D","order"),
 ("CenterPoint Energy Arkla (Louisiana)","U-36151","2022-01-04",-0.874032,"","LPSC bulletin, Jan 2022","7mPrvMwY7%2Fg%3D","release"),
 ("CenterPoint Energy Entex (Louisiana)","U-36152","2022-01-04",7.491561,"","LPSC bulletin, Jan 2022","7mPrvMwY7%2Fg%3D","release"),
 ("CenterPoint Energy Entex (Louisiana)","U-37386","2025-04-25",5.577232,"","LPSC bulletin, May 2025","2un1oAOjOhE%3D","release"),
]:
    pr("LA",_un,_ce,"Gas",_dk,_dt,None,_amt,None,None,None,None,"Settled" if _t=="order" else "Not stated",_K+_n,_sl,_L+_f,_t)
pr("LA","Delta South Louisiana Gas","Delta Utilities","Gas","U-37742","2026-07-17",None,7.440653,None,None,None,None,"Not stated","Yearly review under the rate stabilization plan. The company had earned 5.51%. The ROE range is 9.45% to 10.45%. Formerly CenterPoint Energy's Entex system.","LPSC order U-37742",_L+"Cf9vHzDd6do%3D","order")
pr("LA","CenterPoint Energy Arkla (Louisiana)",_ce,"Gas","U-37346","2025-04-25",None,None,None,9.95,None,None,"Not stated","Renews the rate stabilization plan with a midpoint ROE of 9.95%. No revenue change is set here; the yearly review approved the same day (U-37385) added $6.488614M.","LPSC order U-37346",_L+"3wkI%2FY%2F2kR0%3D","order")
D[-1].update(filed="2024-08-01")
_A="Atmos Energy (Louisiana)"
pr("LA",_A,"Atmos Energy","Gas","U-35525","2021-01-12",None,14.780953,None,None,None,None,"Not stated","Yearly review under the rate stabilization clause.","LPSC order U-35525",_L+"40iBbR23M4I%3D","order")
pr("LA",_A,"Atmos Energy","Gas","U-35535","2021-04-15",None,None,9.8,None,None,None,"Not stated","Reviews the terms of the rate stabilization clause. The order sets an overall return of 7.30% and states no separate ROE.","LPSC order U-35535",_L+"Ee8QFUyXR5E%3D","order")
D[-1].update(filed="2020-04-14",appr_ror=7.3)
pr("LA",_A,"Atmos Energy","Gas","U-35951","2021-08-10",14.236397,0.0,None,None,None,None,"Not stated","Yearly review under the rate stabilization clause; no increase was allowed.","LPSC order U-35951",_L+"xQuAPmVQcKM%3D","order")
D[-1].update(filed="2021-03-31",appr_ror=7.3)
pr("LA",_A,"Atmos Energy","Gas","U-36721","2023-09-18",None,14.465645,None,None,None,None,"Not stated","Yearly review under the rate stabilization clause.","LPSC bulletin, Sep 2023",_L+"xV%2FdigdJFTM%3D","release")
pr("LA",_A,"Atmos Energy","Gas","U-37185","2024-08-28",None,35.479071,None,None,None,None,"Not stated","Yearly review under the rate stabilization clause.","LPSC bulletin, Sep 2024",_L+"4z53UNhk6qg%3D","release")
_R="Yearly review under the rate stabilization plan."
pr("LA","South Coast Gas","","Gas","U-36173","2022-03-18",None,0.28397265,None,None,None,None,"Not stated",_R,"LPSC order U-36173",_L+"bAUxzdZkzgw%3D","order")
pr("LA","South Coast Gas","","Gas","U-37777","2026-03-16",None,-1.473879,None,None,None,None,"Not stated",_R,"LPSC bulletin, Mar 2026",_L+"5E2yps6JHIE%3D","release")
pr("LA","Pierre Part Natural Gas","","Gas","U-36180","2022-03-18",None,0.007268,None,None,None,None,"Not stated",_R,"LPSC bulletin, Mar 2022",_L+"vPaY9PTs7ho%3D","release")
pr("LA","Pierre Part Natural Gas","","Gas","U-37774","2026-03-16",None,-0.225885,None,None,None,None,"Not stated",_R,"LPSC bulletin, Mar 2026",_L+"5E2yps6JHIE%3D","release")
pr("LA","Washington-St. Tammany Electric Cooperative","Member-owned cooperative","Electric","U-37573","2025-10-13",None,0.587732,None,None,None,None,"Not stated","","LPSC bulletin, Oct 2025",_L+"kN98sodlsuE%3D","release")
_en=("Entergy 10-K for 2023 (SEC)","https://www.sec.gov/Archives/edgar/data/7323/000006598424000012/R11.htm")
_ed=("Alliance for Affordable Energy, Sep 2023","https://www.all4energy.org/watchdog/new-orleans-city-council-approves-an-increase-in-eno-revenues")
_ek="Yearly formula review for 2022 (Resolution R-23-423). The 9.35% ROE was set in 2019 and did not change."
pr("LA","Entergy New Orleans","Entergy","Electric","UD-18-07 (2023 review)","2023-09-07",17.4,10.5,None,None,None,None,"Not stated",_ek+" Credits lowered the first bills further.",*_en)
D[-1].update(filed="2023-04",fsrc=dict(date=_ed))
pr("LA","Entergy New Orleans (gas)","Entergy","Gas","UD-18-07 (gas, 2023 review)","2023-09-07",8.2,6.9,None,None,None,None,"Not stated",_ek,*_en)
D[-1].update(filed="2023-04",fsrc=dict(date=_ed))
# Texas: transmission-only companies
_X=lambda n,i:f"https://interchange.puc.texas.gov/search/documents/?controlNumber={n}&itemNumber={i}"
def _tx(u,h,n,i,dt,rr,ar,rroe,aroe,req,aeq,out,note,**k):
    pr("TX",u,h,"Electric",f"PUCT {n}",dt,rr,ar,rroe,aroe,req,aeq,out,note,f"Texas PUC order, Docket {n}",_X(n,i),"order"); D[-1].update(**k)
_tx("Sharyland Utilities","Sempra (50%)",51611,215,"2021-07-15",None,2.59,None,9.38,None,40.0,"Settled","Transmission only. Total yearly revenue is set at $41.07M; the company asked for $44.34M, 15.25% more than it had been collecting.",filed="2020-12-18",appr_ror=5.75,appr_cod=3.33)
_tx("Sharyland Utilities","Sempra (50%)",57994,128,"2025-11-14",None,4.8,None,9.6,None,41.0,"Settled","Transmission only. Total yearly revenue is set at $53.1M; the company asked for $55.1M, 14% more than it had been collecting.",filed="2025-05-01",appr_ror=6.6,appr_cod=4.52)
_tx("Wind Energy Transmission Texas","Axium Infrastructure",57299,180,"2025-06-20",15.949204,None,10.5,9.6,45.0,41.0,"Settled","Transmission only. The total yearly cost of service is set at $130.6M, against $136.8M asked; the order states no net increase.",filed="2024-12-03",req_ror=7.109,appr_ror=6.493,req_cod=4.334,appr_cod=4.33,appr_rb=873.755938,fsrc=dict(holding=("Winston & Strawn","https://www.winston.com/en/insights-news/client-success/axium-infrastructure-completes-acquisition-of-wett-holdings-llc")))
_tx("Cross Texas Transmission","LS Power",57467,198,"2025-09-11",5.037282,None,10.6,9.6,44.93,41.0,"Settled","Transmission only. The total yearly cost of service is set at $72.6M, against $76.5M asked; the order states no net increase.",filed="2025-01-14",req_ror=6.93,appr_ror=6.26,req_cod=3.94,appr_cod=3.94,appr_rb=421.671332)
_tx("Electric Transmission Texas","AEP / Berkshire Hathaway Energy",57518,142,"2025-10-02",56.6,None,10.6,9.6,45.0,41.0,"Settled","Transmission only. Total yearly revenue is set at $390M, against $426.3M asked and $369.7M in the test year; the order states no net increase.",filed="2025-01-31",appr_ror=6.4671,appr_cod=4.29,appr_rb=2913.0)
_tx("Lone Star Transmission","NextEra Energy",59245,175,"2026-10-15",5.78553,-2.706163,10.55,9.6,45.0,45.0,"Settled","Transmission only. Total yearly revenue is set at $107.4M, against $115.9M asked. A $3.5M credit also applies to later interim updates.",filed="2026-02-06",appr_ror=6.92,appr_cod=4.72,appr_rb=749.541951)
# Texas: city, river authority and cooperative transmission rates (no ROE; return set from debt service)
_N="Transmission rates only. "
_tx("LCRA Transmission Services","Lower Colorado River Authority",55867,209,"2024-11-14",None,None,None,None,None,None,"Not stated",_N+"The total yearly transmission cost is set at $661.9M. The return is based on 1.50 times debt payments, not an ROE.",filed="2023-11-30",req_rb=4272.972401)
_tx("Brazos Electric Power Cooperative","Member-owned cooperative",57131,169,"2026-03-12",None,None,None,None,None,None,"Not stated",_N+"The total yearly transmission cost is set at $151.7M. The return is based on 1.70 times debt payments, not an ROE.",filed="2024-11-06",req_rb=1116.616068,appr_rb=1116.616068,appr_ror=6.8692)
_tx("Lubbock Power & Light","City of Lubbock",54657,101,"2024-10-24",None,None,None,None,None,None,"Fully litigated",_N+"The total yearly transmission cost is set at $43.6M, against $44.4M asked. The return is based on 1.50 times debt payments, not an ROE.",filed="2023-06-28",req_ror=7.5,appr_ror=7.46,appr_rb=322.091427)
_tx("Denton Municipal Electric","City of Denton",52715,194,"2023-10-12",None,None,None,None,None,None,"Fully litigated",_N+"The total yearly transmission cost is set at $25.5M, against $38.4M asked, mainly because debt coverage was held to 1.25 times and part of a transfer to the city was refused. The case was sent back to the commission in December 2026 (Docket 60549).",filed="2021-11-01",req_rb=194.443862,appr_rb=192.251567,req_ror=11.99,appr_ror=6.21)
_tx("College Station Electric Utility","City of College Station",52728,211,"2024-07-11",None,None,None,None,None,None,"Partly settled",_N+"The total yearly transmission cost is set at $5.88M, against $6.01M asked. The city must also refund transfers to its general fund collected in earlier interim rates. The date is the order on rehearing.",filed="2021-11-03",appr_rb=26.864373)
_tx("New Braunfels Utilities","City of New Braunfels",56440,57,"2025-01-31",None,None,None,None,None,None,"Settled",_N+"The total yearly transmission cost is set at $3.51M, against $3.70M asked.",filed="2024-04-11",appr_rb=18.318172,appr_ror=5.03)
_tx("Brownsville Public Utilities Board","City of Brownsville",51536,52,"2022-01-14",None,None,None,None,None,None,"Settled",_N+"The total yearly transmission cost is set at $9.85M, against $10.08M asked.",filed="2020-11-20",appr_rb=27.77703,appr_ror=13.83)
_tx("GEUS (Greenville Electric Utility System)","City of Greenville",51556,59,"2021-09-29",None,None,None,None,None,None,"Settled",_N+"The total yearly transmission cost is set at $3.21M, against $3.31M asked.",filed="2020-11-24",appr_rb=6.67759,appr_ror=13.12)

LABELS = {
"Formula rates and annual adjusters": ["U-35740","U-35739","U-36151","U-36152","U-37386","U-37742","U-37346","U-35525","U-35535","U-35951","U-36721","U-37185","U-36173","U-37777","U-36180","U-37774","UD-18-07 (2023 review)","UD-18-07 (gas, 2023 review)"],
"Riders and surcharges": ["22-507-GA-AIR"],
"Storm and wildfire costs": ["PUCT 51611","PUCT 57994","PUCT 57518"],
"Low-income customers": ["25-0553-GA-AIR"],
}
# Batch 29 (round 26), Dec 23, 2026: 2021-26 decisions, mostly with an ROE. LABELS at the end.
_fl="https://www.floridapsc.com/library/Orders/2025/"
pr("FL","Peoples Gas System","Emera","Gas","20250029-GU","2025-10-07",103.6,66.7,11.1,10.3,54.7,54.7,"Settled","2026 rates. The granted amount includes $6.7M moved into base rates from the pipe replacement surcharge; another $25M follows in 2027. The date is the commission's vote; the order came out on October 31, 2025.","Florida PSC Order PSC-2025-0413-S-GU",_fl+"14879-2025.pdf","order")
D[-1].update(filed="2025-03-31",req_ror=7.57,appr_ror=7.18,eq_basis="share of investor capital",bill=8.5,bill_note="Average home, per month, about, in 2026",fsrc=dict(bill=("Peoples Gas release, 2025","https://www.peoplesgas.com/mediacenter/2025/regulators-approve-peoples-gas_settlement-for-customer-rates/")))
pr("FL","St. Joe Natural Gas","","Gas","20240046-GU","2025-01-30",1.043841,0.936224,11.0,10.5,82.0,60.0,"Not stated","The commission set the increase by vote on December 3, 2024, and the rates on January 7, 2025; the date is the written order.","Florida PSC Order PSC-2025-0035-PAA-GU",_fl+"00572-2025.pdf","order")
D[-1].update(filed="2024-05-29",req_rb=3.381746,appr_rb=3.251285,req_ror=6.05,appr_ror=6.58,req_cod=8.5,appr_cod=8.36,eq_basis="share of investor capital",bill=23.27,bill_note="20 therms a month: $59.24 before interim rates to $82.51")
_nd="https://www.psc.nd.gov/webdocs/case/20-0379/"
_ns=("Settlement in PU-20-379",_nd+"138-010.pdf")
pr("ND","Montana-Dakota Utilities (North Dakota gas)","MDU Resources","Gas","PU-20-379","2021-05-05",8.972496,6.886091,None,9.3,None,50.306,"Settled","The company later lowered its request to $7.71M. New rates began June 1, 2021.","ND PSC order, May 5, 2021",_nd+"145-010.pdf","order")
D[-1].update(filed="2020-08-26",appr_rb=181.68,appr_ror=6.851,appr_cod=4.718,fsrc=dict(appr_roe=_ns,appr_eq=_ns,appr_rb=_ns,appr_ror=_ns,appr_cod=_ns))
_av=("Settlement in UG 519","https://edocs.puc.state.or.us/efdocs/HAR/ug519har335748115.pdf")
pr("OR","Avista Utilities (Oregon)","Avista Corp.","Gas","UG 519","2025-05-23",7.822,4.195,10.4,9.5,50.0,50.0,"Settled","New rates began September 1, 2025.","Oregon PUC Order 25-198","https://apps.puc.state.or.us/orders/2025ords/25-198.pdf","order")
D[-1].update(filed="2024-11-01",req_rb=389.378,appr_rb=389.28,req_ror=7.67,appr_ror=7.219,appr_cod=4.938,fsrc=dict(req_rb=_av,appr_rb=_av,appr_cod=_av))
_mi="https://www.michigan.gov/mpsc/commission/news-releases/"
_ag=("Michigan Attorney General, Dec 20, 2024","https://www.michigan.gov/ag/news/press-releases/2024/12/20/ag-nessel-helps-reduce-nsp-electric-rate-hike")
pr("MI","Northern States Power-Wisconsin (Michigan)","Xcel Energy","Electric","U-21097","2022-03-17",2.130513,1.7,None,9.7,None,None,"Not stated","The company also asked to recover about $0.4M of deferred costs.","Michigan PSC release, Mar 17, 2022",_mi+"2022/03/17/mpsc-approves-nsp-rate-increase","release")
D[-1].update(appr_ror=5.89,bill=8.69,bill_note="500 kWh a month (+12.4%)")
pr("MI","Northern States Power-Wisconsin (Michigan)","Xcel Energy","Electric","U-21565","2024-12-19",5.69,1.75,None,9.8,None,50.0,"Settled","The increase is $1.75M in 2025, and another $0.55M follows in 2026.","Michigan PSC release, Dec 19, 2024",_mi+"2024/12/19/mpsc-approves-special-renewable-energy-contracts-between-dte-electric-co","release")
D[-1].update(filed="2024-07",bill=7.15,bill_note="500 kWh a month in 2025; another $2.88 in 2026",fsrc=dict(req_rev=_ag,filed=_ag))
pr("MI","Northern States Power-Wisconsin (MI gas)","Xcel Energy","Gas","U-21903","2025-12-18",2.177374,0.7,None,9.8,None,50.0,"Not stated","The increase is $0.7M in 2026, and another $0.9M follows on January 1, 2027.","Michigan PSC release, Dec 18, 2025","https://michigan.gov/mpsc/commission/news-releases/2025/12/18/mpsc-authorizes-increase-in-gas-rates-for-northern-states-power-co","release")
D[-1].update(appr_ror=6.61,bill=7.64,bill_note="80 therms a month, to $88.17")
_mg=("Michigan Attorney General, Sep 13, 2021","https://www.michigan.gov/en/ag/News/press-releases/2021/09/13/AG-Nessel-Secures-Rate-Increase-Reduction-New-Consumer-Programs")
pr("MI","Michigan Gas Utilities","WEC Energy Group","Gas","U-20718","2021-09-09",15.1,9.25,None,None,None,None,"Settled","The settlement adds help for low-income customers.",*_mg,"release")
D[-1].update(filed="2021-03",fsrc=dict(date=("Michigan PSC minutes, Sep 9, 2021","https://adms.apps.lara.state.mi.us/Mpsc/ViewMeetingMinutesDocument/277")))
_qa=("Arkansas PSC quarterly report, Sep 30, 2022","https://apsc.arkansas.gov/wp-content/uploads/QR_9-30-22.pdf")
pr("AR","Black Hills Energy (Arkansas gas)","Black Hills Corp.","Gas","21-097-U","2022-10-10",None,8.8,10.2,9.6,None,45.0,"Settled","About $10M already collected through riders also moves into base rates, and a new safety and integrity rider begins. The date is the company's announcement of the approval.","Black Hills release, Oct 10, 2022","https://www.globenewswire.com/en/news-release/2022/10/10/2531380/10381/en/Black-Hills-Corp-Natural-Gas-Utility-Receives-Approval-for-New-Rates-in-Arkansas.html")
D[-1].update(req_ror=6.16,bill=4.0,bill_note="54 Ccf a month, about (+4.6%)",fsrc=dict(req_roe=_qa,req_ror=_qa,bill=("Black Hills Energy, Oct 12, 2022","https://www.blackhillsenergy.com/news/arkansas-public-service-commission-approves-black-hills-energy-rate-change")))
_g="https://gmpsnapshot.greenmountainpower.com/wp-content/uploads/"
_g26="2025/10/2025-08-29-PUC-Order-Approving-FY26-Base-Rates.pdf"
pr("VT","Green Mountain Power","Energir","Electric","24-1709-TF","2024-08-26",None,None,None,9.97,None,None,"Not stated","Yearly rates under its multi-year plan, for the year from October 2024. The company asked for 5.26% more. The ROE comes from a formula in the plan.","Vermont PUC order on 2026 rates, which cites this one",_g+_g26,"order")
D[-1].update(filed="2024-05-31")
_gl=("GMP rate testimony, Jan 16, 2026",_g+"2026/01/2026-01-16-GMP-Prefiled-Direct-Testimony-of-Julie-Lieberman.pdf")
_gs=("GMP rate filing, Jun 1, 2023",_g+"2023/06/Schedule-A-Narrative-Overview.pdf")
pr("VT","Green Mountain Power","Energir","Electric","23-1852-TF","2023-08-23",36.2,None,None,9.58,None,None,"Not stated","Yearly rates under its multi-year plan, for the year from October 2023. The company asked for 5.29% more. The ROE comes from a formula in the plan.","GMP filing with the Vermont PUC, Sep 29, 2023",_g+"2026/02/2023-09-29-GMP-Cover-Letter.pdf")
D[-1].update(filed="2023-06-01",fsrc=dict(appr_roe=_gl,req_rev=_gs,filed=_gs))
pr("VT","Green Mountain Power","Energir","Electric","25-1955-PET","2026-08-28",None,None,None,None,None,None,"Not stated","Rates for the year from October 2026 rise 5.5%, against 7.5% asked. The commission allowed about $113M of $341M in resilience spending.","Valley News, Sep 9, 2026","https://vnews.com/2026/09/09/vermont-green-mountain-power-rate-hike/")
_w1="https://www.wpr.org/economy/wisconsin-utility-regulators-approve-electric-gas-rate-hikes-we-energies-wisconsin-public-service"
_wo=("PSCW Final Decision on Reopening, Dec 20, 2023 (copy hosted by We Energies)","https://www.we-energies.com/payment-bill/pdf/PSC-REF-487244-Order-Docket-5-UR-110.pdf")
for _u,_s,_d,_p in (("Wisconsin Electric Power (We Energies)","Electric","5-UR-110","8.8% for electric customers"),("Wisconsin Electric Power (gas)","Gas","5-UR-110 (gas)","9.5% for gas customers"),("Wisconsin Gas","Gas","5-UR-110 (Wisconsin Gas)","6.2%")):
    pr("WI",_u,"WEC Energy Group",_s,_d,"2022-12-29",None,None,None,9.8,None,53.0,"Not stated","Rates for 2023 rise "+_p+" overall. The commission voted in early December 2022; the date is the written order.","Wisconsin Public Radio, Dec 2, 2022",_w1)
    D[-1].update(filed="2022-04-28",fsrc=dict(date=_wo,filed=_wo))
pr("WI","Wisconsin Gas","WEC Energy Group","Gas","5-UR-110 (2024 reopener, Wisconsin Gas)","2023-12-20",22.2,21.6,None,9.8,None,None,"Not stated","Reopened two-year case setting 2024 rates (+2.79%).",*_wo,"order")
D[-1].update(filed="2023-05-15")
pr("WI","Wisconsin Gas","WEC Energy Group","Gas","5-UR-111 (Wisconsin Gas)","2024-12-19",None,34.5,None,9.8,None,52.75,"Fully litigated","2025 rates (+4.15%); another $58.0M (+6.71%) follows in 2026. Equity is the regulatory capital structure (53% financial target).","PSCW Final Decision 5-UR-111 (copy hosted by We Energies)","https://www.we-energies.com/pdfs/etariffs/wisconsin/electric-final-order.pdf","order")
D[-1].update(filed="2024-04-12",appr_rb=1949.1,rb_basis="average net investment, 2025, at current rates",appr_cod=4.65)
_nv=("NV Energy customer notice, Apr 2024","https://www.nvenergy.com/publish/content/dam/nvenergy/bill_inserts/2024/4_apr/GRC-Consumer-Session-Onsert_NORTH-Gas_2024_22_30.pdf")
pr("NV","Sierra Pacific Power (gas)","Berkshire Hathaway Energy","Gas","24-02027","2024-09-17",11.1,None,10.4,9.5,None,None,"Fully litigated","The granted dollar amount is not in the sources we could read.","This Is Reno, Sep 18, 2024","https://thisisreno.com/2024/09/puc-denies-nv-energy-bid-to-triple-service-charge-in-northern-nevada")
D[-1].update(filed="2024-02-23",fsrc=dict(req_rev=_nv,req_roe=_nv,filed=_nv))
_ca=("CenterPoint application, Oct 29, 2024","https://www.centerpointenergy.com/en-us/Documents/cnpohratecaseapplication.pdf")
_cp=("CenterPoint Energy investor presentation, 2026","https://investors.centerpointenergy.com/static-files/4c723166-a13a-46ee-ae37-b62297b54d24")
pr("OH","CenterPoint Energy Ohio (formerly Vectren Energy Delivery of Ohio)","CenterPoint Energy","Gas","24-0832-GA-AIR","2026-01-07",99.5,51.3,None,9.79,None,52.9,"Settled","The commission changed the settlement: it cut the ROE by 0.06 points and spread the recovery of deferred pipe costs over 25 years instead of 15.","Ohio News, Jan 8, 2026","https://www.ohio.news/stories/five-things-to-know-for-thursday-jan-8/")
D[-1].update(filed="2024-10-29",req_ror=7.49,fsrc=dict(req_rev=_ca,filed=_ca,req_ror=_ca,appr_eq=_cp,date=("PUCO minutes, Jan 7, 2026","https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/Commission%20minutes/2026/January_7_2026.pdf")))
pr("KY","Blue Grass Energy Cooperative","Member-owned cooperative","Electric","2025-00103","2025-07-21",3.186466,3.182481,None,None,None,None,"Fully litigated","The return is based on 2.12 times interest payments, not an ROE. The commission changed how the increase is spread across charges.","Kentucky PSC order, Jul 21, 2025","https://psc.ky.gov/PSCSCF/2025%20cases/2025-00103/20250721_PSC_ORDER.pdf","order")
D[-1].update(filed="2025-05-07",bill=4.24,bill_note="1,163 kWh a month: $152.62 to $156.86")
pr("KY","Jackson Energy Cooperative","Member-owned cooperative","Electric","2024-00324","2025-03-11",5.793612,5.797581,None,None,None,None,"Fully litigated","The return is based on 1.41 times interest payments, not an ROE.","Kentucky PSC order, Mar 11, 2025","https://psc.ky.gov/order_vault/Orders_2025/202400324_03112025.pdf","order")
D[-1].update(filed="2024-12-26",bill=10.47,bill_note="1,100 kWh a month: $136.74 to $147.21")

LABELS = {
"Multi-year rate plan": ["20250029-GU","U-21565","U-21903","5-UR-111 (Wisconsin Gas)"],
"Future test year": ["20250029-GU","20240046-GU"],
"Storm and wildfire costs": ["20250029-GU"],
"Low-income customers": ["U-20718"],
"Riders and surcharges": ["21-097-U"],
"Formula rates and annual adjusters": ["24-1709-TF","23-1852-TF"],
"Settlement changed by commission": ["24-0832-GA-AIR"],
}
# Batch 30 (round 27), Dec 23, 2026: Kentucky cooperatives, California cost of capital, Texas transmission, Maryland, Illinois. LABELS at the end.
_ky="https://psc.ky.gov/"
_V=_ky+"order_vault/"
def _k(u,n,dt,rr,ar,tier,url,f,b=None,bn=None,x="",when=""):
    pr("KY",u,"Member-owned cooperative","Electric",n,dt,rr,ar,None,None,None,None,"Fully litigated",f"The return is based on {tier} times interest payments, not an ROE."+x,"Kentucky PSC order, "+when,url,"order")
    D[-1].update(filed=f)
    if b: D[-1].update(bill=b,bill_note=bn)
_k("Big Sandy Rural Electric Cooperative","2024-00287","2025-06-20",3.457517,2.827493,"2.00",_V+"Orders_2025/202400287_06202025.pdf","2024-09-01",17.83,"1,027 kWh a month: $125.31 to $143.14",when="Jun 20, 2025")
_k("Licking Valley Rural Electric Cooperative","2024-00211","2025-06-06",2.836901,2.590331,"2.00",_V+"Orders_2025/202400211_06062025.pdf","2024-08-08",12.92,"891 kWh a month: $101.59 to $114.51",when="Jun 6, 2025")
_k("Licking Valley Rural Electric Cooperative","2020-00338","2021-04-08",0.59556,0.795228,"1.67",_ky+"pscscf/2020%20Cases/2020-00338/20210408_PSC_ORDER.pdf","2020-12-18",4.13,"969 kWh a month: $101.59 to $105.72"," The commission granted more than the company asked and told it to file a full rate case within a year.","Apr 8, 2021")
_k("Clark Energy Cooperative","2025-00230","2025-10-24",2.82055,2.82055,"1.96",_V+"Orders_2025/202500230_10242025.pdf","2025-08-12",9.15,"1,042 kWh a month: $124.13 to $133.28",when="Oct 24, 2025")
_k("Clark Energy Cooperative","2020-00104","2020-08-11",0.916755,1.054917,"2.08",_ky+"pscscf/2020%20Cases/2020-00104/20200811_PSC_ORDER.pdf","2020-05-01",3.55,"1,103 kWh a month: $109.85 to $113.40"," The commission granted more than the company asked.","Aug 11, 2020")
_k("South Kentucky Rural Electric Cooperative","2024-00402","2025-12-02",10.766999,9.765701,"2.08",_ky+"PSCSCF/2024%20cases/2024-00402/20251202_PSC_ORDER.pdf","2025-02-03",12.5,"993 kWh a month: $114.97 to $127.47",when="Dec 2, 2025")
_k("Jackson Purchase Energy","2024-00085","2025-02-28",5.585876,3.993497,"2.00",_V+"Orders_2025/202400085_02282025.pdf","2024-05-01",10.27,"1,116 kWh a month: $172.50 to $182.77"," The company lowered its request to $4.18M in January 2025.","Feb 28, 2025")
_k("Kenergy","2023-00276","2024-07-31",4.876566,4.536916,"2.00",_V+"Orders_2024/202300276_07312024.pdf","2023-10-02",when="Jul 31, 2024")
_k("Cumberland Valley Electric","2024-00388","2025-07-10",2.248438,2.248438,"2.21",_ky+"pscscf/2024%20Cases/2024-00388//20250710_PSC_ORDER.pdf","2025-04-30",5.7,"995 kWh a month: $114.04 to $119.75"," The commission kept the amount but changed how it is spread across charges.","Jul 10, 2025")
_k("Cumberland Valley Electric","2020-00264","2020-12-30",0.921195,0.92,"1.91",_ky+"pscscf/2020%20Cases/2020-00264/20201230_PSC_ORDER.pdf","2020-09-23",3.62,"1,111 kWh a month: $104.67 to $108.29",when="Dec 30, 2020")
_k("Farmers Rural Electric Cooperative","2025-00107","2026-01-29",2.365822,2.327595,"2.10",_ky+"pscscf/2025%20Cases/2025-00107/20260129_PSC_ORDER.pdf","2025-05-05",x=" The commission set the fixed charge for homes at $23.00 a month, against $27.79 asked.",when="Jan 29, 2026")
_k("Meade County Rural Electric Cooperative","2025-00159","2025-09-26",1.75078,1.760817,"2.08",_ky+"pscscf/2025%20Cases/2025-00159//20250926_PSC_ORDER.pdf","2025-07-15",4.92,"Average home: $113.44 to $118.36 a month",when="Sep 26, 2025")
_SV=lambda u:"Gas" if u.endswith("California Gas") else "Electric"
_cb="https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/"
for _u,_h,_r in (("Pacific Gas and Electric","PG&E Corp.",10.28),("Southern California Edison","Edison International",10.33),("San Diego Gas & Electric","Sempra",10.23),("Southern California Gas","Sempra",10.08)):
    pr("CA",_u,_h,_SV(_u),"A.22-04-008 et al. (D.24-10-008)","2024-10-17",None,None,None,_r,None,None,"Fully litigated","Cost of capital only, for 2025. The commission cut the yearly adjustment for interest rates from 50% of the change in bond yields to 20%, so the ROE sits less far above the level set in 2022.","California PUC Decision 24-10-008",_cb+"M544/K150/544150643.PDF","order")
_eq=("California PUC Decision 19-12-056",_cb+"M322/K633/322633896.PDF")
for _u,_h,_q,_r in (("Pacific Gas and Electric","PG&E Corp.",11.0,10.25),("Southern California Edison","Edison International",10.53,10.3),("San Diego Gas & Electric","Sempra",10.55,10.2)):
    pr("CA",_u,_h,_SV(_u),"A.21-08-013 et al. (D.22-11-018)","2022-11-03",None,None,_q,_r,None,52.0,"Fully litigated","Cost of capital only, for 2022. The commission kept the ROE set in 2019 and did not apply a yearly adjustment that would have cut it by 0.58 points, because of the pandemic.","California PUC Decision 22-11-018",_cb+"M498/K338/498338741.PDF","order")
    D[-1].update(filed="2021-08-23",fsrc=dict(appr_eq=_eq))
_X2=lambda n,i:f"https://interchange.puc.texas.gov/search/documents/?controlNumber={n}&itemNumber={i}"
pr("TX","Lubbock Power & Light","City of Lubbock","Electric","PUCT 51100","2021-08-03",None,None,None,None,None,None,"Settled","Transmission rates only, its first after joining the main Texas grid. The total yearly transmission cost is set at $15.9M, against $45.0M asked. The return is based on 1.75 times debt payments, not an ROE.","Texas PUC order, Docket 51100",_X2(51100,123),"order")
D[-1].update(filed="2020-08-18",appr_rb=85.23833,appr_ror=8.27)
pr("TX","Golden Spread Electric Cooperative","Member-owned cooperative","Electric","PUCT 48500","2019-04-04",None,None,None,None,None,None,"Settled","Transmission rates only. The total yearly transmission cost is set at $2.37M. The return is based on debt payments, not an ROE.","Texas PUC order, Docket 48500",_X2(48500,69),"order")
D[-1].update(appr_rb=6.075027,appr_ror=5.46)
_md="https://psc.maryland.gov/wp-content/uploads/"
pr("MD","Columbia Gas of Maryland","NiSource","Gas","Case 9417","2016-09-26",6.484426,3.7,None,None,None,None,"Settled","The date is the judge's order approving the settlement, which became Order 87851 without an appeal. A plan to move pipe replacement costs into base rates outside a rate case was refused.","Maryland PSC 2016 annual report",_md+"2016-MD-PSC-Annual-Report.pdf","order")
D[-1].update(filed="2016-04-15")
pr("MD","Choptank Electric Cooperative","Member-owned cooperative","Electric","Case 9459","2018-04-10",8.3,5.573573,None,None,None,None,"Fully litigated","The company asked for a return of 1.94 times debt payments, not an ROE. The fixed monthly charge rose by 50 cents.","Maryland PSC 2018 annual report",_md+"2018-MD-PSC-Annual-Report.pdf","order")
D[-1].update(filed="2017-09-12")
pr("MD","Elkton Gas","South Jersey Industries","Gas","Case 9488","2019-01-07",None,0.090507,None,None,None,None,"Settled","The date is the judge's order approving the settlement, which became Order 89026 without an appeal.","Maryland PSC 2019 annual report",_md+"2019-MD-PSC-Annual-Report.pdf","order")
D[-1].update(filed="2018-06-29")
pr("IL","Ameren Illinois","Ameren","Electric","19-0436","2019-12-17",None,-7.05,None,None,None,None,"Not stated","Yearly update under the state's formula rate law. The date is the company's announcement of the approval.","Ameren Illinois release, Dec 17, 2019","https://ameren.mediaroom.com/2019-12-17-ICC-approves-Ameren-Illinois-rate-decrease")

LABELS = {
"Cost of capital only": ["A.22-04-008 et al. (D.24-10-008)","A.21-08-013 et al. (D.22-11-018)"],
"Formula rates and annual adjusters": ["A.22-04-008 et al. (D.24-10-008)","A.21-08-013 et al. (D.22-11-018)","19-0436"],
}
# Batch 31 (round 27, part 2), Dec 23, 2026: Tennessee, Kentucky cooperatives, Pennsylvania, Illinois, Mississippi. LABELS at the end.
_tp="https://tpucdockets.tn.gov/archive/filings/"
def _t(u,h,s,n,dt,rr,ar,qr,r,eq,out,note,when,f,**k):
    pr("TN",u,h,s,n,dt,rr,ar,qr,r,None,eq,out,note,"Tennessee commission order, "+when,_tp+f,"order")
    D[-1].update(**k)
_no=" The ROE was carried over from an earlier case, so none is listed here."
_t("Atmos Energy (Tennessee)","Atmos Energy","Gas","21-00019","2021-07-19",11.108072,10.467763,None,None,None,"Settled","Yearly rate review. The amount asked is the company's updated figure. The fixed monthly charge for homes rose from $15.65 to $18.00 in summer and from $17.65 to $20.00 in winter."+_no,"Jul 19, 2021","2021/2100019aa.pdf",filed="2021-02-01")
_t("Atmos Energy (Tennessee)","Atmos Energy","Gas","19-00018","2019-06-27",0.861355,0.023824,None,None,None,"Not stated","Yearly rate review. The company lowered its request to the approved amount during the case, and no issue was left in dispute."+_no,"Jun 27, 2019","2019/1900018ae.pdf",filed="2019-02-01")
_t("Atmos Energy (Tennessee)","Atmos Energy","Gas","18-00067","2018-12-04",-5.031996,-5.031996,None,None,None,"Not stated","Yearly rate review. Rates fell mainly because of the 2017 federal tax cut. The parties agreed that the request should be approved."+_no,"Dec 4, 2018","2018/1800067af.pdf",filed="2018-06-15")
_t("Atmos Energy (Tennessee)","Atmos Energy","Gas","17-00091","2018-08-01",None,0.382182,None,None,None,"Partly settled","Yearly true-up for June 2016 to May 2017. The commission decided only how to treat federal income tax; the parties agreed on the rest. The order states no ROE.","Aug 1, 2018","2017/1700091az.pdf",filed="2017-08-31")
_t("Chattanooga Gas","Southern Company","Gas","21-00048","2021-11-01",11.783474,11.545439,None,None,None,"Settled","Yearly rate review. Rates can rise by no more than $6.8M a year, so homes pay about $4.38 more a month instead of $7.36. Commission vote August 9, 2021. The order states no ROE.","Nov 1, 2021","2021/2100048al.pdf",filed="2021-04-20",appr_ror=7.12,bill=4.38,bill_note="Average home, with the yearly limit applied")
_t("Chattanooga Gas","Southern Company","Gas","20-00049","2020-10-27",None,4.758576,None,None,None,"Settled","Yearly rate review. Rates rose about 13.9% for every customer class. Commission vote September 14, 2020. The order states no ROE.","Oct 27, 2020","2020/2000049aq.pdf",filed="2020-05-29")
_t("Kingsport Power (AEP Appalachian Power)","American Electric Power","Electric","16-00001","2016-10-19",12.118173,8.618085,10.66,9.85,42.43,"Settled","The settlement was approved without changes. The average home bill rose 4.23%. The equity share includes debt of the parent company.","Oct 19, 2016","2016/1600001fp.pdf",filed="2016-01-04",appr_rb=82.748426,req_ror=6.69,appr_ror=6.175,appr_cod=3.94)

_ks="https://psc.ky.gov/pscscf/"
def _q(u,n,dt,rr,ar,tier,url,f,when,b=None,bn=None,x="",**k):
    pr("KY",u,"Member-owned cooperative","Electric",n,dt,rr,ar,None,None,None,None,"Fully litigated",f"The return is based on {tier} times interest payments, not an ROE."+x,"Kentucky PSC order, "+when,url,"order")
    D[-1].update(filed=f,**k)
    if b: D[-1].update(bill=b,bill_note=bn)
_q("Shelby Energy Cooperative","2024-00351","2025-07-23",2.332517,2.254119,"2.00","https://psc.ky.gov/order_vault/Orders_2025/202400351_07232025.pdf","2024-12-10","Jul 23, 2025",13.38,"1,264 kWh a month: $151.49 to $164.87")
_q("Shelby Energy Cooperative","2016-00434","2017-07-31",1.99764,1.99691,"1.86",_ks+"2016%20Cases/2016-00434/20170731_PSC_ORDER.pdf","2017-02-07","Jul 31, 2017",7.9,"1,340 kWh a month: $128.90 to $136.80",req_rb=71.855405,appr_rb=71.472716)
_q("Meade County Rural Electric Cooperative","2020-00131","2020-09-16",1.404525,1.224929,"2.10",_ks+"2020%20Cases/2020-00131//20200916_PSC_ORDER.pdf","2020-06-05","Sep 16, 2020")
_q("Grayson Rural Electric Cooperative","2018-00272","2019-03-28",1.579291,1.568168,"2.00",_ks+"2018%20Cases/2018-00272/20190328_PSC_ORDER.pdf","2018-10-03","Mar 28, 2019",x=" The fixed charge for homes rose from $15.00 to $21.25 a month. The commission also ordered a management audit.",req_rb=55.584018,appr_rb=55.44026)
_q("Jackson Purchase Energy","2021-00358","2022-04-08",7.301495,6.846816,"2.00",_ks+"2021%20Cases/2021-00358/20220408_PSC_ORDER.pdf","2021-10-15","Apr 8, 2022",20.24,"Average home: $134.92 to $155.16 a month"," The company lowered its request to $7.12M during the case.")
_q("South Kentucky Rural Electric Cooperative","2021-00407","2022-06-30",8.685396,5.744145,"2.00",_ks+"2021%20Cases/2021-00407/20220630_PSC_ORDER.pdf","2021-12-14","Jun 30, 2022")
_q("Fleming-Mason Energy Cooperative","2023-00223","2024-06-28",2.754137,1.827333,"2.00",_ks+"2023%20Cases/2023-00223//20240628_PSC_ORDER.pdf","2023-08-28","Jun 28, 2024",x=" The company lowered its request to $1.94M during the case. The fixed charge for homes rose from $15.57 to $19.00 a month.")
_q("Taylor County Rural Electric Cooperative","2023-00147","2024-04-05",6.377262,6.16745,"2.00",_ks+"2023%20Cases/2023-00147//20240405_PSC_ORDER.pdf","2023-06-06","Apr 5, 2024",19.7,"1,113 kWh a month: $100.62 to $120.32")
_q("Cumberland Valley Electric","2016-00169","2017-02-06",1.975812,1.67968,"2.00",_ks+"2016%20Cases/2016-00169//20170206_PSC_ORDER.pdf","2016-06-23","Feb 6, 2017",5.4,"1,147 kWh a month: $106.91 to $112.31"," The company asked for 2.26 times.",appr_rb=66.056925)
_q("Big Sandy Rural Electric Cooperative","2017-00374","2018-04-26",0.927642,1.008775,"2.00",_ks+"2017%20Cases/2017-00374/20180426_PSC_ORDER.pdf","2017-10-30","Apr 26, 2018",7.42,"1,088 kWh a month: $109.10 to $116.52"," The commission granted more than the company asked.",appr_rb=34.048121)
pr("KY","Nolin Rural Electric Cooperative","Member-owned cooperative","Electric","2016-00367","2017-06-21",5.342889,4.969492,None,None,None,None,"Fully litigated","The return is based on 1.73 times debt payments, not an ROE. The commission rejected the interest-only measure the company used.","Kentucky PSC order, Jun 21, 2017",_ks+"2016%20Cases/2016-00367/20170621_PSC_ORDER.pdf","order")
D[-1].update(filed="2017-01-04",req_rb=74.426699,appr_rb=73.606017,bill=12.09,bill_note="1,127 kWh a month: $105.91 to $118.00")

pr("PA","Peoples Natural Gas","Essential Utilities","Gas","R-2018-3006818","2019-10-03",94.9,59.5,None,None,None,None,"Settled","The settlement put the Peoples and Equitable divisions on the same rates. Homes in the Equitable division pay $9.05 more a month. The release gives no ROE.","Pennsylvania PUC release, Oct 3, 2019","https://www.puc.pa.gov/press-release/2019/puc-approves-lower-rate-increase-than-requested-by-peoples-natural-gas","release")
D[-1].update(filed="2019-01-28",bill=5.6,bill_note="Average home, Peoples division: $74.24 to $79.84 a month")
pr("PA","Columbia Gas of Pennsylvania","NiSource","Gas","R-2018-2647577","2018-12-06",46.9,26.0,None,None,None,None,"Settled","About $23.8M from the 2017 federal tax cut is returned to customers separately over 18 months. No ROE is reported.","Pittsburgh Tribune-Review","https://archive.triblive.com/news/regional/state-cuts-columbia-gas-rate-hike-in-half-company-to-refund-23-8-million-to-customers")
D[-1].update(filed="2018-03-16",bill=4.11,bill_note="70 therms a month: $91.63 to $95.74",fsrc=dict(date=("The Bradford Era, Dec 7, 2018","https://bradfordera.com/2018/12/07/puc-reduces-rate-increase-by-columbia-gas")))
pr("PA","UGI Electric","UGI Corp.","Electric","R-2017-2640058","2018-10-25",9.2,3.2,None,None,None,None,"Fully litigated","The company lowered its request to $7.7M to reflect the 2017 federal tax cut and other changes.","UGI Utilities 2018 annual report (10-K)","https://sec.gov/Archives/edgar/data/100548/000010054818000021/ugiutilitiesinc10-k2018.htm")
D[-1].update(filed="2018-01-26")

pr("IL","Nicor Gas","Southern Company Gas","Gas","17-0124","2018-01-31",208.5,137.1,None,None,None,None,"Not stated","Nicor's first rate increase in nearly a decade, approved 5-0.","NBC Chicago, Feb 1, 2018","https://www.nbcchicago.com/news/local/commission-approves-first-nicor-rate-hike-in-nearly-a-decade-472174113.html")
_a18="https://www.effinghamradio.com/2018/11/03/icc-sets-new-electric-and-gas-rates-for-ameren/"
_q3=("Ameren 10-Q, third quarter 2018","https://www.sec.gov/Archives/edgar/data/18654/000100291018000140/aee-2018q3.htm")
pr("IL","Ameren Illinois","Ameren","Gas","18-0463","2018-11-01",48.5,31.7,None,9.87,None,50.0,"Settled","The commission approved an agreement among the parties.","Effingham Radio, Nov 3, 2018",_a18)
D[-1].update(filed="2018-01-31",appr_rb=1600.0,fsrc=dict(appr_roe=_q3,appr_eq=_q3,appr_rb=_q3))
pr("IL","Ameren Illinois","Ameren","Electric","18-0807","2018-11-01",None,71.6,None,None,None,None,"Not stated","Yearly update under the state's formula rate law, for 2019 rates.","Effingham Radio, Nov 3, 2018",_a18)
D[-1].update(filed="2018-04-16")
_cu="https://www.citizensutilityboard.org/blog/"
pr("IL","Ameren Illinois","Ameren","Electric","20-0381","2020-12-09",None,-48.7,None,None,None,None,"Not stated","Yearly update under the state's formula rate law, for 2021 rates.","Citizens Utility Board, Dec 10, 2020",_cu+"2020/12/10/qa-on-the-comed-and-ameren-rate-cuts/")
pr("IL","Ameren Illinois","Ameren","Electric","n/s (Ameren Illinois 2021 formula update)","2021-12-13",64.092,57.609,None,None,None,None,"Not stated","Yearly update under the state's formula rate law, for 2022 rates. The vote was 4-1.","Citizens Utility Board, Dec 15, 2021",_cu+"2021/12/15/cub-statement-on-amerens-57-6-million-electric-rate-hike/")
D[-1].update(filed="2021-04")
pr("IL","Ameren Illinois","Ameren","Electric","22-0297","2022-12-01",83.187,61.0,None,None,None,None,"Not stated","The last yearly update under the state's formula rate law, for 2023 rates. The approved amount is rounded in the source.","Citizens Utility Board, Dec 6, 2022",_cu+"2022/12/06/goodbye-formula-rates-cub-helps-cut-amerens-final-formula-hike-by-millions/")
D[-1].update(filed="2022-04")

_er=("Entergy 2023 annual report (10-K), regulatory note","https://www.sec.gov/Archives/edgar/data/7323/000006598424000012/R11.htm")
pr("MS","Entergy Mississippi","Entergy","Electric","n/s (Entergy Mississippi 2022 plan)","2022-07-12",None,48.606128,None,None,None,None,"Not stated","Yearly formula plan. A 4% limit cut the first figure of about $70M. The state supreme court upheld the order in September 2024.","Mississippi Supreme Court opinion, 2022-UR-00803-SCT","https://caselaw.findlaw.com/court/ms-supreme-court/116588306.html")
D[-1].update(filed="2022-03")
pr("MS","Entergy Mississippi","Entergy","Electric","2022-UN-137 (2023 plan)","2023-06-13",None,26.5,None,None,None,None,"Settled","Yearly formula plan.",_er[0],_er[1])
D[-1].update(fsrc=dict(date=("Entergy investor page, list of regulatory decisions","https://investors.entergy.com/investors/regulatory-and-other-information-1/regulatory-and-other-information/default.aspx")))

LABELS = {
"Formula rates and annual adjusters": ["21-00019","19-00018","18-00067","17-00091","21-00048","20-00049","18-0807","20-0381","n/s (Ameren Illinois 2021 formula update)","22-0297","n/s (Entergy Mississippi 2022 plan)","2022-UN-137 (2023 plan)"],
}
# Batch 32 (round 28), Dec 23, 2026: Kentucky cooperatives, small Indiana, California, Florida and North Carolina utilities. LABELS at the end.
_ks="https://psc.ky.gov/pscscf/"
def _q(u,n,dt,rr,ar,tier,url,f,when,b=None,bn=None,x="",**k):
    pr("KY",u,"Member-owned cooperative","Electric",n,dt,rr,ar,None,None,None,None,"Fully litigated",f"The return is based on {tier} times interest payments, not an ROE."+x,"Kentucky PSC order, "+when,url,"order")
    D[-1].update(filed=f,**k)
    if b: D[-1].update(bill=b,bill_note=bn)
_q("Farmers Rural Electric Cooperative","2016-00365","2017-05-12",1.873993,1.705468,"2.00",_ks+"2016%20Cases/2016-00365/20170512_PSC_ORDER.pdf","2016-11-15","May 12, 2017",4.49,"1,092 kWh a month: $106.46 to $110.95",req_rb=63.277446,appr_rb=62.917682)
_q("Licking Valley Rural Electric Cooperative","2016-00174","2017-03-01",1.562659,1.282465,"2.00",_ks+"2016%20Cases/2016-00174//20170301_PSC_ORDER.pdf","2016-08-31","Mar 1, 2017",5.66,"985 kWh a month: $101.47 to $107.13"," The company asked for 2.25 times.",req_rb=36.300796,appr_rb=35.760054)
_q("Shelby Energy Cooperative","2023-00213","2023-10-17",2.179595,1.174574,"2.00",_ks+"2023%20Cases/2023-00213//20231017_PSC_ORDER.pdf","2023-08-04","Oct 17, 2023",x=" Orders on rehearing in September and October 2024 changed some of the energy rates.")
_q("Farmers Rural Electric Cooperative","2023-00158","2023-10-03",2.415704,2.34289,"2.00",_ks+"2023%20Cases/2023-00158//20231003_PSC_ORDER.pdf","2023-07-20","Oct 3, 2023",x=" The fixed charge for homes rose from $14.49 to $18.12 a month.")
_q("Inter-County Energy Cooperative","2018-00129","2019-01-25",3.198468,3.068612,"2.00",_ks+"2018%20Cases/2018-00129/20190125_PSC_ORDER.pdf","2018-05-29","Jan 25, 2019",8.99,"Average home: $108.65 to $117.64 a month"," The fixed charge for homes rose from $8.97 to $15.20 a month.",req_rb=92.376455)

_ca="https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/"
def _w(n,dt,rr,ar,qr,out,note,when,f,**k):
    pr("CA","West Coast Gas","West Coast Gas","Gas",n,dt,rr,ar,qr,8.5,70.0 if qr else None,70.0,out,note,"California PUC decision, "+when,_ca+f,"order")
    D[-1].update(**k)
_w("A.16-07-017",  "2018-05-10",0.314791,0.289606,10.0,"Fully litigated","Rates also adjust for inflation in 2018, 2019 and 2020.","May 10, 2018","M214/K574/214574563.pdf",filed="2016-07-29",req_ror=8.5,appr_ror=7.45,req_cod=5.0,appr_cod=5.0)
_w("A.20-09-002","2021-11-18",None,-0.045133,None,"Partly settled","A small decrease.","Nov 18, 2021","M424/K371/424371436.PDF",filed="2020-09-08",appr_ror=7.45,appr_cod=5.0,appr_rb=0.573396)
_w("A.24-05-002","2025-10-30",0.115469,0.096358,None,"Settled","","Oct 30, 2025","M585/K848/585848590.PDF",filed="2024-05-03",appr_ror=7.68,appr_cod=5.75,appr_rb=0.577533)

_iu="https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/"
_it="/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file="
def _i(u,h,s,n,dt,rr,ar,qr,r,eq,out,note,when,url,**k):
    pr("IN",u,h,s,"Cause "+n,dt,rr,ar,qr,r,None,eq,out,note,"Indiana Utility Regulatory Commission order, "+when,url,"order")
    D[-1].update(**k)
_i("Boonville Natural Gas","Boonville Natural Gas","Gas","45215","2019-10-29",0.356915,0.134712,None,10.1,None,"Settled","","Oct 29, 2019",_iu+"5785c02f-57fa-e911-a996-001dd800b582"+_it+"45215+ORDER+20191029092624609.pdf",filed="2019-03-27",appr_ror=7.89,req_rb=5.833645,appr_rb=5.837802)
_i("Sycamore Gas","Sycamore Gas","Gas","45072","2019-03-06",0.773651,0.771216,None,10.05,88.79,"Settled","The equity share is of the capital structure used to set rates.","Mar 6, 2019",_iu+"940fbabc-2d40-e911-814f-1458d04ef938"+_it+"45072_ord_20190306101813281.pdf",filed="2018-03-29",appr_ror=8.97,appr_rb=15.826644,bill=9.07,bill_note="Home using 10 dekatherms in a month")
_i("Richmond Power & Light","City of Richmond","Electric","45361","2021-01-20",7.735848,5.833797,None,None,None,"Settled","City-owned utility, so no ROE is set. The increase comes in three steps of 3.72%, 2.26% and 1.10%.","Jan 20, 2021","https://www.in.gov/iurc/files/ord_45361_012021.pdf",filed="2020-03-24",req_ror=6.59,appr_ror=4.59)
_i("Crawfordsville Electric Light & Power","City of Crawfordsville","Electric","45420","2021-04-21",6.207752,None,None,None,None,"Settled","City-owned utility, so no ROE is set. The approved increase is 13.72% in two steps, a year apart, against 18.06% asked. The order gives total revenue of $39.5M but not the increase in dollars.","Apr 21, 2021",_iu+"b61d50e3-c8a2-eb11-b1ac-001dd8012e13"+_it+"ord_45420_042121.pdf",filed="2020-08-19")
_i("Frankfort Electric Utility","City of Frankfort","Electric","44856","2017-07-05",3.05914,2.616027,None,None,None,"Settled","City-owned utility, so no ROE is set. Revenue rises 8.63%.","Jul 5, 2017",_iu+"8799d52a-b361-e711-810d-1458d04e9f68"+_it+"44856_Order_070517_201707051351.pdf",filed="2016-09-27")
_oc=("Indiana consumer counselor's 2016-17 annual report","https://www.in.gov/oucc/files/AnnualReport16-17OUCCWeb.pdf")
_os=("Company testimony, May 17, 2023 (Cause 45888)",_iu+"ffb36307-ecf4-ed11-a7c6-001dd8070653"+_it+"MidwestNatGas_David%20Osmon%20Direct%20Testimony_051723.pdf")
pr("IN","Midwest Natural Gas (Indiana)","Midwest Natural Gas","Gas","Cause 44880","2017-08-16",1.2,0.873,None,10.1,None,None,"Settled","Both revenue amounts are rounded in the source.",_oc[0],_oc[1])
D[-1].update(filed="2016-11-14",appr_rb=16.498104,fsrc=dict(date=_os,appr_roe=_os,appr_rb=("Commission periodic review form, 2023","https://www.in.gov/iurc/files/2023-Midwest-Natural-Gas-Corp.-PR-Form.pdf")))
pr("IN","Community Natural Gas","Community Natural Gas","Gas","Cause 44768","2017-03-22",0.706,0.633,None,None,None,None,"Fully litigated","The state consumer counselor would have limited the increase to about $451,000. Amounts are rounded in the source, which gives no ROE.",_oc[0],_oc[1])
D[-1].update(fsrc=dict(date=("Company tariff filing, Jan 2, 2020 (Cause 45214)",_iu+"99f3caa4-902d-ea11-a98d-001dd800ba25"+_it+"45214+Community+Natural+Gas+Submission+of+Redline+Compliance+Tariff+and+Revenue+Proof+01022020.pdf")))

pr("FL","Sebring Gas System","Sebring Gas System","Gas","20190083-GU","2020-02-03",0.302041,0.262805,12.5,11.0,None,38.43,"Fully litigated","The equity share is of investor-supplied capital.","Florida PSC order PSC-2020-0047-PAA-GU, Feb 3, 2020","https://floridapsc.com/library/Orders/2020/00757-2020.pdf","order")
D[-1].update(filed="2019-06-05",req_ror=7.72,appr_ror=6.81,req_cod=5.95,appr_cod=5.25,req_rb=5.044363,appr_rb=5.021353)

_nc="https://www.ncuc.gov/statbook/"
def _n(u,h,s,n,dt,rr,ar,qr,r,out,note,src,url,**k):
    pr("NC",u,h,s,n,dt,rr,ar,qr,r,None,None,out,note,src,url,"order")
    D[-1].update(**k)
_n("Cardinal Pipeline","Williams (with Piedmont and PSNC)","Gas","G-39, Sub 38","2017-07-27",-1.97607,-3.76985,None,None,"Settled","A pipeline within the state that serves gas utilities. The order states no ROE.","North Carolina Utilities Commission orders, 2017","https://www.ncuc.gov/documents/orders2017.pdf",filed="2017-03-15",appr_rb=66.978628,appr_cod=4.27)
_n("Cardinal Pipeline","Williams (with Piedmont and PSNC)","Gas","G-39, Sub 47","2022-10-14",0.91953,-0.20329,11.04,9.55,"Settled","A pipeline within the state that serves gas utilities. The company asked for an increase and settled for a cut.","North Carolina Utilities Commission statistical report, 2023",_nc+"2023report.pdf",filed="2022-03-15",req_ror=8.72,appr_ror=7.34)
_n("New River Light and Power","Appalachian State University","Electric","E-34, Sub 54","2023-10-16",4.624748,4.288,None,None,"Settled","The university owns the utility.","North Carolina Utilities Commission statistical report, 2023",_nc+"2023report.pdf",filed="2022-12-22",bill=8.13,bill_note="1,000 kWh a month, after an offsetting cut in another charge")
_n("New River Light and Power","Appalachian State University","Electric","E-34, Sub 46","2018-03-29",1.756454,1.743202,None,None,"Settled","The university owns the utility.","North Carolina Utilities Commission statistical report, 2019",_nc+"2019report.pdf",filed="2017-07-28")
_n("Western Carolina University","Western Carolina University","Electric","E-35, Sub 51","2020-10-29",0.6375,0.612749,None,None,"Not stated","The university runs its own electric utility.","North Carolina Utilities Commission statistical report, 2021",_nc+"2021report.pdf",filed="2020-03-09")

LABELS = {
"Multi-year rate plan": ["A.16-07-017"],
"Future test year": ["20190083-GU"],
}
# Batch 33 (round 29), Dec 23, 2026: Texas transmission cases, California 2016, small Kentucky gas utilities. LABELS at the end.
_ca="https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/"
pr("CA","Liberty Utilities (CalPeco Electric)","Algonquin Power & Utilities","Electric","A.15-05-008","2016-12-01",13.571,None,10.5,10.0,55.0,52.5,"Settled","The adopted total of $77.8M is 0.71% below the rates then in force, mainly because fuel and power costs fell. The commission changed how the settlement treated some taxable income.","California PUC decision, Dec 1, 2016",_ca+"M170/K774/170774569.pdf","order")
D[-1].update(filed="2015-05-01",req_ror=7.92,appr_ror=7.51,appr_cod=4.92,appr_rb=145.662,bill=-10.98,bill_note="Average home")
pr("CA","Pacific Gas and Electric (gas transmission)","PG&E Corp.","Gas","A.13-12-012","2016-06-23",571.515,314.504,None,None,None,None,"Fully litigated","Amounts are for 2015, against rates set for 2014. The decision also sets rates for 2016, 2017 and 2018. The first increase customers paid was held to $193M because PG&E broke rules on private contacts with the commission. The return is set in a separate case.","California PUC decision, Jun 23, 2016",_ca+"M164/K610/164610296.pdf","order")
D[-1].update(filed="2013-12-19")

_px="https://interchange.puc.texas.gov/Documents/"
def _x(u,h,n,dt,note,when,f,**k):
    pr("TX",u,h,"Electric",f"PUCT {n}",dt,None,None,None,None,None,None,k.pop("out"),"Transmission rates only. "+note,f"Texas PUC order, {when}, Docket {n}",_px+f,"order")
    D[-1].update(**k)
_x("Rayburn Country Electric Cooperative","Member-owned cooperative",52353,"2022-10-06","The total yearly transmission cost is set at $48.77M, against $48.79M asked. The return is based on debt payments, not an ROE. The commission first sent the case back for more evidence on the return.","Oct 6, 2022","52353_53_1244050.PDF",out="Settled",filed="2021-07-26",req_rb=176.711076,appr_rb=176.711076,appr_ror=11.0826)
_x("Rayburn Country Electric Cooperative","Member-owned cooperative",47370,"2017-12-14","The total yearly transmission cost is set at $4.04M, against $4.12M asked. The return is based on debt payments, not an ROE.","Dec 14, 2017","47370_50_964390.PDF",out="Settled",filed="2017-06-30",appr_rb=18.104007,appr_ror=12.114)
_x("Golden Spread Electric Cooperative","Member-owned cooperative",52828,"2023-03-09","The total yearly transmission cost is set at $7.23M, against $7.40M asked. The return is based on 1.75 times debt payments, not an ROE. The commission refused about $0.4M for an executive retirement plan.","Mar 9, 2023","52828_160_1279296.PDF",out="Fully litigated",filed="2021-11-10",req_rb=12.90797,appr_ror=5.459)
_x("New Braunfels Utilities","City of New Braunfels",47129,"2017-09-29","The total yearly transmission cost is set at $1.67M, against $1.75M asked. City-owned utility, so no ROE is set.","Sep 29, 2017","47129_29_956635.PDF",out="Settled",filed="2017-05-02",appr_rb=13.956495)

_ks="https://psc.ky.gov/pscscf/"
def _g(u,h,n,dt,rr,ar,note,f,when,**k):
    pr("KY",u,h,"Gas",n,dt,rr,ar,None,None,None,None,"Fully litigated",note,"Kentucky PSC order, "+when,_ks+f,"order")
    D[-1].update(**k)
_or="The return is based on a set ratio of costs to revenue (88%), not an ROE."
_g("Kentucky Frontier Gas","Kentucky Frontier Gas","2025-00277","2026-04-29",1.162024,0.693079,_or+" An order on rehearing of June 5, 2026 changed the rate design but not the total.","2025%20Cases/2025-00277//20260429_PSC_ORDER.pdf","Apr 29, 2026",filed="2025-09-19",bill=10.58,bill_note="37.5 Ccf a month: $28.83 to $39.41, with the June 2026 rates",fsrc=dict(bill=("Kentucky PSC rehearing order, Jun 5, 2026","https://psc.ky.gov/PSCSCF/2025%20cases/2025-00277/20260605_PSC_ORDER.pdf")))
_g("Valley Gas","Valley Gas","2022-00315","2023-08-18",0.059255,0.012311,_or+" The fixed monthly charge rose from $15.00 to $15.85.","2022%20Cases/2022-00315//20230818_PSC_ORDER.pdf","Aug 18, 2023",filed="2022-10-24")
_g("CitiPower","CitiPower","2020-00342","2021-04-27",0.239627,0.156743,_or,"2020%20Cases/2020-00342//20210427_PSC_ORDER.pdf","Apr 27, 2021",filed="2020-10-28",bill=7.16,bill_note="2.58 Mcf a month: $37.42 to $44.59")
_g("Navitas KY NG","Navitas Utility","2019-00430","2020-06-17",0.23,0.0,"The commission refused the new rates. It allowed a separate charge of $0.24 per Mcf for ten years to recover a $235,338 debt to a supplier.","2019%20Cases/2019-00430//20200617_PSC_ORDER.pdf","Jun 17, 2020",filed="2020-01-17")
pr("KY","Kenergy","Member-owned cooperative","Electric","2015-00312","2016-09-15",2.563807,2.359811,None,None,None,None,"Fully litigated","The return is based on 2.00 times interest payments, not an ROE. The fixed charge for homes rose from $15.60 to $18.20 a month.","Kentucky PSC order, Sep 15, 2016",_ks+"2015%20Cases/2015-00312//20160915_PSC_ORDER.pdf","order")
D[-1].update(filed="2015-11-20",req_rb=203.987349,appr_rb=203.130417)

LABELS = {
"Multi-year rate plan": ["A.13-12-012"],
}
# Batch 34 (round 30), Dec 23, 2026: small Texas gas utilities, Kansas, Arizona cooperatives, Kentucky. LABELS at the end.
_bl="https://portalvhdskzlfb8q9lqr9.blob.core.windows.net/media/"
_rr="https://www.rrc.texas.gov/media/"
def _t(u,h,n,dt,rr,ar,r,eq,note,when,url,**k):
    pr("TX",u,h,"Gas",n,dt,rr,ar,None,r,None,eq,"Settled",note,"Texas Railroad Commission order, "+when,url,"order")
    D[-1].update(**k)
_t("CenterPoint Energy Texas Gas (South Texas)","CenterPoint Energy","GUD 10669","2018-05-22",0.490778,-3.0,9.8,55.0,"The settlement gives one total without the detail behind it.","May 22, 2018",_bl+"45517/10669finalorder.pdf",filed="2017-11-16",appr_ror=8.1116,appr_cod=6.048)
_t("SiEnergy","SiEnergy","GUD 10679","2018-06-19",2.267,1.773,None,None,"No ROE was found in the order.","Jun 19, 2018",_bl+"46114/10679finalorder.pdf",filed="2018-01-05")
_t("Atmos Energy (West Texas, Triangle system)","Atmos Energy","GUD 10900","2020-04-21",None,-0.3,9.8,60.12,"A small system that carries gas to towns and large customers. Base revenue falls 3.76%.","Apr 21, 2020",_rr+"azliyxkz/gud-10900-order.pdf",filed="2019-09-27",appr_ror=7.71,appr_cod=4.57)
_t("NatGas (Ozona, Texas)","NatGas","GUD 10899","2020-04-21",0.150821,0.165392,11.0,33.74,"The settled increase is a little more than the company first asked.","Apr 21, 2020",_rr+"0a2nxfxl/gud-10899.pdf",filed="2019-09-27",appr_ror=7.687,appr_cod=6.0)
pr("TX","West Texas Gas Utility","West Texas Gas","Gas","OS-24-00017816","2025-01-29",None,None,None,9.4,None,59.0,"Not stated","The figures come from the company's later yearly filing, which does not give the increase in dollars.","Company filing with the Texas Railroad Commission, Oct 24, 2025","https://wtg-energy.com/wp-content/uploads/2025/10/WTG-Utility-1st-Annual-GRIP-RRC-29516-min.pdf")
D[-1].update(filed="2024-07-16",appr_ror=6.8,appr_cod=3.06)
pr("TX","West Texas Gas Utility","West Texas Gas","Gas","OS-20-00004347","2021-02-10",None,None,None,9.5,None,59.0,"Not stated","The figures come from the company's later yearly filing, which does not give the increase in dollars.","Company filing with the Texas Railroad Commission, May 17, 2024","https://wtg-energy.com/wp-content/uploads/2024/06/WTG-Utility-4th-Annual-GRIP-RRC-17395.pdf")
D[-1].update(appr_ror=7.32,appr_cod=4.18)

_cn="https://curb.kansas.gov/curb_news/"
pr("KS","Southern Pioneer Electric","Pioneer Electric Cooperative","Electric","24-SPEE-688-RTS","2024-07-30",None,0.840462,None,None,None,None,"Not stated","Yearly formula review. The return is based on 1.60 times debt payments, not an ROE.","Kansas consumer board newsletter, third quarter 2024",_cn+"CURB_News_24Q3.pdf")
D[-1].update(filed="2024-05-01")
pr("KS","Southern Pioneer Electric","Pioneer Electric Cooperative","Electric","23-SPEE-792-RTS","2023-07-27",None,None,None,None,None,None,"Not stated","Yearly formula review. The source gives an increase of $1.49M in operating income, not in revenue.","Kansas consumer board newsletter, third quarter 2023",_cn+"CURB_News_23Q3.pdf")

_az="https://azcc.gov/news/home/2024/01/18/azcc-january-09-open-meeting-highlights"
pr("AZ","Duncan Valley Electric Cooperative","Member-owned cooperative","Electric","E-01703A-23-0257","2024-01-09",None,0.173587,None,None,None,None,"Not stated","The source gives no return.","Arizona Corporation Commission meeting summary, Jan 2024",_az,"release")
D[-1].update(bill=5.5,bill_note="798 kWh a month")
pr("AZ","Duncan Valley Electric Cooperative (gas)","Member-owned cooperative","Gas","G-02528A-23-0256","2024-01-09",None,0.027501,None,None,None,None,"Not stated","Homes pay about $4.76 more a month in summer and $0.83 more in winter. The source gives no return.","Arizona Corporation Commission meeting summary, Jan 2024",_az,"release")
pr("AZ","Trico Electric Cooperative","Member-owned cooperative","Electric","E-01461A-24-0244","2025-11-13",None,None,None,None,None,None,"Not stated","Decision No. 81550. The fixed charge for homes rose from $20 to $25 a month. The source does not give the total increase in dollars.","Trico Electric Cooperative","https://trico.coop/new-rates-go-in-effect-jan-1-2026/")
D[-1].update(bill=10.1,bill_note="935 kWh a month: $139.79 to $149.89")

pr("KY","Kentucky Frontier Gas","Kentucky Frontier Gas","Gas","2017-00263","2017-12-22",0.37206,0.307907,None,None,None,None,"Fully litigated","The return is based on a set ratio of costs to revenue (88%), not an ROE. The fixed charge for homes rose from $10 to $13 a month.","Kentucky PSC order, Dec 22, 2017","http://psc.ky.gov/pscscf/2017%20Cases/2017-00263//20171222_PSC_ORDER.pdf","order")
D[-1].update(filed="2017-06-30")
pr("KY","Johnson County Gas","Johnson County Gas","Gas","2018-00434","2019-07-30",0.153608,0.0,None,None,None,None,"Fully litigated","The commission refused the new rates and closed the case. The company may file again.","Kentucky PSC order, Jul 30, 2019","http://psc.ky.gov/pscscf/2018%20Cases/2018-00434/20190730_PSC_ORDER.pdf","order")
D[-1].update(filed="2019-02-04")

LABELS = {
"Formula rates and annual adjusters": ["24-SPEE-688-RTS","23-SPEE-792-RTS"],
}
# Batch 35 (round 31), Dec 23, 2026: Texas gas orders 2016-2020, Kentucky gas. LABELS at the end.
_rr="https://www.rrc.texas.gov/media/portalvhdskzlfb8q9lqr9/"
def _t(u,h,n,dt,rr,ar,r,eq,note,when,url,**k):
    pr("TX",u,h,"Gas",n,dt,rr,ar,None,r,None,eq,"Settled",note,"Texas Railroad Commission order, "+when,url,"order")
    D[-1].update(**k)
_t("Atmos Energy (Mid-Tex)","Atmos Energy","GUD 10742","2018-12-11",-1.998597,-2.850968,9.8,60.18,"Covers customers outside city limits only. The order puts the cut for the whole division at about $63.2M.","Dec 11, 2018",_rr+"49078/10742finalorder.pdf",filed="2018-06-29",appr_ror=7.97,appr_cod=5.2,bill=-3.99,bill_note="$54.54 to $50.55",
   fsrc={"bill":("Texas Railroad Commission judges' proposal, 2018",_rr+"48752/10742pfd.pdf")})
_t("Atmos Energy (West Texas)","Atmos Energy","GUD 10743","2018-12-11",-0.484804,-0.86609,9.8,60.18,"Covers customers outside city limits only. The order puts the cut for the whole division at about $9.0M.","Dec 11, 2018",_rr+"49079/10743finalorder.pdf",filed="2018-06-29",appr_ror=7.97,appr_cod=5.2)
_t("Texas Gas Service (North Texas)","ONE Gas","GUD 10739","2018-11-13",None,0.167893,9.75,62.16,"Covers customers outside city limits only. A separate charge for pipeline testing adds about $19,313 a year.","Nov 13, 2018",_rr+"48563/10739finalorder.pdf",filed="2018-06-20",appr_ror=7.55,appr_cod=3.94)
_t("Texas Gas Service (Rio Grande Valley)","ONE Gas","GUD 10656","2018-03-20",None,0.253516,9.5,61.29,"Covers customers outside city limits only. A separate charge for pipeline testing adds about $247,367 a year.","Mar 20, 2018",_rr+"44518/10656finalorderwithattachments.pdf",filed="2017-10-12",appr_ror=7.35,appr_cod=3.94)
_t("T&L Gas","T&L Gas","GUD 10738","2018-10-30",0.088616,0.088616,None,None,"A small system near Conroe. The order states no return.","Oct 30, 2018","https://portalvhdskzlfb8q9lqr9.blob.core.windows.net/media/48347/10738finalorder.pdf",filed="2018-06-12")

pr("TX","Atmos Pipeline-Texas","Atmos Energy","Gas","GUD 10580","2017-08-01",72.918007,30.697359,13.5,11.5,59.83,52.64,"Fully litigated","Change in base transport rates, from the schedules attached to the order. The company later raised its request to $80.8M.","Texas Railroad Commission order, Aug 1, 2017",_rr+"41221/10580-final-order.pdf","order")
D[-1].update(filed="2017-01-06",req_rb=1771.755131,appr_rb=1767.599981,req_ror=10.47,appr_ror=8.87,appr_cod=5.95)

_p28=("Texas Railroad Commission judges' proposal, 2020",_rr+"58910/10928-pfd.pdf")
pr("TX","Texas Gas Service (Central-Gulf)","ONE Gas","Gas","GUD 10928","2020-08-04",17.046666,10.3,10.0,9.5,62.12,59.0,"Partly settled","The company later lowered its request to $15.7M. Joining the Central Texas and Gulf Coast areas was the one point not settled, and it was approved.","ONE Gas results release, third quarter 2020","https://www.sec.gov/Archives/edgar/data/1587732/000158773220000070/ogsq32020earningsrelea.htm")
D[-1].update(filed="2019-12-20",req_ror=7.93,appr_ror=7.46,req_cod=4.53,appr_cod=4.53,
  fsrc={k:_p28 for k in ("filed","req_rev","req_roe","req_eq","req_ror","appr_ror","req_cod","appr_cod")})

_q16="https://www.sec.gov/Archives/edgar/data/1587732/000158773216000145/onegas10-qx9302016.htm"
_p06=("Texas Railroad Commission judges' proposal, Sep 2016",_rr+"35591/gud-10506-first-amended-proposal-for-decision.pdf")
pr("TX","Texas Gas Service (West Texas)","ONE Gas","Gas","GUD 10506","2016-09-27",12.8,8.8,10.0,9.5,60.1,60.1,"Fully litigated","El Paso, Permian and Dell City areas, joined into one by this case.","ONE Gas quarterly report, third quarter 2016",_q16)
D[-1].update(filed="2016-03-30",req_rb=266.650553,req_ror=7.59,fsrc={k:_p06 for k in ("filed","req_roe","req_eq","req_rb","req_ror")})
pr("TX","Texas Gas Service (Gulf Coast)","ONE Gas","Gas","GUD 10488","2016-05-03",3.1,2.3,None,None,None,None,"Settled","Galveston and South Jefferson County, joined into one area by this case. The source gives no return.","ONE Gas quarterly report, third quarter 2016",_q16)
D[-1].update(filed="2015-12")

pr("KY","Atmos Energy (Kentucky)","Atmos Energy","Gas","2015-00343","2016-08-04",3.3,0.5,None,None,None,None,"Settled","The company later lowered its request to $3.0M. The order states no ROE for this case.","Kentucky PSC order, Aug 4, 2016","https://psc.ky.gov/pscscf/2015%20Cases/2015-00343//20160804_PSC_ORDER.pdf","order")
D[-1].update(filed="2015-11-23",bill=0.05,bill_note="5.5 Mcf a month: $51.13 to $51.18")
pr("KY","B&H Gas","B&H Gas","Gas","2018-00433","2019-07-30",0.431433,0.0,None,None,None,None,"Fully litigated","The commission refused the new rates and closed the case. The company may file again.","Kentucky PSC order, Jul 30, 2019","http://psc.ky.gov/pscscf/2018%20Cases/2018-00433/20190730_PSC_ORDER.pdf","order")
D[-1].update(filed="2019-02-04")

LABELS = {
"Riders and surcharges": ["GUD 10739","GUD 10656"],
}

# Batch 36 (round 32), Dec 24, 2026: Montana, Rhode Island, Ohio, New York municipal electric utilities. LABELS at the end.
_mc="https://archive.legmt.gov/content/Committees/Administration/Consumer%20Counsel/"
def _m(u,h,sv,n,dt,rr,ar,r0,r1,out,note,when,path,**k):
    pr("MT",u,h,sv,n,dt,rr,ar,r0,r1,None,None,out,note,"Montana Consumer Counsel case report, "+when,_mc+path)
    D[-1].update(**k)
_m("Energy West Montana","Hope Utilities","Gas","D2017.9.80","2018-09-26",1.52696,0.479461,10.75,9.2,"Not stated","Final Order 7575c. After the 2017 tax cut the company lowered its request to $1.36M.","Dec 2018","Reports/120618StatusofCases.pdf",filed="2017-09-29")
_m("Cut Bank Gas","Hope Utilities","Gas","D2017.9.80 (Cut Bank)","2018-09-26",0.183284,0.128238,None,None,"Not stated","Decided together with Energy West Montana. After the 2017 tax cut the company lowered its request to $0.178M.","Dec 2018","Reports/120618StatusofCases.pdf",filed="2017-09-29")
_m("Montana-Dakota Utilities (Montana)","MDU Resources","Electric","D2018.9.60","2019-07-31",11.882128,9.0,10.3,None,"Settled","Final Order 7645e. Another $0.3M followed 12 months later. The source gives no allowed ROE.","Sep 2019","Minutes/Sept17/StatusofCasesSeptember172019.pdf",filed="2018-09-28",req_ror=7.54,
   fsrc={"filed":("Montana Consumer Counsel case report, Dec 2018",_mc+"Reports/120618StatusofCases.pdf")})
_m("Montana-Dakota Utilities (Montana gas)","MDU Resources","Gas","D2017.9.79","2018-06-13",2.820168,0.975,9.9,9.4,"Settled","Final Order 7573f. After the 2017 tax cut the company lowered its request to $1.6M.","Aug 2018","Reports/08272018StatusofCases.pdf")
_m("Montana-Dakota Utilities (Montana gas)","MDU Resources","Gas","2020.06.076","2021-02-16",8.559529,7.25,10.2,None,"Settled","Final Order 7741e. The source gives no allowed ROE.","May 2021","Reports/051921Status%20of%20Cases.pdf",filed="2020-06-22")

_ri="https://ripuc.ri.gov/sites/g/files/xkgbur841/files/"
pr("RI","Pascoag Utility District","Pascoag Utility District","Electric","24-14-EL","2024-12-19",0.444918,0.38427,None,None,None,None,"Settled","Publicly owned; the order states no ROE. Written order issued Jan 6, 2025.","Rhode Island PUC Order 25225",_ri+"2025-01/Pascoag%20Utility%20District%2024-14-EL%20Rate%20Case%20Ord25225%201-6-25-%20Final%20w-Appendix.pdf","order")
D[-1].update(filed="2024-04",bill=3.61,bill_note="500 kWh a month: $88.08 to $91.69")
pr("RI","Pascoag Utility District","Pascoag Utility District","Electric","5134","2021-12-06",0.379332,0.340484,None,None,None,None,"Settled","Publicly owned; the order states no ROE. The written order came in early 2022.","Rhode Island PUC Order 24315",_ri+"eventsactions/docket/5134-PascoagUtility-Ord24315-(2-21-22).pdf","order")
D[-1].update(filed="2021-03-19")

_oc=("Ohio Consumers' Counsel, Jul 2023","https://occ.ohio.gov/sites/default/files/about/rfp/OCC-24-132%20NEO%20Revenue%20Requirements%20&%20Rate%20Design.pdf")
pr("OH","Northeast Ohio Natural Gas","Hope Utilities","Gas","23-154-GA-AIR","2024-04-17",5.981455,None,None,None,None,None,"Not stated","The sources do not give the approved increase in dollars.","Northeast Ohio Natural Gas notice to customers","https://neogas.com/New_Tariff_Announcement.html")
D[-1].update(filed="2023-03-31",req_ror=8.71,bill=4.38,bill_note="8 Mcf a month",fsrc={k:_oc for k in ("filed","req_rev","req_ror")})
pr("OH","Northeast Ohio Natural Gas","Hope Utilities","Gas","18-1720-GA-AIR","2019-09-26",None,None,None,None,None,None,"Settled","The settlement set total yearly revenue of about $37.9M. The source does not give the increase.",_oc[0],_oc[1])
D[-1].update(appr_ror=8.12)

_dd="https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B"
_ds="https://dps.ny.gov/system/files/documents/"
def _n(u,n,dt,rr,ar,out,note,src,url,t,sv="Electric",h=None,**k):
    pr("NY",u,h or u.replace(" (New York)",""),sv,n,dt,rr,ar,None,None,None,None,out,note,src,url,t)
    D[-1].update(**k)
_S="Publicly owned: the order allows %s%% on its surplus, not an ROE."
_n("Jamestown Board of Public Utilities","25-E-0410","2025-12-18",3.247,3.246563,"Fully litigated",_S%"4.72","New York PSC order, Dec 19, 2025",_dd+"3011389B-0000-C720-9C5E-2481F3FEEB63%7D&DocTitle=Order+Determining+Revenue+Requirement","order",filed="2025-07-01",appr_rb=91.890307,appr_ror=4.69,appr_cod=4.5)
_n("Village of Rouses Point Electric","25-E-0333","2026-02-12",1.004376,1.002615,"Fully litigated",_S%"4.77","New York PSC order, Feb 13, 2026",_dd+"C038589C-0000-CC5F-A537-3F5E5A4AE8CA%7D&DocTitle=Order+Determining+Revenue+Requirement+and+Rate+Design","order",filed="2025-06-10",appr_rb=4.87515,appr_ror=4.76,bill=13.75,bill_note="500 kWh a month: $17.94 to $31.69")
_n("Village of Spencerport Electric","25-E-0229","2025-10-16",0.776098,0.591705,"Fully litigated",_S%"5.23","New York PSC order, Oct 20, 2025",_dd+"C0C6029A-0000-CF30-9944-963961D1C221%7D","order",filed="2025-04-04",appr_rb=2.084466,req_ror=4.14,appr_ror=5.01,bill=5.18,bill_note="500 kWh a month: $25.72 to $30.90")
_n("Village of Wellsville Electric","23-E-0415","2024-04-18",0.516,0.564758,"Fully litigated",_S%"4.13"+" Another $62,214 could follow from May 2025.","New York PSC order, Apr 19, 2024",_dd+"20A1F78E-0000-C616-AC01-90923500C0D9%7D","order",filed="2023-07-31",appr_rb=5.545741,req_ror=4.62,appr_ror=4.0,appr_cod=3.85)
_n("Boonville Municipal Commission","24-E-0244","2024-09-19",0.942,0.647838,"Fully litigated",_S%"4.21"+" A second increase of $108,000 was refused.","New York PSC order, Sep 20, 2024",_dd+"60861092-0000-C715-89BD-6A44F27076F7%7D","order",filed="2024-04-19",req_rb=3.73794,appr_rb=3.686765,req_ror=4.49,appr_ror=3.91,appr_cod=3.0,bill=3.88,bill_note="500 kWh a month in summer: $29.23 to $33.11")
_n("Village of Fairport Electric","20-E-0595","2021-05-13",0.400738,0.445865,"Fully litigated",_S%"1.80"+" The village later raised its request to $535,292. Another $164,598 followed in year 2.","New York PSC order, May 14, 2021",_dd+"AED25C6B-1955-46AD-8D3A-B5EA89094E8A%7D","order",filed="2020-11-18",appr_rb=31.656189,appr_ror=2.16,appr_cod=3.48,bill=0.78,bill_note="750 kWh a month: $40.17 to $40.95")
_n("Massena Electric Department","15-E-0307","2016-04-20",0.857227,0.857227,"Settled",_S%"3.92","New York PSC order, Apr 21, 2016",_dd+"256F6606-7647-4FBB-9F2A-21AAE3A0779C%7D","order",filed="2015-05-29",appr_rb=15.856535,appr_ror=3.89)
_C="New York PSC meeting summary, "
def _c(u,n,dt,rr,ar,note,when,path,**k): _n(u,n,dt,rr,ar,"Not stated",note,_C+when,_ds+path,"release",**k)
_M="Publicly owned. The meeting summary gives no return."
_c("Village of Fairport Electric","24-E-0328","2024-11-14",2.675,1.48982,"Publicly owned. Another $445,801 followed in Dec 2025. The meeting summary gives no return.","Nov 14, 2024","2024/11/11.14.24-consent-agenda-staff-report-final.pdf",fsrc={"req_rev":("New York DPS notice, Jul 2024","https://dps.ny.gov/event/fairport-v-psc-seeks-comment-village-fairport-monroe-county-proposal-amend-its-electric")})
_c("Village of Westfield Electric","24-E-0379","2024-11-14",None,0.945015,_M,"Nov 14, 2024","2024/11/11.14.24-consent-agenda-staff-report-final.pdf")
_c("Village of Arcade Electric","25-E-0382","2026-01-22",None,0.486371,_M,"Jan 22, 2026","2026/01/january-2026-consent-agenda-report.pdf")
_c("Village of Endicott Electric","25-E-0285","2025-09-18",0.629445,0.511333,_M,"Sep 18, 2025","2025/09/september-2025-consent-agenda-report.pdf",fsrc={"req_rev":("New York DPS notice, Jun 2025","https://dps.ny.gov/event/endicott-v-psc-seeks-comment-proposed-tariff-amendments-filed-village-endicott-would-increase")})
_c("Village of Greene Electric","25-E-0463","2026-03-19",None,0.532732,_M,"Mar 19, 2026","2026/03/march-2026-consent-agenda-report.pdf")
_c("Village of Churchville Electric","23-E-0159","2023-09-14",None,0.162881,"Publicly owned. On Feb 15, 2024, after a rehearing, the commission approved an increase of $92,753 for the rate year.","Sep 14, 2023","2023/09/9.14.23-consent-agenda-report-final.pdf")
_c("Village of Groton Electric","22-E-0060","2022-07-14",None,0.302581,_M,"Jul 14, 2022","2022/11/summary-of-consent-agenda-items-for-the-july-14-2022-session.pdf")
_c("Village of Theresa Electric","22-E-0543","2023-04-20",None,0.085383,"Publicly owned. A second step adds $10,869. The meeting summary gives no return.","Apr 20, 2023","2023/04/consent-agenda-report-april-20-2023-session-final.pdf")
_c("Penn Yan Municipal Utilities Board","23-E-0728","2024-06-20",None,0.925564,_M,"Jun 20, 2024","2024/06/6.20.24-consent-agenda-staff-report-final.pdf")
_c("Pennsylvania Electric (New York)","22-E-0668","2023-06-22",None,0.3,"Serves the Waverly area. The meeting summary gives no return.","Jun 22, 2023","2023/06/6.22.23-consent-agenda-report-final.pdf",h="FirstEnergy")
_c("Valley Energy (New York)","26-G-0283","2026-10-15",0.3,0.3,"The meeting summary gives no return.","Oct 15, 2026","2026/10/october-2026-consent-agenda-report-.pdf",sv="Gas",h="Valley Energy",fsrc={"req_rev":("New York DPS notice, 2026","https://dps.ny.gov/event/comments-due-proposal-filed-valley-energy-inc-increase-its-total-annual-revenues-about-300000")})
pr("NY","Niagara Mohawk (National Grid)","National Grid","Gas","24-G-0323","2025-08-14",148.0,57.4,10.0,9.5,None,48.0,"Settled","The increases are spread evenly over 3 years. Without that, year 1 would be $91.1M.","New York PSC order, Aug 14, 2025",_dd+"2087A998-0000-C22F-BBDD-FA9090F43FAC%7D","order")
D[-1].update(filed="2024-05-28",appr_cod=4.45,bill=7.66,bill_note="78 therms a month, West region")

LABELS = {
"Multi-year rate plan": ["24-G-0323","20-E-0595","24-E-0328"],
}

# Batch 37 (round 33), collected Dec 24, 2026: MO, NH, OK, AR 2024-26; TX and KS 2016.
_og17=("ONE Gas quarterly report, first quarter 2017","https://www.sec.gov/Archives/edgar/data/1587732/000158773217000023/onegas10-qx3312017.htm")
_mo=("Evergy Missouri West 2024 financial report","https://investors.evergy.com/static-files/79c41fa2-1bd9-445b-9de7-9ec40e2ddd01")
_mc=("Missouri PSC order, May 30, 2024","https://efis.psc.mo.gov/Document/Display/785607")
pr("MO","Evergy Missouri West","Evergy","Electric","ER-2024-0189","2024-12-04",104.5,55.0,10.5,None,52.0,None,"Partly settled","The increase is after lowering fuel and purchased power costs in base rates by about $49M. The report states no allowed return. New rates began in January 2025.",_mo[0],_mo[1],"press")
D[-1].update(filed="2024-02-02",fsrc={"req_rev":_mc,"docket":_mc,"filed":_mc,"date":("Missouri PSC order, Dec 17, 2025","https://efis.psc.mo.gov/Document/Display/860559")})
pr("NH","Unitil Energy Systems","Unitil Corp.","Electric","DE 25-025","2026-04-27",None,13.0,None,9.45,None,52.67,"Not stated","Permanent rates from May 1, 2026, settled back to the start of temporary rates on July 1, 2025.","Unitil investor presentation, May 5, 2026","https://investors.unitil.com/static-files/25065fc8-b4db-4d4a-9855-bd798a1395c3","press")
D[-1].update(filed="2025-05",fsrc={"filed":("Unitil news release, May 1, 2025","https://unitil.com/news/unitil-energy-systems-files-change-electric-distribution-rates-new-hampshire-customers")})
pr("OK","Oklahoma Natural Gas","ONE Gas","Gas","n/s (Oklahoma Natural Gas 2026 review)","2026-10-14",28.7,28.7,None,None,None,None,"Not stated","Yearly review under a formula plan, which keeps the 9.4% ROE set earlier. Rates began on June 26, 2026, subject to refund. The approval has been appealed to the state supreme court.","ONE Gas third quarter 2026 results","https://www.sec.gov/Archives/edgar/data/1587732/000158773226000050/ogskmmddyyyearningsrelease.htm","press")
_d=("ONE Gas investor update, Sep 2026","https://s23.q4cdn.com/945657003/files/doc_presentations/2026/Sep/11/September-2026-Investor-Deck-Update.pdf")
D[-1].update(filed="2026-02",bill=1.53,bill_note="average home, after tax credits",fsrc={"appr_rev":_d,"note":_d,"bill":("KTUL report, Apr 30, 2026","https://ktul.com/news/local/oklahoma-natural-gas-seeks-287m-base-rate-hike-average-bills-could-rise-153-a-month")})
pr("AR","Arkansas Electric Cooperative Corporation","Arkansas Electric Cooperative Corporation","Electric","25-071-U","2026-04-20",54.1,None,None,None,None,None,"Not stated","Wholesale supplier owned by its member cooperatives, so there is no ROE. Order No. 6 approved the application, which asked for 5% more. The commission's report does not restate the dollar amount granted.","Arkansas PSC quarterly report, Jun 30, 2026","https://media.ark.org/psc/QR_6-30-26.pdf","release")
pr("TX","Texas Gas Service (Central Texas and South Texas)","ONE Gas","Gas","GUD 10526","2016-11-15",11.6,6.8,None,9.5,None,60.5,"Settled","The case joined the Central Texas and South Texas service areas.","ONE Gas quarterly report, first quarter 2017",_og17[1],"press")
_p=("Texas Railroad Commission judges' proposal, GUD 10526","https://www.rrc.texas.gov/media/portalvhdskzlfb8q9lqr9/36611/gud-10526-pfd-attachments.pdf")
D[-1].update(filed="2016-06-20",appr_ror=7.308,appr_cod=3.95,fsrc={k:_p for k in("filed","appr_roe","appr_eq","appr_ror","appr_cod")})
pr("KS","Kansas Gas Service","ONE Gas","Gas","16-KGSG-491-RTS","2016-11-29",28.0,8.1,None,None,None,None,"Settled","Net of a pipe replacement charge moved into base rates; with it the ask was $35.4M and the grant $15.5M. The settlement states no ROE.",_og17[0],_og17[1],"press")
_k=("Kansas Corporation Commission minutes, Nov 29, 2016","https://www.kcc.ks.gov/commission_meetings_files/minutes_20161129.pdf")
D[-1].update(filed="2016-05",fsrc={"docket":_k,"date":_k})

LABELS = {
"Formula rates and annual adjusters": ["n/s (Oklahoma Natural Gas 2026 review)"],
}

# Batch 38 (round 34), collected Dec 24, 2026: OR, IL, WI, WY, CT, MD, AZ, AK 2021-26.
_pc=("Portland General Electric investor presentation, Apr 28, 2022","https://investors.portlandgeneral.com/static-files/28b6c2d8-5974-4810-b541-4c06e7d3af84")
pr("OR","Portland General Electric","Portland General Electric","Electric","UE 394","2022-04-25",59.0,10.0,None,9.5,None,50.0,"Not stated","The commission's figure. The company counts a $74M increase, of which $64M is higher power costs. New rates began May 9, 2022.","Oregon PUC news release, Apr 27, 2022","https://www.oregon.gov/puc/news-events/Documents/PR-202205.pdf","release")
D[-1].update(appr_rb=5600,appr_ror=6.83,appr_cod=4.125,fsrc={**{k:_pc for k in("appr_roe","appr_eq","appr_rb","appr_ror","appr_cod","note")},"date":("Portland General Electric 8-K, May 10, 2022","https://www.sec.gov/Archives/edgar/data/784977/000078497722000039/por-20220510.htm")})
_ip=("Idaho Power quarterly report, third quarter 2024","https://www.sec.gov/Archives/edgar/data/49648/000105787724000047/R18.htm")
pr("OR","Idaho Power (Oregon)","IDACORP","Electric","UE 426","2024-09-23",10.7,6.7,10.4,9.5,51.0,50.0,"Settled","Rates rose 12.14% on Oct 15, 2024.","Oregon PUC Order 24-311","https://apps.puc.state.or.us/orders/2024ords/24-311.pdf","order")
D[-1].update(filed="2023-12-15",appr_rb=188.9,req_ror=7.807,appr_ror=7.302,req_cod=5.104,appr_cod=5.104,fsrc={"appr_eq":_ip,"appr_cod":_ip,"appr_rb":_ip,"date":("Oregon PUC docket page, UE 426","https://apps.puc.state.or.us/edockets/DocketNoLayout.asp?DocketID=23908")})
pr("OR","Cascade Natural Gas (Oregon)","MDU Resources","Gas","UG 525","2026-10-13",16.4,12.0,10.4,9.5,50.0,50.0,"Settled","The company lowered its ask to $13.8M during the case. New rates began Oct 31, 2026.","Oregon PUC Order 26-386","https://apps.puc.state.or.us/orders/2026ords/26-386.pdf","order")
D[-1].update(filed="2025-11-25",req_ror=7.866,appr_ror=7.416,req_cod=5.332,appr_cod=5.332,roe_why="The order calls 9.5% a small step up from the 9.4% set in the company's last case.")
_mt=("ICC news release, Oct 8, 2026","https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/33022-100826-10.08.26-mtcarmel-26-0007.pdf.pdf")
pr("IL","Mt. Carmel Public Utility","Mt. Carmel Public Utility","Electric","26-0007","2026-10-08",None,2.16,None,10.65,None,None,"Not stated","The commission took $61,000 off the request. The allowed ROE was 11.29% before.",*_mt,"release")
pr("IL","Mt. Carmel Public Utility","Mt. Carmel Public Utility","Gas","26-0007 (gas)","2026-10-08",None,0.55,None,10.5,None,None,"Not stated","The allowed ROE was 11.41% before.",*_mt,"release")
_wa=("Settlement agreement, May 26, 2021 (copy hosted by Wisconsin Public Radio)","https://wpr-public.s3.amazonaws.com/wprorg/412171.pdf")
_wr=("Wisconsin Public Radio, Nov 22, 2021","https://www.wpr.org/economy/higher-utility-bills-store-xcel-and-alliant-customers-utilities-make-clean-energy-transition")
_wl=("Alliant Energy 2022 results release","https://www.sec.gov/Archives/edgar/data/352541/000035254123000012/lnt022320238-kexh991.htm")
for _sv,_dk,_a,_n in(("Electric","6680-UR-123",70.3,"Covers 2022 and 2023. The settlement asked for a 6.2% rise; the radio report puts the approved 2022 rise at 10.9%. The final dollar amount was not found."),("Gas","6680-UR-123 (gas)",15.4,"Covers 2022, with gas rates for 2023 to be reset later. The radio report puts the approved rise at 8.6%, the same as in the settlement. The final dollar amount was not found.")):
    pr("WI","Wisconsin Power and Light","Alliant Energy",_sv,_dk,"2021-11-18",_a,None,10.0,10.0,52.5,52.5,"Settled",_n,*_wr,"press")
    D[-1].update(filed="2021-05-27",fsrc={**{k:_wa for k in("docket","req_rev","req_roe","appr_roe","req_eq","appr_eq","filed")},"outcome":_wl})
_bh=("Black Hills Corp. third quarter 2026 results","https://ir.blackhillscorp.com/news-releases/news-release-details/black-hills-corp-reports-2026-third-quarter-results-and")
_bo=("Wyoming PSC order, May 21, 2026","https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/9bf853ad-1d18-4dc0-b9f8-325b8d531ddc")
pr("WY","Black Hills Power (Wyoming)","Black Hills Corp.","Electric","20002-148-ER-26","2026-10-07",5.121592,4.0,None,9.6,None,53.0,"Settled","Serves northeast Wyoming. Its rates were last set in 2014.",*_bh,"press")
D[-1].update(filed="2026-03-18",fsrc={"req_rev":_bo,"docket":_bo,"note":("Black Hills Energy rate review page","https://www.blackhillsenergy.com/billing-and-payments/rates-and-regulatory-information/northeastern-wyoming-electric-regulatory-rate")})
_ct=("CT Mirror, Sep 16, 2026","https://ctmirror.org/2026/09/16/pura-gas-rate-cuts-appeal/")
_ca=("Connecticut Attorney General news release, Sep 16, 2026","https://portal.ct.gov/ag/press-releases/2026-press-releases/decreasing-rates-for-connecticut-natural-gas-and-southern-connecticut-gas")
_cs=("Connecticut Intel, Nov 2026","https://connecticutintel.substack.com/p/cng-and-southern-connecticut-gas")
pr("CT","Connecticut Natural Gas","Avangrid","Gas","23-11-02 (CNG, 2026 remand)","2026-09-16",None,-1.8,None,9.2,None,None,"Fully litigated","New decision after a court threw out the one of Nov 2024. The $1.8M is on top of the 2024 cut; the two together come to $26.4M.",*_ct,"press")
D[-1].update(fsrc={"appr_rev":_ca,"note":_cs})
pr("CT","Southern Connecticut Gas","Avangrid","Gas","23-11-02 (SCG, 2026 remand)","2026-09-16",None,0.4,None,9.2,None,None,"Fully litigated","New decision after a court threw out the one of Nov 2024. It gives back $0.4M of the 2024 cut, which leaves a cut of $10.9M.",*_ct,"press")
D[-1].update(fsrc={"appr_rev":_ca,"note":_cs})
_ml=("Maryland PSC list of rate cases","https://psc.maryland.gov/online-services/file-a-public-comment/utility-rate-cases/")
_mc=("Chesapeake Utilities quarterly report, third quarter 2025","https://www.sec.gov/Archives/edgar/data/19745/000162828025050291/cpk-20250930.htm")
pr("MD","Chesapeake Utilities (Maryland)","Chesapeake Utilities","Gas","Case 9722","2024-09-26",6.9,2.6,11.5,None,None,None,"Partly settled","Covers Chesapeake's Maryland division, Sandpiper Energy and Elkton Gas. The commission took the settled $2.6M but refused the settlement's rate design and $0.88M for a new billing system. A second order in 2025 allowed $0.9M for that system.","Maryland PSC 2024 annual report","https://psc.maryland.gov/wp-content/uploads/MD-PSC-2024-Annual-Report.pdf","order")
D[-1].update(filed="2024-01-30",appr_ror=6.88,fsrc={"date":_ml,"req_rev":_mc,"req_roe":_mc})
_th=("Maryland PSC news release, 2026","https://psc.maryland.gov/news/2026/maryland-psc-to-hear-public-comments-on-town-of-thurmonts-electricity-rate-increase-request/")
pr("MD","Thurmont Municipal Light Company","Town of Thurmont","Electric","Case 9833","2026-06-19",1.114,None,None,None,None,None,"Not stated","Town-owned utility with about 2,900 customers, so there is no ROE. Decided by Order 92471; the amount allowed was not found.",*_ml,"release")
D[-1].update(filed="2025-11-14",fsrc={"req_rev":_th,"note":_th})
_ss=("Patagonia Regional Times","https://patagoniaregionaltimes.org/sulphur-springs-has-first-rate-hike-since-2016/")
_sa=("SSVEC 2025 annual report","https://www.ssvec-annualreport.org/")
pr("AZ","Sulphur Springs Valley Electric Cooperative","Member-owned cooperative","Electric","n/s (SSVEC 2025 case)","2025-12-03",None,None,None,None,None,None,"Not stated","Member-owned, so there is no ROE. Revenue rises by about 7.79%, the first increase since 2016. The sources give no total in dollars.",*_ss,"press")
D[-1].update(bill=11.25,bill_note="average home, about 752 kWh a month",fsrc={"note":_sa,"date":_ss})
pr("AK","Chugach Electric Association","Member-owned cooperative","Electric","U-23-047 / U-23-048","2024-09-25",None,None,None,None,None,None,"Partly settled","Member-owned, so there is no ROE. The co-op asked to earn 1.75 times its interest costs; the commission kept 1.55. Final rates came out 1% below the interim ones. The source gives no total increase in dollars.","Alaska Energy Transparency Project","https://www.akenergytransparency.org/news/the-chugach-rate-casea-wrap-up","press")
D[-1].update(filed="2023-07-03")

LABELS = {
"Multi-year rate plan": ["6680-UR-123"],
"Settlement changed by commission": ["Case 9722"],
}

# Batch 39 (round 35), collected Dec 24, 2026: ND, KS, MO, DE, WI, AZ, AK, GA (GA yearly reviews 2017-2026).
_nc=("Xcel Energy compliance filing, Dec 6, 2024, North Dakota PSC","https://www.psc.nd.gov/webdocs/case/23-0367/095-010.pdf")
_na=("Xcel Energy application, Dec 29, 2023, North Dakota PSC","https://www.psc.nd.gov/webdocs/case/23-0367/001-010.pdf")
_ns=("Settlement agreement, Aug 14, 2024, North Dakota PSC","https://www.psc.nd.gov/webdocs/case/23-0367/078-010.pdf")
pr("ND","Northern States Power-Minnesota (North Dakota gas)","Xcel Energy","Gas","PU-23-367","2024-11-07",8.463,7.348,10.2,9.9,52.5,52.5,"Settled","The company later trimmed the increase to $7.2M once actual case costs were known. Temporary rates began Mar 1, 2024, and part was refunded.",*_nc,"press")
D[-1].update(filed="2023-12-29",req_rb=167.970,appr_rb=164.918,req_ror=7.52,appr_ror=7.36,bill=4.81,bill_note="65 therms a month: $54.01 to $58.81",fsrc={"filed":_na,"req_rev":_na,"req_roe":_na,"req_eq":_na,"req_ror":_na,"appr_rev":_ns})
_kn=("Kansas Corporation Commission public notice, Jun 2021","https://kcc.ks.gov/images/PDFs/your-opinion-matters/Black_Hills_Public_Notice_6-14-21_FINAL.pdf")
_kc=("CURB newsletter, Oct 2021","https://www.curb.kansas.gov/curb_news/CURB_Newsletter_211029.pdf")
_kk=("Kansas Corporation Commission news release, Dec 30, 2021","https://kcc.ks.gov/news-12-30-21")
pr("KS","Black Hills Energy (Kansas gas)","Black Hills Corp.","Gas","21-BHCG-418-RTS","2021-12-30",5.3,0.0,None,None,None,None,"Settled","The ask is net of a pipeline charge customers already paid; it was $10.2M in full. About $6.6M of that charge moved into base rates. The fixed monthly charge rose from $16.94 to $18.50, and $9.1M in tax savings goes back over three years.",*_kk,"release")
D[-1].update(filed="2021-05",fsrc={"docket":_kn,"req_rev":_kn,"appr_rev":_kc,"outcome":_kc,"note":_kc})
_mr=("Missouri PSC news release, Jun 27, 2022","https://psc.mo.gov/NaturalGas/PSC_Approves_Agreement_Reached_in_Liberty_Natural_Gas_Rate_Case--pr-22-183")
pr("MO","Empire District Gas (Liberty)","Algonquin Power & Utilities","Gas","GR-2021-0320","2022-06-23",1.36,1.0,None,None,None,None,"Settled","The parties settled all but some terms for schools that buy their own gas; the commission left those terms unchanged.","Missouri PSC Report and Order","https://efis.psc.mo.gov/Document/Display/111746","order")
D[-1].update(filed="2021-08-23",bill=1.50,bill_note="Average home",fsrc={"req_rev":_mr})
pr("DE","Delmarva Power & Light (Delaware gas)","Exelon","Gas","22-0002","2022-10-12",None,7.6,None,9.6,None,49.94,"Settled","New rates began Nov 1, 2022. The settlement does not set a rate base.","Exelon fourth quarter 2022 results slides","https://www.sec.gov/Archives/edgar/data/1109357/000110935723000016/exc-20230214ex992.htm","press")
D[-1].update(filed="2022-01-14",appr_ror=6.57)
pr("WI","Village of Bangor Electric","Village of Bangor","Electric","350-ER-108","2025-06-03",0.085352,0.049788,None,None,None,None,"Not stated","Village-owned, so there is no ROE; the 8.30% is the overall return.","Wisconsin PSC final decision","https://villageofbangorwi.gov/vertical/sites/%7B642DDB40-10DF-4666-AC6D-6B86A35F8FA5%7D/uploads/PSC_Rate_Case_-_Final_Decision.pdf","order")
D[-1].update(filed="2024-07-20",appr_rb=2.502892,appr_ror=8.30)
pr("AZ","Navopache Electric Cooperative","Member-owned cooperative","Electric","E-01787A-24-0278","2025-12-03",None,None,None,None,None,None,"Not stated","Member-owned, so there is no ROE. Decision No. 81585. New rates began Jan 1, 2026. The notice does not give the total increase.","Navopache Electric Cooperative customer notice, Dec 23, 2025","https://navopache.org/wp-content/uploads/2026/01/2025-12-23-NEC-Customer-Notice12177015.3.pdf","press")
D[-1].update(bill=7.66,bill_note="520 kWh a month: $72.64 to $80.30")
pr("AZ","Mohave Electric Cooperative","Member-owned cooperative","Electric","E-01750A-25-0203","2026-02-04",None,None,None,None,None,None,"Not stated","Member-owned, so there is no ROE. Decision No. 81645. The home fixed charge rose from $24.31 to $30.30 on Mar 1, 2026. The notice does not give the total increase.","Mohave Electric Cooperative member notice, Feb 12, 2026","https://www.mohaveelectric.com/wp-content/uploads/Rate-Change-Member-Notification_Combined.pdf","press")
D[-1].update(bill=5.99,bill_note="974 kWh a month: $111.08 to $117.07")
pr("AK","Goat Lake Hydro","Alaska Power & Telephone","Electric","TA7-521","2026-05-13",None,None,None,None,None,None,"Fully litigated","Sells power wholesale for Haines and Skagway. It asked for 69.92% more. The commission refused, leaving out the Lutak plant and a 1998 undersea cable. Customers get back part of a 40% temporary rise. The final rate was still to be set.","Juneau Independent, Jun 2026","https://www.juneauindependent.com/post/69-92-power-rate-hike-in-haines-rejected-residents-to-be-refunded-for-portion-of-increases","press")
D[-1].update(fsrc={"docket":("State of Alaska public notice, Dec 23, 2024","https://aws.state.ak.us/OnlinePublicNotices/notices/View.aspx?id=217900")})
def _ga(y): return ("Georgia PSC annual report %d"%y,"https://psc.ga.gov/site/downloads/annual_reports/%d_GAPSC_Annual_Report.pdf"%y)
_ln="Liberty Utilities (Peach State Natural Gas)";_lh="Algonquin Power & Utilities"
pr("GA",_ln,_lh,"Gas","42959","2020-07-21",3.2,1.382,10.5,10.2,56.0,None,"Settled","Also set up yearly rate reviews.",*_ga(2020),"release")
D[-1].update(filed="2020-04-01")
_yr="Yearly review under a formula, so no new ROE was set."
pr("GA",_ln,_lh,"Gas","42959 (2023 review)","2023-01-24",None,1.69137,None,None,None,None,"Settled",_yr,*_ga(2022),"release")
D[-1].update(filed="2022-10-01",bill=2.39,bill_note="Typical home")
pr("GA",_ln,_lh,"Gas","42959 (2024 review)","2024-02-01",1.2,1.079813,None,None,None,None,"Settled",_yr,*_ga(2023),"release")
D[-1].update(filed="2023-10-03",bill=0.70,bill_note="Typical home")
pr("GA",_ln,_lh,"Gas","34734 (2017 review)","2017-01-31",1.239655,1.119666,None,None,None,None,"Not stated",_yr+" New rates began Feb 1, 2017.",*_ga(2017),"release")
D[-1].update(filed="2016-09-30")
pr("GA",_ln,_lh,"Gas","34734 (2019 review)","2019-01-31",0.749753,0.624674,None,None,None,None,"Settled",_yr+" New rates began Feb 1, 2019.",*_ga(2019),"release")
D[-1].update(filed="2018-10-17")
pr("GA","Atlanta Gas Light","Southern Company","Gas","40828 (2018 review)","2018-05-09",22.131824,None,None,None,None,55.0,"Settled","Yearly review under a formula, so no new ROE was set. After the 2017 federal tax cut, customers got a $16M credit instead of an increase, and rates were frozen through 2019. The equity share rose from 51%.",*_ga(2018),"release")
D[-1].update(filed="2017-12-01")
pr("GA","Atlanta Gas Light","Southern Company","Gas","42315 (2023 review)","2022-12-20",65.13,52.70686,None,None,None,None,"Settled",_yr+" The company lowered its ask to $62.89M in Dec 2022. New rates began Jan 1, 2023.",*_ga(2022),"release")
D[-1].update(filed="2022-07-01")
pr("GA","Atlanta Gas Light","Southern Company","Gas","42315 (2026 review)","2025-12-16",65.2,65.2,None,None,None,None,"Not stated","Second year of a three-year settlement; it took effect once staff confirmed that it kept to the terms. A home bill may rise by no more than $2.99 a month.","Georgia PSC staff statement of confirmation, Dec 16, 2025","https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/224900/106129","order")
D[-1].update(filed="2025-07-01")

LABELS = {
"Riders and surcharges": ["21-BHCG-418-RTS"],
"Formula rates and annual adjusters": ["42959","42959 (2023 review)","42959 (2024 review)","34734 (2017 review)","34734 (2019 review)","40828 (2018 review)","42315 (2023 review)","42315 (2026 review)"],
}

# Batch 40 (round 36), collected Dec 24, 2026: IA, KY, KS, WA. Commission orders and releases only.
pr("IA","Liberty Utilities (Midstates, Iowa gas)","Algonquin Power & Utilities","Gas","RPU-2020-0002","2021-10-27",0.533892,0.45,None,None,None,None,"Settled","The settlement was filed on Jul 13, 2021.","Iowa Utilities Board news release, Oct 27, 2021","https://iub.iowa.gov/press-release/2021-10-27/iub-approves-settlement-liberty-utilities-rate-request","release")
D[-1].update(filed="2020-12")
pr("KY","Kenergy","Member-owned cooperative","Electric","2021-00066","2021-06-24",3.665491,3.816512,None,None,None,None,"Fully litigated","Member-owned, so there is no ROE. The commission allowed slightly more than the co-op asked for, but refused to raise the fixed monthly charge of $18.20.","Kentucky PSC order","https://psc.ky.gov/pscscf/2021%20Cases/2021-00066/20210624_PSC_ORDER.pdf","order")
D[-1].update(filed="2021-03-11",bill=6.87,bill_note="1,248 kWh a month: $145.54 to $152.41")
pr("KS","Empire District Electric (Liberty, Kansas)","Algonquin Power & Utilities","Electric","21-EPDE-444-RTS","2022-05-26",4.465956,-0.636091,None,None,None,None,"Settled","The company withdrew the rest of its request, which was about adding wind farms to rates, and may ask again later.","Kansas Corporation Commission report to the legislature, 2023","https://www.kcc.ks.gov/images/PDFs/legislative-reports/2023_Utilities_and_Common_Carriers_Report.pdf","release")
D[-1].update(filed="2021-05-28")
pr("WA","NW Natural (Washington)","NW Natural Holdings","Gas","UG-181053","2019-10-21",8.3,5.1,None,None,None,None,"Settled","New rates began Nov 1, 2019.","Washington UTC news release, Oct 21, 2019 (copy hosted by CleanTech Alliance)","https://www.cleantechalliance.org/2019/10/22/state-regulators-approve-increase-to-nw-natural-customer-rates/","release")
D[-1].update(filed="2018-12",req_ror=7.63,appr_ror=7.16,bill=1.81,bill_note="57 therms a month")

LABELS = {}

# Batch 41 (round 37), started Dec 24, 2026. Commission orders and releases only.
pr("MA","Western Massachusetts Electric (Eversource)","Eversource Energy","Electric","D.P.U. 17-05","2017-11-30",34.676801,24.785725,10.5,10.0,53.34,54.51,"Fully litigated","Decided in the same order as its sister company NSTAR Electric. New rates started Feb 1, 2018.","Massachusetts DPU order, D.P.U. 17-05, Nov 30, 2017","https://www.mass.gov/files/documents/2018/01/26/17-05_Final_Order_Revenue_Requirement_11-30-17.pdf","order")
D[-1].update(filed="2017-01-17",req_ror=7.50,appr_ror=7.26,appr_cod=3.97)

# North Dakota, from the commission's own case files
_ndc="https://www.psc.nd.gov/webdocs/case/"
pr("ND","Otter Tail Power (North Dakota)","Otter Tail Corp.","Electric","PU-17-398","2018-09-26",13.1,4.6,None,9.77,None,52.5,"Settled","Both amounts are after moving some charges from separate riders into base rates. The company cut its request to $7.5M after the federal tax cut. The commission took $200,000 of economic development costs out of the settlement and kept the home customer charge at $14.00 a month or less. New rates started Feb 1, 2019.","North Dakota PSC order, Case PU-17-398, Sep 26, 2018",_ndc+"17-0398/226-020.pdf","order")
D[-1].update(filed="2017-11-02",appr_ror=7.64,appr_cod=5.35)
pr("ND","Montana-Dakota Utilities (North Dakota)","MDU Resources","Electric","PU-16-666","2017-06-16",13.381639,7.5,None,9.65,None,51.403,"Settled","A lower 9.45% ROE applies to the generation rider. AARP joined the settlement.","North Dakota PSC order, Case PU-16-666, Jun 16, 2017",_ndc+"16-0666/136-020.pdf","order")
D[-1].update(filed="2016-10-14",appr_ror=7.364,appr_cod=5.245,bill=4.50,bill_note="Home using 980 kWh a month, average increase")
pr("ND","Montana-Dakota Utilities (North Dakota gas)","MDU Resources","Gas","PU-17-295","2018-09-26",5.868389,2.5,None,9.4,None,50.996,"Settled","The company cut its request to $3.6M in January 2018. AARP did not join the settlement.","North Dakota PSC order, Case PU-17-295, Sep 26, 2018",_ndc+"17-0295/225-020.pdf","order")
D[-1].update(filed="2017-07-21",appr_ror=7.236,appr_cod=5.282,bill=1.27,bill_note="Average home customer, a month")

# Texas gas, from Railroad Commission final orders
_rr="https://www.rrc.texas.gov/media/portalvhdskzlfb8q9lqr9/"
pr("TX","CenterPoint Energy Texas Gas (Houston and Texas Coast)","CenterPoint Energy","Gas","GUD 10567","2017-05-23",31.357668,16.5,None,9.6,None,55.15,"Settled","The amount asked is from the company's corrected filing.","Railroad Commission of Texas final order, GUD 10567, May 23, 2017",_rr+"39962/10567-final-order-05-23-17.pdf","order")
D[-1].update(filed="2016-11-16",appr_ror=8.0237,appr_cod=6.0853)
pr("TX","CenterPoint Energy Texas Gas (Beaumont and East Texas)","CenterPoint Energy","Gas","GUD 10920","2020-06-16",None,4.0,None,9.65,None,56.95,"Settled","The order says the increase is about $2.8M less than the company first asked for. New rates started in October 2020.","Railroad Commission of Texas final order, GUD 10920, Jun 16, 2020",_rr+"58437/10920-order.pdf","order")
D[-1].update(filed="2019-11-14",appr_ror=7.7377,appr_cod=5.2079)
_p766=("Railroad Commission of Texas proposal for decision, GUD 10766",_rr+"49999/10766pfd.pdf")
pr("TX","Texas Gas Service (Borger-Skellytown)","ONE Gas","Gas","GUD 10766","2019-02-05",0.128079,0.127088,None,9.75,None,62.16,"Settled","Covers customers outside city limits. Rates inside the cities fell by $147,088, so revenue for the whole area fell by $20,000.","Railroad Commission of Texas final order, GUD 10766, Feb 5, 2019",_rr+"50270/10766-ord-with-attachments.pdf","order")
D[-1].update(filed="2018-08-30",appr_ror=7.55,appr_cod=3.94,fsrc=dict(req_rev=_p766))
_p988=("Railroad Commission of Texas proposal for decision, GUD 10988","https://www.rrc.texas.gov/media/h2ofps4n/gud-10988-proposal-for-decision-11-18-2020.pdf")
pr("TX","EPCOR Gas Texas","EPCOR","Gas","GUD 10988","2020-12-08",1.0759,0.870984,10.4,9.45,59.0,59.0,"Settled","","Railroad Commission of Texas final order, GUD 10988, Dec 8, 2020",_rr+"60791/gud-no10988-final-order.pdf","order")
D[-1].update(filed="2020-06-29",req_ror=8.13,appr_ror=7.572,req_cod=4.87,appr_cod=4.87,fsrc=dict(req_rev=_p988,appr_rev=_p988,req_roe=_p988,req_eq=_p988,req_ror=_p988,req_cod=_p988))
pr("TX","Atmos Energy (Mid-Tex, cities that appealed)","Atmos Energy","Gas","GUD 10779","2019-05-21",None,2.026653,None,9.8,None,60.18,"Partly settled","Covers the cities that turned down the company's 2018 request, such as Austin, Belton and Longview. The company and the cities settled the revenue; the commission decided the capital structure. The rate base is for the whole Mid-Tex division.","Railroad Commission of Texas final order, GUD 10779, May 21, 2019",_rr+"51850/gud-10779-final-order-with-attachments.pdf","order")
D[-1].update(filed="2018-06-01",appr_rb=2572.769055,appr_ror=7.97,appr_cod=5.2)
_p640=("Railroad Commission of Texas proposal for decision, GUD 10640",_rr+"43026/gud-10640-pfd-with-attachments.pdf")
pr("TX","Atmos Energy (Mid-Tex, Dallas)","Atmos Energy","Gas","GUD 10640","2017-12-05",10.4,9.865187,None,None,None,58.51,"Fully litigated","Yearly rate review for customers in Dallas, appealed after the city turned it down. The review tariff fixes the ROE at 10.1%, so no new ROE was set.","Railroad Commission of Texas final order, GUD 10640, Dec 5, 2017",_rr+"43028/gud-10640-final-order.pdf","order")
D[-1].update(filed="2017-01-13",appr_ror=8.38,appr_cod=5.95,fsrc=dict(req_rev=_p640,filed=_p640))
pr("TX","Atmos Energy (Mid-Tex, Dallas)","Atmos Energy","Gas","GUD 10855","2019-12-17",8.75,8.5,None,None,None,None,"Settled","Yearly rate review for customers in Dallas, appealed after the city turned it down. No ROE is stated.","Railroad Commission of Texas final order, GUD 10855, Dec 17, 2019",_rr+"55550/10855-ord.pdf","order")
D[-1].update(filed="2019-01-15")
pr("TX","LDC (Montgomery, Texas)","LDC","Gas","GUD 10622","2017-09-19",0.219228,0.167668,None,9.5,None,50.0,"Settled","","Railroad Commission of Texas final order, GUD 10622, Sep 19, 2017",_rr+"41908/10622fo.pdf","order")
D[-1].update(filed="2017-04-13",appr_ror=7.965,appr_cod=6.43)
pr("TX","NatGas (Ozona, Texas)","NatGas","Gas","GUD 10498","2016-08-09",None,0.01,None,11.0,None,56.52,"Settled","","Railroad Commission of Texas final order, GUD 10498, Aug 9, 2016",_rr+"34911/10498-signed-order-and-settlement-agreement-08-09-16.pdf","order")
D[-1].update(filed="2016-02-12",appr_cod=6.0)
pr("TX","Onalaska Water & Gas Supply","Onalaska Water & Gas Supply","Gas","GUD 10617","2017-08-14",0.085382,0.06521,10.5,10.5,55.0,55.0,"Settled","The capital structure is an assumed one.","Railroad Commission of Texas final order, GUD 10617, Aug 14, 2017",_rr+"41911/10617finalorder.pdf","order")
D[-1].update(filed="2017-03-24",req_ror=8.48,appr_ror=8.48,req_cod=6.0,appr_cod=6.0)

LABELS = {"Formula rates and annual adjusters": ["GUD 10640", "GUD 10855"]}

# Batch 42 (round 38), Dec 24, 2026. Commission orders, releases and reports only.
_ok19=("Oklahoma Corporation Commission annual report, fiscal year 2019","https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2019-annual-report.pdf")
pr("OK","Oklahoma Gas and Electric","OGE Energy","Electric","PUD 201800140","2019-09-19",77.6,0.0,9.9,None,None,None,"Partly settled","Base rates and the fixed monthly charge stayed the same. The costs of scrubbers at the Sooner plant and of switching two Muskogee units to natural gas were accepted. Not every party signed the settlement.","Oklahoma Corporation Commission news release, Sep 19, 2019","https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/news/2019/09-19-19-oge-ratecase.pdf","release")
D[-1].update(fsrc=dict(docket=_ok19,req_roe=_ok19,note=_ok19))
pr("OK","Empire District Electric (Liberty, Oklahoma)","Algonquin Power & Utilities","Electric","PUD 201600468","2017-08-17",3.8,0.99217,None,None,None,None,"Not stated","The amount granted is a separate charge for environmental costs, not a general rate increase.","Oklahoma Corporation Commission annual report, fiscal year 2018","https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2018-annual-report.pdf","release")
D[-1].update(filed="2016-12-21")

_ks="https://www.kcc.ks.gov/images/PDFs/legislative-reports/"
pr("KS","Southern Pioneer Electric","Pioneer Electric Cooperative","Electric","21-SPEE-411-RTS","2021-07-29",1.495735,1.466997,None,None,None,None,"Not stated","Yearly formula review. The return is based on 1.60 times debt payments, not an ROE. Commission staff corrected small errors in the filing and the company agreed.","Kansas Corporation Commission report to the legislature, 2022",_ks+"2022%20Utilities%20and%20Common%20Carriers%20Report.pdf","release")
D[-1].update(filed="2021-05-03")
pr("KS","Southern Pioneer Electric","Pioneer Electric Cooperative","Electric","25-SPEE-395-RTS","2025-07-17",2.70183,2.621944,None,None,None,None,"Not stated","Yearly formula review. The return is based on 1.60 times debt payments, not an ROE. Commission staff took out costs such as sponsorships, meals and gifts.","Kansas Corporation Commission report to the legislature, 2026",_ks+"2026%20Utilities%20%20Common%20Carriers%20Report.pdf","release")
D[-1].update(filed="2025-05-01")

LABELS = {"Formula rates and annual adjusters": ["21-SPEE-411-RTS", "25-SPEE-395-RTS"], "Riders and surcharges": ["PUD 201600468"]}

# Batch 43 (round 39), Dec 24, 2026: New York orders 2016-2026 and Montana-Dakota Utilities 2016. LABELS at the end.
_dd="https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B"
def _n(u,h,sv,n,dt,rr,ar,r0,r1,e0,e1,out,note,issued,ref,**k):
    pr("NY",u,h,sv,n,dt,rr,ar,r0,r1,e0,e1,out,note,"New York PSC order, "+issued,_dd+ref+"%7D","order")
    D[-1].update(**k)
_NY="New York State Electric & Gas (NYSEG)"; _NYG="New York State Electric & Gas (NYSEG gas)"
_RG="Rochester Gas and Electric (RG&E)"; _RGG="Rochester Gas and Electric (RG&E gas)"; _AV="Avangrid (Iberdrola)"
_KN="Brooklyn Union Gas (KEDNY, National Grid)"; _KL="KeySpan Gas East (KEDLI, National Grid)"

# NYSEG and RG&E, Nov 2020 (three-year plan; the commission changed the parties' proposal)
_r="4E457600-A932-4843-9EBA-CEEE6CAA6457"
_n(_NY,_AV,"Electric","19-E-0378","2020-11-19",162.7,45.298,9.5,8.8,50.0,48.0,"Settled","Three-year plan: another $45.640M and $36.007M follow in years 2 and 3. The commission cut the later increases that the parties had agreed. The request is the company's updated one.","Nov 19, 2020",_r,filed="2019-05-20",req_ror=6.74,appr_ror=6.10,req_cod=3.99,appr_cod=3.63)
_n(_NYG,_AV,"Gas","19-G-0379","2020-11-19",4.087,-0.514,9.5,8.8,50.0,48.0,"Settled","Three-year plan: increases of $3.350M and $5.269M follow in years 2 and 3.","Nov 19, 2020",_r,filed="2019-05-20",req_ror=6.74,appr_ror=6.10,req_cod=3.99,appr_cod=3.63)
_n(_RG,_AV,"Electric","19-E-0380","2020-11-19",38.7,21.352,9.5,8.8,50.0,48.0,"Settled","Three-year plan: another $13.9M and $15.8M follow in years 2 and 3. The commission changed the yearly amounts that the parties had agreed.","Nov 19, 2020",_r,filed="2019-05-20",req_ror=7.24,appr_ror=6.62,req_cod=4.98,appr_cod=4.62,bill=1.20)
_n(_RGG,_AV,"Gas","19-G-0381","2020-11-19",-1.8,-1.127,9.5,8.8,50.0,48.0,"Settled","Three-year plan: increases of $0.859M and $3.866M follow in years 2 and 3.","Nov 19, 2020",_r,filed="2019-05-20",req_ror=7.24,appr_ror=6.62,req_cod=4.98,appr_cod=4.62,bill=-0.80)
# NYSEG and RG&E, Jun 2016
_r="9DD1BECA-915E-427E-A430-CC771B9EDE7C"; _q="Three-year plan: another $%sM and $%sM follow in years 2 and 3. The companies asked for an ROE of 9.84%% to 10.29%%."
_n(_NY,_AV,"Electric","15-E-0283","2016-06-15",123.8,29.6,None,9.0,50.0,48.0,"Settled",_q%("29.9","30.3"),"Jun 15, 2016",_r,filed="2015-05-20")
_n(_NYG,_AV,"Gas","15-G-0284","2016-06-15",36.9,13.1,None,9.0,50.0,48.0,"Settled",_q%("13.9","14.8"),"Jun 15, 2016",_r,filed="2015-05-20")
_n(_RG,_AV,"Electric","15-E-0285","2016-06-15",42.5,3.0,None,9.0,50.0,48.0,"Settled",_q%("21.6","25.9"),"Jun 15, 2016",_r,filed="2015-05-20")
_n(_RGG,_AV,"Gas","15-G-0286","2016-06-15",22.2,8.8,None,9.0,50.0,48.0,"Settled",_q%("7.7","9.5"),"Jun 15, 2016",_r,filed="2015-05-20")
# National Grid downstate gas, Dec 2016
_r="6E189404-3533-4B23-8292-687DC884CA88"; _q="Three-year plan: another $%sM and $%sM follow in years 2 and 3. Part of the first step moves site cleanup costs from a surcharge into base rates; net of that the company asked for $%sM."
_n(_KN,"National Grid","Gas","16-G-0059","2016-12-15",290.0,272.1,None,9.0,None,48.0,"Settled",_q%("41.0","48.9","245"),"Dec 16, 2016",_r,filed="2016-01-29")
_n(_KL,"National Grid","Gas","16-G-0058","2016-12-15",175.0,112.0,None,9.0,None,48.0,"Settled",_q%("19.6","27.0","142"),"Dec 16, 2016",_r,filed="2016-01-29")
_n("Corning Natural Gas","Corning Natural Gas Holding","Gas","16-G-0369","2017-06-15",5.92784,3.056553,10.2,9.0,50.03,48.0,"Settled","Three-year plan: another $650,706 and $633,594 follow in years 2 and 3.","Jun 15, 2017","48E0A275-0370-4381-92D6-FA4A86562119",filed="2016-06-17",req_ror=6.95,req_cod=3.71,appr_cod=3.25)
_n("Liberty Utilities (St. Lawrence Gas)","Algonquin Power & Utilities","Gas","21-G-0577","2023-06-22",3.447,2.579086,10.5,9.2,50.0,48.0,"Settled","Three-year plan: another $647,278 and $809,922 follow in years 2 and 3, spread more evenly on bills. The company later raised its request to $4.33M.","Jun 22, 2023","60EDE488-0000-CA1A-B4FC-A03884A319FE",filed="2021-11-24",req_ror=7.35,appr_ror=6.66,req_cod=4.33,appr_cod=4.33,bill=7.84,bill_note="typical heating home, year 1")
_n("Liberty Utilities (St. Lawrence Gas)","Enbridge","Gas","15-G-0382","2016-07-14",1.23,0.484987,10.5,9.0,50.0,48.0,"Settled","Three-year plan: another $434,847 and $307,322 follow in years 2 and 3. Bills did not change in year 1. Enbridge owned the company at the time.","Jul 15, 2016","F5F58DFE-3E7B-4D45-A3AF-BD90396D4347",filed="2015-06-29",appr_ror=5.48)

# Small investor-owned utilities
_n("Pennsylvania Electric (New York)","FirstEnergy","Electric","17-E-0685","2018-05-17",0.3,0.3,None,None,None,None,"Fully litigated","Serves the Waverly area; first base rate increase since 1988. No ROE was set: the increase works out to a return of 7.51% on 30% equity, below the 8.65% the commission's method gave.","May 18, 2018","80E67853-91F2-42DE-85D3-445932789A24",filed="2017-11-13",appr_rb=9.092,req_ror=5.43,appr_ror=6.24)
_n("Valley Energy","C&T Enterprises","Gas","18-G-0730","2019-08-08",0.3,0.186972,10.0,8.4,48.0,46.0,"Fully litigated","","Aug 14, 2019","658CFDA8-0CAC-4D9C-A454-F5B68AC68316",filed="2018-11-28",appr_rb=1.795627,req_ror=7.51,appr_ror=6.50,req_cod=5.2,appr_cod=4.94)
_n("Valley Energy","C&T Enterprises","Gas","23-G-0227","2023-10-12",0.3,0.213627,11.5,9.15,46.0,46.0,"Fully litigated","","Oct 13, 2023","40E3298B-0000-CE1C-8F2B-CEC955AE19BB",filed="2023-04-28",req_ror=7.61,appr_ror=6.54,req_cod=4.32,appr_cod=4.32)
_n("Fishers Island Electric","Fishers Island Utility Company","Electric","19-E-0525","2020-09-17",0.3,0.267281,None,8.65,None,45.0,"Fully litigated","Serves about 760 customers. The filing named no ROE.","Sep 18, 2020","AAFBCAFB-29BC-4755-A80C-27CEF860866F",filed="2019-08-01",appr_rb=2.081162,appr_ror=6.49,bill=29.13,bill_note="1,000 kWh a month, year-round home: $211.70 to $240.83")
_n("Fishers Island Electric","Fishers Island Utility Company","Electric","24-E-0262","2025-03-20",0.3,0.296691,None,9.3,None,43.0,"Fully litigated","The filing named no ROE.","Mar 21, 2025","60CEB995-0000-C41E-A7C0-E7A67298A7DF",filed="2024-05-01",appr_rb=2.172254,appr_ror=7.26,appr_cod=5.73)

# Publicly owned
_S="Publicly owned: the order allows %s%% on its surplus, not an ROE."
def _p(u,n,dt,rr,ar,note,issued,ref,sv="Electric",**k): _n(u,u,sv,n,dt,rr,ar,None,None,None,None,"Fully litigated",note,issued,ref,**k)
_F="Village of Fairport Electric"; _B="Boonville Municipal Commission"
_p(_F,"16-E-0005","2016-06-22",0.46444,0.302598,_S%"3.05","Jun 23, 2016","2CED128C-F0DB-43A5-9F4D-FA44E93E0CC2",filed="2016-01-05",appr_rb=27.273853,appr_ror=3.05,appr_cod=3.25)
_p(_F,"17-E-0009","2017-07-13",1.52648,1.31167,_S%"3.45","Jul 13, 2017","61B0D9B4-9AF3-4CB7-8EF3-FA82F6CABB13",filed="2017-01-06",appr_rb=27.258117,appr_ror=2.95,appr_cod=1.90)
_p(_B,"16-E-0565","2017-02-16",0.161477,0.161477,_S%"2.25"+" The order found that the utility could have asked for more.","Feb 21, 2017","5BE84EAF-7CDD-4FA3-B51A-DDC1F3FC1493",filed="2016-10-07",appr_rb=4.02183,appr_ror=2.12)
_p(_B,"19-E-0177","2019-11-14",0.291141,0.363447,"The utility raised its request to $363,447 in August 2019 and got all of it. "+_S%"1.50","Nov 15, 2019","07C335F2-98B3-49AE-A656-6CBDC75F5FD0",filed="2019-03-08",appr_rb=3.62567,appr_ror=1.84)
_p("Village of Arcade Electric","17-E-0092","2017-09-14",0.395756,0.268327,_S%"3.60","Sep 18, 2017","011DB332-30E7-40BC-AF11-5040D6227A95",filed="2017-02-09",appr_rb=9.472313,appr_ror=3.65,appr_cod=3.75)
_p("Village of Akron Electric","17-E-0231","2017-10-19",0.319412,0.289005,_S%"3.92","Oct 23, 2017","8C137237-BEBA-4018-ABEA-3C584B1CAFBD",filed="2017-04-20",appr_rb=3.982533,appr_ror=3.82,appr_cod=3.58)
_p("Bath Electric, Gas & Water Systems","17-E-0429","2018-04-19",0.625974,0.613904,_S%"3.81","Apr 23, 2018","76ED35C3-2A2E-4F0F-AB3C-7BB05EF7FA91",filed="2017-07-19",req_ror=3.75,appr_cod=2.98,bill=7.66,bill_note="1,176 kWh a month in winter: $60.62 to $68.28")
_p("Bath Electric, Gas & Water Systems (gas)","17-G-0423","2018-04-19",0.304629,0.142197,_S%"3.81","Apr 23, 2018","2F05829A-BE06-42F1-8D6D-171EE407FBB3",sv="Gas",filed="2017-07-14",appr_cod=2.98)
D[-1]["holding"]="Bath Electric, Gas & Water Systems"
_p("Mohawk Municipal Commission","17-E-0802","2018-12-13",0.136634,0.122568,"First increase since the state began regulating the utility in 1998; three earlier filings were withdrawn. "+_S%"4.10","Dec 17, 2018","869213C0-7CDC-4E49-A4FB-70F79313DF06",filed="2017-12-21",appr_rb=0.703712,req_ror=3.83,appr_ror=4.10)
_p("Hamilton Municipal Utilities Commission","18-E-0722","2019-09-19",0.213484,0.128826,_S%"3.39","Sep 20, 2019","E5EEB10D-767E-46CB-BBBE-C6D13CCDBD2C",filed="2018-11-20",appr_rb=4.487729,req_ror=3.91,appr_ror=3.66,appr_cod=4.50)
_p("Penn Yan Municipal Utilities Board","18-E-0782","2019-05-16",0.331333,0.310022,_S%"3.53","May 20, 2019","EDCFA5EE-612C-42C5-8D82-34FC3C2865ED",filed="2018-12-20",appr_rb=4.642064,req_ror=4.11,appr_ror=3.51,appr_cod=3.71)
_p("Village of Silver Springs Electric","19-E-0266","2019-09-19",0.057746,0.047266,"Serves about 450 customers. "+_S%"3.53","Sep 20, 2019","58721D1B-5B2D-4CCA-BD19-669166543161",filed="2019-04-08",appr_rb=0.865424,req_ror=4.11,appr_ror=2.94)
_p("Village of Freeport Electric","19-E-0538","2020-06-11",1.259574,0.0,"Publicly owned. The commission found that no increase was needed and refused a rehearing in Nov 2020.","Jun 15, 2020","70A2C3B9-1F90-497E-9FC7-38FA4BC03FCB",filed="2019-08-07",appr_rb=56.225874,req_ror=3.17,appr_ror=3.53)
_p("Village of Freeport Electric","25-E-0724","2026-08-13",7.13126,5.912248,_S%"4.27"+" The village lowered its request to $6,954,813 in April 2026.","Aug 14, 2026","703701A0-0000-CB18-8E93-7AC551B5EA0C",filed="2025-11-25",appr_rb=47.679133,req_ror=5.205,appr_ror=3.72,bill=18.62,bill_note="750 kWh a month in summer: $106.12 to $124.74")
_p("Village of Angelica Electric","21-E-0429","2022-01-20",0.200227,0.200227,"First increase since the state began regulating the utility in 1998. "+_S%"2.59","Jan 20, 2022","D858127F-FD0D-4A29-9B44-7BD422619106",filed="2021-07-27",appr_rb=0.431295,req_ror=2.61,appr_ror=2.15,appr_cod=2.09)
_p("Salamanca Board of Public Utilities","21-E-0453","2022-05-12",0.255167,0.265692,"First increase since 2004. "+_S%"2.73","May 17, 2022","4F0FB1E6-88DB-4282-B3D6-3331562F9323",filed="2021-08-17",appr_rb=7.494604,req_ror=2.01,appr_ror=2.33,appr_cod=1.83)
_p("Village of Philadelphia Electric (New York)","22-E-0501","2023-05-18",0.123554,0.112155,_S%"4.5"+" The village later raised its request to $128,159. A second step follows when a new bucket truck is in service.","May 19, 2023","A0893588-0000-C214-A34C-0AE0DC62F637",filed="2022-08-29",req_ror=4.08,appr_ror=4.5)
D[-1]["holding"]="Village of Philadelphia Electric"
_p("Village of Richmondville Electric","26-E-0302","2026-09-17",0.207901,0.221241,_S%"4.84"+" The village raised its request to $267,301 in August 2026.","Sep 18, 2026","3085B5A0-0000-C41D-B257-C4FD703F875E",filed="2026-04-30",appr_rb=1.056553,req_ror=4.0,appr_ror=4.9,appr_cod=5.8)

pr("MT","Montana-Dakota Utilities (Montana)","MDU Resources","Electric","n/s (MDU Montana 2015 case)","2016-03-25",None,7.4,None,None,None,None,"Settled","The company asked for 21.1% and got 13.3% in two steps: $3M on Apr 1, 2016 and $4.4M on Apr 1, 2017. The settlement set no ROE; the commission called 9.0% to 9.5% acceptable.","Montana PSC news release, Mar 25, 2016","https://www.psc.mt.gov/News/Old-News/Archive/Montana-Public-Service-Commission-approves-settlement-between-Montana-Dakota-Utilities-consumer-advocates","release")
D[-1].update(filed="2015-06")

LABELS = {"Multi-year rate plan": ["19-E-0378","19-G-0379","19-E-0380","19-G-0381","15-E-0283","15-G-0284","15-E-0285","15-G-0286","16-G-0059","16-G-0058","16-G-0369","21-G-0577","15-G-0382"],
 "Settlement changed by commission": ["19-E-0378","19-E-0380"]}

# Batch 44 (round 40), Dec 24, 2026: Missouri 2016-2017 and Mississippi yearly plans. LABELS at the end.
_ef="https://efis.psc.mo.gov/Document/Display/"
_m16=("Missouri PSC annual report, 2016","https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports%20-%20By%20Decade/Annual%20Reports%202010-2019/2016%20PSC%20Annual%20Report.pdf")
pr("MO","Empire District Electric (Liberty, Missouri)","Algonquin Power & Utilities","Electric","ER-2016-0023","2016-08-10",33.4,20.39,None,None,None,None,"Settled","The increase is based on an ROE range of 9.5% to 9.9%, not one figure. Empire was still independent at the time.","Missouri PSC order, Aug 10, 2016",_ef+"353205","order")
D[-1].update(filed="2015-10-16",fsrc=dict(req_rev=_m16))
pr("MO","Evergy Missouri West (formerly KCP&L Greater Missouri Operations)","Evergy","Electric","ER-2016-0156","2016-09-28",59.3,3.0,9.9,None,None,None,"Settled","The increase is based on an ROE range of 9.5% to 9.75%, not one figure.","Missouri PSC order, Sep 28, 2016",_ef+"118512","order")
D[-1].update(filed="2016-02-23")
pr("MO","Ameren Missouri","Ameren","Electric","ER-2016-0179","2017-03-08",206.4,92.0,None,None,None,None,"Settled","The settlement names no ROE. The commission found that an implied 9.2% to 9.7% is reasonable.","Missouri PSC order, Mar 8, 2017",_ef+"118534","order")
D[-1].update(filed="2016-07-01",fsrc=dict(filed=_m16))
_sc=("Commission staff accounting schedules, filed May 5, 2017",_ef+"13296"); _jm=("Joint filing by commission staff and the company, May 5, 2017",_ef+"148284")
pr("MO","Evergy Missouri Metro (formerly Kansas City Power & Light)","Evergy","Electric","ER-2016-0285","2017-05-03",90.1,32.531186,9.9,9.5,49.72,49.2,"Partly settled","The company lowered its request to $65.15M during the case. The order gives no total; the increase shown is the figure that the commission staff and the company worked out from it.","Missouri PSC Report and Order, May 3, 2017","https://psc.mo.gov/CMSInternetData/ON/Orders/2017/050317285.pdf","order")
D[-1].update(filed="2016-07-01",req_cod=5.51,appr_cod=5.42,appr_ror=7.43,appr_rb=2525.954938,fsrc=dict(appr_rev=_jm,appr_ror=_sc,appr_rb=_sc))

_f20=("Mississippi Public Utilities Staff annual report, fiscal year 2020","https://www.psc.ms.gov/sites/default/files/MPUS%20Annual%20Report%20Updated%20Edition%20December%202019.pdf")
pr("MS","Entergy Mississippi","Entergy","Electric","2018-UN-205 (2020 plan)","2020-06-09",24.57646,23.827342,None,None,None,None,"Settled","Yearly formula plan. The target is a 6.82% return on rate base, not an ROE.",_f20[0],_f20[1],"release")
D[-1].update(filed="2020-03-02",appr_ror=6.82)
pr("MS","Atmos Energy (Mississippi)","Atmos Energy","Gas","2005-UN-503 (2019 review)","2019-10-24",11.447573,6.886198,None,None,None,None,"Settled","Yearly rate plan review. The plan's benchmark return for the year is 10.60%.",_f20[0],_f20[1],"release")
D[-1].update(filed="2019-07-01",bill=1.75,bill_note="5 Mcf a month")
pr("MS","CenterPoint Energy (Mississippi gas)","CenterPoint Energy","Gas","2012-UN-139 (2019 review)","2019-11-07",2.04747,1.588884,None,None,None,None,"Settled","Yearly rate plan review. The plan allows a 9.264% return, with no change inside one point either way.",_f20[0],_f20[1],"release")
D[-1].update(filed="2019-05-01",bill=0.80)
pr("MS","Spire Mississippi","Spire Inc.","Gas","2015-UN-109 (2019 review)","2019-12-11",0.362638,0.267479,9.73,None,None,None,"Settled","Yearly rate plan review. Rates change only when the earned ROE is more than one point from the target.",_f20[0],_f20[1],"release")
D[-1].update(filed="2019-08-30",bill=0.58,bill_note="37 therms a month")
_ag=("Mississippi PSC meeting agenda, Jun 13, 2024","https://psc.ms.gov/sites/default/files/2024-06/6-13-24-Agenda.pdf"); _ek=("Entergy 2024 annual report (10-K), regulatory note","https://www.sec.gov/Archives/edgar/data/7323/000006598425000012/R11.htm")
pr("MS","Entergy Mississippi","Entergy","Electric","2023-UN-142 (2024 plan)","2024-06-13",63.4,64.6,None,None,None,None,"Settled","Yearly formula plan. About half had been in rates since April 2024. The target is a 7.10% return on rate base, not an ROE.","Mississippi Public Utilities Staff annual report, 2024","https://psc.ms.gov/sites/default/files/2024-MPUS-Annual-Report.pdf","release")
D[-1].update(filed="2024-03",appr_ror=7.10,fsrc=dict(date=_ag,req_rev=_ek,filed=_ek,appr_ror=_ek,note=_ek))

LABELS = {"Formula rates and annual adjusters": ["2018-UN-205 (2020 plan)","2005-UN-503 (2019 review)","2012-UN-139 (2019 review)","2015-UN-109 (2019 review)","2023-UN-142 (2024 plan)"]}

# Batch 45 (round 41), Dec 24, 2026: Arkansas, Tennessee and Louisiana, all from commission reports, orders and bulletins. LABELS at the end.
_aq="https://apsc.arkansas.gov/wp-content/uploads/"
pr("AR","Southwestern Electric Power (SWEPCO)","American Electric Power","Electric","19-008-U","2019-12-20",None,23.9,10.5,9.45,None,None,"Settled","The commission approved the settlement with some changes. The increase shown is net; the total yearly revenue approved is $182.8M, against $228.0M asked. Arkansas returns include some zero-cost items.","Arkansas PSC quarterly report, Dec 2019",_aq+"QR_12-31-19.pdf","release")
D[-1].update(filed="2019-02-28",req_ror=5.21,appr_ror=4.93)
pr("AR","Southwestern Electric Power (SWEPCO)","American Electric Power","Electric","23-012-FR","2023-09-12",24.4,15.284088,None,None,None,None,"Settled","Yearly formula review. The yearly 4% limit capped the request at $15.3M.","Arkansas PSC quarterly report, Sep 2023",_aq+"QR_9-30-23-1.pdf","release")
D[-1].update(filed="2023-04-14")
pr("AR","Ashley-Chicot Electric Cooperative","Member-owned cooperative","Electric","20-001-U","2021-09-27",None,None,None,None,None,None,"Settled","The source gives total yearly revenue, not the change: $10,603,309 asked and $10,119,875 approved, against $10,141,505 at the old rates.","Arkansas PSC quarterly report, Sep 2021",_aq+"QR_09-30-21.pdf","release")
D[-1].update(filed="2020-11-30")
_tn="https://tpucdockets.tn.gov/archive/filings/"
pr("TN","Atmos Energy (Tennessee)","Atmos Energy","Gas","16-00013","2016-06-13",4.887864,4.887864,None,None,None,None,"Not stated","Yearly rate review, approved as filed. Commission vote May 9, 2016. The ROE was carried over from an earlier case.","Tennessee Regulatory Authority order, Jun 13, 2016",_tn+"2016/1600013s.pdf","order")
D[-1].update(filed="2016-02-01")
pr("TN","Atmos Energy (Tennessee)","Atmos Energy","Gas","17-00012","2017-08-03",2.199886,2.127842,None,None,None,None,"Not stated","Yearly rate review. Commission vote May 23, 2017. The review uses the existing 9.80% ROE.","Tennessee PUC order, Aug 3, 2017",_tn+"2017/1700012o.pdf","order")
D[-1].update(filed="2017-01-31")
_lb="https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
_b10=("Louisiana PSC bulletin #1210, Jan 10, 2020",_lb+"mSccFngsaxE%3D"); _b03=("Louisiana PSC bulletin #1203, Oct 4, 2019",_lb+"cHOiNAkOdos%3D")
pr("LA","CenterPoint Energy Arkla (Louisiana)","CenterPoint Energy","Gas","U-35383","2019-12-27",None,2.341097,None,None,None,None,"Not stated","Yearly rate stabilization review. Commission vote December 18, 2019.",_b10[0],_b10[1],"release")
pr("LA","CenterPoint Energy Entex (Louisiana)","CenterPoint Energy","Gas","U-35381","2019-12-27",None,0.291367,None,None,None,None,"Not stated","Yearly rate stabilization review. Commission vote December 18, 2019.",_b10[0],_b10[1],"release")
pr("LA","Jefferson Davis Electric Cooperative","Member-owned cooperative","Electric","U-35183","2019-09-24",None,-0.556191,None,None,None,None,"Not stated","Yearly formula review; rates fell. The target is a debt coverage ratio of 1.45, not an ROE. Commission vote September 11, 2019.",_b03[0],_b03[1],"release")
pr("LA","Concordia Electric Cooperative","Member-owned cooperative","Electric","U-35194","2019-09-25",None,-0.415532,None,None,None,None,"Not stated","Yearly formula review; rates fell. The target is an interest coverage ratio (TIER) of 1.50, not an ROE. Commission vote September 11, 2019.",_b03[0],_b03[1],"release")
pr("LA","CenterPoint Energy Arkla (Louisiana)","CenterPoint Energy","Gas","U-37385","2025-04-25",None,6.488614,None,None,None,None,"Not stated","Yearly rate stabilization review. The order gives the increase as approximate. Commission vote March 26, 2025.","Louisiana PSC bulletin #1349, May 9, 2025",_lb+"2un1oAOjOhE%3D","release")

LABELS = {"Formula rates and annual adjusters": ["23-012-FR","16-00013","17-00012","U-35383","U-37385","U-35381","U-35183","U-35194"], "Settlement changed by commission": ["19-008-U"]}

# Batch 46 (round 42), Dec 24, 2026: Florida, Oregon, and Louisiana PSC meeting transcripts. LABELS at the end.
_fl="https://www.floridapsc.com/library/Orders/"
pr("FL","Duke Energy Florida","Duke Energy","Electric","20220143-EI","2022-10-21",24.428,24.428,None,10.1,None,None,"Settled","The 2021 settlement lets the ROE rise by 0.25 points if Treasury bond yields rise enough. The commission approved that step, from 9.85% to 10.1%, and the revenue that goes with it.","Florida PSC order PSC-2022-0357-FOF-EI, Oct 21, 2022",_fl+"2022/09810-2022.pdf","order")
D[-1].update(filed="2022-08-12")
pr("FL","Tampa Electric","Emera","Electric","20220122-EI","2022-09-12",10.0,10.0,None,10.2,None,None,"Settled","The 2021 settlement lets the ROE rise by 0.25 points if Treasury bond yields rise enough. The commission approved that step, from 9.95% to 10.2%, and the revenue that goes with it.","Florida PSC order PSC-2022-0322-FOF-EI, Sep 12, 2022",_fl+"2022/06215-2022.pdf","order")
D[-1].update(filed="2022-07-01")
pr("FL","Florida Power & Light","NextEra Energy","Electric","20210015-EI (2022 ROE change)","2022-10-21",None,None,None,10.8,None,None,"Settled","The 2021 settlement lets the ROE rise by 0.2 points, to 10.8%, if Treasury bond yields rise enough. Base rates do not change.","Florida PSC order PSC-2022-0358-FOF-EI, Oct 21, 2022",_fl+"2022/09813-2022.pdf","order")
D[-1].update(filed="2022-08-23")
pr("FL","Florida Public Utilities (electric)","Chesapeake Utilities","Electric","20170150-EI","2017-12-26",1.823869,1.55805,None,None,None,None,"Settled","Pays for $15.2M of grid reliability and modernization projects. The ROE range of 9.25% to 11.25% was set earlier and did not change.","Florida PSC order PSC-2017-0488-PAA-EI, Dec 26, 2017",_fl+"2017/10865-2017.pdf","order")
D[-1].update(filed="2017-07-03",bill=2.69,bill_note="1,000 kWh, base rate part")
pr("FL","Florida Public Utilities (electric)","Chesapeake Utilities","Electric","20190156-EI","2020-10-08",None,None,None,None,None,None,"Settled","Hurricane Michael and Dorian costs. Base rates rise by $2.2M a year for new plant, plus an amount to recover $6.8M of storm costs over 10 years. Another $45.8M is recovered through a five-year surcharge.","Florida PSC order PSC-2020-0347-AS-EI, Oct 8, 2020",_fl+"2020/11003-2020.pdf","order")
D[-1].update(filed="2019-08-07")
_or="https://apps.puc.state.or.us/orders/"
pr("OR","Cascade Natural Gas (Oregon)","MDU Resources","Gas","UG 305","2016-12-12",1.906285,0.7,None,9.4,None,49.0,"Settled","The company lowered its request to $0.99M during the case.","Oregon PUC Order 16-477, Dec 12, 2016",_or+"2016ords/16-477.pdf","order")
D[-1].update(filed="2016-04-29",appr_ror=7.284,appr_cod=5.25,req_cod=5.295)
pr("OR","Cascade Natural Gas (Oregon)","MDU Resources","Gas","UG 347","2019-03-14",2.310808,1.67771,9.4,9.4,50.0,50.0,"Settled","Tax savings returned to customers lower the overall effect from 2.56% to about 1.80%.","Oregon PUC Order 19-088, Mar 14, 2019",_or+"2019ords/19-088.pdf","order")
D[-1].update(filed="2018-05-31",bill=1.34,req_rb=111.129,appr_rb=109.295,req_ror=7.325,appr_ror=7.27,req_cod=5.25,appr_cod=5.14)
_lt="https://lpsc.louisiana.gov/docs/transcripts/"; _lb="https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
def _t(d,u): return ("Louisiana PSC meeting transcript, "+d,_lt+u)
_co="Member-owned cooperative"; _vd=" The date is the commission vote."
_m23=_t("Mar 15, 2023","March%202023%20B&E%20Transcript.pdf"); _j23=_t("Jun 7, 2023","June%202023%20B&E%20Transcript.pdf"); _a24=_t("Apr 19, 2024","April-19-2024-BE.pdf"); _u25=_t("Jun 18, 2025","June-18-2025-BE.pdf"); _m25=_t("Mar 26, 2025","March%2026%202025%20BE.pdf"); _d25=_t("Dec 17, 2025","December-17-2025-BE.pdf")
_b54=("Louisiana PSC bulletin #1354, Jul 18, 2025",_lb+"m38TKqLMUsw%3D"); _b49=("Louisiana PSC bulletin #1349, May 9, 2025",_lb+"2un1oAOjOhE%3D"); _b67=("Louisiana PSC bulletin #1367, Jan 16, 2026",_lb+"BEpbMRfWiVM%3D")
def _la(u,h,sv,dk,dt,rq,ap,out,note,s,**k):
    pr("LA",u,h,sv,dk,dt,rq,ap,None,k.pop("roe",None),None,None,out,note,s[0],s[1],k.pop("t","release")); D[-1].update(**k)
_la("CenterPoint Energy Entex (Louisiana)","CenterPoint Energy","Gas","U-36542","2023-03-15",None,3.829197,"Settled","Yearly rate stabilization review; the company had earned 4.27%. The amount is net of tax savings."+_vd,_m23,filed="2022-09-30",bill=2.34)
_la("CenterPoint Energy Arkla (Louisiana)","CenterPoint Energy","Gas","U-36541","2023-03-15",None,1.196555,"Settled","Yearly rate stabilization review; the company had earned 7.47%. The amount is net of tax savings."+_vd,_m23,filed="2022-09-30",bill=0.94)
_la("CenterPoint Energy Entex (Louisiana)","CenterPoint Energy","Gas","U-36997","2024-04-19",4.4,4.1,"Settled","Yearly rate stabilization review; the company had earned 5.47%. The 9.95% midpoint ROE did not change. Amounts are approximate."+_vd,_a24)
_la("CenterPoint Energy Arkla (Louisiana)","CenterPoint Energy","Gas","U-36998","2024-04-19",7.0,6.7,"Settled","Yearly rate stabilization review; the company had earned 3.67%. The 9.95% midpoint ROE did not change. Amounts are approximate."+_vd,_a24)
_la("Atmos Energy (Louisiana)","Atmos Energy","Gas","U-36658","2024-04-19",None,None,"Settled","Renews the rate stabilization clause with a 9.8% ROE and an equity share of no more than 58%. Passed 4 to 1. No revenue change is set here."+_vd,_a24,roe=9.8,filed="2023-01-31")
_la("Entergy Louisiana (gas)","Entergy","Gas","U-36265","2023-06-07",None,4.432271,"Settled","Yearly rate stabilization review for 2021; the company had earned 2.57%. The 9.8% target ROE did not change."+_vd,_j23,filed="2022-01-31")
_la("Entergy Louisiana (gas)","Entergy","Gas","U-36682","2025-07-16",None,6.0,"Settled","Yearly rate stabilization review for 2022; the company had earned 1.04%. The 9.8% target ROE did not change. The amount is approximate. Commission vote June 18, 2025.",_u25,filed="2023-02-24",fsrc=dict(date=_b54))
_la("Entergy Louisiana (gas)","Entergy","Gas","U-37112","2025-07-16",None,-0.34,"Settled","Yearly rate stabilization review for 2023; the company had earned 10.68%, above its range. The amount is approximate. Commission vote June 18, 2025.",_u25,filed="2024-02-01",fsrc=dict(date=_b54))
_la("Entergy Louisiana (gas)","Entergy","Gas","U-37496","2025-07-16",None,-2.8,"Settled","Yearly rate stabilization review for 2024; the company had earned 12.04%, above its range. The amount is approximate. Commission vote June 18, 2025.",_u25,filed="2025-01-29",fsrc=dict(date=_b54))
_la("South Coast Gas","","Gas","U-36579","2023-06-07",-0.32662,-0.578226,"Settled","Yearly review under the rate stabilization plan; the company had earned 20.07%, so rates fell."+_vd,_j23,filed="2022-11-02")
_la("Pierre Part Natural Gas","","Gas","U-36580","2023-06-07",-0.072708,-0.084365,"Settled","Yearly review under the rate stabilization plan; the company had earned 21.73%, so rates fell."+_vd,_j23,filed="2022-11-02")
_dm="Dixie Electric Membership Corporation (DEMCO)"
_la(_dm,_co,"Electric","U-36368","2023-01-18",12.659095,12.063373,"Settled","Yearly formula review for 2021. Collected from February to December 2023. The target is an interest coverage ratio, not an ROE."+_vd,_t("Jan 18, 2023","January%202023%20B&E%20Transcript.pdf"),filed="2022-05-16")
_la(_dm,_co,"Electric","U-36807","2024-04-19",12.68,12.389302,"Settled","Yearly formula review for 2022. Collected from May to December 2024. The target is an interest coverage ratio (TIER) of 1.45, not an ROE."+_vd,_a24,filed="2023-05-15")
_la(_dm,_co,"Electric","U-37392","2025-10-13",None,None,"Settled","Sets a new three-year formula plan with an interest coverage target of 1.50, not an ROE. The company said that total revenue stays the same and home rates are restructured. Commission vote September 17, 2025.",("Louisiana PSC order U-37392, Oct 13, 2025",_lb+"F1ZaiLKPxFY%3D"),filed="2024-09-24",t="order",fsrc=dict(note=_t("Sep 17, 2025","September-17-2025-BE.pdf")))
_la("Claiborne Electric Cooperative",_co,"Electric","U-37154","2024-09-17",3.4,3.319265,"Settled","Yearly formula review for 2023. The target is a debt coverage ratio of 1.85, not an ROE. The amount asked is approximate."+_vd,_t("Sep 17, 2024","September-17-2024-BE.pdf"),filed="2024-04-01")
_la("Claiborne Electric Cooperative",_co,"Electric","U-37531","2025-07-16",1.38,1.14,"Settled","Yearly formula review for 2024. The target is a debt coverage ratio of 1.75 to 1.95, not an ROE. Amounts are approximate. Commission vote June 18, 2025.",_u25,filed="2025-02-28",fsrc=dict(date=_b54))
_la("South Louisiana Electric Cooperative Association (SLECA)",_co,"Electric","U-36339","2023-04-26",None,6.42198,"Settled","Also sets up a three-year formula plan and continues a storm charge. The target is an interest coverage ratio (TIER) of 1.35, not an ROE."+_vd,_t("Apr 26, 2023","April%202023%20B&E%20Transcript.pdf"),filed="2022-04-20")
_la("Panola-Harrison Electric Cooperative",_co,"Electric","U-37208","2025-04-25",None,4.2,"Settled","The monthly home customer charge falls from $15 to $12.50. The amount is approximate. Commission vote March 26, 2025.",_m25,filed="2024-05-15",fsrc=dict(date=_b49))
_la("Pointe Coupee Electric Membership Corporation",_co,"Electric","U-37341","2025-03-26",None,3.6,"Settled","Also restarts the yearly formula plan and adds a charge of $1.1M over three years for an emergency reserve. The target is a debt coverage ratio, not an ROE. The amount is approximate."+_vd,_m25,filed="2024-07-30")
_la("Beauregard Electric Cooperative",_co,"Electric","U-37483","2026-01-08",None,7.75,"Settled","Restarts the yearly formula plan for three years. The target is a debt coverage ratio of 1.80, not an ROE. The amount is approximate. Commission vote December 17, 2025.",_d25,filed="2025-01-14",fsrc=dict(date=_b67))
_la("Concordia Electric Cooperative",_co,"Electric","U-35996","2021-10-21",None,0.517538,"Settled","Yearly formula review for 2020. Commission vote September 22, 2021.",("Louisiana PSC order U-35996, Oct 21, 2021",_lb+"HXXwawBS7ek%3D"),t="order")

LABELS = {"Cost of capital only": ["20210015-EI (2022 ROE change)"], "Storm and wildfire costs": ["20190156-EI","U-36339"], "Formula rates and annual adjusters": ["U-36542","U-36541","U-36997","U-36998","U-36658","U-36265","U-36682","U-37112","U-37496","U-36579","U-36580","U-36368","U-36807","U-37392","U-37154","U-37531","U-36339","U-37341","U-37483","U-35996"]}

# Batch 47 (round 43).
_f19=("Louisiana PSC meeting transcript, Feb 19, 2025","https://lpsc.louisiana.gov/docs/transcripts/February-19-2025-BE.pdf")
pr("LA","South Coast Gas","","Gas","U-37423","2025-02-19",1.5,1.5,None,None,None,None,"Settled","Yearly review under the rate stabilization plan; the company had a loss for the year. The 10% midpoint ROE did not change. Amounts are approximate. The date is the commission vote.",_f19[0],_f19[1],"release")
D[-1].update(filed="2024-11-01")
pr("LA","Pierre Part Natural Gas","","Gas","U-37424","2025-02-19",0.168,0.168,None,None,None,None,"Settled","Yearly review under the rate stabilization plan; the company had a loss for the year. The 10% midpoint ROE did not change. Amounts are approximate. The date is the commission vote.",_f19[0],_f19[1],"release")
D[-1].update(filed="2024-11-01")

_al16=("Alabama PSC 2016 annual report","https://psc.alabama.gov/wp-content/uploads/2021/12/PSC_Annual_Report_2016.pdf")
pr("AL","Spire Alabama","Spire Inc.","Gas","n/s (Alagasco July 2016 RSE review)","2016-07-01",None,-5.840168,None,None,None,None,"Not stated","The company was named Alagasco then. A check during the year under the rate stabilization plan; such checks can only cut rates or leave them unchanged. The 10.8% target ROE did not change. The date is the day new rates began.",_al16[0],_al16[1],"release")
pr("AL","Spire Alabama","Spire Inc.","Gas","n/s (Alagasco October 2016 RSE review)","2016-10-01",None,-4.844516,None,None,None,None,"Not stated","The company was named Alagasco then. A check during the year under the rate stabilization plan; such checks can only cut rates or leave them unchanged. The 10.8% target ROE did not change. The date is the day new rates began.",_al16[0],_al16[1],"release")
pr("AL","Spire Gulf","Spire Inc.","Gas","n/s (Mobile Gas October 2016 RSE review)","2016-10-01",None,-1.32354,None,None,None,None,"Not stated","The company was named Mobile Gas then. A check during the year under the rate stabilization plan; such checks can only cut rates or leave them unchanged. The 10.8% target ROE did not change. The date is the day new rates began.",_al16[0],_al16[1],"release")
pr("AL","Spire Alabama","Spire Inc.","Gas","n/s (Spire Alabama 2018 RSE extension)","2018-10-25",None,None,None,10.4,None,None,"Not stated","Extends the rate stabilization plan through 2022 with an ROE range of 10.15%% to 10.65%% and an equity cap of 55.5%%. Later commission reports show a target of 10.5%%, not 10.4%%. No revenue change is set here.".replace("%%","%"),"Alabama PSC 2018 annual report","https://psc.alabama.gov/wp-content/uploads/2021/12/2018-PSC-Annual-Report.pdf","release")
pr("AL","Spire Gulf","Spire Inc.","Gas","n/s (Spire Gulf 2021 RSE extension)","2021-09-30",None,None,None,9.95,None,None,"Not stated","Extends the rate stabilization plan from October 1, 2021, with an ROE range of 9.70% to 10.30% and an equity cap of 55.5%. The old target was 10.7%. No revenue change is set here.","Alabama PSC 2021 annual report","https://psc.alabama.gov/wp-content/uploads/2022/01/2021-PSC-Annual-Report.pdf","release")
pr("DE","Delmarva Power & Light (Delaware)","Exelon","Electric","16-0649","2017-05-23",62.76628,31.5,10.6,9.7,49.44,None,"Settled","Settlement with the commission staff, the Public Advocate and large customers. The company lowered its request to $60.2M during the case.","Delaware PSC order 9048, May 23, 2017","https://depsc.delaware.gov/wp-content/uploads/sites/54/2017/05/Binder1.pdf","order")
D[-1].update(filed="2016-05-17",req_ror=7.19,req_cod=3.85)

LABELS = {"Formula rates and annual adjusters": ["U-37423","U-37424","n/s (Alagasco July 2016 RSE review)","n/s (Alagasco October 2016 RSE review)","n/s (Mobile Gas October 2016 RSE review)","n/s (Spire Alabama 2018 RSE extension)","n/s (Spire Gulf 2021 RSE extension)"]}

# Batch 48 (round 44): Texas transmission cases, all from Texas PUC orders.
def _tx(u,h,dk,it,dt,filed,ap,out,note,**k):
    pr("TX",u,h,"Electric","PUCT "+dk,dt,k.pop("rq",None),ap,None,k.pop("roe",None),None,k.pop("eq",None),out,note,"Texas PUC order, Docket "+dk,"https://interchange.puc.texas.gov/search/documents/?controlNumber=%s&itemNumber=%s"%(dk,it),"order")
    D[-1].update(filed=filed,**k)
_co="Member-owned cooperative"
_tx("Electric Transmission Texas","AEP / Berkshire Hathaway Energy","51583","9","2021-01-14","2020-12-09",-8.3,"Settled","Transmission rates only. The agreement sets a yearly revenue requirement of $311M and lets the company put off its first full rate case. The cut is measured against actual revenue for the 12 months to September 2020.")
_tx("Electric Transmission Texas","AEP / Berkshire Hathaway Energy","54502","13","2023-02-16","2022-12-29",-14.0,"Settled","Transmission rates only. The agreement sets a yearly revenue requirement of $322.7M and moves the deadline for a full rate case. The ROE, debt cost and equity share are the values set for updates between rate cases.",roe=9.6,eq=40.0,appr_cod=4.25)
_tx("Cross Texas Transmission","LS Power","51534","15","2021-01-14","2020-11-19",-8.85,"Settled","Transmission rates only. The agreement sets a yearly revenue requirement of $70.15M and replaces a full rate case. The cut is approximate and is measured against actual revenue for the 12 months to September 2020.")
_tx("Lone Star Transmission","NextEra Energy","51206","11","2020-09-24","2020-08-21",-5.3,"Settled","Transmission rates only. The agreement replaces a full rate case. The $5.3M cut is applied in each rate update until the next full case.")
_tx("Wind Energy Transmission Texas","Axium Infrastructure","54348","19","2023-04-05","2022-11-15",-8.7,"Settled","Transmission rates only. The agreement cuts rates through a credit. The commission did not accept it in place of a full rate case and ordered one by the end of 2024. The 9.6% ROE did not change.")
_tx("Rio Grande Electric Cooperative",_co,"50302","80","2021-08-06","2019-12-02",0.435622,"Not stated","Transmission rates only. The total yearly transmission cost is set at $683,887, against $696,884 first asked.",req_rb=5.379857,appr_rb=5.33579,appr_ror=5.4138)
_tx("Lamar County Electric Cooperative",_co,"50036","37","2020-04-17","2019-09-19",0.205883,"Not stated","Transmission rates only. The total yearly transmission cost is set at $286,820, as asked.",rq=0.205883,req_rb=1.012882,appr_rb=1.012882,appr_ror=4.4416)
_tx("East Texas Electric Cooperative",_co,"50295","60","2021-01-14","2019-11-26",None,"Not stated","Transmission rates only. The total yearly transmission cost is set at $244,902, against $257,463 first asked. The return is based on a debt coverage ratio of 1.65, not an ROE.",req_rb=0.809484,appr_rb=0.731092)
_tx("Floresville Electric Light & Power System","City of Floresville","50205","52","2020-08-27","2019-11-22",None,"Settled","Transmission rates only. The total yearly transmission cost is set at $446,967, against $473,109 in the changed request.",req_rb=3.644968,appr_rb=3.596317,appr_ror=4.61)
_tx("Kerrville Public Utility Board","City of Kerrville","50288","55","2020-11-19","2019-11-25",None,"Not stated","Transmission rates only. The total yearly transmission cost is set at $104,790, against $163,579 first asked.",req_rb=1.005613,appr_rb=0.775066,appr_ror=5.10,appr_cod=3.11)
_tx("Fayette Electric Cooperative",_co,"50204","41","2020-09-24","2019-11-20",None,"Not stated","Transmission rates only. The total yearly transmission cost is set at $52,980, against $53,628 in the changed request. The return is based on a debt coverage ratio of 1.75, not an ROE.",appr_rb=0.157895,appr_ror=5.8803)

LABELS = {}

# Batch 49 (round 45): Indiana gas and Maryland, from commission orders, reports and releases.
pr("IN","Community Natural Gas","Community Natural Gas","Gas","Cause 46209","2025-09-24",1.293757,1.011846,None,10.1,None,79.09,"Settled","Settlement with the state consumer counselor. The equity share counts zero-cost items and customer deposits.","Indiana URC order, Cause 46209, Sep 24, 2025","https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/80fc6a1c-5899-f011-b4cc-001dd8084fd9/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_46209_092425.pdf","order")
D[-1].update(filed="2025-03-07",appr_rb=18.027426,appr_ror=8.27,eq_basis="counts zero-cost items")
pr("IN","Westfield Gas (Citizens Gas of Westfield)","Citizens Energy Group","Gas","Cause 44731","2017-04-26",0.361071,0.11172,None,None,None,None,"Settled","Settlement with the state consumer counselor. The 7.05% return is a fair return on a fair value rate base, so no usual ROE is set.","Indiana URC order, Cause 44731, Apr 26, 2017","https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/8103b409-5b2b-e711-8109-1458d04e8ff8/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=44731_Order_042617_201704261440.pdf","order")
D[-1].update(filed="2015-12-30",appr_rb=10.8,appr_ror=7.05,rb_basis="fair value")

_m20=("Maryland PSC 2020 annual report","https://psc.maryland.gov/wp-content/uploads/2025/11/2020-MD-PSC-Annual-Report.pdf")
_ml={"date":("Maryland PSC list of rate cases","https://psc.maryland.gov/online-services/file-a-public-comment/utility-rate-cases/")}
pr("MD","Easton Utilities (electric)","Town of Easton","Electric","Case 9634","2020-08-24",0.534461,0.485165,None,None,None,None,"Settled","Publicly owned, so no ROE. Filed under a Maryland law that lets small utilities ask for a simple \"make whole\" increase.",_m20[0],_m20[1],"release")
D[-1].update(filed="2020-02-10",fsrc=_ml)
pr("MD","Easton Utilities (gas)","Town of Easton","Gas","Case 9634 (gas)","2020-08-24",0.10899,0.081865,None,None,None,None,"Settled","Publicly owned, so no ROE. Filed under a Maryland law that lets small utilities ask for a simple \"make whole\" increase.",_m20[0],_m20[1],"release")
D[-1].update(filed="2020-02-10",fsrc=_ml)
pr("MD","Southern Maryland Electric Cooperative (SMECO)","Southern Maryland Electric Cooperative","Electric","Case 9396","2016-02-26",19.2,17.3,None,None,None,None,"Settled","Member-owned, so no ROE. Order 87417. The typical home bill rises 4.6%. The date is that of the commission's news release.","Maryland PSC news release, Feb 26, 2016","https://psc.maryland.gov/wp-content/uploads/PSC-Approves-SMECO-Rate-Case-Settlement.pdf","release")
D[-1].update(filed="2015-09-18")

LABELS = {}

# Batch 50 (rounds 46 and 47): Pennsylvania, Mississippi and Rhode Island, from commission orders, releases and staff reports.
_p17=("Pennsylvania PUC news release, Apr 6, 2017","https://www.puc.pa.gov/press-release/2017/puc-approves-lower-rate-increases-than-originally-requested-for-citizens-electric-and-wellsboro-electric-companies")
pr("PA","Citizens' Electric Company of Lewisburg","Citizens' Electric Company","Electric","R-2016-2531550","2017-04-06",0.592,0.355,None,None,None,None,"Settled","Settlement approved 5-0. A 12.8% increase was asked and 7.6% approved.",_p17[0],_p17[1],"release")
pr("PA","Wellsboro Electric","Wellsboro Electric","Electric","R-2016-2531551","2017-04-06",1.0,0.775,None,None,None,None,"Settled","Settlement approved 5-0. A 21.3% increase was asked and 17.31% approved.",_p17[0],_p17[1],"release")
D[-1].update(filed="2016-08-31",fsrc={"filed":("Pennsylvania PUC docket page","https://www.puc.pa.gov/docket/R-2016-2531551")})
pr("MS","CenterPoint Energy (Mississippi gas)","CenterPoint Energy","Gas","2012-UN-139 (2024 review)","2024-09-05",None,9.4,None,None,None,None,"Settled","Yearly rate plan review for the 12 months ended Dec 31, 2023, settled with the state utilities staff. The date is that of the commission meeting that took up the order.","Mississippi Public Utilities Staff 2025 annual report","https://www.psc.ms.gov/sites/default/files/Documents/MPUS-2025-Annual-Report.pdf","release")
D[-1].update(bill=4.51,bill_note="typical residential customer",fsrc={"date":("Mississippi PSC meeting agenda, Sep 5, 2024","https://psc.ms.gov/sites/default/files/2024-08/September2024agenda.pdf")})

_p21=("Pennsylvania PUC rate comparison report 2021","https://www.puc.pa.gov/media/1609/rate-comparison-report-2021.pdf")
_p20=("Pennsylvania PUC 2019-20 annual report","https://www.puc.pa.gov/media/1244/19-20_puc_annual_reportv2.pdf")
_p25=("Pennsylvania PUC rate comparison report 2025","https://www.puc.pa.gov/media/3429/2025_rate_comparison_report.pdf")
_p24=("Pennsylvania PUC 2023-24 annual report","https://www.puc.pa.gov/media/3286/23_24_annual-report_12_31_24_final.pdf")
_i19=("Pennsylvania PUC news release, Aug 29, 2019","https://www.puc.pa.gov/press-release/2019/puc-to-investigate-rate-increase-requests-by-wellsboro-electric-company-valley-energy-inc-and-citizens-electric-company-of-lewisburg")
_wo=("Pennsylvania PUC order, R-2019-3008208","https://www.puc.pa.gov/pcdocs/1661708.docx")
pr("PA","Citizens' Electric Company of Lewisburg","Citizens' Electric Company","Electric","R-2019-3008212","2020-04-16",0.792246,0.494749,None,None,None,None,"Fully litigated","Decided after a judge's recommended decision, together with the Wellsboro and Valley cases.",_p21[0],_p21[1],"release")
D[-1].update(fsrc={"req_rev":_p20})
pr("PA","Wellsboro Electric","Wellsboro Electric","Electric","R-2019-3008208","2020-04-16",0.999967,0.950243,10.3,None,None,None,"Fully litigated","First asked for $1,419,610, then cut the request to $999,967. An increase of about 18.15%.",_wo[0],_wo[1],"order")
D[-1].update(filed="2019-07-01",req_ror=7.64,req_cod=4.98,fsrc={"filed":_i19})
pr("PA","Valley Energy","Valley Energy","Gas","R-2019-3008209","2020-04-16",0.745079,0.469097,None,None,None,None,"Fully litigated","First asked for $1,034,186. The commission's 2019-20 annual report prints the amount approved as $496,097; the rate comparison report gives $469,097.",_p21[0],_p21[1],"release")
D[-1].update(filed="2019-07-01",fsrc={"req_rev":_p20,"filed":_i19})
pr("PA","Pine-Roe Natural Gas","Pine-Roe Natural Gas","Gas","R-2019-3014626","2020-02-27",0.025,0.025,None,None,None,None,"Not stated","A very small gas utility. An increase of 18.2%, approved in full.",_p21[0],_p21[1],"release")
D[-1].update(fsrc={"req_rev":_p20})
pr("PA","Kaib & Kaib Gas","Kaib & Kaib","Gas","R-2023-3043594","2024-06-13",0.029488,0.029488,None,None,None,None,"Not stated","A very small gas utility. An increase of 69.7%, approved in full.",_p25[0],_p25[1],"release")
D[-1].update(fsrc={"req_rev":_p24})
pr("PA","UGI Utilities (gas)","UGI Corp.","Gas","R-2018-3006814","2019-09-19",71.1,30.0,None,None,None,None,"Settled","Settlement of all issues. Decided at the Sep 19, 2019 meeting; the written order was entered on Oct 4, 2019.",_p20[0],_p20[1],"release")
D[-1].update(filed="2019-01-28",fsrc={"date":("Pennsylvania PUC docket page","https://www.puc.pa.gov/docket/R-2018-3006814"),"filed":("Pennsylvania PUC news release, Feb 28, 2019","https://www.puc.pa.gov/press-release/by-id/4164")})
pr("RI","Block Island Utility District","Block Island Utility District","Electric","4975","2020-05-26",0.0,0.0,None,None,None,None,"Settled","No increase was asked for. New rates with three pricing seasons collect the same total, $3,291,335 a year. The minutes state no ROE. Order 23875 followed on Aug 4, 2020.","Rhode Island PUC minutes, May 26, 2020","https://ripuc.ri.gov/sites/g/files/xkgbur841/files/eventsactions/minutes/Minutes-May-26%2C-2020.pdf","order")
D[-1].update(filed="2019-09-30",fsrc={"filed":("Rhode Island PUC docket page","https://ripuc.ri.gov/eventsactions/docket/4975page.html")})

LABELS = {"Formula rates and annual adjusters": ["2012-UN-139 (2024 review)"]}

# Batch 51 (round 48): Maryland multi-year plan reconciliations, from commission orders and releases.
_b=("Maryland PSC Order 92106, Case 9645, Dec 22, 2025","https://psc.maryland.gov/wp-content/uploads/2026/01/Order_PilotMYP_Final-Recon-9645.pdf")
pr("MD","Baltimore Gas and Electric (electric)","Exelon","Electric","Case 9645 (final reconciliation)","2025-12-22",79.9,30.834091,None,None,None,None,"Fully litigated","Covers costs above the 2021 to 2023 plan. The commission refused the full ask as not just and reasonable.",_b[0],_b[1],"order")
D[-1].update(filed="2024-04-24")
pr("MD","Baltimore Gas and Electric (gas)","Exelon","Gas","Case 9645 (final reconciliation, gas)","2025-12-22",73.3,46.362983,None,None,None,None,"Fully litigated","Covers costs above the 2021 to 2023 plan. The commission refused the full ask as not just and reasonable.",_b[0],_b[1],"order")
D[-1].update(filed="2024-04-24")
_p=("Maryland PSC Order 92264, Case 9655, Mar 31, 2026","https://psc.maryland.gov/wp-content/uploads/2026/03/Order_Pepco-MYP-Final-Reconciliation-9655.pdf")
pr("MD","Potomac Electric Power (Pepco)","Exelon","Electric","Case 9655 (final reconciliation)","2026-03-31",30.553651,13.360473,None,None,None,None,"Fully litigated","Covers costs above the last year of the first multi-year plan. The commission refused the full ask as not just and reasonable.",_p[0],_p[1],"order")
D[-1].update(filed="2024-07-29")
_d=("Maryland PSC news release, May 30, 2025","https://psc.maryland.gov/wp-content/uploads/MD-PSC-Issues-Orders-to-Mitigate-Rate-Increases-to-BGE-and-Delmarva-Customers_053025.pdf")
pr("MD","Delmarva Power & Light (MD)","Exelon","Electric","Case 9681 (2024 review)","2025-05-29",-0.8,-0.8,None,None,None,None,"Not stated","Refund of about $0.8M collected above the 2024 plan amount, returned from July 2025 to June 2026.",_d[0],_d[1],"release")
D[-1].update(bill=-0.30,bill_note="average residential credit")

LABELS = {"Formula rates and annual adjusters": ["Case 9645 (final reconciliation)","Case 9645 (final reconciliation, gas)","Case 9655 (final reconciliation)","Case 9681 (2024 review)"], "Multi-year rate plan": ["Case 9645 (final reconciliation)","Case 9645 (final reconciliation, gas)","Case 9655 (final reconciliation)","Case 9681 (2024 review)"]}

# Batch 52 (round 49): Vermont, Idaho and Hawaii decisions of 2016 to 2020, from commission orders and reports.
_v18=("Vermont PUC order, Case 18-0974-TF, Dec 21, 2018","https://greenmountainpower.com/wp-content/uploads/2019/02/Rate-Case-PUC-Decision-2018-12-21.pdf")
_v20=("Vermont PUC order, Case 19-1932-TF, Aug 29, 2019","https://gmppreview.greenmountainpower.com/wp-content/uploads/2020/11/Order-Approving-2020-Rates.pdf")
_v21=("Vermont PUC order, Case 20-1407-TF, Aug 27, 2020","https://gmppreview.greenmountainpower.com/wp-content/uploads/2020/11/FY21-BASE-RATE-Order-.pdf")
_vd=("Vermont Department of Public Service report on the case, 2020","https://publicservice.vermont.gov/sites/dps/files/documents/2020%20Act%20130%20Public%20Advocacy%20Report%20for%20GMP%20and%20WEC%20Rate%20Cases.pdf")
pr("VT","Green Mountain Power","Energir","Electric","18-0974-TF","2018-12-21",25.112,None,10.0,9.3,None,49.85,"Partly settled","Base rates rose about 5.43%, against 5.45% first asked. Credits of about $27.4M from federal tax savings more than offset it through Sep 2019. The order does not state the dollar amount granted.",_v18[0],_v18[1],"order")
D[-1].update(filed="2018-04-13",roe_why="The 9.3% was part of an agreement with the state's Department of Public Service in the case before. The company had asked for 10%.",fsrc={"req_rev":_vd})
pr("VT","Green Mountain Power","Energir","Electric","19-1932-TF","2019-08-29",None,None,9.16,9.06,None,None,"Not stated","The company asked for 2.92% more. The commission cut several cost forecasts and told it to refile the rates; the order gives no final amount.",_v20[0],_v20[1],"order")
D[-1].update(filed="2019-06-13",fsrc={"appr_roe":_v21})
pr("VT","Green Mountain Power","Energir","Electric","20-1407-TF","2020-08-27",0.0,0.0,None,8.2,None,None,"Not stated","Base rates stayed the same, as asked. The plan's formula lowered the ROE from 9.06%. A surplus of $346,000 went toward power supply and storm costs.",_v21[0],_v21[1],"order")
_i=("Idaho PUC annual report, 2016","https://puc.idaho.gov/Fileroom/PublicFiles/annualreports/ar2016/electric.pdf")
_ia=("Avista news release, Dec 28, 2016","https://investor.avistacorp.com/news-releases/news-release-details/avista-receives-approval-all-party-settlement-idaho-electric")
pr("ID","Avista Utilities (Idaho)","Avista Corp.","Electric","AVU-E-16-03","2016-12-28",15.4,6.25,9.9,9.5,None,50.0,"Settled","Order 33682 approved the settlement. The commission's report describes the settlement; the approval date is from the company.",_i[0],_i[1],"release")
D[-1].update(filed="2016-05-26",bill=2.64,bill_note="918 kWh a month, +3.1%",fsrc={"appr_eq":_ia,"filed":_ia,"bill":_ia,"date":_ia})
_h=("Hawaii PUC annual report, fiscal 2019","https://data.capitol.hawaii.gov/sessions/session2020/Bills/DC383_.pdf")
_hc=("Hawaii Supreme Court opinion, Jun 9, 2020","https://www.courthousenews.com/wp-content/uploads/2020/06/utilityrates.pdf")
pr("HI","Hawaii Gas","Hawaii Gas","Gas","2017-0105","2018-12-21",14.962,8.896152,None,None,None,None,"Settled","Decision and Order No. 35969, +8.39%. The company lowered its ask to $13.5M after the 2017 federal tax cut. In June 2020 the state supreme court threw the decision out and sent the case back.",_h[0],_h[1],"release")
D[-1].update(filed="2017-08-01",req_ror=7.51,fsrc={"appr_rev":_hc,"req_rev":_hc,"req_ror":_hc})

LABELS = {"Multi-year rate plan": ["19-1932-TF","20-1407-TF"], "Formula rates and annual adjusters": ["19-1932-TF","20-1407-TF"]}

# Batch 53 (round 50): Virginia, Nevada and West Virginia decisions, from the commissions' reports to their state legislatures.
_R="https://rga.lis.virginia.gov/Published/"
_a=("Virginia SCC report to the General Assembly, 2022 (RD595)",_R+"2022/RD595/PDF")
_16=("Virginia SCC report to the General Assembly, 2016 (RD272)",_R+"2016/RD272/PDF")
_17=("Virginia SCC report to the General Assembly, 2017 (RD262)",_R+"2017/RD262/PDF")
_18=("Virginia SCC report to the General Assembly, 2018 (RD274)",_R+"2018/RD274/PDF")
_19=("Virginia SCC report to the General Assembly, 2019 (RD320)",_R+"2019/RD320/PDF")
_23=("Virginia SCC report to the General Assembly, 2023 (RD572)",_R+"2023/RD572/PDF")
def _co(n,d,date,a,g,out,note,filed=None,fs=None):
    pr("VA",n,n,"Electric",d,date,a,g,None,None,None,None,out,note,_a[0],_a[1],"release")
    if filed: D[-1].update(filed=filed)
    if fs: D[-1].update(fsrc=fs)
pr("VA","Kentucky Utilities (Old Dominion Power, Virginia)","PPL Corp.","Electric","PUE-2015-00063","2016-02-02",7.16,5.5,None,None,None,None,"Settled","New rates from February 15, 2016. The report states no ROE.",_16[0],_16[1],"release")
D[-1].update(filed="2015-06-30")
pr("VA","Appalachian Power","American Electric Power","Electric","PUE-2016-00038","2016-10-06",None,None,10.43,9.4,None,None,"Not stated","A case to set the ROE for the company's riders only, so there is no base rate change.",_17[0],_17[1],"release")
D[-1].update(filed="2016-03-31",fsrc={"req_roe":_16,"filed":_16})
pr("VA","Dominion Energy Virginia","Dominion Energy","Electric","PUR-2017-00038","2017-11-29",None,None,10.5,9.2,None,None,"Not stated","A case to set the ROE for the company's riders only, so there is no base rate change.",_18[0],_18[1],"release")
D[-1].update(fsrc={"req_roe":_17})
pr("VA","Appalachian Power","American Electric Power","Electric","PUR-2018-00048","2018-11-07",None,None,10.22,9.42,None,None,"Not stated","A case to set the ROE only, for riders and the first three-year review, so there is no base rate change.",_19[0],_19[1],"release")
D[-1].update(roe_why="The commission found 9.2% fair, but state law set a floor based on similar utilities, which came to 9.42%.")
_m="Member-owned cooperative, so no ROE is set."
_co("Rappahannock Electric Cooperative","PUR-2017-00044","2018-01-09",22.0,18.0,"Settled",_m+" Both figures are approximate. New rates from March 1, 2018.","2017-05-23",{"req_rev":_17,"date":("Rappahannock Electric Cooperative annual financial report, 2018","https://www.myrec.coop/sites/myrec/files/documents/Document%20Center/2018_Annual_Bus_Fin_Report_FINAL.pdf")})
_co("Northern Neck Electric Cooperative","PUR-2017-00101","2018-05-11",None,1.8,"Not stated",_m+" The amount is approximate.")
_co("A&N Electric Cooperative","PUR-2018-00031","2018-09-13",None,2.6,"Settled",_m,"2018-02-20")
_co("Central Virginia Electric Cooperative","PUR-2018-00125","2019-06-11",5.0,5.0,"Settled",_m+" Both figures are approximate. The rates had been in effect, subject to refund, since November 1, 2018.","2018-08-06",{"req_rev":("Central Virginia Electric Cooperative rate case notice","https://www.mycvec.com/rate-case-filing/")})
_co("Southside Electric Cooperative","PUR-2019-00090","2020-04-22",None,8.019,"Not stated",_m+" The order also approved demand charges.","2019-07-19")
_co("Northern Neck Electric Cooperative","PUR-2020-00083","2021-06-01",None,1.5,"Settled",_m+" The amount is approximate.","2020-07-16")
_co("Craig-Botetourt Electric Cooperative","PUR-2020-00131","2021-08-11",None,0.72974,"Not stated",_m+" New rates from July 1, 2021.")
_co("Shenandoah Valley Electric Cooperative","PUR-2021-00054","2022-03-11",5.3,None,"Fully litigated",_m+" The commission approved the increase in part and refused a demand charge for homes. The sources give no amount granted.","2021-03-16",{"req_rev":("ReisingerGooch law firm update, Mar 2022","https://reisingergooch.com/virginia-energy-regulatory-updates-march-2022/")})
pr("VA","Appalachian Power","American Electric Power","Electric","PUR-2020-00015 (after appeal)","2022-12-21",None,28.4,None,None,None,None,"Fully litigated","The state supreme court sent the 2020 review back in August 2022. The commission then found the company had earned 7.945% in 2017 to 2019 and allowed this yearly increase.",_23[0],_23[1],"release")
_w=("West Virginia PSC yearly report to the Legislature, 2019","https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2020_14678.pdf")
pr("WV","Mountaineer Gas","UGI Corp.","Gas","19-0316-G-42T","2020-01-01",13.1,12.4,None,9.75,None,None,"Settled","Date is when new rates began. The company first asked for $19.3M; moving pipe replacement costs from a surcharge into base rates brought that to $13.1M.",_w[0],_w[1],"release")
_n=("Nevada PUC biennial report to the Legislature, 2019","https://www.leg.state.nv.us/Division/Research/Library/Documents/ReportsToLeg/2017-2019/337-19.pdf")
_n7=("Nevada PUC biennial report to the Legislature, 2017","https://www.leg.state.nv.us/Division/Research/Library/Documents/ReportsToLeg/2015-2017/348-17.pdf")
pr("NV","Sierra Pacific Power (gas)","Berkshire Hathaway Energy","Gas","16-06007","2016-12-28",-0.008,-2.4,9.81,None,None,None,"Settled","Rates fell 4.28% from January 1, 2017. The company's updated filing supported a cut of 2.75%. The reports state no ROE granted.",_n[0],_n[1],"release")
D[-1].update(filed="2016-06-06",req_ror=6.24,fsrc={k:_n7 for k in("req_rev","req_roe","filed","req_ror")})
for _x,_dk,_a1,_c in(("Southern","18-05031",29.5,28.2),("Northern","18-05031 (north)",3.0,1.4)):
    pr("NV","Southwest Gas (%s Nevada)"%_x,"Southwest Gas Holdings","Gas",_dk,"2018-12-24",_a1,None,10.3,9.25,None,None,"Fully litigated","Granted in part and denied in part; the report states no amount granted. The company's updated filing supported $%sM."%_c,_n[0],_n[1],"release")
    D[-1].update(filed="2018-05")

LABELS = {"Cost of capital only": ["PUE-2016-00038","PUR-2017-00038","PUR-2018-00048"]}

# Batch 54 (round 51): Mississippi yearly reviews of 2022 and a Minnesota gas case of 2016.
pr("MS","Mississippi Power","Southern Company","Electric","2019-UN-219 (2022 plan)","2022-06-07",None,18.0,None,None,None,None,"Settled","Yearly performance-based rate plan, settled with the state utilities staff. About +$3.30 a month for an average home.","Mississippi Public Utilities Staff annual report, 2022","https://www.psc.ms.gov/sites/default/files/MPUS%202022%20Annual%20Report.pdf","release")
D[-1].update(fsrc={"date":("Mississippi PSC meeting agenda, Jun 7, 2022","https://www.psc.ms.gov/sites/default/files/2022-06/6-7-22-Agenda.pdf")})
pr("MS","Spire Mississippi","Spire Inc.","Gas","2015-UN-109 (2022 review)","2022-12-06",1.262333,0.809155,None,None,None,None,"Settled","Yearly rate plan review. The company accepted the state staff's changes. About +$1.60 a month for an average home from January 2023.","Mississippi PSC commissioner's newsletter, Dec 2022","https://www.psc.ms.gov/sites/default/files/2022-12/FromtheDeskOfBB_HighlightsfromDec2022DocketMeeting.pdf","release")
pr("MN","Great Plains Natural Gas (Minnesota)","MDU Resources","Gas","G-004/GR-15-879","2016-09-06",None,1.14,None,None,None,None,"Not stated","About +5.2% overall. New rates from January 1, 2017. The report states no ROE.","State judge's report to the Minnesota PUC, 2020 (GR-19-511)","https://mn.gov/cah/assets/2500-36528-great-plains-puc-rate-increase-report_tcm19-439099.pdf","release")
D[-1].update(filed="2015-09-30",fsrc={"date":("Minnesota PUC report to the Legislature, Mar 2021","https://www.lrl.mn.gov/docs/2021/mandated/210387.pdf")})

LABELS = {"Formula rates and annual adjusters": ["2019-UN-219 (2022 plan)","2015-UN-109 (2022 review)"]}

# Batch 55 (round 52): Washington final orders of 2016 to 2019 that were missing.
_o="https://apiproxy.utc.wa.gov/cases/GetDocument?docID=%d&year=%d&docketNumber=%d"
_a=("Washington UTC Order 05, UE-150204 and UG-150205, Jan 6, 2016",_o%(1862,2015,150204))
_z=("Washington UTC Order 06, UE-160228 and UG-160229, Dec 15, 2016",_o%(2156,2016,160228))
for _s,_d,_r,_g,_n in(("Electric","UE-150204",33.2,-8.1,"The company lowered its request to $17M during the case. After a court appeal, the commission ordered $4.919M in refunds in March 2020."),
                  ("Gas","UG-150205",12.0,10.8,"The company lowered its request to $11.3M during the case. After a court appeal, the commission ordered $3.571M in refunds in March 2020.")):
    pr("WA","Avista Utilities","Avista Corp.",_s,_d,"2016-01-06",_r,_g,9.9,9.5,48.0,48.5,"Partly settled",_n,_a[0],_a[1],"order")
    D[-1].update(filed="2015-02-09",req_ror=7.46,appr_ror=7.29,roe_why="The ROE, equity share and overall return came from a settlement among most parties.")
for _s,_d,_r,_n in(("Electric","UE-160228",38.6,"The company also asked for $10.3M more for 2018."),("Gas","UG-160229",4.4,"The company also asked for $0.9M more for 2018.")):
    pr("WA","Avista Utilities","Avista Corp.",_s,_d,"2016-12-15",_r,0.0,9.9,None,48.5,None,"Fully litigated","The commission rejected the filing, so rates and the 9.5% ROE set in January 2016 stayed in place. "+_n,_z[0],_z[1],"order")
    D[-1].update(filed="2016-02-19",req_ror=7.64)
pr("WA","Pacific Power (PacifiCorp)","Berkshire Hathaway Energy","Electric","UE-152253","2016-09-01",10.0,5.395338,None,9.5,None,None,"Fully litigated","Two-year plan. The figures are for year one. For year two the company asked for $10.3M and got $7.607991M. The commission corrected its first figures on September 9, 2016.","Washington UTC Order 12, UE-152253, Sep 1, 2016",_o%(2289,2015,152253),"order")
D[-1].update(filed="2015-11-25",appr_ror=7.3,fsrc={"appr_rev":("Washington UTC Order 13, UE-152253, Sep 9, 2016",_o%(2308,2015,152253))})
pr("WA","Cascade Natural Gas","MDU Resources","Gas","UG-152286","2016-07-07",10.5,4.0,10.0,None,50.0,None,"Settled","The settlement sets an overall return but no ROE or equity share. New rates from September 1, 2016.","Washington UTC Order 04, UG-152286, Jul 7, 2016",_o%(422,2015,152286),"order")
D[-1].update(filed="2015-12-01",req_cod=5.295,req_ror=7.647,appr_ror=7.35)
_p=("Washington UTC Order 05, UE-180899 and UG-180900, Feb 21, 2019",_o%(712,2018,180899))
for _s,_d,_r,_g,_n in(("Electric","UE-180899",18.9,0.0,"The increase was fully offset by returning tax savings to customers."),("Gas","UG-180900",21.7,21.5,"An increase of about 2.9%.")):
    pr("WA","Puget Sound Energy","Puget Holdings",_s,_d,"2019-02-21",_r,_g,None,None,None,None,"Settled","Expedited rate filing, a faster update of the 2017 case. "+_n+" The order states an overall return but no ROE.",_p[0],_p[1],"order")
    D[-1].update(filed="2018-11-07",appr_ror=7.49)

LABELS = {"Multi-year rate plan": ["UE-152253"]}

# Batch 56 (round 53): Massachusetts orders of 2016 and a South Dakota gas settlement that were missing.
_m=("Massachusetts DPU order, D.P.U. 15-155, Sep 30, 2016","https://www.mass.gov/files/documents/2017/08/30/15-155.pdf")
pr("MA","Massachusetts Electric (National Grid)","National Grid","Electric","D.P.U. 15-155","2016-09-30",133.2,101.000617,10.5,9.9,51.98,50.7,"Fully litigated","Covers Massachusetts Electric and Nantucket Electric. The figures leave out $68.7M that only moved from separate charges into base rates. The amount asked is the company's final updated request, about 20.3% more delivery revenue.",_m[0],_m[1],"order")
D[-1].update(filed="2015-11-06",req_rb=1794.33354,appr_rb=1783.120647,req_ror=8.13,appr_ror=7.58,req_cod=5.56,appr_cod=5.21)
_f=("Massachusetts DPU order, D.P.U. 15-80 and 15-81, Apr 29, 2016","https://www.mass.gov/files/1581-order.pdf")
for _u,_s,_d,_r,_g,_q,_b in(("Fitchburg Gas and Electric (Unitil)","Electric","D.P.U. 15-80",3.812121,2.134853,57.252284,57.158872),("Fitchburg Gas and Electric (Unitil gas)","Gas","D.P.U. 15-81",2.985032,1.634688,57.541525,57.151448)):
    pr("MA",_u,"Unitil",_s,_d,"2016-04-29",_r,_g,10.25,9.8,52.92,52.17,"Fully litigated","One order decided the electric and gas cases together.",_f[0],_f[1],"order")
    D[-1].update(filed="2015-06-16",req_rb=_q,appr_rb=_b,req_ror=8.72,appr_ror=8.46,req_cod=7.02,appr_cod=7.01)
_n=("South Dakota PUC release, Jun 7, 2016","https://puc.sd.gov/News/2016/06072016.aspx")
_k=("South Dakota PUC staff memo, NG15-005","https://puc.sd.gov/commission/dockets/naturalgas/2015/NG15-005/memo/memo.pdf")
pr("SD","Montana-Dakota Utilities (South Dakota gas)","MDU Resources","Gas","NG15-005","2016-06-15",1.5,1.206944,10.0,None,49.515,None,"Settled","The commission voted on June 7, 2016 and new rates began on July 1, 2016. The settled ROE was kept confidential. The approved amount includes gross receipts tax.",_n[0],_n[1],"release")
D[-1].update(filed="2015-06-30",appr_rb=44.124521,req_ror=7.588,appr_ror=7.216,req_cod=5.949,appr_cod=5.949,bill=1.49,bill_note="typical residential customer",fsrc={f:_k for f in("appr_rev","req_roe","req_eq","appr_rb","req_ror","appr_ror","req_cod","appr_cod")})
_w=("Wyoming PSC annual report, fiscal year 2024","https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/5a384c13-ca39-4922-bf04-8150581ecf09")
pr("WY","Enbridge Gas Wyoming (formerly Dominion Energy Wyoming)","Enbridge","Gas","n/s (Dominion Wyoming 2023)","2023-11-07",2.07,1.64,10.3,9.65,51.56,None,"Settled","The commission approved the settlement right after the November 7, 2023 hearing. Dominion Energy owned the utility then.",_w[0],_w[1],"release")
D[-1].update(filed="2023-03-01",req_ror=7.28,req_cod=4.07)

LABELS = {}

# Batch 57: Atmos Mid-Tex yearly rate reviews settled with Texas cities, from city ordinances and resolutions.
_ad="https://agendas.addisontx.gov/docs/"
_mc="https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-"
_q=("Atmos Cities Steering Committee summary, posted by the Town of Addison, Texas, 2020",_ad+"2020/CM/20200908_6762/3687%5F3262%5F2019%20Atmos%20RRM%20FAQ%2Epdf")
_s1=("City of Stephenville, Texas, council papers, 2021",_mc+"8d33d72a5fda4d718a352be88519f2a2/ITEM-Attachment-001-7d1ef6c97bd9444985a19a872d2a4b71.pdf")
_base="Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began. "
_98="The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%."
_10="The settlement sets no new ROE."
for _y,_dt,_f,_r,_g,_n,_l,_u,_x in(
 (2016,"2016-06-01","2016-03-01",35.4,29.9,_10,"Town of Addison, Texas, council paper, May 24, 2016",_ad+"2016/CM/20160524_936/1659%5FAtmos%20Rate%20Increase%20Agenda%20Description%2Epdf",dict(bill=1.26,bill_note="typical home, about +2.43%")),
 (2017,"2017-06-01","2017-03",57.4,48.0,_10,"City of Cameron, Texas, resolution, 2017","https://www.camerontexas.net/upload/page/0089/docs/2-Atmos%20MidTex-2017%20RRM-Resolution-1-Approving%20Settlement-FINAL-050617.pdf",{}),
 (2018,"2018-10-01","2018-04",27.4,24.9,_98,"City of Terrell, Texas, Resolution 891, Sep 18, 2018","https://www.cityofterrell.org/DocumentCenter/View/1395/891-PDF",dict(fsrc=dict(req_rev=_q))),
 (2019,"2019-10-01","2019-04",54.0,35.4,_98,"City of Richardson, Texas, resolution, 2019","https://www.cor.net/home/showpublisheddocument/27003/637039887446900000",dict(fsrc=dict(req_rev=_q))),
 (2020,"2020-12-01","2020-03",None,90.0,"The cities' consultants had put the reasonable amount at $81M. "+_98,"Town of Addison, Texas, resolution, Sep 22, 2020",_ad+"2020/CM/20200922_6766/3687%5FResolution%20%2D%20Atmos%20RRM%202020%20%28final%29%2Epdf",{}),
 (2021,"2021-12-01","2021-04",43.4,22.78,"The cities' consultants had put the reasonable amount at $22.34M. "+_98,_s1[0],_s1[1],dict(bill=1.28,bill_note="average home, +2.2%")),
 (2023,"2023-10-01","2023-03-31",165.9,142.0,"The cities' consultants had put the reasonable amount at $130.9M. "+_98,"City of Stephenville, Texas, council papers, 2023",_mc+"42d17ab51ef840ecb9370358c95c803d/ITEM-Attachment-001-205bb905f15b4cabb537dfb234df2b85.pdf",dict(bill=6.47,bill_note="average home, +7.31%"))):
    pr("TX","Atmos Energy (Mid-Tex)","Atmos Energy","Gas","n/s (Atmos Cities %d rate review)"%_y,_dt,_r,_g,None,None,None,None,"Settled",_base+_n,_l,_u,"order")
    D[-1].update(filed=_f,**_x)

LABELS = {"Formula rates and annual adjusters": ["n/s (Atmos Cities %d rate review)"%y for y in (2016,2017,2018,2019,2020,2021,2023)]}

# Batch 58: Atmos West Texas yearly rate reviews settled with Texas cities.
_ap="Yearly rate review settled with a group of cities rather than decided by the state. "
_ds="Date is when the new rates began. The settlement sets no new ROE."
_wf="https://cms2.revize.com/revize/wolfforth/Document%20Center/Agenda%20&%20Minutes/2023/Council%20Packet%20"
_p=("City of Wolfforth, Texas, council papers, Sep 18, 2023",_wf+"09.18.2023.pdf?t=202310171131500")
for _y,_dt,_f,_r,_g,_n,_l,_u,_x in(
 (2019,"2019-10-01","2019-04",None,4.7,"The amount is for the member cities; the increase for the whole system was $11.1M. ","City of Crosbyton, Texas, Ordinance 09-2019, Sep 17, 2019","https://ecode360.com/CR6286/document/700086856.pdf",{}),
 (2020,"2020-12-01",None,None,5.9,"","City of Crosbyton, Texas, council minutes, Sep 15, 2020 (Ordinance 09-2020-01)","https://webgen1files1.revize.com/crosbytontx/Agendas%20and%20Minutes/RCM%2009.15.2020.pdf",{}),
 (2023,"2023-10-01","2023-03-31",12.1,8.4,"The review rules cut the ask to $11.4M. Another $2.7M for Winter Storm Uri costs is left out. ","City of Wolfforth, Texas, minutes of Sep 18, 2023 (Resolution 2023-013)",_wf+"10.02.2023.pdf",dict(bill=5.04,bill_note="average home",fsrc={f:_p for f in("req_rev","appr_rev","bill","filed")}))):
    pr("TX","Atmos Energy (West Texas)","Atmos Energy","Gas","n/s (Atmos West Texas Cities %d rate review)"%_y,_dt,_r,_g,None,None,None,None,"Settled",_ap+_n+_ds,_l,_u,"order")
    D[-1].update(filed=_f,**_x)

LABELS = {"Formula rates and annual adjusters": ["n/s (Atmos West Texas Cities %d rate review)"%y for y in (2019,2020,2023)]}

# Batch 59: small Kentucky gas utilities 2017-2025 and two Oklahoma decisions, found by comparing commission case lists.
_k="https://psc.ky.gov/pscscf/"
_or="Set with an 88% operating ratio, as is usual for small Kentucky gas utilities, so there is no ROE. "
def _kg(u,h,dk,dt,rq,ap,out,note,path,lab,**x):
    pr("KY",u,h,"Gas",dk,dt,rq,ap,None,None,None,None,out,note,"Kentucky PSC order, "+lab,_k+path,"order")
    D[-1].update(**x)
_kg("Sentra Corporation","Sentra Corporation","2016-00384","2017-09-14",0.132191,0.067791,"Fully litigated",_or+"The increase is 87.3% of base-rate revenue for a utility with about 206 customers. Office rent and shared costs charged by a related company were refused for lack of proof.","2016%20Cases/2016-00384/20170914_PSC_ORDER.pdf","Sep 14, 2017",filed="2016-11-16")
_kg("Sentra Corporation","Sentra Corporation","2020-00102","2021-02-12",0.181621,0.363205,"Fully litigated",_or+"The commission found an error in its staff's report that had understated what the utility needed. The increase comes in two steps: $155,178 for the first year, then the full amount.","2020%20Cases/2020-00102/20210212_PSC_ORDER.pdf","Feb 12, 2021",filed="2020-04")
_kg("Martin Gas","Martin Gas","2016-00332","2017-04-06",0.266449,0.097748,"Fully litigated",_or+"The utility said it wanted $150,016, but the rates it proposed would have raised $266,449. The increase is 26.7% of base-rate revenue.","2016%20Cases/2016-00332/20170406_PSC_ORDER.pdf","Apr 6, 2017",filed="2016-10-10")
_kg("CitiPower","CitiPower","2017-00160","2017-10-27",0.245085,0.134051,"Fully litigated",_or+"The commission refused an $84,000 management fee paid to a related company. On Nov 14, 2017 it added $8,161 a year for rate case costs it had left out by mistake; that is not in the amount shown.","2017%20Cases/2017-00160/20171027_PSC_ORDER.pdf","Oct 27, 2017",filed="2017-04-28")
_kg("CitiPower","CitiPower","2019-00109","2020-03-25",0.355951,0.226372,"Fully litigated",_or+"The commission refused a $72,000 management fee paid to a related company. The ask was figured on revenue that included gas costs; the grant was not.","2019%20Cases/2019-00109//20200325_PSC_ORDER.pdf","Mar 25, 2020",filed="2019-05-31",bill=10.16,bill_note="2.97 Mcf a month: $31.31 to $41.48")
_kg("Peoples Gas KY","Essential Utilities","2020-00346","2021-02-22",None,None,"Fully litigated","Approved with the transfer of the utility to its sister company, Delta Natural Gas. Rates moved to Delta's farm-tap rate, taking the average bill from $37.77 to $59.93 (59%). The order gives no yearly dollar total or ROE.","2020%20Cases/2020-00346//20210222_PSC_ORDER.pdf","Feb 22, 2021",filed="2020-10-27")
_kg("B&H Gas","B&H Gas","2020-00364","2021-09-10",0.190984,None,"Fully litigated","First base rate change since 1992. The commission found a need for $148,975 more a year, but refused the proposed rates and set those of nearby Johnson County Gas instead, from the day the system passed to Navitas. It gives no yearly total for them.","2020%20Cases/2020-00364/20210910_PSC_ORDER.pdf","Sep 10, 2021",filed="2020-11-12")
_kg("Navitas KY NG","Navitas Utility","2024-00252","2025-03-26",0.890177,0.0,"Fully litigated","The commission refused the new rates: customer numbers and gas sales did not match the utility's yearly report, and shared costs were not supported. The increase asked was 76.2%, phased in over four years.","2024%20Cases/2024-00252//20250326_PSC_ORDER.pdf","Mar 26, 2025",filed="2024-09-17")
_a="https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/"
_r22=("Oklahoma Corporation Commission annual report, fiscal year 2022",_a+"about/annual-reports/FY2022-annual-report.pdf")
_m=_a+"jls-courts/court-clerk/meetings/minutes-commission-meetings/2022-archive-minutes/2022-"
pr("OK","Arkansas Oklahoma Gas (Oklahoma)","Summit Utilities","Gas","PUD 202100081","2022-02-01",1.6,1.466334,None,None,None,None,"Not stated","Yearly rate review for 2020. The amount is the judge's recommendation, which left out half of short-term bonus pay ($296,015); the commission then approved the review. The report gives no ROE.",_r22[0],_r22[1],"release")
D[-1].update(filed="2021-04-30",fsrc=dict(date=("Oklahoma Corporation Commission minutes, Feb 1, 2022",_m+"february/2022-02-01.pdf")))
pr("OK","Empire District Electric (Liberty, Oklahoma)","Algonquin Power & Utilities","Electric","PUD 202100163","2022-12-29",6.21366,None,10.0,None,None,None,"Settled","The commission approved a settlement. Its report does not give the increase or the ROE.",_r22[0],_r22[1],"release")
D[-1].update(filed="2022-02-28",fsrc=dict(date=("Oklahoma Corporation Commission minutes, Dec 29, 2022",_m+"december/2022-12-29.pdf")))
LABELS = {"Formula rates and annual adjusters": ["PUD 202100081"]}

# Batch 60: two Colorado gas decisions of 2018 (commission decision files, opened to us on Dec 25, 2026).
_cd="https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/2018/"
_ra=("Colorado PUC Decision R18-0014, Jan 8, 2018",_cd+"R18-0014_17AL-0429G.doc")
pr("CO","Atmos Energy (Colorado)","Atmos Energy","Gas","17AL-0429G","2018-05-03",2.915603,None,10.5,9.45,55.58,55.58,"Partly settled","The commission changed the judge's January 2018 decision: it cut the ROE from the company's earlier 9.6% and took a pension asset out of rate base. It also lowered yearly revenue by $2.1M for the 2017 federal tax cut. The decision does not state the final dollar change. The ask leaves out about $472,000 of one-time rate case costs.","Colorado PUC Decision C18-0311, May 3, 2018",_cd+"C18-0311_17AL-0429G.doc","order")
D[-1].update(filed="2017-06-26",req_ror=8.14,appr_ror=7.55,appr_cod=5.17,fsrc={k:_ra for k in("req_rev","req_roe","req_ror")})
_rb=("Settlement attached to Colorado PUC Decision R18-0263",_cd+"R18-0263A_17AL-0654G.pdf")
pr("CO","Rocky Mountain Natural Gas (Black Hills)","Black Hills Corp.","Gas","17AL-0654G","2018-04-16",5.025953,0.162188,12.25,9.9,46.63,46.63,"Settled","A judge's decision approving the settlement; the commission's 2018 decision files through August show no later order changing it. About $3.05M of the ask was already being collected through a pipeline safety charge. The ROE fell from 10.6%. New rates were set to begin on June 1, 2018.","Colorado PUC Decision R18-0263, Apr 16, 2018",_cd+"R18-0263_17AL-0654G.doc","order")
D[-1].update(filed="2017-10-03",req_cod=3.92,appr_cod=3.92,appr_ror=6.71,fsrc=dict(appr_ror=_rb))
LABELS = {}

# Batch 61: Texas gas rate reviews decided by cities: Dallas (7), Atmos West Texas Cities (3), SiEnergy 2023.
_c2="https://citysecretary2.dallascityhall.com/"
_h=("City of Dallas staff paper on the 2026 filing, with amounts by year","https://dallascityhall.com/government/citymanager/Documents/Council%20Materials/Atmos%20Dallas%20Annual%20Rate%20Review%20Filing%20for%202026.pdf")
_m23=("City of Dallas memo, May 12, 2023","https://dallascityhall.com/government/citymanager/Documents/FY%2022-23%20Memos/1.%20Atmos%20Dallas%20Annual%20Rate%20Review%20Filing%20Update.pdf")
_b25=("City of Dallas staff paper on the 2025 filing","https://dallascityhall.com/government/citymanager/Documents/Council%20Materials/C.%20Atmos%20Dallas%20Annual%20Rate%20Review%20Filing.pdf")
_n="Yearly rate review for customers in Dallas, decided by the city council. It turned down the company's filing and set the lower rates agreed with city staff. "
_no="No new ROE is set in these reviews."
_f=("req_rev","appr_rev")
for _y,_dt,_fd,_r,_g,_x,_l,_u,_k in(
 (2016,"2016-05-11","2016-01-15",7.417758,5.3,"New rates began June 1, 2016. ","City of Dallas Ordinance 30088, May 11, 2016","resolutions/2016/05-11-16/16-0774.pdf",{}),
 (2020,"2020-05-13","2020-01-15",18.3,15.8,"The company agreed to hold back the increase until at least September 1, 2020 because of COVID-19. ","City of Dallas Ordinance 31532, May 13, 2020","resolutions/2020/05-13-20/20-0761.pdf",dict(fsrc={k:_h for k in _f})),
 (2022,"2022-05-25","2022-01-15",15.3,13.3,"New rates began September 1, 2022. ","Dallas City Council minutes, May 25, 2022 (Ordinance 32214)","pdf/CC2022/052522Min.pdf",dict(fsrc=dict({k:_h for k in _f},note=_m23))),
 (2023,"2023-06-14","2023-01-13",20.6,18.2,"New rates began September 1, 2023. ","City of Dallas ordinance, June 14, 2023","resolutions/2023/06-14-23/23-0829.pdf",dict(bill=5.73,bill_note="average home",fsrc=dict(bill=_m23))),
 (2024,"2024-05-22","2024-01-12",47.9,45.1,"","Dallas City Council minutes, May 22, 2024 (Ordinance 32732)","pdf/CC2024/052224Min.pdf",dict(fsrc={k:_h for k in _f})),
 (2025,"2025-05-28","2025-01-15",31.4,27.9,"New rates began June 1, 2025. ","Dallas City Council minutes, May 28, 2025 (Ordinance 33116)","pdf/CC2025/052825Min.pdf",dict(bill=7.83,bill_note="average home",fsrc={k:_b25 for k in _f+("bill","note")})),
 (2026,"2026-05-27","2026-01-15",38.1,34.1,"New rates began June 1, 2026. ","Dallas City Council minutes, May 27, 2026","pdf/CC2026/052726Min.pdf",dict(bill=9.46,bill_note="average home",fsrc={k:_h for k in _f+("bill","note")}))):
    pr("TX","Atmos Energy (Mid-Tex, Dallas)","Atmos Energy","Gas","n/s (Dallas %d rate review)"%_y,_dt,_r,_g,None,None,None,None,"Settled",_n+_x+_no,_l,_c2+_u,"order")
    D[-1].update(filed=_fd,**_k)
_ap="Yearly rate review settled with a group of cities rather than decided by the state. "
_e=" The settlement sets no new ROE."
_wp=("City of Wolfforth, Texas, council papers, Aug 19, 2024","https://mccmeetings.blob.core.usgovcloudapi.net/wolffrthtx-pubu/MEET-Packet-2ea1b118c5ec49dfaf4ca0011b38e222.pdf")
for _y,_dt,_fd,_r,_g,_x,_l,_u,_k in(
 (2021,"2021-12-01","2021-04",None,0.152,"The amount is for the member cities; the company had asked for $903,390 across the whole system. Date is when the new rates began, two months later than first planned.","City of Levelland, Texas, council minutes, August 2021 (Ordinance 1058)","https://www.levellandtexas.org/DocumentCenter/View/4706/1-08-23-21-Minutes",dict(bill=0.07,bill_note="average customer",fsrc=dict(bill=("City of Levelland, Texas, council papers, Aug 23, 2021","https://www.levellandtexas.org/DocumentCenter/View/4674/08-23-21")))),
 (2022,"2022-10-17",None,8.773727,6.72,"The cities' own consultants had recommended $5.48M. Date is the final city vote in Levelland.","City of Levelland, Texas, council minutes, Oct 17, 2022 (Ordinance 1066)","https://ecode360.com/LE6387/document/705964184.pdf",{}),
 (2024,"2024-10-01","2024-04",6.7,4.3,"The review rules cut the ask to $5.8M. Date is when the new rates began.","City of Olton, Texas, Ordinance 0-08-001-2024, Aug 12, 2024","https://ecode360.com/OL6429/laws/LF2148571.pdf",dict(bill=1.27,bill_note="average home",fsrc=dict(req_rev=_wp,bill=_wp,note=_wp)))):
    pr("TX","Atmos Energy (West Texas)","Atmos Energy","Gas","n/s (Atmos West Texas Cities %d rate review)"%_y,_dt,_r,_g,None,None,None,None,"Settled",_ap+_x+_e,_l,_u,"order")
    D[-1].update(filed=_fd,**_k)
_sf=("City of Forney, Texas, staff summary, Sep 5, 2023","https://www.forneytx.gov//AgendaCenter/ViewFile/Item/9680?fileID=15639")
_so=("City of Forney, Texas, ordinance text, Sep 5, 2023","https://www.forneytx.gov/AgendaCenter/ViewFile/Item/9680?fileID=15613")
pr("TX","SiEnergy","NW Natural Holdings","Gas","OS-23-00013504","2023-09-05",9.69,5.5,None,None,None,None,"Settled","Amounts are for the whole system. The company settled with its cities, which adopted the new rates; the date is the vote in Forney. The increase is stated as about $5.5M. The company also agreed not to use yearly add-on increases before its next full rate case. The city papers give no ROE.","City of Forney, Texas, council minutes, Sep 5, 2023 (Ordinance 23-23)","https://www.forneytx.gov//AgendaCenter/ViewFile/Item/9719?fileID=15748","order")
D[-1].update(filed="2023-05-05",fsrc=dict(req_rev=_so,appr_rev=_sf,filed=_so,note=_sf))
LABELS = {"Formula rates and annual adjusters": ["n/s (Dallas %d rate review)"%y for y in (2016,2020,2022,2023,2024,2025,2026)]+["n/s (Atmos West Texas Cities %d rate review)"%y for y in (2021,2022,2024)]}

# Batch 62: Texas gas rate reviews decided by cities: Dallas 2021, Atmos West Texas Cities 2026.
_h=("City of Dallas staff paper on the 2026 filing, with amounts by year","https://dallascityhall.com/government/citymanager/Documents/Council%20Materials/Atmos%20Dallas%20Annual%20Rate%20Review%20Filing%20for%202026.pdf")
pr("TX","Atmos Energy (Mid-Tex, Dallas)","Atmos Energy","Gas","n/s (Dallas 2021 rate review)","2021-06-09",17.04,1.9,None,None,None,None,"Settled","Yearly rate review for customers in Dallas, decided by the city council. It turned down the company's filing and set the lower rates agreed with city staff. No new ROE is set in these reviews.","Dallas City Council minutes, June 9, 2021 (Ordinance 31885)","https://citysecretary2.dallascityhall.com/pdf/CC2021/060921Min.pdf","order")
D[-1].update(filed="2021-01-15",fsrc={k:_h for k in ("req_rev","appr_rev")})
pr("TX","Atmos Energy (West Texas)","Atmos Energy","Gas","n/s (Atmos West Texas Cities 2026 rate review)","2026-10-01",13.3,10.8,None,None,None,None,"Settled","Yearly rate review settled with a group of 68 cities rather than decided by the state. The review rules cut the ask to $11.8M. The approved amount is before revenue-related taxes. Date is when the new rates began; Levelland gave its final vote on Aug 17, 2026. The settlement sets no new ROE.","City of Levelland, Texas, council minutes, Aug 17, 2026 (Ordinance 1120)","https://www.levellandtexas.org/DocumentCenter/View/6980/08-17-26-Minutes","order")
D[-1].update(filed="2026-04",bill=5.17,bill_note="average home")
LABELS = {"Formula rates and annual adjusters": ["n/s (Dallas 2021 rate review)","n/s (Atmos West Texas Cities 2026 rate review)"]}

# Batch 63: gaps found utility by utility: AZ 4 (commission papers that restate the last decision), OK 3 (Oklahoma Natural Gas yearly reviews), MS 1, NM 1.
_rf="https://azcc.gov/docs/default-source/utilities-files/request-for-proposals/"
_aq=("Pinnacle West quarterly report, Q3 2017","https://www.sec.gov/Archives/edgar/data/764622/000076462217000074/pnw-9301710q.htm")
pr("AZ","Arizona Public Service","Pinnacle West Capital","Electric","E-01345A-16-0036","2017-08-15",165.9,94.6,None,10.0,None,55.8,"Settled","The amount leaves out sums moved into base rates from separate charges. The commission approved the settlement 4 to 1 and new rates began Aug 19, 2017. The commission's release gives the request and the bill change; the granted amount, ROE and equity share are from the company's report.","Arizona Corporation Commission release, Aug 16, 2017","https://azcc.gov/docs/default-source/news-release-files/2017/2017-08-16-commission-approves-aps-rate-application.pdf?sfvrsn=49494a6a_2","release")
D[-1].update(filed="2016-06-01",bill=6.0,bill_note="average home",fsrc=dict(date=_aq,filed=_aq,appr_rev=_aq,appr_roe=_aq,appr_eq=_aq))
_t8=("Tucson Electric Power 8-K, Dec 22, 2020","https://www.sec.gov/Archives/edgar/data/100122/000010012220000034/tep-20201222.htm")
pr("AZ","Tucson Electric Power","Fortis","Electric","E-01933A-19-0028","2020-12-22",None,57.91,None,9.15,None,53.08,"Not stated","New rates began Jan 1, 2021. The ROE and overall return are the ones the company reported; a later commission staff paper lists a 9.35% ROE and 7.14% return for the same decision.","Arizona Corporation Commission staff paper, 2022, on Decision No. 77856",_rf+"tep-rate-case-22-0107-rfp.pdf?sfvrsn=173aea92_3","release")
D[-1].update(filed="2019-04",appr_rb=2704.0,rb_basis="original cost",appr_ror=7.04,appr_cod=4.65,fsrc=dict(date=_t8,filed=_t8,appr_roe=_t8,appr_ror=_t8))
pr("AZ","UNS Electric","Fortis","Electric","E-04204A-15-0142","2016-08-18",None,15.1058,None,9.5,None,None,"Not stated","Date is when the new rates began.","Arizona Corporation Commission staff paper, 2022, on Decision No. 75697",_rf+"unse-rfp-(22-0251)-.pdf?sfvrsn=1971ed4f_1","release")
D[-1].update(appr_rb=270.293,rb_basis="original cost",appr_ror=7.22)
pr("AZ","Arizona Electric Power Cooperative","Member-owned cooperative","Electric","E-01773A-21-0298","2023-05-09",None,16.233771,None,None,None,None,"Not stated","A 9.1% increase for a cooperative that supplies power to other cooperatives. Cooperatives have no shareholders, so no ROE is set.","Arizona Corporation Commission staff paper, 2024, on Decision No. 78965",_rf+"aepco-rfp-(24-0220).pdf?sfvrsn=27ed9a67_3","release")
_om="https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/jls-courts/court-clerk/meetings/minutes-commission-meetings/"
_ow="Yearly rate review that sets no new ROE. "
pr("OK","Oklahoma Natural Gas","ONE Gas","Gas","PUD 202000022","2020-06-26",None,9.65,None,None,None,None,"Settled",_ow+"Date is when the new rates began; they were subject to refund until the commission's final order in the weeks after.","Oklahoma Corporation Commission annual report, fiscal year 2020","https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2020-annual-report.pdf","release")
D[-1].update(filed="2020-02-26")
_o22=("ONE Gas 2022 annual report","https://www.sec.gov/Archives/edgar/data/1587732/000158773223000015/ogs-20221231.htm")
pr("OK","Oklahoma Natural Gas","ONE Gas","Gas","PUD 2022-000023","2022-11-29",19.7,19.6,None,None,None,None,"Settled",_ow+"New rates had begun July 13, 2022, subject to refund. The commission's minutes record the 2 to 1 vote; the amounts are from the company's report.","Oklahoma Corporation Commission minutes, Nov 29, 2022",_om+"2022-archive-minutes/2022-november/2022-11-29.pdf","release")
D[-1].update(filed="2022-03",fsrc={k:_o22 for k in ("req_rev","appr_rev","filed")})
_o24=("ONE Gas results release, third quarter 2024","https://www.sec.gov/Archives/edgar/data/1587732/000158773224000058/ogs2024q3earningsrelease.htm")
pr("OK","Oklahoma Natural Gas","ONE Gas","Gas","PUD 2024-000010","2024-08-27",31.8,31.4,None,None,None,None,"Settled",_ow+"New rates had begun in June 2024. The commission's minutes record the vote; the amounts are from the company's release.","Oklahoma Corporation Commission minutes, Aug 27, 2024",_om+"2024-archive-minutes/2024-august/2024-08-27.pdf","release")
D[-1].update(filed="2024-02",fsrc={k:_o24 for k in ("req_rev","appr_rev","filed")})
_ma=("Mississippi PSC meeting agenda, Oct 14, 2021","https://www.psc.ms.gov/sites/default/files/2021-10/AgendaforOct1420201meeting.pdf")
pr("MS","Atmos Energy (Mississippi)","Atmos Energy","Gas","2005-UN-503 (2021 review)","2021-10-14",None,-5.6,None,None,None,None,"Settled","Yearly rate review for the 12 months to March 31, 2021, settled with the state's utility staff. Date is the commission meeting that took up the order adopting the settlement. The papers state no ROE.","Mississippi PSC commissioner newsletter, Oct 13, 2021","https://psc.ms.gov/sites/default/files/2022-01/FromtheDeskOfBB_NaturalGasPricesConcernforConsumers.pdf","release")
D[-1].update(fsrc=dict(date=_ma,note=_ma))
pr("NM","Socorro Electric Cooperative","Member-owned cooperative","Electric","18-00383-UT","2019-09-11",1.249993,0.0,None,None,None,None,"Fully litigated","The commission allowed no overall increase and moved some costs between customer groups. The cooperative did not put the ordered rates into effect; the state supreme court upheld the order in 2024. Cooperatives have no shareholders, so no ROE is set.","New Mexico PRC hearing examiner's report, Jan 12, 2026 (copy hosted by the cooperative)","https://socorroelectric.com/sites/default/files/downloads/your-coop/18-00383-UT-01-12-2026%20-%20CR%20-JB%20-Certification%20of%20Stipulation.pdf","order")
D[-1].update(filed="2018-12-03")
LABELS = {"Formula rates and annual adjusters": ["PUD 202000022","PUD 2022-000023","PUD 2024-000010","2005-UN-503 (2021 review)"]}

# Batch 64: Colorado 2016-2020 (commission newsletters in the state library, commission decision files), Iowa gas 2019.
_nl="https://spl.cde.state.co.us/artemis/regserials/reg711internet/reg711%sinternet.pdf"
_x16=("Xcel Energy 2015 annual report","https://www.sec.gov/Archives/edgar/data/72903/000007290316000123/R42.htm")
_n16=("Colorado PUC newsletter, January 2016",_nl%"201601")
_n18=("Colorado PUC newsletter, January 2018",_nl%"201801")
pr("CO","Public Service Co. of Colorado","Xcel Energy","Gas","15AL-0135G","2016-02-16",109.1,18.7,10.1,9.5,None,None,"Fully litigated","The company asked for increases over three years; the granted amount is the overall base rate increase in the written order. The commission voted on Jan 27, 2016. The requested ROE is for 2015 and 2016 (10.3% for 2017). An interim increase of $40.5 million had begun Oct 1, 2015, subject to refund.","Colorado PUC decision log, Decision C16-0123","https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/2016DecisionsLOG.pdf","release")
D[-1].update(fsrc=dict(req_rev=_n16,req_roe=_n16,note=_n16,appr_rev=_x16,appr_roe=_n18))
pr("CO","Public Service Co. of Colorado","Xcel Energy","Gas","17AL-0363G","2018-08-29",139.0,None,10.0,9.35,55.25,54.6,"Fully litigated","The company asked for increases over three years, not counting $93.9 million of pipeline safety costs it wanted moved into base rates. The commission turned down the three-year plan and used 2016 costs. This decision set the ROE and equity share; it gives no total for the increase. Final rates came later, after a hearing on the 2017 federal tax cut.","Colorado PUC Decision C18-0736-I","https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/2018/C18-0736-I_17AL-0363G.doc","order")
D[-1].update(filed="2017-06-02",appr_ror=7.12,appr_cod=4.42,roe_why="The commission found 9.0% to 10.0% reasonable and chose the lower end, citing the company's low risk and its control over its own spending.",fsrc=dict(req_rev=_n18,req_roe=_n18))
pr("CO","Colorado Natural Gas","Summit Utilities","Gas","18AL-0305G","2018-12-01",3.8,2.98,11.9,10.3,None,None,"Settled","The commission approved the settlement in November 2018; the date is when the new rates began. The ROE had been 10.95%.","Colorado PUC newsletter, January 2019",_nl%"201901","release")
D[-1].update(filed="2018-05-15",fsrc=dict(req_roe=("Colorado PUC newsletter, September 2018",_nl%"201809"),filed=("Colorado PUC Decision C18-0430","https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/2018/C18-0430_18AL-0305G.doc")))
_q1=("Xcel Energy results release, first quarter 2020","https://www.businesswire.com/news/home/20200507005245/en/Xcel-Energy-First-Quarter-2020-Earnings-Report")
_n919=("Colorado PUC newsletter, September 2019",_nl%"201909")
pr("CO","Public Service Co. of Colorado","Xcel Energy","Electric","19AL-0268E","2020-02-25",158.3,34.9,10.35,9.3,None,55.61,"Fully litigated","Date is when the final rates began. The granted amount is the company's estimate from the February 2020 written decision; after its December 2019 vote the commission had estimated $41.5 million. The company had cut its request to $108.3 million during the case. The ROE had been 9.83%.","Colorado PUC newsletter, January 2020",_nl%"202001","release")
D[-1].update(filed="2019-05-20",fsrc=dict(date=_q1,appr_rev=_q1,appr_eq=_q1,req_roe=_n919,filed=_n919))
_q3=("Xcel Energy results release, third quarter 2020","https://www.businesswire.com/news/home/20201029005228/en/Xcel-Energy-Third-Quarter-2020-Earnings-Report")
_n520=("Colorado PUC newsletter, May 2020",_nl%"202005")
pr("CO","Public Service Co. of Colorado","Xcel Energy","Gas","20AL-0049G","2020-11-01",126.7,77.3,9.95,9.2,55.81,55.62,"Settled","The commission approved the settlement in October 2020; the date is when the new rates took effect. Customers' bills changed only from Apr 1, 2021, after the heating season. Amounts leave out pipeline safety costs moved into base rates. The ROE had been 9.35%.","Colorado PUC newsletter, January 2021",_nl%"202101","release")
D[-1].update(bill=3.83,bill_note="typical residential customer",fsrc=dict(req_roe=_n520,req_eq=_q1,appr_eq=_q3))
pr("IA","Interstate Power and Light (gas)","Alliant Energy","Gas","RPU-2019-0002","2019-12-18",21.0,11.8,None,None,None,None,"Settled","The settlement sets no ROE for this case; it caps the ROE at 9.6% if the company uses interim rates in its next one.","Iowa Utilities Board release, Dec 18, 2019","https://iub.iowa.gov/press-release/2019-12-18/iub-issues-decision-alliant-energys-request-increase-natural-gas-rates","release")
D[-1].update(filed="2019-03-01")
LABELS = {"Multi-year rate plan": ["15AL-0135G","17AL-0363G"], "Future test year": ["17AL-0363G"]}

# Batch 65: Indiana: three small gas decisions of 2017-2019 and Anderson's Dec 16, 2026 order (was pending: remove Cause 46397 from pending.py).
_ir="https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/"
_iq="/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file="
pr("IN","Anderson Municipal Light & Power","City of Anderson","Electric","Cause 46397","2026-12-16",12.037433,10.052018,None,None,None,None,"Settled","A 10.5% increase for a city-owned utility, which has no shareholders, so no ROE is set. The commission also approved up to $5.3 million of bonds.","Indiana Utility Regulatory Commission order, Dec 16, 2026","https://www.in.gov/iurc/files/ord_46397_121626.pdf","order")
D[-1].update(filed="2026-04-24")
_ov=("Consumer counselor's settlement testimony, Jun 23, 2017",_ir+"55e45951-4f58-e711-810c-1458d04e9f68"+_iq+"44891_OUCC+Publics+Exhibit+No.+6-S_Settlement+Testimony+of+Heather+R+Poole_062317.pdf")
pr("IN","Ohio Valley Gas","Ohio Valley Gas","Gas","Cause 44891","2017-10-17",3.24596,2.167563,11.1,10.0,None,77.83,"Settled","The commission's 2024 order confirms the day and docket of this decision. The amounts and returns are from the settlement with the state consumer counselor; the rates that took effect follow it. The equity share counts customer deposits and deferred taxes.","Indiana Utility Regulatory Commission order, Nov 6, 2024, on Cause 44891",_ir+"1bb32dd2-5b9c-ef11-8a6a-001dd80bd98a"+_iq+"ord_46011_110624.pdf","order")
D[-1].update(filed="2016-12-15",req_rb=51.716232,appr_rb=51.680466,rb_basis="original cost",req_ror=8.85,appr_ror=7.99,eq_basis="counts customer deposits and deferred taxes",fsrc={k:_ov for k in ("req_rev","appr_rev","req_roe","appr_roe","appr_eq","req_rb","appr_rb","req_ror","appr_ror")})
_cn=("Company compliance filing, Jan 2, 2020",_ir+"99f3caa4-902d-ea11-a98d-001dd800ba25"+_iq+"45214+Community+Natural+Gas+Submission+of+Redline+Compliance+Tariff+and+Revenue+Proof+01022020.pdf")
pr("IN","Community Natural Gas","Community Natural Gas","Gas","Cause 45214","2019-12-18",None,0.616412,None,None,None,None,"Not stated","The commission's later order confirms the day and docket of this decision. The amount is from the new rates the company filed to carry it out, an increase of 14.97%.","Indiana Utility Regulatory Commission order, Apr 21, 2021, on Cause 45214","https://www.in.gov/iurc/files/ord_37488GCA148_042121.pdf","order")
D[-1].update(fsrc=dict(appr_rev=_cn))
_sw=("Consumer counselor's testimony, Dec 2018",_ir+"eda48142-2709-e911-8269-1458d04e1b18"+_iq+"45117+IURC+PUBLIC+EXHIBIT+NO.+1+122118.pdf")
pr("IN","Switzerland County Natural Gas","Switzerland County Natural Gas","Gas","Cause 45117","2019-04-17",0.083699,0.09462,None,9.9,None,67.47,"Fully litigated","The commission allowed slightly more than the company had asked for. The figures are from the state consumer counselor's schedules, which restate the commission's order. The equity share counts customer deposits and deferred taxes.","Indiana consumer counselor testimony, Feb 27, 2026, on the commission's order in Cause 45117",_ir+"16988cf8-f613-f111-8407-001dd80a623a"+_iq+"46335+OUCC+Public+Exhibit+No.+1+Testimony+of+OUCC+Witness+LaCresha+N.+Vaulx_02-27-2026.pdf","release")
D[-1].update(req_rb=0.908098,appr_rb=0.908986,rb_basis="original cost",req_ror=7.42,appr_ror=7.19,appr_cod=4.28,eq_basis="counts customer deposits and deferred taxes",fsrc=dict(req_rev=_sw))
LABELS = {}

# Batch 66: Michigan: Alpena Power 2021 and Northern States Power-Wisconsin electric 2018.
_cub=("Citizens Utility Board of Michigan case page","https://cubofmichigan.org/rate-cases/alpena-power-co-electric-rate-case-u-21045/")
pr("MI","Alpena Power","Alpena Power","Electric","U-21045","2021-12-22",2.27,1.25,11.5,9.85,None,None,"Settled","A typical home using 500 kWh a month pays $3.99 (6.03%) more. The amount and return asked for are from the state's consumer group.","Michigan PSC newsletter, Jan 18, 2022","https://content.govdelivery.com/accounts/MILARA/bulletins/3065cf8","release")
D[-1].update(appr_ror=5.52,fsrc=dict(req_rev=_cub,req_roe=_cub))
pr("MI","Northern States Power-Wisconsin (Michigan)","Xcel Energy","Electric","U-18462","2018-04-12",None,0.3,None,None,None,None,"Settled","The increase is after $513,313 of savings from the 2017 federal tax cut. The commission's 2019 order restates this decision; it gives no ROE.","Michigan PSC order, Apr 18, 2019, on Case U-20313","https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/068t0000004RCkvAAG","order")
D[-1].update(filed="2017-11-17",fsrc=dict(filed=("Michigan PSC order on the 2017 federal tax cut","https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/068t00000016Yn3AAE")))
LABELS = {}

# Batch 67: gaps of 2016-2025 filled from state consumer advocates' and attorney general papers that restate the commission's decision (OH 2, CT, ME 2) and a later commission order (MI).
_dp=("DP&L regulatory note, 2018 annual report","https://www.sec.gov/Archives/edgar/data/27430/000078725019000013/R12.htm")
pr("OH","AES Ohio (formerly Dayton Power and Light)","AES Corp.","Electric","15-1830-EL-AIR","2018-09-26",None,29.8,None,9.999,None,None,"Settled","The state consumer counsel confirms the day and the amount. The return is from the company's annual report.","Ohio Consumers' Counsel filing, 2021, on the commission's order of Sep 26, 2018","https://occ.ohio.gov/sites/default/files/2021-09/AES-Rate-Increase-Objections.pdf","release")
D[-1].update(appr_cod=4.8,fsrc=dict(appr_roe=_dp,appr_cod=_dp))
_ve=("Vectren report to investors, Jan 2019","https://www.sec.gov/Archives/edgar/data/1130310/000119312519218597/d780368d8k.htm")
pr("OH","CenterPoint Energy Ohio (formerly Vectren Energy Delivery of Ohio)","CenterPoint Energy","Gas","18-0298-GA-AIR","2019-08-28",34.0,22.7,None,None,None,None,"Partly settled","The state consumer counsel confirms the day, the 7.48% overall return and an increase of about $23M; the closer figure is the company's. The settlement was not signed by everyone. No ROE was stated.","Ohio Consumers' Counsel, Apr 2025, on the commission's order of Aug 28, 2019","https://www.occ.ohio.gov/media/923","release")
D[-1].update(filed="2018-03-30",appr_rb=622.0,appr_ror=7.48,fsrc=dict(req_rev=_ve,appr_rev=_ve,appr_rb=_ve,filed=_ve))
_cn=("Avangrid quarterly report, Sep 30, 2018","https://www.sec.gov/Archives/edgar/data/1634997/000163499718000029/avangrid2018q310-q.htm")
pr("CT","Connecticut Natural Gas","Avangrid","Gas","18-05-16","2018-12-19",16.6,9.9,None,9.3,None,None,"Settled","Amounts are for 2019, from the company. The settlement added $4.6M in 2020 and $5.2M in 2021; the company had asked for $10.1M and $1.1M. The state attorney general confirms the day and the ROE.","Connecticut attorney general brief, 2024, on the commission's decision of Dec 19, 2018","https://portal.ct.gov/-/media/ag/press_releases/2024/23-11-02-ag-brief-cng-final.pdf","release")
D[-1].update(filed="2018-06-29",fsrc=dict(req_rev=_cn,appr_rev=_cn,filed=_cn))
pr("ME","Versant Power","Enmax","Electric","2020-00316","2021-11-01",22.2,15.7,None,None,None,None,"Not stated","About 17.8%, against 25.4% asked. The commission's final order came in October 2021; the date shown is the day new rates began. The report gives no ROE.","Maine Public Advocate annual report, 2021-22","https://lldc.mainelegislature.org/Open/Rpts/hd2767_m24m22_2021_22.pdf","release")
D[-1].update(filed="2021-01")
pr("ME","Versant Power","Enmax","Electric","2023-00336","2025-03-13",35.5,32.0,None,None,None,None,"Not stated","About 23%, from Apr 1, 2025. The company added $2M to its request in August 2024. The report gives no ROE.","Maine Public Advocate annual report, 2024-25","https://lldc.mainelegislature.org/Open/Rpts/hd2767_m24m22_2024_25.pdf","release")
D[-1].update(filed="2024-03")
_ce=("Consumers Energy quarterly report, Mar 31, 2016","https://www.sec.gov/Archives/edgar/data/811156/000110465916114973/a16-6613_110q.htm")
pr("MI","Consumers Energy","CMS Energy","Gas","U-17882","2016-04-21",85.0,40.0,10.7,None,None,None,"Settled","The commission's 2017 order confirms the day and the settlement. The amounts are from the company. No ROE was stated.","Michigan PSC order, Jul 31, 2017, on Case U-18124","https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/068t0000001UUAgAAO","order")
D[-1].update(filed="2015-07",fsrc=dict(req_rev=_ce,appr_rev=_ce,req_roe=_ce,filed=_ce))
LABELS = {"Multi-year rate plan": ["18-05-16"]}

# Batch 68: Arkansas 2016 (Entergy, SourceGas now Black Hills), Kansas City Power & Light in Kansas 2017.
_qr=("Arkansas PSC quarterly rate case report, Mar 31, 2016","https://media.ark.org/psc/QR_03-31-16.pdf")
_etr=("Entergy quarterly report, Mar 31, 2016","https://www.sec.gov/Archives/edgar/data/7323/000006598416000539/R11.htm")
_bkh=("Black Hills filing on the SourceGas purchase, 2016","https://www.sec.gov/Archives/edgar/data/1130464/000110465916106346/a16-6696_2ex99d1.htm")
pr("AR","Entergy Arkansas","Entergy","Electric","15-015-U","2016-02-23",268.462995,None,10.2,9.75,None,None,"Settled","The commission accepted the settlement with changes; new rates began Feb 24, 2016. Entergy says the settlement was for about $225 million and the commission took $5 million off; no source read states the final total. The returns on equity come from Entergy's report.",_qr[0],_qr[1],"release")
D[-1].update(filed="2015-04-24",fsrc=dict(req_roe=_etr,appr_roe=_etr,note=_etr))
pr("AR","Black Hills Energy (Arkansas gas)","Black Hills Corp.","Gas","15-011-U","2016-01-28",17.275386,8.0,None,None,None,None,"Settled","Filed as SourceGas Arkansas, before Black Hills bought it. The commission approved the settlement as modified; the attorney general did not sign it. The $8.0 million is from the company, which puts its request at about $12.6 million and the approval of the revised settlement at Feb 4, 2016.",_qr[0],_qr[1],"release")
D[-1].update(filed="2015-04-01",fsrc=dict(appr_rev=_bkh,note=_bkh))
pr("KS","Evergy Kansas Metro","Evergy","Electric","17-KCPE-201-RTS","2017-06-28",None,-3.557588,None,None,None,None,"Not stated","Filed as Kansas City Power & Light, which asked for a cut of 0.5%. The date is the day the new rates began.","Kansas Citizens' Utility Ratepayer Board, KCP&L rate history","https://curb.kansas.gov/kcpl_rate_increase_2007_to_2019.pdf","release")
_cn=("Kansas Citizens' Utility Ratepayer Board newsletter, Jan 2017","https://curb.kansas.gov/CURBnews_1701.pdf")
D[-1].update(filed="2016-11-09",fsrc=dict(filed=_cn,note=_cn))
LABELS = {}

# Batch 69: Arkansas cooperative supplier 2024 and 2025; Georgia: Atlanta Gas Light 2017, 2021, 2022 reviews, Georgia Power Vogtle 2021 and 2023; Florida 2018-2019 base rate steps for new plants.
_ar="https://psc.ga.gov/site/downloads/annual_reports/%d_GAPSC_Annual_Report.pdf"
_co="Arkansas Electric Cooperative Corporation"
pr("AR",_co,_co,"Electric","23-072-U","2024-03-04",63.8,None,None,None,None,None,"Not stated","Wholesale supplier owned by its member cooperatives, so there is no ROE. Order No. 6 approved the application, which asked for 5% more. The commission's report does not restate the dollar amount granted.","Arkansas PSC quarterly rate case report, Mar 31, 2024","https://media.ark.org/psc/QR_03-31-24.pdf","release")
D[-1].update(filed="2023-12-05")
pr("AR",_co,_co,"Electric","24-069-U","2025-03-07",28.9,None,None,None,None,None,"Not stated","Wholesale supplier owned by its member cooperatives, so there is no ROE. Order No. 5 approved the application, which asked for 3% more. The commission's report does not restate the dollar amount granted.","Arkansas PSC quarterly rate case report, Mar 31, 2025","https://media.ark.org/psc/QR_03-31-25.pdf","release")
D[-1].update(filed="2024-12-10")
_h="Southern Company"
_r17=("Georgia PSC annual report 2017",_ar%2017)
pr("GA","Atlanta Gas Light",_h,"Gas","40828 (2017 review)","2017-02-21",20.370018,None,None,None,None,None,"Settled","First yearly review under a formula, set up by the same settlement. No new ROE is stated and the amount granted is not restated.","Georgia PSC staff paper, Dec 16, 2025","https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/224900/106129","order")
D[-1].update(filed="2016-12-01",fsrc=dict(req_rev=_r17,filed=_r17))
pr("GA","Atlanta Gas Light",_h,"Gas","42315 (2021 review)","2021-01-01",37.6,None,None,None,None,None,"Not stated","Yearly formula review. The ask is held to a 5% yearly limit. The date is the day the new rates began; the report does not restate the amount granted.","Georgia PSC annual report 2020",_ar%2020,"release")
D[-1].update(filed="2020-07-01")
_g=("Atlanta Gas Light annual report to the Georgia PSC, 2021","https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/189578/71391")
pr("GA","Atlanta Gas Light",_h,"Gas","42315 (2022 review)","2021-11-18",None,41.672336,None,None,None,None,"Settled","Yearly formula review, after a 10% cut agreed with commission staff. The company puts the increase at $43 million, effective Jan 1, 2022.","Georgia PSC annual report 2021",_ar%2021,"release")
D[-1].update(filed="2021-07",fsrc=dict(date=_g,note=_g))
_a=("Georgia Power filing, Jun 15, 2021","https://www.sec.gov/Archives/edgar/data/92122/000009212221000059/so-20210615.htm")
_b=("Georgia Power filing, Oct 13, 2021","https://www.sec.gov/Archives/edgar/data/92122/000009212221000085/so-20211013.htm")
pr("GA","Georgia Power",_h,"Electric","43838","2021-11-02",369.0,302.0,None,None,None,None,"Settled","Adds the Vogtle Unit 3 nuclear plant and shared facilities to base rates, starting the month after the unit entered service. The dollar amounts are from the company.","Georgia PSC annual report 2021",_ar%2021,"release")
D[-1].update(filed="2021-06-15",fsrc=dict(req_rev=_a,appr_rev=_b,note=_b))
_v=("Georgia Power filing, Dec 19, 2023","https://www.sec.gov/Archives/edgar/data/92122/000009212223000108/so-20231219.htm")
pr("GA","Georgia Power",_h,"Electric","29849 (Vogtle Units 3 and 4)","2023-12-19",None,729.0,None,None,None,None,"Settled","Unanimous vote on the remaining costs of the Vogtle Units 3 and 4 nuclear plant, with the share customers pay capped at $7.562 billion. The yearly increase is from the company and starts the month after Unit 4 enters service.","Georgia PSC release, Dec 19, 2023","https://psc.ga.gov/site/assets/files/7846/media_advisory_12_19_23_vogtle_prudency_agreement.pdf","release")
D[-1].update(filed="2023-08-30",fsrc=dict(appr_rev=_v,note=_v,filed=("Georgia PSC annual report 2023",_ar%2023)))
_fl="https://www.floridapsc.com/pscfiles/website-files/PDF/Agendas/archive/"
_t=("Florida PSC staff paper, Aug 2020 (true-up of the first two steps)",_fl+"200818cc/20081807.html")
_d=("Florida PSC staff paper, Nov 2020 (fourth step)",_fl+"201103cc/20110303.html")
pr("FL","Tampa Electric","Emera","Electric","20170260-EI","2018-06-05",None,24.245,None,None,None,None,"Not stated","First of the base rate steps for new solar plants under the 2017 settlement (Payne Creek and Balm), effective Sep 1, 2018. The step sets no new ROE.",*_t,"release")
D[-1].update(fsrc=dict(date=_d,note=_d))
pr("FL","Tampa Electric","Emera","Electric","20180133-EI","2018-12-07",None,46.045,None,None,None,None,"Not stated","Second of the base rate steps for new solar plants under the 2017 settlement (five plants), effective Jan 1, 2019. The step sets no new ROE.",*_t,"release")
D[-1].update(fsrc=dict(date=_d,note=_d))
pr("FL","Tampa Electric","Emera","Electric","20190136-EI","2019-11-12",26.596,26.596,None,None,None,None,"Not stated","Third of the base rate steps for new solar plants under the 2017 settlement (Wimauma and Little Manatee River). A state tax cut then lowered it to $26.452M. The step sets no new ROE.","Florida PSC staff paper, Sep 30, 2021",_fl+"211012cc/21101205.html","release")
D[-1].update(fsrc=dict(req_rev=("Hearing record in the case, 2019","https://www.psc.state.fl.us/library/filings/2019/09622-2019/09622-2019.pdf")))
_c=("Florida PSC staff paper, Oct 2018",_fl+"181030cc/18103007.html")
pr("FL","Duke Energy Florida","Duke Energy","Electric","20180084-EI","2018-07-25",200.488588,200.488588,None,None,None,None,"Not stated","Adds the Citrus gas power plant to base rates in two steps, Oct and Dec 2018, as the 2017 settlement allowed. The amount is from the commission staff's recommendation; the order approved adding the plant to base rates.","Florida PSC staff paper, Jul 2018",_fl+"180710cc/18071005.html","release")
D[-1].update(fsrc=dict(date=_c,note=_c))
LABELS = {"Formula rates and annual adjusters":["40828 (2017 review)","42315 (2021 review)","42315 (2022 review)"]}

# Batch 70: Florida: Florida City Gas (Dec 1, 2026) and base rate steps for new plants, Duke Energy Florida and Tampa Electric, 2016 to 2026.
_fl="https://www.floridapsc.com/pscfiles/website-files/PDF/Agendas/archive/"
_o="https://floridapsc.com/library/Orders/"
_rec=("Florida PSC staff recommendation, Dec 1, 2026",_fl+"261201cc/26120101.html")
pr("FL","Florida City Gas","Chesapeake Utilities","Gas","20260026-GU","2026-12-01",46.870932,29.770825,11.25,10.5,50.14,50.14,"Fully litigated","The commission approved $46.2M in total: $29.8M of new revenue plus $16.4M moved from an existing pipe safety surcharge into base rates. The ask of $46.9M is on the same basis as the $29.8M. The ROE, equity ratio, rate base and overall return are those in the commission staff's recommendation, before the final order is published. New rates start January 2027.","Florida PSC staff paper, Dec 10, 2026",_fl+"261215cc/26121501.html","release")
D[-1].update(filed="2026-04-20",req_rb=742.412956,appr_rb=701.147491,req_ror=8.31,appr_ror=7.37,appr_cod=5.15,eq_basis="investor sources",bill=10.45,bill_note="residential customer using 20 therms a month",
 fsrc=dict(req_rev=_rec,req_roe=_rec,appr_roe=_rec,req_eq=_rec,appr_eq=_rec,req_rb=_rec,appr_rb=_rec,req_ror=_rec,appr_ror=_rec,appr_cod=_rec))
_s="Base rate step for one plant, not a full rate case. "
_ss="Base rate step for new solar plants, not a full rate case. "
_u="Duke Energy Florida"; _h="Duke Energy"
_nd="Not stated"
pr("FL",_u,_h,"Electric","160178-EI","2016-11-21",47.982181,47.836801,None,None,None,None,_nd,_s+"Covers the purchase of the Osprey gas power plant, as the 2013 settlement allowed. The step sets no new ROE.","Florida PSC order PSC-16-0521-TRF-EI",_o+"2016/08906-2016.pdf","order")
D[-1].update(filed="2016-08-02",bill=1.41,bill_note="residential customer using 1,000 kWh a month, before gross receipts tax")
pr("FL",_u,_h,"Electric","170030-EI","2017-03-28",19.363385,19.33556,None,None,None,None,_nd,_s+"Covers new chillers at the Hines gas power plant, as the 2013 settlement allowed. The step sets no new ROE.","Florida PSC order PSC-17-0114-TRF-EI",_o+"2017/03866-2017.pdf","order")
D[-1].update(appr_rb=135.234,bill=0.56,bill_note="residential customer using 1,000 kWh a month, before gross receipts tax")
_wk=("Florida PSC summary of orders, Nov 14 to 18, 2016","https://floridapsc.com/pscfiles/website-files/PDF/Dockets/WeeklyReport/sum--nov_14_2016-nov_18_2016.pdf")
pr("FL","Tampa Electric","Emera","Electric","160204-EI","2016-11-18",110.0,110.0,None,None,None,None,_nd,_s+"Covers the Polk plant conversion, the last increase set by the 2013 rate case settlement, from January 2017 or when the plant entered service if later. The step sets no new ROE.","Florida PSC staff paper, Oct 20, 2016",_fl+"161101cc/16110109.html","release")
D[-1].update(filed="2016-09-07",bill=6.68,bill_note="base rate part of the bill, residential customer using 1,000 kWh a month",fsrc=dict(date=_wk))
_p21=("Florida PSC staff paper, Feb 2021",_fl+"210202cc/21020202.html")
_n1=("Daily Energy Insider, Apr 5, 2019","https://dailyenergyinsider.com/news/18619-florida-public-service-commission-approves-cost-recovery-for-two-duke-energy-florida-solar-projects/")
_n2=("Daily Energy Insider, Jul 11, 2019","https://dailyenergyinsider.com/news/20390-florida-public-service-commission-approves-cost-recovery-for-three-duke-energy-florida-solar-projects/")
pr("FL",_u,_h,"Electric","20180149-EI","2019-04-30",29.2,None,None,None,None,None,_nd,_ss+"First step under the 2017 settlement (Hamilton and Columbia). The commission's paper does not restate the amount.",*_p21,"release")
D[-1].update(fsrc=dict(req_rev=_n1))
pr("FL",_u,_h,"Electric","20190072-EI","2019-07-22",32.0,None,None,None,None,None,_nd,_ss+"Second step under the 2017 settlement (Trenton, Lake Placid and DeBary). The commission's paper does not restate the amount.",*_p21,"release")
D[-1].update(fsrc=dict(req_rev=_n2))
_ty=("Duke Energy Florida answers to Florida PSC staff, May 6, 2026","https://floridapsc.com/library/FILINGS/2026/02631-2026/02631-2026.pdf")
pr("FL",_u,_h,"Electric","20200245-EI","2021-02-22",62.543,62.543,None,None,None,None,_nd,_ss+"Third and last step under the 2017 settlement (five plants). The amount is from the commission staff's recommendation; the order day is from the company's list of approved plants.",*_p21,"release")
D[-1].update(filed="2020-05-29",fsrc=dict(date=_ty,note=_ty))
pr("FL","Tampa Electric","Emera","Electric","20200064-EI","2020-11-20",None,7.534,None,None,None,None,_nd,_ss+"Fourth and last step under the 2017 settlement (part of the Durrance plant). The step sets no new ROE.","Florida PSC order PSC-2020-0448-TRF-EI",_o+"2020/12614-2020.pdf","order")
D[-1].update(filed="2020-07-31")
pr("FL",_u,_h,"Electric","20250034-EI","2025-06-18",73.3,73.3,None,None,None,None,_nd,_ss+"First step under the 2024 settlement (Sundance, Rattler, Half Moon and Bailey Mill), phased in as each plant enters service. The step sets no new ROE.","Florida PSC order PSC-2025-0212-PAA-EI","https://www.floridapsc.com/pscfiles/library/filings/2025/04652-2025/04652-2025.pdf","order")
D[-1].update(filed="2025-02-21",appr_rb=498.4)
pr("FL",_u,_h,"Electric","20250134-EI","2026-03-18",53.0,53.0,None,None,None,None,_nd,_ss+"Second step under the 2024 settlement (Jumper Creek, Turnpike, Lonesome Camp and Banner), phased in as each plant enters service. The amount is from the commission staff's recommendation; the order day is from the company's list of approved plants.","Florida PSC staff paper, Mar 2026",_fl+"260303cc/26030304.html","release")
D[-1].update(filed="2025-11-06",appr_rb=573.2,fsrc=dict(date=_ty,note=_ty))
LABELS = {}

# Batch 71: Oklahoma: Public Service Co. of Oklahoma 2018, Empire District Electric 2019. Indiana: NIPSCO electric 2016, Crawfordsville 2016.
_ar="https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY%d-annual-report.pdf"
_f=("Public Utilities Fortnightly, on the commission's order","http://spark.fortnightly.com/regulatory-decisions/oklahoma-recognizes-post-test-year-payments-spp")
pr("OK","Public Service Co. of Oklahoma","American Electric Power","Electric","PUD 201700151","2018-01-31",156.0,76.6,10.0,9.3,None,None,"Fully litigated","The commission raised the ROE to 9.3% from the 9.0% its judge had recommended. The commission's annual report gives the increase as nearly $76.6 million and dates the order Feb 28, 2018; the trade press report on Order No. 672864 dates it Jan 31, 2018.","Oklahoma Corporation Commission annual report, fiscal 2018",_ar%2018,"release")
D[-1].update(filed="2017-06-30",fsrc=dict(date=_f,req_roe=_f,appr_roe=_f,note=_f))
_t=("Liberty-Empire Oklahoma tariff sheet 9","https://central.libertyutilities.com/uploads/OK_9_LS%2001-2024.pdf")
pr("OK","Empire District Electric (Liberty, Oklahoma)","Algonquin Power & Utilities","Electric","PUD 201800133","2019-10-09",2.3,None,10.2,None,None,None,"Settled","The commission adopted a settlement reached by all parties. The date is the day the new rates began under Order No. 703403. The commission's report does not restate the amount granted.","Oklahoma Corporation Commission annual report, fiscal 2019",_ar%2019,"release")
D[-1].update(filed="2019-03-29",fsrc=dict(date=_t))
_iu="https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/"
_it="/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file="
_se=("NIPSCO settlement testimony, Mar 4, 2016","http://www.indianadg.net/wp-content/uploads/2015/10/44688-NIPSCO-Settlement-Testimony-by-Frank-Shambo_2016-03-04.pdf")
_fs=("Indiana consumer counselor fact sheet, Dec 14, 2015","https://www.in.gov/oucc/files/NIPSCO_PFH_FS_12-14-15.pdf")
_ca=("Indiana Court of Appeals opinion, Apr 19, 2017",_iu+"d35a3499-0126-e711-8102-1458d04e2f50"+_it+"2017-04-19+COA+order+re+CAC+v+NIPSCO+44688.pdf")
pr("IN","NIPSCO","NiSource","Electric","Cause 44688","2016-07-18",126.6,72.5,None,9.975,None,47.42,"Settled","The commission approved the settlement without changes. The state consumer counselor puts the cut to the original request at $54 million. The figures are from the settlement; investor money alone gives an equity share of 58.44%. New rates began Sep 29, 2016.","Indiana Utility Regulatory Commission order, Dec 4, 2019 (Cause 45159)",_iu+"ac4c36e7-ae16-ea11-a997-001dd800b582"+_it+"45159%20ORDER%2020191204101716836.pdf","order")
D[-1].update(filed="2015-10-01",appr_ror=6.74,appr_rb=3221.417882,eq_basis="share of all capital",rb_basis="original cost",
 fsrc=dict(req_rev=_fs,appr_rev=_se,appr_roe=_se,appr_eq=_se,appr_ror=_se,appr_rb=_se,outcome=_ca,note=_ca))
_go=("Utility testimony, Sep 9, 2020 (Cause 45420)",_iu+"2932d11d-58a5-ec11-b3fe-001dd80227e3"+_it+"45420+PETITIONER+EXHIBIT+NO+1+021621.pdf")
pr("IN","Crawfordsville Electric Light & Power","City of Crawfordsville","Electric","Cause 44684","2016-04-13",None,None,None,None,None,None,"Settled","City-owned utility, so no ROE is set. The increase was 10.77%, against 11.77% asked; the papers do not give it in dollars. An error in the rate design later left the utility short of the approved revenue.","Indiana consumer counselor testimony, Dec 23, 2020 (Cause 45420)",_iu+"021904b7-58a5-ec11-b3fe-001dd80227e3"+_it+"45420+PUBLIC+EXHIBIT+NO+3+021621.pdf","release")
D[-1].update(fsrc=dict(note=_go))
LABELS = {}

# Batch 72: Louisiana cooperatives, Dec 2024 (more rows to come from the commission's bulletins).
_lp="https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
_b39=("LPSC bulletin, Dec 20, 2024",_lp+"dMnzFgSed70%3D","release")
pr("LA","Washington-St. Tammany Electric Cooperative","Member-owned cooperative","Electric","U-37196","2024-12-10",None,2.253469,None,None,None,None,"Not stated","Yearly formula rate review for 2023.",*_b39)
pr("LA","Dixie Electric Membership Corporation (DEMCO)","Member-owned cooperative","Electric","U-37211","2024-12-10",None,8.381769,None,None,None,None,"Not stated","Yearly formula rate review for 2023.",*_b39)
_sl=("SLEMCO testimony, Dec 27, 2023",_lp+"+Tu9YRCytQM%3D")
pr("LA","Southwest Louisiana Electric Membership Corporation (SLEMCO)","Member-owned cooperative","Electric","U-37087","2024-12-13",13.28,None,None,None,None,None,"Settled","The commission accepted an uncontested settlement that raised base rates. Its bulletin does not give the amount.",*_b39)
D[-1].update(filed="2023-12-28",fsrc=dict(req_rev=_sl,filed=("SLEMCO application, Dec 28, 2023",_lp+"t8g7BltTQ+Y%3D")))
LABELS = {"Formula rates and annual adjusters": ["U-37196", "U-37211"]}

# Batch 73: Louisiana 2025-2026: cooperatives, Delta North, Evangeline Gas (from commission minutes and bulletins).
_lp="https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId="
_co="Member-owned cooperative"
_ma=("LPSC minutes, Apr 16, 2025","https://lpsc.louisiana.gov/docs/minutes/April-16-2025-Minutes.pdf","release")
pr("LA","Jefferson Davis Electric Cooperative",_co,"Electric","U-37222","2025-04-16",7.192467,None,None,None,None,None,"Settled","The commission approved a joint settlement on rates, a formula rate plan and a storm rider. The minutes do not give the amount. The date is the commission vote.",*_ma)
D[-1].update(filed="2024-05",fsrc=dict(req_rev=("Utility testimony, May 2024",_lp+"kuAn%2F0lNE7g%3D"),filed=("Utility testimony, May 2024",_lp+"kuAn%2F0lNE7g%3D")))
pr("LA","Northeast Louisiana Power Cooperative",_co,"Electric","U-36992","2025-04-16",3.757404,None,None,None,None,None,"Settled","The commission accepted an uncontested settlement. The minutes do not give the amount. The date is the commission vote.",*_ma)
D[-1].update(filed="2023-09-29",fsrc=dict(req_rev=("Utility application (U-36992)",_lp+"4GAQXPA+Ueg%3D"),filed=("Notice in docket U-36992, Oct 2023",_lp+"2CojUaN4nFg%3D")))
pr("LA","Delta North Louisiana Gas","Delta Utilities","Gas","U-37741","2026-07-17",6.3,None,None,None,None,None,"Not stated","Yearly review under the rate stabilization plan. Rates were adjusted to earn the 9.95% midpoint ROE, which did not change. The bulletin does not give the amount. The amount asked is approximate.","LPSC bulletin, Jul 31, 2026",_lp+"rjXDxSNamMc%3D","release")
_dn=("Delta North yearly filing, Oct 1, 2025",_lp+"g3KrIjibOow%3D")
D[-1].update(filed="2025-10-01",fsrc=dict(req_rev=_dn,filed=_dn))
pr("LA","Evangeline Gas","","Gas","U-37763","2026-07-09",0.421649,None,None,None,None,None,"Settled","The commission accepted an uncontested settlement that raised rates. Its bulletin does not give the amount.","LPSC bulletin, Jul 17, 2026",_lp+"8Er0Z6REL+g%3D","release")
D[-1].update(fsrc=dict(req_rev=("Evangeline Gas testimony",_lp+"iTsN1GhctoM%3D")))
_o26=("LPSC bulletin, Oct 23, 2026",_lp+"Fzot68OoV3k%3D","release")
pr("LA","Claiborne Electric Cooperative",_co,"Electric","U-37859","2026-10-14",None,0.0,None,None,None,None,"Not stated","Yearly formula rate review for 2025. The commission recognized no change in rates.",*_o26)
pr("LA","Washington-St. Tammany Electric Cooperative",_co,"Electric","U-37927","2026-10-12",None,0.0,None,None,None,None,"Not stated","Yearly formula rate review for 2025. No rate change was necessary.",*_o26)
LABELS = {"Formula rates and annual adjusters": ["U-37222", "U-37741", "U-37859", "U-37927"]}

# Batch 74: gaps found by comparing each state's list with known cases: MI Consumers gas 2022, KY Jackson Purchase + Jackson Energy 2019, AR OG&E 2021.
_cd=("Consumers Energy summary of the settlement approval, Jul 2022","https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/07/U21148_Investor_Summary_Settlement_Approval.pdf")
pr("MI","Consumers Energy","CMS Energy","Gas","U-21148","2022-07-07",278.0,170.0,None,9.9,None,50.75,"Settled","The request was cut to $233M during the case. New rates began Oct 1, 2022. The equity share is the company's financial basis; in the table used for rates it is 41.68%.","MPSC Spotlight newsletter, Jul 2022","https://content.govdelivery.com/accounts/MILARA/bulletins/324f99d","release")
D[-1].update(filed="2021-12-01",appr_rb=9170.0,appr_ror=5.64,bill=6.98,bill_note="typical residential customer using 100 Ccf a month",
 fsrc={k:_cd for k in ("req_rev","appr_roe","appr_eq","appr_rb","appr_ror","filed","note")})
_kk="https://psc.ky.gov/pscscf/2019%20Cases/"
pr("KY","Jackson Purchase Energy","Member-owned cooperative","Electric","2019-00053","2019-06-20",1.325207,1.308142,None,None,None,None,"Fully litigated","The target is an interest coverage ratio (TIER) of 2.00, not an ROE. The fixed charge for homes rose from $12.45 to $16.40 a month.","Kentucky PSC order, Jun 20, 2019",_kk+"2019-00053//20190620_PSC_ORDER.pdf","order")
D[-1].update(filed="2019-03-29",req_rb=100.55406,appr_rb=95.977068,bill=3.95,bill_note="average residential customer using 1,134 kWh a month")
pr("KY","Jackson Energy Cooperative","Member-owned cooperative","Electric","2019-00066","2019-06-10",0.0,0.0,None,None,None,None,"Fully litigated","The cooperative asked only to change its rate design, with no change in total revenue. The fixed charge for homes rose from $16.44 to $24.00 a month and the energy price fell.","Kentucky PSC order, Jun 10, 2019",_kk+"2019-00066/20190610_PSC_ORDER.pdf","order")
D[-1].update(filed="2019-03-28")
pr("AR","Oklahoma Gas and Electric (Arkansas)","OGE Energy","Electric","18-046-FR (2020 filing)","2021-03-09",10.278133,6.679386,None,None,None,None,"Partly settled","Yearly formula rate review. The commission approved a settlement that not every party joined. A 4% yearly cap on revenue changes limited the increase.","Arkansas PSC Order No. 15, Mar 9, 2021 (copy on OG&E's site)","https://ogeenergy.gcs-web.com/static-files/c4051958-64bd-482b-a85e-24898c26ad43","order")
LABELS = {"Formula rates and annual adjusters": ["18-046-FR (2020 filing)"]}

# Batch 75: WA Cascade Natural Gas 2018 (order link found on the UTC docket page).
_ca="https://apiproxy.utc.wa.gov/cases/GetDocument?docID=%d&year=2017&docketNumber=170929"
_cs=("Settlement approved in the order (Appendix A)",_ca%1258)
pr("WA","Cascade Natural Gas","MDU Resources","Gas","UG-170929","2018-07-20",5.9,-2.919365,9.9,9.4,50.0,49.0,"Partly settled","The settlement raised revenue by $750,000 before the 2018 federal tax cut and lowered it by $2.9M after. With refunds of past tax collections, customers' yearly cost falls by about $5.4M (2.6%). The commission decided one open tax question itself: $1.6M collected from January to July 2018 goes back to customers. New rates from Aug 1, 2018.","Washington UTC Order 06, UG-170929, Jul 20, 2018",_ca%1259,"order")
D[-1].update(filed="2017-08-31",appr_rb=280.726628,req_ror=7.6,appr_ror=7.31,req_cod=5.295,appr_cod=5.295,fsrc={"appr_rev":_cs})
LABELS = {}

# Batch 76: NM El Paso Electric 2016 (commission hearing examiner's paper in PNM's case confirms day and ROE; $ from the company's report).
_eq=("El Paso Electric quarterly report (10-Q), Sep 30, 2016","https://www.sec.gov/Archives/edgar/data/31978/000003197816000112/a2016september10q.htm")
pr("NM","El Paso Electric (New Mexico)","Infrastructure Investments Fund","Electric","15-00127-UT","2016-06-08",8.6,1.1,9.95,9.48,None,None,"Fully litigated","The request was later cut to about $6.4M. The commission took the middle of the reasonable range for the ROE, below the 9.6% its hearing examiner had recommended. New rates from Jul 1, 2016. The commission paper linked here confirms the day and the ROE; the dollar amounts come from the company's report.","New Mexico PRC hearing examiner's decision of Aug 4, 2016 in PNM's case 15-00261-UT (copy on PNM's site)","https://www.txnmenergy.com/~/media/Files/P/PNM-Resources/rates-and-filings/Prior%20Years/15-00261-UT%20Recommended%20Decision.pdf","release")
D[-1].update(filed="2015-05-11",fsrc={k:_eq for k in ("req_rev","appr_rev","filed","note")})
LABELS = {}

# ---- new rows go above this line ----
# Apply stated bill impacts to rows added after the BILL dict (kept as marker)
