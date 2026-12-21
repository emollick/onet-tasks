Ruth, Kenneth, Keoni: the Q1 evaluation is in `Field4_GW_Statistics_2026-Q1.xlsx`. All 48 pairs are in Tables A, B and C, and 10 are initial exceedances.

**Initial exceedances (Tables B and D)**

| Well | Parameters above limit |
|---|---|
| MW-401 (upgradient) | Chloride |
| MW-403 | Nitrate+nitrite, chloride, sodium, potassium, specific conductance |
| MW-404 | Ammonia, dissolved arsenic, dissolved manganese |
| MW-406 | Ammonia (0.08 mg/L; all earlier results were nondetect, so the limit is the reporting limit, 0.05) |

**Trends (Table C)**
- **Increasing (14):**
  - MW-401: chloride, sodium, specific conductance
  - MW-403: the same five as above
  - MW-404: ammonia, chloride, sodium, arsenic, manganese
  - MW-405: chloride
- **Decreasing (2):** nitrate+nitrite at MW-402 and MW-404.
- **No significant trend:** 25 pairs.
- **Not tested (7):** over 50% nondetect. These are ammonia at every well but MW-404, and arsenic at MW-401 and MW-406.

**Ruth, for the letter**
- MW-404's falling nitrate may not be an improvement. Ammonia, arsenic and manganese are rising there, and the field sheet shows DO 0.6 mg/L, ORP -38 mV and a sulfur odor. That pattern suggests reducing conditions, but the plan doesn't test for it.
- MW-401 is upgradient, so its chloride exceedance needs careful wording.

**Kenneth**
- **Pasted values:** only the Shapiro-Wilk W and p values are pasted (SciPy 1.18.1, labeled on Calc A). All other statistics and limits are live formulas. I added three sheets for tracing: Calc A, Calc C and Plan inputs.
- **Checks:** a separate Python calculation matched all 48 pairs. I recalculated the workbook in LibreOffice, not Excel.
- **Data run:** 1,238 results. Early arsenic and manganese were converted from mg/L to µg/L. The two rejected MW-405 results (chloride and sodium, 2020-Q4) are out, so n = 9 and κ = 3.15. MW-403 has no 2023-Q1 round.
- **My reading of the plan:** Sen slopes use the scheduled year, so the April 2024 round counts as Q1.
- **Worth a look:** the lognormal manganese limit at MW-405 is 289 µg/L, against a highest background result of 124. It follows the plan, but that pair will rarely flag.

**Keoni**
- Wednesday, April 29 is inside the 30-to-60-day window for all 10 rows. Table D prints on one page.
- Nine rows need lab analysis. Specific conductance at MW-403 is a meter reading, so no bottle.
- The list doesn't count bottles for a duplicate or blank.

**Next quarter:** add the new rows to Data and change the current round on Plan inputs. Titles, notes and the number of rows in Table D need updating by hand. Calc C has columns through 2026-Q4.
