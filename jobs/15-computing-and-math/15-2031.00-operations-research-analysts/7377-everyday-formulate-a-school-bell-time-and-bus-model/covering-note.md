Alexis, the formulation is done in Word and the script runs on Marisol's workbook. I also tried every allowed bell schedule one by one, without the solver, and it matched every row of the results.

**High school free in its window** (it stays at 7:35 in every row)

| Vehicles needed | Student-minutes | Large / lift | Yearly cost |
|---|---|---|---|
| 40 | 0 | 33 / 7 | $2,954,850 |
| 39 | 3,710 | 32 / 7 | $2,883,000 |
| 35 | 7,675 | 29 / 6 | $2,584,050 |
| 33 | 11,640 | 27 / 6 | $2,440,350 |
| 32 | 15,660 | 27 / 5 | $2,356,950 |
| 30 (fewest) | 62,040 | 25 / 5 | $2,213,250 |

**High school at 8:00 or later**

| Vehicles needed | Student-minutes | Large / lift | Yearly cost |
|---|---|---|---|
| 42 | 52,430 | 35 / 7 | $3,098,550 |
| 38 | 60,360 | 31 / 7 | $2,811,150 |
| 36 (fewest) | 70,010 | 29 / 7 | $2,667,450 |

Today's 34 large and 8 lift cost $3,110,100 at the same rates. The Word tables show every cap with its start bells. I added a chart and a table of what each vehicle costs in moved bells, since Leticia asked for that.

**Before this goes to the district:**

1. **Today's bells need only 40 vehicles under our rules, not 42.** Two come off just by pairing afternoon runs differently, with no bell moved. Ask Michael whether anything stops him pairing H04P with R05P, or H81P with W81P. If something does, we are missing a rule and every count could be too low.
2. **Every 8:00-or-later answer has the high school at 8:10 and the middle school first, at 7:45.** The notes allow either order, but the board may be surprised. Keeping the high school first takes at least 57,155 student-minutes at 42 vehicles and 79,715 at 36.
3. **The high school can never use its 8:15 limit.** The 3:00 dismissal stops it at 8:10. This and a few similar points are listed for Marisol to check.

**For Pedro:** the script needs only Python and free packages, and a full run took about 8 minutes.

I couldn't open the document in Word itself. I checked the equations and layout another way, so give it a quick look in Word before you send it. The PDF copy is for anyone whose software doesn't show Word equations.

Files are in output/:
- SalmonCreek_bell_model.docx
- SalmonCreek_bell_model_copy.pdf
- bell_time_model.py
