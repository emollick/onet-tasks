# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PQ-26-003\_Attachment\_B\_sampling\_and\_test\_plan.xlsx

[Open the file](output/PQ-26-003_Attachment_B_sampling_and_test_plan.xlsx) · Excel workbook, 99 KB

**Sheet: Plan**

| PQ-26-003 Attachment B. Sampling and test plan, SLR-07 tray sealing |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tools TL-118 (A, KT-2210, 4 cavities) and TL-121 (B, KT-3140, 2 cavities). Three runs each: A1 to A3, B1 to B3. Nominal OQ settings. SOP-QA-0417 Rev F, pFMEA-019 Rev D. |   |   |   |   |   |   |   |   |   |   |   |
| Draft for QA approval. QA must approve before the first run on 01/26/2026 (SOP 4.2).      Prepared by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Approved by G. Dean, QA / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |
| 1. Characteristics, sample sizes and acceptance |   |   |   |   |   |   |   |   |   |   |   |
| No. | Characteristic (PKG item) | Specification limit | pFMEA-019 lines (first one governs) | Severity / occurrence | Conf. / rel. | Test method | Sample size and how it was reached | TL-118 trays per run | TL-121 trays per run | Accept criterion, each run on its own | Units and test order |
| 1 | Seal strength, minimum (2.1) | 1.00 lbf/in minimum, any 1.00 in strip. Both trays | 81, then 80, 82, 150 | 5 / 3 | 95 / 99 | TM-031 Rev E, ASTM F88, tail supported at 90°. 4 strips: N, E, S, W | OQ Nominal 2X, reduced ratio 3.572 (A), 2.991 (B). Table 3: n = 15 (A), 36 (B). Rounded up for 4 pulls × cavities | 16 | 40 | Lowest strip per tray. Mean − k·s at or above 1.00. k = 3.464 (A), 2.941 (B). No single strip below 1.00 | Strength trays. Cut after 2X EO. No other test on them |
| 2 | Seal strength, maximum (2.2) | 4.00 lbf/in maximum, any 1.00 in strip. Both trays | 90 | 3 / 2 | 95 / 90 | Same strips as no. 1 | OQ Nominal 2X, reduced ratio 5.483 (A), 4.066 (B). n = 15 for both, so no. 1 sets the size | 16 | 40 | Highest strip per tray. Mean + k·s at or below 4.00. k = 2.033 (A), 1.697 (B). No single strip above 4.00 | Same trays as no. 1 |
| 3 | Seal integrity (2.3) | No channel through the seal from inside to outside | 60, 30, 70 | 5 / 2 | 95 / 95 | TM-034 Rev B, dye, ASTM F1929 Method A | Table 2, accept on 0: n = 59. Rounded up for pulls × cavities | 64 | 64 | 0 trays with a channel | Dye trays. Third and last, after visual and width. Cut the base clear of the sample number |
| 4 | Seal appearance (2.5) | No channel, unsealed area, void over half the width, wrinkle through the seal, burn-through, contents in the seal, or crack or warp of the flange | 60, 70, 30, then 120 | 5 / 2<br>(120: 5 / 1) | 95 / 95 | TM-029 Rev C, visual, ASTM F1886 | Table 2, accept on 0: n = 59. Rounded up for pulls × cavities | 64 | 64 | 0 rejects | Dye trays. First test. Nondestructive (SOP 5.8) |
| 5 | Lid position (2.7) | Lid edge within 1/16 in of the flange edge, all sides | 40 | 2 / 3 | 95 / 90 | TM-029 Rev C, with no. 4 | Table 2, accept on 0: n = 29. Read on all the visual trays | 64 | 64 | 0 rejects | Dye trays. Same inspection as no. 4 |
| 6 | Seal width (2.4) | A: 0.150 in minimum<br>B: 0.200 in minimum<br>All four sides | 100 | 4 / 2 | 95 / 95 | TM-044 Rev A, go/no-go overlay for that tray | Table 2, accept on 0: n = 59. Rounded up for pulls × cavities | 64 | 64 | 0 rejects | Dye trays. Second test, before dye. Nondestructive (SOP 5.8) |
| 7 | Peel opening (2.6) | Opens from the peel corner with no lid tear or delamination. Fiber lift not more than 1/8 in, no loose fiber | 110 | 3 / 2 | 95 / 90 | TM-046 Rev B, manual peel | Table 2, accept on 0: n = 29. Rounded up for pulls × cavities | 32 | 32 | 0 rejects | Peel trays. Whole tray. No other test on them |
| All samples are tested after two full EO cycles (2X, SOP 5.7). The unit is the tray. All individual strip readings are reported. Results are not pooled across runs or tools (SOP 5.5). |   |   |   |   |   |   |   |   |   |   |   |
| 2. Trays to pull, each run |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | TL-118 per run | TL-121 per run | TL-118 per cavity per pull |   | TL-121 per cavity per pull | Sequence numbers (last two digits), every pull and cavity |   |   | Tests, in order |   |
| Seal strength |   | 16 | 40 | 1 |   | 5 | A: 01     B: 01, 05, 09, 14, 18 |   |   | TM-031 |   |
| Dye |   | 64 | 64 | 4 |   | 8 | A: 02, 04, 06, 08     B: 02, 04, 06, 08, 11, 13, 15, 17 |   |   | TM-029, then TM-044, then TM-034 |   |
| Peel opening |   | 32 | 32 | 2 |   | 4 | A: 03, 07     B: 03, 07, 12, 16 |   |   | TM-046 |   |
| Spare |   | 16 | 8 | 1 |   | 1 | A: 05     B: 10 |   |   | Held untested. Rules 2.6 to 2.8 |   |
| Total pulled |   | 128 | 144 | 8 |   | 18 | Equals complete cycles per pull: 8 on TL-118, 18 on TL-121 (SOP 5.6.1). Every cavity in a cycle goes to the same test. |   |   |   |   |
| Sample allowance |   | 152 | 150 | Inside the allowance by 24 trays per run on TL-118 and 6 on TL-121. |   |   |   |   |   |   |   |
| Pull points (SOP 5.6): first cycles after set-up approval, middle, first cycles after the planned stop, last cycles. All six runs have a planned stop over 15 minutes, so all have four pulls. See Pull schedule. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Every pFMEA-019 line marked Y for the seal PQ |   |   |   |   |   |   |   |   |   |   |   |
| Line | Failure mode |   | S / O | Conf. / rel. for the line |   | Verified by no. | Note |   |   |   |   |
| 30 | Component sits on tray flange |   | 5 / 2 | 95 / 95 |   | 4, 3 | Contents in the seal |   |   |   |   |
| 40 | Lid skewed on tray |   | 2 / 3 | 95 / 90 |   | 5 |   |   |   |   |   |
| 60 | Channel or unsealed area across seal |   | 5 / 2 | 95 / 95 |   | 3, 4 | Dye finds the channel; visual finds the unsealed area |   |   |   |   |
| 70 | Void, wrinkle or burn-through in seal |   | 5 / 2 | 95 / 95 |   | 4, 3 |   |   |   |   |   |
| 80 | Weak seal |   | 5 / 2 | 95 / 95 |   | 1 |   |   |   |   |   |
| 81 | Weak seal |   | 5 / 3 | 95 / 99 |   | 1 | Governs no. 1. Highest of the four weak-seal lines (SOP 5.1). Lid lots differ between runs, and A3 and B3 change lid lot part way |   |   |   |   |
| 82 | Weak seal |   | 5 / 1 | 95 / 95 |   | 1 |   |   |   |   |   |
| 90 | Seal too strong |   | 3 / 2 | 95 / 90 |   | 2 | Governs no. 2 |   |   |   |   |
| 100 | Seal narrower than specified |   | 4 / 2 | 95 / 95 |   | 6 |   |   |   |   |   |
| 110 | Lid tears, delaminates or sheds fiber on opening |   | 3 / 2 | 95 / 90 |   | 7 |   |   |   |   |   |
| 120 | Tray flange warped or cracked at seal |   | 5 / 1 | 95 / 95 |   | 4 |   |   |   |   |   |
| 150 | Seal weakened by EO cycle |   | 5 / 2 | 95 / 95 |   | 1 | Covered by testing after 2X EO |   |   |   |   |
| Marked N and not in this plan: lines 10, 20, 50 and 130 (verified at assembly or labeling) and line 140 (DVP-26-002). |   |   |   |   |   |   |   |   |   |   |   |
| Methods on the lab list not used: TM-036 bubble (finds only 0.010 in and larger; dye finds 0.002 in), TM-040 burst (validated for pouches only, no tray fixture), TM-051 vacuum decay (not released). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rules**

