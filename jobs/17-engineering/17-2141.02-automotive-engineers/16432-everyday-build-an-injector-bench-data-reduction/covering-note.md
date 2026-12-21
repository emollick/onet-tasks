Larry,

The workbook is done with Carlos's job loaded, and his one-page customer sheet is ready to forward. I haven't opened the workbook in Excel itself, only in LibreOffice. Open it on the bench laptop and check that the Job tab says READY before you rely on it.

**Carlos, 26-0914**

| Item | Result |
|---|---|
| Rated flow, 43.5 psi | 6.337 g/s, 50.3 lb/hr |
| Flow at 58 psi | 7.312 g/s, 58.0 lb/hr |
| Pressure exponent | 0.497 |
| Short pulse limit | 0.875 ms |

- **Match:** All eight pass. Flow runs -0.8% to +0.8%. Short pulse runs -1.3% (position 5, the leanest) to +1.6% (position 7). That answers his question about one hole running lean.
- **Runs left out:** I left out 58 (breaker trip) and 167 (position 4 drain valve). Both were rerun. Nothing is missing, and the worst point is 0.13% off its line.
- **Short sweep:** Jose ran it at 440 kPa, so I worked the adder against the 440 line.

**Frank, 26-0318:** Every number matches yours to the last digit you printed. The "Frank check" tab shows them side by side, with live formulas.

**Next job:** The steps are on the Job tab.
- **What I tried:** I ran Frank's six through as a new job, plus made-up sets of four at different pressures, voltages and pulse widths. All of them matched a separate calculation.
- **Bad data:** I also fed it missing runs, a bent line and leftover rows from an old job. It flagged each one and told me where to look.
- **HOLD:** If a check fails, the customer sheet prints HOLD. You can override it for that one job on the Job tab.

**My calls, where your notes didn't say:**
- If Jose doesn't test high enough to cover the offset table, the workbook holds the nearest tested offset and flags it.
- I added two checks of my own: one for a single bad cell hiding in the average, and one for a pressure that sits off the flow curve.

**Before you forward it:** The sheet has no "worked by" initials or date, because I didn't want to guess whose to use. Frank's had them. If you want them on Carlos's, fill in both on the Job tab and print the customer sheet again.

Files are in output/:
- Bench_reduction_26-0914.xlsx
- 26-0914_injector_data_sheet.pdf
