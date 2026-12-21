Carlos,

The detention proc and the July workbook for Tammy are ready. July comes to 467 lines, and $30,913.75 of it bills.

| Status | Reason | Lines | Calculated | Billed |
|---|---|---|---|---|
| BILL | OK | 393 | $30,913.75 | $30,913.75 |
| HOLD | BAD_TIMES | 10 | $0.00 | $0.00 |
| HOLD | NO_NOTICE | 31 | $1,823.75 | $0.00 |
| WAIVE | LATE | 18 | $1,267.50 | $0.00 |
| WAIVE | LAYOVER | 15 | $6,075.00 | $0.00 |
| **Total** | | **467** | **$40,080.00** | **$30,913.75** |

For George, the $1,267.50 LATE line is what late trucks cost us in July. I added a second tab with these totals.

**Testing:** I had no SQL Server here, so the proc itself has not been compiled or run on 2019. Please create it and run it in dev first.
- I ran its queries, with the syntax converted, in PostgreSQL against your July csvs. A separate calculation matched on all 467 lines.
- Tammy's five examples come out right.
- Reruns gave the same lines, and lines with an invoice number didn't change or come back.
- The run-log failure handling is copied from Jin's proc and is untested.

**Before you turn it on**
1. **Don't load July into prod until you know how the hand-billed lines will be handled.** They would go in with no invoice number, so the export could bill them again if it picks up every open BILL line. I'm assuming it does. The same goes for HOLD lines her group bills by hand: without an invoice number on the line, a rerun can turn it to BILL if the stop's times or notice get corrected.
2. **Add the job step:** `EXEC etl.usp_load_fact_detention_charge;`. With no dates it runs the prior month, so a September run covers August.

**For Tammy to check:** four stops ran about 15 to 18 hours with no layover keyed. If a layover was missed, they should be waived. The first three currently bill $1,640 in total.

| Load | Customer | Now |
|---|---|---|
| 2615345 | Town Creek Furniture | BILL $520 |
| 2616704 | Golden Prairie Further Processing | BILL $600 |
| 2616948 | Corinth Motor & Gear | BILL $520 |
| 2617474 | Brookhollow Casegoods | HOLD, $360 calculated |

**Choices I made**
- BAD_TIMES lines show whichever clock time we do have, to help her group work them. Minutes stay blank.
- I added one check Jin's proc doesn't have: the run fails with a logged error if no standard tariff row covers a stop date. Otherwise those stops would drop out silently.
- Don't run it for dates before July 1. The new rules don't apply there, and nothing in the proc blocks it.
- I left the name blank on the revision line in the header for you to fill in.

Files are in output/:
- usp_load_fact_detention_charge.sql
- detention_july_2026.xlsx