| Rules for failing results, invalid tests and data that are not normal |   |
|---|---|
| Written for the protocol text. Sections 1 to 4 can be copied as they stand. |   |
| 1 | Failing result |
| 1.1 | A result is failing when any of these is true: a tray is rejected in the visual, width, dye or peel test; any single strip is below 1.00 lbf/in or above 4.00 lbf/in; mean − k·s is below 1.00 lbf/in; or mean + k·s is above 4.00 lbf/in. |
| 1.2 | A failing result stands. The tray is not retested, the strip is not recut, and a spare does not replace it (SOP-QA-0417, 5.9). |
| 1.3 | One failing result fails the run. A good result in another run or on the other tool does not offset it (5.5). |
| 1.4 | The lab finishes all remaining tests for the run. A tray that fails the visual or width test still goes to the dye test. All results are reported. |
| 1.5 | A seal defect found on any PQ tray counts as a failing result for that characteristic, even if the tray was pulled for another test or as a spare. |
| 1.6 | The lab tells Validation Engineering and Quality Assurance the same working day. Quality Assurance opens a nonconformance. All product from that run and from the other runs on that tool stays on hold until the investigation is closed. |
| 1.7 | When the cause is found and corrected, the whole run is repeated with the full sampling in this plan and a new run number (for example A4). The failed run stays in the report. If the correction changes the settings, the tool or a material, Quality Assurance decides whether OQ work is needed, and … |
| 2 | Invalid test and use of spares |
| 2.1 | A test is invalid only when a fault in handling or testing, not in the seal, can be shown. Examples: the strip slips in the grip; the strip is cut to the wrong width or position; the load cell or tester is out of calibration or faults; the dye side is not read within the TM-034 time limit; dye … |
| 2.2 | These are valid results: a low or high value, an unusual value with no recorded fault, a statistical outlier, and a lid that tears during the strip pull. If no fault can be shown, the result is valid. |
| 2.3 | The technician records the fault when it happens and before any repeat. The lab supervisor signs it. Quality Assurance agrees in writing before a spare is used. The invalid reading stays in the record, marked invalid, with the reason. |
| 2.4 | One invalid strip: cut one new strip from the same side of the same tray, next to the first, and report it as a repeat. This may be done once per side. If it cannot be done, the tray is invalid. |
| 2.5 | An invalid tray, or a tray lost or damaged before testing, is replaced by a spare. The spare takes only the tests that the first tray had not validly completed, in the same order. Valid visual and width results from the first tray stand. |
| 2.6 | Spares: one per cavity at each pull. That is 16 per run on TL-118 and 8 per run on TL-121. They go through both EO cycles with the other samples. |
| 2.7 | Use the spare from the same run, pull and cavity. If it is already used, take one from the same cavity at the nearest pull, then any spare from the same run. Never use a tray from another run. Record which spare replaced which tray. |
| 2.8 | Spares are not tested to add to the sample size. Unused spares are kept until the PQ report is approved, then scrapped. |
| 2.9 | If no spare is left, write a deviation. The run can still be judged if the valid trays number at least 59 for visual, width and dye, 29 for peel, and for seal strength 15 on TL-118 or 36 on TL-121. With fewer, the run is not complete and is repeated. |
| 2.10 | For seal strength, use k for the number of trays validly tested. Never use the k of a larger n. k for the minimum and the maximum limit: TL-118, n = 15: 3.520 and 2.068; n = 16: 3.464 and 2.033. TL-121, n = 36: 2.983 and 1.725; n = 37: 2.972 and 1.717; n = 38: 2.961 and 1.710; n = 39: 2.951 and … |
| 2.11 | If the same fault happens twice in one run, stop that method and correct the fault before testing more trays. |
| 2.12 | A tray is tested only if the sterilizer records show two full EO cycles. If the records do not, the samples from that load are held and Validation Engineering is told. |
| 3 | Seal strength data that are not normal |
| 3.1 | For each run, test the lowest strip per tray and the highest strip per tray separately with the Anderson-Darling test. p of 0.05 or more is acceptable (5.4.2). |
| 3.2 | A p below 0.05 is not a failing result by itself. Across six runs it is expected in about one PQ in four or more even when all the data are normal. |
| 3.3 | First check the data entry and the lab records. Plot the results by cavity, pull and lid lot and report what is seen. Correct entry errors from the raw data. Do not remove any valid result, and do not split the run by cavity or pull to make it pass. |
| 3.4 | If p is still below 0.05, apply a Box-Cox transformation, (y^λ − 1)/λ, or ln y when λ = 0. Use the maximum-likelihood λ rounded to the nearest 0.5, between −2 and 2. Apply the same transformation to the specification limit. Repeat the Anderson-Darling test. |
| 3.5 | If the transformed p is 0.05 or more, judge the run on the transformed data with the same k. Report both the original and the transformed results. |
| 3.6 | If the transformed p is still below 0.05, the tolerance limit is not used. The trays are judged pass/fail with SOP Table 2, accept on 0. For the maximum limit (95/90) this needs 29 trays: TL-121 has 40 and can be judged; TL-118 has 16 and cannot. For the minimum limit (95/99) it needs 299 trays, so … |
| 3.7 | A limit that cannot be judged is not met for that run. Write a deviation, find the cause, and repeat the run. Quality Assurance approves the new seal strength sample size before the repeat. |
| 4 | Handling |
| 4.1 | Samples are taken as they come. Operators do not sort them. Samples stay with their pull, and the sample number stays on the tray base. |
| 4.2 | Use bags that let EO gas in and out, or open the bags before the load is built, the same way as for the OQ 2X samples. |
| 4.3 | For the dye test, cut the tray base clear of the sample number. For seal strength, mark each strip with the tray number and N, E, S or W. |
| 5 | Points for P. Guzman and G. Dean to settle. Not protocol text; delete this section before issue. |
| 5.1 | DECISION: seal strength sample size. The SOP sizes (16 and 40) are the smallest allowed. If the process is exactly as good as in the OQ, the chance that all three runs pass the minimum limit is about 51% on TL-118 and 64% on TL-121, or about 33% for all six runs. With 32 trays on TL-118 and 48 on … |
| 5.2 | Rules 1.1 (no single strip outside the limits) and 1.5 (a defect on any PQ tray counts) go further than the SOP. They follow from the PKG wording "any 1.00 in strip" and from accept on 0. |
| 5.3 | Rule 2.4 (recut beside an invalid strip) follows what the OQ data sheet shows for trays OQ61-023 and OQ61-150. The full TM-031 text was not in the package. A. Tran should confirm that it allows this. |
| 5.4 | In A3 and B3 the first lid lot is sampled only by P1. The restart, middle and end pulls are all the second lid lot. The first lot in each was also used for the whole of the run before (A2, B2). |
| 5.5 | The rest of the allowance (24 trays per run on TL-118, 6 on TL-121) is not pulled. What happens to these trays is for S. Dubois to decide. |
| 5.6 | The plan assumes that Start on the run schedule is when cycle 1 runs, and that saleable product from the PQ runs is held until the PQ report is approved. |

**Sheet: Sample size**

