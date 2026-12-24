"""State utility commissions and commissioners.
Roster and party: Ballotpedia's chart of state executive officers (checked Dec 21, 2026), cross-checked with commission sites where noted.
Party is shown only where it is published: elected commissions run on party tickets; appointed commissioners are listed by Ballotpedia as nonpartisan,
so their party is 'Not published'. Term ends only where a commission page states them. Everything here should be re-checked monthly."""
ROSTER_SRC = ("Ballotpedia, chart of state executive officers", "https://ballotpedia.org/Chart_of_state_executive_officers")

# code: (state, commission, website, selection, seats)
GOV = "Appointed by governor"
C = {
 "AL": ("Alabama", "Alabama Public Service Commission", "https://psc.alabama.gov", "Elected statewide", 3),
 "AK": ("Alaska", "Regulatory Commission of Alaska", "https://rca.alaska.gov", GOV, 5),
 "AZ": ("Arizona", "Arizona Corporation Commission", "https://www.azcc.gov", "Elected statewide", 5),
 "AR": ("Arkansas", "Arkansas Public Service Commission", "https://www.apscservices.info", GOV, 3),
 "CA": ("California", "California Public Utilities Commission", "https://www.cpuc.ca.gov", GOV, 5),
 "CO": ("Colorado", "Colorado Public Utilities Commission", "https://puc.colorado.gov", GOV, 3),
 "CT": ("Connecticut", "Public Utilities Regulatory Authority", "https://portal.ct.gov/pura", GOV, 5),
 "DE": ("Delaware", "Delaware Public Service Commission", "https://depsc.delaware.gov", GOV, 5),
 "DC": ("District of Columbia", "Public Service Commission of the District of Columbia", "https://dcpsc.org", "Appointed by mayor", 3),
 "FL": ("Florida", "Florida Public Service Commission", "https://www.floridapsc.com", GOV + " (from nominating council)", 5),
 "GA": ("Georgia", "Georgia Public Service Commission", "https://psc.ga.gov", "Elected statewide (district residency)", 5),
 "HI": ("Hawaii", "Hawaii Public Utilities Commission", "https://puc.hawaii.gov", GOV, 3),
 "ID": ("Idaho", "Idaho Public Utilities Commission", "https://puc.idaho.gov", GOV, 3),
 "IL": ("Illinois", "Illinois Commerce Commission", "https://www.icc.illinois.gov", GOV, 5),
 "IN": ("Indiana", "Indiana Utility Regulatory Commission", "https://www.in.gov/iurc", GOV, 5),
 "IA": ("Iowa", "Iowa Utilities Commission", "https://iuc.iowa.gov", GOV, 3),
 "KS": ("Kansas", "Kansas Corporation Commission", "https://www.kcc.ks.gov", GOV, 3),
 "KY": ("Kentucky", "Kentucky Public Service Commission", "https://psc.ky.gov", GOV, 5),
 "LA": ("Louisiana", "Louisiana Public Service Commission", "https://lpsc.louisiana.gov", "Elected by district", 5),
 "ME": ("Maine", "Maine Public Utilities Commission", "https://www.maine.gov/mpuc", GOV, 3),
 "MD": ("Maryland", "Maryland Public Service Commission", "https://www.psc.state.md.us", GOV, 5),
 "MA": ("Massachusetts", "Department of Public Utilities", "https://www.mass.gov/orgs/department-of-public-utilities", GOV, 3),
 "MI": ("Michigan", "Michigan Public Service Commission", "https://www.michigan.gov/mpsc", GOV, 3),
 "MN": ("Minnesota", "Minnesota Public Utilities Commission", "https://mn.gov/puc", GOV, 5),
 "MS": ("Mississippi", "Mississippi Public Service Commission", "https://www.psc.ms.gov", "Elected by district", 3),
 "MO": ("Missouri", "Missouri Public Service Commission", "https://psc.mo.gov", GOV, 5),
 "MT": ("Montana", "Montana Public Service Commission", "https://psc.mt.gov", "Elected by district", 5),
 "NE": ("Nebraska", "Nebraska Public Service Commission", "https://psc.nebraska.gov", "Elected by district", 5),
 "NV": ("Nevada", "Public Utilities Commission of Nevada", "https://puc.nv.gov", GOV, 3),
 "NH": ("New Hampshire", "New Hampshire Public Utilities Commission", "https://www.puc.nh.gov", GOV, 3),
 "NJ": ("New Jersey", "New Jersey Board of Public Utilities", "https://www.nj.gov/bpu", GOV, 5),
 "NM": ("New Mexico", "New Mexico Public Regulation Commission", "https://www.prc.nm.gov", GOV + " (from nominating committee)", 3),
 "NY": ("New York", "New York Public Service Commission", "https://dps.ny.gov", GOV, 7),
 "NC": ("North Carolina", "North Carolina Utilities Commission", "https://www.ncuc.gov", "Appointed (governor, General Assembly and State Treasurer)", 5),
 "ND": ("North Dakota", "North Dakota Public Service Commission", "https://www.psc.nd.gov", "Elected statewide", 3),
 "OH": ("Ohio", "Public Utilities Commission of Ohio", "https://puco.ohio.gov", GOV + " (from nominating council)", 5),
 "OK": ("Oklahoma", "Oklahoma Corporation Commission", "https://oklahoma.gov/occ", "Elected statewide", 3),
 "OR": ("Oregon", "Oregon Public Utility Commission", "https://www.oregon.gov/puc", GOV, 3),
 "PA": ("Pennsylvania", "Pennsylvania Public Utility Commission", "https://www.puc.pa.gov", GOV, 5),
 "RI": ("Rhode Island", "Rhode Island Public Utilities Commission", "https://ripuc.ri.gov", GOV, 3),
 "SC": ("South Carolina", "Public Service Commission of South Carolina", "https://psc.sc.gov", "Elected by General Assembly", 7),
 "SD": ("South Dakota", "South Dakota Public Utilities Commission", "https://puc.sd.gov", "Elected statewide", 3),
 "TN": ("Tennessee", "Tennessee Public Utility Commission", "https://www.tn.gov/tpuc", "Appointed (governor and legislative leaders)", 7),
 "TX": ("Texas", "Public Utility Commission of Texas", "https://www.puc.texas.gov", GOV, 5),
 "UT": ("Utah", "Utah Public Service Commission", "https://psc.utah.gov", GOV, 3),
 "VT": ("Vermont", "Vermont Public Utility Commission", "https://puc.vermont.gov", GOV, 3),
 "VA": ("Virginia", "State Corporation Commission", "https://www.scc.virginia.gov", "Elected by General Assembly", 3),
 "WA": ("Washington", "Washington Utilities and Transportation Commission", "https://www.utc.wa.gov", GOV, 3),
 "WV": ("West Virginia", "Public Service Commission of West Virginia", "https://www.psc.state.wv.us", GOV, 3),
 "WI": ("Wisconsin", "Public Service Commission of Wisconsin", "https://psc.wi.gov", GOV, 3),
 "WY": ("Wyoming", "Wyoming Public Service Commission", "https://psc.wyo.gov", GOV, 3),
}

