"""Commissioner terms from official sources only (commission bios, governor or senate releases, election records).
(state, name as in commissions.R): (start, end, source_url, note)
start/end: "YYYY-MM-DD", "YYYY-MM" or "" when the source gives none. Never estimate a date.
note: short extra text, e.g. "second term; Senate confirmed Oct 7, 2026". Re-check monthly."""
PA = "https://www.puc.pa.gov/about-the-puc/commissioners/"
T = {
 # Pennsylvania PUC: five-year terms ending April 1; bios give the end date and the confirmation date.
 ("PA", "Stephen M. DeFrank"): ("", "2030-04-01", PA + "stephen-m-defrank", "second term; Senate confirmed Jun 4, 2025"),
 ("PA", "Kimberly M. Barrow"): ("", "2028-04-01", PA + "kimberly-m-barrow", "Senate confirmed Aug 30, 2023"),
 ("PA", "Kathryn L. Zerfuss"): ("", "2031-04-01", PA + "kathryn-l-zerfuss", "second term; Senate confirmed Oct 7, 2026"),
 ("PA", "John F. Coleman Jr."): ("", "2027-04-01", PA + "john-f-coleman-jr/", "on the commission since 2010"),
 ("PA", "Ralph V. Yanora"): ("", "2029-04-01", PA + "ralph-v-yanora/", "second term; Senate confirmed Sep 18, 2024"),
 # Oregon PUC commissioners page.
 ("OR", "Letha Tawney"): ("2024-06-01", "2028-05-31", "https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx", "on the commission since June 2018"),
 ("OR", "Les Perkins"): ("2024-03-18", "2028-02-15", "https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx", ""),
 ("OR", "Karin Power"): ("2025-06-01", "2029-05-20", "https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx", ""),

 # California PUC: commission timeline gives appointment dates only (no end dates).
 ("CA", "John Reynolds"): ("2021-12-31", "", "https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf", "reappointed Dec 22, 2022; president from Mar 9, 2026"),
 ("CA", "Darcie L. Houck"): ("2021-02-09", "", "https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf", "appointment date; end not published"),
 ("CA", "Karen Douglas"): ("2022-12-22", "", "https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf", "appointment date; end not published"),
 ("CA", "Matthew Baker"): ("2024-02-16", "", "https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf", "appointment date; end not published"),
 ("CA", "Christine Harada"): ("2026-03-09", "", "https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf", "appointment date; end not published"),
 # Missouri PSC 2025 annual report: six-year staggered terms; end dates not printed.
 ("MO", "Kayla Hahn"): ("2024-01-02", "", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf", "new six-year term from Jan 2, 2024; first appointed Jun 1, 2023"),
 ("MO", "Maida Coleman"): ("2015-08", "", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf", "on the commission since August 2015"),
 ("MO", "Glen Kolkmeyer"): ("2021-04-01", "", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf", "Senate confirmed May 6, 2021"),
 ("MO", "John Mitchell"): ("2024-04-12", "", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf", "Senate confirmed Apr 25, 2024"),
 # New York PSC commissioners page.
 ("NY", "Rory M. Christian"): ("2021-06-10", "2027-02-01", "https://dps.ny.gov/dps-commissioners", "chair since Sep 30, 2021"),
 ("NY", "James Alesi"): ("2021-06-10", "2027-02-01", "https://dps.ny.gov/dps-commissioners", "reappointed; first appointed Jun 21, 2017"),
 ("NY", "David Valesky"): ("2021-06-10", "2027-02", "https://dps.ny.gov/dps-commissioners", ""),
 ("NY", "John B. Maggiore"): ("2021-06-10", "2027-02", "https://dps.ny.gov/dps-commissioners", ""),
 ("NY", "Uchenna Bright"): ("2024-02-16", "2030-02", "https://dps.ny.gov/dps-commissioners", ""),
 ("NY", "Denise Sheehan"): ("2024-02-16", "2030-02", "https://dps.ny.gov/dps-commissioners", ""),
 ("NY", "Radina Valova"): ("2024-05-24", "2030-02", "https://dps.ny.gov/dps-commissioners", ""),
 # Maryland PSC commissioners page.
 ("MD", "Kumar Barve"): ("2026-01", "2028-06-30", "https://psc.maryland.gov/about/commissioners/", "fills out a term ending Jun 30, 2028"),
 ("MD", "Fred Hoover"): ("2026-01", "2029-06-30", "https://psc.maryland.gov/about/commissioners/", "first appointed Jul 1, 2023"),
 ("MD", "Bonnie Suchman"): ("2023-06", "2027-06-30", "https://psc.maryland.gov/about/commissioners/", ""),
 ("MD", "Odogwu Obi Linton"): ("2025", "", "https://psc.maryland.gov/about/commissioners/", "appointed 2017, reappointed 2022 and 2025; end not published"),
 ("MD", "Chuck McLean"): ("2025-07-01", "", "https://psc.maryland.gov/about/commissioners/", "five-year term; end date not printed"),
 # Wisconsin: Senate executive appointment records (term end) and PSC history list (start).
 ("WI", "Summer Strand"): ("2023-03-06", "2029-03-01", "https://docs.legis.wisconsin.gov/document/session/2023/REG/EA-STRAND", ""),
 ("WI", "Kristy Nieto"): ("2024-02-05", "2031-03-01", "https://docs.legis.wisconsin.gov/document/session/2025/REG/EA-NIETOK", "reappointed for the term ending Mar 1, 2031"),
 ("WI", "Marcus Hawkins"): ("2024-04-08", "2027-03-01", "https://docs.legis.wisconsin.gov/document/session/2023/REG/EA-HAWKINS", ""),
 # Indiana IURC bio.
 ("IN", "David Ziegner"): ("1990-08-25", "2027-04-01", "https://www.in.gov/iurc/about-us/commission-chairman-and-commissioners/david-ziegner", "first appointed 1990 (Gov. Bayh)"),

 # Florida PSC commissioner history.
 ("FL", "Gary Clark"): ("2017-09-15", "2027-01-01", "https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf", ""),
 ("FL", "Mike La Rosa"): ("2021-01-02", "2029-01-01", "https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf", ""),
 ("FL", "Gabriella Passidomo Smith"): ("2021-05-10", "2027-01-01", "https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf", ""),
 ("FL", "Bobby Payne"): ("2026-01-02", "2030-01-01", "https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf", ""),
 ("FL", "Ana Ortega"): ("2026-01-02", "2030-01-01", "https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf", ""),
 # Ohio PUCO FY2026 annual report (end dates only).
 ("OH", "Jenifer A. French"): ("", "2029-04-10", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf", ""),
 ("OH", "Daniel R. Conway"): ("", "2027-04-10", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf", ""),
 ("OH", "Lawrence K. Friedeman"): ("", "2030-04-10", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf", ""),
 ("OH", "Dennis Deters"): ("", "2031-04-10", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf", ""),
 ("OH", "John Williams"): ("", "2028-04-10", "https://dam.assets.ohio.gov/image/upload/puco.ohio.gov/empliibrary/files/reports/PUCO_FY2026_Annual_Report.pdf", ""),
 # North Carolina Utilities Commission page.
 ("NC", "William Brawley"): ("", "2029-06-30", "https://ncuc.gov/Overview/commissioners.html", "chair until Jun 30, 2028"),
 ("NC", "Floyd McKissick"): ("2025-01-28", "2029-06-30", "https://ncuc.gov/Overview/commissioners.html", "reappointed; first term from Jul 1, 2019"),
 ("NC", "Tommy Tucker"): ("2023-12", "", "https://ncuc.gov/Overview/commissioners.html", "end not published"),
 ("NC", "John Gajda"): ("2026-02", "", "https://ncuc.gov/Overview/commissioners.html", "end not published"),
 # Texas: governor's appointment releases.
 ("TX", "Thomas Gleeson"): ("2024-01-19", "2029-09-01", "https://gov.texas.gov/news/post/governor-abbott-appoints-and-names-gleeson-chair-of-public-utility-commission-of-texas", ""),
 ("TX", "Courtney Hjaltman"): ("2024-06-24", "2025-09-01", "https://gov.texas.gov/news/post/governor-abbott-appoints-hjaltman-to-public-utility-commission-of-texas", ""),
 ("TX", "Kathleen Jackson"): ("2022-08-05", "2027-09-01", "https://gov.texas.gov/news/post/governor-abbott-appoints-jackson-to-public-utility-commission-of-texas", ""),
 ("TX", "Morgan Johnson"): ("2025-10-23", "2031-09-01", "https://gov.texas.gov/news/post/governor-abbott-appoints-johnson-to-public-utility-commission-of-texas", ""),
 ("TX", "Patrick Rhode"): ("2026-04-01", "2027-09-01", "https://gov.texas.gov/news/post/governor-abbott-appoints-rhode-to-public-utility-commission-of-texas", "appointed Mar 12, 2026"),
 # Arizona: elected to four-year terms (Ariz. Const. art. 15, sec. 1).
 ("AZ", "Lea Márquez Peterson"): ("2025-01-06", "2029-01", "https://azcc.gov/news/home/2025/01/07/three-acc-commissioners-sworn-into-office--elect-commissioner-thompson-as-new-chairman", "second elected term; four-year term"),
 ("AZ", "Rachel Walden"): ("2025-01-06", "2029-01", "https://azcc.gov/news/home/2025/01/07/three-acc-commissioners-sworn-into-office--elect-commissioner-thompson-as-new-chairman", "four-year elected term"),
 ("AZ", "Rene Lopez"): ("2025-01-06", "2029-01", "https://azcc.gov/news/home/2025/01/07/three-acc-commissioners-sworn-into-office--elect-commissioner-thompson-as-new-chairman", "four-year elected term"),
 ("AZ", "Nick Myers"): ("2023-01", "2027-01", "https://azcc.gov/nick-myers/biography", "elected 2022; four-year term"),
 ("AZ", "Kevin Thompson"): ("2023-01", "2027-01", "https://azcc.gov/kevin-thompson/biography", "elected 2022; four-year term"),
 # Virginia SCC releases.
 ("VA", "Samuel Towell"): ("2024-03-20", "2028-01-31", "https://scc.virginia.gov/newsreleases/release/Towell-Becomes-38th-SCC-Commissioner", "elected by the General Assembly to an unexpired term"),
 ("VA", "Kelsey Bagot"): ("2024-04-01", "2030-01-31", "https://scc.virginia.gov/newsreleases/release/Bagot-Becomes-39th-SCC-Commissioner", "elected by the General Assembly"),
 ("VA", "Jehmal Hudson"): ("2020-07", "", "https://www.governor.virginia.gov/newsroom/all-releases/2020/june/headline-857297-en.html", "first appointed on an interim basis in 2020; current term end not published"),
 # Washington: governor's boards and commissions profile.
 ("WA", "Milt Doumit"): ("2023-01-03", "2029-01-01", "https://governor.wa.gov/boards-commissions/board-commission-profiles/Utilities%20and%20Transportation%20Commission", ""),
 ("WA", "Brian Rybarik"): ("2025-03-03", "2031-01-01", "https://governor.wa.gov/boards-commissions/board-commission-profiles/Utilities%20and%20Transportation%20Commission", ""),
 ("WA", "Ann Rendahl"): ("2021-01-02", "2027-01-01", "https://governor.wa.gov/boards-commissions/board-commission-profiles/Utilities%20and%20Transportation%20Commission", ""),
 # South Carolina PSC releases (commissioners elected by the General Assembly).
 ("SC", "Florence Belser"): ("", "2026-06-30", "https://psc.sc.gov/news/2025-05/psc-welcomes-new-commissioner-congratulates-reelected-commissioners", "re-elected May 1, 2025"),
 ("SC", "David Britt"): ("2025", "2026-06-30", "https://psc.sc.gov/news/2025-05/psc-welcomes-new-commissioner-congratulates-reelected-commissioners", "elected May 1, 2025"),
 ("SC", "Justin Williams"): ("", "2026-06-30", "https://psc.sc.gov/news/2025-05/psc-welcomes-new-commissioner-congratulates-reelected-commissioners", "re-elected May 1, 2025"),
 ("SC", "Delton Powers Jr."): ("2026-03-05", "", "https://www.psc.sc.gov/sites/psc/files/Documents/PINs/PIN--2026%20PSC%20Elections.pdf", "re-elected Mar 4, 2026; end not published"),
 ("SC", "Stephen Caston"): ("2026-03-05", "", "https://www.psc.sc.gov/sites/psc/files/Documents/PINs/PIN--2026%20PSC%20Elections.pdf", "re-elected Mar 4, 2026; end not published"),
 ("SC", "Swain Whitfield"): ("2026-03-05", "", "https://www.psc.sc.gov/sites/psc/files/Documents/PINs/PIN--2026%20PSC%20Elections.pdf", "elected Mar 4, 2026; also served 2008-2020"),
 ("SC", "Eugene Hennelly"): ("2026-03", "", "https://www.psc.sc.gov/sites/psc/files/Documents/PINs/PIN--2026%20PSC%20Elections.pdf", "elected Mar 4, 2026; end not published"),
 # Oklahoma Corporation Commission terms table.
 ("OK", "Todd Hiett"): ("2021-01-11", "2027-01-11", "https://www.oklahoma.gov/occ/about/commissioners.html", ""),
 ("OK", "Kim David"): ("2023-01-09", "2029-01-09", "https://www.oklahoma.gov/occ/about/commissioners.html", ""),
 ("OK", "Brian Bingman"): ("2025-01-13", "2031-01-13", "https://www.oklahoma.gov/occ/about/commissioners.html", ""),
 # Alabama PSC 2025 annual report.
 ("AL", "Cynthia Almond"): ("2025-06", "", "https://psc.alabama.gov/wp-content/uploads/2026/01/2025-APSC-Annual-Report-FINAL-a.pdf", "president since June 2025; end not published"),
 ("AL", "Jeremy Oden"): ("2012-12", "", "https://psc.alabama.gov/wp-content/uploads/2026/01/2025-APSC-Annual-Report-FINAL-a.pdf", "elected 2014, 2018 and 2022; current term runs through 2026"),
 ("AL", "Chris Beeker III"): ("", "", "https://psc.alabama.gov/wp-content/uploads/2026/01/2025-APSC-Annual-Report-FINAL-a.pdf", "appointed to Place 2; dates not published"),
 # South Dakota PUC release, Jan 14, 2025 (six-year terms).
 ("SD", "Kristie Fiegen"): ("2025-01-13", "2031-01", "https://puc.sd.gov/News/2025/011425.aspx", "re-elected Nov 2024 to a six-year term"),
 ("SD", "Chris Nelson"): ("2023-01", "2029-01", "https://puc.sd.gov/News/2025/011425.aspx", "re-elected 2022 to a six-year term"),
 ("SD", "Gary Hanson"): ("2021-01", "2027-01", "https://puc.sd.gov/News/2025/011425.aspx", "fourth six-year term, elected 2020"),
 # North Dakota PSC biennial report 2023-25 and governor's release.
 ("ND", "Randel Christmann"): ("2025-01", "2031-01", "https://www.psc.nd.gov/webdocs/newsroom/biennialreport/PSC%20Biennial%20Report%2023-25_FINAL.pdf", "re-elected 2024 to a six-year term"),
 ("ND", "Sheri Haugen-Hoffart"): ("2022-02", "", "https://www.psc.nd.gov/webdocs/newsroom/biennialreport/PSC%20Biennial%20Report%2023-25_FINAL.pdf", "appointed Feb 2022, confirmed by voters Nov 2022 for the term then ending in 2026"),
 ("ND", "Jill Kringstad"): ("2025-01-06", "", "https://www.governor.nd.gov/news/armstrong-appoints-jill-kringstad-succeed-fedorchak-north-dakota-public-service-commission", "appointed to serve until the Nov 2026 election, which fills the seat through 2028"),
 # Montana: governor's interim appointment.
 ("MT", "Kirk Bushman"): ("2026-08-26", "2027-07-08", "https://www.psc.mt.gov/News/2026/PSC-Welcomes-Newly-Appointed-Commissioner-Bushman", "interim, District 2, while Commissioner Brad Molnar serves a one-year suspension"),
 # Montana PSC commissioners page (four-year elected terms).
 ("MT", "Jeffrey Welborn"): ("2025-01", "2029-01", "https://psc.mt.gov/about-us/Commissioners/", "elected Nov 2024"),
 ("MT", "Ann Bukacek"): ("2023-01", "2027-01", "https://psc.mt.gov/about-us/Commissioners/", "elected Nov 8, 2022"),
 ("MT", "Randy Pinocci"): ("", "", "https://psc.mt.gov/about-us/Commissioners/", "first elected 2018"),
 ("MT", "Jennifer Fielder"): ("", "", "https://psc.mt.gov/about-us/Commissioners/", "first elected Nov 2020"),
 # Colorado PUC.
 ("CO", "Eric Blank"): ("2025-01-12", "2029-01", "https://puc.colorado.gov/press-release/gov-polis-reappoints-colorado-public-utilities-commission-chair-eric-blank", "second four-year term; first appointed Dec 2020"),
 ("CO", "Megan Gilman"): ("2024", "2028-01", "https://puc.colorado.gov/commissioners", "reappointed 2024; first appointed Mar 6, 2020"),
 ("CO", "Tom Plant"): ("2023-01-13", "2027-01", "https://puc.colorado.gov/commissioners", ""),
 # Michigan PSC commissioner pages.
 ("MI", "Shaquila Myers"): ("2025-07-21", "2031-07-02", "https://www.michigan.gov/mpsc/about/commissioners/shaquila-myers", ""),
 ("MI", "Katherine Peretick"): ("2021-07-03", "2027-07-02", "https://www.michigan.gov/mpsc/about/commissioners/katherine-peretick", "first appointed Jan 4, 2021"),
 # Illinois: governor's and lieutenant governor's releases (five-year terms).
 ("IL", "Doug Scott"): ("2024-01", "", "https://gov.illinois.gov/news/press-release.30972.html", "reappointed to a five-year term Jan 2024; confirmed Feb 26, 2025"),
 ("IL", "Conrad Reddick"): ("2023-03-13", "", "https://ltgov.illinois.gov/news/press-release.29963.html", "five-year term; confirmed May 1, 2024"),
 ("IL", "Stacey Paradis"): ("2023-04-03", "", "https://ltgov.illinois.gov/news/press-release.29963.html", "five-year term; confirmed May 1, 2024"),
 # New Mexico PRC 2025 annual report.
 ("NM", "Patrick O'Connell"): ("2023-01-01", "2028-12-31", "https://www.prc.nm.gov/2025-nmprc-annual-report-final", "six-year term"),
 ("NM", "Gabriel Aguilera"): ("2023-01-01", "2026-12-31", "https://www.prc.nm.gov/2025-nmprc-annual-report-final", "four-year term from Jan 1, 2023"),
 ("NM", "Greg Nibert"): ("2025-01-01", "2030-12-31", "https://www.prc.nm.gov/2025-nmprc-annual-report-final", "six-year term from Jan 1, 2025"),
 # Massachusetts DPU commission page.
 ("MA", "Jeremy McDiarmid"): ("2025-09-29", "", "https://www.mass.gov/guides/the-dpu-commission", "chair since Oct 20, 2025; end not published"),
 ("MA", "Liz Anderson"): ("2025-10", "", "https://www.mass.gov/guides/the-dpu-commission", "end not published"),
 ("MA", "Staci Rubin"): ("2023-04", "", "https://www.mass.gov/guides/the-dpu-commission", "end not published"),
 # Connecticut PURA biographies and governor's release (four-year terms).
 ("CT", "David Arconti Jr."): ("2024-08", "", "https://portal.ct.gov/pura/about/commissioners/pura-biographies", "confirmed in the 2025 session; four-year term"),
 ("CT", "Thomas Wiehl"): ("2025-10", "", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025; four-year term"),
 ("CT", "Janice Beecher"): ("2025-10", "", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025; four-year term"),
 ("CT", "Holly Cheeseman"): ("2025-10", "", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025; four-year term"),
 ("CT", "Everett Smith"): ("2025-10", "", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025; four-year term"),
 # Nevada governor's release.
 ("NV", "Randy Brown"): ("2023-10-01", "", "https://gov.nv.gov/Newsroom/PRs/2023/2023-09-27_randyy-brown-puc", "end not published"),
 # Utah PSC commissioners page.
 ("UT", "Jerry Fenn"): ("2025-03-01", "2031-02-28", "https://psc.utah.gov/commissioners", "six-year term; first appointed Mar 25, 2024"),
 ("UT", "David Clark"): ("2025-03-01", "2027-02-28", "https://psc.utah.gov/commissioners", "additional two-year term; first appointed Jan 1, 2013"),
 ("UT", "John Harvey"): ("2023-05-11", "", "https://psc.utah.gov/commissioners", "end not published"),
 # Idaho PUC (six-year terms).
 ("ID", "Edward Lodge"): ("2023-02", "2029-02", "https://puc.idaho.gov/Fileroom/PublicFiles/Press/20250401Lodge%20Reappointment%20Release.pdf.pdf", "first six-year term"),
 ("ID", "John Hammond"): ("2022-01", "", "https://puc.idaho.gov/Home/Commissioners", "first term; end not published"),
 ("ID", "Dayn Hardie"): ("2025-01", "", "https://puc.idaho.gov/Home/Commissioners", "end not published"),
 # Nebraska PSC releases (six-year elected terms).
 ("NE", "Eric Kamler"): ("2023-01-05", "2029-01", "https://psc.nebraska.gov/for-consumers/psc-commissioners-kamler-stocker-sworn-during-capitol-ceremony", "six-year term, District 4"),
 ("NE", "Kevin Stocker"): ("2023-01-05", "2029-01", "https://psc.nebraska.gov/for-consumers/psc-commissioners-kamler-stocker-sworn-during-capitol-ceremony", "six-year term, District 5"),
 ("NE", "Tim Schram"): ("", "", "https://psc.nebraska.gov/node/2207", "District 3; first elected 2006, serving a fourth term"),
 # Mississippi PSC swearing-in release (four-year elected terms).
 ("MS", "De'Keither Stamps"): ("2024-01-04", "2028-01", "https://www.psc.ms.gov/sites/default/files/2024-01/PressRelease_COMMSTAMPSSwearInCeremony.pdf", "four-year elected term, Central District"),
 ("MS", "Chris Brown"): ("2024-01-04", "2028-01", "https://www.psc.ms.gov/sites/default/files/2024-01/PressRelease_COMMSTAMPSSwearInCeremony.pdf", "four-year elected term, Northern District"),
 ("MS", "Nelson Carr"): ("2024-01-04", "2028-01", "https://www.psc.ms.gov/sites/default/files/2024-01/PressRelease_COMMSTAMPSSwearInCeremony.pdf", "four-year elected term, Southern District"),
 # Rhode Island PUC page.
 ("RI", "Ron Gerwatowski"): ("2020-06", "", "https://ripuc.ri.gov/generalinfo/meetcommish.html", "end not published"),
 ("RI", "Abigail Anthony"): ("2017", "", "https://ripuc.ri.gov/generalinfo/meetcommish.html", "end not published"),
 ("RI", "Karen Bradbury"): ("2025-05", "", "https://ripuc.ri.gov/generalinfo/meetcommish.html", "end not published"),
 # Delaware and Hawaii: governors' releases.
 ("DE", "Harold Gray"): ("2025-05", "", "https://news.delaware.gov/2026/05/08/governor-meyer-announces-new-public-service-commission-nominees/", "reappointed May 2025; end not published"),
 ("HI", "Jon Itomura"): ("2026-01", "", "https://governor.hawaii.gov/?p=10343", "appointed chair Jan 14, 2026, succeeding Leo Asuncion; end not published"),
 # Louisiana PSC district pages.
 ("LA", "Eric Skrmetta"): ("2009-01-01", "2026-12-31", "https://lpsc.louisiana.gov/District1", ""),
 ("LA", "Jean-Paul Coussan"): ("2025-01", "2030-12-31", "https://lpsc.louisiana.gov/District2", "elected Nov 2024"),
 ("LA", "Davante Lewis"): ("2023-01-01", "2028-12-31", "https://lpsc.louisiana.gov/District3", ""),
 ("LA", "Mike Francis"): ("2017-01", "2028-12-31", "https://lpsc.louisiana.gov/District4", "first elected Nov 2016"),
 ("LA", "Foster Campbell"): ("2003-01-01", "2026-12-31", "https://lpsc.louisiana.gov/District5", ""),
 # New Jersey: BPU and governor's releases (six-year terms; ends not published).
 ("NJ", "Emma Rebhorn"): ("2026-01", "", "https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html", "confirmed by the Senate Jan 12, 2026; end not published"),
 ("NJ", "Joseph Coviello"): ("2026-01", "", "https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html", "confirmed by the Senate Jan 12, 2026; end not published"),
 ("NJ", "Ben Hertz-Shargel"): ("2026", "", "https://www.nj.gov/governor/news/2026/approved/20260605a.shtml", "nominated Jun 5, 2026 and named president on confirmation; end not published"),
 ("NJ", "Christine Guhl-Sadovy"): ("", "", "https://www.nj.gov/governor/news/2026/approved/20260605a.shtml", "president Sep 2023 to 2026, remains a commissioner"),
 # Georgia: governor's release, Aug 21, 2026.
 ("GA", "Stan Wise"): ("2026-09", "2026-12-31", "https://gov.georgia.gov/node/23491", "appointed to District 5 for the rest of Tricia Pridemore's term after she resigned effective Sep 4, 2026"),
 # New Hampshire: Secretary of State register of officials.
 ("NH", "Pradip Chattopadhyay"): ("2021-12-08", "2027-07-01", "https://sos.nh.gov/media/qqpgq4di/working-redbook.pdf", ""),
 # Georgia PSC commissioner pages ("Commissioner since" / "Serves through").
 ("GA", "Jason Shaw"): ("2019-01-03", "2028-12-31", "https://psc.ga.gov/about-the-psc/commissioners/jason-shaw/", ""),
 ("GA", "Peter Hubbard"): ("2026-01-01", "2026-12-31", "https://psc.ga.gov/about-the-psc/commissioners/peter-hubbard/", ""),
 ("GA", "Alicia Johnson"): ("2026-01-01", "2030-12-31", "https://psc.ga.gov/about-the-psc/commissioners/alicia-johnson/", ""),
 ("GA", "Lauren McDonald Jr."): ("2009-01-01", "2028-12-31", "https://psc.ga.gov/about-the-psc/commissioners/lauren-mcdonald/", "also served 1998-2002"),
 # Tennessee: TPUC bios and releases; six-year staggered terms (TPUC history page), so ends are estimates.
 ("TN", "David Crowell"): ("2022-08", "2028", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership/commissioner-david-crowell.html", "", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "Patsy Hazlewood"): ("2026", "2032", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership/commissioner-patsy-hazlewood.html", "", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "Robin Morrison"): ("2026", "2032", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership/tra-director-robin-morrison.html", "reappointed 2026 by Lt. Gov. Randy McNally; first appointed 2013", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "Herbert Hilliard"): ("2023", "2029", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership/tra-director-hilliard-bio-page.html", "reappointed 2023; first appointed 2012", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "Clay Good"): ("2021-09", "2027", "https://tn.gov/tpuc/news/2021/9/22/tpuc-names-new-commissioner.html", "", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "David Jones"): ("2024-09", "2030", "https://tn.gov/governor/news/2024/9/13/gov--lee-announces-appointments-to-key-boards---commissions.html", "subject to legislative confirmation; first appointed 2013", "https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html"),
 ("TN", "John Hie"): ("2018-05", "", "https://tn.gov/tpuc/news/2018/5/8/jones-reappointed-and-hie-named-to-the-commission.html", "joint appointment; current term end not published"),
 # Estimated ends: official start plus the term length an official source states (shown with "est.").
 ("IL", "Doug Scott"): ("2024-01", "2029", "https://gov.illinois.gov/news/press-release.30972.html", "reappointed to a five-year term Jan 2024; confirmed Feb 26, 2025", "https://gov.illinois.gov/news/press-release.30972.html"),
 ("IL", "Conrad Reddick"): ("2023-03-13", "2028", "https://ltgov.illinois.gov/news/press-release.29963.html", "five-year term; confirmed May 1, 2024", "https://ltgov.illinois.gov/news/press-release.29963.html"),
 ("IL", "Stacey Paradis"): ("2023-04-03", "2028", "https://ltgov.illinois.gov/news/press-release.29963.html", "five-year term; confirmed May 1, 2024", "https://ltgov.illinois.gov/news/press-release.29963.html"),
 ("CT", "David Arconti Jr."): ("2024-08", "2028", "https://portal.ct.gov/pura/about/commissioners/pura-biographies", "confirmed in the 2025 session", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura"),
 ("CT", "Thomas Wiehl"): ("2025-10", "2029", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura"),
 ("CT", "Janice Beecher"): ("2025-10", "2029", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura"),
 ("CT", "Holly Cheeseman"): ("2025-10", "2029", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura"),
 ("CT", "Everett Smith"): ("2025-10", "2029", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura", "nominated Oct 2025", "https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura"),
 ("NJ", "Emma Rebhorn"): ("2026-01", "2032", "https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html", "confirmed by the Senate Jan 12, 2026", "https://www.nj.gov/bpu/about/commissioners"),
 ("NJ", "Joseph Coviello"): ("2026-01", "2032", "https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html", "confirmed by the Senate Jan 12, 2026", "https://www.nj.gov/bpu/about/commissioners"),
 ("NJ", "Ben Hertz-Shargel"): ("2026", "2032", "https://www.nj.gov/governor/news/2026/approved/20260605a.shtml", "nominated Jun 5, 2026 and named president on confirmation", "https://www.nj.gov/bpu/about/commissioners"),
 ("ID", "John Hammond"): ("2022-01", "2028", "https://puc.idaho.gov/Home/Commissioners", "first term", "https://puc.idaho.gov/Fileroom/PublicFiles/Press/20250401Lodge%20Reappointment%20Release.pdf.pdf"),
 ("ID", "Dayn Hardie"): ("2025-01", "2031", "https://puc.idaho.gov/Home/Commissioners", "", "https://puc.idaho.gov/Fileroom/PublicFiles/Press/20250401Lodge%20Reappointment%20Release.pdf.pdf"),
 # Nebraska: six-year elected terms (PSC releases).
 ("NE", "Tim Schram"): ("2025-01", "2031", "https://psc.nebraska.gov/node/2207", "District 3; first elected 2006, now in a fourth six-year term (third began Jan 2019)", "https://psc.nebraska.gov/for-consumers/psc-commissioners-sworn"),
 ("NE", "Dan Watermeier"): ("2019-01-10", "", "https://psc.nebraska.gov/for-consumers/psc-commissioners-sworn", "District 1; first sworn in Jan 10, 2019; current term end not published"),
 # West Virginia PSC report to the Legislature.
 ("WV", "Charlotte Lane"): ("2019-07-01", "", "https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2022_15453.pdf", "appointed commissioner and chairman Jul 1, 2019; current term end not published"),
 ("WV", "Renee Larrick"): ("2017-07", "", "https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2022_15453.pdf", "first full term ended Jun 30, 2023; current term end not published"),
 # Nevada PUCN biennial report.
 ("NV", "Hayley Williamson"): ("2019", "", "https://puc.nv.gov/uploadedFiles/pucnvgov/Content/About/2023BiennialReport.pdf", "chair since Jan 1, 2020; end not published"),
 # New Hampshire: seat terms from the Secretary of State register (six-year terms ending July 1).
 ("NH", "Mark Dell'Orfano"): ("2024-11", "2029-07-01", "https://sos.nh.gov/media/qqpgq4di/working-redbook.pdf", "nominated Oct 2024 to the seat whose previous term ended Jul 1, 2023", "https://gc.nh.gov/rsa/html/XXXIV/363/363-mrg.htm"),
 ("NH", "Christopher Ellms Jr."): ("2026-03", "2031-07-01", "https://sos.nh.gov/media/qqpgq4di/working-redbook.pdf", "confirmed as chair Mar 2026, in the chair's seat whose previous term ended Jul 1, 2025", "https://gc.nh.gov/rsa/html/XXXIV/363/363-mrg.htm"),
 # Montana: four-year staggered elected terms (PSC 2024 annual report); current term inferred from first election.
 ("MT", "Randy Pinocci"): ("2023-01", "2027-01", "https://psc.mt.gov/about-us/Commissioners/", "District 1; first elected Nov 2018, so the current four-year term began Jan 2023", "https://psc.mt.gov/FilesForTheLegislature/2025/2024-PSC-Annual-Report.pdf"),
 ("MT", "Jennifer Fielder"): ("2025-01", "2029-01", "https://psc.mt.gov/about-us/Commissioners/", "District 4; first elected Nov 2020, so the current four-year term began Jan 2025", "https://psc.mt.gov/FilesForTheLegislature/2025/2024-PSC-Annual-Report.pdf"),
 # Hawaii Senate committee reports on the nominations.
 ("HI", "Naomi Kuwaye"): ("2022", "2028-06-30", "https://data.capitol.hawaii.gov/sessions/session2022/CommReports/GM754_SSCR4060_.HTM", "nominated 2022"),
 ("HI", "Colin Yost"): ("2023", "2030-06-30", "https://data.capitol.hawaii.gov/sessions/session2024/CommReports/GM705_SSCR3928_.HTM", "reappointed 2024; first nominated 2023"),
 # Nebraska PSC bio.
 ("NE", "Christian Mirch"): ("2023-01", "2027-01", "https://psc.nebraska.gov/administration/christian-mirch", "appointed by Gov. Jim Pillen to serve the remaining four years of a six-year term, District 2", "https://psc.nebraska.gov/administration/christian-mirch"),
 ("IL", "Ann McCabe"): ("2021-12-29", "2027-01-18", "https://ilga.gov/legislation/103/AM/10300AM1020314.htm", "Senate appointment message"),
 ("NJ", "Michael Bange"): ("2023-12", "2029", "https://nj.gov/bpu/about/commissioners/bange.html", "confirmed by the Senate Dec 2023", "https://www.nj.gov/bpu/about/commissioners"),
 ("IL", "Michael Carrigan"): ("2025-01", "2030-01", "https://my.ilga.gov/ftp/legislation/104/BillStatus/HTML/10400AM1040056.html", "reappointment confirmed by the Senate May 30, 2025; previous term Jan 31, 2020 to Jan 20, 2025", "https://ilga.gov/legislation/102/AM/PDF/10200AM1010461.pdf"),
 ("AL", "Chris Beeker III"): ("2024-09-23", "2027-01", "https://governor.alabama.gov/newsroom/2024/09/governor-kay-ivey-appoints-chris-beeker-iii-to-alabama-public-service-commission-place-2/", "appointed to finish his father's unexpired Place 2 term", "https://psc.alabama.gov/wp-content/uploads/2026/01/2025-APSC-Annual-Report-FINAL-a.pdf"),
 ("AL", "Cynthia Almond"): ("2025-06", "", "https://governor.alabama.gov/newsroom/2026/06/governor-ivey-announces-public-service-commission-appointments/", "president since June 2025; under House Bill 475 four more governor-appointed commissioners join on Jan 18, 2027"),
 ("NJ", "Christine Guhl-Sadovy"): ("2023-05", "2029", "https://www.nj.gov/bpu/about/commissioners/cguhlsadovy.html", "board president Sep 2023 to Jun 2026", "https://www.nj.gov/bpu/about/commissioners"),
 ("MO", "Kayla Hahn"): ("2024-01-02", "2030-01", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf", "new six-year term from Jan 2, 2024; first appointed Jun 1, 2023", "https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf"),
 # Data update 18 (Dec 23, 2026): official sources only.
 ("DE", "Regina A. Iorii"): ("2026-05", "", "https://news.delaware.gov/?p=241385", "confirmed by the Senate May 19, 2026; end not published"),
 ("DE", "Michael T. Richard"): ("2026-05", "", "https://news.delaware.gov/?p=241385", "confirmed by the Senate May 19, 2026; end not published"),
 ("DE", "Robert C. Wheatley"): ("2026-05", "", "https://news.delaware.gov/?p=241385", "confirmed by the Senate May 19, 2026; end not published"),
 ("DE", "Anthony J. DePrima"): ("2026-05", "", "https://news.delaware.gov/?p=241385", "confirmed by the Senate May 19, 2026; end not published"),
 ("DE", "Harold Gray"): ("2025-05", "", "https://news.delaware.gov/?p=241385", "on the commission since 2014; reappointed May 2025 and named chair; end not published"),
 ("NV", "Tammy Cordova"): ("2024", "", "https://puc.nv.gov/layouts/Page_Style_1.aspx?id=309359", "reappointed 2024; first appointed 2020; end not published"),
 ("NC", "Buck Newton"): ("2026-12-17", "2031-06-30", "https://www.nctreasurer.gov/news/press-releases/2026/12/16/treasurer-briner-appoints-former-senator-buck-newton-nc-utilities-commission", "fills the rest of Donald van der Vaart's term"),
 ("AL", "Cynthia Almond"): ("2025-06", "", "https://governor.alabama.gov/newsroom/2026/06/governor-ivey-announces-public-service-commission-appointments/", "president since June 2025; under House Bill 475 four governor-appointed commissioners (Ron Burgess, Fred Johnson, Demarcus Joiner, Quinton T. Ross Jr.) join on Jan 18, 2027"),
}