| Sample size work |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| SOP-QA-0417 Rev F, 5.1 to 5.6.1. Blue = typed from a source document. Black = formula. |   |   |   |   |   |   |
| 1. Seal strength (measured), one result per tray |   |   |   |   |   |   |
| Step | TL-118 (A)<br>minimum | TL-118 (A)<br>maximum | TL-121 (B)<br>minimum | TL-121 (B)<br>maximum | Source |   |
| Specification limit, lbf/in | 1 | 4 | 1 | 4 | PKG-0554 / PKG-0975, 2.1 and 2.2 |   |
| pFMEA-019 line that sets the requirement | 81 | 90 | 81 | 90 | Highest of 80, 81, 82, 150 (SOP 5.1); 90 |   |
| Severity | 5 | 3 | 5 | 3 | pFMEA-019 Rev D |   |
| Occurrence | 3 | 2 | 3 | 2 | pFMEA-019 Rev D |   |
| Reliability, at 95% confidence | 0.99 | 0.9 | 0.99 | 0.9 | SOP Table 1 |   |
| OQ trays, Nominal, 2X | 16 | 16 | 16 | 16 | OQ data sheet |   |
| Mean of tray results, lbf/in | 2.2088 | 2.5513 | 2.0688 | 2.4544 | Lowest strip for minimum, highest for maximum (5.2) |   |
| Standard deviation s, lbf/in | 0.3046 | 0.2378 | 0.3216 | 0.3421 | Same trays |   |
| Anderson-Darling p | 0.4726 | 0.1045 | 0.2642 | 0.9054 | 0.05 or more is acceptable (5.4.2) |   |
| Planning ratio | 3.9688 | 6.0918 | 3.3237 | 4.5179 | (mean − LSL)/s or (USL − mean)/s (5.4.1) |   |
| Run-to-run factor | 0.9 | 0.9 | 0.9 | 0.9 | SOP 5.4.1 |   |
| Reduced ratio | 3.5719 | 5.4826 | 2.9913 | 4.0661 | Ratio × factor |   |
| Smallest n with k not more than the reduced ratio | 15 | 15 | 36 | 15 | SOP Table 3 below; at least 15 units |   |
| k at that n | 3.52 | 2.068 | 2.983 | 2.068 | SOP Table 3 |   |
| Pulls per run | 4 | 4 | 4 | 4 | Start, middle, restart, end (5.6) |   |
| Cavities | 4 | 4 | 2 | 2 | PKG-0554 / PKG-0975, section 3 |   |
| n rounded up to fill every pull and cavity | 16 | 16 | 40 | 16 | SOP 5.6.1 |   |
| Trays per run for seal strength | 16 | 16 | 40 | 40 | Same trays serve both limits |   |
| k to use in the PQ at that n | 3.464 | 2.033 | 2.941 | 1.697 | SOP Table 3 |   |
| Check: tolerance limit if the run repeats the OQ | 1.1537 | 3.0347 | 1.1231 | 3.0349 | mean − k·s at or above 1.00; mean + k·s at or below 4.00 |   |
| TL-121 minimum: n = 35 was also checked. Its k is 2.995 (non-central t), just above the reduced ratio of 2.991, so 36 is the true smallest n and not only the next one listed. |   |   |   |   |   |   |
| 2. Attribute tests, accept on 0 |   |   |   |   |   |   |
| Characteristic | Severity / occurrence | Reliability at 95% conf. | n, SOP Table 2 | TL-118 trays per run | TL-121 trays per run | pFMEA line |
| Seal appearance (TM-029) | 5 / 2 | 0.95 | 59 | 64 | 64 | 60, 70, 30 (120) |
| Lid position (TM-029) | 2 / 3 | 0.9 | 29 | 64 | 64 | 40 |
| Seal width (TM-044) | 4 / 2 | 0.95 | 59 | 64 | 64 | 100 |
| Seal integrity, dye (TM-034) | 5 / 2 | 0.95 | 59 | 64 | 64 | 60, 30, 70 |
| Peel opening (TM-046) | 3 / 2 | 0.9 | 29 | 32 | 32 | 110 |
| Lid position needs 29 trays. It is read in the same TM-029 inspection as seal appearance, so all the visual trays are judged for it. |   |   |   |   |   |   |
| 3. Trays per run |   |   |   |   |   |   |
|   | Seal strength | Dye (also visual and width) | Peel opening | Spares | Total pulled | Allowance / left |
| TL-118 (A), each run | 16 | 64 | 32 | 16 | 128 | 152 / 24 |
| TL-121 (B), each run | 40 | 64 | 32 | 8 | 144 | 150 / 6 |
| Spares: one per cavity at each pull. Visual and width are nondestructive and are done on the dye trays first (SOP 5.8). |   |   |   |   |   |   |
| 4. SOP tables used |   |   |   |   |   |   |
| Table 3. k at 95% confidence, n | 0.8 | 0.9 | 0.95 | 0.99 |   |   |
| 15 | 1.483 | 2.068 | 2.566 | 3.52 |   |   |
| 16 | 1.455 | 2.033 | 2.524 | 3.464 |   |   |
| 18 | 1.409 | 1.974 | 2.453 | 3.37 |   |   |
| 20 | 1.371 | 1.926 | 2.396 | 3.295 |   |   |
| 24 | 1.313 | 1.853 | 2.309 | 3.181 |   |   |
| 25 | 1.302 | 1.838 | 2.292 | 3.158 |   |   |
| 28 | 1.271 | 1.799 | 2.246 | 3.098 |   |   |
| 30 | 1.253 | 1.777 | 2.22 | 3.064 |   |   |
| 32 | 1.237 | 1.758 | 2.197 | 3.034 |   |   |
| 36 | 1.211 | 1.725 | 2.158 | 2.983 |   |   |
| 40 | 1.188 | 1.697 | 2.125 | 2.941 |   |   |
| 48 | 1.154 | 1.654 | 2.075 | 2.876 |   |   |
| 50 | 1.146 | 1.646 | 2.065 | 2.862 |   |   |
| 60 | 1.116 | 1.609 | 2.022 | 2.807 |   |   |
| Table 2. Attribute sample size | Reliability | n, accept on 0 | n, accept on 1 |   |   |   |
| 95% confidence | 0.8 | 14 | 22 |   |   |   |
| 95% confidence | 0.9 | 29 | 46 |   |   |   |
| 95% confidence | 0.95 | 59 | 93 |   |   |   |
| 95% confidence | 0.99 | 299 | 473 |   |   |   |
| 5. Chance that the seal strength minimum passes (for the decision in Rules, 5.1) |   |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: OQ data**