# Roster: list of names; "(R)"/"(D)" party suffix where published; "*" marks chair/president where confirmed on a commission page.
R = {
 "AL": ["Cynthia Almond (R)*", "Jeremy Oden (R)", "Chris Beeker III (R)"],
 "AZ": ["Nick Myers (R)*", "Kevin Thompson (R)", "Lea Márquez Peterson (R)", "Rachel Walden (R)", "Rene Lopez (R)"],
 "AR": ["Doyle Webb*", "Katie Anderson", "Justin Tate"],
 "CA": ["John Reynolds*", "Darcie L. Houck", "Karen Douglas", "Matthew Baker", "Christine Harada"],
 "CO": ["Eric Blank*", "Megan Gilman", "Tom Plant"],
 "CT": ["Thomas Wiehl*", "David Arconti Jr.", "Janice Beecher", "Holly Cheeseman", "Everett Smith"],
 "DE": ["Harold Gray*", "Regina A. Iorii", "Michael T. Richard", "Robert C. Wheatley", "Anthony J. DePrima"],
 "FL": ["Gary Clark", "Mike La Rosa", "Gabriella Passidomo Smith", "Bobby Payne", "Ana Ortega"],
 "GA": ["Jason Shaw (R)", "Alicia Johnson (D)", "Peter Hubbard (D)", "Lauren McDonald Jr. (R)", "Stan Wise"],
 "HI": ["Jon Itomura*", "Naomi Kuwaye", "Colin Yost"],
 "ID": ["Edward Lodge*", "John Hammond", "Dayn Hardie"],
 "IL": ["Doug Scott", "Michael Carrigan", "Ann McCabe", "Stacey Paradis", "Conrad Reddick"],
 "IN": ["Joby Jerrells*", "Joshua Bain", "Bob Deig", "Anthony Swinger", "David Ziegner"],
 "IA": ["Sarah Martz*", "Josh Byrnes", "Jon Dunwell"],
 "KS": ["Andrew French*", "Dwight Keen", "Annie Kuether"],
 "KY": ["Angie Hatton*", "Mary Pat Regan", "Andrew Wood", "Barry Mayfield", "Vacant"],
 "LA": ["Eric Skrmetta (R)", "Jean-Paul Coussan (R)", "Davante Lewis (D)", "Mike Francis (R)", "Foster Campbell (D)"],
 "ME": ["Philip Bartlett*", "Carrie Gilbert", "Patrick Scully"],
 "MD": ["Kumar Barve*", "Fred Hoover", "Bonnie Suchman", "Odogwu Obi Linton", "Chuck McLean"],
 "MA": ["Jeremy McDiarmid*", "Liz Anderson", "Staci Rubin"],
 "MI": ["Daniel C. Scripps*", "Katherine Peretick", "Shaquila Myers"],
 "MN": ["Katie Sieben*", "Hwikwon Ham", "Audrey Partridge", "Joseph K. Sullivan", "John Tuma"],
 "MS": ["De'Keither Stamps (D)", "Chris Brown (R)", "Nelson Carr (R)"],
 "MO": ["Kayla Hahn*", "Maida Coleman", "Glen Kolkmeyer", "John Mitchell"],
 "MT": ["Randy Pinocci (R)", "Kirk Bushman", "Jeffrey Welborn (R)", "Jennifer Fielder (R)", "Ann Bukacek (R)"],
 "NE": ["Dan Watermeier (R)", "Christian Mirch (R)", "Tim Schram (R)", "Eric Kamler (R)", "Kevin Stocker (R)"],
 "NV": ["Hayley Williamson*", "Randy Brown", "Tammy Cordova"],
 "NH": ["Christopher Ellms Jr.*", "Pradip Chattopadhyay", "Mark Dell'Orfano"],
 "NJ": ["Ben Hertz-Shargel*", "Christine Guhl-Sadovy", "Michael Bange", "Joseph Coviello", "Emma Rebhorn"],
 "NM": ["Patrick O'Connell", "Gabriel Aguilera", "Greg Nibert"],
 "NY": ["Rory M. Christian*", "James Alesi", "Uchenna Bright", "John B. Maggiore", "Denise Sheehan", "David Valesky", "Radina Valova"],
 "NC": ["William Brawley*", "Floyd McKissick", "Tommy Tucker", "John Gajda", "Buck Newton"],
 "ND": ["Randel Christmann (R)", "Sheri Haugen-Hoffart (R)", "Jill Kringstad (R)"],
 "OH": ["Jenifer A. French*", "Daniel R. Conway", "Dennis Deters", "Lawrence K. Friedeman", "John Williams"],
 "OK": ["Todd Hiett (R)", "Kim David (R)", "Brian Bingman (R)"],
 "OR": ["Letha Tawney*", "Les Perkins", "Karin Power"],
 "PA": ["Stephen M. DeFrank*", "Kimberly M. Barrow", "Kathryn L. Zerfuss", "John F. Coleman Jr.", "Ralph V. Yanora"],
 "RI": ["Ron Gerwatowski*", "Abigail Anthony", "Karen Bradbury"],
 "SC": ["Delton Powers Jr.*", "Florence Belser", "David Britt", "Stephen Caston", "Swain Whitfield", "Eugene Hennelly", "Justin Williams"],
 "SD": ["Kristie Fiegen (R)", "Gary Hanson (R)", "Chris Nelson (R)"],
 "TN": ["David Crowell", "Clay Good", "John Hie", "Patsy Hazlewood", "Herbert Hilliard", "David Jones*", "Robin Morrison"],
 "TX": ["Thomas Gleeson*", "Courtney Hjaltman", "Kathleen Jackson", "Morgan Johnson", "Patrick Rhode"],
 "UT": ["Jerry Fenn*", "David Clark", "John Harvey"],
 "VT": ["Ed McNamara*", "Riley Allen", "Margaret Cheney"],
 "VA": ["Jehmal Hudson*", "Kelsey Bagot", "Samuel Towell"],
 "WA": ["Brian Rybarik*", "Ann Rendahl", "Milt Doumit"],
 "WV": ["Charlotte Lane*", "Renee Larrick", "Bill Raney"],
 "WI": ["Summer Strand", "Kristy Nieto", "Marcus Hawkins"],
 "WY": ["Mike Robinson*", "Chris Petrie", "Chris Boswell"],
}
# Alaska from the commission's own page (term start, term end).
AK = [("John M. Espindola*", "2023-06-12", "listed as 2025-03-01, not yet confirmed"), ("Steve D. DeVries", "2024-11-06", "2027-03-01"),
      ("Mark A. Johnston", "2024-12-03", "2028-03-01"), ("John C. Springsteen", "2024-07-01", "2030-03-01"), ("Julie C. Vogler", "2026-03-11", "2032-03-01")]
