Sharon,

The recommendation and the workbook are ready. The recommendation is three pages, addressed to Evelyn and Peter and dated July 16.

**Buy Fortification Option B with add-on B1: $50,560 before tax, on quotation FTP-Q-26-0718.** It needs no new SQL Server licenses. It is the cheapest choice that meets every target through October 2031.

| | One-time cost | Five-year cost | Result |
|---|---|---|---|
| A: keep server, new storage | $67,680 | $134,120 | Over the CPU limit from 2030 |
| **B + B1** | **$50,560** | **$90,000** | **Meets everything** |
| C: 24-core server | $77,432 | $136,592 | $2,432 over the $75,000 limit once its licenses are added |
| Deltapoint, faster storage tier | $23,280 | $420,240 | Meets everything, but costs more than four times as much |

- **B1 has to be on the order.** Option B as quoted drops below 20% free space around mid-2029 and is full before October 2031.
- **Deltapoint's base price ($339,240 over five years) misses two targets.** They are storage operations and backup time, so I also priced its faster storage tier.
- **Cause of the slowness:** storage accounts for 78% of database wait time. CPU is within its target today.
- **Peter's Enterprise question: no.** The license alone is $89,424, and it would not fix slow storage.
- **Dispatch and Billing:** the board refresh should go from 5.6 seconds to about 1. The evening billing run should go from 3 hours 35 minutes to about 55 minutes.

Before you forward it:
- **The response times are estimates.** They rest on supplier storage ratings, not our own measurements. The plan is to test on a copy of production before cutover.
- **October 4 is my proposed cutover date.** It falls just after quarter-end close, with fallbacks on October 11, 18 and 25. Please check it with Dispatch and Billing.
- **Standard Edition's limits (24 cores, 128 GB of cached data) are Microsoft's published figures.** They are not in the files you sent.
- **Software Assurance on our eight packs needs its own order.** It is $7,888 a year from November 1 and is not on this purchase order.

In the workbook, change growth on the Inputs sheet and prices on the Prices sheet. A line at the top of Summary warns you if B + B1 stops being the right answer.

Files are in output/:
- OCSQL01_replacement_recommendation.docx
- OCSQL01_replacement_workbook.xlsx