| OQ-25-061 seal strength data used for planning |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nominal settings, 2X EO, as SOP-QA-0417 5.4.1 asks. The other 160 OQ trays are Low, High or 0X and are not used. Values in lbf/in, copied as recorded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TL-118 (A), KT-2210 |   |   |   |   |   |   |   | TL-121 (B), KT-3140 |   |   |   |   |   |   |   |
| Tray no. | Cavity | N | E | S | W | Lowest | Highest | Tray no. | Cavity | N | E | S | W | Lowest | Highest |
| OQ61-049 | 1 | 2.59 | 2.23 | 2.44 | 2.34 | 2.23 | 2.59 | OQ61-145 | 1 | 3.04 | 2.57 | 2.82 | 2.73 | 2.57 | 3.04 |
| OQ61-050 | 2 | 2.08 | 1.74 | 2.22 | 1.8 | 1.74 | 2.22 | OQ61-146 | 2 | 2.65 | 2.35 | 2.52 | 2.51 | 2.35 | 2.65 |
| OQ61-051 | 3 | 2.06 | 2.5 | 2.4 | 2.59 | 2.06 | 2.59 | OQ61-147 | 1 | 1.93 | 2.04 | 2.08 | 2.35 | 1.93 | 2.35 |
| OQ61-052 | 4 | 1.98 | 2.19 | 2.33 | 2.24 | 1.98 | 2.33 | OQ61-148 | 2 | 2.42 | 2.23 | 1.85 | 2.51 | 1.85 | 2.51 |
| OQ61-053 | 1 | 2.61 | 2.52 | 2.83 | 2.72 | 2.52 | 2.83 | OQ61-149 | 1 | 2.48 | 2.3 | 2.64 | 2.84 | 2.3 | 2.84 |
| OQ61-054 | 2 | 2.67 | 2.45 | 2.31 | 2.4 | 2.31 | 2.67 | OQ61-150 | 2 | 1.72 | 1.82 | 1.83 | 1.53 | 1.53 | 1.83 |
| OQ61-055 | 3 | 2 | 1.84 | 2.14 | 1.88 | 1.84 | 2.14 | OQ61-151 | 1 | 2.32 | 2.63 | 2.41 | 2.34 | 2.32 | 2.63 |
| OQ61-056 | 4 | 2.67 | 2.42 | 2.68 | 2.44 | 2.42 | 2.68 | OQ61-152 | 2 | 2.3 | 2.24 | 2.12 | 2.35 | 2.12 | 2.35 |
| OQ61-057 | 1 | 2.42 | 1.98 | 2.43 | 2.57 | 1.98 | 2.57 | OQ61-153 | 1 | 2.35 | 2.49 | 2.44 | 2.27 | 2.27 | 2.49 |
| OQ61-058 | 2 | 2.66 | 2.39 | 2.44 | 2.56 | 2.39 | 2.66 | OQ61-154 | 2 | 2.92 | 2.34 | 2.93 | 2.58 | 2.34 | 2.93 |
| OQ61-059 | 3 | 2.58 | 2.49 | 2.52 | 2.57 | 2.49 | 2.58 | OQ61-155 | 1 | 2.04 | 1.99 | 1.79 | 1.79 | 1.79 | 2.04 |
| OQ61-060 | 4 | 2.31 | 2.03 | 2.32 | 2.29 | 2.03 | 2.32 | OQ61-156 | 2 | 1.61 | 1.88 | 1.64 | 1.93 | 1.61 | 1.93 |
| OQ61-061 | 1 | 2.49 | 2.5 | 2.61 | 2.38 | 2.38 | 2.61 | OQ61-157 | 1 | 2.56 | 2.67 | 2.46 | 2.58 | 2.46 | 2.67 |
| OQ61-062 | 2 | 2.63 | 2.37 | 2.43 | 2.45 | 2.37 | 2.63 | OQ61-158 | 2 | 2.23 | 1.95 | 1.78 | 2.03 | 1.78 | 2.23 |
| OQ61-063 | 3 | 2.29 | 1.78 | 2.32 | 2.28 | 1.78 | 2.32 | OQ61-159 | 1 | 2.41 | 1.96 | 2.14 | 1.75 | 1.75 | 2.41 |
| OQ61-064 | 4 | 2.82 | 2.86 | 3.08 | 3.02 | 2.82 | 3.08 | OQ61-160 | 2 | 2.37 | 2.13 | 2.13 | 2.26 | 2.13 | 2.37 |
| Lowest and Highest are the one result per tray (SOP 5.2). OQ61-150: W strip recut after a grip slip; the value is the recorded repeat. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Anderson-Darling normality check on the OQ trays (SOP 5.4.2: p of 0.05 or more is acceptable) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TL-118 lowest |   |   | TL-118 highest |   |   |   |   | TL-121 lowest |   |   | TL-121 highest |   |   |   |
| i | Sorted | F(z) | Term | Sorted | F(z) | Term |   |   | Sorted | F(z) | Term | Sorted | F(z) | Term |   |
| 1 | 1.74 | 0.0619 | -6.5821 | 2.14 | 0.0419 | -7.5083 |   |   | 1.53 | 0.0469 | -5.8807 | 1.83 | 0.034 | -6.5173 |   |
| 2 | 1.78 | 0.0796 | -13.2163 | 2.22 | 0.0818 | -13.8557 |   |   | 1.61 | 0.0768 | -14.2699 | 1.93 | 0.0627 | -15.8047 |   |
| 3 | 1.84 | 0.113 | -19.5351 | 2.32 | 0.1654 | -15.1147 |   |   | 1.75 | 0.1608 | -17.4192 | 2.04 | 0.1129 | -21.1138 |   |
| 4 | 1.98 | 0.2263 | -20.2764 | 2.32 | 0.1654 | -20.8204 |   |   | 1.78 | 0.1846 | -23.112 | 2.23 | 0.256 | -18.855 |   |
| 5 | 1.98 | 0.2263 | -24.9629 | 2.33 | 0.1761 | -25.7807 |   |   | 1.79 | 0.193 | -28.5438 | 2.35 | 0.3801 | -20.0426 |   |
| 6 | 2.03 | 0.2786 | -27.7889 | 2.57 | 0.5314 | -17.8829 |   |   | 1.85 | 0.2482 | -31.2126 | 2.35 | 0.3801 | -23.7425 |   |
| 7 | 2.06 | 0.3126 | -30.8433 | 2.58 | 0.5481 | -19.6493 |   |   | 1.93 | 0.3331 | -31.5228 | 2.37 | 0.4026 | -22.6364 |   |
| 8 | 2.23 | 0.5278 | -24.508 | 2.59 | 0.5647 | -21.0478 |   |   | 2.12 | 0.5633 | -21.4626 | 2.41 | 0.4484 | -23.727 |   |
| 9 | 2.31 | 0.6302 | -20.605 | 2.59 | 0.5647 | -23.8542 |   |   | 2.13 | 0.5755 | -23.477 | 2.49 | 0.5415 | -20.5428 |   |
| 10 | 2.37 | 0.7018 | -13.8521 | 2.61 | 0.5976 | -24.8752 |   |   | 2.27 | 0.7343 | -13.5639 | 2.51 | 0.5646 | -20.6499 |   |
| 11 | 2.38 | 0.713 | -13.9614 | 2.63 | 0.6297 | -25.6309 |   |   | 2.3 | 0.764 | -11.6434 | 2.63 | 0.6961 | -17.6498 |   |
| 12 | 2.39 | 0.7241 | -13.3257 | 2.66 | 0.6763 | -13.4522 |   |   | 2.32 | 0.7827 | -10.5671 | 2.65 | 0.7163 | -18.6751 |   |
| 13 | 2.42 | 0.756 | -13.4059 | 2.67 | 0.6912 | -13.7533 |   |   | 2.34 | 0.8005 | -10.6636 | 2.67 | 0.7357 | -15.0633 |   |
| 14 | 2.49 | 0.8221 | -8.526 | 2.68 | 0.7059 | -14.2872 |   |   | 2.35 | 0.8091 | -10.4514 | 2.84 | 0.8702 | -6.9894 |   |
| 15 | 2.52 | 0.8466 | -7.2348 | 2.83 | 0.8794 | -6.202 |   |   | 2.46 | 0.8881 | -5.7585 | 2.93 | 0.9178 | -4.365 |   |
| 16 | 2.82 | 0.9776 | -2.6821 | 3.08 | 0.9869 | -1.735 |   |   | 2.57 | 0.9405 | -3.3921 | 3.04 | 0.9565 | -2.4498 |   |
| A² |   |   | 0.3316 |   |   | 0.5906 |   |   |   |   | 0.4338 |   |   | 0.1765 |   |
| A\*² |   |   | 0.3501 |   |   | 0.6235 |   |   |   |   | 0.4579 |   |   | 0.1864 |   |
| p |   |   | 0.4726 |   |   | 0.1045 |   |   |   |   | 0.2642 |   |   | 0.9054 |   |
| Term = (2i − 1)·\[ln F(i) + ln(1 − F(17 − i))\].   A² = −n − Σ Term / n.   A\*² = A²·(1 + 0.75/n + 2.25/n²), p from the D'Agostino and Stephens formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pull schedule**

