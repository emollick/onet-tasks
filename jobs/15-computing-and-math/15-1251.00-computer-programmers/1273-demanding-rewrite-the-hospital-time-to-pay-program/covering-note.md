Tamika,

The TMPAY40 replacement is written and tested on PP2523, and all five files are ready. Where the program, the chart and PR-114 disagree, I followed PR-114. Adaeze needs to confirm one decision before the first live run.

**Result on PP2523**

| | Gross |
|---|---|
| TMPAY40 register | $340,280.96 |
| Three shifts with no out punch, held for Timekeeping | −$2,389.95 |
| Corrected pay rules | +$1,405.02 |
| New pay file | $339,296.03 |

- **Who moves:** leaving the held shifts aside, 89 people go up, 42 go down and 10 do not change.
- **Reconciliation:** it closes to the penny for every employee number. I rebuilt TMPAY40's arithmetic from the listing, and it matched every figure on all 144 register lines.

**What needs attention first**

1. **Open-shift incentive (CSI), by October 23.** HR's 2025 e-mail says to leave the $175 out of overtime. I counted it, because PR-114 uses the federal regular rate and federal rules count bonuses promised in advance. I also counted the preceptor stipend. Together they add $786.58 in PP2523. Adaeze should confirm this, with counsel if she has doubts.
2. **Past underpayment.** TMPAY40 figured overtime on the base rate alone, so other periods will be short too. Save the old extracts and registers before the mainframe goes; back pay can't be figured without them.
3. **Chart Rev C is not safe to build from.** Among other errors, it counts some 8/80 overtime hours twice, which would overpay $3,733.20 in this one period. The review lists the boxes to redraw.
4. **The PP2523 pay file is not final.** Timekeeping owes out times for 406338, 432069 and 443968. Employee 458075 has 40 hours and no employee record, and neither program paid them.
5. **Punch extract timing.** The file is stamped 5:12 a.m. on November 9, yet 17 shifts show a 7:00 a.m. out time that day. Jin should check this before November 8.

Clocks change on November 1, inside the first live period. The new program pays the extra hour; TMPAY40 did not.

The review is three pages. The owners and dates in it are my proposals, so change any that don't fit. My other judgment calls are at the end of it. The federal wage points are my reading, not legal advice.

Files are in output/:
- tmpay.py
- PP2523_PAY.csv
- PP2523_EXC.csv
- PP2523_recon.xlsx
- review.docx
