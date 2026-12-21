Betty, the memo, the workbook and the v0.5 charts are done.

**Can we build from v0.4? No.** Scott and Frank can start Thursday from v0.5 instead.

**What v0.4 would do on its first night**
- **Database stops:** it runs out of log space between about 03:40 and 03:50. Dock scans and checkouts then fail at all three sites until 05:15 at the earliest, and nothing from that night is saved.
- **Pick tickets:** none at 04:00. Even with enough log space, the job would end at 05:14, after trucks start loading.

**Ashley: Thursday June 11, if it had run clean**

| | v0.4 as drawn | BR-0261 |
|---|---|---|
| Charges | $248,466.85 | $216,867.40 |
| Added to balances | $496,933.70 | $216,867.40 |
| Customers held by mistake | 22 | 0 |
| Holds taken off by mistake | 9 | 0 |

The totals and the by-customer detail are in the workbook.

**Bruce: 79 Friday pickups**
- 16 would have been refused by mistake, and 6 would have printed for customers who should be on hold.
- Those 22 are named on page 3 of the memo. All 79 are in the workbook.

**Scott**
- Every page changed, so none went in as is, and the box numbers start fresh.
- I added a page, NC-08, with the database changes, the cut-over order and the tests.

**Not proven yet**
- **Amounts:** I checked v0.5 against Thursday's data outside SQL Server, and it matched a separate calculation to the cent.
- **Speed:** this is untested. The step that locks the counter has to stay under 10 seconds, because screens time out at 30. Please don't set a go-live date until the tests on NC-08 pass.

**Two things I need from people**
1. Ashley, is it OK to save availability separately, after the money? I read "all or nothing" as covering returns, charges, balances and holds. Keeping availability in the same step is what breaks v0.4.
2. Nancy and Ashley, what does the old 23:30 job print? It failed on May 26 with "printer offline", and BR-0261 doesn't mention a printout.

My other judgment calls are in the memo. I dated the memo and charts June 17.

Files are in output/:
- NightlyClose_Review_Memo.docx
- NightlyClose_Review_Workbook.xlsx
- NightlyClose_Workflow_v0.5.pdf