| Pull schedule, all six runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From S. Dubois, run schedule issued 01/09/2026. Blue = from his schedule. Black = formula. Cycle 1 is the first cycle after set-up approval. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Run data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Tool | Kit | Date | Shift | Operator | Start | Cycle time (s) | Trays per cycle | Cycles | Stop after cycle | Stop (min) | Reason for stop | Tray lot | Lid lot(s) |
| A1 | TL-118 | KT-2210 | 2026-01-26 | 1st | I. Jimenez | 07:00 | 24 | 4 | 638 | 375 | 30 | Meal break | TR0554-25K12 | LD0554-5317 |
| A2 | TL-118 | KT-2210 | 2026-01-27 | 2nd | G. Reyes | 15:30 | 24 | 4 | 638 | 450 | 30 | Meal break | TR0554-25L03 | LD0554-5322 |
| A3 | TL-118 | KT-2210 | 2026-01-28 | 1st | R. Patterson | 07:00 | 24 | 4 | 638 | 225 | 25 | Lid lot change | TR0554-25L09 | LD0554-5322, then LD0554-5340 |
| B1 | TL-121 | KT-3140 | 2026-01-29 | 1st | I. Jimenez | 07:00 | 30 | 2 | 575 | 360 | 30 | Meal break | TR0975-25K07 | LD0975-5309 |
| B2 | TL-121 | KT-3140 | 2026-01-30 | 2nd | G. Reyes | 15:30 | 30 | 2 | 575 | 345 | 30 | Meal break | TR0975-25L02 | LD0975-5315 |
| B3 | TL-121 | KT-3140 | 2026-02-02 | 1st | R. Patterson | 07:00 | 30 | 2 | 575 | 200 | 25 | Lid lot change | TR0975-25L11 | LD0975-5315, then LD0975-5338 |
| 2. Pulls, in the order they come up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Pull | Point in run | Date | Cycles in pull | Cycles | First cycle | Last cycle | Trays | First tray out | Last tray out | Restart pull? | Lid lot | Bag mark |   |
| A1 | P1 | Start | 2026-01-26 | 8 | 1 to 8 | 1 | 8 | 32 | 07:00 | 07:03 |   | LD0554-5317 | PQ-26-003-A1-P1 |   |
| A1 | P2 | Middle | 2026-01-26 | 8 | 316 to 323 | 316 | 323 | 32 | 09:06 | 09:09 |   | LD0554-5317 | PQ-26-003-A1-P2 |   |
| A1 | P3 | After restart | 2026-01-26 | 8 | 376 to 383 | 376 | 383 | 32 | 10:00 | 10:03 | Yes | LD0554-5317 | PQ-26-003-A1-P3 |   |
| A1 | P4 | End | 2026-01-26 | 8 | 631 to 638 | 631 | 638 | 32 | 11:42 | 11:45 |   | LD0554-5317 | PQ-26-003-A1-P4 |   |
| A2 | P1 | Start | 2026-01-27 | 8 | 1 to 8 | 1 | 8 | 32 | 15:30 | 15:33 |   | LD0554-5322 | PQ-26-003-A2-P1 |   |
| A2 | P2 | Middle | 2026-01-27 | 8 | 316 to 323 | 316 | 323 | 32 | 17:36 | 17:39 |   | LD0554-5322 | PQ-26-003-A2-P2 |   |
| A2 | P3 | After restart | 2026-01-27 | 8 | 451 to 458 | 451 | 458 | 32 | 19:00 | 19:03 | Yes | LD0554-5322 | PQ-26-003-A2-P3 |   |
| A2 | P4 | End | 2026-01-27 | 8 | 631 to 638 | 631 | 638 | 32 | 20:12 | 20:15 |   | LD0554-5322 | PQ-26-003-A2-P4 |   |
| A3 | P1 | Start | 2026-01-28 | 8 | 1 to 8 | 1 | 8 | 32 | 07:00 | 07:03 |   | LD0554-5322 | PQ-26-003-A3-P1 |   |
| A3 | P2 | After restart | 2026-01-28 | 8 | 226 to 233 | 226 | 233 | 32 | 08:55 | 08:58 | Yes | LD0554-5340 | PQ-26-003-A3-P2 |   |
| A3 | P3 | Middle | 2026-01-28 | 8 | 316 to 323 | 316 | 323 | 32 | 09:31 | 09:34 |   | LD0554-5340 | PQ-26-003-A3-P3 |   |
| A3 | P4 | End | 2026-01-28 | 8 | 631 to 638 | 631 | 638 | 32 | 11:37 | 11:40 |   | LD0554-5340 | PQ-26-003-A3-P4 |   |
| B1 | P1 | Start | 2026-01-29 | 18 | 1 to 18 | 1 | 18 | 36 | 07:00 | 07:09 |   | LD0975-5309 | PQ-26-003-B1-P1 |   |
| B1 | P2 | Middle | 2026-01-29 | 18 | 279 to 296 | 279 | 296 | 36 | 09:19 | 09:28 |   | LD0975-5309 | PQ-26-003-B1-P2 |   |
| B1 | P3 | After restart | 2026-01-29 | 18 | 361 to 378 | 361 | 378 | 36 | 10:30 | 10:39 | Yes | LD0975-5309 | PQ-26-003-B1-P3 |   |
| B1 | P4 | End | 2026-01-29 | 18 | 558 to 575 | 558 | 575 | 36 | 12:09 | 12:17 |   | LD0975-5309 | PQ-26-003-B1-P4 |   |
| B2 | P1 | Start | 2026-01-30 | 18 | 1 to 18 | 1 | 18 | 36 | 15:30 | 15:39 |   | LD0975-5315 | PQ-26-003-B2-P1 |   |
| B2 | P2 | Middle | 2026-01-30 | 18 | 279 to 296 | 279 | 296 | 36 | 17:49 | 17:58 |   | LD0975-5315 | PQ-26-003-B2-P2 |   |
| B2 | P3 | After restart | 2026-01-30 | 18 | 346 to 363 | 346 | 363 | 36 | 18:53 | 19:01 | Yes | LD0975-5315 | PQ-26-003-B2-P3 |   |
| B2 | P4 | End | 2026-01-30 | 18 | 558 to 575 | 558 | 575 | 36 | 20:39 | 20:47 |   | LD0975-5315 | PQ-26-003-B2-P4 |   |
| B3 | P1 | Start | 2026-02-02 | 18 | 1 to 18 | 1 | 18 | 36 | 07:00 | 07:09 |   | LD0975-5315 | PQ-26-003-B3-P1 |   |
| B3 | P2 | After restart | 2026-02-02 | 18 | 201 to 218 | 201 | 218 | 36 | 09:05 | 09:14 | Yes | LD0975-5338 | PQ-26-003-B3-P2 |   |
| B3 | P3 | Middle | 2026-02-02 | 18 | 279 to 296 | 279 | 296 | 36 | 09:44 | 09:53 |   | LD0975-5338 | PQ-26-003-B3-P3 |   |
| B3 | P4 | End | 2026-02-02 | 18 | 558 to 575 | 558 | 575 | 36 | 12:04 | 12:12 |   | LD0975-5338 | PQ-26-003-B3-P4 |   |
| Times assume the run starts on time with no unplanned stops. Change Start in section 1 and the times here and on the pull sheets follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In A3 and B3 the stop comes before the middle, so the restart pull is P2 and the middle pull is P3. In these two runs the restart pull is also the first of the new lid lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pull A1**

| Pull sheet, run A1 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-118, KT-2210.  Mon 01/26/2026, 1st shift, start 7:00 AM.  Operator I. Jimenez.  Tray lot TR0554-25K12. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, all 4 cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 8 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 8   About 7:00 AM to 7:03 AM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A1-P1.   Lid lot LD0554-5317.   Next pull: P2, cycle 316, about 9:06 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A1-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C3-01 | 1 | C3 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C4-01 | 1 | C4 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C3-02 | 2 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C4-02 | 2 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A1-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C3-03 | 3 | C3 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C4-03 | 3 | C4 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C3-04 | 4 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C4-04 | 4 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A1-P1-C1-05 | 5 | C1 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C2-05 | 5 | C2 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C3-05 | 5 | C3 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C4-05 | 5 | C4 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C3-06 | 6 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C4-06 | 6 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C3-07 | 7 | C3 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C4-07 | 7 | C4 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A1-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A1-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A1-P1-C3-08 | 8 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A1-P1-C4-08 | 8 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| Trays bagged: \_\_\_\_\_\_ of 32      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   MIDDLE OF RUN   Cycles 316 to 323   About 9:06 AM to 9:09 AM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A1-P2.   Lid lot LD0554-5317.   Next pull: P3, cycle 376, about 10:00 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A1-P2-C1-01 | 316 | C1 | Seal strength TM-031 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C2-01 | 316 | C2 | Seal strength TM-031 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C3-01 | 316 | C3 | Seal strength TM-031 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C4-01 | 316 | C4 | Seal strength TM-031 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C1-02 | 317 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C2-02 | 317 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C3-02 | 317 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C4-02 | 317 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-A1-P2-C1-03 | 318 | C1 | Peel opening TM-046 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C2-03 | 318 | C2 | Peel opening TM-046 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C3-03 | 318 | C3 | Peel opening TM-046 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C4-03 | 318 | C4 | Peel opening TM-046 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C1-04 | 319 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C2-04 | 319 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:07 |   |
| ☐ | PQ-26-003-A1-P2-C3-04 | 319 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:07 |   |

… (90 more rows in the original file)

**Sheet: Pull A2**

| Pull sheet, run A2 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-118, KT-2210.  Tue 01/27/2026, 2nd shift, start 3:30 PM.  Operator G. Reyes.  Tray lot TR0554-25L03. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, all 4 cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 8 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 8   About 3:30 PM to 3:33 PM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A2-P1.   Lid lot LD0554-5322.   Next pull: P2, cycle 316, about 5:36 PM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A2-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C3-01 | 1 | C3 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C4-01 | 1 | C4 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C3-02 | 2 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C4-02 | 2 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:30 |   |
| ☐ | PQ-26-003-A2-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C3-03 | 3 | C3 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C4-03 | 3 | C4 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C3-04 | 4 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C4-04 | 4 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-A2-P1-C1-05 | 5 | C1 | SPARE. Hold, do not test | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C2-05 | 5 | C2 | SPARE. Hold, do not test | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C3-05 | 5 | C3 | SPARE. Hold, do not test | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C4-05 | 5 | C4 | SPARE. Hold, do not test | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C3-06 | 6 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C4-06 | 6 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C3-07 | 7 | C3 | Peel opening TM-046 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C4-07 | 7 | C4 | Peel opening TM-046 | 15:32 |   |
| ☐ | PQ-26-003-A2-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| ☐ | PQ-26-003-A2-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| ☐ | PQ-26-003-A2-P1-C3-08 | 8 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| ☐ | PQ-26-003-A2-P1-C4-08 | 8 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| Trays bagged: \_\_\_\_\_\_ of 32      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   MIDDLE OF RUN   Cycles 316 to 323   About 5:36 PM to 5:39 PM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A2-P2.   Lid lot LD0554-5322.   Next pull: P3, cycle 451, about 7:00 PM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A2-P2-C1-01 | 316 | C1 | Seal strength TM-031 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C2-01 | 316 | C2 | Seal strength TM-031 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C3-01 | 316 | C3 | Seal strength TM-031 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C4-01 | 316 | C4 | Seal strength TM-031 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C1-02 | 317 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C2-02 | 317 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C3-02 | 317 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C4-02 | 317 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:36 |   |
| ☐ | PQ-26-003-A2-P2-C1-03 | 318 | C1 | Peel opening TM-046 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C2-03 | 318 | C2 | Peel opening TM-046 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C3-03 | 318 | C3 | Peel opening TM-046 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C4-03 | 318 | C4 | Peel opening TM-046 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C1-04 | 319 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C2-04 | 319 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:37 |   |
| ☐ | PQ-26-003-A2-P2-C3-04 | 319 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:37 |   |

