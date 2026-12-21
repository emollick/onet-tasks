Dear Regina,

Attached are the analysis program, the Lot 1 (F2608A) results workbook and the Lot 1 run log. **Lot 1 met every acceptance criterion in protocol Section 9.4.**

**Precision** (P1 is judged on SD, P2 to P5 on %CV)

| Pool | Results analyzed | Mean, ng/mL | Repeatability | Within-laboratory |
|---|---|---|---|---|
| P1 | 79 | 12.40 | SD 0.400 (limit 0.60) | SD 0.591 (limit 0.80) |
| P2 | 78 | 29.31 | 2.85% (limit 3.5%) | 3.23% (limit 5.0%) |
| P3 | 78 | 113.22 | 2.07% | 2.80% |
| P4 | 80 | 308.03 | 2.33% | 2.99% |
| P5 | 79 | 812.68 | 2.13% | 3.70% |

**Method comparison** (113 evaluable specimens of 128 received; at least 100 required)

| Measure | Estimate | 95% CI | Criterion |
|---|---|---|---|
| Slope | 1.0149 | 1.0030 to 1.0268 | 0.90 to 1.10 |
| Bias at 15 ng/mL | 1.018 ng/mL | 0.805 to 1.231 | ± 1.5 ng/mL |
| Bias at 30 ng/mL | 4.14% | 3.12 to 5.15 | ± 10% |
| Bias at 300 ng/mL | 1.75% | 0.61 to 2.90 | ± 10% |

**Points to know when reading the results**
- **Precision exclusions:** 16 of 410 results were excluded. Ten were from the invalidated run UT2224, four from the P2/P3 rack swap (DV-03), and two were not reported. The valid repeat of UT2224 (UT2227) is included.
- **Specimen exclusions:** 15 were excluded: 2 by the deviation log, 3 repeat subjects, 3 over the 4-hour limit (FC049 to FC051), and 7 outside the candidate's measuring interval.
- **Replicate screen:** one pair was listed, P4 day 15 run 2, with a difference of 37.5 against a limit of 34.1 ng/mL. It stays in the analysis, as DV-06 directs.
- **P2 between-run component:** the estimate was negative and was set to zero, as the protocol specifies.

**For Leticia Cooper**
- **Settings:** lot, input folder and output folder are three lines at the top of the program. They can also be given on the command line: `python HPD-FER-014_analysis.py --lot F2611A --indir <folder> --outdir <folder>`.
- **If a run stops:** invalid input stops the program, and the log gives the reason. A workbook from an earlier run of that lot is not removed, so check that the log ends "STATUS: COMPLETED".

**Please confirm before Lots 2 and 3.** The protocol does not cover these cases, and none arose in Lot 1. They are marked A1 to A4 in the code.
1. If a subject's first specimen is excluded by the deviation log, the next one is kept. If two specimens share the earliest collection date, the lower specimen number is kept, with a warning.
2. The deviation log has no method column, so an EXCLUDE entry for a single replicate removes the whole specimen.
3. If a specimen has no result at all for one method and nothing else excludes it, the program stops, because the specification has no category for it.
4. A numeric result outside the measuring interval is treated as out of range, with a warning.

**Checks made**
- I recalculated the P1 and P4 variance components by a separate method, and they agreed. The regression has not been independently recalculated.
- The program also ran on a copy of the Lot 1 files relabeled F2611A.
- I ran it on Python 3.13, not your 3.12. Before the January runs, please rerun Lot 1 on your validated computer and compare the workbook with this one.
- The code has not had a second-person review on our side.

Yours sincerely,

Joe Jacobs

Files are in /work/output:
- HPD-FER-014_analysis.py
- HPD-FER-014_RESULTS_F2608A.xlsx
- HPD-FER-014_LOG_F2608A.txt
