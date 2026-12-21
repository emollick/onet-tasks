Sharon,

The program and both sets of results are attached. **One labeled expiry is not supported: LEV050-B1000, Levothyroxine 50 mcg, 1000 ct bottle, on assay.**

| For the quality event | LEV050-B1000, assay |
|---|---|
| Labeled expiry | 24 months |
| Estimated / supported shelf life | 22.3 / **22 months** |
| Limiting batch | L23241B |
| Model | 2 (p slopes 0.8699, p intercepts <0.0001) |
| L23241B at 24 months | fitted mean 94.96%, one-sided 95% lower limit 94.61%, specification 95.0% |
| The other five batches | 25.2 to 28.5 months each |

**L23241B also has approved results below specification at 24 months.** They are 94.6 and 94.8% (sample S25-262095, pulled 19-SEP-2025, approved 17-OCT-2025). The export doesn't show whether an out-of-specification investigation was opened, so please check. These are the only approved long-term results outside specification for the tests evaluated.

**Other results**
- The other 18 evaluated product-tests support their labeled expiry.
- **Metformin total impurities** was not evaluated under 2.8, because 35 of 48 observations are below the LOQ. The highest result is 0.07% against a limit of 0.5%.
- **Guaifenesin assay** is supported with the least room: 27 months against 24. That comes from batch G26058, which has only three time points (0, 3 and 6 months). The next-shortest batch is 47.6 months.
- **Lisinopril unit-dose** is supported at 24 months, but from one batch with 12 months of data.

**Before the figures go in the binder**
- These results were not final on November 16 and are not used:
  - Lisinopril 90 ct, K23266, month 36
  - Metformin, M26027, month 9
  - Hydrocortisone, H24286, month 24
  - Hydrocortisone, H25284, month 12
- The footers show a run date of 11-DEC-2026, which is after your due date.

**For Latoya**
- The check case agrees with Tables A1 and A2 to every decimal shown. The F values in Table A1 print on the screen, because section 5.1 doesn't list them as workbook columns.
- I also recalculated both data sets with a separate statistics package, and the results matched.
- I tested it in Python 3.13 here, not on your stats server. Her rerun there will confirm it works with the server's versions.

**Please confirm one rule with Timothy Collins.** The WI doesn't say which batch is limiting when every batch is >60. I show the one closest to the specification limit at month 60. This affects four rows (all three Lisinopril 90 ct tests and Hydrocortisone assay), but no supported or not-supported result. My smaller assumptions are listed at the top of the program.

Kyle's instructions are also at the top of the program. It stops with a plain message if an input file has a problem.

Files are in output/:
- stability_eval.py
- november_2026/lims_stability_export_20261116_results.xlsx
- november_2026/lims_stability_export_20261116_figures.pdf
- check_case/check_case_export_results.xlsx
- check_case/check_case_export_figures.pdf