… (90 more rows in the original file)

**Sheet: Pull A3**

| Pull sheet, run A3 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-118, KT-2210.  Wed 01/28/2026, 1st shift, start 7:00 AM.  Operator R. Patterson.  Tray lot TR0554-25L09. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, all 4 cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 8 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 8   About 7:00 AM to 7:03 AM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A3-P1.   Lid lot LD0554-5322.   Next pull: P2, cycle 226, about 8:55 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A3-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C3-01 | 1 | C3 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C4-01 | 1 | C4 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C3-02 | 2 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C4-02 | 2 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:00 |   |
| ☐ | PQ-26-003-A3-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C3-03 | 3 | C3 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C4-03 | 3 | C4 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C3-04 | 4 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C4-04 | 4 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-A3-P1-C1-05 | 5 | C1 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C2-05 | 5 | C2 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C3-05 | 5 | C3 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C4-05 | 5 | C4 | SPARE. Hold, do not test | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C3-06 | 6 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C4-06 | 6 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C3-07 | 7 | C3 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C4-07 | 7 | C4 | Peel opening TM-046 | 07:02 |   |
| ☐ | PQ-26-003-A3-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A3-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A3-P1-C3-08 | 8 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-A3-P1-C4-08 | 8 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| Trays bagged: \_\_\_\_\_\_ of 32      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   FIRST CYCLES AFTER RESTART   Cycles 226 to 233   About 8:55 AM to 8:58 AM   32 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-A3-P2.   Lid lot LD0554-5340.   Next pull: P3, cycle 316, about 9:31 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-A3-P2-C1-01 | 226 | C1 | Seal strength TM-031 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C2-01 | 226 | C2 | Seal strength TM-031 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C3-01 | 226 | C3 | Seal strength TM-031 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C4-01 | 226 | C4 | Seal strength TM-031 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C1-02 | 227 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C2-02 | 227 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C3-02 | 227 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C4-02 | 227 | C4 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:55 |   |
| ☐ | PQ-26-003-A3-P2-C1-03 | 228 | C1 | Peel opening TM-046 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C2-03 | 228 | C2 | Peel opening TM-046 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C3-03 | 228 | C3 | Peel opening TM-046 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C4-03 | 228 | C4 | Peel opening TM-046 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C1-04 | 229 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C2-04 | 229 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:56 |   |
| ☐ | PQ-26-003-A3-P2-C3-04 | 229 | C3 | Visual TM-029 → Width TM-044 → Dye TM-034 | 08:56 |   |

… (90 more rows in the original file)

**Sheet: Pull B1**

| Pull sheet, run B1 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-121, KT-3140.  Thu 01/29/2026, 1st shift, start 7:00 AM.  Operator I. Jimenez.  Tray lot TR0975-25K07. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, both cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 18 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 18   About 7:00 AM to 7:09 AM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B1-P1.   Lid lot LD0975-5309.   Next pull: P2, cycle 279, about 9:19 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B1-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-B1-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-B1-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-B1-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-B1-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-B1-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-B1-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-B1-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-B1-P1-C1-05 | 5 | C1 | Seal strength TM-031 | 07:02 |   |
| ☐ | PQ-26-003-B1-P1-C2-05 | 5 | C2 | Seal strength TM-031 | 07:02 |   |
| ☐ | PQ-26-003-B1-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-B1-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-B1-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 07:03 |   |
| ☐ | PQ-26-003-B1-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 07:03 |   |
| ☐ | PQ-26-003-B1-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:04 |   |
| ☐ | PQ-26-003-B1-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:04 |   |
| ☐ | PQ-26-003-B1-P1-C1-09 | 9 | C1 | Seal strength TM-031 | 07:04 |   |
| ☐ | PQ-26-003-B1-P1-C2-09 | 9 | C2 | Seal strength TM-031 | 07:04 |   |
| ☐ | PQ-26-003-B1-P1-C1-10 | 10 | C1 | SPARE. Hold, do not test | 07:05 |   |
| ☐ | PQ-26-003-B1-P1-C2-10 | 10 | C2 | SPARE. Hold, do not test | 07:05 |   |
| ☐ | PQ-26-003-B1-P1-C1-11 | 11 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:05 |   |
| ☐ | PQ-26-003-B1-P1-C2-11 | 11 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:05 |   |
| ☐ | PQ-26-003-B1-P1-C1-12 | 12 | C1 | Peel opening TM-046 | 07:06 |   |
| ☐ | PQ-26-003-B1-P1-C2-12 | 12 | C2 | Peel opening TM-046 | 07:06 |   |
| ☐ | PQ-26-003-B1-P1-C1-13 | 13 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:06 |   |
| ☐ | PQ-26-003-B1-P1-C2-13 | 13 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:06 |   |
| ☐ | PQ-26-003-B1-P1-C1-14 | 14 | C1 | Seal strength TM-031 | 07:07 |   |
| ☐ | PQ-26-003-B1-P1-C2-14 | 14 | C2 | Seal strength TM-031 | 07:07 |   |
| ☐ | PQ-26-003-B1-P1-C1-15 | 15 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:07 |   |
| ☐ | PQ-26-003-B1-P1-C2-15 | 15 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:07 |   |
| ☐ | PQ-26-003-B1-P1-C1-16 | 16 | C1 | Peel opening TM-046 | 07:08 |   |
| ☐ | PQ-26-003-B1-P1-C2-16 | 16 | C2 | Peel opening TM-046 | 07:08 |   |
| ☐ | PQ-26-003-B1-P1-C1-17 | 17 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:08 |   |
| ☐ | PQ-26-003-B1-P1-C2-17 | 17 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:08 |   |
| ☐ | PQ-26-003-B1-P1-C1-18 | 18 | C1 | Seal strength TM-031 | 07:09 |   |
| ☐ | PQ-26-003-B1-P1-C2-18 | 18 | C2 | Seal strength TM-031 | 07:09 |   |
| Trays bagged: \_\_\_\_\_\_ of 36      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   MIDDLE OF RUN   Cycles 279 to 296   About 9:19 AM to 9:28 AM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B1-P2.   Lid lot LD0975-5309.   Next pull: P3, cycle 361, about 10:30 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B1-P2-C1-01 | 279 | C1 | Seal strength TM-031 | 09:19 |   |
| ☐ | PQ-26-003-B1-P2-C2-01 | 279 | C2 | Seal strength TM-031 | 09:19 |   |
| ☐ | PQ-26-003-B1-P2-C1-02 | 280 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:20 |   |
| ☐ | PQ-26-003-B1-P2-C2-02 | 280 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:20 |   |
| ☐ | PQ-26-003-B1-P2-C1-03 | 281 | C1 | Peel opening TM-046 | 09:20 |   |
| ☐ | PQ-26-003-B1-P2-C2-03 | 281 | C2 | Peel opening TM-046 | 09:20 |   |
| ☐ | PQ-26-003-B1-P2-C1-04 | 282 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:21 |   |
| ☐ | PQ-26-003-B1-P2-C2-04 | 282 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:21 |   |
| ☐ | PQ-26-003-B1-P2-C1-05 | 283 | C1 | Seal strength TM-031 | 09:21 |   |
| ☐ | PQ-26-003-B1-P2-C2-05 | 283 | C2 | Seal strength TM-031 | 09:21 |   |
| ☐ | PQ-26-003-B1-P2-C1-06 | 284 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:22 |   |

… (106 more rows in the original file)

**Sheet: Pull B2**

