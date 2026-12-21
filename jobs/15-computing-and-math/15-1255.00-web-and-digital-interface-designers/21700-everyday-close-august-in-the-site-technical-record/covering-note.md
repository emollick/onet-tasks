Harold,

August is closed. I've updated the workbook and made the one-page PDF of the Support matrix tab for the test bench. The 2026-07 and 2026-06 tabs, Limits, Read me, Change log and the earlier Trend rows are unchanged.

**Status against the limits**
- **Over:** peak hourly CPU (95.1%), peak 5-minute load (8.75) and PHP workers (all 40 busy). All three were on 25 August.
- **Watch:** hours at or above 70% CPU (19), peak memory (80.1%), 5xx errors (0.124%), origin transfer (151.7 GB), cache hit ratio by bytes (75.4%) and slow queries (406).

**Which event did what**
- **Crawler:** it caused 13 of the 19 high-CPU hours and added little transfer. It ended with the rate limit on the 17th.
- **Fall catalog page:** PNG files account for 68.8 GB of the 103.0 GB rise in origin transfer since July. Only 29.6% of PNG came from cache, against 93.0% in July, and the cause is not known.
- **Fall orders:** 1,642 of the month's 1,781 errors came between 09:00 and 12:00 on the 25th. The figures don't separate the opening, the mailing and the ads, and what held the workers is not known.

**Before you meet Rimrock**
- At the pace of 28 to 31 August, 30 days would come to about 215 GB of origin transfer, over the 200 GB allowance. That is my projection.
- With PNG cached at July's rate, August would have been about 89 GB. I would fix the plates before buying more allowance.
- April had 112,846 sessions and never went above 78.4% CPU. The August figures alone do not show that the server is too small.

**For Juan, Revision 8**
- The iPhone 12 replaces the iPhone 8 as the oldest phone tested.
- Android Webview moves up to Tier A. Samsung Internet drops to B and Opera on Windows to C.
- Firefox on Windows stays in A, in its first month under the line.
- The reference screen for 390 to 429 px is now 393 x 852.

**Checks against the exports**
- The two CDN files agree on requests, total and cached bytes.
- Both Analytics files come to 78,366 sessions, and purchases to 2,581.
- The slow log has 437 entries, the same as the database counter. Less 31 backups, that is 406.
- The server metrics cover 741 of 744 hours; the missing three are the patching on the 12th.

**My choices, please check**
- The tab is dated as closed on 4 September.
- I added Instagram to the Android Webview test, because the ads run there too.
- The matrix now notes changes in oldest version, which Revision 7 did not.
- July called August the first fair reading of the revised cart. Too much else changed in August to judge it, so I suggest October.

Files are in /work/output:
- site_technical_record_2026.xlsx
- support_matrix_revision_8.pdf
