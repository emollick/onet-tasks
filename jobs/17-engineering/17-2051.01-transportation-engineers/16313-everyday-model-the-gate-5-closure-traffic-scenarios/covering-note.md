Anna,

The gate model (Excel) and the two-page memo (Word) are done. None of measures 2 to 5 passes alone, so I added scenario 6: **open Gate 7 and run the Program Office early start.** It takes five extra Security Forces people per morning, and it is the only combination within Gabriel's six that passes all three tests.

| Scenario | Extra people | Gate 1 queue, ft per lane (limit 1,275) | Gate 9 queue, ft per lane (limit 1,250) | Passes |
|---|---|---|---|---|
| 0. Today | 0 | 222 | 0 | Yes |
| 1. Closed, nothing done | 0 | 3,062 | 3,484 | No |
| 2. Tandem at Gate 1 | 4 | 430 | 3,484 | No |
| 3. Tandem at Gate 9 | 3 | 3,062 | 377 | No |
| 4. Gate 7 open | 5 | 1,863 | 1,741 | No |
| 5. Early start, 40% sign-up | 0 | 1,484 | 1,465 | No |
| **6. Gate 7 + early start** | **5** | **690** | **382** | **Yes** |

**Your two questions on scenario 6**
- **5% more traffic:** it holds, narrowly. Gate 1 reaches 1,188 ft, and the plan fails at about 6% more.
- **Lowest sign-up:** 20%. With 5% more traffic it needs 38%, so Beatriz's 40% leaves almost no slack.

**Before you walk in**
- **The fallback is one person over the limit.** Tandem at both Gates 1 and 9 passes with no sign-up at all and holds at 5% more traffic, but takes seven people. The memo asks Gabriel whether Gate 5's own checkers are already counted in his six.
- **The dates are out of order.** Gabriel confirms posts on 21 August, but the sign-up list is not final until 4 September. The memo proposes what to do at each sign-up level.
- **Someone may ask about skipping Gate 7.** The early start alone passes at about 47% sign-up, with no extra people and no margin. I left that out of the memo.
- **Luis needs to add Fenwick Avenue.** Gate 7 puts about 280 vehicles an hour there in the peak, and the gate map shows it meeting Haskell Pike. His peak-hour arrivals are on the Compare sheet.

**Using the model:** change the yellow cells on Compare. A line at the top tells you when the numbers no longer match the memo. I tested it in LibreOffice against a separate calculation, with five sets of changed inputs, and they matched. Please open it once in Excel before the meeting.

**Checks and assumptions**
- Today's modeled queues are within Joseph's 10-vehicle check at every gate. Gate 1 shows 27 against 20 observed.
- Gate 14's tube was cut on 13 May, so its bins from 0815 use two days instead of three.
- I read "gone by 0830" as a modeled queue of zero.
- The memo is dated 14 August and comes from the Section. Change either if you prefer.

Files are in /work/output:
- Gate5_closure_gate_model.xlsx
- Gate5_closure_memo.docx