| Pull sheet, run B2 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-121, KT-3140.  Fri 01/30/2026, 2nd shift, start 3:30 PM.  Operator G. Reyes.  Tray lot TR0975-25L02. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, both cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 18 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 18   About 3:30 PM to 3:39 PM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B2-P1.   Lid lot LD0975-5315.   Next pull: P2, cycle 279, about 5:49 PM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B2-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-B2-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 15:30 |   |
| ☐ | PQ-26-003-B2-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-B2-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:31 |   |
| ☐ | PQ-26-003-B2-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-B2-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 15:31 |   |
| ☐ | PQ-26-003-B2-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-B2-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:32 |   |
| ☐ | PQ-26-003-B2-P1-C1-05 | 5 | C1 | Seal strength TM-031 | 15:32 |   |
| ☐ | PQ-26-003-B2-P1-C2-05 | 5 | C2 | Seal strength TM-031 | 15:32 |   |
| ☐ | PQ-26-003-B2-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| ☐ | PQ-26-003-B2-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:33 |   |
| ☐ | PQ-26-003-B2-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 15:33 |   |
| ☐ | PQ-26-003-B2-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 15:33 |   |
| ☐ | PQ-26-003-B2-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:34 |   |
| ☐ | PQ-26-003-B2-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:34 |   |
| ☐ | PQ-26-003-B2-P1-C1-09 | 9 | C1 | Seal strength TM-031 | 15:34 |   |
| ☐ | PQ-26-003-B2-P1-C2-09 | 9 | C2 | Seal strength TM-031 | 15:34 |   |
| ☐ | PQ-26-003-B2-P1-C1-10 | 10 | C1 | SPARE. Hold, do not test | 15:35 |   |
| ☐ | PQ-26-003-B2-P1-C2-10 | 10 | C2 | SPARE. Hold, do not test | 15:35 |   |
| ☐ | PQ-26-003-B2-P1-C1-11 | 11 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:35 |   |
| ☐ | PQ-26-003-B2-P1-C2-11 | 11 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:35 |   |
| ☐ | PQ-26-003-B2-P1-C1-12 | 12 | C1 | Peel opening TM-046 | 15:36 |   |
| ☐ | PQ-26-003-B2-P1-C2-12 | 12 | C2 | Peel opening TM-046 | 15:36 |   |
| ☐ | PQ-26-003-B2-P1-C1-13 | 13 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:36 |   |
| ☐ | PQ-26-003-B2-P1-C2-13 | 13 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:36 |   |
| ☐ | PQ-26-003-B2-P1-C1-14 | 14 | C1 | Seal strength TM-031 | 15:37 |   |
| ☐ | PQ-26-003-B2-P1-C2-14 | 14 | C2 | Seal strength TM-031 | 15:37 |   |
| ☐ | PQ-26-003-B2-P1-C1-15 | 15 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:37 |   |
| ☐ | PQ-26-003-B2-P1-C2-15 | 15 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:37 |   |
| ☐ | PQ-26-003-B2-P1-C1-16 | 16 | C1 | Peel opening TM-046 | 15:38 |   |
| ☐ | PQ-26-003-B2-P1-C2-16 | 16 | C2 | Peel opening TM-046 | 15:38 |   |
| ☐ | PQ-26-003-B2-P1-C1-17 | 17 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:38 |   |
| ☐ | PQ-26-003-B2-P1-C2-17 | 17 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 15:38 |   |
| ☐ | PQ-26-003-B2-P1-C1-18 | 18 | C1 | Seal strength TM-031 | 15:39 |   |
| ☐ | PQ-26-003-B2-P1-C2-18 | 18 | C2 | Seal strength TM-031 | 15:39 |   |
| Trays bagged: \_\_\_\_\_\_ of 36      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   MIDDLE OF RUN   Cycles 279 to 296   About 5:49 PM to 5:58 PM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B2-P2.   Lid lot LD0975-5315.   Next pull: P3, cycle 346, about 6:53 PM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B2-P2-C1-01 | 279 | C1 | Seal strength TM-031 | 17:49 |   |
| ☐ | PQ-26-003-B2-P2-C2-01 | 279 | C2 | Seal strength TM-031 | 17:49 |   |
| ☐ | PQ-26-003-B2-P2-C1-02 | 280 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:50 |   |
| ☐ | PQ-26-003-B2-P2-C2-02 | 280 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:50 |   |
| ☐ | PQ-26-003-B2-P2-C1-03 | 281 | C1 | Peel opening TM-046 | 17:50 |   |
| ☐ | PQ-26-003-B2-P2-C2-03 | 281 | C2 | Peel opening TM-046 | 17:50 |   |
| ☐ | PQ-26-003-B2-P2-C1-04 | 282 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:51 |   |
| ☐ | PQ-26-003-B2-P2-C2-04 | 282 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:51 |   |
| ☐ | PQ-26-003-B2-P2-C1-05 | 283 | C1 | Seal strength TM-031 | 17:51 |   |
| ☐ | PQ-26-003-B2-P2-C2-05 | 283 | C2 | Seal strength TM-031 | 17:51 |   |
| ☐ | PQ-26-003-B2-P2-C1-06 | 284 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 17:52 |   |

… (106 more rows in the original file)

**Sheet: Pull B3**

| Pull sheet, run B3 |   |   |   |   |   | PQ-26-003 Attachment B |
|---|---|---|---|---|---|---|
| TL-121, KT-3140.  Mon 02/02/2026, 1st shift, start 7:00 AM.  Operator R. Patterson.  Tray lot TR0975-25L11. |   |   |   |   |   |   |
| 1. Go by the cycle counter. Take every tray from every cycle listed, both cavities. Do not skip, swap or pick trays by how they look. |   |   |   |   |   |   |
| 2. Write the sample number on the tray base, not on the lid or the seal. Bag each pull on its own and mark the bag. |   |   |   |   |   |   |
| 3. If the line stops at a different cycle, the restart pull is the first 18 cycles after it really restarts. Write the real cycle in Notes. |   |   |   |   |   |   |
| 4. Tray dropped, damaged or missed, or an unplanned stop: write it in Notes and call Validation. Do not put another tray in its place. |   |   |   |   |   |   |
| P1   FIRST CYCLES OF RUN   Cycles 1 to 18   About 7:00 AM to 7:09 AM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B3-P1.   Lid lot LD0975-5315.   Next pull: P2, cycle 201, about 9:05 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B3-P1-C1-01 | 1 | C1 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-B3-P1-C2-01 | 1 | C2 | Seal strength TM-031 | 07:00 |   |
| ☐ | PQ-26-003-B3-P1-C1-02 | 2 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-B3-P1-C2-02 | 2 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:01 |   |
| ☐ | PQ-26-003-B3-P1-C1-03 | 3 | C1 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-B3-P1-C2-03 | 3 | C2 | Peel opening TM-046 | 07:01 |   |
| ☐ | PQ-26-003-B3-P1-C1-04 | 4 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-B3-P1-C2-04 | 4 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:02 |   |
| ☐ | PQ-26-003-B3-P1-C1-05 | 5 | C1 | Seal strength TM-031 | 07:02 |   |
| ☐ | PQ-26-003-B3-P1-C2-05 | 5 | C2 | Seal strength TM-031 | 07:02 |   |
| ☐ | PQ-26-003-B3-P1-C1-06 | 6 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-B3-P1-C2-06 | 6 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:03 |   |
| ☐ | PQ-26-003-B3-P1-C1-07 | 7 | C1 | Peel opening TM-046 | 07:03 |   |
| ☐ | PQ-26-003-B3-P1-C2-07 | 7 | C2 | Peel opening TM-046 | 07:03 |   |
| ☐ | PQ-26-003-B3-P1-C1-08 | 8 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:04 |   |
| ☐ | PQ-26-003-B3-P1-C2-08 | 8 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:04 |   |
| ☐ | PQ-26-003-B3-P1-C1-09 | 9 | C1 | Seal strength TM-031 | 07:04 |   |
| ☐ | PQ-26-003-B3-P1-C2-09 | 9 | C2 | Seal strength TM-031 | 07:04 |   |
| ☐ | PQ-26-003-B3-P1-C1-10 | 10 | C1 | SPARE. Hold, do not test | 07:05 |   |
| ☐ | PQ-26-003-B3-P1-C2-10 | 10 | C2 | SPARE. Hold, do not test | 07:05 |   |
| ☐ | PQ-26-003-B3-P1-C1-11 | 11 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:05 |   |
| ☐ | PQ-26-003-B3-P1-C2-11 | 11 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:05 |   |
| ☐ | PQ-26-003-B3-P1-C1-12 | 12 | C1 | Peel opening TM-046 | 07:06 |   |
| ☐ | PQ-26-003-B3-P1-C2-12 | 12 | C2 | Peel opening TM-046 | 07:06 |   |
| ☐ | PQ-26-003-B3-P1-C1-13 | 13 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:06 |   |
| ☐ | PQ-26-003-B3-P1-C2-13 | 13 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:06 |   |
| ☐ | PQ-26-003-B3-P1-C1-14 | 14 | C1 | Seal strength TM-031 | 07:07 |   |
| ☐ | PQ-26-003-B3-P1-C2-14 | 14 | C2 | Seal strength TM-031 | 07:07 |   |
| ☐ | PQ-26-003-B3-P1-C1-15 | 15 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:07 |   |
| ☐ | PQ-26-003-B3-P1-C2-15 | 15 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:07 |   |
| ☐ | PQ-26-003-B3-P1-C1-16 | 16 | C1 | Peel opening TM-046 | 07:08 |   |
| ☐ | PQ-26-003-B3-P1-C2-16 | 16 | C2 | Peel opening TM-046 | 07:08 |   |
| ☐ | PQ-26-003-B3-P1-C1-17 | 17 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:08 |   |
| ☐ | PQ-26-003-B3-P1-C2-17 | 17 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 07:08 |   |
| ☐ | PQ-26-003-B3-P1-C1-18 | 18 | C1 | Seal strength TM-031 | 07:09 |   |
| ☐ | PQ-26-003-B3-P1-C2-18 | 18 | C2 | Seal strength TM-031 | 07:09 |   |
| Trays bagged: \_\_\_\_\_\_ of 36      Operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| P2   FIRST CYCLES AFTER RESTART   Cycles 201 to 218   About 9:05 AM to 9:14 AM   36 trays |   |   |   |   |   |   |
| Bag mark: PQ-26-003-B3-P2.   Lid lot LD0975-5338.   Next pull: P3, cycle 279, about 9:44 AM. |   |   |   |   |   |   |
| Pulled | Sample number | Cycle | Cavity | Goes to | About | Notes |
| ☐ | PQ-26-003-B3-P2-C1-01 | 201 | C1 | Seal strength TM-031 | 09:05 |   |
| ☐ | PQ-26-003-B3-P2-C2-01 | 201 | C2 | Seal strength TM-031 | 09:05 |   |
| ☐ | PQ-26-003-B3-P2-C1-02 | 202 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-B3-P2-C2-02 | 202 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:06 |   |
| ☐ | PQ-26-003-B3-P2-C1-03 | 203 | C1 | Peel opening TM-046 | 09:06 |   |
| ☐ | PQ-26-003-B3-P2-C2-03 | 203 | C2 | Peel opening TM-046 | 09:06 |   |
| ☐ | PQ-26-003-B3-P2-C1-04 | 204 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:07 |   |
| ☐ | PQ-26-003-B3-P2-C2-04 | 204 | C2 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:07 |   |
| ☐ | PQ-26-003-B3-P2-C1-05 | 205 | C1 | Seal strength TM-031 | 09:07 |   |
| ☐ | PQ-26-003-B3-P2-C2-05 | 205 | C2 | Seal strength TM-031 | 09:07 |   |
| ☐ | PQ-26-003-B3-P2-C1-06 | 206 | C1 | Visual TM-029 → Width TM-044 → Dye TM-034 | 09:08 |   |

