Dear Regina,

The analysis program, the Lot 1 results workbook and the Lot 1 run log are ready. Lot 1 (F2608A) meets every acceptance criterion in Section 9.4.

| Characteristic | Lot 1 result | Criterion |
|---|---|---|
| Repeatability, P1 | SD 0.400 ng/mL | ≤ 0.60 |
| Repeatability, P2 to P5 | CV 2.07% to 2.85% | ≤ 3.5% |
| Within-laboratory, P1 | SD 0.591 ng/mL | ≤ 0.80 |
| Within-laboratory, P2 to P5 | CV 2.80% to 3.70% | ≤ 5.0% |
| Evaluable specimens | 113 | ≥ 100 |
| Slope (95% CI) | 1.015 (1.003 to 1.027) | 0.90 to 1.10 |
| Bias at 15 ng/mL (95% CI) | 1.02 ng/mL (0.80 to 1.23) | ± 1.5 ng/mL |
| Bias at 30 ng/mL (95% CI) | 4.1% (3.1 to 5.2) | ± 10% |
| Bias at 300 ng/mL (95% CI) | 1.8% (0.6 to 2.9) | ± 10% |

**For your report**
- **Bias:** The candidate reads slightly higher than the comparator. The intercept is 0.79 ng/mL (95% CI 0.55 to 1.04), so the effect matters most at low concentrations.
- **Precision exclusions:** 394 of 410 results were analyzed. Ten came from the invalidated run on day 7, whose repeat was kept. Four came from the P2/P3 position swap, and two were not reported.
- **Method comparison exclusions:** 15 of 128 specimens were excluded:
  - 2 by the deviation log
  - 3 as repeat subjects
  - 3 for exceeding 4 hours
  - 7 for results outside the measuring interval
- **Replicate screen:** It listed one pair, P4 on day 15 run 2. It was retained, as DV-06 directs.
- **Log warning:** There is one. The P2 between-run variance was slightly negative and was set to zero, as Section 9.2 specifies.

**For Leticia Cooper**
- **Running Lots 2 and 3:** The lot and folders can be given on the command line, so the program file does not change between lots. Instructions are at the top of the program. It needs numpy, scipy and openpyxl.
- **Reading the log:** Please read it after each run. The program stops on data it cannot safely analyze, and it warns about anything that needs a decision.
- **Workbook values:** They are stored unrounded and displayed to the decimals in the specification.

**Checks made:** I recalculated the Lot 1 statistics with separately written code, and they agreed. I also ran the program on altered copies of the data with missing, duplicate and mislabeled records.

**Not yet tested:** I ran the program under Python 3.13, and only its syntax was checked under 3.12. Please run Lot 1 on your validated computer and compare the result with this workbook before using the program for Lots 2 and 3. The log is dated December 11, 2026, the date of this final run.

**Please confirm before Lots 2 and 3.** The protocol leaves these points open. None affects Lot 1, and each triggers a warning if it occurs.
1. If the deviation log excludes a subject's first specimen, may a later specimen from that subject be used? I assumed yes.
2. If an EXCLUDE entry names only one replicate of a method comparison specimen, is the whole specimen removed? I assumed yes.
3. How should a specimen with no result at all for one method be reported? I exclude it as NORESULT, which adds one row to the DISPOSITION sheet.

Files are in output/:
- HPD-FER-014_ANALYSIS.py
- HPD-FER-014_RESULTS_F2608A.xlsx
- HPD-FER-014_LOG_F2608A.txt
