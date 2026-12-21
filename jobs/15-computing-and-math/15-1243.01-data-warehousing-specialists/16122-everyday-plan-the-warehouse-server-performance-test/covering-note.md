Joyce,

The test plan (Word, six pages) and the test workbook (Excel) are ready for Friday. Sean's first page stands alone and has his signature line. I filled the workbook with made-up results to check its pass, fail, retest and go/no-go answers. None of the SQL or test commands have been run, because I had no server to run them on.

**How it works:** Peter runs the same work on DWSQL02, as today's server, and on DWSQL03, using the Monday, May 25 data. There are three tests: 30 items one at a time, the Monday load, and a busy Monday hour. The limits come from the Reporting Service Expectations. Where today's server misses a limit, the new one must be no slower. Every item passes or fails on its own, so a slow truck load plan can't hide in an average.

**Picking the items:** They came from what ran in March, plus every Tier 1 report and everything already over its limit. Together they are 77% of report time. The old weekly sell-through report was near the top, but it retired March 13, so I used its replacement.

**Frank and Peter:** Both levels get all three tests. If both pass, we stay at 130 unless 160 saves at least 10% and nothing is clearly slower.

**Please settle before Sean signs:**
1. **Does the load have to make 5:30 no matter what?** Last May it finished around 6:00 to 6:10 on all four Mondays. As written, the new server passes if it is no slower than today, so Mondays could still be late. Making 5:30 firm is one setting in the workbook.
2. **Are the owners all right with two items that are over but not on the accepted list?** Daily Store Sell-Through averages 11.4 seconds against 10, and one Shrink Dashboard tile averages 5.8 against 5. I held both to "no slower than today."
3. **Can Frank save the May 25 backup and load files by May 26?** They are deleted after 14 days, which is before the June 13 retest.

**My judgment calls:**
- The allowance for normal variation is 5% on reports and 2% on the load.
- The compatibility rule's 10% cutoffs are mine.
- The Monday mix is an estimate, because the exports don't show which reports run in which hour. Its size comes from last May: about 3 requests running on average, 20 at the peak. The plan has a check against this May's Mondays before the test.

Files are in output/:
- DW_Performance_Test_Plan.docx
- DW_Performance_Test_Workbook.xlsx