… (106 more rows in the original file)

**Sheet: Lab hours**

| Lab hours by run and fit to 03/06/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Bench times from A. Tran, methods list updated 01/06/2026. Blue = typed from a source document. Black = formula. |   |   |   |   |   |   |   |   |   |
| 1. Result |   |   |   |   |   |   |   |   |   |
| Case | Bench hours | Hours open to 03/06 | Testing done | Working days left before 03/06 |   |   |   |   |   |
| Plan as written | 77.2 | 108 | 2026-02-27 | 5 |   |   |   |   |   |
| Plan, lab closed 02/16 | 77.2 | 102 | 2026-03-02 | 4 |   |   |   |   |   |
| Plan, every spare used for seal strength | 89.2 | 108 | 2026-03-03 | 3 |   |   |   |   |   |
| 32 and 48 strength trays (Rules 5.1) | 89.2 | 108 | 2026-03-03 | 3 |   |   |   |   |   |
| Every case finishes before the 03/06 due date. Bench hours cover set-up and testing only. The days left are for data entry, checking and any invalid-test paperwork. |   |   |   |   |   |   |   |   |   |
| Seal strength on a TL-121 run takes more than one bench day. Set-up is charged once per run per method, as on the methods list. |   |   |   |   |   |   |   |   |   |
| 2. Bench time for one run |   |   |   |   |   |   |   |   |   |
| Method | Set-up (min per run) | Min per unit | Units per tray | TL-118 trays | TL-121 trays | TL-118 min | TL-121 min |   |   |
| Visual, TM-029 | 0 | 1 | 1 | 64 | 64 | 64 | 64 |   |   |
| Seal width, TM-044 | 0 | 1 | 1 | 64 | 64 | 64 | 64 |   |   |
| Dye penetration, TM-034 | 30 | 4 | 1 | 64 | 64 | 286 | 286 |   |   |
| Seal strength, TM-031 (4 strips) | 30 | 2.5 | 4 | 16 | 40 | 190 | 430 |   |   |
| Peel opening, TM-046 | 0 | 1.5 | 1 | 32 | 32 | 48 | 48 |   |   |
| Hours for one run |   |   |   |   |   | 10.8667 | 14.8667 |   |   |
| 3. Hours by run (hours, set-up included) |   |   |   |   |   |   |   |   |   |
| Run | Visual | Width | Dye | Strength | Peel | Total | Samples in lab | First day | Last day |
| A1 | 1.0667 | 1.0667 | 4.7667 | 3.1667 | 0.8 | 10.8667 | 2026-02-11 | 2026-02-11 | 2026-02-12 |
| A2 | 1.0667 | 1.0667 | 4.7667 | 3.1667 | 0.8 | 10.8667 | 2026-02-11 | 2026-02-12 | 2026-02-16 |
| A3 | 1.0667 | 1.0667 | 4.7667 | 3.1667 | 0.8 | 10.8667 | 2026-02-11 | 2026-02-16 | 2026-02-18 |
| B1 | 1.0667 | 1.0667 | 4.7667 | 7.1667 | 0.8 | 14.8667 | 2026-02-18 | 2026-02-18 | 2026-02-20 |
| B2 | 1.0667 | 1.0667 | 4.7667 | 7.1667 | 0.8 | 14.8667 | 2026-02-18 | 2026-02-20 | 2026-02-25 |
| B3 | 1.0667 | 1.0667 | 4.7667 | 7.1667 | 0.8 | 14.8667 | 2026-02-18 | 2026-02-25 | 2026-02-27 |
| All six runs | 6.4 | 6.4 | 28.6 | 31 | 4.8 | 77.2 |   |   |   |
| 4. Bench booking by day |   |   |   |   |   |   |   |   |   |
| Runs are tested one at a time in run order. Change Hours open (0 for a closed day) and the booking moves. |   |   |   |   |   |   |   |   |   |
| Working day | Hours open | Hours used | A1 | A2 | A3 | B1 | B2 | B3 | Open after |
| 2026-02-11 | 6 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-02-12 | 6 | 6 | 4.8667 | 1.1333 | 0 | 0 | 0 | 0 | 0 |
| 2026-02-13 | 6 | 6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 |
| 2026-02-16 | 6 | 6 | 0 | 3.7333 | 2.2667 | 0 | 0 | 0 | 0 |
| 2026-02-17 | 6 | 6 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |
| 2026-02-18 | 6 | 6 | 0 | 0 | 2.6 | 3.4 | 0 | 0 | 0 |
| 2026-02-19 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 0 | 0 |
| 2026-02-20 | 6 | 6 | 0 | 0 | 0 | 5.4667 | 0.5333 | 0 | 0 |
| 2026-02-23 | 6 | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| 2026-02-24 | 6 | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| 2026-02-25 | 6 | 6 | 0 | 0 | 0 | 0 | 2.3333 | 3.6667 | 0 |
| 2026-02-26 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| 2026-02-27 | 6 | 5.2 | 0 | 0 | 0 | 0 | 0 | 5.2 | 0.8 |
| 2026-03-02 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2026-03-03 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2026-03-04 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2026-03-05 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2026-03-06 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| Total | 108 | 77.2 | 10.8667 | 10.8667 | 10.8667 | 14.8667 | 14.8667 | 14.8667 | 30.8 |
| 02/16 is Presidents Day. It is counted as a working day because the lab list shows only weekends closed. |   |   |   |   |   |   |   |   |   |