AK_SRC = ("Regulatory Commission of Alaska, commissioners page", "https://rca.alaska.gov/RCAWeb/AboutRCA/Commissioners.aspx")
# Term ends from commission pages.
TERMS = {("CO", "Megan Gilman"): "Jan 2028", ("CO", "Tom Plant"): "Jan 2027",
 ("MI", "Daniel C. Scripps"): "Jul 2029", ("MI", "Katherine Peretick"): "Jul 2027", ("MI", "Shaquila Myers"): "Jul 2031",
 ("IA", "Sarah Martz"): "Apr 2027", ("IA", "Josh Byrnes"): "Apr 2031", ("IA", "Jon Dunwell"): "Apr 2029",
 ("KS", "Andrew French"): "Mar 2028", ("KS", "Dwight Keen"): "Mar 2030", ("KS", "Annie Kuether"): "Mar 2027",
 ("MN", "Hwikwon Ham"): "Jan 2028", ("MN", "Joseph K. Sullivan"): "Jan 2032", ("MN", "Katie Sieben"): "Jan 2029", ("MN", "Audrey Partridge"): "Jan 2031", ("MN", "John Tuma"): "Jan 2027 (seat posted as open)",
 ("PA", "Stephen M. DeFrank"): "Apr 2030", ("VT", "Margaret Cheney"): "Feb 2031", ("VT", "Riley Allen"): "Feb 2027", ("VT", "Ed McNamara"): "Feb 2029", ("WY", "Mike Robinson"): "Mar 2029", ("WY", "Chris Petrie"): "Mar 2031", ("WY", "Chris Boswell"): "Mar 2027", ("WV", "Bill Raney"): "Jun 2027", ("ME", "Philip Bartlett"): "Mar 2031", ("ME", "Patrick Scully"): "Mar 2027", ("ME", "Carrie Gilbert"): "Mar 2029", ("AR", "Doyle Webb"): "2029", ("AR", "Katie Anderson"): "2027", ("AR", "Justin Tate"): "2031", ("UT", "Jerry Fenn"): "Feb 2031", ("OR", "Letha Tawney"): "May 2028", ("OR", "Les Perkins"): "Feb 2028", ("OR", "Karin Power"): "May 2029", ("WA", "Ann Rendahl"): "Jan 2027", ("KY", "Angie Hatton"): "Jul 2029", ("KY", "Mary Pat Regan"): "Jul 2027", ("KY", "Andrew Wood"): "Jul 2028", ("KY", "Barry Mayfield"): "Jul 2028", ("MD", "Kumar Barve"): "Jun 2028", ("MD", "Fred Hoover"): "Jun 2029", ("MD", "Bonnie Suchman"): "Jun 2027", ("MD", "Chuck McLean"): "Jun 2030", ("OH", "Dennis Deters"): "Apr 2031", ("OH", "Jenifer A. French"): "Apr 2029", ("OH", "Daniel R. Conway"): "Apr 2027", ("OH", "John Williams"): "Apr 2028", ("NY", "Rory M. Christian"): "Feb 2027", ("FL", "Gary Clark"): "Jan 2027", ("FL", "Mike La Rosa"): "Jan 2029", ("FL", "Gabriella Passidomo Smith"): "Jan 2027", ("FL", "Bobby Payne"): "Jan 2030", ("FL", "Ana Ortega"): "Jan 2030", ("TX", "Thomas Gleeson"): "Sep 2029", ("WI", "Marcus Hawkins"): "Mar 2027", ("NC", "William Brawley"): "Jun 2029", ("NC", "Floyd McKissick"): "Jun 2029", ("PA", "John F. Coleman Jr."): "Apr 2027",
 ("IN", "Joby Jerrells"): "Jan 2028", ("IN", "Joshua Bain"): "Mar 2030", ("IN", "Bob Deig"): "Dec 2029", ("IN", "Anthony Swinger"): "Dec 2029"}

