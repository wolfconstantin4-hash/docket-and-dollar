"""Plain label for rows not yet confirmed by the commission's own order (src_type "press").
Says what the figures rest on: "company filing", "news report", "consumer advocate" and so on.
Rules look at the source text first, then the link's domain. data/src_kinds.py can override one row
(key = docket as shown, or "STATE|date" if the docket is exactly "n/s")."""
import re
from urllib.parse import urlparse

RULES = [  # (pattern on source text, label); first match wins
    (r"reprint", "commission release, reprinted"),
    (r"settlement agreement", "settlement agreement"),
    (r"supreme court|court opinion|court of appeals", "court opinion"),
    (r"law firm", "law firm summary"),
    (r"testimony", "testimony in another case"),
    (r"city of .*ordinance|ordinance", "city ordinance"),
    (r"consumer counsel|public advocate|consumer counselor|citizens utility board|\bCUB\b|\bOCC\b fact|office of the ohio consumers|ohio consumers' counsel|\bCURB\b|ORS case summary|regulatory staff|attorney general", "consumer advocate"),
    (r"sierra club|energy efficiency project|AARP|manufacturers' association|energy transparency", "advocacy group"),
    (r"10-K|10-Q|8-K|annual report|news release|press release|release|announcement|statement|compliance filing|earnings|investor|presentation|company news|company|results|filing|notice|cooperative|application|rate case page|regulatory information|summary of the joint proposal|summary of the order|National Grid", "company filing"),
]
COMPANY_DOMAINS = ("sec.gov", "q4cdn.com", "edgar.tools", "globenewswire.com", "stocktitan.net", "lse.co.uk")
ADVOCATE_DOMAINS = ("citizensutilityboard.org", "occ.ohio.gov", "curb.kansas.gov", "ors.sc.gov", "archive.legmt.gov")
NEWS_HINTS = r"report|news|times|telegram|journal|gazette|tribune|radio|insider|leader|world|independent|mercury|wyofile|reflector|ledger|post|press reports"


def kind(src, url, override=None):
    if override:
        return override
    s = src or ""
    d = urlparse(url or "").netloc.lower().removeprefix("www.")
    if re.search(r"^(press reports|news report|report of|indepthnh)", s, re.I):
        return "news report"
    for pat, lab in RULES:
        if re.search(pat, s, re.I):
            return lab
    if any(d.endswith(x) for x in ADVOCATE_DOMAINS):
        return "consumer advocate"
    if any(d.endswith(x) for x in COMPANY_DOMAINS) or d.startswith(("ir.", "investors.")):
        return "company filing"
    return "news report"
