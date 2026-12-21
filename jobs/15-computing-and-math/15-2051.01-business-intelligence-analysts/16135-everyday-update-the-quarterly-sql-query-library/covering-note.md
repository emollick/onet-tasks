Both files are ready: `query_library.sql` and `library_catalog.xlsx`, with 2026-07-09 as the review date. The book goes from 17 queries to 19, and all of them run on TexRoute 8.

I ran every query on Curtis's sample with Q2 dates. The three tie-out queries match his table exactly. For the 15 queries we kept, I also rebuilt the old layout from the sample and ran the Q1 versions against it, and the numbers match. Nothing has been run on the full reporting copy, so try one or two there before the files go on the share.

**What changed**
- **Retired:**
  - REV-005, because it had no successful runs in 12 months. REV-002 shows the same surcharge total.
  - RTE-004, because it doubled up REV-007, which is run more (71 runs to 9).
- **Added:**
  - ACT-006, accounts down on last year (Brittany)
  - ACT-007, new accounts and early revenue (Omar)
  - RTE-005, net revenue per delivered stop (Kyle)
  - AR-002, past due invoices (Brittany)
- **Kyle's revenue per stop:** this is fixed. His draft counted each invoice once for every stop on the route. It now agrees with REV-007 and RTE-001.
- **Kyle's Decatur missed stops:** RTE-003 now takes a plant, so this isn't a separate query. He should pick DEC and set the minimum missed to 1.
- **Charles's queries:** ACT-002, RTE-002 and GAR-001 now belong to Omar.
- **ACT-004:** it had no runs in the log, but it stays because it is marked Annual.

**Tell people before Monday**
- **Plant codes:** plants are now PEO, DEC and QCY. Anyone who still enters 01, 02 or 03 will get an empty result, not an error.
- **REV-003 months:** these now read 2026-05 instead of 202605. Column names haven't changed, but spreadsheets that match on the old plant codes or months will need updating.

**My choices**
- Omar's 90 days is a setting, because the standards don't allow fixed thresholds.
- Brittany's year-on-year query takes credits off, as the standard says.

I haven't cleared the submissions inbox. Everything in it has been dealt with, so it can be emptied.