# Appointed commissioners: party only where an official source states it (governor's announcement, senate confirmation record,
# commission bio), and who appointed them with that official's party. Never infer a commissioner's party from the appointer's.
# (state, name as in R): dict(party=..., party_src=url, by="Gov. X", by_party="Republican", by_src=url)
PEOPLE = {
 # Michigan: governor's appointment releases state the seat's party ("to represent Democrats", "as an Independent").
 ("MI", "Daniel C. Scripps"): dict(party="Democrat", party_src="https://www.michigan.gov/whitmer/news/press-releases/2023/06/30/governor-whitmer-announces-cabinet_commission_and-staff-updates", by="Gov. Gretchen Whitmer", by_party="Democrat", by_src="https://www.michigan.gov/whitmer/news/press-releases/2023/06/30/governor-whitmer-announces-cabinet_commission_and-staff-updates"),
 ("MI", "Katherine Peretick"): dict(party="Independent", party_src="https://www.michigan.gov/whitmer/news/press-releases/2020/12/21/governor-whitmer-appoints-suzanna-shkreli-as-director-of-the-office-of-childrens-ombudsman-katherin", by="Gov. Gretchen Whitmer", by_party="Democrat", by_src="https://www.michigan.gov/mpsc/about/commissioners/katherine-peretick"),
 ("MI", "Shaquila Myers"): dict(party="Democrat", party_src="https://michigan.gov/whitmer/news/press-releases/2025/07/21/governor-whitmer-makes-appointments-to-boards-and-commissions", by="Gov. Gretchen Whitmer", by_party="Democrat", by_src="https://www.michigan.gov/mpsc/about/commissioners/shaquila-myers"),
 # Pennsylvania: PUC and governor releases name the nominating governor; none states party.
 ("PA", "Stephen M. DeFrank"): dict(by="Gov. Josh Shapiro (2025 term; first nominated by Gov. Tom Wolf, 2022)", by_party="Democrat", by_src="https://www.puc.pa.gov/press-release/2025/puc-chairman-stephen-m-defrank-confirmed-for-second-term-06-04-25"),
 ("PA", "Kimberly M. Barrow"): dict(by="Gov. Josh Shapiro", by_party="Democrat", by_src="https://www.pa.gov/governor/newsroom/press-releases/senate-confirms-governor-shapiro-s-appointee-to-serve-on-pennsyl"),
 ("PA", "Kathryn L. Zerfuss"): dict(by="Gov. Tom Wolf", by_party="Democrat", by_src="https://www.puc.pa.gov/press-release/2022/puc-welcomes-new-commissioners-and-thanks-senate-for-confirmation-votes"),
 ("PA", "John F. Coleman Jr."): dict(by="Gov. Tom Wolf (2022 term; earlier terms Govs. Rendell and Corbett)", by_party="Democrat", by_src="https://www.puc.pa.gov/press-release/2022/puc-welcomes-new-commissioners-and-thanks-senate-for-confirmation-votes"),
 ("PA", "Ralph V. Yanora"): dict(by="Gov. Josh Shapiro (2024 term)", by_party="Democrat", by_src="https://www.puc.pa.gov/press-release/2024/ralph-yanora-confirmed-for-second-term-as-puc-commissioner-09182024"),
 # Iowa: commission page names the governor; no party stated.
 ("IA", "Sarah Martz"): dict(by="Gov. Kim Reynolds", by_party="Republican", by_src="https://iuc.iowa.gov/about/commissioners"),
 ("IA", "Josh Byrnes"): dict(by="Gov. Kim Reynolds", by_party="Republican", by_src="https://iuc.iowa.gov/about/commissioners"),
 ("IA", "Jon Dunwell"): dict(by="Gov. Kim Reynolds", by_party="Republican", by_src="https://iuc.iowa.gov/about/commissioners"),
 # Minnesota: Secretary of State lists the governor as appointing authority; all current terms began under Gov. Walz.
 **{("MN", n): dict(by="Gov. Tim Walz", by_party="Democrat (DFL)", by_src="https://commissionsandappointments.sos.mn.gov/agency/Details/134")
    for n in ["Katie Sieben", "Hwikwon Ham", "Audrey Partridge", "Joseph K. Sullivan", "John Tuma"]},
 # Missouri: PSC annual report 2025 names the appointing governor.
 ("MO", "Kayla Hahn"): dict(by="Gov. Mike Parson", by_party="Republican", by_src="https://governor.mo.gov/press-releases/archive/governor-parson-appoints-kayla-hahn-missouri-public-service-commission"),
 ("MO", "Glen Kolkmeyer"): dict(by="Gov. Mike Parson", by_party="Republican", by_src="https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf"),
 ("MO", "John Mitchell"): dict(by="Gov. Mike Parson", by_party="Republican", by_src="https://psc.mo.gov/CMSInternetData/Annual%20Reports/PSC%20Annual%20Reports/2025%20PSC%20Annual%20Report.pdf"),
 # Indiana: IURC commissioner pages (roster per IURC page, Dec 2026).
 ("IN", "Joby Jerrells"): dict(by="Gov. Mike Braun", by_party="Republican", by_src="https://www.in.gov/iurc/about-us/commission-chairman-and-commissioners/commissioner-joby-jerrells"),
 ("IN", "Joshua Bain"): dict(by="Gov. Mike Braun", by_party="Republican", by_src="https://www.in.gov/iurc/about-us/commission-chairman-and-commissioners/commissioner-joshua-bain"),
 ("IN", "Bob Deig"): dict(by="Gov. Mike Braun", by_party="Republican", by_src="https://www.in.gov/iurc/about-us/commission-chairman-and-commissioners/commissioner-bob-deig"),
 ("IN", "Anthony Swinger"): dict(by="Gov. Mike Braun", by_party="Republican", by_src="https://www.in.gov/iurc/about-us/commission-chairman-and-commissioners/commissioner-anthony-swinger"),
 # North Carolina: commission page (roster Dec 2026; five members). Newton per WUNC report of the Treasurer's appointment, Dec 16, 2026.
 ("NC", "William Brawley"): dict(by="Speaker of the NC House (confirmed by General Assembly)", by_party="Republican", by_src="https://www.ncuc.gov/Overview/commissioners.html"),
 ("NC", "Floyd McKissick"): dict(role="Former Democratic state senator (Senior Deputy Democratic Leader)", role_src="https://www.ncuc.gov/Overview/commissioners.html", by="Gov. Josh Stein (2025; first nominated by Gov. Roy Cooper)", by_party="Democrat", by_src="https://www.ncuc.gov/Overview/commissioners.html"),
 ("NC", "John Gajda"): dict(by="Gov. Josh Stein", by_party="Democrat", by_src="https://www.ncuc.gov/Overview/commissioners.html"),
 ("NC", "Buck Newton"): dict(by="State Treasurer Brad Briner", by_party="Republican", by_src="https://www.wunc.org/environment/2026-12-16/briner-appoints-outgoing-n-c-senator-newton-to-state-utilities-commission"),
 # Wisconsin: PSC page names the governor; no party stated.
 **{("WI", n): dict(by="Gov. Tony Evers", by_party="Democrat", by_src="https://psc.wi.gov/Pages/AboutPSC/Commissioners.aspx") for n in ["Summer Strand", "Kristy Nieto", "Marcus Hawkins"]},
 # Colorado: governor's release gives party for Plant; PUC page for the others.
 ("CO", "Tom Plant"): dict(party="Unaffiliated", party_src="https://governorsoffice.colorado.gov/news/9426-governor-polis-announces-public-utilities-commission-appointment", by="Gov. Jared Polis", by_party="Democrat", by_src="https://puc.colorado.gov/commissioners"),
 ("CO", "Eric Blank"): dict(by="Gov. Jared Polis", by_party="Democrat", by_src="https://puc.colorado.gov/press-release/gov-polis-reappoints-colorado-public-utilities-commission-chair-eric-blank"),
 ("CO", "Megan Gilman"): dict(by="Gov. Jared Polis", by_party="Democrat", by_src="https://puc.colorado.gov/commissioners"),
 # Texas: governor appoints all PUCT commissioners; all current members serve under Gov. Abbott.
 ("TX", "Thomas Gleeson"): dict(by="Gov. Greg Abbott", by_party="Republican", by_src="https://gov.texas.gov/news/post/governor-abbott-appoints-and-names-gleeson-chair-of-public-utility-commission-of-texas"),
 ("MT", "Kirk Bushman"): dict(by="Gov. Greg Gianforte", by_party="Republican", by_src="https://www.psc.mt.gov/News/2026/PSC-Welcomes-Newly-Appointed-Commissioner-Bushman"),
 ("GA", "Stan Wise"): dict(by="Gov. Brian Kemp", by_party="Republican", by_src="https://gov.georgia.gov/node/23491"),
 ("TX", "Patrick Rhode"): dict(by="Gov. Greg Abbott", by_party="Republican", by_src="https://gov.texas.gov/news/post/governor-abbott-appoints-rhode-to-public-utility-commission-of-texas"),
 ("TX", "Courtney Hjaltman"): dict(by="Gov. Greg Abbott", by_party="Republican", by_src="https://gov.texas.gov/news/post/governor-abbott-appoints-hjaltman-to-public-utility-commission-of-texas"),
 ("TX", "Kathleen Jackson"): dict(by="Gov. Greg Abbott", by_party="Republican", by_src="https://www.puc.texas.gov/agency/about/commissioners/jackson"),
 # Florida: PSC commissioner history (appointing governor column).
 ("FL", "Gary Clark"): dict(by="Gov. Ron DeSantis (reappointed; first appointed by Gov. Rick Scott)", by_party="Republican", by_src="https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf"),
 **{("FL", n): dict(by="Gov. Ron DeSantis", by_party="Republican", by_src="https://floridapsc.com/pscfiles/website-files/PDF/Publications/About/Commissioner_History.pdf") for n in ["Mike La Rosa", "Gabriella Passidomo Smith", "Bobby Payne", "Ana Ortega"]},
 # Virginia: SCC judges are elected by the General Assembly.
 **{("VA", n): dict(by="Virginia General Assembly", by_src="https://scc.virginia.gov/comm/about.aspx") for n in ["Jehmal Hudson", "Kelsey Bagot", "Samuel Towell"]},
 # Illinois: governor's office release on Senate confirmation.
 ("IL", "Stacey Paradis"): dict(by="Gov. JB Pritzker", by_party="Democrat", by_src="https://ltgov.illinois.gov/news/press-release.29963.html"),
 ("IL", "Conrad Reddick"): dict(by="Gov. JB Pritzker", by_party="Democrat", by_src="https://ltgov.illinois.gov/news/press-release.29963.html"),
 # California: CPUC commissioners timeline (appointing governor and dates).
 **{("CA", n): dict(by="Gov. Gavin Newsom", by_party="Democrat", by_src="https://www.cpuc.ca.gov/-/media/cpuc-website/commissioners/commissioners-timeline_030626.pdf") for n in ["John Reynolds", "Darcie L. Houck", "Karen Douglas", "Matthew Baker", "Christine Harada"]},
 # New Jersey: governor's nomination release (Jun 2026).
 ("NJ", "Ben Hertz-Shargel"): dict(by="Gov. Mikie Sherrill", by_party="Democrat", by_src="https://www.nj.gov/governor/news/2026/20260605a.shtml"),
 # New York: DPS page; appointed Jun 2021 (Gov. Cuomo in office), designated chair by Gov. Hochul Sep 2021.
 ("NY", "Rory M. Christian"): dict(by="Gov. Andrew Cuomo (appointed Jun 2021); made chair by Gov. Kathy Hochul", by_party="Democrat", by_src="https://dps.ny.gov/about-us"),
 # Kentucky: PSC page (commission grows to five under 2026 Act 185; no more than three from one party).
 **{("KY", n): dict(by="Gov. Andy Beshear", by_party="Democrat", by_src="https://psc.ky.gov/Home/Commissioners") for n in ["Angie Hatton", "Mary Pat Regan", "Andrew Wood", "Barry Mayfield"]},
 # Maryland: PSC page.
 **{("MD", n): dict(by="Gov. Wes Moore", by_party="Democrat", by_src="https://psc.maryland.gov/about/commissioners/") for n in ["Kumar Barve", "Fred Hoover", "Bonnie Suchman", "Chuck McLean"]},
 ("MD", "Odogwu Obi Linton"): dict(by="Gov. Wes Moore (2025 reappointment; first appointed 2017)", by_party="Democrat", by_src="https://psc.maryland.gov/about/commissioners/"),
 # Ohio: governor's appointment bulletins.
 ("OH", "Dennis Deters"): dict(by="Gov. Mike DeWine", by_party="Republican", by_src="https://content.govdelivery.com/accounts/OHIOGOVERNOR/bulletins/406dd8d"),
 ("OH", "Jenifer A. French"): dict(by="Gov. Mike DeWine", by_party="Republican", by_src="https://content.govdelivery.com/accounts/OHOOD/bulletins/2c80d07"),
 # Oregon: PUC page.
 ("OR", "Letha Tawney"): dict(by="Gov. Tina Kotek (2024 term, made chair 2025; first appointed by Gov. Kate Brown)", by_party="Democrat", by_src="https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx"),
 ("OR", "Les Perkins"): dict(by="Gov. Tina Kotek", by_party="Democrat", by_src="https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx"),
 ("OR", "Karin Power"): dict(by="Gov. Tina Kotek", by_party="Democrat", by_src="https://www.oregon.gov/puc/about-us/Pages/Commissioners.aspx"),
 # Washington: UTC page and news.
 ("WA", "Brian Rybarik"): dict(by="Gov. Bob Ferguson", by_party="Democrat", by_src="https://utc.wa.gov/news/2025/gov-ferguson-appoints-brian-rybarik-utc-chair"),
 ("WA", "Ann Rendahl"): dict(by="Gov. Jay Inslee", by_party="Democrat", by_src="https://utc.wa.gov/about-us/commissioners"),
 ("WA", "Milt Doumit"): dict(by="Gov. Jay Inslee", by_party="Democrat", by_src="https://utc.wa.gov/news/2023/senate-confirms-doumit-utc-commissioner"),
 # Massachusetts: governor's office releases.
 ("MA", "Jeremy McDiarmid"): dict(by="Gov. Maura Healey", by_party="Democrat", by_src="https://mass.gov/news/healey-driscoll-administration-appoints-new-dpu-commissioners-focused-on-lowering-costs-and-increasing-energy-supply"),
 ("MA", "Liz Anderson"): dict(by="Gov. Maura Healey", by_party="Democrat", by_src="https://mass.gov/news/healey-driscoll-administration-appoints-new-dpu-commissioners-focused-on-lowering-costs-and-increasing-energy-supply"),
 ("MA", "Staci Rubin"): dict(by="Gov. Maura Healey", by_party="Democrat", by_src="https://www.mass.gov/news/healey-driscoll-administration-names-jamie-van-nostrand-staci-rubin-cecile-fraser-to-dpu"),
 # Connecticut: governor's nomination releases; PURA biographies page for roster.
 **{("CT", n): dict(by="Gov. Ned Lamont", by_party="Democrat", by_src="https://portal.ct.gov/governor/news/press-releases/2025/10-2025/governor-lamont-nominates-four-commissioners-to-pura") for n in ["Thomas Wiehl", "Janice Beecher", "Holly Cheeseman", "Everett Smith"]},
 ("CT", "David Arconti Jr."): dict(by="Gov. Ned Lamont", by_party="Democrat", by_src="https://portal.ct.gov/governor/news/press-releases/2024/07-2024/governor-lamont-nominates-david-arconti-to-serve-as-a-commissioner-of-pura"),
 # South Carolina: commissioners are elected by the General Assembly by district (PSC news, Mar 2026).
 **{("SC", n): dict(by="SC General Assembly", by_src="https://psc.sc.gov/node/976") for n in ["Delton Powers Jr.", "Stephen Caston", "Swain Whitfield", "Eugene Hennelly"]},
 # Arkansas: governor's release (Webb); APSC commissioner history for terms (Anderson's 2022 start fell under Gov. Hutchinson).
 ("AR", "Doyle Webb"): dict(by="Gov. Sarah Huckabee Sanders", by_party="Republican", by_src="https://governor.arkansas.gov/news_post/sanders-appoints-michael-mayton-to-the-workers-compensation-commission-doyle-webb-to-chair-the-arkansas-public-service-commission/"),
 ("AR", "Katie Anderson"): dict(by="Gov. Asa Hutchinson (term began 2022)", by_party="Republican", by_src="https://apsc.arkansas.gov/commission-info/commission-history/past-and-present-commissioners/"),
 # Utah: PSC page.
 ("UT", "Jerry Fenn"): dict(by="Gov. Spencer Cox", by_party="Republican", by_src="https://psc.utah.gov/commissioners"),
 ("UT", "John Harvey"): dict(by="Gov. Spencer Cox", by_party="Republican", by_src="https://psc.utah.gov/commissioners"),
 ("UT", "David Clark"): dict(by="Gov. Gary Herbert (2013, reappointed 2019; new term 2025)", by_party="Republican", by_src="https://psc.utah.gov/commissioners"),
 # New Mexico: first appointed commission (governor's release, Dec 2022).
 ("NM", "Patrick O'Connell"): dict(by="Gov. Michelle Lujan Grisham", by_party="Democrat", by_src="https://www.governor.nm.gov/newsroom/governor-appoints-three-to-public-regulation-commission-signs-executiv-100004202"),
 ("NM", "Gabriel Aguilera"): dict(by="Gov. Michelle Lujan Grisham", by_party="Democrat", by_src="https://www.governor.nm.gov/newsroom/governor-appoints-three-to-public-regulation-commission-signs-executiv-100004202"),
 # Maine, Idaho, Nevada: commission pages.
 **{("ME", n): dict(by="Gov. Janet Mills", by_party="Democrat", by_src="https://www.maine.gov/mpuc/about/commissioners") for n in ["Philip Bartlett", "Carrie Gilbert", "Patrick Scully"]},
 ("ID", "Edward Lodge"): dict(by="Gov. Brad Little", by_party="Republican", by_src="https://puc.idaho.gov/Fileroom/PublicFiles/Press/20250401Lodge Reappointment Release.pdf.pdf"),
 **{("ID", n): dict(by="Gov. Brad Little", by_party="Republican", by_src="https://puc.idaho.gov/Home/Commissioners") for n in ["John Hammond", "Dayn Hardie"]},
 ("NV", "Hayley Williamson"): dict(by="Gov. Joe Lombardo (2023 reappointment; first appointed by Gov. Steve Sisolak, D)", by_party="Republican", by_src="https://puc.nv.gov/layouts/Page_Style_1.aspx?id=309359"),
 ("NV", "Tammy Cordova"): dict(by="Gov. Joe Lombardo (2024 reappointment; first appointed by Gov. Steve Sisolak, D)", by_party="Republican", by_src="https://puc.nv.gov/layouts/Page_Style_1.aspx?id=309359"),
 ("NV", "Randy Brown"): dict(by="Gov. Joe Lombardo", by_party="Republican", by_src="https://puc.nv.gov/layouts/Page_Style_1.aspx?id=309359"),
 # Wyoming: PSC page. West Virginia: governor's release (Lane) and PSC report to the Legislature (appointment dates under Gov. Justice).
 **{("WY", n): dict(by="Gov. Mark Gordon", by_party="Republican", by_src="https://psc.wyo.gov/about-us/commissioners") for n in ["Mike Robinson", "Chris Petrie", "Chris Boswell"]},
 ("WV", "Charlotte Lane"): dict(by="Gov. Jim Justice", by_party="Republican", by_src="https://governor.wv.gov/News/press-releases/2019/Pages/Gov.-Justice-appoints-Charlotte-Lane-as-chairwoman-of-PSC.aspx"),
 ("WV", "Bill Raney"): dict(by="Gov. Jim Justice", by_party="Republican", by_src="https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2022_15453.pdf"),
 ("WV", "Renee Larrick"): dict(by="Gov. Jim Justice (Jul 2017, then a Democrat; he became a Republican in Aug 2017)", by_party="Democrat at the time", by_src="https://www.wvlegislature.gov/legisdocs/reports/agency/P09_CY_2022_15453.pdf"),
 # New Hampshire: NHPR report on Gov. Ayotte's chair nomination (Jan 2026); commission page out of date.
 ("NH", "Christopher Ellms Jr."): dict(by="Gov. Kelly Ayotte (with Executive Council)", by_party="Republican", by_src="https://www.nhpr.org/nh-news/2026-01-27/ayotte-public-utilities-commission-nh-energy-newhampshire-ellms-politics-puc"),
 # Rhode Island: PUC page.
 ("RI", "Ron Gerwatowski"): dict(by="Gov. Gina Raimondo", by_party="Democrat", by_src="https://ripuc.ri.gov/generalinfo/meetcommish.html"),
 ("RI", "Abigail Anthony"): dict(by="Gov. Gina Raimondo", by_party="Democrat", by_src="https://ripuc.ri.gov/generalinfo/meetcommish.html"),
 ("RI", "Karen Bradbury"): dict(by="Gov. Dan McKee", by_party="Democrat", by_src="https://ripuc.ri.gov/generalinfo/meetcommish.html"),
 # Delaware: Gov. Meyer's nominees (May 2026); commission page for roster.
 **{("DE", n): dict(by="Gov. Matt Meyer", by_party="Democrat", by_src="https://news.delaware.gov/2026/05/08/governor-meyer-announces-new-public-service-commission-nominees/") for n in ["Regina A. Iorii", "Michael T. Richard", "Robert C. Wheatley", "Anthony J. DePrima"]},
 # Hawaii: governor's release (chair, Jan 2026).
 ("HI", "Jon Itomura"): dict(by="Gov. Josh Green", by_party="Democrat", by_src="https://governor.hawaii.gov/?p=10343"),
 # Vermont: governor's boards page (Gov. Scott has made every appointment since 2017).
 **{("VT", n): dict(by="Gov. Phil Scott", by_party="Republican", by_src="https://governor.vermont.gov/boards_and_commissions/public_service") for n in ["Ed McNamara", "Riley Allen", "Margaret Cheney"]},
 # Tennessee: seven members named by the governor, lieutenant governor, House speaker, and one jointly (TPUC annual report).
 ("TN", "David Jones"): dict(by="Gov. Bill Lee", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "Herbert Hilliard"): dict(by="Gov. Bill Lee (2023; first appointed by Gov. Bill Haslam)", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "John Hie"): dict(by="Jointly by Gov. Lee, Lt. Gov. McNally and Speaker Sexton", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "Clay Good"): dict(by="Lt. Gov. Randy McNally", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "Robin Morrison"): dict(by="Lt. Gov. Randy McNally (2020; first appointed by Speaker Beth Harwell)", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "David Crowell"): dict(by="House Speaker Cameron Sexton", by_party="Republican", by_src="https://www.tn.gov/tpuc/main-tennessee-regulatory-authority-reports-and-publications/tpuc-current-annual-report--redirect-.html"),
 ("TN", "Patsy Hazlewood"): dict(by="House Speaker Cameron Sexton (2026)", by_party="Republican", by_src="https://www.tn.gov/tpuc/agency/tra-history-and-leadership/commissioner-patsy-hazlewood.html"),
 # Kansas: KCC pages; no more than two of three commissioners may share a party.
 ("KS", "Andrew French"): dict(by="Gov. Laura Kelly", by_party="Democrat", by_src="https://kcc.ks.gov/news-06-24-20"),
 ("KS", "Dwight Keen"): dict(by="Gov. Laura Kelly (2026 term; first appointed by Gov. Jeff Colyer, R, 2018)", by_party="Democrat", by_src="https://kcc.ks.gov/about-us/meet-the-commissioners"),
 ("KS", "Annie Kuether"): dict(role="Former Democratic state representative (ranking member, House utilities committee)", role_src="https://www.kcc.ks.gov/annie-kuether", by="Gov. Laura Kelly", by_party="Democrat", by_src="https://kcc.ks.gov/about-us/meet-the-commissioners"),
 # Data update 18 (Dec 23, 2026)
 ("NY", "Uchenna Bright"): dict(by="Gov. Kathy Hochul (Senate confirmed Jun 2024)", by_party="Democrat", by_src="https://www.governor.ny.gov/news/governor-hochul-announces-confirmation-administration-appointees-senate-1"),
 ("NY", "Denise Sheehan"): dict(by="Gov. Kathy Hochul (Senate confirmed Jun 2024)", by_party="Democrat", by_src="https://www.governor.ny.gov/news/governor-hochul-announces-confirmation-administration-appointees-senate-1"),
 ("NY", "Radina Valova"): dict(by="Gov. Kathy Hochul (Senate confirmed Jun 2024)", by_party="Democrat", by_src="https://www.governor.ny.gov/news/governor-hochul-announces-confirmation-administration-appointees-senate-1"),
 ("NJ", "Christine Guhl-Sadovy"): dict(by="Gov. Phil Murphy", by_party="Democrat", by_src="https://www.nj.gov/bpu/about/commissioners/cguhlsadovy.html"),
 ("NJ", "Michael Bange"): dict(by="Gov. Phil Murphy", by_party="Democrat", by_src="https://nj.gov/bpu/about/commissioners/bange.html"),
 ("NJ", "Joseph Coviello"): dict(by="Gov. Phil Murphy", by_party="Democrat", by_src="https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html"),
 ("NJ", "Emma Rebhorn"): dict(by="Gov. Phil Murphy", by_party="Democrat", by_src="https://www.nj.gov/bpu/newsroom/2026/approved/20260213.html"),
 ("HI", "Colin Yost"): dict(by="Gov. Josh Green (2023; renominated 2024)", by_party="Democrat", by_src="https://data.capitol.hawaii.gov/sessions/session2023/Bills/GM593_.PDF"),
 ("DE", "Harold Gray"): dict(by="Gov. Matt Meyer (reappointed May 2025; first appointed 2014)", by_party="Democrat", by_src="https://news.delaware.gov/?p=241385"),
 ("NC", "Buck Newton"): dict(by="State Treasurer Brad Briner", by_party="Republican", by_src="https://www.nctreasurer.gov/news/press-releases/2026/12/16/treasurer-briner-appoints-former-senator-buck-newton-nc-utilities-commission"),
}

# Past party roles from official legislative records (his choice, Dec 22, 2026): shown under Party, never as current party.
ROLES = {
 ("IA", "Josh Byrnes"): ("Former Republican state representative (2011-2017)", "https://www.legis.iowa.gov/legislators/legislator?ga=91&personID=9392"),
 ("IA", "Jon Dunwell"): ("Former Republican state representative", "https://www.legis.iowa.gov/legislators/house?ga=90"),
 ("MO", "Maida Coleman"): ("Former Democratic state senator (Minority Floor Leader)", "https://www.senate.mo.gov/Senators/PastSenators?id=5443"),
 ("MD", "Kumar Barve"): ("Former Democratic delegate (House Majority Leader 2003-15)", "https://msa.maryland.gov/msa/mdmanual/06hse/former/html/msa12183.html"),
 ("TN", "Patsy Hazlewood"): ("Former Republican state representative", "https://www.capitol.tn.gov/house/archives/112GA/members/H27.html"),
 ("NC", "Tommy Tucker"): ("Former Republican state senator", "https://webservices.ncleg.gov/ViewDocSiteFile/6158"),
}
for k, (r, u) in ROLES.items():
    PEOPLE.setdefault(k, {}).update(role=r, role_src=u)
