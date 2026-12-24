"""Per-row override of the source label on rows not yet confirmed by the commission's order
(src_type "press"). Key = docket as shown, or "STATE|date" if the docket is exactly "n/s".
Value = label without "Source: ", e.g. "company filing". scripts/src_kind.py sets the rest."""

KINDS = {}
