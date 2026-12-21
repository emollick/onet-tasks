Roger,

The memo (three pages) and the workbook are ready. Page 2 of the memo has Shirley's order, and page 3 has Tariq's nightly schedule and the checks to make before you sign.

**We should use Corbel UITest for TicketHouse and Playwright for Grower Portal.**

- **Cost:** $8,216 this year, then $6,816 a year on a three-year term that runs to May 2029. Playwright is free. Both figures are inside Shirley's limits.
- **Why not Larkwell:** it's $2,628 a year cheaper, but it hides bugs. I counted a planted bug as caught only if the test failed where the bug is and was still reported red at the end. On that count Larkwell caught 14 of 24, not 21. Corbel and Playwright together caught 23.
- **By August 14:** 116 tests will be automated, 60 from the pilot and 56 new. I'm not writing more tests for the settlement grid, because it goes away in 2027.1.
- **By hand:** a full pass at the freeze will still take about 39 hours, and that's outside my 12 hours a week.

**Please sign by Wednesday, May 13, but only after two checks pass.** I'll run both the week of May 4:

1. **Corbel's bad Thursdays:** the log suggests Josiah locked the screen when he closed his remote window. Nobody has reproduced that yet.
2. **Windows 11 at 150% scaling:** it carries 25% of customers' tickets, and the pilot never tested it.

I'll also ask Albert whether the grid packs can go on a one-year term. If he says yes, we'd save about $2,520 and I'd send Shirley a revised order.

**What I assumed:**
- I can learn both tools as well as Josiah did. I allowed 25% more time per test than he took.
- Working out expected values takes half an hour per new TicketHouse test and 15 minutes per portal test. Nobody logged that time, so it's my least certain number. If it takes twice as long, about five priority 2 portal tests slip past the freeze.
- Friday night runs can go until 6:00 am Saturday. I'll confirm that with Arthur.

Tariq needs to build two of the new VMs by May 4 for the checks, so please get him his copy soon.

Fatima

Files are in /work/output:
- Test_tool_memo.docx
- Test_tool_numbers.xlsx
