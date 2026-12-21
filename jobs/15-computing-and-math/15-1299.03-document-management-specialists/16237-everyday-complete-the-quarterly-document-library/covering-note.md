Anthony,

The Q3 review record and the load file are ready. **One check-out will roll back the whole load if it is still open on Friday.**

**FUL-SOP-0203, Monthly UST Walkthrough, checked out to E122489.** Section 6.2 says leave it alone, because the account keeps Author. But the account's direct grant moves to the group (line M0167), and Fairlead rejects the REVOKE while the document is out.
- **What to do:** Ask E122489 to check it in under DCR-26-0248 before 6 p.m. Friday. It can go back out after the load.
- **If that can't happen:** Delete the last row of the load file, SEQ 92. The rest runs, but the direct grant stays and line M0167 no longer matches the register.

It has its own highlighted band on the Check-outs sheet.

**Results**

| | Count |
|---|---|
| Lines reviewed | 432 |
| Keep | 362 |
| Reduce | 26 |
| Remove | 38 |
| Set expiry | 3 |
| Move | 3 |
| Load rows | 92 |
| Check-outs to clear | 23 of 43 (7 check in, 8 hold copy, 8 undo) |

I ran the load file against the export using the rejection rules in the format sheet. With the 23 cleared and FUL-SOP-0203 in, no row is rejected. The register, sign-off pages and load file agree line for line, and each sign-off page prints on one sheet.

**Before you send the pages and run the load**
- **Fuel is one approver short.** After the load, James Jordan is the only one. He asked to add E138916, which is marked as not loaded. He needs to send a DC-FRM-018, and that job may hold Approve.
- **Pharmacy:** Leilani Ross answered Keep for E134036, who left on September 11. Both of that account's lines are removed, and her page says why.
- **Three open DCRs lose their author:** DCR-26-0151, DCR-26-0255 and DCR-26-0198. Section 6.3 covers reassignment only for check-ins, so I added a line on the owner's page to name a new author.
- **New check-outs since Monday:** Pull a fresh check-out report just before the load. A new one by any account losing Author or Control would also roll the file back.

I counted people only for Control, so the publishing service is left out. Each library has five.

Files are in output/:
- ACR-2026Q3_Review.xlsx
- ACR-2026Q3_Load.csv
