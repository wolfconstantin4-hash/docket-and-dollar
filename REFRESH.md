# Weekly refresh checklist

1. New decisions: check each commission's news releases and order lists for final rate case orders since the last run. Add a `d(...)` row per utility and service, from the order or the commission release. Use `src_type="press"` only when no commission document is available yet.
2. Verify: replace "verify" rows with the order once it is posted (ROE, equity ratio, docket number).
3. Calendar: move decided cases out of `data/pending.py`; add newly filed cases with the statutory deadline.
   - Schedules: for every pending case, re-check the commission's docket or schedule and update `events` (next hearings, testimony and brief deadlines, public comment, expected order; each with its source link), `sched_note` when nothing is published, and `sched_checked`. Never guess a date. Past dates drop off the page by themselves.
4. Commissioners: monthly, re-check rosters, chairs and term ends against commission pages; party only where published.
5. Bump `UPDATED`, run `python3 scripts/build.py`, commit and push to `main`.
6. Weekly email: draft the digest (new decisions, new filings, ROE of the week) for the owner's approval. Never send without a yes.
