Ms. Thomas,

The performance test report (PDF, 8 pages) and the results workbook (Excel) are attached. **MillPoint 8.4 does not meet Schedule C.** C-1, C-3 and C-4 were met. C-2, C-5 and C-6 were not.

**Not met**

| Requirement | Measured | Limit |
|---|---|---|
| C-2 Response time | View bill, 4.71 s | 4.00 s |
| C-5 150 percent load | View bill, 14.88 s | 6.00 s |
| | Online receipt, 13.06 s | 6.00 s |
| | Counter receipt, 12.74 s | 6.00 s |
| | Failed transactions, 1.92% | 1.00% |
| C-6 Servers | DOC1 processor, 73.3% average | 70% |

**For a taxpayer**
- **300 online at once:** every bill opened, but about 1 in 9 took longer than 4 seconds.
- **450 online at once:** bills typically took about 12 seconds, and about 1 in 12 requests was refused. All payments were accepted, but about 1 in 11 online receipts was then refused.

**Cause:** DOC1, the server that makes the PDF bills and receipts, runs short of processor capacity. The evidence does not settle whether the new two-page bill or the upgraded PDF software is responsible. The report says so.

**Minutes counted**
- **Measured hour:** June 16, 10:10 to 11:10 a.m.
- **150 percent load:** June 17, 10:25 to 10:40 a.m.

**Before Wednesday's meeting**
- **No correction date.** As of June 18, Fallowfield had not decided on or scheduled a correction. After one is made, C-9 requires all six requirements to be tested again.
- **The June 27 upgrade comes first.** Production stays on 8.2.6 until then, and you mail on July 1. Version 8.2.6 was not part of this test; last year's passing test was on an earlier build, 8.2.3.
- **Some failures were not MillPoint's fault.** In the measured hour, 15 came from a fault in our test's own check and 4 from a restart of the payment simulator. All 19 are counted, as C-7(e) requires.

**For your IT contractor:** section 9 gives the exact time bounds and method for checking our figures against the result files. The 2025 figures are copied from last year's report, because I did not have last year's result files.

The report is dated June 22 and names no reviewer, because I have no record of a review. Last year's report named one.

Ama Yang
Quality Assurance, Fallowfield Municipal Software

Files are in output/:
- MP84_Performance_Test_Report_2026.pdf
- MP84_Performance_Test_Results_2026.xlsx
