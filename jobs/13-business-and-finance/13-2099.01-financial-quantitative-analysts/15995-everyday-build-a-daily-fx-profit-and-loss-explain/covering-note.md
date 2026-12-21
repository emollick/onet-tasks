Betty,

The P&L explain workbook for Beverly is ready. It covers July 13 to 17, built to Opal's note as it stands. Reported P&L ties to Lauren's sheet to the cent for every pair and day.

**Wednesday's USDMXN**

Adam is mostly right about spot, but the $67,212 itself is about $9,062 too high.

| Bucket | USD |
|---|---|
| Spot (delta 62,280, gamma -3,022) | 59,258 |
| New deal (BFX-044533) | 6,891 |
| Time and rates | 1,063 |
| Vol | -9,062 |
| **Explained** | **58,150** |
| Unexplained | 9,062 |
| **Reported** | **67,212** |

- **Spot share:** spot made 88% of the reported gain.
- **Likely cause of the gap:** Halyard's closing values for the five USDMXN options match ours to the cent if we use Tuesday's vols. It looks as if Wednesday's vols never reached Halyard.
- **Thursday:** the $9,062 loss came through a day late. Thursday's USDMXN shows $11,821 reported against $20,882 explained.

Those two days are the only items over the $5,000 tolerance, and both have comments on the front page. They net to zero over the week, so the weekly unexplained looks clean; I added a count of flagged days beside it.

**Before it goes to Beverly**

- **Vol cause:** please have someone ask the Halyard team whether the July 15 USDMXN vols loaded. I inferred the cause from the numbers, and the comment says it still needs confirming.
- **Excel test:** I recalculated the workbook in LibreOffice, not Excel. Lauren's team should do one trial paste in Excel before July 27.

**For Lauren's team**

- **Daily run:** the steps are on the Run_Steps tab. There are no macros, and all the formulas are live.
- **File history:** the MTM and market files must go back to the last close before the week starts, or the week total will be incomplete.
- **Capacity:** it holds 200 trades (this export has 51) and has two spare slots for new pairs.

**Testing:** every trade figure agrees within two cents with a separate calculation I ran outside the workbook. That held for this week and for a made-up later week with a holiday, a new pair and 134 trades.

**Where the note is silent:** I made two small assumptions, for trades dealt and closed on the same day and for dates beyond one year. Neither affects this week. Both are on Run_Steps if Opal wants to check them.

Tariq

Files are in /work/output:
- FX_PnL_Explain.xlsx
