**From:** Rosemary Perry, Palarm Creek Utility Billing, Little Rock
**To:** Opal Luna
**Date:** Tuesday, February 17, 2026, 2:26 PM
**Subject:** RegiLink to TapLedger for Cypert Bayou

Opal,

Cypert Bayou is on radio meters now and I am not having anybody key readings off a screen again. I need RegiLink feeding TapLedger by itself. The February bills are the first ones through it. Keoni's extracts and the vendor documents are in the folder.

Send me four things:

1. **bridge.sql.** Everything we install on PCB-SQL01 to make it run: it picks up the RegiLink data every night, keeps the hourly readings, and builds the monthly TapLedger reading batch. Keoni runs it on the test copy Thursday morning, then on live. He should not have to edit it beyond the database name.

2. **CBWA_2026-02_batch.csv.** The February batch for every active Cypert Bayou service, as your method would send it. Use the sender columns from the interface guide, with a heading row. We load this one by hand if Thursday goes badly, so it has to be right by itself.

3. **CBWA_2026-02_exceptions.xlsx.** One row for each service that needed anything other than the plain reading: what you found, how you know, what you put in the batch, and what happens next and who does it.

4. **A memo to me, Word, four pages at most.** Batch header totals first. Then how the thing works, when it runs, where the hourly readings go, and what you decided and why. Make the last page something I can forward to Dana Thompson as it is. Her email is in the folder.

Ground rules. No new licenses this year. We stay inside the TapLedger support terms. The other three associations follow by December, which makes 11,400 radios in all, and they get the same hourly deal as Dana. I do not want to rebuild this in the fall.

I post Friday and bills mail Monday. I need your package by end of day Wednesday.

Rosemary
