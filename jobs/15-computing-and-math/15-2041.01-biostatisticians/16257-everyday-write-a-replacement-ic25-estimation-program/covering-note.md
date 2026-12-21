Brenda,

The LININT replacement is ready and meets section 7. All 72 comparisons on the six CHECK tests pass. The IC25s and IC50s match the old printouts to the fourth decimal, and the largest confidence limit difference is 2.4% against the 10% allowed.

All 14 July tests are calculated, and 13 pass acceptability.

| Test | IC25 | IC50 | TUc | Acceptability |
|---|---|---|---|---|
| DC26-0699C, NaCl (g/L) | 0.819 | 1.32 | – | PASS |
| DC26-0699F, NaCl (g/L) | 2.61 | 3.86 | – | PASS |
| DC26-0702C, Harlow Run | 43.1% | 76.9% | 2.3 | PASS |
| DC26-0702F, Harlow Run | > 100% | > 100% | < 1.0 | PASS |
| DC26-0705C, Millgrove | 72.5% | > 100% | 1.4 | PASS |
| DC26-0705F, Millgrove | > 100% | > 100% | < 1.0 | PASS |
| DC26-0711C, Dunmore | < 6.25% | < 6.25% | > 16.0 | PASS |
| DC26-0711F, Dunmore | 17.6% | 26.5% | 5.7 | PASS |
| DC26-0714C, Tri-Creek | 47.6% | > 100% | 2.1 | PASS |
| DC26-0714F, Tri-Creek | 63.8% | > 100% | 1.6 | PASS |
| DC26-0720C, Ballard | 50.0% | 86.9% | 2.0 | **FAIL** |
| DC26-0720F, Ballard | 30.8% | 53.1% | 3.2 | PASS |
| DC26-0723C, Orchard Fork | > 100% | > 100% | < 1.0 | PASS |
| DC26-0723F, Orchard Fork | > 100% | > 100% | < 1.0 | PASS |

**Please look at these**
- **Ballard Ceriodaphnia:** the control averaged 13.75 young per surviving female, and the limit is 15. Control survival was exactly 80%, which just passes. The row is in the import file marked FAIL, so hold it if you don't want it loaded yet.
- **Dunmore Ceriodaphnia:** both estimates fall below the lowest concentration tested, so they are reported as "<" under the new section 5 rule. LININT would have printed 3.1% and 6.2%.
- **Tri-Creek Ceriodaphnia:** the IC25 lower limit (36.1%) came out a little high. With 300 other seeds it was mostly 30% to 35%. I kept the preset seed rather than pick one. The IC25 itself doesn't depend on the seed.
- **What section 7 doesn't cover:** none of the six CHECK tests has a "<" result, a receiving water control, or a lost cup or chamber. July has all of these, so I checked the July results with a separate calculation, and they agreed.

**Before Wei uses it**
- **Run the comparison once on the lab PC.** I ran it on a different computer with Python 3.13. The numbers should match mine exactly. This also puts your own run date on the record, because my clock reads 2026-12-11. The program writes this comparison as a .csv; I formatted the .xlsx from it.
- **Check the first import.** The columns match Wei's layout, but I couldn't test it in the LIMS itself.

For August, Wei points the program at the new folder. It needs Python 3.6 or later and no added packages. It never puts CHECK tests in the import file, and it names any test it can't calculate. If an export holds two months, it stops and asks which one. The instructions, and how I read the SOP where it was silent, are at the top of the program.

I also included a printout for each July test, like the old LININT ones. The import file rounds to 3 figures, and section 7 will need four decimals next time you change software.

Files are in output/:
- icp_da07.py
- JUL26_LIMS_import.csv
- Section7_comparison_DCICP_1.0.xlsx
- JUL26_ICp_detail.txt
