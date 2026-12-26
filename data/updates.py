"""Field updates to existing decision rows.
Each entry: dict(key=(state, service, docket, date), set={field: value}, fsrc={field: (source label, url)}, was={field: old value}).
"was" is only given when an already-filled value is corrected. The build stops if a key matches no row or more than one,
or if a "was" value does not match the row.
Fields: req_rb, appr_rb, rb_basis, req_ror, appr_ror, req_cod, appr_cod, eq_basis, filed (YYYY-MM-DD or YYYY-MM), roe_why,
plus the existing req_roe, appr_roe, req_eq, appr_eq."""
UPD = []
# Updates to existing decisions, collected Dec 22, 2026. Fields were blank before; nothing here overwrites a value.
# Figures with no fsrc come from the row's own source.
# Where two rows share a key, 'utility' tells them apart.
UPD += [{'key': ('NY', 'Electric', '25-E-0072', '2026-01-22'),
  'set': {'filed': '2025-01-31', 'req_roe': 10.1, 'appr_eq': 48.0, 'appr_rb': 32935, 'rb_basis': 'average, first year of three', 'appr_ror': 6.98, 'appr_cod': 4.78},
  'fsrc': {'filed': ('NY DPS electric rate case summary, Jan 2026', 'https://dps.ny.gov/system/files/documents/2026/01/con-edison-electric-rate-case-summary.pdf'),
           'req_roe': ('NY DPS electric rate case summary, Jan 2026', 'https://dps.ny.gov/system/files/documents/2026/01/con-edison-electric-rate-case-summary.pdf'),
           'appr_eq': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_rb': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'rb_basis': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_ror': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_cod': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm')}},
 {'key': ('NY', 'Gas', '25-G-0073', '2026-01-22'),
  'set': {'filed': '2025-01-31', 'req_roe': 10.1, 'appr_eq': 48.0, 'appr_rb': 11485, 'rb_basis': 'average, first year of three', 'appr_ror': 6.98, 'appr_cod': 4.78},
  'fsrc': {'filed': ('NY DPS gas rate case summary, Jan 2026', 'https://dps.ny.gov/system/files/documents/2026/01/con-edison-gas-rate-case-summary.pdf'),
           'req_roe': ('NY DPS gas rate case summary, Jan 2026', 'https://dps.ny.gov/system/files/documents/2026/01/con-edison-gas-rate-case-summary.pdf'),
           'appr_eq': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_rb': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'rb_basis': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_ror': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm'),
           'appr_cod': ('Consolidated Edison SEC filing, rate plan table, 2026', 'https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/R23.htm')}},
 {'key': ('NY', 'Electric', '24-E-0322', '2025-08-14'), 'set': {'filed': '2024-05-28'}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1320', '2026-11-17'), 'set': {'appr_rb': 25700}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1350', '2026-11-17'), 'set': {'appr_rb': 17800}},
 {'key': ('TX', 'Electric', 'PUCT 58306', '2026-04-17'), 'set': {'filed': '2025-06-26', 'appr_cod': 4.94}},
 {'key': ('PA', 'Electric', 'R-2025-3057164', '2026-06-04'),
  'set': {'filed': '2025-09-30'},
  'fsrc': {'filed': ('PA PUC recommended decision, PPL', 'https://www.puc.pa.gov/pcdocs/1934703.pdf')}},
 {'key': ('PA', 'Electric', 'R-2025-3059430', '2026-12-17'), 'set': {'filed': '2026-03-27', 'req_rb': 239.09, 'req_ror': 8.28}},
 {'key': ('CO', 'Electric', '25AL-0494E', '2026-08-24'),
  'set': {'filed': '2025-11-21'},
  'fsrc': {'filed': ('GCN report', 'https://gcn.com/colorado-puc-xcel-electric-rate-increase/21721')}},
 {'key': ('CO', 'Gas', '25AL-0538G', '2026-09-04'), 'set': {'filed': '2025-12-29'}},
 {'key': ('KS', 'Electric', '25-EKCE-294-RTS (to verify)', '2025-09-25'), 'set': {'filed': '2025-01'}},
 {'key': ('WV', 'Electric', '24-0854-E-42T', '2026-02-20'), 'set': {'filed': '2024-11-01', 'appr_ror': 7.07}},
 {'key': ('MO', 'Electric', 'ER-2026-0143', '2026-12-16'),
  'set': {'filed': '2026-02-06',
          'req_eq': 52.07,
          'appr_eq': 52.19,
          'appr_ror': 7.25,
          'appr_cod': 4.54,
          'roe_why': "Adopted staff's figure as fair, close to the 9.85% average of recent electric awards. Called the company's 10.5% excessive, faulting its peer "
                     'group and its reliance on a single 30-year Treasury input.'}},
 {'key': ('AR', 'Electric', '25-003-U', '2026-01-23'), 'set': {'filed': '2025-03-28', 'req_ror': 6.2, 'appr_ror': 5.46, 'eq_basis': 'imputed debt/equity split'}},
 {'key': ('RI', 'Electric', '25-45-GE', '2026-08-21'), 'set': {'filed': '2025-11-26', 'req_rb': 1435.279, 'appr_rb': 1427.38, 'req_ror': 8.18}},
 {'key': ('RI', 'Gas', '25-45-GE (gas)', '2026-08-21'), 'set': {'filed': '2025-11-26', 'req_rb': 1823.552, 'appr_rb': 1818.411, 'req_ror': 8.18}},
 {'key': ('MD', 'Electric', 'Case No. 9820', '2026-08-28'),
  'set': {'filed': '2025-10-14', 'req_roe': 10.5, 'appr_roe': 9.4, 'req_rb': 3207.684, 'appr_rb': 2994.612, 'req_ror': 7.85, 'appr_ror': 7.22},
  'fsrc': {'req_roe': ('Fox45 Baltimore report on the order',
                       'https://foxbaltimore.com/news/local/pepco-rate-increase-bill-electric-maryland-rates-power-bills-customers-warning-increase-public-service-commission-prince-georges-county-montgomery-costs-rate-hike-energy-white-flint'),
           'appr_roe': ('Fox45 Baltimore report on the order',
                        'https://foxbaltimore.com/news/local/pepco-rate-increase-bill-electric-maryland-rates-power-bills-customers-warning-increase-public-service-commission-prince-georges-county-montgomery-costs-rate-hike-energy-white-flint')}},
 {'key': ('MD', 'Gas', 'Case 9849', '2026-07-27'), 'set': {'filed': '2025-12-29', 'req_rb': 1673.1, 'appr_rb': 1645.079, 'req_ror': 8.07, 'appr_ror': 7.22}},
 {'key': ('NJ', 'Gas', 'GR25110627', '2026-09-23'), 'set': {'filed': '2025-11', 'appr_rb': 2855, 'appr_ror': 7.52, 'appr_cod': 5.25}},
 {'key': ('ND', 'Electric', 'PU-24-376', '2026-02-05'), 'set': {'filed': '2024-12-02', 'appr_ror': 7.3, 'appr_cod': 4.51}},
 {'key': ('TX', 'Gas', 'OS-25-00028202', '2026-02-05'), 'set': {'filed': '2025-06-30', 'appr_ror': 7.66, 'appr_cod': 4.45}},
 {'key': ('KY', 'Electric', '2025-00113', '2026-02-16'),
  'set': {'filed': '2025-05-30', 'req_roe': 10.95, 'appr_rev': 128.0},
  'fsrc': {'filed': ('Kentucky PSC order, Feb 16, 2026', 'https://psc.ky.gov/pscscf/2025%20Cases/2025-00113/20260216_PSC_ORDER.pdf'),
           'req_roe': ('Kentucky PSC order, Feb 16, 2026', 'https://psc.ky.gov/pscscf/2025%20Cases/2025-00113/20260216_PSC_ORDER.pdf'),
           'appr_rev': ('LG&E and KU 8-K, Feb 17, 2026, filed with the Kentucky PSC',
                        'https://psc.ky.gov/pscecf/2010-00205/mike.hornung@lge-ku.com/02202026031830/Closed/02-LGE_8-K_2026-02-17.pdf')}},
 {'key': ('KY', 'Electric', '2025-00114', '2026-02-16'),
  'set': {'filed': '2025-05-30', 'req_roe': 10.95, 'appr_rev': 59.0},
  'fsrc': {'filed': ('Kentucky PSC order, Feb 16, 2026', 'https://psc.ky.gov/pscscf/2025%20Cases/2025-00114/20260216_PSC_ORDER.pdf'),
           'req_roe': ('Kentucky PSC order, Feb 16, 2026', 'https://psc.ky.gov/pscscf/2025%20Cases/2025-00114/20260216_PSC_ORDER.pdf'),
           'appr_rev': ('LG&E and KU 8-K, Feb 17, 2026, filed with the Kentucky PSC',
                        'https://psc.ky.gov/pscecf/2010-00205/mike.hornung@lge-ku.com/02202026031830/Closed/02-LGE_8-K_2026-02-17.pdf')}},
 {'key': ('KY', 'Electric', '2025-00257', '2026-02-28'),
  'set': {'filed': '2025-08-29', 'req_rb': 1872.259, 'appr_rb': 1726.911, 'req_ror': 7.574},
  'fsrc': {'filed': ('Kentucky PSC order, Feb 28, 2026', 'https://psc.ky.gov/order_vault/Orders_2026/202500257_02282026.pdf'),
           'req_rb': ('Kentucky PSC order, Feb 28, 2026', 'https://psc.ky.gov/order_vault/Orders_2026/202500257_02282026.pdf'),
           'appr_rb': ('Kentucky PSC order, Feb 28, 2026', 'https://psc.ky.gov/order_vault/Orders_2026/202500257_02282026.pdf'),
           'req_ror': ('Kentucky PSC order, Feb 28, 2026', 'https://psc.ky.gov/order_vault/Orders_2026/202500257_02282026.pdf')}},
 {'key': ('VA', 'Electric', 'PUR-2025-00058', '2025-11-25'),
  'set': {'roe_why': 'Set within a 9.3% to 10.3% range the commission said fairly reflects the cost of equity for companies of similar risk.'}},
 {'key': ('IN', 'Electric', 'Cause 46120', '2025-06-26'),
  'set': {'filed': '2024-09-12',
          'appr_rb': 9129.813,
          'rb_basis': 'net original cost, projected at step 2',
          'eq_basis': 'overall return counts deferred taxes at zero cost',
          'appr_ror': 7.14,
          'appr_cod': 5.2}},
 {'key': ('UT', 'Electric', '24-035-04', '2025-04-25'),
  'set': {'roe_why': "Moved down gradually from a 9.65% ROE it thought was already too high. Cited lower business risk after a 2024 state law and found the company's "
                     'modeling unreliable.'}},
 {'key': ('KY', 'Electric', '2024-00354', '2025-10-02'),
  'set': {'filed': '2024-12-02',
          'appr_eq': 52.73,
          'req_rb': 1273.792,
          'appr_rb': 1255.587,
          'appr_ror': 7.41,
          'req_cod': 4.93,
          'appr_cod': 4.93,
          'roe_why': 'Weighed all the models but gave most weight to DCF and CAPM. Riders that recover capital costs get a slightly lower 9.7% because they carry less '
                     'risk.'}},
 {'key': ('TX', 'Electric', 'PUCT 56211', '2025-02-25'), 'set': {'filed': '2024-03-06', 'appr_ror': 6.606, 'req_cod': 4.29, 'appr_cod': 4.29}},
 {'key': ('ID', 'Electric', 'AVU-E-25-01', '2025-08-29'), 'set': {'filed': '2025-01-31', 'req_ror': 7.68}},
 {'key': ('ID', 'Gas', 'AVU-G-25-01', '2025-08-29'), 'set': {'filed': '2025-01-31', 'req_ror': 7.68}},
 {'key': ('CA', 'Electric', 'A.25-03-010 et al. (D.25-12-043)', '2025-12-18'),
  'utility': 'Pacific Gas and Electric',
  'set': {'filed': '2025-03-20',
          'req_eq': 52.0,
          'appr_ror': 7.61,
          'req_cod': 5.04,
          'appr_cod': 5.04,
          'roe_why': "Cut each utility's previous ROE by 0.30 points. Aimed for the lowest return that keeps investment-grade credit, weighing the models, a national "
                     "average near 9.7% and each company's risks."}},
 {'key': ('CA', 'Gas', 'A.25-03-010 et al. (D.25-12-043)', '2025-12-18'),
  'set': {'filed': '2025-03-20',
          'req_eq': 52.0,
          'appr_ror': 7.52,
          'req_cod': 5.02,
          'appr_cod': 5.02,
          'roe_why': "Cut each utility's previous ROE by 0.30 points. Aimed for the lowest return that keeps investment-grade credit, weighing the models, a national "
                     "average near 9.7% and each company's risks."}},
 {'key': ('CA', 'Electric', 'A.25-03-010 et al. (D.25-12-043)', '2025-12-18'),
  'utility': 'Southern California Edison',
  'set': {'filed': '2025-03-20',
          'req_eq': 52.0,
          'appr_ror': 7.59,
          'req_cod': 4.71,
          'appr_cod': 4.71,
          'roe_why': "Cut each utility's previous ROE by 0.30 points. Aimed for the lowest return that keeps investment-grade credit, weighing the models, a national "
                     "average near 9.7% and each company's risks."}},
 {'key': ('CA', 'Electric', 'A.25-03-010 et al. (D.25-12-043)', '2025-12-18'),
  'utility': 'San Diego Gas & Electric',
  'set': {'filed': '2025-03-20',
          'req_eq': 54.0,
          'appr_ror': 7.41,
          'req_cod': 4.59,
          'appr_cod': 4.59,
          'roe_why': "Cut each utility's previous ROE by 0.30 points. Aimed for the lowest return that keeps investment-grade credit, weighing the models, a national "
                     "average near 9.7% and each company's risks."}},
 {'key': ('CA', 'Electric', 'A.22-04-008 et al. (D.22-12-031)', '2022-12-15'),
  'utility': 'Pacific Gas and Electric',
  'set': {'filed': '2022-04-20',
          'appr_ror': 7.27,
          'appr_cod': 4.31,
          'roe_why': 'Cut returns by 0.25 points from the 2020 cycle, citing falling awards nationally. Set the ROE in the upper half of its range to protect '
                     'investment-grade credit and refused a wildfire premium.'}},
 {'key': ('CA', 'Gas', 'A.22-04-008 et al. (D.22-12-031)', '2022-12-15'),
  'set': {'filed': '2022-04-20',
          'appr_ror': 7.1,
          'req_cod': 4.07,
          'appr_cod': 4.07,
          'roe_why': 'Cut returns by 0.25 points from the 2020 cycle, citing falling awards nationally. Set the ROE in the upper half of its range to protect '
                     'investment-grade credit and refused a wildfire premium.'}},
 {'key': ('CA', 'Electric', 'A.22-04-008 et al. (D.22-12-031)', '2022-12-15'),
  'utility': 'Southern California Edison',
  'set': {'filed': '2022-04-20',
          'appr_ror': 7.44,
          'req_cod': 4.39,
          'appr_cod': 4.39,
          'roe_why': 'Cut returns by 0.25 points from the 2020 cycle, citing falling awards nationally. Set the ROE in the upper half of its range to protect '
                     'investment-grade credit and refused a wildfire premium.'}},
 {'key': ('CA', 'Electric', 'A.22-04-008 et al. (D.22-12-031)', '2022-12-15'),
  'utility': 'San Diego Gas & Electric',
  'set': {'filed': '2022-04-20',
          'appr_ror': 7.18,
          'req_cod': 4.05,
          'appr_cod': 4.05,
          'roe_why': 'Cut returns by 0.25 points from the 2020 cycle, citing falling awards nationally. Set the ROE in the upper half of its range to protect '
                     'investment-grade credit and refused a wildfire premium.'}},
 {'key': ('VT', 'Electric', '25-1069-TF', '2025-08-29'), 'set': {'filed': '2025-05-30'}},
 {'key': ('VT', 'Electric', '22-0175-TF', '2022-08-31'), 'set': {'filed': '2022-01-18', 'req_roe': 8.57, 'appr_cod': 4.52}},
 {'key': ('NJ', 'Electric', 'ER23120924', '2024-10-09'), 'set': {'filed': '2023-12-29', 'appr_rb': 9300, 'appr_ror': 7.07}},
 {'key': ('NJ', 'Gas', 'GR23120925', '2024-10-09'), 'set': {'filed': '2023-12-29', 'appr_rb': 8500, 'appr_ror': 7.07}},
 {'key': ('OR', 'Electric', 'UE 433', '2024-12-19'),
  'set': {'filed': '2024-02-14',
          'eq_basis': 'hypothetical',
          'req_ror': 7.47,
          'appr_ror': 7.401,
          'req_cod': 5.28,
          'appr_cod': 5.301,
          'roe_why': 'Held the ROE steady, balancing wildfire risk, a credit downgrade and higher interest rates against accountability and affordability. Found the '
                     "company's modeling unpersuasive."}},
 {'key': ('FL', 'Electric', '20240026-EI', '2024-12-03'),
  'set': {'filed': '2024-04-02',
          'roe_why': 'Averaged the cost-of-equity models, then added for storm and business risk in a small, hurricane-prone territory and for share-issue costs.'}},
 {'key': ('NJ', 'Gas', 'GR24010071', '2024-11-21'), 'set': {'filed': '2024-01-31', 'appr_rb': 3245.021, 'appr_ror': 7.08, 'appr_cod': 4.11}},
 {'key': ('IN', 'Gas', 'Cause 45967', '2024-07-31'),
  'set': {'filed': '2023-10-25',
          'req_rb': 3484.81,
          'appr_rb': 3484.81,
          'eq_basis': 'overall return counts deferred taxes at zero cost',
          'appr_ror': 6.98,
          'appr_cod': 4.94}},
 {'key': ('WI', 'Electric', '5-UR-111', '2024-12-19'),
  'set': {'filed': '2024-04-12', 'appr_rb': 6713.4, 'rb_basis': 'average net investment, 2025, at current rates', 'appr_cod': 4.99}},
 {'key': ('WI', 'Gas', '5-UR-111 (gas)', '2024-12-19'),
  'set': {'filed': '2024-04-12', 'appr_rb': 1372.0, 'rb_basis': 'average net investment, 2025, at current rates', 'appr_cod': 4.99}},
 {'key': ('WI', 'Electric', '6690-UR-128', '2024-12-19'),
  'set': {'filed': '2024-04-12', 'appr_rb': 3638.0, 'rb_basis': 'average net investment, 2025, at current rates', 'appr_cod': 4.43}},
 {'key': ('WI', 'Gas', '6690-UR-128 (gas)', '2024-12-19'),
  'set': {'filed': '2024-04-12', 'appr_rb': 856.1, 'rb_basis': 'average net investment, 2025, at current rates', 'appr_cod': 4.43}},
 {'key': ('NJ', 'Gas', 'GR24020158', '2024-11-21'), 'set': {'filed': '2024-02-29', 'appr_rb': 1773, 'appr_ror': 7.58, 'appr_cod': 5.11}},
 {'key': ('KY', 'Electric', '2023-00159', '2024-01-19'), 'set': {'filed': '2023-07-14', 'appr_eq': 41.25, 'appr_rb': 1617}},
 {'key': ('ND', 'Electric', 'PU-23-342', '2024-12-30'), 'set': {'filed': '2023-11-02', 'appr_rb': 701.7}},
 {'key': ('ND', 'Gas', 'PU-23-341', '2024-11-07'), 'set': {'filed': '2023-11-01', 'appr_rb': 215.355, 'appr_ror': 7.262, 'appr_cod': 4.569}},
 {'key': ('ND', 'Electric', 'PU-22-194', '2023-06-06'), 'set': {'filed': '2022-05-16', 'appr_rb': 617.9, 'appr_ror': 7.132, 'appr_cod': 4.503}},
 {'key': ('IN', 'Electric', 'Cause 45772', '2023-08-02'),
  'set': {'filed': '2022-09-19',
          'appr_rb': 5925.014,
          'rb_basis': 'net original cost, projected at step 2',
          'eq_basis': 'overall return counts deferred taxes at zero cost',
          'appr_ror': 6.8,
          'appr_cod': 4.66}},
 {'key': ('MD', 'Electric', 'Case 9692', '2023-12-14'), 'set': {'filed': '2023-02-17'}},
 {'key': ('MD', 'Gas', 'Case 9692 (gas)', '2023-12-14'), 'set': {'filed': '2023-02-17'}},
 {'key': ('OR', 'Electric', 'UE 416', '2023-10-30'), 'set': {'filed': '2023-02-15', 'req_eq': 50.0, 'req_ror': 7.06, 'req_cod': 4.317, 'appr_cod': 4.485}},
 {'key': ('TX', 'Electric', 'PUCT 53719', '2023-08-03'), 'set': {'filed': '2022-07-01', 'appr_ror': 6.61, 'appr_cod': 3.47}},
 {'key': ('ID', 'Electric', 'IPC-E-23-11', '2023-12-28'), 'set': {'filed': '2023-06-01', 'appr_rb': 3816.351, 'rb_basis': 'Idaho share', 'appr_ror': 7.247}},
 {'key': ('MT', 'Electric', '2022.07.078', '2023-10-27'), 'set': {'filed': '2022-08-08', 'req_eq': 48.02, 'appr_ror': 6.72, 'req_cod': 4.01, 'appr_cod': 4.01}},
 {'key': ('MT', 'Gas', '2022.07.078 (gas)', '2023-10-27'), 'set': {'filed': '2022-08-08', 'req_eq': 48.02, 'appr_ror': 6.67, 'req_cod': 4.01, 'appr_cod': 4.01}},
 {'key': ('NJ', 'Electric', 'ER23020091', '2023-11-17'), 'set': {'filed': '2023-02-15', 'appr_rb': 2118.727, 'appr_ror': 6.68, 'appr_cod': 3.73}},
 {'key': ('KY', 'Electric', '2022-00372', '2023-10-12'),
  'set': {'filed': '2022-12-01',
          'req_rb': 1165.177,
          'appr_rb': 1115.444,
          'req_ror': 7.505,
          'req_cod': 4.377,
          'roe_why': "Relied mainly on DCF and CAPM. Rejected the company's risk-premium model and its add-ons for share-issue costs, financial risk and size."}},
 {'key': ('WI', 'Electric', '6680-UR-124', '2023-12-20'), 'set': {'appr_rb': 5400, 'rb_basis': '2024, rounded'}},
 {'key': ('WI', 'Gas', '6680-UR-124', '2023-12-20'), 'set': {'appr_rb': 500, 'rb_basis': '2024, rounded'}},
 {'key': ('MT', 'Electric', '2022.11.099', '2023-08-08'), 'set': {'filed': '2022-11-04', 'req_ror': 7.525}},
 {'key': ('WA', 'Electric', 'UE-220066', '2022-12-22'), 'set': {'filed': '2022-01-31', 'appr_ror': 7.156, 'appr_cod': 5.0}},
 {'key': ('WA', 'Gas', 'UG-220067', '2022-12-22'), 'set': {'filed': '2022-01-31', 'appr_ror': 7.156, 'appr_cod': 5.0}},
 {'key': ('WA', 'Electric', 'UE-220053', '2022-12-12'),
  'set': {'filed': '2022-01-21', 'appr_rb': 1984.033, 'rb_basis': 'net plant after deferred taxes, first rate year'}},
 {'key': ('WA', 'Gas', 'UG-220054', '2022-12-12'), 'set': {'filed': '2022-01-21', 'appr_rb': 510.148, 'rb_basis': 'net plant after deferred taxes, first rate year'}},
 {'key': ('TX', 'Electric', 'PUCT 52195', '2022-09-15'), 'set': {'filed': '2021-06-01', 'req_ror': 7.985, 'appr_ror': 7.501, 'req_cod': 5.576, 'appr_cod': 5.576}},
 {'key': ('NJ', 'Gas', 'GR22040253', '2022-12-21'), 'set': {'filed': '2022-04-14', 'appr_rb': 2394.117, 'appr_ror': 6.93, 'appr_cod': 3.81}},
 {'key': ('NJ', 'Gas', 'GR21121254', '2022-08-17'), 'set': {'filed': '2021-12-28', 'appr_rb': 1282.793, 'appr_ror': 6.83, 'appr_cod': 3.83}},
 {'key': ('NJ', 'Gas', 'GR21030679', '2021-11-17'), 'set': {'filed': '2021-03-30', 'appr_rb': 2523, 'appr_ror': 6.84, 'appr_cod': 3.6}},
 {'key': ('NJ', 'Electric', 'ER20120746', '2021-07-14'), 'set': {'filed': '2020-12-09', 'appr_rb': 1770.614, 'appr_ror': 6.99, 'appr_cod': 4.35}},
 {'key': ('NJ', 'Electric', 'ER21050823', '2021-12-15'), 'set': {'filed': '2021-05-21', 'req_rb': 285.235, 'appr_rb': 262.8, 'req_ror': 7.28, 'appr_ror': 7.08}},
 {'key': ('NJ', 'Electric', 'ER20020146', '2020-10-28'), 'set': {'filed': '2020-02-18', 'appr_rb': 2623.044, 'appr_ror': 7.4, 'appr_cod': 5.083}},
 {'key': ('NJ', 'Electric', 'ER18010029', '2018-10-29'), 'set': {'filed': '2018-01-12', 'appr_rb': 5476, 'appr_ror': 6.99}},
 {'key': ('NJ', 'Gas', 'GR18010030', '2018-10-29'), 'set': {'filed': '2018-01-12', 'appr_rb': 4035, 'appr_ror': 6.99}},
 {'key': ('MD', 'Electric', 'Case 9681', '2022-12-14'), 'set': {'filed': '2022-05-19'}},
 {'key': ('WI', 'Electric', '5-UR-110 (2024 reopener)', '2023-12-20'), 'set': {'filed': '2023-05-15'}},
 {'key': ('WI', 'Gas', '5-UR-110 (2024 reopener, gas)', '2023-12-20'), 'set': {'filed': '2023-05-15'}},
 {'key': ('KY', 'Electric', '2020-00349', '2021-06-30'),
  'set': {'filed': '2020-11-25',
          'roe_why': "Found the settled 9.55% too high for market conditions and pointed to falling awards elsewhere. Weighed the company's heavy spending, coal "
                     'reliance and four-year rate freeze as risks.'}},
 {'key': ('TX', 'Electric', 'PUCT 49421', '2020-02-14'),
  'set': {'filed': '2019-04-05', 'req_eq': 50.0, 'req_ror': 7.39, 'appr_ror': 6.51, 'req_cod': 4.38, 'appr_cod': 4.38}},
 {'key': ('TX', 'Electric', 'PUCT 49494', '2020-02-27'),
  'set': {'filed': '2019-05-01', 'appr_ror': 6.45, 'req_cod': 4.276, 'appr_cod': 4.276},
  'fsrc': {'filed': ('PUCT final order, Docket 49494', 'https://interchange.puc.texas.gov/Documents/49494_526_1052219.PDF'),
           'appr_ror': ('PUCT final order, Docket 49494', 'https://interchange.puc.texas.gov/Documents/49494_526_1052219.PDF'),
           'req_cod': ('PUCT final order, Docket 49494', 'https://interchange.puc.texas.gov/Documents/49494_526_1052219.PDF'),
           'appr_cod': ('PUCT final order, Docket 49494', 'https://interchange.puc.texas.gov/Documents/49494_526_1052219.PDF')}},
 {'key': ('IN', 'Electric', 'Cause 46038', '2025-01-29'),
  'set': {'filed': '2024-04-04',
          'eq_basis': 'excludes deferred taxes',
          'req_rb': 11900,
          'appr_rb': 12000,
          'rb_basis': 'step 1, Jun 30, 2024, rounded',
          'req_ror': 6.5,
          'appr_ror': 6.19}}]

# Updates to existing decisions, round 2, collected Dec 22, 2026. Fields were blank before; nothing here overwrites a value.
# Figures with no fsrc come from the row's own source.
# Where two rows share a key, 'utility' tells them apart.
UPD += [{'key': ('MI', 'Electric', 'U-21870', '2026-03-27'),
  'set': {'filed': '2025-06-02',
          'req_rb': 16460,
          'appr_rb': 16110,
          'rb_basis': 'rounded; excludes renewable plan assets',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'req_ror': 6.35,
          'appr_ror': 6.12,
          'req_cod': 4.54},
  'fsrc': {'filed': ('Consumers Energy summary of the final order',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2026/05/U-21870-Investor-Summary-Final-Order.pdf'),
           'req_rb': ('Consumers Energy summary of its filing, Jun 2025',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf'),
           'appr_rb': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2026/05/U-21870-Investor-Summary-Final-Order.pdf'),
           'rb_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2026/05/U-21870-Investor-Summary-Final-Order.pdf'),
           'eq_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2026/05/U-21870-Investor-Summary-Final-Order.pdf'),
           'req_ror': ('Consumers Energy summary of its filing, Jun 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf'),
           'appr_ror': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2026/05/U-21870-Investor-Summary-Final-Order.pdf'),
           'req_cod': ('Consumers Energy summary of its filing, Jun 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Electric', 'U-21585', '2025-03-21'),
  'set': {'appr_rb': 14860,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'appr_ror': 5.97},
  'fsrc': {'appr_rb': ('Consumers Energy summary of its filing, Jun 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf'),
           'rb_basis': ('Consumers Energy summary of its filing, Jun 2025',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf'),
           'eq_basis': ('Consumers Energy summary of its filing, Jun 2025',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf'),
           'appr_ror': ('Consumers Energy summary of its filing, Jun 2025',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2025/06/U-21870_Investor-Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Gas', 'U-21806', '2025-09-30'),
  'set': {'filed': '2024-12-16',
          'appr_eq': 50.0,
          'appr_rb': 11490,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'appr_ror': 5.99},
  'fsrc': {'filed': ('Consumers Energy summary of the final order',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'appr_eq': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'appr_rb': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'rb_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'eq_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'appr_ror': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf')}},
 {'key': ('MI', 'Gas', 'U-21490', '2024-07-23'),
  'set': {'appr_rb': 10850,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'appr_ror': 5.93},
  'fsrc': {'appr_rb': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'rb_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'eq_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf'),
           'appr_ror': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/10/U-21806-Investor-Summary-Final-Order.pdf')}},
 {'key': ('MI', 'Gas', 'U-21981', '2026-10-15'),
  'set': {'filed': '2025-12-16',
          'req_roe': 10.25,
          'req_eq': 50.75,
          'req_rb': 12490,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'req_ror': 6.4,
          'req_cod': 4.53},
  'fsrc': {'filed': ('Consumers Energy summary of its filing, Dec 2025',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'req_roe': ('Consumers Energy summary of its filing, Dec 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'req_eq': ('Consumers Energy summary of its filing, Dec 2025',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'req_rb': ('Consumers Energy summary of its filing, Dec 2025',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'rb_basis': ('Consumers Energy summary of its filing, Dec 2025',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'eq_basis': ('Consumers Energy summary of its filing, Dec 2025',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'req_ror': ('Consumers Energy summary of its filing, Dec 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf'),
           'req_cod': ('Consumers Energy summary of its filing, Dec 2025',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2025/12/U21981_Investor_Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Electric', 'U-21389', '2024-03-01'),
  'set': {'filed': '2023-05-01',
          'appr_eq': 50.02,
          'appr_rb': 13670,
          'rb_basis': 'rounded; excludes renewable plan assets',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'appr_ror': 5.86},
  'fsrc': {'filed': ('Consumers Energy summary of the final order',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf'),
           'appr_eq': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf'),
           'appr_rb': ('Consumers Energy summary of the final order',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf'),
           'rb_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf'),
           'eq_basis': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf'),
           'appr_ror': ('Consumers Energy summary of the final order',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/2024/03/U21389_Investor_Summary_Final_Order.pdf')}},
 {'key': ('MI', 'Electric', 'U-21224', '2023-01-19'),
  'set': {'filed': '2022-04-28',
          'req_roe': 10.25,
          'req_eq': 51.5,
          'req_rb': 13750,
          'rb_basis': 'rounded; excludes renewable plan assets',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'req_ror': 5.84,
          'req_cod': 3.69},
  'fsrc': {'filed': ('Consumers Energy summary of its filing, Apr 2022',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'req_roe': ('Consumers Energy summary of its filing, Apr 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'req_eq': ('Consumers Energy summary of its filing, Apr 2022',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'req_rb': ('Consumers Energy summary of its filing, Apr 2022',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'rb_basis': ('Consumers Energy summary of its filing, Apr 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'eq_basis': ('Consumers Energy summary of its filing, Apr 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'req_ror': ('Consumers Energy summary of its filing, Apr 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'req_cod': ('Consumers Energy summary of its filing, Apr 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Electric', 'U-20963', '2021-12-22'),
  'set': {'appr_rb': 12430,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'appr_ror': 5.62},
  'fsrc': {'appr_rb': ('Consumers Energy summary of its filing, Apr 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'rb_basis': ('Consumers Energy summary of its filing, Apr 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'eq_basis': ('Consumers Energy summary of its filing, Apr 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf'),
           'appr_ror': ('Consumers Energy summary of its filing, Apr 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/U-21224_Investor_Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Gas', 'U-21308', '2023-08-30'),
  'set': {'filed': '2022-12-15',
          'req_roe': 10.25,
          'req_eq': 51.5,
          'req_rb': 10340,
          'rb_basis': 'rounded',
          'eq_basis': 'overall return uses the wider ratemaking capital structure, where equity is a smaller share',
          'req_ror': 6.09},
  'fsrc': {'filed': ('Consumers Energy summary of its filing, Dec 2022',
                     'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'req_roe': ('Consumers Energy summary of its filing, Dec 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'req_eq': ('Consumers Energy summary of its filing, Dec 2022',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'req_rb': ('Consumers Energy summary of its filing, Dec 2022',
                      'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'rb_basis': ('Consumers Energy summary of its filing, Dec 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'eq_basis': ('Consumers Energy summary of its filing, Dec 2022',
                        'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf'),
           'req_ror': ('Consumers Energy summary of its filing, Dec 2022',
                       'https://s26.q4cdn.com/888045447/files/doc_downloads/MPSC/2022/12/U21308_Investor_Summary_Initial_Filing.pdf')}},
 {'key': ('MI', 'Electric', 'U-21534', '2025-01-23'),
  'set': {'filed': '2024-03-28'},
  'fsrc': {'filed': ('MPSC order on rehearing, Apr 10, 2025', 'https://adms.apps.lara.state.mi.us/Mpsc/ViewCommissionOrderDocument/27100')}},
 {'key': ('MN', 'Electric', 'E-002/GR-24-320', '2026-06-24'),
  'set': {'filed': '2024-11', 'req_roe': 10.3, 'req_eq': 52.5, 'appr_eq': 52.5, 'req_rb': 13200, 'rb_basis': 'rounded; asked figure is for 2025'},
  'fsrc': {'filed': ('Xcel Energy third-quarter 2026 earnings report',
                     'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_roe': ('Xcel Energy third-quarter 2026 earnings report',
                       'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_eq': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'appr_eq': ('Xcel Energy third-quarter 2026 earnings report',
                       'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_rb': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'rb_basis': ('Xcel Energy third-quarter 2026 earnings report',
                        'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report')}},
 {'key': ('CO', 'Electric', '25AL-0494E', '2026-08-24'),
  'set': {'req_roe': 9.8, 'appr_roe': 9.3, 'req_eq': 55.0, 'appr_eq': 54.5, 'req_rb': 13000, 'rb_basis': 'rounded'},
  'fsrc': {'req_roe': ('Xcel Energy third-quarter 2026 earnings report',
                       'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'appr_roe': ('Xcel Energy third-quarter 2026 earnings report',
                        'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_eq': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'appr_eq': ('Xcel Energy third-quarter 2026 earnings report',
                       'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_rb': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'rb_basis': ('Xcel Energy third-quarter 2026 earnings report',
                        'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report')}},
 {'key': ('CO', 'Gas', '25AL-0538G', '2026-09-04'),
  'set': {'req_roe': 10.75, 'req_eq': 55.0, 'req_rb': 4700, 'rb_basis': 'rounded'},
  'fsrc': {'req_roe': ('Xcel Energy third-quarter 2026 earnings report',
                       'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_eq': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'req_rb': ('Xcel Energy third-quarter 2026 earnings report',
                      'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report'),
           'rb_basis': ('Xcel Energy third-quarter 2026 earnings report',
                        'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report')}},
 {'key': ('MN', 'Gas', 'G-002/GR-25-356', '2026-11-06'),
  'set': {'filed': '2025-10'},
  'fsrc': {'filed': ('Xcel Energy third-quarter 2026 earnings report',
                     'https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report')}},
 {'key': ('MN', 'Electric', 'E-002/GR-21-630', '2023-06-01'),
  'set': {'filed': '2021-10', 'req_roe': 10.2, 'req_eq': 52.5, 'appr_eq': 52.5},
  'fsrc': {'filed': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'req_roe': ('Xcel Energy third-quarter 2023 earnings report',
                       'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'req_eq': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'appr_eq': ('Xcel Energy third-quarter 2023 earnings report',
                       'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm')}},
 {'key': ('TX', 'Electric', 'n/s (PUCT, approved Apr 11, 2024)', '2024-04-11'),
  'set': {'filed': '2023-02', 'req_rb': 3600, 'rb_basis': 'retail, rounded'},
  'fsrc': {'filed': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'req_rb': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'rb_basis': ('Xcel Energy third-quarter 2023 earnings report',
                        'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm')}},
 {'key': ('AZ', 'Electric', 'E-01345A-25-0105 (to verify)', '2026-12-17'),
  'set': {'filed': '2025-06-13', 'req_roe': 10.7, 'req_eq': 52.35, 'req_rb': 12500, 'rb_basis': 'original cost, rounded', 'req_ror': 7.63, 'req_cod': 4.26},
  'fsrc': {'filed': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'req_roe': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'req_eq': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'req_rb': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'rb_basis': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'req_ror': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm'),
           'req_cod': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm')}},
 {'key': ('AZ', 'Electric', 'E-01345A-22-0144', '2024-02-22'),
  'set': {'filed': '2022-10-28'},
  'fsrc': {'filed': ('Pinnacle West SEC filing, 2026', 'https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm')}},
 {'key': ('IL', 'Electric', '24-0181', '2024-12-19'),
  'set': {'filed': '2024-03', 'appr_eq': 50.0, 'appr_rb': 15100, 'rb_basis': '2024, rounded', 'appr_ror': 6.572},
  'fsrc': {'filed': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'appr_eq': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'appr_rb': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'rb_basis': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'appr_ror': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('IL', 'Electric', '22-0486', '2023-12-14'),
  'set': {'filed': '2023-01-17', 'appr_eq': 50.0},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm'),
           'appr_eq': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm')}},
 {'key': ('PA', 'Electric', 'R-2024-3046931', '2024-12-12'),
  'set': {'filed': '2024-03-28'},
  'fsrc': {'filed': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('PA', 'Gas', 'R-2024-3046932', '2024-12-12'),
  'set': {'filed': '2024-03-28'},
  'fsrc': {'filed': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('PA', 'Gas', 'R-2022-3031113', '2022-10-27'),
  'set': {'filed': '2022-03-31'},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm')}},
 {'key': ('DC', 'Electric', 'FC 1176', '2024-11-26'),
  'set': {'filed': '2023-04-13', 'req_roe': 10.5, 'appr_eq': 50.5, 'appr_rb': 3200, 'rb_basis': '2025, rounded', 'appr_ror': 7.28},
  'fsrc': {'filed': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'req_roe': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm'),
           'appr_eq': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'appr_rb': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'rb_basis': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm'),
           'appr_ror': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('DC', 'Electric', 'FC 1156', '2021-06-08'),
  'set': {'filed': '2019-05-30', 'req_roe': 9.7},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2020', 'https://sec.gov/Archives/edgar/data/79732/000110935721000022/R35.htm'),
           'req_roe': ('Exelon 10-K rate case table, 2020', 'https://sec.gov/Archives/edgar/data/79732/000110935721000022/R35.htm')}},
 {'key': ('MD', 'Electric', 'Case 9702', '2024-06-10'),
  'set': {'filed': '2023-05-16', 'req_roe': 10.5, 'appr_eq': 50.5},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm'),
           'req_roe': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm'),
           'appr_eq': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('MD', 'Electric', 'Case 9655', '2021-06-28'),
  'set': {'filed': '2020-10-26', 'req_roe': 10.2},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm'),
           'req_roe': ('Exelon 10-K rate case table, 2020', 'https://sec.gov/Archives/edgar/data/79732/000110935721000022/R35.htm')}},
 {'key': ('MD', 'Electric', 'Case 9692', '2023-12-14'),
  'set': {'appr_eq': 52.0},
  'fsrc': {'appr_eq': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('MD', 'Gas', 'Case 9692 (gas)', '2023-12-14'),
  'set': {'appr_eq': 52.0},
  'fsrc': {'appr_eq': ('Exelon presentation, Feb 12, 2025', 'https://www.sec.gov/Archives/edgar/data/1109357/000110935725000041/exc-20250212ex992.htm')}},
 {'key': ('MD', 'Electric', 'Case 9645', '2020-12-16'),
  'set': {'filed': '2020-05-15'},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm')}},
 {'key': ('MD', 'Gas', 'Case 9645 (gas)', '2020-12-16'),
  'set': {'filed': '2020-05-15'},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2023', 'https://sec.gov/Archives/edgar/data/22606/000110935724000053/R77.htm')}},
 {'key': ('MD', 'Electric', 'Case No. 9820', '2026-08-28'),
  'set': {'req_eq': 51.53},
  'fsrc': {'req_eq': ('Exelon presentation, Jul 30, 2026', 'https://www.sec.gov/Archives/edgar/data/1135971/000110935726000077/exc-20260730ex992.htm')}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1320', '2026-11-17'),
  'set': {'filed': '2025-11-20', 'req_eq': 53.0},
  'fsrc': {'filed': ('Duke Energy release, Nov 20, 2025',
                     'https://www.nasdaq.com/press-release/duke-energy-proposes-new-investments-north-carolina-boost-reliability-and-support'),
           'req_eq': ('Duke Energy release, Nov 20, 2025',
                      'https://www.nasdaq.com/press-release/duke-energy-proposes-new-investments-north-carolina-boost-reliability-and-support')}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1350', '2026-11-17'),
  'set': {'filed': '2025-11-20', 'req_roe': 10.95, 'req_eq': 53.0},
  'fsrc': {'filed': ('Duke Energy release, Nov 20, 2025',
                     'https://www.nasdaq.com/press-release/duke-energy-proposes-new-investments-north-carolina-boost-reliability-and-support'),
           'req_roe': ('Duke Energy release, Nov 20, 2025',
                       'https://www.nasdaq.com/press-release/duke-energy-proposes-new-investments-north-carolina-boost-reliability-and-support'),
           'req_eq': ('Duke Energy release, Nov 20, 2025',
                      'https://www.nasdaq.com/press-release/duke-energy-proposes-new-investments-north-carolina-boost-reliability-and-support')}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1276', '2023-12-15'),
  'set': {'req_rb': 19100, 'appr_rb': 19500, 'rb_basis': 'NC retail, rounded', 'req_ror': 7.53, 'appr_ror': 7.496},
  'fsrc': {'req_rb': ('Duke Energy 8-K summary of the order, Dec 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923126586/tm2333093d1_ex99-1.htm'),
           'appr_rb': ('Duke Energy 8-K summary of the order, Dec 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923126586/tm2333093d1_ex99-1.htm'),
           'rb_basis': ('Duke Energy 8-K summary of the order, Dec 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923126586/tm2333093d1_ex99-1.htm'),
           'req_ror': ('Duke Energy 8-K summary of the order, Dec 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923126586/tm2333093d1_ex99-1.htm'),
           'appr_ror': ('Duke Energy 8-K summary of the order, Dec 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923126586/tm2333093d1_ex99-1.htm')}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1300', '2023-08-18'),
  'set': {'filed': '2022-10-06', 'req_rb': 12300, 'appr_rb': 12200, 'rb_basis': 'NC retail, rounded', 'req_ror': 7.13, 'appr_ror': 7.09},
  'fsrc': {'filed': ('Duke Energy 8-K rate case summary, 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000132616023000113/ex991-depnc2022ratecase_ir.htm'),
           'req_rb': ('Duke Energy 8-K summary of the order, Aug 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923093663/tm2324190d1_ex99-1.htm'),
           'appr_rb': ('Duke Energy 8-K summary of the order, Aug 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923093663/tm2324190d1_ex99-1.htm'),
           'rb_basis': ('Duke Energy 8-K summary of the order, Aug 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923093663/tm2324190d1_ex99-1.htm'),
           'req_ror': ('Duke Energy 8-K rate case summary, 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000132616023000113/ex991-depnc2022ratecase_ir.htm'),
           'appr_ror': ('Duke Energy 8-K summary of the order, Aug 2023', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465923093663/tm2324190d1_ex99-1.htm')}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1214', '2021-03-31'),
  'set': {'filed': '2019-09-30', 'req_roe': 10.3, 'req_eq': 53.0, 'appr_rb': 17000, 'rb_basis': 'NC retail, rounded', 'req_cod': 4.51, 'appr_cod': 4.27},
  'fsrc': {'filed': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'req_roe': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'req_eq': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'appr_rb': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'rb_basis': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'req_cod': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm'),
           'appr_cod': ('Duke Energy 8-K summary of the order, Mar 2021', 'https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm')}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1219', '2021-04-16'),
  'set': {'filed': '2019-10-30', 'appr_rb': 10700, 'rb_basis': 'NC retail, rounded', 'req_cod': 4.15, 'appr_cod': 4.04},
  'fsrc': {'filed': ('Duke Energy 8-K summary of the order, Apr 2021', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm'),
           'appr_rb': ('Duke Energy 8-K summary of the order, Apr 2021', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm'),
           'rb_basis': ('Duke Energy 8-K summary of the order, Apr 2021', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm'),
           'req_cod': ('Duke Energy 8-K summary of the order, Apr 2021', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm'),
           'appr_cod': ('Duke Energy 8-K summary of the order, Apr 2021', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm')}},
 {'key': ('SC', 'Electric', '2023-388-E', '2024-07-08'),
  'set': {'filed': '2024-01-04', 'req_roe': 10.5, 'req_eq': 53.0, 'req_rb': 7300, 'appr_rb': 7400, 'rb_basis': 'SC retail, rounded', 'req_ror': 7.71, 'appr_ror': 7.32},
  'fsrc': {'filed': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'req_roe': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'req_eq': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'req_rb': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'appr_rb': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'rb_basis': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'req_ror': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm'),
           'appr_ror': ('Duke Energy 8-K summary of the order, Jul 2024', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465924078218/tm2419006d1_ex99-1.htm')}},
 {'key': ('SC', 'Electric', '2025-325-E', '2026-06-11'),
  'set': {'filed': '2026-01'},
  'fsrc': {'filed': ('Dominion Energy release on the settlements, May 8, 2026',
                     'https://s205.q4cdn.com/611413639/files/doc_news/Dominion-Energy-South-Carolina-Files-Comprehensive-Settlements-of-General-Electric-Rate-Case-for-Approval-by-Public-Service-Commissio-UESOG.pdf')}},
 {'key': ('FL', 'Electric', '20250011-EI', '2025-11-20'),
  'set': {'filed': '2025-02-28'},
  'fsrc': {'filed': ('NextEra and FPL 8-K settlement exhibit, 2025',
                     'https://www.sec.gov/Archives/edgar/data/0000753308/000075330825000047/exhibit99tonee-fpl8xkdated.htm')}},
 {'key': ('FL', 'Electric', '20240025-EI', '2024-08-21'),
  'set': {'filed': '2024-04-02'},
  'fsrc': {'filed': ('Florida PSC order, Jul 24, 2024', 'https://floridapsc.com/library/Orders/2024/07807-2024.pdf')}},
 {'key': ('MO', 'Electric', 'ER-2022-0337 (to verify)', '2023-06-15'),
  'set': {'filed': '2022-08-01', 'req_roe': 10.2, 'req_eq': 51.9, 'req_rb': 11600, 'rb_basis': 'rounded'},
  'fsrc': {'filed': ('Ameren Missouri rate review slides, Aug 2022',
                     'https://s21.q4cdn.com/448935352/files/doc_presentations/2022/08/Missouri-Rate-Review-slides-FINAL.pdf'),
           'req_roe': ('Ameren Missouri rate review slides, Aug 2022',
                       'https://s21.q4cdn.com/448935352/files/doc_presentations/2022/08/Missouri-Rate-Review-slides-FINAL.pdf'),
           'req_eq': ('Ameren Missouri rate review slides, Aug 2022',
                      'https://s21.q4cdn.com/448935352/files/doc_presentations/2022/08/Missouri-Rate-Review-slides-FINAL.pdf'),
           'req_rb': ('Ameren Missouri rate review slides, Aug 2022',
                      'https://s21.q4cdn.com/448935352/files/doc_presentations/2022/08/Missouri-Rate-Review-slides-FINAL.pdf'),
           'rb_basis': ('Ameren Missouri rate review slides, Aug 2022',
                        'https://s21.q4cdn.com/448935352/files/doc_presentations/2022/08/Missouri-Rate-Review-slides-FINAL.pdf')}},
 {'key': ('IL', 'Gas', '23-0067', '2023-11-16'),
  'set': {'filed': '2023-01', 'req_eq': 52.0, 'req_rb': 2900, 'rb_basis': 'rounded; asked figure is the October 2023 revision'},
  'fsrc': {'filed': ('Ameren SEC filing, third quarter 2023', 'https://www.sec.gov/Archives/edgar/data/100826/000100291023000112/R9.htm'),
           'req_eq': ('Ameren SEC filing, third quarter 2023', 'https://www.sec.gov/Archives/edgar/data/100826/000100291023000112/R9.htm'),
           'req_rb': ('Ameren SEC filing, third quarter 2023', 'https://www.sec.gov/Archives/edgar/data/100826/000100291023000112/R9.htm'),
           'rb_basis': ('Ameren SEC filing, third quarter 2023', 'https://www.sec.gov/Archives/edgar/data/100826/000100291023000112/R9.htm')}},
 {'key': ('IL', 'Electric', '22-0487 (to verify)', '2023-12-14'),
  'set': {'filed': '2023-01', 'appr_eq': 50.0, 'req_rb': 4300, 'appr_rb': 3900, 'rb_basis': '2024, rounded'},
  'fsrc': {'filed': ('Ameren SEC filing, third quarter 2023', 'https://www.sec.gov/Archives/edgar/data/100826/000100291023000112/R9.htm'),
           'appr_eq': ('Ameren Illinois summary of the order, Dec 18, 2023',
                       'https://s21.q4cdn.com/448935352/files/doc_events/2023/Dec/18/ameren-illinois-electric-myrp-rate-review-final.pdf'),
           'req_rb': ('Ameren Illinois summary of the order, Dec 18, 2023',
                      'https://s21.q4cdn.com/448935352/files/doc_events/2023/Dec/18/ameren-illinois-electric-myrp-rate-review-final.pdf'),
           'appr_rb': ('Ameren Illinois summary of the order, Dec 18, 2023',
                       'https://s21.q4cdn.com/448935352/files/doc_events/2023/Dec/18/ameren-illinois-electric-myrp-rate-review-final.pdf'),
           'rb_basis': ('Ameren Illinois summary of the order, Dec 18, 2023',
                        'https://s21.q4cdn.com/448935352/files/doc_events/2023/Dec/18/ameren-illinois-electric-myrp-rate-review-final.pdf')}},
 {'key': ('WA', 'Electric', 'UE-240004', '2025-01-15'),
  'set': {'filed': '2024-02-15',
          'req_roe': 9.95,
          'req_eq': 50.0,
          'appr_eq': 49.0,
          'eq_basis': 'first rate year',
          'req_ror': 7.65,
          'appr_ror': 7.52,
          'req_cod': 5.34,
          'appr_cod': 5.34,
          'roe_why': "Allowed a modest rise instead of the full request, to move gradually and protect customers from rate shock while supporting the utility's credit "
                     'rating and access to capital.'},
  'fsrc': {'filed': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_roe': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_eq': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_eq': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'eq_basis': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_ror': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_ror': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_cod': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_cod': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'roe_why': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf')}},
 {'key': ('WA', 'Gas', 'UG-240005', '2025-01-15'),
  'set': {'filed': '2024-02-15',
          'req_roe': 9.95,
          'req_eq': 50.0,
          'appr_eq': 49.0,
          'eq_basis': 'first rate year',
          'req_ror': 7.65,
          'appr_ror': 7.52,
          'req_cod': 5.34,
          'appr_cod': 5.34,
          'roe_why': "Allowed a modest rise instead of the full request, to move gradually and protect customers from rate shock while supporting the utility's credit "
                     'rating and access to capital.'},
  'fsrc': {'filed': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_roe': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_eq': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_eq': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'eq_basis': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_ror': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_ror': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'req_cod': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'appr_cod': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf'),
           'roe_why': ('Washington UTC final order, Jan 15, 2025', 'https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf')}},
 {'key': ('OR', 'Electric', 'UE 435', '2024-12-20'),
  'set': {'filed': '2024-02-29', 'appr_roe': 9.34, 'appr_eq': 50.0, 'appr_rb': 6800, 'rb_basis': 'rounded', 'appr_ror': 6.991},
  'fsrc': {'filed': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html'),
           'appr_roe': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html'),
           'appr_eq': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html'),
           'appr_rb': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html'),
           'rb_basis': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html'),
           'appr_ror': ('Portland General Electric 8-K, Dec 2024', 'https://investors.portlandgeneral.com/node/19966/html')}},
 {'key': ('AZ', 'Electric', 'n/s (ACC, approved Nov 17, 2026)', '2026-11-17'),
  'set': {'filed': '2025-06-16'},
  'fsrc': {'filed': ('Tucson Electric Power 2026 rates page', 'https://www.tep.com/2026-rates/')}},
 {'key': ('TX', 'Electric', 'PUCT 53601', '2023-04-06'),
  'set': {'filed': '2022-05'},
  'fsrc': {'filed': ('Oncor 10-Q, first quarter 2023', 'https://www.sec.gov/Archives/edgar/data/1193311/000119331123000010/c311-20230331x10q.htm')}},
 {'key': ('MT', 'Electric', '2024.05.053', '2025-12-24'),
  'set': {'filed': '2024-07'},
  'fsrc': {'filed': ('NorthWestern Energy 2025 results release',
                     'https://northwesternenergy.com/docs/default-source/default-document-library/about-us/investors/financials/nwe-q4-2025-earnings-release.pdf')}},
 {'key': ('MT', 'Gas', '2024.05.053 (gas)', '2025-12-24'),
  'set': {'filed': '2024-07'},
  'fsrc': {'filed': ('NorthWestern Energy 2025 results release',
                     'https://northwesternenergy.com/docs/default-source/default-document-library/about-us/investors/financials/nwe-q4-2025-earnings-release.pdf')}},
 {'key': ('NM', 'Electric', 'n/s', '2025-05-15'),
  'set': {'filed': '2024-06-14', 'req_roe': 10.45, 'req_eq': 52.5, 'req_rb': 3000, 'rb_basis': 'rounded'},
  'fsrc': {'filed': ('PNM release on its filing, Jun 14, 2024', 'https://www.finanzen.net/nachricht/aktien/pnm-files-2025-rate-request-13602349'),
           'req_roe': ('PNM release on its filing, Jun 14, 2024', 'https://www.finanzen.net/nachricht/aktien/pnm-files-2025-rate-request-13602349'),
           'req_eq': ('PNM release on its filing, Jun 14, 2024', 'https://www.finanzen.net/nachricht/aktien/pnm-files-2025-rate-request-13602349'),
           'req_rb': ('PNM release on its filing, Jun 14, 2024', 'https://www.finanzen.net/nachricht/aktien/pnm-files-2025-rate-request-13602349'),
           'rb_basis': ('PNM release on its filing, Jun 14, 2024', 'https://www.finanzen.net/nachricht/aktien/pnm-files-2025-rate-request-13602349')}},
 {'key': ('OH', 'Electric', '25-0392-EL-AIR', '2026-04-01'),
  'set': {'filed': '2025-05', 'req_roe': 10.9, 'appr_roe': 9.84, 'req_eq': 50.9, 'appr_eq': 50.9},
  'fsrc': {'filed': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'req_roe': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'appr_roe': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'req_eq': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'appr_eq': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm')}},
 {'key': ('OK', 'Electric', 'PUD2025-000075', '2026-11-05'),
  'set': {'filed': '2026-01', 'req_roe': 10.5, 'req_eq': 49.9},
  'fsrc': {'filed': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'req_roe': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'req_eq': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm')}},
 {'key': ('OK', 'Electric', 'n/s (OCC, approved Jan 15, 2025)', '2025-01-15'),
  'set': {'filed': '2024-01', 'req_roe': 10.8, 'req_eq': 51.1},
  'fsrc': {'filed': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm'),
           'req_roe': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm'),
           'req_eq': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm')}},
 {'key': ('KY', 'Electric', '2025-00257', '2026-02-28'),
  'set': {'appr_roe': 9.75, 'req_eq': 46.1, 'appr_eq': 46.1},
  'fsrc': {'appr_roe': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'req_eq': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm'),
           'appr_eq': ('AEP 10-Q, second quarter 2026', 'https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm')}},
 {'key': ('WV', 'Electric', '24-0854-E-42T', '2026-02-20'),
  'set': {'req_roe': 10.8, 'req_eq': 48.0},
  'fsrc': {'req_roe': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm'),
           'req_eq': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm')}},
 {'key': ('AR', 'Electric', '25-003-U', '2026-01-23'),
  'set': {'req_eq': 47.7},
  'fsrc': {'req_eq': ('AEP 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490426000013/R58.htm')}},
 {'key': ('IL', 'Gas', '23-0069', '2023-11-16'),
  'set': {'filed': '2023-01-06', 'req_eq': 54.0},
  'fsrc': {'filed': ('WEC Energy 8-K, Jan 6, 2023', 'https://www.sec.gov/Archives/edgar/data/783325/000010781523000051/wec-20230106.htm'),
           'req_eq': ('WEC Energy 8-K, Jan 6, 2023', 'https://www.sec.gov/Archives/edgar/data/783325/000010781523000051/wec-20230106.htm')}},
 {'key': ('IL', 'Gas', '23-0068', '2023-11-16'),
  'set': {'filed': '2023-01-06', 'req_eq': 54.0},
  'fsrc': {'filed': ('WEC Energy 8-K, Jan 6, 2023', 'https://www.sec.gov/Archives/edgar/data/783325/000010781523000051/wec-20230106.htm'),
           'req_eq': ('WEC Energy 8-K, Jan 6, 2023', 'https://www.sec.gov/Archives/edgar/data/783325/000010781523000051/wec-20230106.htm')}},
 {'key': ('IL', 'Gas', '26-0065', '2026-11-19'),
  'set': {'filed': '2026-01'},
  'fsrc': {'filed': ('Capitol News Illinois, Jan 2026',
                     'https://capitolnewsillinois.com/news/peoples-gas-files-202-million-rate-increase-request-with-illinois-regulatory-body/')}},
 {'key': ('NY', 'Electric', '22-E-0064', '2023-07-20'),
  'set': {'appr_rb': 26095, 'rb_basis': 'average, first year of three', 'appr_ror': 6.75, 'appr_cod': 4.46},
  'fsrc': {'appr_rb': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'rb_basis': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'appr_ror': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'appr_cod': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm')}},
 {'key': ('NY', 'Gas', '22-G-0065', '2023-07-20'),
  'set': {'appr_rb': 9647, 'rb_basis': 'average, first year of three', 'appr_ror': 6.75, 'appr_cod': 4.46},
  'fsrc': {'appr_rb': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'rb_basis': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'appr_ror': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm'),
           'appr_cod': ('Consolidated Edison 10-K rate plan table, 2024', 'https://www.sec.gov/Archives/edgar/data/23632/000104786225000011/R24.htm')}},
 {'key': ('RI', 'Electric', '25-45-GE', '2026-08-21'), 'set': {'rb_basis': "asked figure is from the company's rebuttal"}},
 {'key': ('RI', 'Gas', '25-45-GE (gas)', '2026-08-21'), 'set': {'rb_basis': "asked figure is from the company's rebuttal"}},
 {'key': ('MD', 'Gas', 'Case 9849', '2026-07-27'), 'set': {'rb_basis': "asked figure is from the company's rebuttal"}}]

# Updates to existing decisions, round 3, collected Dec 22, 2026. Fields were blank before; nothing here overwrites a value.
# Figures with no fsrc come from the row's own source.
# Where two rows share a key, 'utility' tells them apart.
UPD += [{'key': ('NY', 'Gas', '23-G-0627', '2024-12-19'),
  'set': {'filed': '2023-10-31', 'req_roe': 9.8, 'appr_roe': 9.7},
  'fsrc': {'filed': ('NY DPS gas rate case summary, Dec 2024',
                     'https://dps.ny.gov/system/files/documents/2024/12/nfg-rate-case-post-psc-order-memo-23-g-0627-december-2024_0.pdf'),
           'req_roe': ('NY DPS gas rate case summary, Dec 2024',
                       'https://dps.ny.gov/system/files/documents/2024/12/nfg-rate-case-post-psc-order-memo-23-g-0627-december-2024_0.pdf'),
           'appr_roe': ('NY DPS gas rate case summary, Dec 2024',
                        'https://dps.ny.gov/system/files/documents/2024/12/nfg-rate-case-post-psc-order-memo-23-g-0627-december-2024_0.pdf')}},
 {'key': ('IL', 'Gas', '25-0055', '2025-11-19'),
  'set': {'appr_eq': 50.0},
  'fsrc': {'appr_eq': ('Southern Company 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm')}},
 {'key': ('IL', 'Gas', '26-0099', '2026-10-15'),
  'set': {'filed': '2026-01-09', 'req_eq': 54.6},
  'fsrc': {'filed': ('Southern Company 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm'),
           'req_eq': ('Southern Company 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm')}},
 {'key': ('IL', 'Gas', '23-0066 (to verify)', '2023-11-16'),
  'set': {'appr_eq': 50.0},
  'fsrc': {'appr_eq': ('Southern Company 10-K, 2025', 'https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm')}},
 {'key': ('NM', 'Electric', '22-00286-UT', '2023-10-19'),
  'set': {'filed': '2022-11-18', 'req_roe': 10.75, 'appr_roe': 9.5, 'req_eq': 54.7, 'appr_eq': 54.7, 'req_rb': 2400, 'rb_basis': 'rounded'},
  'fsrc': {'filed': ('New Mexico PRC order, Oct 19, 2023',
                     'https://www.sierraclub.org/sites/default/files/2023-10/22-00286-UT-2023-10-19-Order%20Adopting%20Certification%20of%20Stipulation%20in%20its%20Entirety.pdf'),
           'req_roe': ('Xcel Energy third-quarter 2023 earnings report',
                       'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'appr_roe': ('Xcel Energy third-quarter 2023 earnings report',
                        'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'req_eq': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'appr_eq': ('Xcel Energy third-quarter 2023 earnings report',
                       'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'req_rb': ('Xcel Energy third-quarter 2023 earnings report', 'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm'),
           'rb_basis': ('Xcel Energy third-quarter 2023 earnings report',
                        'https://www.sec.gov/Archives/edgar/data/72903/000007290323000158/xcelearningsreleaseq32023.htm')}},
 {'key': ('AZ', 'Electric', 'n/s (ACC, approved Nov 17, 2026)', '2026-11-17'),
  'set': {'req_roe': 10.5,
          'req_rb': 7500,
          'rb_basis': 'fair value, rounded',
          'req_ror': 7.73,
          'eq_basis': 'a separate 4.55% return was asked for on the fair value rate base'},
  'fsrc': {'req_roe': ('Tucson Electric Power public notice', 'https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf'),
           'req_rb': ('Tucson Electric Power public notice', 'https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf'),
           'rb_basis': ('Tucson Electric Power public notice', 'https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf'),
           'req_ror': ('Tucson Electric Power public notice', 'https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf'),
           'eq_basis': ('Tucson Electric Power public notice', 'https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf')}}]

# Updates 4, collected Dec 22, 2026. Fills blanks only.
_aep = ("AEP 10-K rate matters note, 2022", "https://www.sec.gov/Archives/edgar/data/1702494/000000490423000011/R10.htm")
_d21 = ("Duke Energy 10-Q regulatory note, 2021", "https://www.sec.gov/Archives/edgar/data/17797/000132616021000216/R11.htm")
UPD += [
    dict(key=("AR", "Electric", "21-070-U", "2022-05-23"),
         set=dict(req_rev=85.0, appr_rev=49.0, appr_roe=9.5, req_eq=51.3, appr_eq=45.0, filed="2021-07"),
         fsrc={k: _aep for k in ("req_rev", "appr_rev", "appr_roe", "req_eq", "appr_eq", "filed")}, was={}),
    dict(key=("IN", "Electric", "45253", "2020-06-29"), set=dict(filed="2019-07-02"), fsrc=dict(filed=_d21), was={}),
    dict(key=("OH", "Electric", "21-887-EL-AIR", "2022-12-14"), set=dict(filed="2021-10-01"), fsrc=dict(filed=_d21), was={}),
]

# Updates 5, collected Dec 22, 2026. Fills blanks only.
_so = ("Southern Company 10-K regulatory note, 2025", "https://www.sec.gov/Archives/edgar/data/3153/000009212226000006/R53.htm")
_sq = ("Southern Company 10-Q regulatory note, Q3 2022", "https://www.sec.gov/Archives/edgar/data/3153/000009212222000064/R52.htm")
_av = ("Avangrid filing on the 2023 CMP rate plan", "https://www.avangrid.com/documents/453723/0fb57005-6114-06e5-8ae0-07a73d91d664")
_sw = ("Southwest Gas statistical report, 2023", "https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm")
UPD += [
    dict(key=("GA", "Electric", "44280", "2022-12-20"), set=dict(req_roe=11.0, appr_roe=10.5, req_eq=56.0, appr_eq=56.0, filed="2022-06-24"),
         fsrc=dict(req_roe=_sq, req_eq=_sq, filed=_sq, appr_roe=_so, appr_eq=_so), was={}),
    dict(key=("GA", "Electric", "n/s", "2025-07-01"), set=dict(appr_roe=10.5, appr_eq=56.0), fsrc=dict(appr_roe=_so, appr_eq=_so), was={}),
    dict(key=("ME", "Electric", "2022-00152", "2023-06-06"), set=dict(appr_roe=9.35, appr_eq=50.0, filed="2022-08-11"),
         fsrc=dict(appr_roe=_av, appr_eq=_av, filed=_av), was={}),
    dict(key=("NV", "Gas", "21-09001", "2022-03-22"), set=dict(appr_eq=50.0, filed="2021-09-01"), fsrc=dict(appr_eq=_sw, filed=_sw), was={}),
]

# Verify 01, collected Dec 22, 2026: "verify" rows checked against the commission's own document.
# 25 labels cleared (src_type, src and url replaced); 3 rows corrected or filled where the label stays.
# "was" keeps the old source and old figure. Figures the commission document does not state keep a link to the old source in fsrc.
# Written against data-update-02 (365 rows). Paste LAST: some entries change the docket.
UPD += [{'key': ('NY', 'Electric', '22-E-0317', '2023-10-12'),
  'utility': 'New York State Electric & Gas (NYSEG)',
  'set': {'req_rev': 278.5,
          'note': 'First-year change after smoothing, then $160.7M and $200.6M. The ask is the one-year request as amended in August 2022.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)',
          'url': 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'},
  'was': {'req_rev': 274.0,
          'note': 'First-year change, then $160.7M and $200.6M.',
          'src_type': 'press',
          'src': 'Utility Dive report on the PSC decision, Oct 2023',
          'url': 'https://www.utilitydive.com/news/new-york-psc-approves-big-rate-increases-avangrid-utilities/696523/'},
  'fsrc': {'appr_roe': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'),
           'appr_eq': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF')}},
 {'key': ('NY', 'Gas', 'n/s (NYSEG 2022 gas case)', '2023-10-12'),
  'utility': 'New York State Electric & Gas (NYSEG gas)',
  'set': {'docket': '22-G-0318',
          'req_rev': 30.5,
          'note': 'First-year change after smoothing, then $12.4M and $12.9M. The ask is the one-year request described in the order.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)',
          'url': 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'},
  'was': {'docket': 'n/s (NYSEG 2022 gas case)',
          'req_rev': 43.4,
          'note': 'First-year change, then $12.4M and $12.9M.',
          'src_type': 'press',
          'src': 'Utility Dive report on the PSC decision, Oct 2023',
          'url': 'https://www.utilitydive.com/news/new-york-psc-approves-big-rate-increases-avangrid-utilities/696523/'},
  'fsrc': {'appr_roe': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'),
           'appr_eq': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF')}},
 {'key': ('NY', 'Electric', '22-E-0319', '2023-10-12'),
  'utility': 'Rochester Gas and Electric (RG&E)',
  'set': {'req_rev': 95.5,
          'note': 'First-year change after smoothing, then $56.6M and $65.3M. The ask is the one-year request described in the order.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)',
          'url': 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'},
  'was': {'req_rev': 93.8,
          'note': 'First-year change, then $56.6M and $65.3M.',
          'src_type': 'press',
          'src': 'Utility Dive report on the PSC decision, Oct 2023',
          'url': 'https://www.utilitydive.com/news/new-york-psc-approves-big-rate-increases-avangrid-utilities/696523/'},
  'fsrc': {'appr_roe': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF'),
           'appr_eq': ('NY PSC order, Cases 22-E-0317 et al., Oct 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_263_1399022.PDF')}},
 {'key': ('NY', 'Electric', '22-E-0064', '2023-07-20'),
  'utility': 'Consolidated Edison (electric)',
  'set': {'filed': '2022-01-28',
          'note': 'Three-year plan, 2023-25; granted figure is the sum of the yearly steps ($442M, $518M, $382M; smoothed to $457M a year). Total bill +4.2%, +4.0%, +3.8%. The one-year ask was about '
                  '$1.2B, later revised to about $1.04B; it is not shown as the ask because it covers one year, not three.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 22-E-0064 and 22-G-0065, Jul 20, 2023',
          'url': 'https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing5089/Attachments/Att%207-%20NYPSC%20Rate%20Case%20Order.pdf'},
  'was': {'note': 'Three-year joint proposal 2023-25; granted figure is the sum of yearly base-rate steps ($442M, $518M, $382M; levelized $457M/yr). Total bill +4.2%, +4.0%, +3.8%.',
          'src_type': 'press',
          'src': 'Con Edison investor presentation and news release, Jul 20, 2023',
          'url': 'https://investor.conedison.com/static-files/8a38af9c-31a6-47a7-9ed6-792e722d66eb'}},
 {'key': ('NY', 'Gas', '22-G-0065', '2023-07-20'),
  'utility': 'Consolidated Edison (gas)',
  'set': {'filed': '2022-01-28',
          'note': 'Three-year plan, 2023-25; granted figure is the sum of the yearly steps ($217M, $173M, $122M; smoothed to $187M a year). Total bill +6.7%, +6.3%, +5.9%. The one-year ask was about '
                  '$503M, later revised to about $402M; it is not shown as the ask because it covers one year, not three.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 22-E-0064 and 22-G-0065, Jul 20, 2023',
          'url': 'https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing5089/Attachments/Att%207-%20NYPSC%20Rate%20Case%20Order.pdf'},
  'was': {'note': 'Three-year joint proposal 2023-25; granted figure is the sum of yearly steps ($217M, $173M, $122M; levelized $187M/yr). Total bill +6.7%, +6.3%, +5.9%.',
          'src_type': 'press',
          'src': 'Con Edison investor presentation and news release, Jul 20, 2023',
          'url': 'https://investor.conedison.com/static-files/8a38af9c-31a6-47a7-9ed6-792e722d66eb'}},
 {'key': ('NY', 'Electric', '24-E-0060', '2025-03-20'),
  'utility': 'Orange and Rockland Utilities (electric)',
  'set': {'req_rev': 18.1,
          'appr_rev': -13.0,
          'filed': '2024-01-26',
          'note': 'First-year change, followed by $24.8M and $44.0M; customers see it smoothed to no rise in 2025 and $17.7M in each of 2026 and 2027.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 24-E-0060 and 24-G-0061, Mar 20, 2025',
          'url': 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B0043B495-0000-C413-BF18-0E262AD26F75%7D'},
  'was': {'appr_rev': -13.1,
          'note': 'First-year change, followed by $24.8M and $44.1M; customers see it smoothed to no rise in 2025 and about $17.7M in each of 2026 and 2027.',
          'src_type': 'press',
          'src': 'O&R release on the approval, Mar 20, 2025',
          'url': 'https://www.oru.com/en/about-us/media-center/news/2025/03-20/new-orange-rockland-utilities-electric-and-gas-delivery-rates-approved-by-nyspsc'},
  'fsrc': {'appr_rev': ('NY PSC order, Cases 24-E-0060 and 24-G-0061, Mar 20, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B0043B495-0000-C413-BF18-0E262AD26F75%7D'),
           'appr_roe': ('NY PSC order, Cases 24-E-0060 and 24-G-0061, Mar 20, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B0043B495-0000-C413-BF18-0E262AD26F75%7D'),
           'appr_eq': ('NY PSC order, Cases 24-E-0060 and 24-G-0061, Mar 20, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B0043B495-0000-C413-BF18-0E262AD26F75%7D'),
           'rb_basis': ('O&R release on the approval, Mar 20, 2025',
                        'https://www.oru.com/en/about-us/media-center/news/2025/03-20/new-orange-rockland-utilities-electric-and-gas-delivery-rates-approved-by-nyspsc')}},
 {'key': ('NY', 'Electric', '21-E-0074', '2022-04-14'),
  'utility': 'Orange and Rockland Utilities (electric)',
  'set': {'req_rev': 24.5,
          'req_roe': 9.5,
          'req_eq': 50.0,
          'note': 'First-year change, then $16.2M and $23.1M; smoothed to $11.7M a year. The ask is the first request, updated to $27.8M in March 2021.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022',
          'url': 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'},
  'was': {'note': 'First-year change, then $16.2M and $23.1M; may be smoothed to $11.7M a year.',
          'src_type': 'press',
          'src': 'O&R release on the approval, Apr 14, 2022',
          'url': 'https://www.oru.com/en/about-us/media-center/news/2022/04-14/nyspsc-approves-new-oru-electric-gas-delivery-rates'},
  'fsrc': {'appr_rev': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'appr_roe': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'appr_eq': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'rb_basis': ('O&R release on the approval, Apr 14, 2022', 'https://www.oru.com/en/about-us/media-center/news/2022/04-14/nyspsc-approves-new-oru-electric-gas-delivery-rates')}},
 {'key': ('NY', 'Gas', '21-G-0073', '2022-04-14'),
  'utility': 'Orange and Rockland Utilities (gas)',
  'set': {'req_rev': 9.8,
          'req_roe': 9.5,
          'req_eq': 50.0,
          'note': 'First-year change, then $7.4M and $9.9M; smoothed to $4.4M a year. The ask is the first request, updated to $1.2M in March 2021.',
          'src_type': 'order',
          'src': 'NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022',
          'url': 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'},
  'was': {'note': 'First-year change, then $7.4M and $9.9M; may be smoothed to $4.4M a year.',
          'src_type': 'press',
          'src': 'O&R release on the approval, Apr 14, 2022',
          'url': 'https://www.oru.com/en/about-us/media-center/news/2022/04-14/nyspsc-approves-new-oru-electric-gas-delivery-rates'},
  'fsrc': {'appr_rev': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'appr_roe': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'appr_eq': ('NY PSC order, Cases 21-E-0074 and 21-G-0073, Apr 14, 2022', 'https://investor.conedison.com/static-files/3ec7a551-ed6c-432c-8dfa-ff28050d88fb'),
           'rb_basis': ('O&R release on the approval, Apr 14, 2022', 'https://www.oru.com/en/about-us/media-center/news/2022/04-14/nyspsc-approves-new-oru-electric-gas-delivery-rates')}},
 {'key': ('TN', 'Gas', 'n/s (Piedmont Tennessee 2020 case)', '2021-05-06'),
  'utility': 'Piedmont Natural Gas (Tennessee)',
  'set': {'docket': '20-00086',
          'req_rev': 29.9,
          'appr_rev': 16.25,
          'appr_eq': 50.5,
          'appr_rb': 897.3,
          'appr_ror': 6.85,
          'appr_cod': 4.14,
          'outcome': 'Settled',
          'note': 'The ask was later lowered to $25.8M. The vote on the settlement was on Feb 16, 2021.',
          'src_type': 'order',
          'src': 'TN PUC order, Docket 20-00086, May 6, 2021',
          'url': 'https://tpucdockets.tn.gov/archive/filings/2020/2000086ce.pdf'},
  'was': {'docket': 'n/s (Piedmont Tennessee 2020 case)',
          'req_rev': 30.0,
          'appr_rev': 16.0,
          'outcome': 'Not stated',
          'note': 'The ask was later lowered to about $26M.',
          'src_type': 'press',
          'src': 'Duke Energy 10-Q regulatory note, 2021',
          'url': 'https://www.sec.gov/Archives/edgar/data/17797/000132616021000216/R11.htm'}},
 {'key': ('KY', 'Gas', 'n/s (Duke Kentucky 2018 gas case)', '2019-03-27'),
  'utility': 'Duke Energy Kentucky (gas)',
  'set': {'docket': '2018-00261',
          'req_rev': 10.5,
          'appr_rev': 7.36,
          'appr_cod': 4.36,
          'note': 'The ask was later lowered to about $9.6M.',
          'src_type': 'order',
          'src': 'KY PSC order, Case 2018-00261, Mar 27, 2019',
          'url': 'https://psc.ky.gov/PSCSCF/2018%20cases/2018-00261/20190327_PSC_ORDER.pdf'},
  'was': {'docket': 'n/s (Duke Kentucky 2018 gas case)',
          'req_rev': 11.0,
          'appr_rev': 7.0,
          'src_type': 'press',
          'src': 'Duke Energy 10-Q regulatory note, Q2 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/37637/000132616019000189/R11.htm'}},
 {'key': ('NJ', 'Electric', 'ER18080925', '2019-03-13'),
  'utility': 'Atlantic City Electric',
  'set': {'req_rev': 121.9,
          'appr_rb': 1494.6,
          'rb_basis': 'granted rate base for settlement purposes only; asked is rounded',
          'appr_cod': 4.58,
          'note': 'Both figures leave out sales tax. The ask is as updated in November 2018; with sales tax the grant is $74.6M.',
          'src_type': 'order',
          'src': 'NJ BPU order, Mar 13, 2019',
          'url': 'https://www.nj.gov/bpu/bpu/pdf/boardorders/2019/20190313/3-13-19-2D.pdf'},
  'was': {'req_rev': 122.0,
          'appr_rb': 1500,
          'rb_basis': 'rounded',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'},
  'fsrc': {'req_roe': ('NJ BPU order, Mar 13, 2019', 'https://www.nj.gov/bpu/bpu/pdf/boardorders/2019/20190313/3-13-19-2D.pdf'),
           'appr_eq': ('NJ BPU order, Mar 13, 2019', 'https://www.nj.gov/bpu/bpu/pdf/boardorders/2019/20190313/3-13-19-2D.pdf'),
           'appr_rb': ('NJ BPU order, Mar 13, 2019', 'https://www.nj.gov/bpu/bpu/pdf/boardorders/2019/20190313/3-13-19-2D.pdf'),
           'appr_ror': ('NJ BPU order, Mar 13, 2019', 'https://www.nj.gov/bpu/bpu/pdf/boardorders/2019/20190313/3-13-19-2D.pdf')}},
 {'key': ('PA', 'Electric', 'R-2018-3000164', '2018-12-20'),
  'utility': 'PECO Energy',
  'set': {'req_rev': 81.9,
          'appr_rev': 24.9,
          'src_type': 'release',
          'src': 'PA PUC press release, Dec 20, 2018',
          'url': 'https://www.puc.pa.gov/press-release/2018/puc-approves-peco-settlement-including-substantially-lower-rate-increase-utility-to-refund-68-million-in-federal-tax-savings'},
  'was': {'req_rev': 82.0, 'appr_rev': 25.0, 'src_type': 'press', 'src': 'Exelon 10-K rate case table, 2018', 'url': 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm'},
  'fsrc': {'filed': ('Exelon 10-K rate case table, 2018', 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm')}},
 {'key': ('MD', 'Electric', 'Case 9610', '2019-12-17'),
  'utility': 'Baltimore Gas and Electric (electric)',
  'set': {'req_rev': 81.1,
          'appr_rev': 25.0,
          'note': 'The settlement states the ROE only for construction financing and certain carrying costs. Figures are the full base rate change in the order; the ask includes $7.1M already '
                  'collected through a separate charge.',
          'src_type': 'order',
          'src': 'MD PSC Order No. 89400, Dec 17, 2019',
          'url': 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89400-Case-No.-9610-BGE-Rate-Case-Order.pdf'},
  'was': {'req_rev': 74.0,
          'appr_rev': 18.0,
          'note': 'The settlement states the ROE only for construction financing and certain carrying costs.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'}},
 {'key': ('MD', 'Gas', 'Case 9610 (gas)', '2019-12-17'),
  'utility': 'Baltimore Gas and Electric (gas)',
  'set': {'req_rev': 67.6,
          'appr_rev': 54.0,
          'note': 'The settlement states the ROE only for construction financing and certain carrying costs. Figures are the full base rate change in the order; the ask includes $8.7M already '
                  'collected through the pipe replacement charge.',
          'src_type': 'order',
          'src': 'MD PSC Order No. 89400, Dec 17, 2019',
          'url': 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89400-Case-No.-9610-BGE-Rate-Case-Order.pdf'},
  'was': {'req_rev': 59.0,
          'appr_rev': 45.0,
          'note': 'The settlement states the ROE only for construction financing and certain carrying costs.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'}},
 {'key': ('MD', 'Gas', 'Case 9484', '2019-01-04'),
  'utility': 'Baltimore Gas and Electric (gas)',
  'set': {'req_rev': 82.8,
          'appr_rev': 64.9,
          'outcome': 'Fully litigated',
          'note': 'Both figures include $21.7M already collected through a pipe replacement charge that moved into base rates. The ask is as revised in August 2018.',
          'src_type': 'order',
          'src': 'MD PSC Order No. 88975, Jan 4, 2019',
          'url': 'https://psc.maryland.gov/wp-content/uploads/Order-No.-88975-Case-No.-9484-BGE-Gas-Base-Rate-Case.pdf'},
  'was': {'req_rev': 61.0,
          'appr_rev': 43.0,
          'outcome': 'Not stated',
          'note': 'Excludes $21.7M already collected through a pipe replacement charge that moved into base rates.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'},
  'fsrc': {'req_roe': ('MD PSC Order No. 88975, Jan 4, 2019', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-88975-Case-No.-9484-BGE-Gas-Base-Rate-Case.pdf'),
           'rb_basis': ('Exelon 10-K rate case table, 2019', 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm')}},
 {'key': ('MD', 'Electric', 'Case 9602', '2019-08-12'),
  'utility': 'Potomac Electric Power (Pepco)',
  'set': {'req_rev': 30.0,
          'appr_rev': 10.3,
          'outcome': 'Fully litigated',
          'note': "A law judge's proposed order, upheld by the commission. The ask is the first request, about $30M; the company later lowered it to $27M.",
          'src_type': 'release',
          'src': 'MD PSC annual report, 2019 (Order No. 89227)',
          'url': 'https://psc.maryland.gov/wp-content/uploads/2025/11/2019-MD-PSC-Annual-Report.pdf'},
  'was': {'req_rev': 27.0,
          'appr_rev': 10.0,
          'outcome': 'Not stated',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2019',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'},
  'fsrc': {'req_roe': ('MD PSC annual report, 2019 (Order No. 89227)', 'https://psc.maryland.gov/wp-content/uploads/2025/11/2019-MD-PSC-Annual-Report.pdf'),
           'rb_basis': ('Exelon 10-K rate case table, 2019', 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm'),
           'filed': ('Exelon 10-K rate case table, 2019', 'https://www.sec.gov/Archives/edgar/data/8192/000110935720000053/R10.htm')}},
 {'key': ('MD', 'Electric', 'Case 9472', '2018-05-31'),
  'utility': 'Potomac Electric Power (Pepco)',
  'set': {'req_rev': 3.3,
          'outcome': 'Settled',
          'note': 'The first ask was $41.4M; it was lowered to $10.7M after the federal tax cut and then to $3.3M, the figure shown.',
          'src_type': 'order',
          'src': 'MD PSC Order No. 88719, May 31, 2018',
          'url': 'https://psc.maryland.gov/wp-content/uploads/OrderNo.88719-CaseNo.9472-PepcoSettlement.pdf'},
  'was': {'req_rev': 3.0,
          'outcome': 'Not stated',
          'note': 'The ask was $10.7M in early 2018 and was later lowered; the final figure is shown.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2018',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm'},
  'fsrc': {'rb_basis': ('Exelon 10-K rate case table, 2018', 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm')}},
 {'key': ('MD', 'Electric', 'Case 9455', '2018-02-09'),
  'utility': 'Delmarva Power & Light (MD)',
  'set': {'req_rev': 19.3,
          'appr_rev': 13.4,
          'note': 'The settlement sets the 9.5% ROE only for construction financing and carrying costs. The first ask was $27.0M.',
          'src_type': 'order',
          'src': 'MD PSC Order No. 88567, Feb 9, 2018',
          'url': 'https://psc.maryland.gov/wp-content/uploads/Order-No.-88567-Case-No.-9455-Delmarva-Settlement-Order.pdf'},
  'was': {'req_rev': 19.0,
          'appr_rev': 13.0,
          'note': 'The settlement sets the 9.5% ROE only for construction financing and carrying costs.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2018',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm'}},
 {'key': ('MD', 'Electric', 'Case 9443', '2017-10-20'),
  'utility': 'Potomac Electric Power (Pepco)',
  'set': {'req_rev': 68.6,
          'outcome': 'Fully litigated',
          'note': 'The order of Oct 20, 2017 first allowed $34.0M; a correction a week later set it at $32.4M.',
          'src_type': 'order',
          'src': 'MD PSC errata to Order No. 88432, Oct 27, 2017',
          'url': 'https://psc.maryland.gov/wp-content/uploads/Errata-to-Order-No.-88432-Case-No.-9443-Pepco-Rate-Case.pdf'},
  'was': {'req_rev': 67.0,
          'outcome': 'Not stated',
          'src_type': 'press',
          'src': 'Exelon presentation, Nov 2, 2017',
          'url': 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'},
  'fsrc': {'req_eq': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'appr_eq': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'req_rb': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'appr_rb': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'rb_basis': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'req_ror': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'appr_ror': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'filed': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm')}},
 {'key': ('DE', 'Electric', '17-0977', '2018-08-21'),
  'utility': 'Delmarva Power & Light (Delaware)',
  'set': {'req_rev': 10.9,
          'appr_rev': -6.85,
          'note': 'The request started at $24.4M, rose to $31.2M, and was lowered to $10.9M by May 2018, the figure shown. The settlement did not state a rate base.',
          'src_type': 'order',
          'src': 'DE PSC Order No. 9248, Aug 21, 2018',
          'url': 'https://depsc.delaware.gov/wp-content/uploads/sites/54/2018/08/Item-3-REVISED-17-0977.order-with-Attachments.pdf'},
  'was': {'req_rev': 12.0,
          'appr_rev': -7.0,
          'note': 'The request was first $31.2M and was later lowered to $12M. The settlement did not state a rate base.',
          'src_type': 'press',
          'src': 'Exelon 10-K rate case table, 2018',
          'url': 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm'},
  'fsrc': {'rb_basis': ('Exelon 10-K rate case table, 2018', 'https://www.sec.gov/Archives/edgar/data/8192/000162828019001107/R11.htm')}},
 {'key': ('HI', 'Electric', 'n/s (Hawaiian Electric 2020 case)', '2020-10-22'),
  'utility': 'Hawaiian Electric (Oahu)',
  'set': {'docket': '2019-0085',
          'req_rev': 77.6,
          'req_roe': 10.5,
          'req_eq': 58.0,
          'req_ror': 7.97,
          'req_rb': 2476.8,
          'filed': '2019-08-21',
          'src_type': 'order',
          'src': 'HI PUC Decision and Order No. 37387, Oct 22, 2020',
          'url': 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC179_.PDF'},
  'was': {'docket': 'n/s (Hawaiian Electric 2020 case)',
          'src_type': 'press',
          'src': 'Hawaiian Electric Industries 10-Q regulatory note, Q3 2020',
          'url': 'https://www.sec.gov/Archives/edgar/data/46207/000035470720000122/R12.htm'}},
 {'key': ('AZ', 'Gas', 'G-01551A-21-0368', '2023-02-01'),
  'utility': 'Southwest Gas (Arizona)',
  'set': {'req_rev': 61.7,
          'req_roe': 9.9,
          'req_eq': 51.0,
          'appr_cod': 4.15,
          'note': "Date shown is when new rates took effect. The ask is the company's final position in the order; the company reports $90.7M as its request.",
          'src_type': 'order',
          'src': 'ACC Decision No. 78845, Jan 2023',
          'url': 'https://swgas.com/1409216255412/0000208434.pdf'},
  'was': {'req_rev': 90.7,
          'note': 'Date shown is when new rates took effect.',
          'src_type': 'press',
          'src': 'Southwest Gas statistical report, 2023',
          'url': 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm'},
  'fsrc': {'appr_ror': ('Southwest Gas statistical report, 2023', 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm')}},
 {'key': ('IL', 'Gas', '23-0066 (to verify)', '2023-11-16'),
  'utility': 'Nicor Gas',
  'set': {'docket': '23-0066',
          'note': 'The commission removed $97.0M from the $320M ask. Rehearing petition rejected.',
          'src_type': 'release',
          'src': 'ICC news release, Nov 16, 2023',
          'url': 'https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/27316-icc-issues-a-decision-on-nicor-gas-request-for-a-general-rate-increase.pdf'},
  'was': {'docket': '23-0066 (to verify)',
          'note': 'Rehearing petition rejected.',
          'src_type': 'press',
          'src': 'Citizens Utility Board summary of ICC orders',
          'url': 'https://www.citizensutilityboard.org/blog/2023/12/19/qa-on-icc-gas-rulings-and-how-they-impact-customers/'}},
 {'key': ('OH', 'Electric', '25-0392-EL-AIR', '2026-04-01'),
  'utility': 'Ohio Power (AEP Ohio)',
  'set': {'src_type': 'release', 'src': 'PUCO bulletin, Apr 30, 2026', 'url': 'https://content.govdelivery.com/accounts/OHPUC/bulletins/412eca8'},
  'was': {'src_type': 'press', 'src': "Ohio Consumers' Counsel fact sheet", 'url': 'https://www.occ.ohio.gov/factsheet/aep-ohio-rate-increase-25-0392-el-air'}},
 {'key': ('SD', 'Electric', 'n/s (SD PUC, approved Nov 2026)', '2026-11-04'),
  'utility': 'Black Hills Power (South Dakota)',
  'set': {'docket': 'EL26-003',
          'req_rev': 50.6,
          'appr_rev': 27.35,
          'req_roe': 10.5,
          'req_eq': 53.21,
          'appr_eq': 53.04,
          'req_ror': 8.16,
          'appr_ror': 7.58,
          'req_cod': 5.5,
          'appr_cod': 5.48,
          'filed': '2026-02-19',
          'src_type': 'order',
          'src': 'SD PUC Docket EL26-003, approved settlement, Nov 2026',
          'url': 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/SettlementStipulation102626.pdf'},
  'was': {'docket': 'n/s (SD PUC, approved Nov 2026)',
          'appr_rev': 27.3,
          'src_type': 'press',
          'src': 'Dakota News Now, Nov 7, 2026',
          'url': 'https://www.dakotanewsnow.com/2026/11/07/south-dakota-regulators-approve-273-million-electric-rate-increase-black-hills-energy/'},
  'fsrc': {'bill': ('Dakota News Now, Nov 7, 2026', 'https://www.dakotanewsnow.com/2026/11/07/south-dakota-regulators-approve-273-million-electric-rate-increase-black-hills-energy/'),
           'req_rev': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'req_roe': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'req_eq': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'appr_eq': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'req_ror': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'req_cod': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf'),
           'appr_cod': ('SD PUC staff memo on the settlement, Oct 26, 2026', 'https://puc.sd.gov/commission/dockets/electric/2026/EL26-003/StaffMemo.pdf')}},
 {'key': ('DE', 'Gas', '17-0978', '2018-11-08'),
  'utility': 'Delmarva Power & Light (Delaware gas)',
  'set': {'appr_rev': -3.5},
  'was': {'appr_rev': -4.0},
  'fsrc': {'appr_rev': ('DE PSC news release, Nov 20, 2018', 'https://depsc.delaware.gov/2018/11/20/public-service-commission-approves-settlement-reduce-delmarva-power-gas-rates/')}},
 {'key': ('HI', 'Electric', '2018-0368', '2020-07-28'),
  'utility': 'Hawaii Electric Light',
  'set': {'req_rev': 13.7, 'req_roe': 10.5, 'req_ror': 8.3, 'req_rb': 540.5},
  'was': {},
  'fsrc': {'req_rev': ('HI PUC annual report, fiscal year 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC386_.pdf'),
           'req_roe': ('HI PUC annual report, fiscal year 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC386_.pdf'),
           'req_rb': ('HI PUC annual report, fiscal year 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC386_.pdf'),
           'req_ror': ('HI PUC annual report, fiscal year 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC386_.pdf')}},
 {'key': ('OH', 'Electric', '24-0468-EL-AIR', '2025-11-19'),
  'utility': 'Ohio Edison / Cleveland Electric Illuminating / Toledo Edison',
  'set': {'req_rev': 190.3, 'filed': '2024-05-31'},
  'was': {},
  'fsrc': {'req_rev': ('PUCO bulletin on the rehearing order, Feb 2026', 'https://content.govdelivery.com/accounts/OHPUC/bulletins/40a718d'),
           'filed': ('PUCO bulletin on the rehearing order, Feb 2026', 'https://content.govdelivery.com/accounts/OHPUC/bulletins/40a718d')}}]

# Updates 6, collected Dec 22, 2026. Fills blanks only.
UPD += [
    dict(key=("PA", "Gas", "R-2025-3053499", "2025-12-04"), set=dict(appr_roe=10.0),
         fsrc=dict(appr_roe=("PA PUC quarterly earnings report, Sep 2025", "https://www.puc.pa.gov/pcdocs/1922794.pdf")), was={}),
]

# Verify 02, collected Dec 22, 2026: "verify" rows checked against the full text of the commission's own document.
# 15 labels cleared (src_type, src and url replaced); 7 rows corrected or filled where the label stays.
# "was" keeps the old source and old figure. Figures the commission document does not state keep a link to the old source in fsrc.
# Written against data-update-04. Paste LAST: some entries change the docket.
UPD += [{'key': ('IN', 'Electric', 'Cause 46258', '2026-06-17'),
  'utility': 'AES Indiana',
  'set': {'appr_rev': 71.1,
          'req_roe': 10.7,
          'appr_roe': 9.5,
          'appr_rb': 5547.4,
          'rb_basis': 'projected, Dec 31, 2026',
          'appr_ror': 6.92,
          'appr_cod': 5.34,
          'note': 'The commission cut a $90.7M settlement and lowered its 9.75% ROE to 9.5%, 3-1. In Sep 2026 it agreed to reconsider the case; new hearings start in Mar 2027.',
          'src_type': 'order',
          'src': 'IURC order, Cause No. 46258, Jun 17, 2026',
          'url': 'https://www.in.gov/iurc/files/ord_46258_061726.pdf'},
  'was': {'appr_rev': 71.0,
          'note': 'The commission cut a $90.7M settlement, 3-1. In Sep 2026 it agreed to reconsider the case; new hearings start in Mar 2027.',
          'src_type': 'press',
          'src': 'AES Indiana press release, Jun 17, 2026',
          'url': 'https://www.aesindiana.com/press-release/aes-indiana-receives-iurc-approval-adjust-base-rates-enable-continued-investment'},
  'fsrc': {'req_rev': ('IURC order, Cause No. 46258, Jun 17, 2026', 'https://www.in.gov/iurc/files/ord_46258_061726.pdf'),
           'filed': ('IURC order, Cause No. 46258, Jun 17, 2026', 'https://www.in.gov/iurc/files/ord_46258_061726.pdf')}},
 {'key': ('IN', 'Electric', 'Cause 46038', '2025-01-29'),
  'utility': 'Duke Energy Indiana',
  'set': {'req_rev': 491.5,
          'appr_rev': 295.7,
          'appr_rb': 12482.0,
          'rb_basis': 'asked: step 1, rounded; granted: step 2, Dec 31, 2025',
          'appr_cod': 4.87,
          'note': 'Two-step increase. The order finds an increase of $295.7M and total revenue that matches it, though one closing paragraph prints $395.7M.',
          'src_type': 'order',
          'src': 'IURC order, Cause No. 46038, Jan 29, 2025',
          'url': 'https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/245d050d-5bde-ef11-8eea-001dd808c9d7/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_46038_012925.pdf'},
  'was': {'req_rev': 492.0,
          'appr_rev': 296.0,
          'appr_rb': 12000,
          'rb_basis': 'step 1, Jun 30, 2024, rounded',
          'note': 'Equity share includes ADIT in capital structure. Amounts confirmed by the state Consumer Counselor (OUCC): $491.5M asked, $295.7M approved; ROE still from company summary.',
          'src_type': 'press',
          'src': 'Duke Energy 8-K summary of IURC order',
          'url': 'https://www.sec.gov/Archives/edgar/data/1326160/000132616025000013/dei2024ratecaseorder_irfac.htm'},
  'fsrc': {'req_rb': ('Duke Energy 8-K summary of IURC order', 'https://www.sec.gov/Archives/edgar/data/1326160/000132616025000013/dei2024ratecaseorder_irfac.htm'),
           'req_ror': ('Duke Energy 8-K summary of IURC order', 'https://www.sec.gov/Archives/edgar/data/1326160/000132616025000013/dei2024ratecaseorder_irfac.htm')}},
 {'key': ('TX', 'Electric', 'PUCT 58306', '2026-04-17'),
  'utility': 'Oncor Electric Delivery',
  'set': {'req_rev': 833.6,
          'appr_ror': 7.03,
          'note': 'Unopposed settlement. $560M is after a $5M credit to lighting customers.',
          'src_type': 'order',
          'src': 'PUCT order, Docket No. 58306, Apr 17, 2026',
          'url': 'https://interchange.puc.texas.gov/Documents/58306_755_1624444.PDF'},
  'was': {'req_rev': 834.0,
          'note': 'Unopposed settlement; residential impact about $4.64/month vs $7 requested.',
          'src_type': 'press',
          'src': 'Oncor rate case page (company)',
          'url': 'https://www.oncor.com/ratecase'},
  'fsrc': {'req_roe': ('Oncor rate case page (company)', 'https://www.oncor.com/ratecase'), 'bill': ('Oncor rate case page (company)', 'https://www.oncor.com/ratecase')}},
 {'key': ('TX', 'Electric', 'PUCT 57568', '2026-02-20'),
  'utility': 'El Paso Electric (Texas)',
  'set': {'req_rev': 85.7,
          'appr_eq': 51.0,
          'req_ror': 8.36,
          'appr_ror': 7.41,
          'req_cod': 5.34,
          'appr_cod': 5.34,
          'filed': '2025-01-27',
          'note': "Date is the commission's vote; the order is dated Apr 2, 2026 and was reissued on rehearing on Jun 18, 2026. The ask is net of $43.4M already collected through separate charges. "
                  'The order sets total company base revenue of $1,193.6M but states no dollar increase.',
          'src_type': 'order',
          'src': 'PUCT order on rehearing, Docket No. 57568, Jun 18, 2026',
          'url': 'https://interchange.puc.texas.gov/Documents/57568_804_1658120.PDF'},
  'was': {'req_rev': 93.0,
          'note': 'Commission raised the ROE slightly from 9.35%. The approved dollar total was not published on the day.',
          'src_type': 'press',
          'src': 'City of El Paso news release, Feb 20, 2026',
          'url': 'https://www.elpasotexas.gov/assets/Press-Releases/2026.02.20-NEWS-RELEASE_City-of-El-Paso-Secures-Key-Savings-for-Customers-in-El-Paso-Electric-Rate-Case.pdf'}},
 {'key': ('TX', 'Electric', 'n/s (SPS Texas 2021 case)', '2022-05-12'),
  'utility': 'Southwestern Public Service (Xcel)',
  'set': {'docket': 'PUCT 51802',
          'req_rev': 140.5,
          'appr_rev': 88.5,
          'filed': '2021-02-08',
          'req_ror': 7.56,
          'req_cod': 4.2,
          'note': 'The first ask was $143.4M; the final one is shown. The settlement gives no breakdown; the 9.35% ROE applies only to construction financing.',
          'src_type': 'order',
          'src': 'PUCT order, Docket No. 51802, May 20, 2022',
          'url': 'https://interchange.puc.texas.gov/Documents/51802_693_1209897.PDF'},
  'was': {'docket': 'n/s (SPS Texas 2021 case)',
          'req_rev': 140.0,
          'appr_rev': 89.0,
          'filed': '2021-02',
          'note': 'The settlement gives no breakdown; the 9.35% ROE applies only to construction financing.',
          'src_type': 'press',
          'src': 'Xcel Energy 8-K, May 12, 2022',
          'url': 'https://www.sec.gov/Archives/edgar/data/72903/000007290322000029/xel-20220512.htm'},
  'fsrc': {'req_rb': ('Xcel Energy 8-K, May 12, 2022', 'https://www.sec.gov/Archives/edgar/data/72903/000007290322000029/xel-20220512.htm'),
           'rb_basis': ('Xcel Energy 8-K, May 12, 2022', 'https://www.sec.gov/Archives/edgar/data/72903/000007290322000029/xel-20220512.htm')}},
 {'key': ('TX', 'Electric', 'n/s (PUCT, approved Apr 11, 2024)', '2024-04-11'),
  'utility': 'Southwestern Public Service (Xcel)',
  'set': {'docket': 'PUCT 54634',
          'req_rev': 157.5,
          'filed': '2023-02-08',
          'req_ror': 7.71,
          'appr_ror': 7.11,
          'req_cod': 4.19,
          'appr_cod': 4.19,
          'note': 'The first ask was $148.5M, raised to $157.5M in March 2023 (shown) and lowered to $135.6M that August. The settlement gives no breakdown; its ROE applies only to construction '
                  'financing and a few other uses. Rates relate back to Jul 13, 2023.',
          'src_type': 'order',
          'src': 'PUCT order, Docket No. 54634, Apr 11, 2024',
          'url': 'https://interchange.puc.texas.gov/Documents/54634_569_1382374.PDF'},
  'was': {'docket': 'n/s (PUCT, approved Apr 11, 2024)',
          'req_rev': 158.0,
          'filed': '2023-02',
          'note': 'Black-box settlement approved without changes; rates relate back to Jul 13, 2023.',
          'src_type': 'press',
          'src': 'Xcel Energy 8-K, Apr 11, 2024',
          'url': 'https://www.sec.gov/Archives/edgar/data/0000092521/000007290324000089/xel-20240411.htm'},
  'fsrc': {'filed': ('PUCT order, Docket No. 54634, Apr 11, 2024', 'https://interchange.puc.texas.gov/Documents/54634_569_1382374.PDF')}},
 {'key': ('FL', 'Electric', '20210015-EI', '2021-12-02'),
  'utility': 'Florida Power & Light',
  'set': {'req_rev': 1108.0,
          'appr_eq': 59.6,
          'note': 'Four-year settlement approved on Dec 2, 2021. The 2024 order linked here explains the approval again after a court challenge. Figures are the 2022 step; for 2023, $607M was asked '
                  'and $560M approved. ROE range 9.7-11.7%, with a possible 20bp Treasury trigger. Typical 1,000 kWh bill about $113.85 in 2022 per the company.',
          'src_type': 'order',
          'src': 'Florida PSC Order No. PSC-2024-0078-FOF-EI, Mar 25, 2024',
          'url': 'https://www.floridapsc.com/library/Orders/2024/01294-2024.pdf'},
  'was': {'note': 'Four-year settlement (Order PSC-2021-0446-S-EI; vote Oct 26, 2021). Granted shown is the 2022 step; a further $560M from Jan 1, 2023. ROE range 9.7-11.7%, with a possible 20bp '
                  'Treasury trigger. Typical 1,000 kWh bill about $113.85 in 2022 per the company.',
          'src_type': 'press',
          'src': 'Settlement filed with NextEra 8-K; FPSC amendatory order PSC-2021-0446A-S-EI',
          'url': 'https://www.sec.gov/Archives/edgar/data/37634/000075330821000152/exhibit99tonee-fpl8xkdated.htm'}},
 {'key': ('FL', 'Electric', '20240025-EI', '2024-08-21'),
  'utility': 'Duke Energy Florida',
  'set': {'req_rev': 502.7,
          'appr_eq': 53.0,
          'note': "Settlement; +$59M more in 2026. ROE range 9.3-11.3%. The first ask for 2025 was $593.4M, lowered to $502.7M in June 2024 (shown). Date is the commission's vote; the written order "
                  'is dated Nov 12, 2024.',
          'src_type': 'order',
          'src': 'Florida PSC Order No. PSC-2024-0472-AS-EI, Nov 12, 2024',
          'url': 'https://www.floridapsc.com/library/Orders/2024/09858-2024.pdf'},
  'was': {'req_rev': 503.0,
          'note': 'Multi-year: +$59M 2026; ROE range 9.3-11.3% (both confirmed in FPSC order PSC-2024-0264-PCO-EI); request and requested ROE still from press.',
          'src_type': 'press',
          'src': 'WUSF report, Aug 22, 2024',
          'url': 'https://www.wusf.org/economy-business/2024-08-22/florida-commission-approves-duke-energy-settlement-increase-base-electric-rates'}},
 {'key': ('FL', 'Electric', 'n/s (Duke Florida 2021 settlement)', '2021-05-04'),
  'utility': 'Duke Energy Florida',
  'set': {'docket': '20210016-EI',
          'appr_rev': 67.2,
          'note': 'First-year change (2022), then $48.9M and $79.2M. The ROE is the midpoint of an allowed range of 8.85% to 10.85%. Date is the hearing and vote.',
          'src_type': 'order',
          'src': 'Florida PSC Order No. PSC-2021-0202-AS-EI, Jun 4, 2021',
          'url': 'https://www.floridapsc.com/library/Orders/2021/04531-2021.pdf'},
  'was': {'docket': 'n/s (Duke Florida 2021 settlement)',
          'appr_rev': 67.0,
          'note': 'First-year change (2022), then $49M and $79M. The ROE is the midpoint of an allowed range of 8.85% to 10.85%.',
          'src_type': 'press',
          'src': 'Duke Energy 10-Q regulatory note, 2021',
          'url': 'https://www.sec.gov/Archives/edgar/data/17797/000132616021000216/R11.htm'},
  'fsrc': {'filed': ('Duke Energy 10-Q regulatory note, 2021', 'https://www.sec.gov/Archives/edgar/data/17797/000132616021000216/R11.htm')}},
 {'key': ('CA', 'Gas', 'A.19-08-015', '2021-04-01'),
  'utility': 'Southwest Gas (Southern California)',
  'set': {'req_roe': 10.5,
          'req_eq': 53.0,
          'req_ror': 7.44,
          'appr_rb': 285.7,
          'outcome': 'Settled',
          'note': 'Date shown is when new rates took effect; the decision was on Mar 25, 2021. Revenue then rises 2.75% a year.',
          'src_type': 'order',
          'src': 'CPUC Decision 21-03-052, Mar 25, 2021',
          'url': 'https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M373/K762/373762809.PDF'},
  'was': {'outcome': 'Not stated',
          'note': 'Date shown is when new rates took effect.',
          'src_type': 'press',
          'src': 'Southwest Gas statistical report, 2023',
          'url': 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm'},
  'fsrc': {'filed': ('Southwest Gas statistical report, 2023', 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm')}},
 {'key': ('CA', 'Gas', 'A.19-08-015 (north)', '2021-04-01'),
  'utility': 'Southwest Gas (Northern California and South Lake Tahoe)',
  'set': {'req_roe': 10.5,
          'req_eq': 53.0,
          'req_ror': 7.76,
          'outcome': 'Settled',
          'note': 'Two areas together: $1.5M asked and no increase granted in Northern California; $4.5M asked and $3.4M granted in South Lake Tahoe. Date shown is when new rates took effect; the '
                  'decision was on Mar 25, 2021.',
          'src_type': 'order',
          'src': 'CPUC Decision 21-03-052, Mar 25, 2021',
          'url': 'https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M373/K762/373762809.PDF'},
  'was': {'outcome': 'Not stated',
          'note': 'Date shown is when new rates took effect.',
          'src_type': 'press',
          'src': 'Southwest Gas statistical report, 2023',
          'url': 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm'},
  'fsrc': {'filed': ('Southwest Gas statistical report, 2023', 'https://www.sec.gov/Archives/edgar/data/92416/000169211524000084/a202310-yearstatisticalrep.htm')}},
 {'key': ('WY', 'Electric', 'n/s (Rocky Mountain Power 2023 Wyoming case)', '2023-11-28'),
  'utility': 'Rocky Mountain Power (Wyoming)',
  'set': {'docket': '20000-633-ER-23',
          'appr_rev': 53.9,
          'req_eq': 51.27,
          'appr_eq': 48.99,
          'appr_ror': 7.13,
          'appr_cod': 5.0,
          'appr_rb': 2228.7,
          'filed': '2023-03-01',
          'note': "Date is the commission's vote. The ask was later lowered to $137.2M and a 10.0% ROE. In Dec 2026 a federal appeals court ruled the commission was wrong to leave out $23.5M of "
                  'reserve costs.',
          'src_type': 'order',
          'src': 'Wyoming PSC order, Docket No. 20000-633-ER-23 (copy filed with the Texas PUC)',
          'url': 'https://interchange.puc.texas.gov/Documents/56211_263_1399035.PDF'},
  'was': {'docket': 'n/s (Rocky Mountain Power 2023 Wyoming case)',
          'note': "Date is the commission's vote; the increase was still being calculated. In Dec 2026 a federal appeals court ruled the commission was wrong to leave out $23.5M of reserve costs.",
          'src_type': 'press',
          'src': 'WyoFile report, Nov 29, 2023',
          'url': 'https://wyofile.com/state-slashes-rocky-mountain-powers-controversial-rate-hike/'}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1146', '2018-06-22'),
  'utility': 'Duke Energy Carolinas',
  'set': {'appr_ror': 7.35,
          'appr_cod': 4.59,
          'outcome': 'Partly settled',
          'note': 'The commission required a revenue cut. $647M includes a proposed grid charge; the base rate ask was $611M, later raised to $700M. The company estimated a net cut of $4M a year for '
                  'four years, then a $56M rise.',
          'src_type': 'order',
          'src': 'NCUC order, Docket No. E-7, Sub 1146, Jun 22, 2018 (2018 orders book, page 769)',
          'url': 'https://www.ncuc.gov/documents/orders2018.pdf'},
  'was': {'outcome': 'Not stated',
          'note': "The company estimated a net cut of $4M a year for four years, then a $56M rise, before the commission's review of the figures.",
          'src_type': 'press',
          'src': 'Duke Energy 8-K order summary, June 2018',
          'url': 'https://www.sec.gov/Archives/edgar/data/1326160/000110465918041915/a18-16012_1ex99d1.htm'},
  'fsrc': {'req_rb': ('Duke Energy 8-K order summary, June 2018', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465918041915/a18-16012_1ex99d1.htm'),
           'appr_rb': ('Duke Energy 8-K order summary, June 2018', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465918041915/a18-16012_1ex99d1.htm'),
           'rb_basis': ('Duke Energy 8-K order summary, June 2018', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465918041915/a18-16012_1ex99d1.htm'),
           'req_ror': ('Duke Energy 8-K order summary, June 2018', 'https://www.sec.gov/Archives/edgar/data/1326160/000110465918041915/a18-16012_1ex99d1.htm')}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1300', '2023-08-18'),
  'utility': 'Duke Energy Progress',
  'set': {'appr_rev': 503.8,
          'note': 'Performance-based rate plan; figures are the total after three yearly steps ($245.7M, $368.6M, $503.8M). The ask was later revised to $692M and a 10.4% ROE.',
          'src_type': 'release',
          'src': 'NCUC report on performance-based regulation, 2025',
          'url': 'https://www.ncuc.gov/reports/2025performancereg.pdf'},
  'was': {'appr_rev': 494.0,
          'note': 'Performance-based rate plan, three yearly steps (Year 1 $233M incl. $136M base); ask later revised to $692M and ROE to 10.4%. Overall rates +11.9% over three years.',
          'src_type': 'press',
          'src': 'Duke Energy 8-K exhibit 99.1 (Aug 2023) on the NCUC order',
          'url': 'https://www.sec.gov/Archives/edgar/data/17797/000110465923093663/tm2324190d1_ex99-1.htm'},
  'fsrc': {'req_roe': ('Duke Energy 8-K exhibit 99.1 (Aug 2023) on the NCUC order', 'https://www.sec.gov/Archives/edgar/data/17797/000110465923093663/tm2324190d1_ex99-1.htm'),
           'req_eq': ('Duke Energy 8-K exhibit 99.1 (Aug 2023) on the NCUC order', 'https://www.sec.gov/Archives/edgar/data/17797/000110465923093663/tm2324190d1_ex99-1.htm'),
           'appr_eq': ('Duke Energy 8-K exhibit 99.1 (Aug 2023) on the NCUC order', 'https://www.sec.gov/Archives/edgar/data/17797/000110465923093663/tm2324190d1_ex99-1.htm'),
           'filed': ('NCUC report on performance-based regulation, 2025', 'https://www.ncuc.gov/reports/2025performancereg.pdf')}},
 {'key': ('TX', 'Electric', 'PUCT 56165', '2024-10-03'),
  'utility': 'AEP Texas',
  'set': {'req_rev': 163.5, 'appr_cod': 4.37, 'src_type': 'order', 'src': 'PUCT order, Docket No. 56165, Oct 3, 2024', 'url': 'https://interchange.puc.texas.gov/Documents/56165_431_1432658.PDF'},
  'was': {'req_rev': 164.0, 'src_type': 'press', 'src': 'AEP presentation, Q3 2024', 'url': 'https://docs.aep.com/docs/newsroom/resources/earnings/2024-11/3Q24EarningsReleasePresentation.pdf'},
  'fsrc': {'req_roe': ('AEP presentation, Q3 2024', 'https://docs.aep.com/docs/newsroom/resources/earnings/2024-11/3Q24EarningsReleasePresentation.pdf'),
           'req_eq': ('AEP presentation, Q3 2024', 'https://docs.aep.com/docs/newsroom/resources/earnings/2024-11/3Q24EarningsReleasePresentation.pdf'),
           'req_rb': ('AEP presentation, Q3 2024', 'https://docs.aep.com/docs/newsroom/resources/earnings/2024-11/3Q24EarningsReleasePresentation.pdf')}},
 {'key': ('NC', 'Electric', 'E-7, Sub 1276', '2023-12-15'),
  'utility': 'Duke Energy Carolinas',
  'set': {'appr_rev': 778.7, 'filed': '2023-01-19', 'note': 'Performance-based rate plan; both figures are the total after three yearly steps (granted: $446.7M, $620.1M, $778.7M).'},
  'was': {'appr_rev': 436.0, 'note': '3-year plan: +$436M, +$174M, +$159M ($768M total).'},
  'fsrc': {'req_rev': ('NCUC report on performance-based regulation, 2025', 'https://www.ncuc.gov/reports/2025performancereg.pdf'),
           'appr_rev': ('NCUC report on performance-based regulation, 2025', 'https://www.ncuc.gov/reports/2025performancereg.pdf'),
           'filed': ('NCUC report on performance-based regulation, 2025', 'https://www.ncuc.gov/reports/2025performancereg.pdf')}},
 {'key': ('NC', 'Electric', 'E-2, Sub 1142', '2018-02-23'),
  'utility': 'Duke Energy Progress',
  'set': {'req_rev': 477.5,
          'appr_ror': 7.09,
          'appr_cod': 4.05,
          'outcome': 'Partly settled',
          'note': "The ask was later lowered to $425.6M. The order left the final dollar figure to be worked out; the approved figure is the company's estimate on the day for the first four years, "
                  'then $193M a year.'},
  'was': {'req_rev': 477.0, 'outcome': 'Not stated', 'note': "Approved figure is the company's estimate on the day of the order for the first four years; $193M a year after that."},
  'fsrc': {'req_rev': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf'),
           'req_roe': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf'),
           'appr_roe': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf'),
           'appr_eq': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf'),
           'appr_ror': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf'),
           'appr_cod': ('NCUC order, Docket No. E-2, Sub 1142, Feb 23, 2018 (2018 orders book, page 130)', 'https://www.ncuc.gov/documents/orders2018.pdf')}},
 {'key': ('GA', 'Electric', '44280', '2022-12-20'),
  'utility': 'Georgia Power',
  'set': {'appr_ror': 7.43},
  'was': {},
  'fsrc': {'req_roe': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324'),
           'appr_roe': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324'),
           'req_eq': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324'),
           'appr_eq': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324'),
           'appr_ror': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324'),
           'filed': ('Georgia PSC final order, Docket No. 44280', 'https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/192550/74324')}},
 {'key': ('TX', 'Electric', 'PUCT 53601', '2023-04-06'),
  'utility': 'Oncor Electric Delivery',
  'set': {'req_rev': 250.7,
          'filed': '2022-05-13',
          'req_ror': 7.05,
          'appr_ror': 6.65,
          'appr_cod': 4.39,
          'note': "ROE cut 25 bp from baseline for slow interconnections; acquisition premium and $65M capitalized benefit costs excluded. The $79M is the company's figure; the order sets total base "
                  'revenue of $5,547.5M and states no dollar increase.'},
  'was': {'req_rev': 251.0, 'filed': '2022-05', 'note': 'ROE cut 25 bp from baseline for slow interconnections; acquisition premium and $65M capitalized benefit costs excluded.'},
  'fsrc': {'req_rev': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'appr_roe': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'appr_eq': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'req_ror': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'appr_ror': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'appr_cod': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF'),
           'filed': ('PUCT order on rehearing, Docket No. 53601, Jun 30, 2023', 'https://interchange.puc.texas.gov/Documents/53601_938_1307473.PDF')}},
 {'key': ('TX', 'Electric', 'PUCT 51415', '2022-01-14'),
  'utility': 'Southwestern Electric Power (Texas)',
  'set': {'filed': '2020-10-14', 'appr_eq': 49.37, 'appr_ror': 6.69, 'appr_cod': 4.18},
  'was': {'filed': '2020-10-13'},
  'fsrc': {'appr_roe': ('PUCT order, Docket No. 51415, Jan 14, 2022', 'https://interchange.puc.texas.gov/Documents/51415_705_1180622.PDF'),
           'appr_eq': ('PUCT order, Docket No. 51415, Jan 14, 2022', 'https://interchange.puc.texas.gov/Documents/51415_705_1180622.PDF'),
           'appr_ror': ('PUCT order, Docket No. 51415, Jan 14, 2022', 'https://interchange.puc.texas.gov/Documents/51415_705_1180622.PDF'),
           'appr_cod': ('PUCT order, Docket No. 51415, Jan 14, 2022', 'https://interchange.puc.texas.gov/Documents/51415_705_1180622.PDF'),
           'filed': ('PUCT order, Docket No. 51415, Jan 14, 2022', 'https://interchange.puc.texas.gov/Documents/51415_705_1180622.PDF')}},
 {'key': ('IL', 'Electric', '22-0486', '2023-12-14'),
  'utility': 'Commonwealth Edison (ComEd)',
  'set': {'appr_ror': 6.57,
          'appr_cod': 4.22,
          'note': '4-year totals (2024-27); 4-1 vote. The overall return and debt cost are for 2024. ICC rejected the multi-year grid plan and ordered a refiling.'},
  'was': {'note': '4-year totals (2024-27); 4-1 vote. ICC rejected the multi-year grid plan and ordered a refiling.'},
  'fsrc': {'appr_roe': ('ICC order, Docket 22-0486, Dec 14, 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_87_1381977.PDF'),
           'appr_eq': ('ICC order, Docket 22-0486, Dec 14, 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_87_1381977.PDF'),
           'appr_ror': ('ICC order, Docket 22-0486, Dec 14, 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_87_1381977.PDF'),
           'appr_cod': ('ICC order, Docket 22-0486, Dec 14, 2023 (copy filed with the Texas PUC)', 'https://interchange.puc.texas.gov/Documents/56211_87_1381977.PDF')}},
 {'key': ('MD', 'Electric', 'Case 9630', '2020-07-14'),
  'utility': 'Delmarva Power & Light (MD)',
  'set': {'req_rev': 18.5,
          'outcome': 'Fully litigated',
          'note': "A law judge's proposed order, upheld by the commission (Order No. 89576). The ask is the first request; the company's later figure was $17M."},
  'was': {'req_rev': 17.0, 'outcome': 'Not stated', 'note': "A law judge's proposed order, adopted by the commission."},
  'fsrc': {'req_rev': ('MD PSC annual report, 2020', 'https://psc.maryland.gov/wp-content/uploads/2020-MD-PSC-Annual-Report.pdf'),
           'filed': ('MD PSC annual report, 2020', 'https://psc.maryland.gov/wp-content/uploads/2020-MD-PSC-Annual-Report.pdf')}}]

# Updates 7, collected Dec 22, 2026. Fills blanks only.
_xd = ("Exelon presentation, Q3 2026", "https://investors.exeloncorp.com/static-files/88efb612-4b9f-411f-a70f-2cf3506493ac")
UPD += [
    dict(key=("MD", "Electric", "Case No. 9820", "2026-08-28"), set=dict(appr_eq=50.5), fsrc=dict(appr_eq=_xd), was={}),
]

# Updates 8, collected Dec 23, 2026. Fills blanks only. All from commission orders; some are copies filed as exhibits in PUCT Docket 56211.
_p = "https://interchange.puc.texas.gov/Documents/56211_"
_ma = ("MA DPU order 22-22, Nov 30, 2022 (copy filed at the Texas PUC)", _p + "87_1381999.PDF")
_ma2 = ("MA DPU order 22-22, Nov 30, 2022 (copy filed at the Texas PUC)", _p + "87_1381998.PDF")
_ma0 = ("MA DPU order 22-22, Nov 30, 2022 (copy filed at the Texas PUC)", _p + "87_1381994.PDF")
_in = ("IURC order and settlement, Cause 45576, Feb 23, 2022 (copy filed at the Texas PUC)", _p + "263_1399003.PDF")
_wa = ("WA UTC Order 08, Docket UE-230172 (copy filed at the Texas PUC)", _p + "263_1399030.PDF")
_s = dict(filed="2022-01-14", req_roe=10.5, appr_roe=9.8, req_eq=53.21, appr_eq=53.21, req_ror=7.43, appr_ror=7.06, req_cod=3.93, appr_cod=3.93, req_rb=4263.663, appr_rb=3930.069,
          roe_why="The department put the ROE at the lower end of the upper half of its reasonable range, weighing the new performance-based rate plan and the company's credit rating relative to its peers.",
          note="Includes a performance-based ratemaking plan.")
UPD += [
    dict(key=("MA", "Electric", "D.P.U. 22-22", "2022-11-30"), set=_s, fsrc={k: (_ma0 if k == "filed" else _ma2 if k == "roe_why" else _ma) for k in _s if k != "note"}, was=dict(note="Includes a performance-based ratemaking plan. ROE not stated in the report.")),
    dict(key=("IN", "Electric", "Cause 45576", "2022-02-23"), set=dict(appr_roe=9.7, appr_ror=5.78, appr_rb=5125.56, rb_basis="Indiana share, original cost"),
         fsrc={k: _in for k in ("appr_roe", "appr_ror", "appr_rb", "rb_basis")}, was={}),
    dict(key=("WA", "Electric", "UE-230172", "2024-03-19"), set=dict(appr_ror=7.29), fsrc=dict(appr_ror=_wa), was={}),
]
for _sv in ("Electric", "Gas"):
    UPD.append(dict(key=("WI", _sv, "6680-UR-124", "2023-12-20"), set=dict(appr_ror=7.29, appr_cod=4.36), fsrc={}, was={}))

# Verify 03, collected Dec 23, 2026: "verify" rows checked against an official document.
# 10 labels cleared (src_type, src and url replaced); 16 rows corrected or filled where the label stays.
# "was" keeps the old source and old figure. Figures the commission document does not state keep a link to the old source in fsrc.
# Written against data-update-07. Paste LAST: some entries change the docket.
UPD += [{'key': ('LA', 'Electric', 'U-35441', '2023-01-18'),
  'utility': 'Southwestern Electric Power (Louisiana)',
  'set': {'note': 'The ask was later lowered to $95M. The commission accepted an uncontested partial settlement with no objection: a net $27M increase and a new three-year rate plan. A tax issue was '
                  'left for a later hearing.',
          'src_type': 'release',
          'src': 'Louisiana PSC meeting transcript, Jan 18, 2023',
          'url': 'https://lpsc.louisiana.gov/docs/transcripts/January%202023%20B&E%20Transcript.pdf'},
  'was': {'note': 'The ask was later lowered to $95M. The commission accepted an uncontested partial settlement unanimously.',
          'src_type': 'press',
          'src': 'AEP 10-K rate matters note, 2022',
          'url': 'https://www.sec.gov/Archives/edgar/data/1702494/000000490423000011/R10.htm'},
  'fsrc': {'req_rev': ('AEP 10-K rate matters note, 2022', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490423000011/R10.htm'),
           'req_roe': ('AEP 10-K rate matters note, 2022', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490423000011/R10.htm'),
           'filed': ('AEP 10-K rate matters note, 2022', 'https://www.sec.gov/Archives/edgar/data/1702494/000000490423000011/R10.htm')}},
 {'key': ('LA', 'Electric', 'U-36959', '2024-08-14'),
  'utility': 'Entergy Louisiana',
  'set': {'src_type': 'release', 'src': 'Louisiana PSC meeting transcript, Aug 14, 2024', 'url': 'https://lpsc.louisiana.gov/docs/transcripts/August-14-2024-BE.pdf'},
  'was': {'src_type': 'press', 'src': 'Entergy 10-K rate note, 2025', 'url': 'https://www.sec.gov/Archives/edgar/data/7323/000006598426000174/R11.htm'},
  'fsrc': {'filed': ('Entergy 10-K rate note, 2025', 'https://www.sec.gov/Archives/edgar/data/7323/000006598426000174/R11.htm')}},
 {'key': ('NM', 'Electric', '22-00270-UT', '2024-01-03'),
  'utility': 'Public Service Co. of New Mexico (PNM)',
  'set': {'req_roe': 10.25,
          'req_ror': 8.77,
          'appr_ror': 6.21,
          'note': 'Equity ratio from the company. PNM also had to return $38.4M to customers.',
          'src_type': 'release',
          'src': 'NMPRC annual report, 2024',
          'url': 'https://www.prc.nm.gov/wp-content/uploads/2025/01/NMPRC-Annual-Report-2024-FINAL-2.0.pdf'},
  'was': {'note': "Ask confirmed by the commission's release; granted amount, ROE and equity ratio from the company. PNM also had to return $38.4M to customers.",
          'src_type': 'press',
          'src': 'PNM news release, Jan 4, 2024',
          'url': 'https://stocktitan.net/news/PNM/nmprc-issues-decision-in-pnm-rate-ffcbksp53b55.html'},
  'fsrc': {'appr_eq': ('PNM news release, Jan 4, 2024', 'https://stocktitan.net/news/PNM/nmprc-issues-decision-in-pnm-rate-ffcbksp53b55.html')}},
 {'key': ('NJ', 'Electric', 'ER17030308', '2017-09-22'),
  'utility': 'Atlantic City Electric',
  'set': {'appr_rb': 1316.2,
          'appr_cod': 5.56,
          'rb_basis': 'granted rate base for settlement purposes; asked is rounded',
          'note': 'Both figures leave out sales tax. The ask is as updated in July 2017; the first was $70.2M and a later update was $84.6M. With sales tax the grant is $45.8M.',
          'src_type': 'order',
          'src': 'NJ BPU order, Sep 22, 2017',
          'url': 'https://nj.gov/bpu/pdf/boardorders/2017/20170922/9-22-17-2D.pdf'},
  'was': {'appr_rb': 1300,
          'rb_basis': 'rounded',
          'src_type': 'press',
          'src': 'Exelon presentation, Nov 2, 2017',
          'url': 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'},
  'fsrc': {'req_eq': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'req_rb': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm'),
           'req_ror': ('Exelon presentation, Nov 2, 2017', 'https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm')}},
 {'key': ('GA', 'Electric', '44280', '2022-12-20'),
  'utility': 'Georgia Power',
  'set': {'note': '3-year total, approximate; 4-1 vote; the commission modified the staff stipulation. Earnings band 9.5% to 11.9%.',
          'src_type': 'release',
          'src': 'Georgia PSC annual report, 2022',
          'url': 'https://psc.ga.gov/site/downloads/annual_reports/2022_GAPSC_Annual_Report.pdf'},
  'was': {'note': '3-year total; 4-1 vote; Commission modified the staff stipulation.',
          'src_type': 'press',
          'src': 'WABE / GPB report, Dec 20, 2022',
          'url': 'https://www.wabe.org/state-regulators-approve-1-8b-georgia-power-rate-increase/'}},
 {'key': ('TX', 'Gas', 'n/s (Atmos Cities 2026 rate review)', '2026-10-01'),
  'utility': 'Atmos Energy (Mid-Tex)',
  'set': {'req_rev': 291.1,
          'note': 'Yearly rate review settled with a group of cities rather than decided by the state; each city passes its own ordinance. Figures are system-wide. Date is when the new rates began.',
          'src_type': 'order',
          'src': 'City of Seymour, Texas, Ordinance 2026-06, Aug 20, 2026',
          'url': 'https://cityofseymour.org/notices/ordinance-2026-06/'},
  'was': {'req_rev': 291.0,
          'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began.',
          'src_type': 'press',
          'src': 'KERA News report, Aug 20, 2026',
          'url': 'https://www.keranews.org/news/2026-08-20/denton-residents-will-see-atmos-gas-rates-increase-on-oct-1'},
  'fsrc': {'filed': ('City of Seymour, Texas, Ordinance 2026-06, Aug 20, 2026', 'https://cityofseymour.org/notices/ordinance-2026-06/'),
           'bill': ('KERA News report, Aug 20, 2026', 'https://www.keranews.org/news/2026-08-20/denton-residents-will-see-atmos-gas-rates-increase-on-oct-1'),
           'req_rev': ('City of Frost, Texas, council packet, Sep 21, 2026', 'https://cityoffrost.municipalimpact.com/documents/340/09.21.26_Council_Packet_FINAL_CORRECTED_on_9.15.26.pdf')}},
 {'key': ('HI', 'Electric', '2018-0368', '2020-07-28'),
  'utility': 'Hawaii Electric Light',
  'set': {'note': 'No change in rates (Decision and Order No. 37237).',
          'src_type': 'release',
          'src': 'HI PUC annual report, fiscal year 2020',
          'url': 'https://puc.hawaii.gov/wp-content/uploads/2021/02/PUC-Annual-Report-FY2020.pdf'},
  'was': {'note': 'No change in rates.',
          'src_type': 'press',
          'src': 'Hawaiian Electric Industries 10-Q regulatory note, Q3 2020',
          'url': 'https://www.sec.gov/Archives/edgar/data/46207/000035470720000122/R12.htm'},
  'fsrc': {'req_rev': ('HI PUC annual report, fiscal year 2020', 'https://puc.hawaii.gov/wp-content/uploads/2021/02/PUC-Annual-Report-FY2020.pdf'),
           'req_roe': ('HI PUC annual report, fiscal year 2020', 'https://puc.hawaii.gov/wp-content/uploads/2021/02/PUC-Annual-Report-FY2020.pdf'),
           'appr_roe': ('HI PUC Decision and Order No. 37387, Oct 22, 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC179_.PDF'),
           'appr_eq': ('HI PUC Decision and Order No. 37387, Oct 22, 2020', 'https://data.capitol.hawaii.gov/sessions/session2021/Bills/DC179_.PDF'),
           'req_rb': ('HI PUC annual report, fiscal year 2020', 'https://puc.hawaii.gov/wp-content/uploads/2021/02/PUC-Annual-Report-FY2020.pdf'),
           'appr_rb': ('Hawaiian Electric Industries 10-Q regulatory note, Q3 2020', 'https://www.sec.gov/Archives/edgar/data/46207/000035470720000122/R12.htm'),
           'rb_basis': ('Hawaiian Electric Industries 10-Q regulatory note, Q3 2020', 'https://www.sec.gov/Archives/edgar/data/46207/000035470720000122/R12.htm'),
           'req_ror': ('HI PUC annual report, fiscal year 2020', 'https://puc.hawaii.gov/wp-content/uploads/2021/02/PUC-Annual-Report-FY2020.pdf'),
           'appr_ror': ('Hawaiian Electric Industries 10-Q regulatory note, Q3 2020', 'https://www.sec.gov/Archives/edgar/data/46207/000035470720000122/R12.htm')}},
 {'key': ('NY', 'Gas', '23-G-0225 (2026 rate freeze)', '2026-11-19'),
  'utility': 'Brooklyn Union Gas (KEDNY, National Grid)',
  'set': {'note': "Holds the 2024 plan's rates for another year, to Mar 31, 2028 (Case 26-G-0384). A surcharge of up to 2.5% for property taxes and site cleanup can start in May 2028.",
          'src_type': 'release',
          'src': 'NY PSC news release, Nov 19, 2026',
          'url': 'https://dps.ny.gov/news/psc-approves-rate-freeze-national-grids-downstate-gas-companies-through-march-2028'},
  'was': {'note': "Extends the 2024 plan's rates for a year, to Mar 31, 2028. A bill surcharge of 2% to 3% is planned after that.",
          'src_type': 'press',
          'src': 'States Newsroom report, Nov 20, 2026',
          'url': 'https://www.newsfromthestates.com/node/439375'}},
 {'key': ('NY', 'Gas', '23-G-0226 (2026 rate freeze)', '2026-11-19'),
  'utility': 'KeySpan Gas East (KEDLI, National Grid)',
  'set': {'note': "Holds the 2024 plan's rates for another year, to Mar 31, 2028 (Case 26-G-0384). A surcharge of up to 2.5% for property taxes and site cleanup can start in May 2028.",
          'src_type': 'release',
          'src': 'NY PSC news release, Nov 19, 2026',
          'url': 'https://dps.ny.gov/news/psc-approves-rate-freeze-national-grids-downstate-gas-companies-through-march-2028'},
  'was': {'note': "Extends the 2024 plan's rates for a year, to Mar 31, 2028. A bill surcharge of 2% to 3% is planned after that.",
          'src_type': 'press',
          'src': 'States Newsroom report, Nov 20, 2026',
          'url': 'https://www.newsfromthestates.com/node/439375'}},
 {'key': ('UT', 'Electric', '24-035-04 (2026 settlement)', '2026-07-31'),
  'utility': 'Rocky Mountain Power (Utah)',
  'set': {'appr_roe': 9.65,
          'appr_eq': 49.4,
          'note': 'Settles the appeal of the Apr 2025 order with $93M a year more, about 3.8% over current base rates. The ROE is the level above which the company must share earnings; the equity '
                  'share is approximate. No new rates from a general rate case before Jan 1, 2029.',
          'src_type': 'order',
          'src': 'Utah PSC order, Docket No. 24-035-04, Jul 31, 2026',
          'url': 'https://pscdocs.utah.gov/electric/24docs/2403504/3462922403504,2303540,2303544,and2403501oass7-31-2026.pdf'},
  'was': {'note': 'Settles the appeal of the Apr 2025 order: 4.2% more on general rates, on top of the 4.7% granted then. The company agreed to seek no more increases through 2028.',
          'src_type': 'press',
          'src': 'KSL report, Jul 6, 2026; Utah PSC list of 2026 orders',
          'url': 'https://www.ksl.com/article/51594549/rocky-mountain-power-proposes-settlement-in-utah-rate-conflict'},
  'fsrc': {'bill': ('KSL report, Jul 6, 2026; Utah PSC list of 2026 orders', 'https://www.ksl.com/article/51594549/rocky-mountain-power-proposes-settlement-in-utah-rate-conflict')}},
 {'key': ('DE', 'Electric', '22-0897', '2024-04-24'),
  'utility': 'Delmarva Power & Light (Delaware)',
  'set': {'appr_cod': 4.29,
          'appr_ror': 6.97,
          'filed': '2022-12-15',
          'note': 'Date is when the new rates began. The settlement is for $42.25M, which includes money already collected through a system improvement charge; the company reports $27.8M without it. '
                  'On the larger basis the first ask was $72.3M.'},
  'was': {'note': 'Date is when the new rates began.'},
  'fsrc': {'appr_ror': ('Draft order posted for the Delaware PSC meeting of Apr 18, 2024',
                        'https://depsc.delaware.gov/wp-content/uploads/sites/54/2024/04/Regular-Item-1f-Docket-22-0897-Order-10395-04-18-2024.pdf'),
           'appr_cod': ('Draft order posted for the Delaware PSC meeting of Apr 18, 2024',
                        'https://depsc.delaware.gov/wp-content/uploads/sites/54/2024/04/Regular-Item-1f-Docket-22-0897-Order-10395-04-18-2024.pdf'),
           'filed': ('Draft order posted for the Delaware PSC meeting of Apr 18, 2024',
                     'https://depsc.delaware.gov/wp-content/uploads/sites/54/2024/04/Regular-Item-1f-Docket-22-0897-Order-10395-04-18-2024.pdf')}},
 {'key': ('IL', 'Electric', '25-0383', '2025-12-18'),
  'utility': 'Commonwealth Edison (ComEd)',
  'set': {},
  'was': {},
  'fsrc': {'req_rev': ('ICC news release, Dec 18, 2025', 'https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/32031-121825-12.18.25-comed-reconciliation.pdf.pdf')}},
 {'key': ('DE', 'Gas', '24-1044', '2026-01-01'),
  'utility': 'Delmarva Power & Light (Delaware gas)',
  'set': {'filed': '2024-09-20',
          'note': 'Date is when the new rates began. The settlement is for $29.5M, which includes money already collected through a system improvement charge; the company reports $21.5M without it.'},
  'was': {'note': 'Date is when the new rates began.'},
  'fsrc': {'filed': ('Joint motion on the settlement, Delaware PSC Docket No. 24-1044, Nov 2025',
                     'https://depsc.delaware.gov/wp-content/uploads/sites/54/2025/11/Consent-Item-9a-Docket-24-1044-JointMotion-11-19-2025.pdf')}},
 {'key': ('NM', 'Electric', 'n/s', '2025-05-15'),
  'utility': 'Public Service Co. of New Mexico (PNM)',
  'set': {'docket': '24-00089-UT', 'req_rev': 174.3},
  'was': {'docket': 'n/s'},
  'fsrc': {'req_rev': ('NMPRC annual report, 2024', 'https://www.prc.nm.gov/wp-content/uploads/2025/01/NMPRC-Annual-Report-2024-FINAL-2.0.pdf'),
           'filed': ('NMPRC annual report, 2024', 'https://www.prc.nm.gov/wp-content/uploads/2025/01/NMPRC-Annual-Report-2024-FINAL-2.0.pdf')}},
 {'key': ('OK', 'Electric', 'PUD 2023-000087', '2025-03-27'),
  'utility': 'Oklahoma Gas and Electric',
  'set': {},
  'was': {},
  'fsrc': {'req_rev': ('Oklahoma Corporation Commission release, Mar 27, 2025', 'https://oklahoma.gov/occ/news/news-feed/2025/corporation-commissioners-affirm-interim-og-e-rates.html'),
           'appr_rev': ('Oklahoma Corporation Commission release, Mar 27, 2025', 'https://oklahoma.gov/occ/news/news-feed/2025/corporation-commissioners-affirm-interim-og-e-rates.html')}},
 {'key': ('DC', 'Electric', 'FC 1139', '2017-07-25'),
  'utility': 'Potomac Electric Power (Pepco DC)',
  'set': {'appr_rb': 1614.8, 'rb_basis': 'asked is rounded', 'note': 'Order No. 18846.'},
  'was': {'appr_rb': 1600, 'rb_basis': 'rounded'},
  'fsrc': {'req_rev': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html'),
           'appr_rev': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html'),
           'appr_rb': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html'),
           'rb_basis': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html'),
           'appr_ror': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html'),
           'filed': ('DC PSC annual report, 2017', 'https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html')}},
 {'key': ('OH', 'Electric', 'n/s (Duke Ohio 2017 electric case)', '2018-12-19'),
  'utility': 'Duke Energy Ohio',
  'set': {'docket': '17-32-EL-AIR',
          'req_rev': 15.4,
          'appr_ror': 7.54,
          'filed': '2017-03-02',
          'note': "The settlement kept the ROE at its earlier level. The commission's release says the cut is more than $19M a year."},
  'was': {'docket': 'n/s (Duke Ohio 2017 electric case)', 'req_rev': 15.0, 'filed': '2017-03', 'note': 'The settlement kept the ROE at its earlier level.'},
  'fsrc': {'req_rev': ('PUCO news release, Dec 19, 2018', 'https://www.duke-energyohiocbp.com/Portals/0/Documents/PUCO_adopts_agreement_in_Duke_Energy_Ohio_rate_cases.pdf'),
           'appr_ror': ('PUCO news release, Dec 19, 2018', 'https://www.duke-energyohiocbp.com/Portals/0/Documents/PUCO_adopts_agreement_in_Duke_Energy_Ohio_rate_cases.pdf'),
           'filed': ('PUCO news release, Dec 19, 2018', 'https://www.duke-energyohiocbp.com/Portals/0/Documents/PUCO_adopts_agreement_in_Duke_Energy_Ohio_rate_cases.pdf')}},
 {'key': ('MS', 'Electric', '2019-UN-219 (2025 plan)', '2025-06-17'),
  'utility': 'Mississippi Power',
  'set': {'appr_rev': 41.2},
  'was': {'appr_rev': 41.0},
  'fsrc': {'appr_rev': ('Mississippi Public Utilities Staff report, 2025', 'https://www.psc.ms.gov/sites/default/files/Documents/MPUS-2025-Annual-Report.pdf')}},
 {'key': ('KS', 'Electric', '18-WSEE-328-RTS', '2018-09-27'),
  'utility': 'Evergy Kansas Central',
  'set': {},
  'was': {},
  'fsrc': {'appr_rev': ('Kansas Corporation Commission report to the legislature, 2019', 'https://www.kcc.ks.gov/images/PDFs/legislative-reports/2019-Utilities--Common-Carriers-Report.pdf')}},
 {'key': ('KS', 'Electric', '18-KCPE-480-RTS', '2018-12-13'),
  'utility': 'Evergy Kansas Metro',
  'set': {},
  'was': {},
  'fsrc': {'appr_rev': ('Kansas Corporation Commission report to the legislature, 2020',
                        'https://www.kcc.ks.gov/images/PDFs/legislative-reports/2020%20Utilities%20&%20Common%20Carriers%20Report.pdf')}},
 {'key': ('IL', 'Electric', '22-0487 (to verify)', '2023-12-14'),
  'utility': 'Ameren Illinois',
  'set': {'docket': '22-0487'},
  'was': {'docket': '22-0487 (to verify)'},
  'fsrc': {'req_roe': ('ICC news release, Dec 14, 2023',
                       'https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/29425-icc-rejects-comed-and-ameren-illinois-multi-year-integrated-grid-plans.pdf'),
           'appr_roe': ('ICC news release, Dec 14, 2023',
                        'https://www.illinois.gov/content/dam/soi/en/web/illinois/iisnewsattachments/29425-icc-rejects-comed-and-ameren-illinois-multi-year-integrated-grid-plans.pdf')}},
 {'key': ('AZ', 'Electric', 'E-01345A-19-0236', '2021-11-02'),
  'utility': 'Arizona Public Service',
  'set': {'appr_roe': 8.7,
          'note': '3-2 vote cut revenues by about $119M. The 8.7% ROE is 8.9% less 0.2 points for poor customer service; an appeals court threw out that cut in Mar 2023, along with the denial of '
                  '$215.5M of plant upgrade costs.'},
  'was': {'note': '3-2 vote cut revenues by about $119M and reduced the ROE; APS later sued. ROE figure to be added from the decision.'},
  'fsrc': {'appr_roe': ('Arizona Court of Appeals opinion, Mar 7, 2023, on Decision No. 78317', 'https://caselaw.findlaw.com/court/az-court-of-appeals/2192053.html')}},
 {'key': ('MT', 'Gas', '2024.05.061', '2025-10-09'),
  'utility': 'Montana-Dakota Utilities (Montana gas)',
  'set': {'req_rev': 9.4},
  'was': {},
  'fsrc': {'req_rev': ('Montana PSC status report to the legislature, July 2025', 'https://archive.legmt.gov/content/Committees/Interim/2025-2026/ETIC/July-2025/PSC_Status_of_Dockets7-2025.pdf')}},
 {'key': ('CO', 'Electric', 'n/s (PSCo 2022 electric case)', '2023-08-16'),
  'utility': 'Public Service Co. of Colorado',
  'set': {'docket': '22AL-0530E'},
  'was': {'docket': 'n/s (PSCo 2022 electric case)'}},
 {'key': ('CO', 'Gas', 'n/s (Rocky Mountain Natural Gas 2022 case)', '2023-07-12'),
  'utility': 'Rocky Mountain Natural Gas (Black Hills)',
  'set': {'docket': '22AL-0426G'},
  'was': {'docket': 'n/s (Rocky Mountain Natural Gas 2022 case)'},
  'fsrc': {'req_rev': ('Colorado Office of the Utility Consumer Advocate report, FY 2024', 'https://dora.colorado.gov/sites/dora/files/documents/FY2024-UCA-SMART-Act-Report.pdf')}},
 {'key': ('MO', 'Gas', 'GR-2021-0108', '2021-11-12'),
  'utility': 'Spire Missouri',
  'set': {'filed': '2020-12-11'},
  'was': {},
  'fsrc': {'filed': ('Missouri PSC amended report and order, Nov 12, 2021', 'https://efis.psc.mo.gov/Document/Display/140394')}}]

# Updates 9, collected Dec 23, 2026. Indiana rows filled from the full commission orders. Fills blanks only.
_ip = "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/%s/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=%s"
_all = "share of all capital, including zero-cost items"
def _u(docket, date, url, service="Electric", **s):
    src = ("IURC order, " + (docket if docket.startswith("Cause") else "Cause " + docket), url)
    if "appr_eq" in s: s["eq_basis"] = _all
    return dict(key=("IN", service, docket, date), set=s, fsrc={k: src for k in s}, was={})
UPD += [
    _u("45253", "2020-06-29", _ip % ("7b316e6f-1bba-ea11-a812-001dd8018831", "45253%20ORDER%20062920.pdf"),
       appr_eq=40.98, appr_ror=5.71, appr_cod=4.5, appr_rb=10195.192,
       roe_why="The commission lowered the ROE because the company had underspent on tree trimming: its cycle ran closer to 16 years than the five it proposed."),
    _u("Cause 45911", "2024-04-17", _ip % ("18b84341-27f8-ee11-904b-001dd80b8474", "ord_45911_041724.pdf"), filed="2023-06-28", appr_eq=44.36, appr_ror=6.85, appr_cod=4.9, appr_rb=3444.878),
    _u("Cause 45933", "2024-05-08", _ip % ("5474593e-480d-ef11-9f89-001dd8033b8c", "ord_45933_05082024.pdf"), filed="2023-08-09", req_roe=10.5, appr_roe=9.85, appr_eq=42.93, appr_ror=6.12, appr_cod=4.58, appr_rb=5444.606, rb_basis="Indiana share, original cost"),
    _u("Cause 45990", "2025-02-03", _ip % ("4355f179-6be2-ef11-8eea-001dd8067cf7", "ord_45990_020325.pdf"), filed="2023-12-05", req_roe=10.4, appr_roe=9.8, appr_eq=48.28, appr_ror=6.77, appr_cod=5.12, appr_rb=2769.852),
]

# Updates 10, collected Dec 23, 2026. Fills one blank.
_dc = ("DC PSC, A Decade of Change and Action 2013-2023", "https://dcpsc.org/getattachment/About-PSC/About-the-Commission/History/DCPSC-A-Decade-of-Change-and-Action-2013-2023-(1).pdf.aspx?lang=en-US")
UPD += [
    dict(key=("DC", "Electric", "FC 1156", "2021-06-08"), set=dict(appr_roe=9.275), fsrc=dict(appr_roe=_dc), was={}),
]

# Updates 11, collected Dec 23, 2026. Fills blanks from full orders.
_t = "https://interchange.puc.texas.gov/Documents/56211_263_%s.PDF"
_a1 = ("ACC Decision 79065 (copy filed at the Texas PUC)", _t % "1398995")
_wo = ("WA UTC Order 08, Docket UE-230172 (copy filed at the Texas PUC)", _t % "1399029")
_wp = ("WA UTC Order 08, Docket UE-230172, second part (copy filed at the Texas PUC)", _t % "1399030")
UPD += [
    dict(key=("AZ", "Electric", "E-01933A-22-0107", "2023-08-08"),
         set=dict(req_rev=159.0, appr_rev=100.13, filed="2022-06-17", req_eq=54.32, appr_eq=54.32, appr_ror=6.93, appr_cod=3.82, appr_rb=3567.575, rb_basis="original cost; fair value is $5,193.4M",
                  note="Non-fuel revenue. The company later lowered its ROE request to 9.75%. No extra return on the fair value increment (0.66% requested).",
                  roe_why="A judge recommended 9.4% plus a small return on the fair value increment. At the meeting the company accepted 9.55% with none."),
         fsrc={k: _a1 for k in ("req_rev", "appr_rev", "req_eq", "appr_eq", "appr_ror", "appr_cod", "appr_rb", "roe_why", "filed")},
         was=dict(note="0% return on fair value increment (0.66% requested). Docket number to verify.")),
    dict(key=("WA", "Electric", "UE-230172", "2024-03-19"),
         set=dict(req_rev=26.8, req_roe=10.3, req_eq=51.27, req_ror=7.6, filed="2023-03-17", note="Year 2 +$21.1M. The settlement set an overall return but no specific ROE."),
         fsrc={"req_rev": _wo, "filed": _wo, "req_roe": _wp, "req_eq": _wp, "req_ror": _wp}, was=dict(note="Year 2 +$21.1M.")),
]

# Updates 12, collected Dec 23, 2026. Fills missing figures for Minnesota Power, Georgia Power and Massachusetts Electric.
_m = ("Settlement in Minnesota Docket E-015/GR-23-155 (copy filed at the Texas PUC)", "https://interchange.puc.texas.gov/Documents/56211_263_1399013.PDF")
_g = ("Georgia PSC order approving the rate plan extension, Docket 44280, July 1, 2025", "https://services.psc.ga.gov/api/v1/External/Public/Get/Document/DownloadFile/223495/104714")
_n = ("National Grid announcement, Oct 1, 2024 (6-K)", "https://www.sec.gov/Archives/edgar/data/1004315/000165495424012604/a5357g.htm")
UPD += [
    dict(key=("MN", "Electric", "E-015/GR-23-155 (to verify)", "2024-10-24"),
         set=dict(filed="2023-11-01", req_roe=10.3, req_eq=53.0, appr_eq=53.0, req_ror=7.5286, appr_ror=7.253, req_cod=4.4035, appr_cod=4.4035),
         fsrc={k: _m for k in ("filed", "req_roe", "req_eq", "appr_eq", "req_ror", "appr_ror", "req_cod", "appr_cod")}, was={}),
    dict(key=("GA", "Electric", "n/s", "2025-07-01"), utility="Georgia Power",
         set=dict(appr_roe=10.5, note="Base rates frozen through at least 2028 under a stipulation with the PSC's Public Interest Advocacy Staff. The 10.5% ROE from the 2022 case carries over. Hurricane Helene and other storm costs were left to a 2026 filing."),
         fsrc=dict(appr_roe=_g, note=_g),
         was=dict(note="Base rates frozen through at least 2028 under a stipulation with PSC Public Interest Advocacy Staff; Hurricane Helene and other storm costs left to a 2026 filing. The PSC's Dec 2025 advisory confirms the freeze runs to end-2028.")),
    dict(key=("MA", "Electric", "D.P.U. 23-150", "2024-09-30"),
         set=dict(appr_rev=79.6, appr_eq=52.83, note="First year of a five-year plan. Five-tier low-income discount approved."),
         fsrc=dict(appr_rev=_n, appr_eq=_n),
         was=dict(note="Department cut the initial revenue deficiency by about 40%; exact granted figure is in the order's Schedule 1. Five-tier low-income discount approved.")),
]

# verify-04: three Michigan rows confirmed by the commission's own releases. Written against data-update-12; paste last.
# No docket changes.
_mu = "https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/"
_r1 = ("MPSC news release, Aug 28, 2018", _mu + "068t0000002STNoAAO")
_r2 = ("MPSC news release, Jan 23, 2020", _mu + "068t0000009StIuAAK")
_r3 = ("MPSC news release, May 23, 2019", _mu + "068t0000004xejNAAQ")
_c = ("Consumers Energy 2018 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000081115619000003/R11.htm")
_a = ("AEP 2019 annual report", "https://docs.aep.com/docs/investors/AnnualReportsProxies/docs/19annrep/2019AnnualReportAppendixAtoProxy.pdf")
_g = ("Michigan Attorney General release, May 23, 2019", "https://www.michigan.gov/ag/news/press-releases/2019/05/23/ag-nessel-reverses-rate-increase-trend-for-michigan-utility-customers")
UPD += [
 dict(key=("MI", "Gas", "U-18424", "2018-08-28"), utility="Consumers Energy",
  set=dict(req_rev=178.2, appr_rev=10.6, appr_eq=52.5, bill=0.44, bill_note="residential customer using 100 ccf",
   note="The 2017 federal tax cut lowered the request during the case. A $49M tax credit ended at the same time, per the company.",
   src_type="release", src=_r1[0], url=_r1[1]),
  was=dict(req_rev=178.0, appr_rev=11.0, src_type="press", src=_c[0], url=_c[1],
   note="The 2017 federal tax cut lowered the request to $60M during the case. A $49M tax credit ended at the same time."),
  fsrc=dict(req_roe=_c)),
 dict(key=("MI", "Electric", "U-20359", "2020-01-23"), utility="Indiana Michigan Power",
  set=dict(req_rev=58.5, appr_eq=46.56, appr_ror=6.08, bill=12.14, bill_note="residential customer using 500 kWh, +15.03%",
   src_type="release", src=_r2[0], url=_r2[1]),
  was=dict(src_type="press", src=_a[0], url=_a[1]), fsrc={}),
 dict(key=("MI", "Electric", "U-20276", "2019-05-23"), utility="Upper Peninsula Power",
  set=dict(req_rev=9.982604, appr_roe=9.9, appr_eq=54.0,
   note="Most residential customers saw a decrease of about 1.55%; the Iron River area saw an increase of about 2.3%.",
   src_type="release", src=_r3[0], url=_r3[1]),
  was=dict(req_rev=10.0, src_type="press", src=_g[0], url=_g[1], note="The request was \"nearly $10 million.\" Residential base rates fell 4.5%."), fsrc={}),
]

# Updates 13, collected Dec 23, 2026. Fills missing figures for Ameren Illinois, Peoples Gas and North Shore Gas; Xcel Colorado note.
_c = ("Citizens Utility Board statement, Dec 18, 2025", "https://www.citizensutilityboard.org/blog/2025/12/18/cub-statement-on-ameren-illinois-48-million-reconciliation-rate-hike/")
_w = ("WEC Energy Group 8-K, Jan 6, 2023", "https://www.sec.gov/Archives/edgar/data/783325/000010781523000051/wec-20230106.htm")
_x = ("Xcel Energy third quarter 2026 earnings report", "https://www.morningstar.com/news/business-wire/20261029688536/xcel-energy-third-quarter-2026-earnings-report")
UPD += [
    dict(key=("IL", "Gas", "23-0069", "2023-11-16"), set=dict(req_eq=54.0), fsrc=dict(req_eq=_w), was={}),
    dict(key=("IL", "Gas", "23-0068", "2023-11-16"), set=dict(req_eq=54.0), fsrc=dict(req_eq=_w), was={}),
    dict(key=("IL", "Electric", "25-0382", "2025-12-18"), set=dict(appr_rev=48.0, note="Yearly true-up of 2024 costs under the multi-year rate plan, not a full rate case. The commission cut $11.2M; the amount granted is rounded."),
         fsrc=dict(appr_rev=_c), was=dict(note="Yearly true-up of 2024 costs under the multi-year rate plan, not a full rate case. The commission cut $11.2M; its release does not state the amount granted.")),
    dict(key=("CO", "Electric", "25AL-0494E", "2026-08-24"), set=dict(note="56% cut from the request, by the commission's count. Xcel puts the final increase at $184M, not counting costs moved from surcharges. Press reports say the Commission cut a $225M non-unanimous settlement."),
         fsrc=dict(note=_x), was=dict(note="56% cut from the request. Press reports say the Commission cut a $225M non-unanimous settlement.")),
]

# Updates 14, collected Dec 23, 2026. Fills missing figures for MidAmerican and Montana-Dakota in South Dakota.
_m = ("SD PUC staff memo on the settlement, Docket NG22-005", "https://puc.sd.gov/commission/dockets/naturalgas/2022/ng22-005/Revised032823.pdf")
_d = ("SD PUC staff memo on the settlement, Docket EL23-020", "https://puc.sd.gov/commission/dockets/electric/2023/el23-020/Staff/StaffMemo.pdf")
_a = dict(filed="2022-05-18", req_roe=10.75, req_eq=53.326, req_ror=7.604, appr_ror=6.747, req_cod=4.01)
_b = dict(req_cod=4.503)
UPD += [
    dict(key=("SD", "Gas", "NG22-005", "2023-03-28"), set=_a, fsrc={k: _m for k in _a}, was={}),
    dict(key=("SD", "Electric", "EL23-020", "2024-08-13"), set=_b, fsrc={k: _d for k in _b}, was={}),
]

# Updates 15, Dec 23, 2026: overall return for Con Edison's 2020 plan, from the commission order.
_o = ("NY PSC order, Jan 16, 2020", "https://conedison.gcs-web.com/static-files/2163c1fa-d830-404d-9fa6-10f19beaf9f5")
UPD += [dict(key=("NY", s, d, "2020-01-16"), set=dict(appr_ror=6.61), fsrc=dict(appr_ror=_o)) for s, d in (("Electric", "19-E-0065"), ("Gas", "19-G-0066"))]

# verify-05: 2 labels cleared, 4 rows linked to official documents or filled (label kept). Written against data-update-16; paste last.
# Docket changes: Cleco 2021, SPS New Mexico 2021, National Fuel 2016, Niagara Mohawk 2020 gas. None is used in extras.py.
_x = "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId="
_cl = ("Cleco 8-K, June 16, 2021", "https://www.sec.gov/Archives/edgar/data/18672/000108981921000020/cnl-20210616.htm")
_lp = ("Louisiana PSC Order No. U-35299, June 22, 2021", "https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId=klSDoGjQRio%3D")
_sk = ("SPS 2021 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/92521/000009252122000003/sps-20211231.htm")
_n21 = ("NMPRC annual report, fiscal year 2021", "https://www.prc.nm.gov/wp-content/uploads/2023/06/PRC_2021_122921_Condensed-002_final.pdf")
_n22 = ("NMPRC annual report, 2022", "https://www.prc.nm.gov/wp-content/uploads/2023/01/2022-PRC-Annual-Report.pdf")
_nf = ("NY PSC news release, Apr 20, 2017", _x + "%7BCC8531A7-CFE6-4449-A41B-E1E7E3D2F413%7D&DocTitle=PSC+Lowers+Rates+Requested+by+National+Fuel+Gas")
_nm = ("NY PSC order, Case 24-M-0730, June 12, 2025", _x + "%7BC0626597-0000-CB7B-82A3-48D9F65E1F6B%7D")
_ma = ("Massachusetts DPU order, D.P.U. 17-05, Nov 30, 2017", "https://www.mass.gov/files/documents/2018/01/26/17-05_Final_Order_Revenue_Requirement_11-30-17.pdf")
UPD += [
 dict(key=("LA", "Electric", "n/s (Cleco 2021 rate plan)", "2021-06-16"), utility="Cleco Power",
  set=dict(docket="U-35299", filed="2019-06-28", src_type="order", src=_lp[0], url=_lp[1]),
  was=dict(docket="n/s (Cleco 2021 rate plan)", src_type="press", src=_cl[0], url=_cl[1]), fsrc={}),
 dict(key=("NM", "Electric", "n/s (SPS New Mexico 2021 case)", "2022-02-16"), utility="Southwestern Public Service (New Mexico)",
  set=dict(docket="20-00238-UT", req_rev=87.782544, appr_rev=62.423334, src_type="release", src=_n22[0], url=_n22[1]),
  was=dict(docket="n/s (SPS New Mexico 2021 case)", req_rev=84.0, appr_rev=62.0, src_type="press", src=_sk[0], url=_sk[1]),
  fsrc=dict(docket=_n21, date=_sk, filed=_sk, appr_eq=_sk, outcome=_sk)),
 dict(key=("NY", "Gas", "n/s (National Fuel 2016 New York case)", "2017-04-20"), utility="National Fuel Gas Distribution (New York)",
  set=dict(docket="16-G-0257"), was=dict(docket="n/s (National Fuel 2016 New York case)"),
  fsrc=dict(docket=_nf, req_rev=_nf, appr_rev=_nf, date=_nf)),
 dict(key=("NY", "Electric", "20-E-0380", "2022-01-20"), utility="Niagara Mohawk (National Grid)",
  set={}, was={}, fsrc=dict(appr_roe=_nm, appr_eq=_nm, date=_nm)),
 dict(key=("NY", "Gas", "n/s (Niagara Mohawk 2020 gas case)", "2022-01-20"), utility="Niagara Mohawk (National Grid)",
  set=dict(docket="20-G-0381"), was=dict(docket="n/s (Niagara Mohawk 2020 gas case)"),
  fsrc=dict(docket=_nm, appr_roe=_nm, appr_eq=_nm, date=_nm)),
 dict(key=("MA", "Electric", "D.P.U. 17-05", "2017-11-30"), utility="NSTAR Electric (Eversource)",
  set=dict(req_rev=56.1, filed="2017-01-17"), was={}, fsrc=dict(req_rev=_ma, filed=_ma)),
]

# Updates 16, Dec 23, 2026: Hawaiian Electric's 2018 ROE and Indiana Michigan Power's 2022 ROE.
UPD += [
 dict(key=("HI", "Electric", "2016-0328", "2018-06-22"), set=dict(appr_roe=9.5, note=""), was=dict(note="The release does not state the ROE."),
      fsrc=dict(appr_roe=("Hawaii PUC yearly report to the legislature, 2019", "https://data.capitol.hawaii.gov/sessions/session2020/Bills/DC383_.pdf"))),
 dict(key=("IN", "Electric", "Cause 45576", "2022-02-23"), set=dict(appr_roe=9.7,
      note="Settlement among nearly all parties removed about $141M of Rockport Unit 2 costs from base rates, so revenues FELL 5.9%."),
      was=dict(note="Settlement among nearly all parties removed about $141M of Rockport Unit 2 costs from base rates, so revenues FELL 5.9%. ROE not stated in the release."),
      fsrc=dict(appr_roe=("AEP 2021 annual report", "https://docs.aep.com/docs/investors/AnnualReportsProxies/docs/21annrep/2022ProxyAppendixA.pdf"))),
]
# Updates 17, Dec 23, 2026: Wisconsin 2026 dollars and vote date, Wisconsin 2024 returns, and blanks on three other rows.
_wec = ("WEC Energy Group investor update, Dec 2026", "https://www.sec.gov/Archives/edgar/data/783325/000078332526000117/a122026decemberupdatedfi.htm")
_we = ("We Energies customer notice, May 2026", "https://www.we-energies.com/olb/26/2026-05-we-rr.pdf")
_wps = ("Wisconsin Public Service customer notice, 2026", "https://fox11online.com/resources/pdf/3563917a-2539-4f51-9a44-afdca7f037de-viewdoc.aspx.pdf")
_psc = ("PSC of Wisconsin news release, Nov 6, 2026", "https://psc.wi.gov/Documents/PressReleases/11.06.2026PressRelease.PDF")
_n112 = "2027-28 test years: base electric +3.9% (2027) and +3.5% (2028) vs +4.6%/+4.5% requested. ROE cut from 9.8%."
UPD += [
 dict(key=("WI", "Electric", "5-UR-112", "2026-11-06"), was=dict(date="2026-11-06", note=_n112),
      set=dict(date="2026-11-05", req_rev=175.8, appr_rev=145.4, appr_eq=53.0, filed="2026-04-01",
               note="Date is the commission's vote. Amounts are for 2027 and include fuel: +3.9% granted. Another $137.2M (+3.5%) follows in 2028, against $179.6M asked. ROE cut from 9.8%."),
      fsrc=dict(date=_psc, req_rev=_we, filed=_we, appr_rev=_wec, appr_eq=_wec)),
 dict(key=("WI", "Electric", "6690-UR-129", "2026-11-06"), was=dict(date="2026-11-06", note="Electric +0.3% (2027), +2.9% (2028)."),
      set=dict(date="2026-11-05", req_rev=86.61, appr_rev=4.1, appr_eq=53.0, filed="2026-04-01",
               note="Date is the commission's vote. Amounts are for 2027 and include fuel: +0.3% granted. Another $40.0M (+2.9%) follows in 2028, against $50.8M asked."),
      fsrc=dict(date=_psc, req_rev=_wps, filed=_wps, appr_rev=_wec, appr_eq=_wec)),
 dict(key=("WI", "Electric", "5-UR-111", "2024-12-19"), set=dict(appr_cod=4.99, appr_ror=7.72, appr_rb=6713.4)),
 dict(key=("WI", "Gas", "5-UR-111 (gas)", "2024-12-19"), set=dict(appr_cod=4.99, appr_ror=7.72, appr_rb=1372.0)),
 dict(key=("WI", "Electric", "6690-UR-128", "2024-12-19"), set=dict(appr_cod=4.43, appr_ror=7.36, appr_rb=3638.0)),
 dict(key=("WI", "Gas", "6690-UR-128 (gas)", "2024-12-19"), set=dict(appr_cod=4.43, appr_ror=7.36, appr_rb=856.1)),
 dict(key=("WY", "Electric", "20000-633-ER-23", "2023-11-28"), set=dict(req_cod=5.09, req_ror=7.6, req_rb=2277.756)),
 dict(key=("LA", "Electric", "U-35299", "2021-06-16"), set=dict(req_roe=11.0, req_eq=53.0)),
 dict(key=("KY", "Gas", "2018-00261", "2019-03-27"), set=dict(appr_rb=313.424)),
]
# Updates 18, Dec 23, 2026: blanks on the 2026 Atmos Kansas decision.
UPD += [
 dict(key=("KS", "Gas", "n/s", "2026-02-26"), utility="Atmos Energy (Kansas)",
      set=dict(filed="2025-07", bill=5.69, bill_note="67.3 ccf/month home, +6.81%", appr_rb=377.6),
      fsrc=dict(appr_rb=("Atmos Energy analyst update, July 2026", "https://s201.q4cdn.com/158157484/files/doc_presentations/2026/Jul/02/Jul26-Analyst-Update.pdf"))),
]
# Updates 19, Dec 23, 2026: blanks filled from orders. Needs data-update-21 (batch-22 rows).
_av = ("Washington UTC Order 08, Dec 20, 2024", "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=1674&year=2024&docketNumber=240006")
_ca = ("Washington UTC Order 05, Feb 24, 2025", "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=1043&year=2024&docketNumber=240008")
_cp = ("CenterPoint Energy second-quarter 2024 presentation", "https://www.sec.gov/Archives/edgar/data/1130310/000113031024000094/q2earningspresentationvf.htm")
_cn = ("New York PSC order, May 19, 2021", "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BBAA0010F-A876-43A5-AA99-24726289FD8F%7D")
_avs = dict(req_roe=10.4, appr_roe=9.8, req_eq=48.5, appr_eq=48.5, req_cod=4.99, appr_cod=4.99, req_ror=7.61, appr_ror=7.32, filed="2024-01-18")
UPD += [
 dict(key=("WA", "Electric", "UE-240006", "2024-12-20"), set=dict(_avs), fsrc={k: _av for k in _avs}),
 dict(key=("WA", "Gas", "UG-240007", "2024-12-20"), set=dict(_avs), fsrc={k: _av for k in _avs}),
 dict(key=("WA", "Gas", "n/s", "2025-02-24"), utility="Cascade Natural Gas", was=dict(docket="n/s"),
      set=dict(docket="UG-240008", req_roe=10.5, appr_roe=9.5, req_eq=50.285, appr_eq=49.5, req_ror=7.894, appr_ror=7.185, filed="2024-03-29"),
      fsrc={k: _ca for k in ("docket", "req_roe", "appr_roe", "req_eq", "appr_eq", "req_ror", "appr_ror", "filed")}),
 dict(key=("TX", "Gas", "OS-23-00015513", "2024-06-25"),
      was=dict(note="Covers Houston, Texas Coast, South Texas and Beaumont/East Texas. The commission's bulletin confirms the final order but gives no figures."),
      set=dict(req_rev=5.0, req_roe=10.5, appr_roe=9.8, req_eq=60.6, appr_eq=60.6, req_cod=4.8, appr_cod=4.8,
               note="Covers Houston, Texas Coast, South Texas and Beaumont/East Texas. The return and equity share are the settlement's, as the company reports them. The amount granted is not stated."),
      fsrc={k: _cp for k in ("req_rev", "req_roe", "appr_roe", "req_eq", "appr_eq", "req_cod", "appr_cod")}),
 dict(key=("NY", "Gas", "20-G-0101", "2021-05-19"),
      was=dict(src_type="press", src="Corning Natural Gas 8-K, July 2021", url="https://www.sec.gov/Archives/edgar/data/1582244/000117494721000673/form8k-26440_cng.htm",
               outcome="Not stated", note="The company sued over four cuts that the commission made because of the pandemic."),
      set=dict(src_type="order", src=_cn[0], url=_cn[1], outcome="Fully litigated", req_rev=6.256, appr_rev=-0.766, req_roe=10.2, req_eq=50.77, appr_eq=48.0, appr_rb=69.117,
               note="Base rates were cut $0.766M, but an expiring tax credit makes the net effect +$0.505M (+1.77%). Staff had recommended 8.45%.")),
]
# Updates 20, Dec 23, 2026: blanks filled. Needs data-update-22.
_ns=("Eversource 8-K exhibit (SEC), Oct 30, 2020","https://www.sec.gov/Archives/edgar/data/72741/000110465920122603/tm2034838d2_ex99-1.htm")
_sl="https://www.stlawrencegas.com/wp-content/uploads/2026/02/Order-Adopting-Terms-of-a-Joint-Proposal-1-22-26.pdf"
_bh=("Black Hills Corp. earnings release (SEC), Q1 2025","https://www.sec.gov/Archives/edgar/data/1130464/000095017025066115/bkh-ex99.htm")
_aq=("Algonquin quarterly report, Q3 2025","https://s25.q4cdn.com/253745149/files/doc_financials/2025/q3/AQN-2025-Q3-Financials.pdf")
UPD += [
 dict(key=("MA","Gas","D.P.U. 19-120","2020-10-30"),set=dict(appr_rev=23.0,appr_roe=9.9,appr_eq=54.77),fsrc=dict(appr_rev=_ns,appr_roe=_ns,appr_eq=_ns)),
 dict(key=("NY","Gas","n/s (Liberty St. Lawrence 2024 gas case)","2026-01-22"),
  was=dict(docket="n/s (Liberty St. Lawrence 2024 gas case)",outcome="Not stated",src_type="release",src="NY DPS release, Jan 2026",url="https://dps.ny.gov/news/psc-cuts-liberty-gas-rate-request"),
  set=dict(docket="24-G-0668",outcome="Settled",src_type="order",src="NY PSC order, Jan 22, 2026",url=_sl,req_roe=9.9,req_eq=48.0,appr_eq=46.0,req_ror=7.27,appr_ror=6.97,appr_rb=50.62,filed="2024-11-27",bill=3.01,bill_note="home heating customer, first year, before catch-up charges",
   note="Three-year plan: $1.09M more in year two and $1.12M in year three. Equity share rises to 47%, then 48%. The company later raised its ask to $2.33M.")),
 dict(key=("CO","Electric","24AL-0275E","2025-03-12"),was=dict(note="Ask reduced to $25M in rebuttal. ROE not stated in the release."),
  set=dict(appr_ror=6.9,filed="2024-06-14",note="Ask reduced to $25M in rebuttal. The company reports an ROE range of 9.3% to 9.5% and an equity range of 47% to 49%, with no single figure. A May 2025 rehearing raised the increase to $17.5M."),
  fsrc=dict(appr_ror=_bh,filed=_bh)),
 dict(key=("MO","Gas","GR-2018-0013","2018-06-06"),set=dict(appr_roe=9.8),fsrc=dict(appr_roe=("MO PSC order, Jun 6, 2018","https://efis.psc.mo.gov/Document/Display/141376"))),
 dict(key=("NH","Electric","DE 23-039","2025-04-24"),set=dict(appr_rev=5.5),fsrc=dict(appr_rev=_aq)),
]
# Updates 21, Dec 23, 2026: blanks filled, WI and MN. Needs data-update-22 with round 22.
_mg=("MGE Energy investor update, Nov 2025","https://www.mgeenergy.com/MGEEnergy/media/Library/documents/financial-updates/20251107-financial-update.pdf")
_c3=("Citizens Utility Board of Wisconsin","https://cubwi.org/mge-rate-hike-for-2024/")
_c5=("Citizens Utility Board of Wisconsin","https://cubwi.org/mge-proposed-rate-hike-for-2026-2027/")
_q=("MGE Energy quarterly report (SEC), 2026","https://www.sec.gov/Archives/edgar/data/1161728/000119312526446283/R32.htm")
_x=("Judge's report on the settlement, GR-23-413","https://mn.gov/cah/assets/2500-39704-northern-states-power-company-xcel-rate-increase-puc-report_tcm19-650610.pdf")
_p=("Judge's report on the settlement, GR-21-435","https://mn.gov/oah/assets/25000-38009-application-centerpoint-energy-for-authority-to-increase-natural-gas-rates_tcm19-528231.pdf")
_r=("Judge's report on the settlement, GR-23-173","https://mn.gov/oah/assets/2500-39699-centerpoint-rate-increase-report_tcm19-669397.pdf")
UPD += [
 dict(key=("WI","Electric","n/s (MGE 2024-25 rates)","2023-11-03"),was=dict(docket="n/s (MGE 2024-25 rates)"),
  set=dict(docket="3270-UR-125",req_rev=18.5,appr_eq=56.13,appr_rb=1185.6,filed="2023-04"),fsrc=dict(docket=_c3,req_rev=_c3,filed=_c3,appr_eq=_mg,appr_rb=_mg)),
 dict(key=("WI","Electric","3270-UR-126","2025-11-20"),set=dict(req_rev=24.7,req_roe=10.0,appr_roe=9.8,appr_eq=56.09,appr_rb=1346.2),fsrc=dict(req_rev=_c5,req_roe=_c5,appr_roe=_q,appr_eq=_mg,appr_rb=_mg)),
 dict(key=("WI","Gas","3270-UR-126 (gas)","2025-11-20"),set=dict(req_rev=5.7,req_roe=10.0,appr_roe=9.8,appr_eq=56.09,appr_rb=375.6),fsrc=dict(req_rev=_c5,req_roe=_c5,appr_roe=_q,appr_eq=_mg,appr_rb=_mg)),
 dict(key=("MN","Gas","n/s (2023-24 gas case)","2025-02-13"),was=dict(docket="n/s (2023-24 gas case)"),
  set=dict(docket="G-002/GR-23-413",req_roe=10.2,appr_roe=9.6,req_ror=7.48,appr_ror=7.16,filed="2023-11-01"),fsrc=dict(docket=_x,req_roe=_x,appr_roe=_x,req_ror=_x,appr_ror=_x,filed=_x)),
 dict(key=("MN","Gas","G-008/GR-21-435","2022-08-18"),set=dict(req_roe=10.2,appr_roe=9.39,req_ror=7.06,appr_ror=6.65,filed="2021-11-01"),fsrc=dict(req_roe=_p,appr_roe=_p,req_ror=_p,appr_ror=_p,filed=_p)),
 dict(key=("MN","Gas","G-008/GR-23-173","2025-05-29"),set=dict(req_ror=7.55,appr_ror=7.07),fsrc=dict(req_ror=_r,appr_ror=_r)),
]
# Updates 22, Dec 23, 2026 (round 24)
_g=("South Carolina Office of Regulatory Staff, 2023-70-G summary","https://ors.sc.gov/sites/scors/files/Documents/News%20Archive/DESC%20Rate%20Increase%20Request%202023-70-G.pdf")
UPD += [
 dict(key=("SC","Gas","n/s (Order No. 2023-737)","2023-10-02"),was=dict(docket="n/s (Order No. 2023-737)",note="The source states only the ROE."),
  set=dict(docket="2023-70-G",req_rev=19.0,filed="2023-03-31",note="Order No. 2023-737. The sources state no amount granted."),fsrc=dict(docket=_g,req_rev=_g,filed=_g)),
]
# Updates 23, Dec 23, 2026: the source does not say that this case was settled.
UPD += [
 dict(key=("IN","Gas","Cause 44880","2017-08-16"), utility="Midwest Natural Gas (Indiana)", was={"outcome":"Settled"}, set={"outcome":"Not stated"}, fsrc={}),
]
# Blanks filled while writing the summaries, Dec 23, 2026. All from commission orders, except Duke Energy Florida (commission hearing transcript).
_p=("MD PSC Order No. 92607, Aug 28, 2026","https://psc.maryland.gov/wp-content/uploads/2026/08/Order_PepcoRateAdj-9820.pdf")
_a=("IURC order, Jun 17, 2026","https://www.in.gov/iurc/files/ord_46258_061726.pdf")
_c=("IURC order, Feb 3, 2025","https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/4355f179-6be2-ef11-8eea-001dd8067cf7/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_45990_020325.pdf")
_i=("IURC order, May 8, 2024","https://www.in.gov/iurc/files/ord_45933_050824.pdf")
_e=("MO PSC Report and Order, Dec 16, 2026","https://www.efis.psc.mo.gov/Document/Display/902824")
_t=("FPSC Order PSC-2025-0038-FOF-EI","https://www.floridapsc.com/library/filings/2025/01328-2025/01328-2025.pdf")
_d=("FPSC hearing transcript, Aug 21, 2024","https://www.floridapsc.com/library/filings/2024/08846-2024/08846-2024.pdf")
UPD += [
 dict(key=("MD","Electric","Case No. 9820","2026-08-28"),set=dict(req_roe=10.5,appr_roe=9.4,appr_eq=50.5,appr_ror=7.22),fsrc=dict(req_roe=_p,appr_roe=_p,appr_eq=_p,appr_ror=_p)),
 dict(key=("IN","Electric","Cause 46258","2026-06-17"),set=dict(appr_roe=9.5),fsrc=dict(appr_roe=_a)),
 dict(key=("IN","Electric","Cause 45990","2025-02-03"),set=dict(req_roe=10.4,appr_roe=9.8),fsrc=dict(req_roe=_c,appr_roe=_c)),
 dict(key=("IN","Electric","Cause 45933","2024-05-08"),set=dict(req_roe=10.5,appr_roe=9.85),fsrc=dict(req_roe=_i,appr_roe=_i)),
 dict(key=("MO","Electric","ER-2026-0143","2026-12-16"),set=dict(appr_eq=52.19,appr_ror=7.25),fsrc=dict(appr_eq=_e,appr_ror=_e)),
 dict(key=("FL","Electric","20240026-EI","2024-12-03"),set=dict(appr_eq=54.0),fsrc=dict(appr_eq=_t)),
 dict(key=("FL","Electric","20240025-EI","2024-08-21"),set=dict(appr_eq=53.0),fsrc=dict(appr_eq=_d)),
]
# Dec 23, 2026: Duke North Carolina dockets corrected (company summaries of the orders filed with the SEC); Xcel Colorado gas request (Colorado PUC bulletin).
_g=("Colorado PUC bulletin","https://content.govdelivery.com/accounts/CODORA/bulletins/423911b")
UPD += [
 dict(key=("NC","Electric","E-7, Sub 1320","2026-11-17"),was=dict(docket="E-7, Sub 1320",note="Two-year plan total. Docket number to verify."),set=dict(docket="E-7, Sub 1329",note="Two-year plan total.")),
 dict(key=("NC","Electric","E-2, Sub 1350","2026-11-17"),was=dict(docket="E-2, Sub 1350",note="Two-year plan total. Docket number to verify."),set=dict(docket="E-2, Sub 1380",note="Two-year plan total.")),
 dict(key=("CO","Gas","25AL-0538G","2026-09-04"),set=dict(req_rev=190.0),fsrc=dict(req_rev=_g)),
]
# Dec 24, 2026: blanks and one basis correction found while writing the summaries.
_n=("Nevada Power 2025 annual report to FERC (Form 1)","https://www.brkenergy.com/assets/upload/regulatory-filing/20251231_npc_annual_form1.pdf")
_w=("Rocky Mountain Power testimony in its 2026 Wyoming case","https://www.rockymountainpower.net/content/dam/pcorp/documents/en/rockymountainpower/rates-regulation/wyoming/filings/docket-20000-710-er-26/03_Direct_Testimony_of_Joelle_R_Steward.pdf")
_h=("City of Hurst, Texas, Resolution 1867 and staff report, Sept 2024","https://hursttx.gov/home/showpublisheddocument/13214/638614658527630000")
_d=("Duke Energy summary of the order, filed with the SEC, July 2024","https://www.sec.gov/Archives/edgar/data/30371/000110465924078218/tm2419006d1_ex99-1.htm")
_c=("Company release on the settlement, May 8, 2026","https://s205.q4cdn.com/611413639/files/doc_news/Dominion-Energy-South-Carolina-Files-Comprehensive-Settlements-of-General-Electric-Rate-Case-for-Approval-by-Public-Service-Commissio-UESOG.pdf")
_s=("Duke Energy summary of the settlement, filed with the SEC","https://www.sec.gov/Archives/edgar/data/1326160/000110465925109638/tm2530955d1_ex99-1.htm")
UPD += [
 dict(key=("NV","Electric","25-02016","2025-09-16"),was=dict(note='Regulators cut more than a third of the ask; exact amount not stated. Also approved a daily demand charge from Apr 2026.'),set=dict(appr_rev=118.0,appr_roe=9.5,note="Also approved a daily demand charge from Apr 2026. A November 2025 order on reconsideration kept most of the decision."),fsrc=dict(appr_rev=_n,appr_roe=_n)),
 dict(key=("WY","Electric","20000-671-ER-24","2025-04-15"),set=dict(appr_eq=47.5,appr_ror=7.269),fsrc=dict(appr_eq=_w,appr_ror=_w)),
 dict(key=("SC","Electric","2023-388-E","2024-07-08"),was=dict(note='Settlement approved except recovery of some environmental compliance costs. Two-step increase (Aug 2024, Aug 2026). Granted dollar total not stated in the sources found. Date is the approval release.'),set=dict(appr_rev=234.0,appr_ror=7.32,note="Settlement approved except recovery of some environmental compliance costs. Granted is the base rate increase, compared with $323M asked; tax refunds cut the net increase to $150M a year for the first two years. Order dated Jul 3, 2024; date shown is the approval release."),fsrc=dict(appr_rev=_d,appr_ror=_d)),
 dict(key=("SC","Electric","2025-325-E","2026-06-11"),set=dict(appr_eq=53.52),fsrc=dict(appr_eq=_c)),
 dict(key=("SC","Electric","2025-172-E","2026-03-01"),set=dict(appr_ror=7.41),fsrc=dict(appr_ror=_s)),
 dict(key=("TX","Gas","n/s (Atmos Cities 2024 rate review)","2024-10-01"),was=dict(appr_rev=112.144,note="Yearly rate review agreed with a group of cities, not decided by the state. The amount granted is the company's figure for added yearly operating income. Date is when new rates began."),set=dict(req_rev=196.8,appr_rev=164.7,note="Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began."),fsrc=dict(req_rev=_h,appr_rev=_h)),
]
# Updates 24 (round 32), Dec 24, 2026: Niagara Mohawk electric 2025, blanks filled from the order.
_o=("New York PSC order, Aug 14, 2025","https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B2087A998-0000-C22F-BBDD-FA9090F43FAC%7D")
UPD += [
dict(key=("NY","Electric","24-E-0322","2025-08-14"), utility="Niagara Mohawk (National Grid)", was=dict(req_rev=None,appr_eq=None), set=dict(req_rev=525.5,appr_eq=48.0), fsrc={"req_rev":_o,"appr_eq":_o}),
]
# verify-06: 10 labels cleared, 4 rows filled or linked to official documents (label kept). Written against site-repo of Dec 24, 2026 (1,027 decisions); paste last.
# Docket changes: Niagara Mohawk 2017 electric and gas. Both old strings are in a topic list in extras.py and need the new docket there.
_x = "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId="
_n18 = ("NY PSC order, Case 17-E-0238 and others, Mar 15, 2018", _x + "%7B5CD14472-802C-4E01-9165-1A15C6B6E279%7D")
_c18 = ("NY PSC order, Cases 17-E-0459 and 17-G-0460, June 14, 2018", _x + "%7B9E4F3908-1FBC-4F49-AB00-FDFE18D5586F%7D")
_c21 = ("NY PSC order, Cases 20-E-0428 and 20-G-0429, Nov 18, 2021", _x + "%7B620496E5-AD82-48C0-A17D-418AF7FD78F7%7D")
_k21 = ("NY PSC order, Cases 19-G-0309 and 19-G-0310, Aug 12, 2021", _x + "%7BCC550437-3EC4-4F79-8F83-CFA85C572020%7D")
_co = ("NY PSC order citing the 2022 rate order, Aug 15, 2024", _x + "%7B30BC5791-0000-C718-B87D-7ED49C5EE2C2%7D")
_nf = ("Niagara Mohawk financial statements, July 2018", "https://nationalgrid.com/document/139896/download")
_hv = ("Hudson Valley Press, June 20, 2018", "https://hudsonvalleypress.com/2018/06/20/psc-dramatically-lowers-central-hudsons-rate-request/")
_mh = ("MidHudson News, Nov 2021", "https://midhudsonnews.com/?p=111198")
_ga = ("Georgia PSC annual report, 2023", "https://psc.ga.gov/site/downloads/annual_reports/2023_GAPSC_Annual_Report.pdf")
_al = ("Atlanta Gas Light news release, Dec 19, 2023", "https://atlantagaslight.com/company/press-room/georgia-public-service-commission-approves-atlanta-gas-lights-annual-gram-filing.html")
_ks = ("Kansas Corporation Commission report to the legislature, 2025", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2025_Utilities_Common_Carriers.pdf")
_cn = ("Kansas consumer board newsletter, third quarter 2024", "https://curb.kansas.gov/curb_news/CURB_News_24Q3.pdf")
_ok = ("Oklahoma Corporation Commission annual report, fiscal year 2022", "https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2022-annual-report.pdf")
_ps = ("PSO rate review page", "https://psoklahoma.com/company/about/rates/2021-step")
_du = ("Duke Energy 2023 annual report (10-K), copy filed with the Florida PSC", "https://www.floridapsc.com/library/filings/2024/01488-2024/01488-2024.pdf")
_kc = ("Kansas Corporation Commission news release, May 9, 2023", "https://www.kcc.ks.gov/news-5-9-23")
_at = ("Atmos Energy 2023 annual report (10-K)", "https://atmosenergy.com/static/142f792d07021286793599a2372f39e4/Atmos%20Energy%2010-K%202023.pdf")
UPD += [
 # cleared
 *[dict(key=("NY", s, "n/s (Niagara Mohawk 2017 %s case)" % s.lower(), "2018-03-15"), utility="Niagara Mohawk (National Grid)",
  set=dict(docket=d, req_rev=q, appr_rev=a, req_roe=9.79, note=n, src_type="order", src=_n18[0], url=_n18[1]),
  was=dict(docket="n/s (Niagara Mohawk 2017 %s case)" % s.lower(), note="Three-year plan. The source gives only the total added over the three years, %s." % t, src_type="press", src=_nf[0], url=_nf[1]),
  fsrc=dict(filed=_nf))
  for s, d, q, a, t, n in (
   ("Electric", "17-E-0238", 326.0, 43.058, "$240.8M", "Three-year plan; first-year amount after customer credits, then $88.6M and $89.6M. The company lowered its request during the case."),
   ("Gas", "17-G-0239", 81.0, 13.209, "$60.8M", "Three-year plan; first-year amount after customer credits, then $20.7M and $21.5M. The company lowered its request during the case."))],
 *[dict(key=("NY", s, d, "2018-06-14"), utility="Central Hudson Gas & Electric",
  set=dict(appr_rev=a, src_type="order", src=_c18[0], url=_c18[1]), was=dict(appr_rev=w, src_type="press", src=_hv[0], url=_hv[1]),
  fsrc=dict(bill=_hv, date=_c18, req_roe=_c18, appr_roe=_c18, appr_eq=_c18))
  for s, d, w, a in (("Electric", "17-E-0459", 13.7, 13.725), ("Gas", "17-G-0460", 3.2, 3.154))],
 *[dict(key=("NY", s, d, "2021-11-18"), utility="Central Hudson Gas & Electric",
  set=dict(req_roe=9.1, req_eq=50.0, src_type="order", src=_c21[0], url=_c21[1]), was=dict(src_type="press", src=_mh[0], url=_mh[1]),
  fsrc=dict(bill=_mh, appr_roe=_c21, appr_eq=_c21, docket=_c21))
  for s, d in (("Electric", "20-E-0428"), ("Gas", "20-G-0429"))],
 dict(key=("GA", "Gas", "42315 (2024 review)", "2023-12-19"), utility="Atlanta Gas Light",
  set=dict(req_rev=53.12498, appr_rev=52.996889, src_type="release", src=_ga[0], url=_ga[1]),
  was=dict(appr_rev=52.9, src_type="press", src=_al[0], url=_al[1]), fsrc=dict(bill=_al)),
 dict(key=("KS", "Electric", "24-SPEE-688-RTS", "2024-07-30"), utility="Southern Pioneer Electric",
  set=dict(req_rev=0.914833, src_type="release", src=_ks[0], url=_ks[1]), was=dict(src_type="press", src=_cn[0], url=_cn[1]), fsrc=dict(note=_cn)),
 dict(key=("OK", "Electric", "n/s (PSO 2021 case)", "2021-12-28"), utility="Public Service Co. of Oklahoma",
  set=dict(req_roe=10.0, filed="2021-04-30", note="PSO first asked for nearly $140M. AARP and a labor union did not sign the settlement.", src_type="release", src=_ok[0], url=_ok[1]),
  was=dict(note="AARP and a labor union did not sign the settlement.", src_type="press", src=_ps[0], url=_ps[1]), fsrc=dict(bill=_ps, appr_roe=_ok)),
 # Atmos Kansas: the release gives the ask and the grant; no ROE is shown on the row
 dict(key=("KS", "Gas", "n/s (Atmos Kansas 2022 case)", "2023-05-09"), utility="Atmos Energy (Kansas)",
  set=dict(req_rev=8.3, appr_rev=2.2, outcome="Settled", note="The settlement spreads the increase over all customer classes; Atmos had asked to put it all on homes.", bill=1.03, bill_note="average home", src_type="release", src=_kc[0], url=_kc[1]),
  was=dict(appr_rev=2.027, outcome="Not stated", note="The amount granted is the company's figure for added yearly operating income. Date is when new rates began.", src_type="press", src=_at[0], url=_at[1]), fsrc=dict(appr_rb=_at)),
 # label kept
 *[dict(key=("NY", "Gas", d, "2021-08-12"), utility=u, set=dict(req_rev=q), was={}, fsrc=dict(req_rev=_k21, date=_k21, docket=_k21))
  for u, d, q in (("Brooklyn Union Gas (KEDNY, National Grid)", "19-G-0309", 199.6), ("KeySpan Gas East (KEDLI, National Grid)", "19-G-0310", 59.5))],
 dict(key=("NY", "Gas", "21-G-0394", "2022-06-16"), utility="Corning Natural Gas", set={}, was={}, fsrc=dict(appr_roe=_co, date=_co)),
 dict(key=("OH", "Electric", "21-887-EL-AIR", "2022-12-14"), utility="Duke Energy Ohio",
  set=dict(appr_roe=9.5, appr_eq=50.5, note="Settlement signed late Sep 2022. Residential 1,000 kWh bill about +2.4%."),
  was=dict(note="Settlement signed late Sep 2022; PUCO approved mid-December 2022 (exact order date still to confirm). Residential 1,000 kWh bill about +2.4%."),
  fsrc=dict(appr_roe=_du, appr_eq=_du, date=_du)),
]
# Updates 25 (round 33), Dec 24, 2026: asked and granted amounts for large recent decisions.
_pw=("Pinnacle West SEC filing, 2026","https://www.sec.gov/Archives/edgar/data/7286/000076462226000025/R21.htm")
_p8=("Pinnacle West 8-K, Dec 17, 2026","https://www.sec.gov/Archives/edgar/data/764622/000076462226000059/pnw-20261217.htm")
_p22=("Pinnacle West 8-K, Oct 28, 2022","https://www.sec.gov/Archives/edgar/data/764622/000076462222000081/pnw-20221028.htm")
_pd=("Pinnacle West investor presentation, Mar 2024","https://s22.q4cdn.com/464697698/files/doc_presentations/2024/March-Investor-Deck.pdf")
_t8=("Tucson Electric Power 8-K, Nov 17, 2026","https://www.sec.gov/Archives/edgar/data/100122/000010012226000028/tep-20261117.htm")
_tn=("Tucson Electric Power public notice","https://docs.tep.com/wp-content/uploads/TEP-2026-Rates-Public-Notice.pdf")
_ku=("Kentucky PSC order, Feb 16, 2026","https://psc.ky.gov/pscscf/2025%20Cases/2025-00113/20260216_PSC_ORDER.pdf")
_lg=("Kentucky PSC order, Feb 16, 2026","https://psc.ky.gov/order_vault/Orders_2026/202500114_02162026_01.pdf")
_wa=("Washington UTC final order, Jan 15, 2025","https://earthjustice.org/wp-content/uploads/2025/01/final-order-09-07-pse-grc.pdf")
_pg=("Portland General Electric 8-K, Dec 23, 2024","https://investors.portlandgeneral.com/static-files/aeff9695-fcb7-4b20-996a-b967198161bb")
_we=("We Energies customer notice, Jun 2024","https://www.we-energies.com/olb/24/2024-06-we-rate.pdf")
_wd=("WEC Energy Group investor presentation, Apr 2024","https://www.sec.gov/Archives/edgar/data/783325/000010781524000142/a042024april.htm")
_cu=("Citizens Utility Board of Wisconsin case page","https://cubwi.org/wps-rate-hike-for-2025-and-2026/")
_jc=("NJ BPU order, Feb 14, 2024","https://www.nj.gov/bpu/pdf/boardorders/2024/20240214/2B%20ORDER%20JCP&L%20Base%20Rate%20Case.pdf")
_ns=("Washington County Insider report, Apr 4, 2025","https://www.washingtoncountyinsider.com/wisconsin-utilities-now/")
_ba=("Black Hills news release, Dec 4, 2023","https://ir.blackhillscorp.com/news-releases/news-release-details/black-hills-corp-natural-gas-utility-requests-rate-review-1")
_bc=("Black Hills news release, May 9, 2023","https://ir.blackhillscorp.com/node/24981/pdf")
_el=("Louisiana PSC Order U-36959","https://lpscpubvalence.lpsc.louisiana.gov/portal/PSC/ViewFile?fileId=1tP2u%2FmM6Q8%3D")
_nw=("NW Natural Holdings third quarter 2026 release","https://www.sec.gov/Archives/edgar/data/1733998/000173399826000151/a2026q3ex991pressreleasedo.htm")
_ex=("Exelon presentation, Feb 12, 2026","https://www.sec.gov/Archives/edgar/data/8192/000110935726000014/exc-20260212ex992.htm")
_e3=("Exelon presentation, Nov 4, 2025","https://www.sec.gov/Archives/edgar/data/1109357/000110935725000179/exc-20251104ex992.htm")
def _f(s,*k): return {x:s for x in k}
UPD += [
dict(key=("AZ","Electric","E-01345A-25-0105 (to verify)","2026-12-17"), utility="Arizona Public Service", was=dict(req_rev=None,note='3-2 vote after 15-hour meeting; formula rate approved; no return on fair value increment. Figures from company 8-K summary: verify against decision.'), set=dict(req_rev=662.4,note="3-2 vote after a 15-hour meeting; formula rate approved; no return on the fair value increment. Both amounts are total base rates. After charges already on bills, the company asked for $579.5M and estimates it got $370.4M. Figures from the company's 8-K."), fsrc={"req_rev":_pw,"appr_rev":_p8,"note":_p8}),
dict(key=("AZ","Electric","E-01345A-22-0144","2024-02-22"), utility="Arizona Public Service", was=dict(req_rev=None,appr_rev=None,req_eq=None,appr_eq=None,req_rb=None,appr_rb=None,rb_basis=None,req_ror=None,req_cod=None,note='4-1 vote; about 8% bill impact; plus 0.25% return on fair value increment.'), set=dict(req_rev=772.0,appr_rev=491.7,req_eq=51.93,appr_eq=51.93,req_rb=10500.0,appr_rb=10360.0,rb_basis="original cost, rounded",req_ror=7.17,req_cod=3.85,note="4-1 vote; about 8% bill impact; plus 0.25% return on the fair value increment. Both amounts are total base rates. After charges already on bills, the ask was $460M and the grant $253.4M."), fsrc=dict(_f(_p22,"req_rev","req_eq","req_rb","req_ror","req_cod"),**_f(_pd,"appr_rev","appr_eq","appr_rb","rb_basis","note"))),
dict(key=("AZ","Electric","n/s (ACC, approved Nov 17, 2026)","2026-11-17"), utility="Tucson Electric Power", was=dict(docket='n/s (ACC, approved Nov 17, 2026)',req_rev=None,appr_rev=None,appr_roe=None,appr_eq=None,appr_ror=None,appr_cod=None,appr_rb=None,rb_basis='fair value, rounded',bill=None,bill_note=None,note='+10% approved against +14% asked; annual formula rates also approved. Dollar amounts and ROE to be added from the decision.'), set=dict(docket="E-01933A-25-0103",req_rev=172.0,appr_rev=119.0,appr_roe=9.4,appr_eq=55.0,appr_ror=7.12,appr_cod=4.28,appr_rb=4300.0,rb_basis="asked: fair value; allowed: original cost; both rounded",bill=13.0,bill_note="typical home, just under $13 a month, +9.4%",note="4-1 vote. Both amounts are the net change in retail revenue; before fuel and other charges the ask was $220M and the grant $165M. Annual formula rates also approved. The equity share is approximate, and a 0.20% return applies to the gap between original cost and fair value."), fsrc=dict(_f(_tn,"docket","req_rev"),**_f(_t8,"appr_rev","appr_roe","appr_eq","appr_ror","appr_cod","appr_rb","rb_basis","note"),**_f(("ACC news release, Nov 18, 2026","https://azcc.gov/news/home/2026/11/18/acc-votes-on-tep-rate-case"),"bill"))),
dict(key=("KY","Electric","2025-00113","2026-02-16"), utility="Kentucky Utilities", was=dict(req_rev=None), set=dict(req_rev=226.1), fsrc={"req_rev":_ku}),
dict(key=("KY","Electric","2025-00114","2026-02-16"), utility="Louisville Gas and Electric", was=dict(req_rev=None), set=dict(req_rev=104.9), fsrc={"req_rev":_lg}),
dict(key=("WA","Electric","UE-240004","2025-01-15"), utility="Puget Sound Energy", was=dict(req_rev=None,note='2-year plan: +$326.6M 2025, +$203.3M 2026; ROE 9.9% from Jan 2026.'), set=dict(req_rev=392.7,note="2-year plan: +$326.6M 2025, +$203.3M 2026; ROE 9.9% from Jan 2026. The ask shown is the company's raised request during the case; its first filing asked for $192.2M in 2025. The grant includes changes to other price schedules."), fsrc={"req_rev":_wa,"note":_wa}),
dict(key=("WA","Gas","UG-240005","2025-01-15"), utility="Puget Sound Energy", was=dict(req_rev=None,note='2-year plan: +$109.8M 2025, +$21.1M 2026.'), set=dict(req_rev=196.0,note="2-year plan: +$109.8M 2025, +$21.1M 2026. The company raised its 2025 ask to $198.5M during the case."), fsrc={"req_rev":_wa,"note":_wa}),
dict(key=("OR","Electric","UE 435","2024-12-20"), utility="Portland General Electric", was=dict(req_rev=None,appr_rev=None), set=dict(req_rev=208.0,appr_rev=100.0), fsrc=_f(_pg,"req_rev","appr_rev")),
dict(key=("WI","Electric","5-UR-111","2024-12-19"), utility="Wisconsin Electric Power (We Energies)", was=dict(req_rev=None,req_roe=None,note='2025-26 test years: +$144.0M (2025), +$313.5M (2026). Equity is regulatory capital structure (53% financial target).'), set=dict(req_rev=240.7,req_roe=10.0,note="2025-26 test years: +$144.0M (2025), +$313.5M (2026). The ask shown is for 2025 and includes fuel cost changes; another $177.9M was asked for 2026. Equity is regulatory capital structure (53% financial target)."), fsrc={"req_rev":_we,"note":_we,"req_roe":_wd}),
dict(key=("WI","Gas","5-UR-111 (gas)","2024-12-19"), utility="Wisconsin Electric Power (gas)", was=dict(req_rev=None,req_roe=None), set=dict(req_rev=57.5,req_roe=10.0), fsrc={"req_rev":_we,"req_roe":_wd}),
dict(key=("WI","Gas","5-UR-111 (Wisconsin Gas)","2024-12-19"), utility="Wisconsin Gas", was=dict(req_rev=None,req_roe=None), set=dict(req_rev=67.7,req_roe=10.0), fsrc={"req_rev":_we,"req_roe":_wd}),
dict(key=("WI","Electric","6690-UR-128","2024-12-19"), utility="Wisconsin Public Service", was=dict(req_rev=None), set=dict(req_rev=106.6), fsrc={"req_rev":_cu}),
dict(key=("WI","Gas","6690-UR-128 (gas)","2024-12-19"), utility="Wisconsin Public Service (gas)", was=dict(req_rev=None), set=dict(req_rev=26.8), fsrc={"req_rev":_cu}),
dict(key=("NJ","Electric","ER23030144","2024-02-14"), utility="Jersey Central Power & Light", was=dict(req_rev=None,appr_rev=None,req_roe=None,appr_ror=None,appr_cod=None,appr_rb=None,filed=None,bill=None,bill_note=None,note='ROE and equity ratio as recited in a later Board order; dollar amounts not stated there.',src='NJ BPU order, Apr 23, 2025 (EnergizeNJ), citing the rate case',url='https://nj.gov/bpu/pdf/boardorders/2025/20250423/2A ORDER JCP&L EnergizeNJ.pdf'), set=dict(req_rev=184.95,appr_rev=85.0,req_roe=10.4,appr_ror=7.18,appr_cod=4.572,appr_rb=2960.586812,filed="2023-03-16",bill=4.26,bill_note="777 kWh/month, +3.6%, from Jun 2024",note="Amounts are before sales tax. The company raised its ask to about $192M during the case.",src=_jc[0],url=_jc[1]), fsrc={}),
dict(key=("WI","Electric","n/s (NSPW 2026-27 rates)","2025-11-06"), utility="Northern States Power-Wisconsin", was=dict(docket='n/s (NSPW 2026-27 rates)',req_rev=None), set=dict(docket="4220-UR-127",req_rev=93.4), fsrc=_f(_ns,"docket","req_rev")),
dict(key=("WI","Gas","n/s (NSPW 2026-27 gas rates)","2025-11-06"), utility="Northern States Power-Wisconsin", was=dict(docket='n/s (NSPW 2026-27 gas rates)',req_rev=None), set=dict(docket="4220-UR-127 (gas)",req_rev=20.4), fsrc=_f(_ns,"docket","req_rev")),
dict(key=("AR","Gas","23-074-U","2024-10-01"), utility="Black Hills Energy (Arkansas gas)", was=dict(req_rev=None,req_roe=None,req_eq=None), set=dict(req_rev=44.1,req_roe=10.5,req_eq=48.0), fsrc=_f(_ba,"req_rev","req_roe","req_eq")),
dict(key=("CO","Gas","n/s (Black Hills Colorado gas 2023 case)","2024-02-13"), utility="Black Hills Energy (Colorado gas)", was=dict(req_rev=None,req_roe=None,req_eq=None,filed='2023-05'), set=dict(req_rev=26.7,req_roe=10.49,req_eq=51.0,filed="2023-05-09"), fsrc=_f(_bc,"req_rev","req_roe","req_eq","filed")),
dict(key=("LA","Electric","U-36959","2024-08-14"), utility="Entergy Louisiana", was=dict(req_rev=None,req_roe=None,filed='2023-08',note='Extends the yearly rate plan. The ROE target rises from 9.5% to 9.7%, with a band of 0.4 points either side, and later increases are capped at $140M in total for 2024 and 2025.'), set=dict(req_rev=173.0,req_roe=10.0,filed="2023-08-30",note="Extends the yearly rate plan. The ask shown is the company's main proposal; its alternative, a full rate case, was $430M. The ROE target rises from 9.5% to 9.7%, with a band of 0.4 points either side, and later increases are capped at $140M in total for 2024 and 2025."), fsrc=_f(_el,"req_rev","req_roe","filed","note")),
dict(key=("OR","Gas","UG 527","2026-10-30"), utility="NW Natural", was=dict(req_rev=None), set=dict(req_rev=15.6), fsrc={"req_rev":_nw}),
dict(key=("DE","Gas","24-1044","2026-01-01"), utility="Delmarva Power & Light (Delaware gas)", was=dict(date='2026-01-01',req_roe=None,req_eq=None,note='Date is when the new rates began. The settlement is for $29.5M, which includes money already collected through a system improvement charge; the company reports $21.5M without it.'), set=dict(date="2025-12-17",req_roe=10.65,req_eq=50.51,note="Rates began Jan 1, 2026. The settlement is for $29.5M, which includes money already collected through a system improvement charge; the company reports $21.5M without it."), fsrc={"date":_ex,"req_roe":_e3,"req_eq":_e3}),
]
# Dec 24, 2026: APS 2026 docket number confirmed by the commission's own notice (azcc.gov/news/home/2026/12/14/...), so "(to verify)" can go.
UPD += [
 dict(key=("AZ","Electric","E-01345A-25-0105 (to verify)","2026-12-17"),was=dict(docket="E-01345A-25-0105 (to verify)"),set=dict(docket="E-01345A-25-0105")),
]
# Updates 26 (round 34), Dec 24, 2026: Great Plains MN 2020 ask; El Paso Electric NM 2021 note.
_j=("Minnesota administrative law judge's report, G-004/GR-19-511","https://mn.gov/cah/assets/2500-36528-great-plains-puc-rate-increase-report_tcm19-439099.pdf")
_c=("New Mexico Supreme Court, Apr 24, 2026","https://caselaw.findlaw.com/court/nm-supreme-court/118310983.html")
UPD += [
dict(key=("MN","Gas","G-004/GR-19-511","2020-10-26"), utility="Great Plains Natural Gas (Minnesota)", was=dict(req_rev=None,req_roe=None,req_eq=None,req_ror=None,filed=None,note=''), set=dict(req_rev=3.64,req_roe=10.2,req_eq=50.815,req_ror=7.46,filed="2019-09-27",note="The ask includes a pipe replacement charge moved into base rates; without it the ask was $2.86M."), fsrc={"req_rev":_j,"req_roe":_j,"req_eq":_j,"req_ror":_j,"filed":_j,"note":_j}),
dict(key=("NM","Electric","20-00104-UT","2021-06-23"), utility="El Paso Electric (New Mexico)", was=dict(note="The company said it would appeal to the New Mexico Supreme Court."), set=dict(note="The state supreme court later threw this order out. The commission issued a new final order on Nov 30, 2023, with new rates from Jan 1, 2024."), fsrc={"note":_c}),
]
UPD += [
dict(key=("KS","Gas","21-BHCG-418-RTS","2021-12-30"), utility="Black Hills Energy (Kansas gas)", was={"filed":"2021-05"}, set={"filed":"2021-05-07"}, fsrc={"filed":("Kansas Corporation Commission report to the legislature, 2023","https://www.kcc.ks.gov/images/PDFs/legislative-reports/2023_Utilities_and_Common_Carriers_Report.pdf")}),
]
# verify-07: 7 labels cleared, 6 rows filled or linked to official documents (label kept). Written against site-repo of Dec 24, 2026 (1,095 decisions); paste last.
# Docket changes: Black Hills Wyoming gas 2023 (to 30026-78-GR-23) and PSO January 2025 (to PUD2023-000086). Check extras.py for the old strings.
_wy = "https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/"
_w24 = ("Wyoming PSC annual report, fiscal year 2024", _wy + "5a384c13-ca39-4922-bf04-8150581ecf09")
_w25 = ("Wyoming PSC annual report, fiscal year 2025", _wy + "d84add89-9be7-43bc-9bfb-8d219a927c7b")
_whn = ("Wyoming PSC hearing notice, Docket No. 30026-78-GR-23", _wy + "44dea4a9-fdcf-4934-b34f-709557f13382")
_bh = ("Black Hills 8-K, Feb 2024", "https://www.sec.gov/Archives/edgar/data/1130464/000095017024012259/bkh-ex99.htm")
_cow = ("Cowboy State Daily report, Apr 16, 2025", "https://cowboystatedaily.com/2025/04/16/another-double-digit-rocky-mountain-power-rate-hike-approved-more-likely-ahead")
_nd = ("North Dakota PSC order, Case No. PU-23-367, Nov 7, 2024", "https://www.psc.nd.gov/webdocs/case/23-0367/090-010.pdf")
_xc = ("Xcel Energy compliance filing, Dec 6, 2024, North Dakota PSC", "https://www.psc.nd.gov/webdocs/case/23-0367/095-010.pdf")
_dc = ("DC PSC annual report, 2017", "https://dcpsc.org/PSCAnnualReport/2017/site/regulatory_accomplishments.html")
_dco = ("DC PSC Order No. 20755, June 2021, on Pepco's past cases", "https://edocket.dcpsc.org/apis/api/Filing/download?attachId=125643&guidFileName=11d5a9e6-644a-4c0f-a03a-63651a542d8f.pdf")
_ex = ("Exelon presentation, Nov 2, 2017", "https://www.sec.gov/Archives/edgar/data/1168165/000162828017010601/exc20171102992.htm")
_n19 = ("North Carolina Utilities Commission statistical report, 2019", "https://www.ncuc.gov/statbook/2019report.pdf")
_n21 = ("North Carolina Utilities Commission statistical report, 2021", "https://www.ncuc.gov/statbook/2021report.pdf")
_n22 = ("North Carolina Utilities Commission statistical report, 2022", "https://www.ncuc.gov/statbook/2022report.pdf")
_d18 = ("Duke Energy 8-K order summary, Feb 2018", "https://www.sec.gov/Archives/edgar/data/0001326160/000110465918011899/a18-7072_1ex99d1.htm")
_dec = ("Duke Energy 8-K exhibit 99.1 (Apr 2021) on the NCUC order", "https://www.sec.gov/Archives/edgar/data/30371/000110465921045429/tm2111251d2_ex99-1.htm")
_dep = ("Duke Energy 8-K exhibit 99.1 (Apr 2021) on the NCUC order", "https://www.sec.gov/Archives/edgar/data/1326160/000110465921051629/tm2113358d1_ex99-1.htm")
_occ = ("Oklahoma Corporation Commission news release, Mar 2025", "https://oklahoma.gov/occ/news/news-feed/2025/corporation-commissioners-affirm-interim-og-e-rates.html")
_oca = ("Oklahoma Corporation Commission audit letter, June 5, 2025", "https://oklahoma.gov/content/dam/ok/en/occ/documents/pu/pud-reports-page/securitization-reports/pso/2025-06-05-pso-audit-report.pdf")
_ma = ("Massachusetts DPU order, D.P.U. 26-50, Nov 30, 2026", "https://www.mass.gov/doc/dpu-26-50-final-order-113026/download")
_or = ("Oregon PUC news release, Oct 27, 2022", "https://www.oregon.gov/puc/news-events/Documents/PR-202222.pdf")
_acc = ("Arizona Corporation Commission open meeting highlights, Dec 3, 2025", "https://www.azcc.gov/news/home/2025/12/05/december-3--2025-open-meeting-highlights")
UPD += [
 # cleared
 dict(key=("WY", "Gas", "n/s (Black Hills Wyoming Gas 2023 case)", "2024-01-17"), utility="Black Hills Energy (Wyoming gas)",
  set=dict(docket="30026-78-GR-23", req_rev=19.262, appr_rev=13.907, req_ror=7.73, appr_ror=7.33, src_type="release", src=_w24[0], url=_w24[1]),
  was=dict(docket="n/s (Black Hills Wyoming Gas 2023 case)", req_rev=19.3, appr_rev=13.9, src_type="press", src=_bh[0], url=_bh[1]),
  fsrc=dict(filed=_w24, req_rev=_whn, req_roe=_whn, req_ror=_whn, docket=_whn, date=_bh)),
 dict(key=("WY", "Electric", "20000-671-ER-24", "2025-04-15"), utility="Rocky Mountain Power (Wyoming)",
  set=dict(req_roe=9.65, req_ror=7.45, req_eq=49.99, filed="2024-08-02", note="", src_type="release", src=_w25[0], url=_w25[1]),
  was=dict(note="The ROE is the one the company says is now in force.", src_type="press", src=_cow[0], url=_cow[1]),
  fsrc=dict(req_rev=_w25, appr_roe=_w25, appr_ror=_w25, bill=_cow)),
 dict(key=("ND", "Gas", "PU-23-367", "2024-11-07"), utility="Northern States Power-Minnesota (North Dakota gas)",
  set=dict(src_type="order", src=_nd[0], url=_nd[1]), was=dict(src_type="press", src=_xc[0], url=_xc[1]),
  fsrc=dict(req_rev=_nd, appr_rev=_nd, bill=_xc, req_rb=_xc, appr_rb=_xc, appr_ror=_xc, note=_xc)),
 dict(key=("DC", "Electric", "FC 1139", "2017-07-25"), utility="Potomac Electric Power (Pepco DC)",
  set=dict(src_type="release", src=_dc[0], url=_dc[1]), was=dict(src_type="press", src=_ex[0], url=_ex[1]),
  fsrc=dict(appr_roe=_dco, date=_dco, appr_eq=_ex, req_roe=_ex, req_eq=_ex, req_rb=_ex, req_ror=_ex)),
 dict(key=("NC", "Electric", "E-2, Sub 1142", "2018-02-23"), utility="Duke Energy Progress",
  set=dict(req_rev=425.6, appr_rev=193.978, src_type="release", src=_n19[0], url=_n19[1],
   note="The company first asked for $477.5M. The commission lists $194M as approved; the company put the net effect at $151M a year for the first four years."),
  was=dict(req_rev=477.5, appr_rev=151.0, src_type="press", src=_d18[0], url=_d18[1],
   note="The ask was later lowered to $425.6M. The order left the final dollar figure to be worked out; the approved figure is the company's estimate on the day for the first four years, then $193M a year."),
  fsrc=dict(req_rev=_n19, req_eq=_d18, req_rb=_d18, appr_rb=_d18, rb_basis=_d18, req_ror=_d18, note=_d18)),
 dict(key=("NC", "Electric", "E-7, Sub 1214", "2021-03-31"), utility="Duke Energy Carolinas",
  set=dict(req_rev=445.3, appr_rev=328.3, src_type="release", src=_n22[0], url=_n22[1],
   note="Base rates, before tax money given back to customers over five years. After those give-backs the company put the ask at $291M and the grant at $29M."),
  was=dict(req_rev=291.0, appr_rev=29.0, src_type="press", src=_dec[0], url=_dec[1],
   note="Net figures after excess deferred tax give-backs (gross $446M asked, about $325M approved)."),
  fsrc=dict(appr_roe=_n21, appr_eq=_n21, filed=_n22, note=_dec)),
 dict(key=("NC", "Electric", "E-2, Sub 1219", "2021-04-16"), utility="Duke Energy Progress",
  set=dict(req_rev=585.9, appr_rev=308.2, src_type="release", src=_n22[0], url=_n22[1],
   note="Stipulations approved without change. Base rates, before tax money given back to customers over five years. After give-backs the company put the ask at $464M and the grant at $180M, rising to $248M in years 3-5."),
  was=dict(req_rev=464.0, appr_rev=180.0, src_type="press", src=_dep[0], url=_dep[1],
   note="Stipulations approved without change. Net of tax and rider give-backs; granted rises to $248M in years 3-5."),
  fsrc=dict(appr_roe=_n21, appr_eq=_n21, filed=_n22, req_roe=_dep, req_eq=_dep, note=_dep)),
 # label kept, official links added
 dict(key=("DC", "Electric", "FC 1150", "2018-08-09"), utility="Potomac Electric Power (Pepco DC)", set={}, was={}, fsrc=dict(appr_roe=_dco, appr_eq=_dco, date=_dco)),
 dict(key=("OK", "Electric", "PUD 2023-000087", "2025-03-27"), utility="Oklahoma Gas and Electric", set={}, was={}, fsrc=dict(req_rev=_occ, appr_rev=_occ, date=_occ)),
 dict(key=("OK", "Electric", "n/s (OCC, approved Jan 15, 2025)", "2025-01-15"), utility="Public Service Co. of Oklahoma", set=dict(docket="PUD2023-000086"),
  was=dict(docket="n/s (OCC, approved Jan 15, 2025)"), fsrc=dict(docket=_oca, date=_oca)),
 dict(key=("MA", "Gas", "D.P.U. 20-120", "2021-09-30"), utility="Boston Gas (National Grid)", set={}, was={}, fsrc=dict(appr_roe=_ma)),
 dict(key=("OR", "Gas", "UG 435", "2022-10-24"), utility="NW Natural", set={}, was={}, fsrc=dict(appr_rev=_or)),
 dict(key=("AZ", "Electric", "n/s (SSVEC 2025 case)", "2025-12-03"), utility="Sulphur Springs Valley Electric Cooperative", set=dict(outcome="Settled"),
  was=dict(outcome="Not stated"), fsrc=dict(outcome=_acc, date=_acc)),
]
# verify-08: 10 labels cleared, 3 rows filled or linked to official documents (label kept). Written against site-repo with verify-07 merged (1,095 decisions, 258 press); paste last.
# No docket changes. One correction: NSTAR Electric 2017 showed the ask of one company next to the grant of two; the order sets them separately.
_rr = "https://www.rrc.texas.gov/media/"
_t28 = ("Texas Railroad Commission final order, GUD 10928, Aug 4, 2020", _rr + "gkjj3ug1/gud-10928-signed-ord-08-04-20.pdf")
_t88 = ("Texas Railroad Commission final order, GUD 10488, May 3, 2016", _rr + "portalvhdskzlfb8q9lqr9/33577/10488-final-order-with-attachment-05-03-16.pdf")
_t06 = ("Texas Railroad Commission final order, GUD 10506, Sep 27, 2016", _rr + "portalvhdskzlfb8q9lqr9/35907/10506-signed-final-order-09-27-16-with-tarriffs-and-schedules.pdf")
_t26 = ("Texas Railroad Commission final order, GUD 10526, Nov 15, 2016", _rr + "portalvhdskzlfb8q9lqr9/36610/10526-final-order-attachments.pdf")
_o20 = ("ONE Gas results release, third quarter 2020", "https://www.sec.gov/Archives/edgar/data/1587732/000158773220000070/ogsq32020earningsrelea.htm")
_o16 = ("ONE Gas quarterly report, third quarter 2016", "https://www.sec.gov/Archives/edgar/data/1587732/000158773216000145/onegas10-qx9302016.htm")
_o17 = ("ONE Gas quarterly report, first quarter 2017", "https://www.sec.gov/Archives/edgar/data/1587732/000158773217000023/onegas10-qx3312017.htm")
_o35 = ("Oregon PUC Order No. 22-388, Oct 24, 2022", "https://apps.puc.state.or.us/orders/2022ords/22-388.pdf")
_o90 = ("Oregon PUC Order No. 24-359, Oct 25, 2024", "https://apps.puc.state.or.us/orders/2024ords/24-359.pdf")
_nw22 = ("NW Natural Holdings 8-K, Oct 24, 2022", "https://www.sec.gov/Archives/edgar/data/1733998/000173399822000042/nwn-20221024.htm")
_ng = ("North Dakota PSC order, Case No. PU-21-381, Oct 27, 2022", "https://www.psc.nd.gov/webdocs/case/21-0381/146-020.pdf")
_ngx = ("Xcel compliance filing on the order, Case PU-21-381", "https://www.psc.nd.gov/webdocs/case/21-0381/147-010.pdf")
_ne = ("North Dakota PSC order on settlement, Case No. PU-20-441, Aug 18, 2021", "https://www.psc.nd.gov/webdocs/case/20-0441/178-020.pdf")
_nex = ("Xcel compliance filing on the order, Case PU-20-441", "https://www.psc.nd.gov/webdocs/case/20-0441/185-010.pdf")
_ny = ("NY PSC order, Cases 19-G-0309 and 19-G-0310, Aug 12, 2021", "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BCC550437-3EC4-4F79-8F83-CFA85C572020%7D")
_ngr = ("National Grid summary of the joint proposal, 2021", "https://nationalgrid.com/document/141696/download")
_ma = ("Massachusetts DPU order, D.P.U. 17-05, Nov 30, 2017", "https://www.mass.gov/files/documents/2018/01/26/17-05_Final_Order_Revenue_Requirement_11-30-17.pdf")
_es = ("Eversource 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/13372/000007274118000028/a201710kdocument.htm")
_lib = ("Massachusetts DPU order summary, D.P.U. 25-85", "https://www.mass.gov/doc/25-85-summary/download")
_mo = ("Missouri PSC amended report and order, Nov 12, 2021", "https://efis.psc.mo.gov/Document/Display/140394")
UPD += [
 # cleared
 dict(key=("TX", "Gas", "GUD 10928", "2020-08-04"), utility="Texas Gas Service (Central-Gulf)",
  set=dict(src_type="order", src=_t28[0], url=_t28[1]), was=dict(src_type="press", src=_o20[0], url=_o20[1]),
  fsrc=dict(appr_ror=_t28, appr_cod=_t28)),
 dict(key=("TX", "Gas", "GUD 10488", "2016-05-03"), utility="Texas Gas Service (Gulf Coast)",
  set=dict(appr_roe=9.5, appr_eq=60.2, note="Galveston and South Jefferson County, joined into one area by this case.", src_type="order", src=_t88[0], url=_t88[1]),
  was=dict(note="Galveston and South Jefferson County, joined into one area by this case. The source gives no return.", src_type="press", src=_o16[0], url=_o16[1]),
  fsrc=dict(req_rev=_o16, filed=_o16)),
 dict(key=("TX", "Gas", "GUD 10506", "2016-09-27"), utility="Texas Gas Service (West Texas)",
  set=dict(req_rev=13.24544, appr_rev=8.803936, appr_ror=7.28, appr_cod=3.95, src_type="order", src=_t06[0], url=_t06[1]),
  was=dict(req_rev=12.8, appr_rev=8.8, src_type="press", src=_o16[0], url=_o16[1]), fsrc={}),
 dict(key=("TX", "Gas", "GUD 10526", "2016-11-15"), utility="Texas Gas Service (Central Texas and South Texas)",
  set=dict(src_type="order", src=_t26[0], url=_t26[1]), was=dict(src_type="press", src=_o17[0], url=_o17[1]),
  fsrc=dict(req_rev=_o17, appr_roe=_t26, appr_eq=_t26, appr_ror=_t26, appr_cod=_t26)),
 dict(key=("OR", "Gas", "UG 435", "2022-10-24"), utility="NW Natural",
  set=dict(req_rev=73.5, appr_rev=62.654, req_roe=9.5, req_eq=50.0, req_ror=6.886, appr_cod=4.271,
   note="The company raised its request to $78.0M during the case.", src_type="order", src=_o35[0], url=_o35[1]),
  was=dict(appr_rev=62.65, src_type="press", src=_nw22[0], url=_nw22[1]),
  fsrc=dict(docket=_o35, appr_rev=_o35, appr_rb=_nw22, rb_basis=_nw22)),
 dict(key=("ND", "Gas", "PU-21-381", "2022-10-27"), utility="Northern States Power-Minnesota (North Dakota)",
  set=dict(src_type="order", src=_ng[0], url=_ng[1]), was=dict(src_type="press", src=_ngx[0], url=_ngx[1]),
  fsrc=dict(req_roe=_ngx, req_eq=_ngx, req_rb=_ngx, appr_rb=_ngx, req_ror=_ngx, appr_ror=_ngx, appr_cod=_ngx)),
 dict(key=("ND", "Electric", "PU-20-441", "2021-08-18"), utility="Northern States Power-Minnesota (North Dakota)",
  set=dict(src_type="order", src=_ne[0], url=_ne[1]), was=dict(src_type="press", src=_nex[0], url=_nex[1]),
  fsrc=dict(appr_rev=_nex, req_roe=_nex, req_eq=_nex, req_rb=_nex, appr_rb=_nex)),
 dict(key=("NY", "Gas", "19-G-0309", "2021-08-12"), utility="Brooklyn Union Gas (KEDNY, National Grid)",
  set=dict(appr_rev=18.022, filed="2019-04-30", src_type="order", src=_ny[0], url=_ny[1],
   note="Three-year plan; first-year amount, then $47.0M and $73.3M. It counts charges and credits that ended; without them the first year is a $4.7M cut. The first ask was $236.8M. The commission changed parts of the proposal and kept bills frozen in the first year."),
  was=dict(appr_rev=18.0, src_type="press", src=_ngr[0], url=_ngr[1],
   note="Three-year plan; first-year amount from the joint proposal, then $47M and $73M. The commission changed parts of the proposal and kept bills frozen in the first year."), fsrc={}),
 dict(key=("NY", "Gas", "19-G-0310", "2021-08-12"), utility="KeySpan Gas East (KEDLI, National Grid)",
  set=dict(appr_rev=-2.508, filed="2019-04-30", src_type="order", src=_ny[0], url=_ny[1],
   note="Three-year plan; first-year amount, then $28.9M and $26.2M. It counts charges and credits that ended; without them the first year is a $22.8M cut. The first ask was $49.4M. The commission changed parts of the proposal and kept bills frozen in the first year."),
  was=dict(appr_rev=-3.0, src_type="press", src=_ngr[0], url=_ngr[1],
   note="Three-year plan; first-year amount from the joint proposal, then $29M and $26M. The commission changed parts of the proposal and kept bills frozen in the first year."), fsrc={}),
 dict(key=("MA", "Electric", "D.P.U. 17-05", "2017-11-30"), utility="NSTAR Electric (Eversource)",
  set=dict(req_rev=56.098325, appr_rev=12.244581, req_roe=10.5, req_eq=53.37, appr_eq=53.34, req_ror=7.42, appr_ror=7.33, appr_cod=4.27,
   src_type="order", src=_ma[0], url=_ma[1],
   note="NSTAR Electric only. The same order gave its sister company, Western Massachusetts Electric, $24.8M of the $34.7M it asked for. New rates started Feb 1, 2018."),
  was=dict(req_rev=56.1, appr_rev=37.0, src_type="press", src=_es[0], url=_es[1], note="New rates started Feb 1, 2018."), fsrc=dict(note=_es)),
 # label kept, official links added
 dict(key=("MA", "Gas", "D.P.U. 25-85", "2026-03-27"), utility="Liberty Utilities (New England Natural Gas)", set={}, was={}, fsrc=dict(req_rev=_lib, appr_rev=_lib)),
 dict(key=("OR", "Gas", "UG 490", "2024-10-25"), utility="NW Natural", set=dict(req_roe=10.1, req_eq=50.0), was={},
  fsrc=dict(req_rev=_o90, req_roe=_o90, req_eq=_o90, appr_roe=_o90, appr_eq=_o90, appr_ror=_o90)),
 dict(key=("MO", "Gas", "GR-2021-0108", "2021-11-12"), utility="Spire Missouri", set={}, was={}, fsrc=dict(appr_roe=_mo)),
]
# verify-09: 1 label cleared, 1 row linked to an official document (label kept). Paste after verify-08. No docket changes.
_B = "https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/"
_m55 = ("Michigan PSC order, Case No. U-18255, Apr 18, 2018", _B + "068t00000022KiYAAU")
_m60 = ("Michigan PSC order, Case No. U-21860, Feb 19, 2026, on DTE Electric's past cases", _B + "068cs00001kHayeAAC")
_dte = ("DTE summary of the MPSC order, Case U-18255 (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/936340/000093634018000117/ratecaseu-18255ordersummar.htm")
UPD += [
 dict(key=("MI", "Electric", "U-18255", "2018-04-18"), utility="DTE Electric",
  set=dict(appr_rev=65.239, appr_rb=15259.409, appr_ror=5.34, appr_cod=4.42, src_type="order", src=_m55[0], url=_m55[1]),
  was=dict(appr_rev=65.0, appr_rb=15259.0, src_type="press", src=_dte[0], url=_dte[1]),
  fsrc=dict(req_eq=_dte, req_rb=_dte, note=_dte)),
 dict(key=("MI", "Electric", "U-20561", "2020-05-08"), utility="DTE Electric", set={}, was={}, fsrc=dict(appr_roe=_m60)),
]
# verify-10: 3 labels cleared, 3 rows linked to official documents (label kept). Paste after verify-09.
# Docket change: "n/s (Cheyenne Light 2022 case)" becomes "20003-214-ER-22" (not used in extras.py or summaries).
_dps = ("NY Department of Public Service 2022-2023 annual report", "https://dps.ny.gov/system/files/documents/2023/07/dps-2022-2023-annual-report-7.13.23.pdf")
_cng = ("Corning Natural Gas 8-K, June 2022", "https://www.sec.gov/Archives/edgar/data/1582244/000110465922072432/tm2218804d1_8k.htm")
_pac = ("Pennsylvania PUC summary of the 2020 court ruling on its order", "https://www.puc.pa.gov/filing-resources/court-decision-summaries/2020/")
_ugk = ("UGI Utilities 2018 annual report (10-K)", "https://sec.gov/Archives/edgar/data/100548/000010054818000021/ugiutilitiesinc10-k2018.htm")
_ugf = ("UGI Electric filing on the Pennsylvania PUC docket", "https://www.puc.pa.gov/pcdocs/1551523.pdf")
_mn = "https://mn.gov/puc/old-site/newsroom/?id=14-"
_m17 = ("Minnesota PUC news release, May 12, 2017", _mn + "294425")
_x17 = ("Xcel Energy 8-K, May 2017", "https://sec.gov/Archives/edgar/data/81018/000007290317000022/nspm2016ratecasetcrfsettle.htm")
_m21 = ("Minnesota PUC news release, Nov 5, 2021", _mn + "507676")
_m18 = ("Minnesota PUC news release, Nov 8, 2018", _mn + "359012")
_wyn = ("Wyoming PSC public notice, Dec 5, 2022", "https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/99909c9f-f4ab-43f6-983a-a312b16e655d")
_wyl = ("Wyoming PSC list of major cases for the legislature, 2022", "https://wyoleg.gov/InterimCommittee/2022/07-202206292-020622CorpsComPSCcasesupdate.pdf")
UPD += [
 dict(key=("NY", "Gas", "21-G-0394", "2022-06-16"), utility="Corning Natural Gas",
  set=dict(req_rev=3.6, src_type="release", src=_dps[0], url=_dps[1]),
  was=dict(src_type="press", src=_cng[0], url=_cng[1]),
  fsrc=dict(filed=_cng, outcome=_cng, note=_cng)),
 dict(key=("PA", "Electric", "R-2017-2640058", "2018-10-25"), utility="UGI Electric",
  set=dict(appr_rev=3.201, req_roe=10.95, src_type="release", src=_pac[0], url=_pac[1]),
  was=dict(appr_rev=3.2, src_type="press", src=_ugk[0], url=_ugk[1]),
  fsrc=dict(req_rev=_ugf, req_roe=_ugf, filed=_ugk, outcome=_ugk, note=_ugk)),
 # 244.72 included a $59.75M sales true-up; the commission states 184.97 without it.
 dict(key=("MN", "Electric", "E-002/GR-15-826", "2017-05-11"), utility="Northern States Power-Minnesota",
  set=dict(appr_rev=184.97, src_type="release", src=_m17[0], url=_m17[1],
   note="Total over four years, 2016 to 2019, not counting about $60M more for 2016 because sales were below forecast. The request covered three years: $194.6M, $52.1M and $50.4M."),
  was=dict(appr_rev=244.72, src_type="press", src=_x17[0], url=_x17[1],
   note="Total over four years, 2016 to 2019. The request covered three years: $194.6M, $52.1M and $50.4M."),
  fsrc=dict(appr_eq=_x17, note=_m17)),
 dict(key=("MN", "Electric", "E-017/GR-20-719", "2022-02-01"), utility="Otter Tail Power (Minnesota)", set={}, was={},
  fsrc=dict(req_rev=_m21, appr_rev=_m21, bill=_m21)),
 dict(key=("MN", "Gas", "G-011/GR-17-563", "2018-12-26"), utility="Minnesota Energy Resources",
  set=dict(req_rev=12.6), was={}, fsrc=dict(req_rev=_m18, appr_rev=_m18)),
 dict(key=("WY", "Electric", "n/s (Cheyenne Light 2022 case)", "2023-01-26"), utility="Black Hills Energy (Cheyenne Light, Fuel and Power)",
  set=dict(docket="20003-214-ER-22", req_rev=15.366, req_roe=10.3, filed="2022-06-02"), was=dict(docket="n/s (Cheyenne Light 2022 case)"),
  fsrc=dict(docket=_wyn, req_rev=_wyn, req_roe=_wyl, filed=_wyl)),
]
# Round 38, Dec 24, 2026: missing docket numbers, asked amounts, ROEs and filing days, from commission documents.
_k22 = ("Kansas Corporation Commission report to the legislature, 2022", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2022%20Utilities%20and%20Common%20Carriers%20Report.pdf")
_k24 = ("Kansas Corporation Commission report to the legislature, 2024", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2024_Utilities_and_Common_Carriers_Report.pdf")
_k25 = ("Kansas Corporation Commission report to the legislature, 2025", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2025_Utilities_Common_Carriers.pdf")
_k26 = ("Kansas Corporation Commission report to the legislature, 2026", "https://www.kcc.ks.gov/images/PDFs/legislative-reports/2026%20Utilities%20%20Common%20Carriers%20Report.pdf")
_o19 = ("Oklahoma Corporation Commission annual report, fiscal year 2019", "https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2019-annual-report.pdf")
_oor = ("Oklahoma Corporation Commission Order 692809, Cause PUD 201800097", "https://imaging.occ.ok.gov/AP/Orders/occ30215040.pdf")
_o23 = ("Oklahoma Corporation Commission annual report, fiscal year 2023", "https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/about/annual-reports/FY2023-annual-report.pdf")
_kyo = ("Kentucky PSC order, Case 2020-00350, Jun 30, 2021", "https://psc.ky.gov/pscscf/2020%20Cases/2020-00350/20210630_PSC_ORDER.pdf")
UPD += [
dict(key=("KS","Electric","n/s (2023 Evergy Kansas case)","2023-11-21"), utility="Evergy Kansas Central", was=dict(docket="n/s (2023 Evergy Kansas case)"), set=dict(docket="23-EKCE-775-RTS",filed="2023-04-25",req_ror=7.4189), fsrc=dict(docket=_k24,filed=_k24,req_ror=_k24)),
dict(key=("KS","Electric","n/s (2023 Evergy Kansas case)","2023-11-21"), utility="Evergy Kansas Metro", was=dict(docket="n/s (2023 Evergy Kansas case)"), set=dict(docket="23-EKCE-775-RTS",filed="2023-04-25",req_ror=7.4282), fsrc=dict(docket=_k24,filed=_k24,req_ror=_k24)),
dict(key=("KS","Electric","25-EKCE-294-RTS (to verify)","2025-09-25"), utility="Evergy Kansas Central", was=dict(docket="25-EKCE-294-RTS (to verify)",filed="2025-01"), set=dict(docket="25-EKCE-294-RTS",filed="2025-01-31"), fsrc=dict(docket=_k26,filed=_k26)),
dict(key=("KS","Gas","n/s (Atmos Kansas 2022 case)","2023-05-09"), utility="Atmos Energy (Kansas)", was=dict(docket="n/s (Atmos Kansas 2022 case)"), set=dict(docket="23-ATMG-359-RTS",filed="2022-09-09"), fsrc=dict(docket=_k24,filed=_k24)),
dict(key=("KS","Gas","n/s (Kansas Gas Service 2018 case)","2019-02-05"), utility="Kansas Gas Service", was=dict(docket="n/s (Kansas Gas Service 2018 case)"), set=dict(docket="18-KGSG-560-RTS"), fsrc=dict(docket=_k22)),
dict(key=("KS","Gas","24-KGSG-610-RTS","2024-10-03"), utility="Kansas Gas Service", was=dict(outcome="Not stated"), set=dict(outcome="Settled",req_roe=10.25,filed="2024-03-01"), fsrc=dict(outcome=_k25,req_roe=_k25,filed=_k25)),
dict(key=("OK","Electric","n/s","2019-03-14"), utility="Public Service Co. of Oklahoma", was=dict(docket="n/s"), set=dict(docket="PUD 201800097",req_roe=10.3,appr_roe=9.4,appr_ror=6.97), fsrc=dict(docket=_oor,req_roe=_o19,appr_roe=_oor,appr_ror=_oor)),
dict(key=("OK","Electric","n/s","2023-11-03"), utility="Public Service Co. of Oklahoma", was=dict(docket="n/s"), set=dict(docket="PUD2022-000093",req_roe=10.4,filed="2022-11-22"), fsrc=dict(docket=_o23,req_roe=_o23,filed=_o23)),
dict(key=("KY","Electric","2020-00350","2021-06-30"), utility="Louisville Gas and Electric", was=dict(note="Commission set rates below the application and the settlement; ROE 9.425% for electric and gas."), set=dict(req_rev=131.1,req_roe=10.0,filed="2020-11-25",note="The settlement had an increase of $77.3M and a 9.55% ROE. The commission lowered both."), fsrc=dict(req_rev=_kyo,req_roe=_kyo,filed=_kyo,note=_kyo)),
dict(key=("KY","Gas","2020-00350 (gas)","2021-06-30"), utility="Louisville Gas and Electric (gas)", was=dict(note="Same order as LG&E electric."), set=dict(req_rev=30.0,req_roe=10.0,filed="2020-11-25",note="Same order as LG&E electric. The settlement had an increase of $24.2M and a 9.55% ROE. The commission lowered both."), fsrc=dict(req_rev=_kyo,req_roe=_kyo,filed=_kyo,note=_kyo)),
]
# verify-11: 1 label cleared. Paste after verify-10. No docket changes.
_mdr = ("Maryland PSC 2025 annual report", "https://psc.maryland.gov/wp-content/uploads/2026/04/MD-PSC-2025-Annual-Report.pdf")
_cgm = ("Columbia Gas of Maryland, regulatory information", "https://www.columbiagasmd.com/our-company/about-us/regulatory-information")
UPD += [
 dict(key=("MD", "Gas", "Case 9754", "2025-04-22"), utility="Columbia Gas of Maryland",
  set=dict(appr_rev=7.819559, src_type="release", src=_mdr[0], url=_mdr[1],
   note="A law judge's proposed order of Mar 18, 2025, which became final on Apr 22 as Order No. 91621. ROE not stated."),
  was=dict(appr_rev=7.8, src_type="press", src=_cgm[0], url=_cgm[1],
   note="Date is when the final order and new rates took effect. ROE not stated."),
  fsrc={}),
]
# verify-12: 1 label cleared. Paste after verify-11. No docket changes.
_occ = ("Oklahoma Corporation Commission news release, June 19, 2018", "https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/news/2018/06-19-2018ogeratecut.pdf")
UPD += [
 dict(key=("OK", "Electric", "n/s (OG&E 2018 case)", "2018-06-19"), utility="Oklahoma Gas and Electric",
  set=dict(src_type="release", src=_occ[0], url=_occ[1]),
  was=dict(src_type="press", src="News On 6, June 19, 2018", url="https://newson6.com/story/38456984/oge-settlement-goes-to-oklahoma-corporation-commission-vote"),
  fsrc={}),
]
# verify-13: no labels cleared; 5 rows get official links, 3 of them get their real docket. Paste after verify-12.
# Docket changes: "n/s (National Grid 2017 gas case)" -> "D.P.U. 17-170" (date also changes, 2018-10-01 -> 2018-09-28),
# "n/s (Berkshire Gas 2018 case)" -> "D.P.U. 18-40", "n/s (Entergy Mississippi 2022 plan)" -> "2018-UN-205 (2022 plan)".
# NOTE: extras.py _T uses the Entergy Mississippi key: rename it there too or the build stops.
_dpu = ("Massachusetts DPU 2018 annual report", "https://www.mass.gov/files/documents/2019/02/14/DPU%202018%20ANNUAL%20REPORT%20-%20WEB.pdf")
_msp = ("Mississippi PSC news release, Mar 17, 2020", "https://www.psc.ms.gov/sites/default/files/2020-03/release_specialdocketmeet031720FINALRELEASE.pdf")
_mpu = ("Mississippi Public Utilities Staff report, 2022", "https://www.psc.ms.gov/sites/default/files/MPUS%202022%20Annual%20Report.pdf")
_cop = ("Colorado PUC presentation to legislators", "https://content.leg.colorado.gov/sites/default/files/images/public_utilities_commission_presentation_-_august_22.pdf")
UPD += [
 dict(key=("MA", "Gas", "n/s (National Grid 2017 gas case)", "2018-10-01"), utility="Boston Gas (National Grid)",
  set=dict(docket="D.P.U. 17-170", date="2018-09-28",
   note="Covers Boston Gas and Colonial Gas. The state granted $56M, then took off $44M, mostly for the federal tax cut."),
  was=dict(docket="n/s (National Grid 2017 gas case)", date="2018-10-01",
   note="Covers Boston Gas and Colonial Gas. The state granted $56M, then took off $44M, mostly for the federal tax cut. Date is when new rates began."),
  fsrc=dict(docket=_dpu, date=_dpu)),
 dict(key=("MA", "Gas", "n/s (Berkshire Gas 2018 case)", "2019-01-18"), utility="Berkshire Gas",
  set=dict(docket="D.P.U. 18-40"), was=dict(docket="n/s (Berkshire Gas 2018 case)"), fsrc=dict(docket=_dpu)),
 dict(key=("MS", "Electric", "n/s (Mississippi Power 2019 case)", "2020-03-17"), utility="Mississippi Power",
  set=dict(bill=-2.48, bill_note="typical residential customer"), was={}, fsrc=dict(date=_msp, bill=_msp)),
 dict(key=("MS", "Electric", "n/s (Entergy Mississippi 2022 plan)", "2022-07-12"), utility="Entergy Mississippi",
  set=dict(docket="2018-UN-205 (2022 plan)", bill=5.90, bill_note="average residential customer"),
  was=dict(docket="n/s (Entergy Mississippi 2022 plan)"), fsrc=dict(docket=_mpu, bill=_mpu)),
 dict(key=("CO", "Electric", "16AL-0326E", "2017-01-01"), utility="Black Hills Colorado Electric",
  set={}, was={}, fsrc=dict(appr_roe=_cop)),
]
# Round 39, Dec 24, 2026: New York rows moved from meeting summaries to the commission's own orders, with asks, filing days, rate base and returns.
_d="https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B"
_O={'22-E-0060': ('New York PSC meeting summary, Jul 14, 2022', 'https://dps.ny.gov/system/files/documents/2022/11/summary-of-consent-agenda-items-for-the-july-14-2022-session.pdf'), '22-E-0543': ('New York PSC meeting summary, Apr 20, 2023', 'https://dps.ny.gov/system/files/documents/2023/04/consent-agenda-report-april-20-2023-session-final.pdf'), '24-E-0379': ('New York PSC meeting summary, Nov 14, 2024', 'https://dps.ny.gov/system/files/documents/2024/11/11.14.24-consent-agenda-staff-report-final.pdf'), '25-E-0382': ('New York PSC meeting summary, Jan 22, 2026', 'https://dps.ny.gov/system/files/documents/2026/01/january-2026-consent-agenda-report.pdf'), '23-E-0728': ('New York PSC meeting summary, Jun 20, 2024', 'https://dps.ny.gov/system/files/documents/2024/06/6.20.24-consent-agenda-staff-report-final.pdf'), '25-E-0463': ('New York PSC meeting summary, Mar 19, 2026', 'https://dps.ny.gov/system/files/documents/2026/03/march-2026-consent-agenda-report.pdf'), '25-E-0285': ('New York PSC meeting summary, Sep 18, 2025', 'https://dps.ny.gov/system/files/documents/2025/09/september-2025-consent-agenda-report.pdf'), '22-E-0668': ('New York PSC meeting summary, Jun 22, 2023', 'https://dps.ny.gov/system/files/documents/2023/06/6.22.23-consent-agenda-report-final.pdf')}
_M="Publicly owned. The meeting summary gives no return."
def _u(u,n,dt,issued,ref,old,note,**s):
    was={k:None for k in s}; was["note"]=old; was["outcome"]="Not stated"; was["src"],was["url"]=_O[n]; was["src_type"]="release"
    return dict(key=("NY","Electric",n,dt),utility=u,was=was,set=dict(s,note=note,outcome="Fully litigated",src="New York PSC order, "+issued,url=_d+ref+"%7D",src_type="order"),fsrc={})
_S="Publicly owned: the order allows %s%% on its surplus, not an ROE."
UPD += [
_u("Village of Groton Electric","22-E-0060","2022-07-14","Jul 18, 2022","B2C5D4AA-C129-495E-808A-182468E72162",_M,_S%"4.00",req_rev=0.329,filed="2022-01-20",req_ror=2.49),
_u("Village of Theresa Electric","22-E-0543","2023-04-20","Apr 21, 2023","30F7A487-0000-C434-832F-7A81F8C42BE3","Publicly owned. A second step adds $10,869. The meeting summary gives no return.",_S%"4.52"+" A second step adds $10,869 when a new bucket truck is in service.",req_rev=0.112527,filed="2022-09-27",req_ror=4.0,appr_ror=3.81,appr_rb=0.044636),
_u("Village of Westfield Electric","24-E-0379","2024-11-14","Nov 19, 2024","A0244693-0000-C01A-90FD-FC084B0213EB",_M,_S%"4.05",req_rev=0.960664,filed="2024-06-28",req_ror=4.0,appr_ror=4.02,appr_rb=9.274404,appr_cod=4.0),
_u("Village of Arcade Electric","25-E-0382","2026-01-22","Jan 23, 2026","F047EC9B-0000-C119-B86B-6FC2B2985091",_M,_S%"4.63"+" The village also asked for a second increase in 2027, which was refused.",req_rev=0.594,filed="2025-06-30",req_ror=4.6,appr_ror=4.27,appr_rb=10.186192,appr_cod=2.85),
_u("Penn Yan Municipal Utilities Board","23-E-0728","2024-06-20","Jun 21, 2024","80EE3B90-0000-C212-A4EC-B5AF3C5C9BD3",_M,_S%"3.96",req_rev=0.966356,filed="2023-12-21",req_ror=4.7,appr_rb=7.33125,appr_cod=4.34,bill=8.01,bill_note="750 kWh a month: $39.63 to $47.64"),
_u("Village of Greene Electric","25-E-0463","2026-03-19","Mar 20, 2026","F0300C9D-0000-C92D-B97D-4128A7733ADA",_M,_S%"4.33"+" The village also asked for a second increase of $191,000, which was refused.",req_rev=0.629,filed="2025-07-31",appr_ror=4.32,appr_rb=3.531505,appr_cod=4.32),
_u("Village of Endicott Electric","25-E-0285","2025-09-18","Sep 19, 2025","D0416399-0000-C058-BAD2-8E64F2630470",_M,_S%"4.79",filed="2025-05-06",req_ror=4.0,appr_ror=4.29,appr_rb=5.464028),
_u("Pennsylvania Electric (New York)","22-E-0668","2023-06-22","Jun 23, 2023","50B6E888-0000-C810-A45C-550C5276E55B","Serves the Waverly area. The meeting summary gives no return.","Serves the Waverly area. The company limited its request to $300,000, so the ROE is what that amount allows; the commission's usual method gave 8.99%.",appr_roe=6.17,appr_eq=50.10,appr_cod=4.21,req_rev=0.3,filed="2022-11-28",req_ror=5.37),
dict(key=("NY","Electric","23-E-0159","2023-09-14"),utility="Village of Churchville Electric",was=dict(req_rev=None),set=dict(req_rev=0.296),fsrc=dict(req_rev=("New York PSC rehearing order, Feb 20, 2024",_d+"30E3C78D-0000-C51B-9B06-25A7C37B819D%7D"))),
]
# verify-14: 3 labels cleared (New York). Paste after verify-13. No docket changes.
# The two Niagara Mohawk notes wrongly said the amounts were before customer credits; the order shows they are after them.
_d = "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B"
_nm = ("NY PSC order, Cases 20-E-0380 and 20-G-0381, Jan 20, 2022", _d + "F8B4C3B1-D008-4F5F-82CA-5DC27D4C4B4A%7D")
_nf = ("NY PSC order, Case 16-G-0257, Apr 20, 2017", _d + "04C29538-33E8-4148-BF51-7C910ADCB64B%7D")
_ng = ("National Grid summary of the joint proposal, Oct 2021", "https://www.nationalgridus.com/media/pdfs/ny/2021-october-uny-joint-proposal-summary.pdf")
_ns = ("National Fuel statement, Apr 20, 2017", "https://wellsvilleregionalnews.blogspot.com/2017/04/rate-hike-approved-for-national-fuel-gas.html")
_ct = ("New York appeals court decision, 2019", "https://caselaw.findlaw.com/court/ny-supreme-court/1983453.html")
_rates = dict(appr_ror=6.08, appr_cod=3.41, req_roe=9.5, req_eq=48.0, req_ror=6.32, req_cod=3.40, filed="2020-07-31", src_type="order", src=_nm[0], url=_nm[1])
UPD += [
 dict(key=("NY", "Electric", "20-E-0380", "2022-01-20"), utility="Niagara Mohawk (National Grid)",
  set=dict(_rates, req_rev=100.4, appr_rb=6481.479,
   note="Three-year plan: the first-year increase after customer credits, then $62.3M and $63.3M. Before credits, the order shows $49.4M, $95.6M and $109.8M. The ROE asked is for a one-year plan; for several years the company asked for 10%."),
  was=dict(src_type="press", src=_ng[0], url=_ng[1],
   note="Three-year plan; first-year amount as smoothed for bills and before customer credits, then $62.3M and $63.3M. The company's investor summary shows $49M, $96M and $110M."),
  fsrc=dict(date=_nm, appr_roe=_nm, appr_eq=_nm)),
 dict(key=("NY", "Gas", "20-G-0381", "2022-01-20"), utility="Niagara Mohawk (National Grid)",
  set=dict(_rates, req_rev=41.8, appr_rb=1560.299,
   note="Three-year plan: the first-year increase after customer credits, then $15.7M and $16.3M. Before credits, the order shows $12.5M, $29.1M and $33.0M. The ROE asked is for a one-year plan; for several years the company asked for 10%."),
  was=dict(src_type="press", src=_ng[0], url=_ng[1],
   note="Three-year plan; first-year amount as smoothed for bills and before customer credits, then $15.7M and $16.3M. The company's investor summary shows $13M, $29M and $33M."),
  fsrc=dict(date=_nm, docket=_nm, appr_roe=_nm, appr_eq=_nm)),
 dict(key=("NY", "Gas", "16-G-0257", "2017-04-20"), utility="National Fuel Gas Distribution (New York)",
  set=dict(req_roe=10.2, appr_ror=6.92, appr_cod=5.62, appr_rb=704.011, filed="2016-04-28", src_type="order", src=_nf[0], url=_nf[1]),
  was=dict(filed="2016-04", src_type="press", src=_ns[0], url=_ns[1]),
  fsrc=dict(req_rev=_nf, appr_rev=_nf, appr_eq=_nf, filed=_nf, docket=_nf, date=_nf, note=_ct)),
]
# Round 40, Dec 24, 2026: Missouri docket numbers, filing days and final figures, from the commission's own case files.
UPD += [
{'key': ('MO', 'Electric', 'ER-2024-0319 (to verify)', '2025-04-23'), 'utility': 'Ameren Missouri', 'was': {'docket': 'ER-2024-0319 (to verify)', 'req_rev': 446.0, 'filed': None, 'note': 'Two unopposed agreements; request derived ($91M less than requested). $9 customer charge unchanged.'}, 'set': {'docket': 'ER-2024-0319', 'req_rev': 446.2, 'filed': '2024-06-28', 'note': 'Two unopposed agreements that set no ROE. The $9 monthly customer charge stays the same.'}, 'fsrc': {'docket': ('Missouri PSC order, Apr 23, 2025', 'https://efis.psc.mo.gov/Document/Display/829731'), 'req_rev': ('Missouri PSC order, Apr 23, 2025', 'https://efis.psc.mo.gov/Document/Display/829731'), 'filed': ('Missouri PSC order, Apr 23, 2025', 'https://efis.psc.mo.gov/Document/Display/829731')}},
{'key': ('MO', 'Gas', 'n/s', '2025-07-16'), 'utility': 'Ameren Missouri', 'was': {'docket': 'n/s', 'filed': None}, 'set': {'docket': 'GR-2024-0369', 'filed': '2024-09-30'}, 'fsrc': {'docket': ('Missouri PSC order, Jul 16, 2025', 'https://efis.psc.mo.gov/Document/Display/839708'), 'filed': ('Missouri PSC order, Jul 16, 2025', 'https://efis.psc.mo.gov/Document/Display/839708')}},
{'key': ('MO', 'Gas', 'n/s', '2025-09-03'), 'utility': 'Spire Missouri', 'was': {'docket': 'n/s', 'filed': None, 'note': 'Unopposed agreement; low-income programs approved.'}, 'set': {'docket': 'GR-2025-0107', 'filed': '2024-11-25', 'note': 'Unopposed agreement; low-income programs approved. The increase is $104.6M for Spire East and $105.4M for Spire West.'}, 'fsrc': {'docket': ('Missouri PSC order, Sep 3, 2025', 'https://efis.psc.mo.gov/Document/Display/847852'), 'filed': ('Missouri PSC order, Sep 3, 2025', 'https://efis.psc.mo.gov/Document/Display/847852')}},
{'key': ('MO', 'Electric', 'ER-2022-0337 (to verify)', '2023-06-15'), 'utility': 'Ameren Missouri', 'was': {'docket': 'ER-2022-0337 (to verify)', 'date': '2023-06-15'}, 'set': {'docket': 'ER-2022-0337', 'date': '2023-06-14'}, 'fsrc': {'docket': ('Missouri PSC order, Jun 14, 2023', 'https://efis.psc.mo.gov/Document/Display/114262'), 'date': ('Missouri PSC order, Jun 14, 2023', 'https://efis.psc.mo.gov/Document/Display/114262')}},
{'key': ('MO', 'Gas', 'GR-2022-0179 (to verify)', '2022-12-01'), 'utility': 'Spire Missouri', 'was': {'docket': 'GR-2022-0179 (to verify)', 'date': '2022-12-01', 'filed': None, 'note': 'Agreement approved; winter usage charges rose in both Spire East and West.'}, 'set': {'docket': 'GR-2022-0179', 'date': '2022-11-30', 'filed': '2022-04-01', 'note': 'Agreement approved; winter usage charges rose in both Spire East and West. The increase is $32.4M for Spire East and $45.6M for Spire West.'}, 'fsrc': {'docket': ('Missouri PSC order, Nov 30, 2022', 'https://efis.psc.mo.gov/Document/Display/134385'), 'date': ('Missouri PSC order, Nov 30, 2022', 'https://efis.psc.mo.gov/Document/Display/134385'), 'filed': ('Missouri PSC case file, GR-2022-0179', 'https://efis.psc.mo.gov/Case/Display/12380')}},
{'key': ('MO', 'Electric', 'ER-2022-0129 (to verify)', '2023-01-04'), 'utility': 'Evergy Missouri Metro', 'was': {'docket': 'ER-2022-0129 (to verify)', 'filed': None}, 'set': {'docket': 'ER-2022-0129', 'filed': '2022-01-07'}, 'fsrc': {'docket': ('Missouri PSC order, Sep 22, 2022', 'https://efis.psc.mo.gov/Document/Display/183294'), 'filed': ('Missouri PSC order, Sep 22, 2022', 'https://efis.psc.mo.gov/Document/Display/183294')}},
{'key': ('MO', 'Electric', 'ER-2022-0130 (to verify)', '2023-01-04'), 'utility': 'Evergy Missouri West', 'was': {'docket': 'ER-2022-0130 (to verify)', 'filed': None}, 'set': {'docket': 'ER-2022-0130', 'filed': '2022-01-07'}, 'fsrc': {'docket': ('Missouri PSC order, Sep 22, 2022', 'https://efis.psc.mo.gov/Document/Display/183294'), 'filed': ('Missouri PSC order, Sep 22, 2022', 'https://efis.psc.mo.gov/Document/Display/183294')}},
{'key': ('MO', 'Electric', 'ER-2021-0240 (to verify)', '2022-02-28'), 'utility': 'Ameren Missouri', 'was': {'docket': 'ER-2021-0240 (to verify)', 'filed': None}, 'set': {'docket': 'ER-2021-0240', 'filed': '2021-03-31'}, 'fsrc': {'docket': ('Missouri PSC order, Dec 22, 2021', 'https://efis.psc.mo.gov/Document/Display/102959'), 'filed': ('Missouri PSC order, Dec 22, 2021', 'https://efis.psc.mo.gov/Document/Display/102959')}},
{'key': ('MO', 'Gas', 'GR-2021-0241 (to verify)', '2022-02-28'), 'utility': 'Ameren Missouri (gas)', 'was': {'docket': 'GR-2021-0241 (to verify)', 'filed': None, 'appr_rb': None}, 'set': {'docket': 'GR-2021-0241', 'filed': '2021-03-31', 'appr_rb': 313.0}, 'fsrc': {'docket': ('Missouri PSC order, Dec 22, 2021', 'https://efis.psc.mo.gov/Document/Display/134770'), 'filed': ('Missouri PSC order, Dec 22, 2021', 'https://efis.psc.mo.gov/Document/Display/134770'), 'appr_rb': ('Missouri PSC order, Dec 22, 2021', 'https://efis.psc.mo.gov/Document/Display/134770')}},
{'key': ('MO', 'Electric', 'ER-2026-0143', '2026-12-16'), 'utility': 'Evergy Missouri Metro', 'was': {'appr_rev': None, 'appr_rb': None, 'appr_ror': 7.25, 'appr_eq': 52.19, 'appr_cod': 4.54, 'note': "Commission adopted staff's 9.73% ROE and called 10.5% excessive. Revenue settled by unopposed agreement; the total increase is not confirmed from the order text. Ask is before fuel rebasing ($140.4M with it). Effective Dec 26, 2026."}, 'set': {'appr_rev': 66.466723, 'appr_rb': 3882.412639, 'appr_ror': 7.25, 'appr_eq': 52.19, 'appr_cod': 4.54, 'note': "The commission adopted its staff's 9.73% ROE and called 10.5% excessive. Other revenue issues were settled. The order gives no total; the increase shown is the figure that the commission staff worked out from it and the company reviewed."}, 'fsrc': {'appr_rev': ('Commission staff accounting schedules, Dec 18, 2026', 'https://efis.psc.mo.gov/Document/Display/903278'), 'appr_rb': ('Commission staff accounting schedules, Dec 18, 2026', 'https://efis.psc.mo.gov/Document/Display/903278'), 'appr_ror': ('Commission staff accounting schedules, Dec 18, 2026', 'https://efis.psc.mo.gov/Document/Display/903278'), 'appr_eq': ('Missouri PSC Report and Order, Dec 16, 2026', 'https://efis.psc.mo.gov/Document/Display/902824'), 'appr_cod': ('Missouri PSC Report and Order, Dec 16, 2026', 'https://efis.psc.mo.gov/Document/Display/902824')}},
{'key': ('MO', 'Electric', 'ER-2018-0145', '2018-11-26'), 'utility': 'Evergy Missouri Metro (formerly Kansas City Power & Light)', 'was': {'date': '2018-11-26', 'note': 'The date is the tariff approval. New rates took effect Dec 6, 2018.'}, 'set': {'date': '2018-10-31', 'note': 'The date is the order approving the settlement. New rates took effect Dec 6, 2018.'}, 'fsrc': {'date': ('Missouri PSC order, Oct 31, 2018', 'https://efis.psc.mo.gov/Document/Display/354769')}},
{'key': ('MO', 'Electric', 'ER-2018-0146', '2018-11-26'), 'utility': 'Evergy Missouri West (formerly KCP&L Greater Missouri Operations)', 'was': {'date': '2018-11-26', 'note': 'The date is the tariff approval. New rates took effect Dec 6, 2018.'}, 'set': {'date': '2018-10-31', 'note': 'The date is the order approving the settlement. New rates took effect Dec 6, 2018.'}, 'fsrc': {'date': ('Missouri PSC order, Oct 31, 2018', 'https://efis.psc.mo.gov/Document/Display/354769')}},
]
# verify-15: 1 label cleared (Evergy Missouri West), 1 row linked (Spire Missouri, label kept). Paste after verify-14. No docket changes.
# The Evergy order approves the settlement without repeating its amount; the $55M is in paragraph 1 of the approved settlement.
_e = "https://efis.psc.mo.gov/Document/Display/"
_or = ("Missouri PSC report and order, Dec 4, 2024", _e + "809083")
_st = ("Settlement approved by the Missouri PSC, filed Oct 2, 2024", _e + "801386")
_ev = ("Evergy Missouri West 2024 financial report", "https://investors.evergy.com/static-files/79c41fa2-1bd9-445b-9de7-9ec40e2ddd01")
_sp = ("Missouri PSC amended report and order, Nov 12, 2021", _e + "140394")
_ss = ("Missouri PSC staff accounting schedules for the amended order, Nov 2021", _e + "141472")
UPD += [
 dict(key=("MO", "Electric", "ER-2024-0189", "2024-12-04"), utility="Evergy Missouri West",
  set=dict(src_type="order", src=_or[0], url=_or[1]),
  was=dict(src_type="press", src=_ev[0], url=_ev[1]),
  fsrc=dict(date=_or, appr_rev=_st, req_roe=_ev, req_eq=_ev, note=_ev)),
 dict(key=("MO", "Gas", "GR-2021-0108", "2021-11-12"), utility="Spire Missouri",
  set=dict(appr_cod=3.99), was={},
  fsrc=dict(date=_sp, docket=_sp, appr_cod=_sp, appr_eq=_ss, appr_ror=_ss)),
]
# Round 41, Dec 24, 2026: SWEPCO Arkansas 2022 filing day and requested return.
UPD += [
{'key': ('AR', 'Electric', '21-070-U', '2022-05-23'), 'utility': 'Southwestern Electric Power (SWEPCO)', 'was': {'filed': '2021-07', 'req_ror': None}, 'set': {'filed': '2021-07-23', 'req_ror': 5.69}, 'fsrc': {'filed': ('Arkansas PSC quarterly report, Jun 2022', 'https://apsc.arkansas.gov/wp-content/uploads/QR_06-30-22.pdf'), 'req_ror': ('Arkansas PSC quarterly report, Jun 2022', 'https://apsc.arkansas.gov/wp-content/uploads/QR_06-30-22.pdf')}},
]
# verify-16: 4 labels cleared (CenterPoint Ohio, Columbia Gas PA 2018, Nicor 2018, Ameren Illinois electric 2018), 5 rows linked with labels kept. Paste after verify-15. No docket changes.
_oh = ("PUCO annual report, fiscal year 2026, page 9", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf")
_on = ("Ohio News, Jan 8, 2026", "https://www.ohio.news/stories/five-things-to-know-for-thursday-jan-8/")
_pa = ("Pennsylvania PUC letter approving the new rates, Dec 14, 2018", "https://www.puc.pa.gov/pcdocs/1598371.docx")
_pr = ("Pennsylvania PUC news release, June 13, 2018", "https://www.puc.pa.gov/press-release/by-id/4043")
_pd = ("Pennsylvania PUC docket page", "https://www.puc.pa.gov/docket/R-2018-2647577")
_pt = ("Pittsburgh Tribune-Review", "https://archive.triblive.com/news/regional/state-cuts-columbia-gas-rate-hike-in-half-company-to-refund-23-8-million-to-customers")
_i18 = ("Illinois Commerce Commission 2018 annual report", "https://beta.ilga.gov/reports/ReportsSubmitted/260RSGAEmail587RSGAAttach2018%20Annual%20Report.pdf")
_i19 = ("Illinois Commerce Commission 2019 annual report, page 4", "https://beta.ilga.gov/reports/ReportsSubmitted/778RSGAEmail1657RSGAAttach2019%20Annual%20Report%20Electricity%20Gas%20Water%20Sewer.pdf")
_i23 = ("Illinois Commerce Commission 2023 annual report", "https://ilga.gov/reports/ReportsSubmitted/4691RSGAEmail9924RSGAAttach2023%20Electricity%20Gas%20Water%20Sewer%20Report.pdf")
_nb = ("NBC Chicago, Feb 1, 2018", "https://www.nbcchicago.com/news/local/commission-approves-first-nicor-rate-hike-in-nearly-a-decade-472174113.html")
_ef = ("Effingham Radio, Nov 3, 2018", "https://www.effinghamradio.com/2018/11/03/icc-sets-new-electric-and-gas-rates-for-ameren/")
_de = ("DE PSC news release, Nov 20, 2018", "https://depsc.delaware.gov/2018/11/20/public-service-commission-approves-settlement-reduce-delmarva-power-gas-rates/")
UPD += [
 dict(key=("OH", "Gas", "24-0832-GA-AIR", "2026-01-07"), utility="CenterPoint Energy Ohio (formerly Vectren Energy Delivery of Ohio)",
  set=dict(src_type="release", src=_oh[0], url=_oh[1]), was=dict(src_type="press", src=_on[0], url=_on[1]),
  fsrc=dict(appr_rev=_oh, appr_roe=_oh, note=_oh)),
 dict(key=("PA", "Gas", "R-2018-2647577", "2018-12-06"), utility="Columbia Gas of Pennsylvania",
  set=dict(src_type="release", src=_pa[0], url=_pa[1]), was=dict(src_type="press", src=_pt[0], url=_pt[1]),
  fsrc=dict(appr_rev=_pa, docket=_pa, date=_pd, req_rev=_pr, bill=_pt, filed=_pt, note=_pt)),
 dict(key=("IL", "Gas", "17-0124", "2018-01-31"), utility="Nicor Gas",
  set=dict(src_type="release", src=_i18[0], url=_i18[1]), was=dict(src_type="press", src=_nb[0], url=_nb[1]),
  fsrc=dict(appr_rev=_i18, req_rev=_nb, date=_nb, note=_nb)),
 dict(key=("IL", "Electric", "18-0807", "2018-11-01"), utility="Ameren Illinois",
  set=dict(src_type="release", src=_i18[0], url=_i18[1]), was=dict(src_type="press", src=_ef[0], url=_ef[1]),
  fsrc=dict(appr_rev=_i18, date=_ef, filed=_ef, note=_ef)),
 # label kept, official links added
 dict(key=("IL", "Gas", "18-0463", "2018-11-01"), utility="Ameren Illinois", set={}, was={}, fsrc=dict(appr_rev=_i18)),
 dict(key=("IL", "Electric", "18-0808", "2018-12-04"), utility="Commonwealth Edison (ComEd)", set={}, was={}, fsrc=dict(appr_rev=_i18)),
 dict(key=("IL", "Electric", "19-0436", "2019-12-17"), utility="Ameren Illinois",
  set=dict(note="Yearly update under the state's formula rate law. The date is the company's announcement of the approval. The commission's 2019 report gives a decrease of about $60.1M and does not say what it is measured against."),
  was=dict(note="Yearly update under the state's formula rate law. The date is the company's announcement of the approval."), fsrc=dict(note=_i19)),
 dict(key=("IL", "Electric", "22-0487", "2023-12-14"), utility="Ameren Illinois", set={}, was={}, fsrc=dict(appr_roe=_i23)),
 dict(key=("DE", "Gas", "17-0978", "2018-11-08"), utility="Delmarva Power & Light (Delaware gas)", set={}, was={}, fsrc=dict(date=_de)),
]
# Round 48, Dec 24, 2026: returns and equity shares read from New York, Maryland and Massachusetts orders.
UPD += [
{'key': ('NY', 'Electric', '23-E-0418', '2024-07-18'), 'utility': 'Central Hudson Gas & Electric', 'was': {'appr_roe': None, 'appr_eq': None, 'appr_ror': None, 'appr_rb': None}, 'set': {'appr_roe': 9.5, 'appr_eq': 48.0, 'appr_ror': 6.92, 'appr_rb': 1787.977}, 'fsrc': {'appr_roe': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_eq': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_ror': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_rb': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D')}},
{'key': ('NY', 'Gas', '23-G-0419', '2024-07-18'), 'utility': 'Central Hudson Gas & Electric', 'was': {'appr_roe': None, 'appr_eq': None, 'appr_ror': None, 'appr_rb': None}, 'set': {'appr_roe': 9.5, 'appr_eq': 48.0, 'appr_ror': 6.92, 'appr_rb': 717.414}, 'fsrc': {'appr_roe': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_eq': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_ror': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D'), 'appr_rb': ('New York PSC order, Cases 23-E-0418 and 23-G-0419, Jul 18, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B40BCC690-0000-C515-A333-00F2D407DA6F%7D')}},
{'key': ('NY', 'Electric', '24-E-0461', '2025-08-14'), 'utility': 'Central Hudson Gas & Electric', 'was': {'appr_roe': None, 'appr_eq': None, 'appr_ror': None, 'appr_cod': None, 'appr_rb': None, 'req_roe': None, 'req_eq': None}, 'set': {'appr_roe': 9.5, 'appr_eq': 48.0, 'appr_ror': 6.97, 'appr_cod': 4.65, 'appr_rb': 2010.683, 'req_roe': 10.0, 'req_eq': 48.0}, 'fsrc': {'appr_roe': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_eq': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_ror': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_cod': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_rb': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'req_roe': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'req_eq': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D')}},
{'key': ('NY', 'Gas', '24-G-0462', '2025-08-14'), 'utility': 'Central Hudson Gas & Electric', 'was': {'appr_roe': None, 'appr_eq': None, 'appr_ror': None, 'appr_cod': None, 'appr_rb': None, 'req_roe': None, 'req_eq': None}, 'set': {'appr_roe': 9.5, 'appr_eq': 48.0, 'appr_ror': 6.97, 'appr_cod': 4.65, 'appr_rb': 801.154, 'req_roe': 10.0, 'req_eq': 48.0}, 'fsrc': {'appr_roe': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_eq': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_ror': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_cod': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'appr_rb': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'req_roe': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D'), 'req_eq': ('New York PSC order, Cases 24-E-0461 and 24-G-0462, Aug 14, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B4091A998-0000-C61A-AC58-2431EE2485A1%7D')}},
{'key': ('NY', 'Gas', '23-G-0627', '2024-12-19'), 'utility': 'National Fuel Gas Distribution (New York)', 'was': {'appr_eq': None, 'appr_ror': None, 'appr_cod': None, 'note': 'Levelized first-year figure; $35.7M and $36.5M follow. ROE not stated in the release.'}, 'set': {'appr_eq': 48.0, 'appr_ror': 7.3, 'appr_cod': 5.09, 'note': 'Levelized first-year figure; $35.7M and $36.5M follow.'}, 'fsrc': {'appr_eq': ('New York PSC order, Case 23-G-0627, Dec 19, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B5025E093-0000-C41F-AE4B-CF707AB6DB6D%7D'), 'appr_ror': ('New York PSC order, Case 23-G-0627, Dec 19, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B5025E093-0000-C41F-AE4B-CF707AB6DB6D%7D'), 'appr_cod': ('New York PSC order, Case 23-G-0627, Dec 19, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B5025E093-0000-C41F-AE4B-CF707AB6DB6D%7D')}},
{'key': ('NY', 'Gas', '23-G-0225', '2024-08-15'), 'utility': 'Brooklyn Union Gas (KEDNY, National Grid)', 'was': {'appr_eq': None}, 'set': {'appr_eq': 48.0}, 'fsrc': {'appr_eq': ('New York PSC order, Cases 23-G-0225 and 23-G-0226, Aug 15, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B30BC5791-0000-C718-B87D-7ED49C5EE2C2%7D')}},
{'key': ('NY', 'Gas', '23-G-0226', '2024-08-15'), 'utility': 'KeySpan Gas East (KEDLI, National Grid)', 'was': {'appr_eq': None}, 'set': {'appr_eq': 48.0}, 'fsrc': {'appr_eq': ('New York PSC order, Cases 23-G-0225 and 23-G-0226, Aug 15, 2024', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B30BC5791-0000-C718-B87D-7ED49C5EE2C2%7D')}},
{'key': ('NY', 'Gas', '24-G-0447', '2025-06-12'), 'utility': 'Corning Natural Gas', 'was': {'appr_eq': None, 'appr_ror': None, 'appr_cod': None, 'appr_rb': None, 'req_eq': None, 'req_ror': None}, 'set': {'appr_eq': 48.0, 'appr_ror': 8.03, 'appr_cod': 6.67, 'appr_rb': 98.719, 'req_eq': 48.53, 'req_ror': 8.74}, 'fsrc': {'appr_eq': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D'), 'appr_ror': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D'), 'appr_cod': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D'), 'appr_rb': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D'), 'req_eq': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D'), 'req_ror': ('New York PSC order, Case 24-G-0447, Jun 12, 2025', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B100C6597-0000-C93A-A59C-BAD725EFF62D%7D')}},
{'key': ('NY', 'Gas', '21-G-0394', '2022-06-16'), 'utility': 'Corning Natural Gas', 'was': {'appr_eq': None, 'appr_ror': None, 'appr_cod': None, 'req_roe': None}, 'set': {'appr_eq': 48.0, 'appr_ror': 6.53, 'appr_cod': 4.04, 'req_roe': 10.2}, 'fsrc': {'appr_eq': ('New York PSC order, Case 21-G-0394, Jun 16, 2022', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA9C861A3-C1EC-4DE2-B049-019616F7A709%7D'), 'appr_ror': ('New York PSC order, Case 21-G-0394, Jun 16, 2022', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA9C861A3-C1EC-4DE2-B049-019616F7A709%7D'), 'appr_cod': ('New York PSC order, Case 21-G-0394, Jun 16, 2022', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA9C861A3-C1EC-4DE2-B049-019616F7A709%7D'), 'req_roe': ('New York PSC order, Case 21-G-0394, Jun 16, 2022', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA9C861A3-C1EC-4DE2-B049-019616F7A709%7D')}},
{'key': ('NY', 'Gas', '26-G-0283', '2026-10-15'), 'utility': 'Valley Energy (New York)', 'was': {'req_roe': None, 'appr_roe': None, 'req_eq': None, 'appr_eq': None, 'req_ror': None, 'appr_ror': None, 'appr_cod': None, 'note': 'The meeting summary gives no return.'}, 'set': {'req_roe': 10.51, 'appr_roe': 9.35, 'req_eq': 46.0, 'appr_eq': 46.0, 'req_ror': 7.55, 'appr_ror': 7.09, 'appr_cod': 5.21, 'note': 'The company limited its ask to $300,000. The commission found its filing could support $393,576.'}, 'fsrc': {'req_roe': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'appr_roe': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'req_eq': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'appr_eq': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'req_ror': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'appr_ror': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D'), 'appr_cod': ('New York PSC order, Case 26-G-0283, Oct 15, 2026', 'https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B106745A1-0000-CF1A-AECD-798AF11CCF2E%7D')}},
{'key': ('MD', 'Electric', 'Case 9655', '2021-06-28'), 'utility': 'Potomac Electric Power (Pepco)', 'was': {'appr_roe': None, 'appr_eq': None, 'appr_ror': None, 'appr_cod': None}, 'set': {'appr_roe': 9.55, 'appr_eq': 50.5, 'appr_ror': 7.21, 'appr_cod': 4.82}, 'fsrc': {'appr_roe': ('Maryland PSC Order 89868, Case 9655, Jun 28, 2021', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89868-Case-No.-9655-Pepco-MYP-Order.pdf'), 'appr_eq': ('Maryland PSC Order 89868, Case 9655, Jun 28, 2021', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89868-Case-No.-9655-Pepco-MYP-Order.pdf'), 'appr_ror': ('Maryland PSC Order 89868, Case 9655, Jun 28, 2021', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89868-Case-No.-9655-Pepco-MYP-Order.pdf'), 'appr_cod': ('Maryland PSC Order 89868, Case 9655, Jun 28, 2021', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89868-Case-No.-9655-Pepco-MYP-Order.pdf')}},
{'key': ('MD', 'Gas', 'Case 9704', '2023-12-14'), 'utility': 'Washington Gas Light (Maryland)', 'was': {'appr_eq': None, 'appr_ror': None, 'appr_rb': None}, 'set': {'appr_eq': 52.0, 'appr_ror': 7.04, 'appr_rb': 1394.323}, 'fsrc': {'appr_eq': ('Maryland PSC Order 90943, Case 9704, Dec 14, 2023', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-90943-WGL-Order-on-App-to-Increase-Rates-1.pdf'), 'appr_ror': ('Maryland PSC Order 90943, Case 9704, Dec 14, 2023', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-90943-WGL-Order-on-App-to-Increase-Rates-1.pdf'), 'appr_rb': ('Maryland PSC Order 90943, Case 9704, Dec 14, 2023', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-90943-WGL-Order-on-App-to-Increase-Rates-1.pdf')}},
{'key': ('MD', 'Gas', 'Case 9849', '2026-07-27'), 'utility': 'Washington Gas Light (Maryland)', 'was': {'appr_eq': None, 'req_eq': None}, 'set': {'appr_eq': 52.0, 'req_eq': 54.269}, 'fsrc': {'appr_eq': ('Maryland PSC order, Case 9849, Jul 27, 2026', 'https://psc.maryland.gov/wp-content/uploads/2026/07/Order_WGL_App_GasRateInc-9849.pdf'), 'req_eq': ('Maryland PSC order, Case 9849, Jul 27, 2026', 'https://psc.maryland.gov/wp-content/uploads/2026/07/Order_WGL_App_GasRateInc-9849.pdf')}},
{'key': ('MD', 'Electric', 'Case 9645', '2020-12-16'), 'utility': 'Baltimore Gas and Electric (electric)', 'was': {'appr_eq': None, 'req_eq': None}, 'set': {'appr_eq': 52.0, 'req_eq': 52.0}, 'fsrc': {'appr_eq': ('Maryland PSC Order 89678, Case 9645, Dec 16, 2020', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89678-Case-No.-9645-BGE-Multi-Year-Rate-Plan-Order.pdf'), 'req_eq': ('Maryland PSC Order 89678, Case 9645, Dec 16, 2020', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89678-Case-No.-9645-BGE-Multi-Year-Rate-Plan-Order.pdf')}},
{'key': ('MD', 'Gas', 'Case 9645 (gas)', '2020-12-16'), 'utility': 'Baltimore Gas and Electric (gas)', 'was': {'appr_eq': None, 'req_eq': None}, 'set': {'appr_eq': 52.0, 'req_eq': 52.0}, 'fsrc': {'appr_eq': ('Maryland PSC Order 89678, Case 9645, Dec 16, 2020', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89678-Case-No.-9645-BGE-Multi-Year-Rate-Plan-Order.pdf'), 'req_eq': ('Maryland PSC Order 89678, Case 9645, Dec 16, 2020', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-89678-Case-No.-9645-BGE-Multi-Year-Rate-Plan-Order.pdf')}},
{'key': ('MD', 'Electric', 'Case 9424', '2017-02-15'), 'utility': 'Delmarva Power & Light (MD)', 'was': {'appr_ror': None, 'appr_rb': None}, 'set': {'appr_ror': 6.74, 'appr_rb': 707.246}, 'fsrc': {'appr_ror': ('Maryland PSC Order 88033, Case 9424, Feb 15, 2017', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-88033-Case-No.-9424-Delmarva-Power-Rate-Case.pdf'), 'appr_rb': ('Maryland PSC Order 88033, Case 9424, Feb 15, 2017', 'https://psc.maryland.gov/wp-content/uploads/Order-No.-88033-Case-No.-9424-Delmarva-Power-Rate-Case.pdf')}},
{'key': ('MA', 'Gas', 'D.P.U. 26-50', '2026-11-30'), 'utility': 'Boston Gas (National Grid)', 'was': {'req_eq': None, 'appr_eq': None, 'appr_ror': None, 'appr_rb': None}, 'set': {'req_eq': 53.13, 'appr_eq': 50.11, 'appr_ror': 6.88, 'appr_rb': 5137.898}, 'fsrc': {'req_eq': ('Massachusetts DPU order, D.P.U. 26-50, Nov 30, 2026', 'https://www.mass.gov/doc/dpu-26-50-final-order-113026/download'), 'appr_eq': ('Massachusetts DPU order, D.P.U. 26-50, Nov 30, 2026', 'https://www.mass.gov/doc/dpu-26-50-final-order-113026/download'), 'appr_ror': ('Massachusetts DPU order, D.P.U. 26-50, Nov 30, 2026', 'https://www.mass.gov/doc/dpu-26-50-final-order-113026/download'), 'appr_rb': ('Massachusetts DPU order, D.P.U. 26-50, Nov 30, 2026', 'https://www.mass.gov/doc/dpu-26-50-final-order-113026/download')}},
]
# verify-17: 0 labels cleared, 3 rows improved. Paste after verify-16. No docket changes.
# Black Hills Colorado Electric: the DATE changes (2017-01-01, when rates began, to 2016-12-19, the commission's decision).
_co = ("Colorado PUC Decision C17-0275, Apr 7, 2017", "https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/2017/C17-0275_16AL-0326E.pdf")
_xb = ("Colorado PUC bulletin", "https://content.govdelivery.com/accounts/CODORA/bulletins/423911b")
_mt = ("Montana Free Press, Dec 21, 2026", "https://montanafreepress.org/2026/12/21/rate-increase-psc-northwestern-energy/")
UPD += [
 dict(key=("CO", "Electric", "16AL-0326E", "2017-01-01"), utility="Black Hills Colorado Electric",
  set=dict(date="2016-12-19", note="Decision C16-1140; new rates began in January 2017, and the company asked for a rehearing on Jan 9, 2017. A gas power plant recovered through a separate rider has its own capital structure, with 32.7% equity."),
  was=dict(date="2017-01-01", note="The source shows only that these terms took effect in January 2017. A gas power plant recovered through a separate rider has its own capital structure, with 32.7% equity."),
  fsrc=dict(date=_co, docket=_co, note=_co)),
 dict(key=("CO", "Gas", "25AL-0538G", "2026-09-04"), utility="Public Service Co. of Colorado",
  set=dict(note="The PUC confirms the date, the settlement amount, the 35% cut from the request and the bill impact; the ROE and equity share are still from press."),
  was=dict(note="PUC confirms date, 35% cut from request and bill impact; amount, ROE and equity still from press."), fsrc=dict(appr_rev=_xb)),
 dict(key=("MT", "Electric", "2024.05.053", "2025-12-24"), utility="NorthWestern Energy",
  set=dict(note="Final Order 7968t. Base-rate figures; lower supply costs offset most of the increase. Part of the Yellowstone County gas plant's cost was disallowed; on Dec 18, 2026 the commission raised the amount allowed to $265.9M, and the new rates are not set yet. Dollar and equity figures from the company."),
  was=dict(note="Final Order 7968t. Base-rate figures; lower supply costs offset most of the increase. Part of the Yellowstone County gas plant's cost was disallowed. Dollar and equity figures from the company."), fsrc=dict(note=_mt)),
]
# Round 50, Dec 25, 2026: Virginia asks and filing dates.
UPD += [
{'key': ('VA', 'Electric', 'PUR-2020-00015', '2020-11-24'), 'utility': 'Appalachian Power', 'was': {'req_rev': None, 'appr_rev': None, 'req_roe': None, 'filed': None, 'note': '2020 triennial review (2017-19); partly reversed by the Supreme Court of Virginia in Aug 2022.'}, 'set': {'req_rev': 65.0, 'appr_rev': 0.0, 'req_roe': 9.9, 'filed': '2020-03-31', 'note': '2020 review of 2017 to 2019. The commission refused any increase; the ask is rounded. The Supreme Court of Virginia partly reversed this in Aug 2022, and a $28.4M increase followed.'}, 'fsrc': {'req_rev': ('Supreme Court of Virginia opinion, Aug 18, 2022', 'https://vacourts.gov/opinions/opnscvwp/1210391.pdf'), 'appr_rev': ('Supreme Court of Virginia opinion, Aug 18, 2022', 'https://vacourts.gov/opinions/opnscvwp/1210391.pdf'), 'req_roe': ('Supreme Court of Virginia opinion, Aug 18, 2022', 'https://vacourts.gov/opinions/opnscvwp/1210391.pdf'), 'filed': ('Supreme Court of Virginia opinion, Aug 18, 2022', 'https://vacourts.gov/opinions/opnscvwp/1210391.pdf')}},
{'key': ('VA', 'Electric', 'PUR-2019-00050', '2019-11-21'), 'utility': 'Dominion Energy Virginia', 'was': {'filed': None}, 'set': {'filed': '2019-03-29'}, 'fsrc': {'filed': ('Virginia SCC report to the General Assembly, 2019 (RD320)', 'https://rga.lis.virginia.gov/Published/2019/RD320/PDF')}},
{'key': ('VA', 'Electric', 'PUR-2023-00002', '2023-11-30'), 'utility': 'Appalachian Power', 'was': {'req_roe': None}, 'set': {'req_roe': 10.6}, 'fsrc': {'req_roe': ('Virginia SCC report to the General Assembly, 2024 (RD717)', 'https://rga.lis.virginia.gov/Published/2024/RD717/PDF')}},
]
# verify-18: 1 label cleared (Appalachian Power WV 2019), 1 row improved (Nevada Power 2017, label kept). Paste after verify-17.
# DOCKETS CHANGE on both rows (from "n/s ..."); neither old docket is used in extras.py or data/summaries.
_wv = ("West Virginia PSC 2019 management summary report (legislature copy)", "https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2020_14678.pdf")
_wo = ("WV MetroNews, Feb 28, 2019", "https://wvmetronews.com/2019/02/28/psc-approves-base-rate-hikes-for-appalachian-power-wheeling-power/")
_nv = ("Nevada PUC 2019 biennial report (legislature copy)", "https://www.leg.state.nv.us/Division/Research/Library/Documents/ReportsToLeg/2017-2019/337-19.pdf")
UPD += [
 dict(key=("WV", "Electric", "n/s (Appalachian Power 2018 West Virginia case)", "2019-02-28"), utility="Appalachian Power / Wheeling Power",
  set=dict(docket="18-0646-E-42T", req_rev=114.6, appr_rev=44.2, appr_roe=9.75, appr_ror=7.28, note="The commission approved a settlement in February 2019. The exact day is from a news report.",
   src_type="release", src=_wv[0], url=_wv[1]),
  was=dict(docket="n/s (Appalachian Power 2018 West Virginia case)", req_rev=114.0, appr_rev=44.0, note="Date is the news report. The ask is described as upwards of $114M.",
   src_type="press", src=_wo[0], url=_wo[1]),
  fsrc=dict(docket=_wv, req_rev=_wv, appr_rev=_wv, appr_roe=_wv, appr_ror=_wv, date=_wo, filed=_wo, bill=_wo)),
 dict(key=("NV", "Electric", "n/s (Nevada Power 2017 case)", "2017-12-29"), utility="Nevada Power (NV Energy)",
  set=dict(docket="17-06003", appr_rev=-26.0, note="ROE cut from 9.8%. The company's filing supported a $29M increase, but it asked to keep revenue unchanged. Earnings above a 9.7% ROE are shared half and half with customers."),
  was=dict(docket="n/s (Nevada Power 2017 case)", note="ROE cut from 9.8%. The order lowered what the company collects through usage charges by $30M; earnings above a set level are shared with customers."),
  fsrc=dict(docket=_nv, appr_rev=_nv, date=_nv, note=_nv)),
]
# verify-19: 2 labels cleared (SPS New Mexico 2018, Entergy Mississippi 2022), 3 rows get their docket number (labels kept). Paste after verify-18.
# DOCKETS CHANGE on 4 rows: SPS NM 2017 case, SPS NM 2019 case, Atmos Colorado 2022 case, Black Hills Colorado gas 2023 case.
_a18 = ("New Mexico PRC annual report, fiscal 2018, page 13", "https://www.prc.nm.gov/wp-content/uploads/2023/06/2018_PRC-AnnualReport.pdf")
_a19 = ("New Mexico PRC annual report, 2019", "https://www.prc.nm.gov/wp-content/uploads/2023/06/2019_PRC_Annual_Report.pdf")
_xq = ("Xcel Energy earnings release, third quarter 2018", "https://www.sec.gov/Archives/edgar/data/0000072903/000007290318000053/xcelearningsreleaseq32018.htm")
_ms = ("Mississippi PSC commissioner newsletter, July 13, 2022", "https://www.psc.ms.gov/sites/default/files/2022-07/FromtheDeskOfBB_HighlightsJuly12Docket.pdf")
_mu = ("Mississippi Public Utilities Staff report, 2022", "https://www.psc.ms.gov/sites/default/files/MPUS%202022%20Annual%20Report.pdf")
_mc = ("Mississippi Supreme Court opinion, 2022-UR-00803-SCT", "https://caselaw.findlaw.com/court/ms-supreme-court/116588306.html")
_uc = ("Colorado Office of the Utility Consumer Advocate report, FY 2024", "https://dora.colorado.gov/sites/dora/files/documents/FY2024-UCA-SMART-Act-Report.pdf")
_ts = ("Filing in Texas PUC docket 52485, citing the case", "https://interchange.puc.texas.gov/Documents/52485_175_1204242.PDF")
_n = "The company lowered its request to $27M during the case and appealed the order. "
UPD += [
 dict(key=("NM", "Electric", "n/s (SPS New Mexico 2017 case)", "2018-09-05"), utility="Southwestern Public Service (New Mexico)",
  set=dict(docket="17-00255-UT", req_rev=42.5, appr_rev=8.1, filed="2017-10-27", src_type="release", src=_a18[0], url=_a18[1],
   note=_n + "In a 2019 settlement of the appeals, the commission changed its order to a 9.56% ROE and 53.97% equity. During the case the company also asked for 58% equity."),
  was=dict(docket="n/s (SPS New Mexico 2017 case)", req_rev=43.0, appr_rev=8.0, filed="2017-10", src_type="press", src=_xq[0], url=_xq[1],
   note=_n + "In February 2019 it agreed with the commission to seek a revised order at a 9.56% ROE and 53.97% equity."),
  fsrc=dict(docket=_a19, date=_a18, filed=_a18, req_rev=_a18, req_roe=_a18, appr_rev=_a18, appr_roe=_a18, appr_eq=_a18, note=_a19, req_eq=_xq, req_rb=_xq, rb_basis=_xq)),
 dict(key=("MS", "Electric", "2018-UN-205 (2022 plan)", "2022-07-12"), utility="Entergy Mississippi",
  set=dict(outcome="Settled", src_type="release", src=_ms[0], url=_ms[1],
   note="Yearly formula plan. The commission approved $83M in total, which also covers $34.1M for 2021. A 4% limit cut the first figure of about $70M. The state supreme court upheld the order in September 2024."),
  was=dict(outcome="Not stated", src_type="press", src=_mc[0], url=_mc[1],
   note="Yearly formula plan. A 4% limit cut the first figure of about $70M. The state supreme court upheld the order in September 2024."),
  fsrc=dict(date=_ms, outcome=_ms, appr_rev=_mu, filed=_mc, note=_mc)),
 # label kept, docket numbers added
 dict(key=("NM", "Electric", "n/s (SPS New Mexico 2019 case)", "2020-05-20"), utility="Southwestern Public Service (New Mexico)",
  set=dict(docket="19-00170-UT"), was=dict(docket="n/s (SPS New Mexico 2019 case)"), fsrc=dict(docket=_ts)),
 dict(key=("CO", "Gas", "n/s (Atmos Colorado 2022 case)", "2023-05-14"), utility="Atmos Energy (Colorado)",
  set=dict(docket="22AL-0348G", note="The company asked for $8.65M. The amount granted is the company's figure for added yearly operating income. The company gives ranges only: ROE 9.3% to 9.6%, equity share 55% to 58%. Date is when new rates began."),
  was=dict(docket="n/s (Atmos Colorado 2022 case)", note="The amount granted is the company's figure for added yearly operating income. The company gives ranges only: ROE 9.3% to 9.6%, equity share 55% to 58%. Date is when new rates began."),
  fsrc=dict(docket=_uc, note=_uc)),
 dict(key=("CO", "Gas", "n/s (Black Hills Colorado gas 2023 case)", "2024-02-13"), utility="Black Hills Energy (Colorado gas)",
  set=dict(docket="23AL-0231G"), was=dict(docket="n/s (Black Hills Colorado gas 2023 case)"), fsrc=dict(docket=_uc)),
]
# verify-20: 3 labels cleared (Atmos Mid-Tex city rate reviews 2022, 2024, 2025). Paste after verify-19. No docket changes.
# In these reviews the cities are the regulator, so a city's ordinance is the order (as on the 2026 row). The review tariff on file with the Railroad Commission fixes the 9.8% ROE.
# 2022: the grant is CORRECTED from $81.4M (the company's added operating income) to $115M (system-wide increase in base rates, as on the 2024 to 2026 rows).
_t = ("Rate Review Mechanism tariff on file with the Railroad Commission of Texas, page 50", "https://www.rrc.texas.gov/media/gastariffs/gftr0049b_6776.pdf")
_s24 = ("City of Seymour, Texas, Ordinance 2024-11, Aug 22, 2024", "https://cityofseymour.org/?p=9258")
_s22 = ("City of Seymour, Texas, Resolution 1533, Sep 15, 2022", "https://cityofseymour.org/?p=8398")
_b25 = ("City of Bellmead, Texas, Ordinance 2025-009", "https://bellmeadtx.gov/DocumentCenter/View/2022/Ordinance-2025-009---Atmos-Steering")
_q22 = ("Texas city council presentation on the settlement, 2022", "https://mccmeetingspublic.blob.core.usgovcloudapi.net/burlesontx-meet-222cec07cc4d42cbabd0b3ddfac13086/ITEM-Attachment-001-4bcd00f26caf4a76a9bf6b727b5b2f0c.pdf")
_a25 = ("Atmos Energy 2025 annual report", "https://s201.q4cdn.com/158157484/files/doc_financials/2025/ar/2025-Annual-Report.pdf")
_a23 = ("Atmos Energy 2023 annual report (10-K)", "https://atmosenergy.com/static/142f792d07021286793599a2372f39e4/Atmos%20Energy%2010-K%202023.pdf")
_hu = ("City of Hurst, Texas, Resolution 1867 and staff report, Sept 2024", "https://hursttx.gov/home/showpublisheddocument/13214/638614658527630000")
_sum = " The tariff the cities adopted fixes the ROE at 9.8% and caps equity at 58%. Figures are system-wide. Date is when the new rates began."
_n25 = "Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began."
_new = "Yearly rate review settled with a group of cities rather than decided by the state; each city passes its own ordinance." + _sum
UPD += [
 dict(key=("TX", "Gas", "n/s (Atmos Cities 2025 rate review)", "2025-10-01"), utility="Atmos Energy (Mid-Tex)",
  set=dict(src_type="order", src=_b25[0], note=_new), was=dict(src_type="press", src="City of Bellmead ordinance, 2025", note=_n25),
  fsrc=dict(appr_roe=_t, note=_t)),
 dict(key=("TX", "Gas", "n/s (Atmos Cities 2024 rate review)", "2024-10-01"), utility="Atmos Energy (Mid-Tex)",
  set=dict(src_type="order", src=_s24[0], url=_s24[1], outcome="Settled", note=_new),
  was=dict(src_type="press", src=_a25[0], url=_a25[1], outcome="Not stated", note=_n25),
  fsrc=dict(appr_rev=_s24, date=_s24, appr_roe=_t, note=_t, appr_eq=_a25, appr_rb=_a25)),
 dict(key=("TX", "Gas", "n/s (Atmos Cities 2022 rate review)", "2022-10-01"), utility="Atmos Energy (Mid-Tex)",
  set=dict(src_type="order", src=_s22[0], url=_s22[1], outcome="Settled", req_rev=141.3, appr_rev=115.0, bill=4.60, bill_note="average home, +6.7%", filed="2022-04-01", note=_new),
  was=dict(src_type="press", src=_a23[0], url=_a23[1], outcome="Not stated", appr_rev=81.402,
   note="Yearly rate review agreed with a group of cities, not decided by the state. The amount granted is the company's figure for added yearly operating income. Date is when new rates began."),
  fsrc=dict(req_rev=_q22, bill=_q22, filed=_q22, appr_roe=_t, note=_t, appr_eq=_a23, appr_rb=_a23, appr_ror=_a23)),
]
# Updates 34, Dec 25, 2026: Atmos Mid-Tex city reviews (batch-57). Sources moved to papers that show a council adopted the settlement.
# CORRECTED: the 2019, 2020 and 2021 amounts are for the member cities only, not system-wide; asks now on the same basis. The 2018 ask is blanked (its basis is unclear).
UPD += [
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2016 rate review)', '2016-06-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'src': 'Town of Addison, Texas, council paper, May 24, 2016', 'url': 'https://agendas.addisontx.gov/docs/2016/CM/20160524_936/1659%5FAtmos%20Rate%20Increase%20Agenda%20Description%2Epdf'}, 'set': {'src': 'City of Azle, Texas, Ordinance 2016-11, May 17, 2016', 'url': 'https://ecode360.com/AZ6233/laws/LF1607075.pdf'}, 'fsrc': {'req_rev': ('Town of Addison, Texas, council paper, May 24, 2016', 'https://agendas.addisontx.gov/docs/2016/CM/20160524_936/1659%5FAtmos%20Rate%20Increase%20Agenda%20Description%2Epdf'), 'bill': ('Town of Addison, Texas, council paper, May 24, 2016', 'https://agendas.addisontx.gov/docs/2016/CM/20160524_936/1659%5FAtmos%20Rate%20Increase%20Agenda%20Description%2Epdf')}},
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2018 rate review)', '2018-10-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'req_rev': 27.4, 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}, 'set': {'req_rev': None, 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. The increase is system-wide; $17.8M of it applies to the member cities. Date is when the new rates began. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}},
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2019 rate review)', '2019-10-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'src': 'City of Richardson, Texas, resolution, 2019', 'url': 'https://www.cor.net/home/showpublisheddocument/27003/637039887446900000', 'bill': None, 'bill_note': None, 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}, 'set': {'src': 'City of Benbrook, Texas, council minutes, Sep 5, 2019 (Resolution 2019-09)', 'url': 'https://benbrook-tx.gov/AgendaCenter/ViewFile/Item/4700?fileID=3632', 'bill': 2.05, 'bill_note': 'average home, +3.7%', 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are for the member cities only, not the whole system. Date is when the new rates began. The company first claimed $70M for the whole system. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}, 'fsrc': {'req_rev': ('City of Denton, Texas, staff report 2019-167, Aug 23, 2019', 'https://www.cityofdenton.com/DocumentCenter/View/1944/2019-167-Atmos-RRM-Settlement-and-Rate-Increase-PDF')}},
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2020 rate review)', '2020-12-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'req_rev': None, 'src': 'Town of Addison, Texas, resolution, Sep 22, 2020', 'url': 'https://agendas.addisontx.gov/docs/2020/CM/20200922_6766/3687%5FResolution%20%2D%20Atmos%20RRM%202020%20%28final%29%2Epdf', 'note': "Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began. The cities' consultants had put the reasonable amount at $81M. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%."}, 'set': {'req_rev': 98.7, 'src': 'City of Cleburne, Texas, council minutes, Oct 13, 2020 (Resolution RS10-2020-113)', 'url': 'https://www.cleburne.net/AgendaCenter/ViewFile/Minutes/_10132020-1183', 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are for the member cities only, not the whole system. Date is when the new rates began. For the whole system the company asked $136.3M, after first claiming $141.2M. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}, 'fsrc': {'req_rev': ('City of Cleburne, Texas, council minutes, Oct 13, 2020', 'https://www.cleburne.net/AgendaCenter/ViewFile/Minutes/_10132020-1183')}},
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2021 rate review)', '2021-12-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'req_rev': 43.4, 'src': 'City of Stephenville, Texas, council papers, 2021', 'url': 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-8d33d72a5fda4d718a352be88519f2a2/ITEM-Attachment-001-7d1ef6c97bd9444985a19a872d2a4b71.pdf', 'note': "Yearly rate review settled with a group of cities rather than decided by the state. Figures are system-wide. Date is when the new rates began. The cities' consultants had put the reasonable amount at $22.34M. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%."}, 'set': {'req_rev': 29.3, 'src': 'City of Parker, Texas, Resolution 2021-674, Aug 3, 2021', 'url': 'https://www.parkertexas.us/DocumentCenter/View/3505/0803-Res-No-2021-674-2021-Atmos-Mid-Tex-RRM-Settlement-w-exhibits---signed', 'note': 'Yearly rate review settled with a group of cities rather than decided by the state. Figures are for the member cities only, not the whole system. Date is when the new rates began. For the whole system the company asked $40.5M, after first claiming $43.4M. The settlement sets no new ROE; the review rules agreed in 2018 fix it at 9.8%.'}, 'fsrc': {'req_rev': ('City of Stephenville, Texas, council papers, 2021', 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-8d33d72a5fda4d718a352be88519f2a2/ITEM-Attachment-001-7d1ef6c97bd9444985a19a872d2a4b71.pdf'), 'bill': ('City of Stephenville, Texas, council papers, 2021', 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-8d33d72a5fda4d718a352be88519f2a2/ITEM-Attachment-001-7d1ef6c97bd9444985a19a872d2a4b71.pdf')}},
{'key': ('TX', 'Gas', 'n/s (Atmos Cities 2023 rate review)', '2023-10-01'), 'utility': 'Atmos Energy (Mid-Tex)', 'was': {'src': 'City of Stephenville, Texas, council papers, 2023', 'url': 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-42d17ab51ef840ecb9370358c95c803d/ITEM-Attachment-001-205bb905f15b4cabb537dfb234df2b85.pdf'}, 'set': {'src': 'City of DeSoto, Texas, Resolution 23-21, Aug 15, 2023', 'url': 'https://ecode360.com/DE6290/laws/LF1854912.pdf'}, 'fsrc': {'req_rev': ('City of Stephenville, Texas, council papers, 2023', 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-42d17ab51ef840ecb9370358c95c803d/ITEM-Attachment-001-205bb905f15b4cabb537dfb234df2b85.pdf'), 'bill': ('City of Stephenville, Texas, council papers, 2023', 'https://mccmeetingspublic.blob.core.usgovcloudapi.net/stphnvlltx-meet-42d17ab51ef840ecb9370358c95c803d/ITEM-Attachment-001-205bb905f15b4cabb537dfb234df2b85.pdf')}},
]
# verify-21: 3 labels cleared (Entergy New Orleans electric and gas 2023, Black Hills Colorado Electric 2016). Paste after verify-20. No docket changes.
# New Orleans: the City Council is the regulator, so its resolution is the order (as on the 2019 rows).
_no = ("New Orleans City Council Resolution R-23-423, Sep 7, 2023", "https://council.nola.gov/council/media/Assets/Committees/Utility/R-23-423-FRP-AIP.pdf")
_k23 = ("Entergy 10-K for 2023 (SEC)", "https://www.sec.gov/Archives/edgar/data/7323/000006598424000012/R11.htm")
_r19 = ("New Orleans City Council Resolution R-19-457, Nov 7, 2019", "https://www.all4energy.org:443/uploads/1/0/5/6/105637723/2019_11_07_cno_r-19-457_res.___order_on_eno_rate_case.pdf")
_dc = "https://www.dora.state.co.us/PUC/DocketsDecisions/decisions/"
_c472 = ("Colorado PUC Decision C17-0472, June 9, 2017", _dc + "2017/C17-0472_16AL-0326E.doc")
_c454 = ("Colorado PUC Decision C17-0454, June 7, 2017", _dc + "2017/C17-0454_16AL-0326E.doc")
_c278 = ("Colorado PUC Decision C17-0278, Apr 10, 2017", _dc + "2017/C17-0278_16AL-0326E.doc")
_r54 = ("Colorado PUC Decision R18-0054, Jan 23, 2018", _dc + "2018/R18-0054_17AL-0477E.doc")
_k17 = ("Black Hills 2017 annual report (10-K)", "https://www.sec.gov/Archives/edgar/data/1130464/000113046418000014/bkh10k122017.htm")
UPD += [
 dict(key=("LA", "Electric", "UD-18-07 (2023 review)", "2023-09-07"), utility="Entergy New Orleans",
  set=dict(src_type="order", src=_no[0], url=_no[1], outcome="Settled", filed="2023-04-28",
   note="Yearly formula review for 2022, decided by the New Orleans City Council, which regulates this utility. The 9.35% ROE was set in 2019 and did not change. With bill credits and the end of other charges, the council put the net change in electric revenue at about $1.65M and expected no increase in typical home bills."),
  was=dict(src_type="press", src=_k23[0], url=_k23[1], outcome="Not stated", filed="2023-04",
   note="Yearly formula review for 2022 (Resolution R-23-423). The 9.35% ROE was set in 2019 and did not change. Credits lowered the first bills further."),
  fsrc=dict(date=_no)),
 dict(key=("LA", "Gas", "UD-18-07 (gas, 2023 review)", "2023-09-07"), utility="Entergy New Orleans (gas)",
  set=dict(src_type="order", src=_no[0], url=_no[1], outcome="Settled", filed="2023-04-28",
   note="Yearly formula review for 2022, decided by the New Orleans City Council, which regulates this utility. The 9.35% ROE was set in 2019 and did not change."),
  was=dict(src_type="press", src=_k23[0], url=_k23[1], outcome="Not stated", filed="2023-04",
   note="Yearly formula review for 2022 (Resolution R-23-423). The 9.35% ROE was set in 2019 and did not change."),
  fsrc=dict(date=_no)),
 dict(key=("CO", "Electric", "16AL-0326E", "2016-12-19"), utility="Black Hills Colorado Electric",
  set=dict(src_type="order", src=_c472[0], url=_c472[1], outcome="Fully litigated", req_rev=14.811, appr_rev=1.2, filed="2016-05-03",
   note="Decision C16-1140; the commission declined to rehear the case in June 2017. The $1.2M is about $0.6M in base rates and $0.5M through a separate rider for a new gas power plant. That plant has its own capital structure."),
  was=dict(src_type="press", src=_k17[0], url=_k17[1], outcome="Not stated", req_rev=None, appr_rev=None, filed=None,
   note="Decision C16-1140; new rates began in January 2017, and the company asked for a rehearing on Jan 9, 2017. A gas power plant recovered through a separate rider has its own capital structure, with 32.7% equity."),
  fsrc=dict(req_rev=_c454, appr_rev=_r54, filed=_c278, date=_c472, appr_roe=_c472, note=_r54, outcome=_c278, appr_eq=_k17, appr_rb=_k17, appr_ror=_k17)),
]
# Updates 35, Dec 25, 2026: Wisconsin Gas 2024 order, overall return filled (weighted average cost of capital, 2025; same source as the row).
UPD += [
 dict(key=("WI","Gas","5-UR-111 (Wisconsin Gas)","2024-12-19"),utility="Wisconsin Gas",was={"appr_ror":None},set={"appr_ror":7.39},fsrc={}),
]
# verify-22: 1 label cleared (PNM New Mexico 2018), 3 rows improved (PNM 2016, Rocky Mountain Power Wyoming 2021, Midwest Natural Gas Indiana 2017). Paste after verify-21.
# DOCKET CHANGES: "n/s (PNM 2016 case)" -> "16-00276-UT"; "n/s (PNM 2015 case)" -> "15-00261-UT". Neither is used as a key in extras.py or summaries.
# PNM 2018: the grant is now the commission's own figure, $57.9M before the 2017 federal tax cut; the company's $10.3M (after the tax cut) moves to the note.
_nm = ("New Mexico PRC, decision of its hearing examiners in Case 22-00270-UT, Dec 2023, pages 42, 43, 256 and 288", "https://www.prc.nm.gov/wp-content/uploads/2023/12/prs10051295doc.pdf")
_pn = ("PNM Resources quarterly report, 2020", "https://www.sec.gov/Archives/edgar/data/81023/000110842620000067/R20.htm")
_wy = ("Wyoming PSC order in Docket 20000-633-ER-23, Jan 2, 2024, paragraph 58", "https://pscdocs.utah.gov/electric/24docs/2403501/336977UAEExhbt1.2WYPSCOrdr12-6-2024.pdf")
_in = ("Indiana commission order in Cause 45888, Jan 10, 2024", "https://iurc.portal.in.gov/_entity/sharepointdocumentlocation/6f5bbcf3-ccaf-ee11-a569-001dd80655bd/bb9c6bba-fd52-45ad-8e64-a444aef13c39?file=ord_45888_011024.pdf")
UPD += [
 dict(key=("NM", "Electric", "n/s (PNM 2016 case)", "2018-01-10"), utility="Public Service Co. of New Mexico (PNM)",
  set=dict(docket="16-00276-UT", src_type="order", src=_nm[0], url=_nm[1], appr_rev=57.9, appr_eq=49.61,
   note="The $57.9M is before the 2017 federal tax cut; after it, the company puts the increase at $10.3M. The commission cut the settled $62.3M further. The company earns only a debt return on about $148M spent at the Four Corners coal plant."),
  was=dict(docket="n/s (PNM 2016 case)", src_type="press", src=_pn[0], url=_pn[1], appr_rev=10.3, appr_eq=None,
   note="The amount granted reflects the federal tax cut. The company earns only a debt return on about $148.1M spent at the Four Corners coal plant."),
  fsrc=dict(req_roe=_pn, filed=_pn)),
 dict(key=("NM", "Electric", "n/s (PNM 2015 case)", "2016-09-28"), utility="Public Service Co. of New Mexico (PNM)",
  set=dict(docket="15-00261-UT", appr_eq=49.61), was=dict(docket="n/s (PNM 2015 case)", appr_eq=None),
  fsrc=dict(docket=_nm, appr_eq=_nm, date=_nm)),
 dict(key=("WY", "Electric", "20000-578-ER-20", "2021-07-15"), utility="Rocky Mountain Power (Wyoming)",
  set=dict(appr_roe=9.5, note="The sources we could read do not clearly state the amount granted. The ROE is from the commission's order in the company's next case."),
  was=dict(appr_roe=None, note="The sources we could read do not clearly state the amount granted or the ROE."),
  fsrc=dict(appr_roe=_wy, note=_wy)),
 dict(key=("IN", "Gas", "Cause 44880", "2017-08-16"), utility="Midwest Natural Gas (Indiana)",
  set=dict(), was=dict(), fsrc=dict(date=_in, appr_roe=_in)),
]
# verify-23: from the quality check of 100 random commission-sourced rows. 0 labels cleared.
# RULE made consistent: an ROE agreed only for construction financing, surcharges or carrying costs is NOT shown as the allowed ROE (nor the return, equity or debt cost agreed with it); the note states it. Five rows still showed it.
# Leftover links: the two Case 9610 rows keep an old appr_ror source link; drop it if easy.
# DOCKET CHANGE: "n/s (CMP 2018 case)" -> "2018-00194" (not a key in extras.py or summaries). CMP stays a non-commission row.
# PUCT 54634 also has an ROE reason in data/summaries/summaries-01.py ("Agreed in the settlement only for certain uses..."): keep or drop it, but the allowed ROE is now blank. No docket changes.
# Indiana Michigan Power 2024: the linked Indiana consumer-office page is gone (404); the row now links the commission's order, which states the same figures.
_im = ("IURC order, Cause 45933, May 8, 2024", "https://www.in.gov/iurc/files/ord_45933_050824.pdf")
_me = ("Maine Office of the Public Advocate, annual report 2019-20", "https://lldc.mainelegislature.org/Open/Rpts/hd2767_m24m22_2019_20.pdf")
_av = ("Avangrid 10-K regulatory note, 2023", "https://sec.gov/Archives/edgar/data/1634997/000163499724000031/R15.htm")
_md = "The settlement states no ROE for base rates; it agreed %s only for construction financing, surcharges and certain carrying costs. Figures are the full base rate change in the order; the ask includes %s."
_mdo = "The settlement states the ROE only for construction financing and certain carrying costs. Figures are the full base rate change in the order; the ask includes %s."
UPD += [
 dict(key=("TX", "Electric", "PUCT 54634", "2024-04-11"), utility="Southwestern Public Service (Xcel)",
  set=dict(appr_roe=None, appr_eq=None, appr_ror=None, appr_cod=None,
   note="The first ask was $148.5M, raised to $157.5M in March 2023 (shown) and lowered to $135.6M that August. The settlement gives no breakdown. A 9.55% ROE was agreed only for construction financing and certain later filings, so it is not shown as the allowed ROE. Rates relate back to Jul 13, 2023."),
  was=dict(appr_roe=9.55, appr_eq=54.51, appr_ror=7.11, appr_cod=4.19,
   note="The first ask was $148.5M, raised to $157.5M in March 2023 (shown) and lowered to $135.6M that August. The settlement gives no breakdown; its ROE applies only to construction financing and a few other uses. Rates relate back to Jul 13, 2023.")),
 dict(key=("TX", "Electric", "PUCT 51802", "2022-05-12"), utility="Southwestern Public Service (Xcel)",
  set=dict(appr_roe=None, note="The first ask was $143.4M; the final one is shown. The settlement gives no breakdown. A 9.35% ROE was agreed only for construction financing, so it is not shown as the allowed ROE."),
  was=dict(appr_roe=9.35, note="The first ask was $143.4M; the final one is shown. The settlement gives no breakdown; the 9.35% ROE applies only to construction financing.")),
 dict(key=("MD", "Electric", "Case 9610", "2019-12-17"), utility="Baltimore Gas and Electric (electric)",
  set=dict(appr_roe=None, appr_ror=None, note=_md % ("9.7%", "$7.1M already collected through a separate charge")),
  was=dict(appr_roe=9.7, appr_ror=6.94, note=_mdo % "$7.1M already collected through a separate charge")),
 dict(key=("MD", "Gas", "Case 9610 (gas)", "2019-12-17"), utility="Baltimore Gas and Electric (gas)",
  set=dict(appr_roe=None, appr_ror=None, note=_md % ("9.75%", "$8.7M already collected through the pipe replacement charge")),
  was=dict(appr_roe=9.75, appr_ror=6.97, note=_mdo % "$8.7M already collected through the pipe replacement charge")),
 dict(key=("MD", "Electric", "Case 9455", "2018-02-09"), utility="Delmarva Power & Light (MD)",
  set=dict(appr_roe=None, note="The first ask was $27.0M. The settlement agreed a 9.5% ROE only for construction financing and carrying costs, so it is not shown as the allowed ROE."),
  was=dict(appr_roe=9.5, note="The settlement sets the 9.5% ROE only for construction financing and carrying costs. The first ask was $27.0M.")),
 dict(key=("IN", "Electric", "Cause 45933", "2024-05-08"), utility="Indiana Michigan Power",
  set=dict(src_type="order", src=_im[0], url=_im[1]),
  was=dict(src_type="release", src="Indiana OUCC case page", url="https://www.in.gov/oucc/featured-topics/indiana-michigan-power-i-and-m-rates/indiana-michigan-power-2023-rate-case/")),
 dict(key=("LA", "Gas", "U-36152", "2022-01-04"), utility="CenterPoint Energy Entex (Louisiana)",
  set=dict(note="Yearly review under the rate stabilization plan. The linked commission document states no ROE."),
  was=dict(note="Yearly review under the rate stabilization plan. The ROE range of 9.45% to 10.45% was set earlier and did not change.")),
 dict(key=("TN", "Gas", "24-00006", "2024-07-29"), utility="Atmos Energy (Tennessee)",
  set=dict(note="Yearly rate review. Includes $5.1M to make up a past shortfall. Commission vote May 20, 2024. The review uses the ROE set in an earlier case; the order does not repeat it."),
  was=dict(note="Yearly rate review. Includes $5.1M to make up a past shortfall. Commission vote May 20, 2024. The review uses the existing 9.80% ROE.")),
 dict(key=("ME", "Electric", "n/s (CMP 2018 case)", "2020-02-19"), utility="Central Maine Power",
  set=dict(docket="2018-00194", req_rev=49.5, appr_rev=17.4, filed="2018-10-15", src=_me[0], url=_me[1],
   note="The first ask was $22.9M, raised to $49.5M in July 2019 (shown). The commission also cut the allowed ROE, by at least $10M in all, as a penalty for billing system and customer service failures."),
  was=dict(docket="n/s (CMP 2018 case)", req_rev=None, appr_rev=17.0, filed=None, src=_av[0], url=_av[1], note=""),
  fsrc=dict(appr_roe=_av, appr_eq=_av, date=_av)),
 dict(key=("ME", "Electric", "2022-00152", "2023-06-06"), utility="Central Maine Power",
  set=dict(note="Both figures are totals over the plan: asked in three yearly steps, granted in four equal steps of about $16.75M from Jul 2023 to Jan 2025."),
  was=dict(note="Both figures are totals over the plan: asked in three yearly steps, granted in four equal steps of about $16.75M from Jul 2023 to Jan 2025. ROE not stated.")),
]
# Updates 36, Dec 25, 2026: Empire (Arkansas) 2023 showed total yearly revenue as if it were the increase; amounts removed, note says what the source gives.
UPD += [
 dict(key=("AR","Electric","22-085-U","2023-12-07"),utility="Empire District Electric (Liberty)",was={"req_rev":18.342,"appr_rev":16.328,"filed":None,"note":"Joint settlement approved (Order No. 8)."},set={"req_rev":None,"appr_rev":None,"filed":"2023-02-14","note":"Joint settlement approved (Order No. 8). The source gives total yearly revenue, not the increase: $18.3M asked and $16.3M approved, against $11.0M at the old rates."},fsrc={}),
]
# verify-24: 8 Michigan labels cleared from the commission's own orders and minutes (new source: adms.apps.lara.state.mi.us). Paste last.
# Corrected to the order's exact figures: Consumers 2020 $90.0M -> $90.22M, DTE Gas 2018 $9.0M -> $8.974M and rate base, Consumers 2018 $66.0M -> $65.76M, DTE Gas 2016 $122.3M -> $122.269M; equity shares, overall returns and rate bases added.
# Two rows improved only (Upper Peninsula Power 2016, Black Hills Arkansas 2024). No docket changes.
_O = "https://adms.apps.lara.state.mi.us/Mpsc/ViewCommissionOrderDocument/"
_M = "https://adms.apps.lara.state.mi.us/Mpsc/ViewMeetingMinutesDocument/"
_c20 = ("Michigan PSC order, Case U-20697, Dec 17, 2020", _O + "25707")
_g20 = ("Michigan PSC order and settlement, Case U-20642, Aug 20, 2020", _O + "25612")
_e20 = ("Michigan PSC order, Case U-20561, May 8, 2020", _O + "25519")
_s19 = ("Michigan PSC order, Case U-20479, Dec 6, 2019", _O + "25410")
_g18 = ("Michigan PSC order, Case U-18999, Sep 13, 2018", _O + "24839")
_c19 = ("Michigan PSC order, Case U-20134, Jan 9, 2019", _O + "24962")
_m18 = ("Michigan PSC meeting minutes, Jun 28, 2018", _M + "194")
_m16 = ("Michigan PSC meeting minutes, Dec 9, 2016", _M + "176")
_u16 = ("Michigan PSC meeting minutes, Sep 8, 2016", _M + "129")
_ar = ("Arkansas PSC quarterly report, Sep 30, 2024", "https://apsc.arkansas.gov/wp-content/uploads/QR_09-30-24.pdf")
_oc20 = ("Consumers Energy 2020 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000081115621000016/R11.htm")
_og20 = ("DTE Gas quarterly report, Sept 30, 2020 (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/936340/000093634020000264/dtegas-exhibit991x93020.htm")
_oe20 = ("MPSC news release, May 8, 2020, reprinted by Michigan Environmental News", "https://mi-environmental-news.blogspot.com/2020/05/mpsc-decision-on-dtes-rate-case.html")
_os19 = ("Michigan Attorney General release, Dec 13, 2019", "https://www.michigan.gov/ag/news/press-releases/2019/12/13/ag-nessel-instrumental-in-helping-cut-semco-energy-gas")
_oc18 = ("Consumers Energy 2018 annual report (10-K note)", "https://www.sec.gov/Archives/edgar/data/201533/000081115619000003/R11.htm")
_og18 = ("DTE summary of the MPSC order, Case U-18999 (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/936340/000093634018000213/u-18999gasratecaseirorders.htm")
_og16 = ("DTE summary of the MPSC order, Case U-17999 (8-K exhibit)", "https://www.sec.gov/Archives/edgar/data/936340/000093634016000444/ratecaseu17999finalsummary.htm")
def _r(svc, doc, date, util, new, old, set_, was, fsrc=None):
    return dict(key=("MI", svc, doc, date), utility=util, set=dict(src_type="order", src=new[0], url=new[1], **set_),
                was=dict(src_type="press", src=old[0], url=old[1], **was), fsrc=fsrc or {})
UPD += [
 _r("Electric", "U-20697", "2020-12-17", "Consumers Energy", _c20, _oc20,
    dict(appr_rev=90.22, appr_eq=51.11, appr_ror=5.67, req_ror=6.09, appr_cod=3.81, appr_rb=11660.441, eq_basis="overall return counts deferred taxes at zero cost"),
    dict(appr_rev=90.0), dict(note=_oc20, date=_c20, filed=_c20)),
 _r("Gas", "U-20642", "2020-08-20", "DTE Gas", _g20, _og20,
    dict(req_rev=203.8, appr_eq=52.0), dict(req_rev=204.0), dict(req_roe=_og20, note=_og20, date=_g20)),
 _r("Electric", "U-20561", "2020-05-08", "DTE Electric", _e20, _oe20,
    dict(filed="2019-07-08", appr_rb=17885.894, appr_cod=4.22, eq_basis="overall return counts deferred taxes at zero cost"), dict(filed="2019-07"),
    dict(bill=_oe20, req_roe=_e20, appr_roe=_e20, filed=_e20, date=_e20)),
 _r("Gas", "U-20479", "2019-12-06", "SEMCO Energy Gas", _s19, _os19,
    dict(req_rev=38.114307, appr_eq=54.0, filed="2019-05-31"), dict(req_rev=38.0), dict(req_roe=_os19, appr_rev=_s19, date=_s19)),
 _r("Electric", "U-20134", "2019-01-09", "Consumers Energy", _c19, _oc18,
    dict(note="A tax refund to customers ended at the same time, so by the commission's count customers paid about $99M more. The request was cut to $44M during the case."),
    dict(note="A $113M tax credit ended at the same time, so customers paid $89M more."), dict(req_roe=_oc18, date=_c19, filed=_c19)),
 _r("Gas", "U-18999", "2018-09-13", "DTE Gas", _g18, _og18,
    dict(req_rev=85.1, appr_rev=8.974, appr_rb=4236.432, rb_basis=None, appr_ror=5.56, req_ror=5.75, filed="2017-11-22"),
    dict(req_rev=85.0, appr_rev=9.0, appr_rb=4200.0, rb_basis="rounded by the company"), dict(note=_og18)),
 _r("Electric", "U-18322", "2018-03-29", "Consumers Energy", _m18, _oc18,
    dict(appr_rev=65.76, note="Raised to $72.269M on rehearing in June 2018. The request was cut to $148M during the case."),
    dict(appr_rev=66.0, note="Raised to $72M on rehearing in June 2018. The request was cut to $148M during the case."),
    dict(req_rev=_oc18, req_roe=_oc18, appr_roe=_c19, note=_oc18)),
 _r("Gas", "U-17999", "2016-12-09", "DTE Gas", _m16, _og16,
    dict(appr_rev=122.269), dict(appr_rev=122.3), dict(req_rev=_og16, req_roe=_og16, appr_roe=_g18, appr_eq=_og16, appr_rb=_og16, note=_og16)),
 dict(key=("MI", "Electric", "U-17895", "2016-09-08"), utility="Upper Peninsula Power", set={}, was={}, fsrc=dict(appr_rev=_u16, date=_u16)),
 dict(key=("AR", "Gas", "23-074-U", "2024-10-01"), utility="Black Hills Energy (Arkansas gas)",
  set=dict(note="The date is the commission's order, and new rates began the same day."), was=dict(note="Date is when new rates began."), fsrc=dict(appr_roe=_ar, date=_ar)),
]
# Updates 37, Dec 26, 2026: DTE Electric, DTE Gas and Consumers gas: rate base, overall return, debt cost, filing day and asked ROE/equity from the full Michigan PSC orders.
def _mo(c,d,i): return ("Michigan PSC order, Case No. %s, %s"%(c,d),"https://adms.apps.lara.state.mi.us/Mpsc/ViewCommissionOrderDocument/%d"%i)
def _mu(ut,sv,c,day,d,i,was=None,**s):
    w={k:None for k in s}; w.update(was or {}); f={k:_mo(c,d,i) for k in s if k!="rb_basis"}
    return dict(key=("MI",sv,c,day),utility=ut,was=w,set=s,fsrc=f)
UPD += [
 _mu("DTE Electric","Electric","U-20162","2019-05-02","May 2, 2019",25080,was={"appr_rb":17000.0,"rb_basis":"rounded by the company"},appr_rb=17058.834,rb_basis=None,req_ror=5.72,appr_ror=5.48,appr_cod=4.36),
 _mu("DTE Gas","Gas","U-20940","2021-12-09","Dec 9, 2021",26054,filed="2021-02-12",req_roe=10.25,req_eq=51.9,req_rb=5608.0,appr_rb=5537.08,appr_ror=5.41),
 _mu("DTE Electric","Electric","U-20836","2022-11-18","Nov 18, 2022",26377,filed="2022-01-21",req_roe=10.25,req_rb=21242.782,appr_rb=20406.679,req_ror=5.56,appr_ror=5.42,appr_cod=3.69),
 _mu("DTE Electric","Electric","U-21297","2023-12-01","Dec 1, 2023",26686,filed="2023-02-10",req_rb=22533.543,appr_rb=22150.952,appr_ror=5.56,appr_cod=4.06),
 _mu("DTE Gas","Gas","U-21291","2024-11-07","Nov 7, 2024",26990,filed="2024-01-08",req_roe=10.25,appr_rb=6888.851,appr_ror=5.80,appr_cod=4.44),
 _mu("DTE Electric","Electric","U-21534","2025-01-23","Jan 23, 2025",27042,appr_rb=21787.037,appr_ror=5.69,appr_cod=4.24),
 _mu("DTE Electric","Electric","U-21860","2026-02-19","Feb 19, 2026",27374,filed="2025-04-24",appr_rb=23047.49,appr_ror=5.64,appr_cod=4.27),
 _mu("Consumers Energy","Gas","U-18124","2017-07-31","Jul 31, 2017",24757,was={"filed":"2016-08"},filed="2016-08-01",req_eq=53.1,appr_eq=53.1,req_rb=4402.0,appr_rb=4304.494,req_ror=6.17,appr_ror=5.97,appr_cod=4.74),
]
# ---- new updates go above this line ----
