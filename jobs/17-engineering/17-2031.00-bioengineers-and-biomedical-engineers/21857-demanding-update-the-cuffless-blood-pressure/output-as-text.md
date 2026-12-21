# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Evidence\_Table\_LW-2026-02.xlsx

[Open the file](output/Evidence_Table_LW-2026-02.xlsx) · Excel workbook, 169 KB

**Sheet: Read me**

| Evidence table, cuffless blood pressure: Literature Watch LW-2026-02 |   |
|---|---|
| Companion workbook to the issue prepared for Arkansas Valley Health Partners. Literature to 31 January 2026. |   |
| How to follow a figure | Blue = typed in from a source document (all are on 'Source figures', with file, page and table). Green = pulled from another sheet. Black = calculated here by a live formula. Every figure we calculated and quote in the issue is listed on 'Figures in the issue' with its formula. |
| The common footing | All differences are systolic, in mmHg, device minus reference. CORVANE-ICU published reference minus device; its signs are reversed here. SDs are per reading unless stated. CORVANE-Rx published only the SD of participant averages; the per-reading SD was recalculated from its data file. |
| Why SD alone misleads | These devices start from a cuff reading typed in by the user. If pressure has not moved since then, a device that only repeats that cuff reading will look accurate. So each error is set beside the change in true pressure since calibration. |
| Error ratio | Total error ÷ total change. Total error = √(mean difference² + SD²). Total change = √(mean change² + SD of change²), which is exactly the error made by repeating the calibration reading. 1.0 = no better than the last cuff reading; below 1 = the device adds information; above 1 = worse. An SD-only … |
| Limits of the ratio | (1) When pressure hardly moves, measurement noise alone pushes the ratio towards 1, even for a good device: such a test is uninformative, not a failure. (2) When everyone moves the same way, the ratio can look good although one drug class reads too high and another too low: see CORVANE-Rx by drug. … |
| Ratio choice matters once | For CORVANE-Rx the SD-only ratio is 1.28 and the total-error ratio 0.66, because nearly everyone fell by a similar amount. Our conclusion rests on the bias within each drug group, not on either ratio. Elsewhere the two agree closely except within single Sonelle conditions and for the watch at night. |
| CORVANE-Rx analysis | Readings with signal quality below 0.60 are excluded at every visit, as in the paper. The calibration value is the mean of the remaining week 0 cuff readings. This reproduces the published Table 2 and Table 3 to 0.1 mmHg. The split by drug was not planned by the authors. Confidence intervals use … |
| Service projections | These apply published rates to Mr. Esposito's counts. They are planning estimates. Alert figures treat windows as independent, though one patient contributes many. |
| Knowledge from outside the file | The ISO 81060-2 share of readings required at 160 mmHg or above (5%) and the SD limit for participant averages (about 6.9 mmHg when the mean difference is near zero) are from the standard, which was not among the papers supplied. Please check them against a copy. No conclusion depends on them. |
| Not scored | The systematic review pools averages from other studies; TANGENT-BP compares outcomes of care. Neither gives device error against change in pressure. Each has its own sheet. |
| Sheet | What it holds |
| Evidence table | Studies side by side on the common footing. Start here. |
| Study details | Design, people, reference, version tested, funding, what the abstract claims and what we conclude. |
| Figures in the issue | Figures calculated for the issue, each with a live formula and the sheet it comes from. |
| CORVANE-Rx by drug | Re-analysis by drug class, with checks against the published tables. |
| Watch at rest | Why the VEYRA-STAT result could be matched by repeating the calibration reading. |
| Overnight | Night-time tracking, non-dipper screening, and your own results. |
| Hospital alerts | Alert rules from CORVANE-ICU applied to hospital at home. |
| Review re-pooled | The 14 studies in the systematic review, duplicates removed. |
| TANGENT-BP | Checks on the randomized trial. |
| Service counts | Cuff stock, ABPM capacity, patients affected. |
| Source figures | Every figure typed in from a source, with its location. |
| CORVANE-Rx data | The open data file, unaltered, with calculation columns added on the right. |

**Sheet: Evidence table**

| Evidence table: the studies on a common footing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Systolic, mmHg, device minus reference. ERROR RATIO: 1.0 = no better than repeating the last cuff reading; lower is better; above 1 = worse. It is informative only where pressure moved. Ranks cover the whole-study rows in block A. Method and limits: see Read me. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref. | Study and device (version) | Test condition | Did pressure move in the test? | People | Paired readings | Reference method | Mean difference, device − reference | SD of difference (per reading) | 95% limits, lower | 95% limits, upper | SD of participant averages | True change since calibration, mean | True change since calibration, SD | Total error | Total change (= error from repeating the calibration reading) |
| A. Whole-study results, calibrated devices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | SONELLE, ultrasound arm band (investigational) | All six conditions, laboratory | Yes: exercise, cold, sleep | 38 | 470 | Auscultation; exercise monitor; arm cuff | 1.5 | 8.7 | -15.552 | 18.552 | not given | 9.8 | 17.9 | 8.8284 | 20.4071 |
| 4 | CORVANE-ICU, chest patch (Corvane P1) | 24–72 h after major surgery | Yes: widely | 57 | 279120 | Radial arterial line, minute averages | 1.8 | 10.9 | -19.564 | 23.164 | not given | -3.1 | 18.6 | 11.0476 | 18.8566 |
| 3 | CORVANE-Rx, chest patch (Corvane P1) | Weeks 2–6 of new drug treatment, all drugs | Yes: treatment lowered it | 84 | 703 | Validated arm cuff | -0.4509 | 8.5912 | -17.2897 | 16.3879 | 7.3627 | -11.088 | 6.7148 | 8.6031 | 12.9627 |
| 2 | VEYRA-24, wrist watch (Veyra W2, algorithm 3.1) | 24 h at home, day 0 and day 27–28 | Yes: day to night | 64 | 5401 | Validated arm ABPM | 3.6 | 11.6 | -19.136 | 26.336 | 4.3 | -3.9 | 11.6 | 12.1458 | 12.2381 |
| 1 | VEYRA-STAT, wrist watch (Veyra W2, algorithm 3.1) | Seated rest, 5–9 days after calibration | No: 91% of readings within 10 mmHg of calibration | 91 | 273 | Two-observer auscultation | 0.4 | 6 | -11.36 | 12.16 | 5.1 | -0.6 | 6 | 6.0133 | 6.0299 |
| B. Results within a study |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | VEYRA-24, watch (3.1) | Daytime | Little | 64 | 3698 | ABPM | -0.1 | 9.4 | -18.524 | 18.324 | not given | 0.9 | 8.7 | 9.4005 | 8.7464 |
| 2 | VEYRA-24, watch (3.1) | Night | Yes: fell about 14 mmHg | 64 | 1703 | ABPM | 11.7 | 11.7 | -11.232 | 34.632 | not given | -14.4 | 10.3 | 16.5463 | 17.7045 |
| 2 | VEYRA-24, watch (3.1) | Day 0 (fresh calibration) | Yes | 64 | 2701 | ABPM | 3.1 | 11.2 | -18.852 | 25.052 | not given | -3.5 | 11.5 | 11.6211 | 12.0208 |
| 2 | VEYRA-24, watch (3.1) | Day 27–28 | Yes | 64 | 2700 | ABPM | 4.1 | 11.9 | -19.224 | 27.424 | not given | -4.4 | 11.8 | 12.5865 | 12.5936 |
| 3 | CORVANE-Rx, patch (Corvane P1) | Started amlodipine | Yes | 28 | 231 | Validated arm cuff | 6.697 | 6.866 | -6.7605 | 20.1544 | 4.6349 | -12.3427 | 6.7668 | 9.5912 | 14.076 |
| 3 | CORVANE-Rx, patch (Corvane P1) | Started losartan | Yes | 28 | 232 | Validated arm cuff | 0.4784 | 5.4367 | -10.1775 | 11.1344 | 3.5304 | -11.4792 | 6.2931 | 5.4577 | 13.091 |
| 3 | CORVANE-Rx, patch (Corvane P1) | Started metoprolol | Yes | 28 | 240 | Validated arm cuff | -8.2292 | 5.6466 | -19.2966 | 2.8382 | 3.9723 | -9.5021 | 6.7748 | 9.9802 | 11.6699 |
| 4 | CORVANE-ICU, patch (Corvane P1) | 0–4 h after reset | Yes | not given | not given | Arterial line | 0.6 | 9.2 | -17.432 | 18.632 | not given | not given | not given | 9.2195 | cannot be scored |
| 4 | CORVANE-ICU, patch (Corvane P1) | 4–8 h after reset | Yes | not given | not given | Arterial line | 2 | 11.1 | -19.756 | 23.756 | not given | not given | not given | 11.2787 | cannot be scored |
| 4 | CORVANE-ICU, patch (Corvane P1) | 8–12 h after reset | Yes | not given | not given | Arterial line | 2.8 | 12.1 | -20.916 | 26.516 | not given | not given | not given | 12.4197 | cannot be scored |
| 5 | SONELLE, band | Seated rest | No | 38 | 114 | See block A | 2.2 | 6.4 | -10.344 | 14.744 | not given | -0.3 | 4.2 | 6.7676 | 4.2107 |
| 5 | SONELLE, band | Arm raised / lowered | Little | 38 | 76 | See block A | 2.7 | 7.5 | -12 | 17.4 | not given | 1.8 | 5.7 | 7.9712 | 5.9775 |
| 5 | SONELLE, band | Cycling | Yes: rose 34 mmHg | 36 | 108 | See block A | -2.7 | 9.9 | -22.104 | 16.704 | not given | 34.2 | 14.2 | 10.2616 | 37.0308 |
| 5 | SONELLE, band | Cold pressor | Yes: rose 19 mmHg | 37 | 74 | See block A | 0.6 | 8.3 | -15.668 | 16.868 | not given | 18.8 | 7.5 | 8.3217 | 20.2408 |
| 5 | SONELLE, band | Supine, overnight | Yes: fell 15 mmHg | 14 | 28 | See block A | 6 | 7.2 | -8.112 | 20.112 | not given | -15.4 | 5.8 | 9.3723 | 16.456 |
| 5 | SONELLE, band | Next day, band replaced, not recalibrated | Little | 35 | 70 | See block A | 4.5 | 9.3 | -13.728 | 22.728 | not given | -2.1 | 8.5 | 10.3315 | 8.7556 |
| C. Calibration-free network. Comparator differs: "total change" is the spread of true pressure in the test set (the error from guessing the average for everyone) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | PulseFormer, fingertip sensor, intensive care archive | As published: segments split at random | Not applicable | not given | 61890 | Arterial line | 0.1 | 4.2 | -8.132 | 8.332 | not given | 0 by definition | 15.4 | 4.2012 | 15.4 |
| 6 | PulseFormer, fingertip sensor, intensive care archive | Patients kept separate | Not applicable | 181 | 62340 | Arterial line | -1.2 | 14.7 | -30.012 | 27.612 | not given | 0 by definition | 15.2 | 14.7489 | 15.2 |
| D. Trade report, not peer reviewed; shown for completeness |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | Lumara ring (uses PulseFormer WITH cuff calibration) | Seated rest within 24 h of calibration | Not reported; unlikely | 118 | not given | Not stated | 1.1 | 6.9 | -12.424 | 14.624 | not given | not given | not given | 6.9871 | cannot be scored |
| E. Not device-accuracy studies: see own sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | TANGENT-BP, watch (Veyra W2, algorithm 3.4) | Randomized trial, 24 weeks, 438 people |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Systematic review, 14 cuffless studies | Pooled mean difference |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Study details**

| Study details: design, people, version, funding and our reading |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per paper, then trade items. "Weight" is our judgment of how far the study can carry the decision it is being quoted for. |   |   |   |   |   |   |   |   |   |
| Ref. | Study, citation | Device and version | Design and people | Excluded | Reference | Funding and interests | What the abstract says | What we conclude | Weight |
| 1 | VEYRA-STAT. J Wearable Haemodyn 2025;9(2):88–90. Letter and reply 2025;9(4):201 | Veyra W2 watch, wrist optical sensor, algorithm 3.1; one cuff calibration | Prospective; 97 enrolled, 91 analyzed; 273 pairs; seated, 5–9 days after calibration. 42% on stable treatment | Arrhythmia, pregnancy, dialysis, drug change in past 8 weeks or planned | Two-observer auscultation | Maker supplied devices and grant; three writing-committee members are employees; funder reviewed manuscript | Meets 5 ± 8 with a comfortable margin; suitable for day-to-day monitoring | Pressure had hardly changed since calibration. Repeating the old cuff reading would have scored the same. Only 2.2% of readings were at 160 or above. | Low |
| 2 | VEYRA-24. Ambul Press Rep 2025;30(3):141–142 | Veyra W2, algorithm 3.1; calibrated once | 70 enrolled, 64 analyzed (52 also in VEYRA-STAT); 5,401 pairs; two 24-hour sessions | As above, plus shift workers and treated sleep apnea | Validated ABPM every 30 min | Maker supplied devices and statistical programming; two authors hold stock options | 24-hour averages agree; 96% sensitivity; first-line screen for non-dipping | Missed about three-quarters of the night-time fall and called 61 of 64 people non-dippers. Authors say inflation raises ABPM, but ABPM was the LOWER of the two at night, so that cannot explain it. | High against use |
| 3 | CORVANE-Rx. Clin Biosens Lett 2025;14(9):602–603, with data file | Corvane P1 chest patch, pulse arrival time; calibrated once | Randomized to amlodipine, losartan or metoprolol succinate, 28 each; open label; nine practices; 6 weeks | AF, pacing, heart failure, heart rate below 55, asthma, eGFR below 45. No thiazide or combinations | Validated arm cuff, trained staff | Public-private grant; patches from maker, which had no part in analysis | Tracks the fall with three drug classes; can guide titration without repeated cuff readings | Errors run in opposite directions by drug and cancel when pooled. A fixed conversion from pulse timing to pressure cannot allow for drugs that change pulse timing themselves. | High against use |
| 4 | CORVANE-ICU. Ann Perioper Monit 2025;21(10):410–411 | Corvane P1; reset from arterial line every 12 h | Prospective; 66 consented, 57 analyzed; 279,120 minutes; 72% on unchanged beta-blocker | AF, pacing, recent or current vasopressor adjustment, poor perfusion | Radial arterial line | National research foundation; recorders lent, patches bought at list price | Fails 5 ± 8; does not support patch monitoring in hospital patients | Too harsh on the sensor: it followed large swings and found 80–88% of low-pressure windows under alert rules A and B. Right on use: conditions at home are very different. | Moderate |
| 5 | SONELLE. Trans Wearable Ultrasound 2026;4(1):17–18 | Conformable ultrasound arm band; investigational; one calibration | 45 enrolled, 38 analyzed; 470 pairs; six conditions; mean age 39 | Arrhythmia, pregnancy; 7 with no stable artery image, usually arm above 38 cm | Auscultation, exercise monitor, arm cuff by condition | Federal award; four authors are inventors on licensed patents | Fails the 8 mmHg limit; further development needed | Best tracking in this issue, and the widest range of pressures outside intensive care. Not available, not self-placed, no drug study. | Moderate for promise; none for use |
| 6 | PulseFormer. Comput Physiol Signals 2025;18:1127–1128 | Neural network on fingertip optical sensor; no calibration; not a product | 412,600 ten-second segments, 1,204 intensive care patients, public archive | AF | Radial arterial line | Industry and university; five authors work for or advise the licensee | Error 0.1 ± 4.2; better than an arm cuff; suitable for rings and watches | Training and test sets shared patients. With patients kept apart the error is −1.2 ± 14.7 where pressures themselves vary by 15.2. | High against use |
| 7 | Systematic review. Rev Digit Cardiol 2025;7(4):233–234 | Fourteen studies, several sensors | Random-effects pooling of mean differences, search to 30 June 2025 | Children, pregnancy | Mixed | University funds; none declared | May be used interchangeably with cuffs | VEYRA-STAT is counted twice and VEYRA-24 shares 52 of its people. More important, it pools averages. Where pressure was altered (3 studies) SDs were 10.4–11.8; where it was not, 5.2–7.7. | Low |
| 8 | TANGENT-BP. Connect Care Med 2025;12(12):980–981 | Veyra W2, algorithm 3.4; recalibrated at home every 28 days | Randomized, 22 clinics, 438 people, 24 weeks; unblinded; same pharmacist algorithm | AF, pregnancy, end-stage kidney disease, arm above 45 cm | ABPM by staff unaware of group (secondary outcome) | Maker and regional health plan; maker took part in design and writing | Larger fall in pressure and better engagement; watch can replace the cuff | The main outcome used the watch to judge the watch. On independent ABPM the watch group did worse, was treated less, and fewer reached target. | High against use |
| 9 | Lumara ring 510(k). Device Trade Weekly, 18 Dec 2025 | PulseFormer network WITH cuff calibration every 30 days | Company summary: 118 adults | Labeling excludes arrhythmia, pregnancy, diagnosis, starting or changing medication | Not stated | Trade report | "End of the cuff" | Clearance covers display between cuff readings. It is not clearance of a calibration-free method. | None |
| 9 | Veyra algorithm 4.2. Connected Health Dealer, 22 Jan 2026 | Veyra W2, algorithm 4.2, installs itself | Internal test, 22 volunteers, two nights | Not stated | Not stated | Trade report | Overnight readings "more responsive" | No published evidence. Versions 3.1 and 3.4 are the ones studied; no plan to repeat the studies. | None |
| 9 | Sonelle funding. Device Trade Weekly, 29 Jan 2026 | Ultrasound band | No data | – | – | Trade report | Product target late 2027 | A drug-start study and self-placed version are planned. | None |

**Sheet: Figures in the issue**

| Figures calculated for the issue, traced to source |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Value = live formula. "As printed" is what the Word document says. Figures quoted directly from a paper are on Source figures. |   |   |   |   |   |   |
| No. | Figure | Value (live) | As printed | Agrees? | Where calculated | Not agreeing |
| 1 | Remembered cuff reading within 10 mmHg in VEYRA-STAT | 0.9121 | 0.91 | Yes | Watch at rest | 0 |
| 2 | Watch within 10 mmHg in VEYRA-STAT | 0.919 | 0.92 | Yes | Source figures |   |
| 3 | Correlation achieved by the remembered cuff reading | 0.9465 | 0.95 | Yes | Watch at rest |   |
| 4 | Error ratio, VEYRA-STAT (at rest) | 0.9972 | 1 | Yes | Evidence table, block A |   |
| 5 | Error ratio, VEYRA-24 (whole day) | 0.9925 | 1 | Yes | Evidence table, block A |   |
| 6 | Error ratio, Corvane patch after surgery | 0.5859 | 0.6 | Yes | Evidence table, block A |   |
| 7 | Error ratio, Sonelle band | 0.4326 | 0.4 | Yes | Evidence table, block A |   |
| 8 | Error ratio, PulseFormer with patients kept apart | 0.9703 | 0.97 | Yes | Evidence table, block C |   |
| 9 | Figure 1: watch at rest, change | 6.0299 | 6 | Yes | Evidence table |   |
| 10 | Figure 1: watch at rest, error | 6.0133 | 6 | Yes | Evidence table |   |
| 11 | Figure 1: watch by day, change | 8.7464 | 8.7 | Yes | Evidence table |   |
| 12 | Figure 1: watch by day, error | 9.4005 | 9.4 | Yes | Evidence table |   |
| 13 | Figure 1: watch at night, change | 17.7045 | 17.7 | Yes | Evidence table |   |
| 14 | Figure 1: watch at night, error | 16.5463 | 16.5 | Yes | Evidence table |   |
| 15 | Figure 1: patch, amlodipine, change | 14.076 | 14.1 | Yes | Evidence table |   |
| 16 | Figure 1: patch, amlodipine, error | 9.5912 | 9.6 | Yes | Evidence table |   |
| 17 | Figure 1: patch, losartan, change | 13.091 | 13.1 | Yes | Evidence table |   |
| 18 | Figure 1: patch, losartan, error | 5.4577 | 5.5 | Yes | Evidence table |   |
| 19 | Figure 1: patch, metoprolol, change | 11.6699 | 11.7 | Yes | Evidence table |   |
| 20 | Figure 1: patch, metoprolol, error | 9.9802 | 10 | Yes | Evidence table |   |
| 21 | Figure 1: patch after surgery, change | 18.8566 | 18.9 | Yes | Evidence table |   |
| 22 | Figure 1: patch after surgery, error | 11.0476 | 11 | Yes | Evidence table |   |
| 23 | Figure 1: ultrasound band, change | 20.4071 | 20.4 | Yes | Evidence table |   |
| 24 | Figure 1: ultrasound band, error | 8.8284 | 8.8 | Yes | Evidence table |   |
| 25 | Overnight fall on ABPM, mmHg | 15.6 | 15.6 | Yes | Overnight |   |
| 26 | Overnight fall shown by the watch | 3.6 | 3.6 | Yes | Overnight |   |
| 27 | Share of the overnight fall shown by the watch | 0.2308 | 0.23 | Yes | Overnight |   |
| 28 | Overnight fall, ultrasound band study | 15.4 | 15.4 | Yes | Overnight |   |
| 29 | Overnight fall shown by the ultrasound band | 9.4 | 9.4 | Yes | Overnight |   |
| 30 | Amlodipine: true fall | 12.3427 | 12.3 | Yes | CORVANE-Rx by drug |   |
| 31 | Amlodipine: fall shown by patch | 5.6457 | 5.6 | Yes | CORVANE-Rx by drug |   |
| 32 | Losartan: true fall | 11.4792 | 11.5 | Yes | CORVANE-Rx by drug |   |
| 33 | Losartan: fall shown by patch | 11.0007 | 11 | Yes | CORVANE-Rx by drug |   |
| 34 | Metoprolol: true fall | 9.5021 | 9.5 | Yes | CORVANE-Rx by drug |   |
| 35 | Metoprolol: fall shown by patch | 17.7312 | 17.7 | Yes | CORVANE-Rx by drug |   |
| 36 | CORVANE-Rx, SD per reading, all drugs | 8.5912 | 8.6 | Yes | CORVANE-Rx by drug |   |
| 37 | TANGENT-BP: watch program fall beyond ABPM fall | 5.6 | 5.6 | Yes | TANGENT-BP |   |
| 38 | TANGENT-BP: cuff program fall beyond ABPM fall | 0.5 | 0.5 | Yes | TANGENT-BP |   |
| 39 | TANGENT-BP: participants without a 24-week ABPM | 0.1347 | 0.13 | Yes | Source figures (438 randomized) |   |
| 40 | Hospital at home: share of windows outside the eligible group | 0.5265 | 0.53 | Yes | Source figures |   |
| 41 | Your patients called non-dipper by the watch | 0.9456 | 0.95 | Yes | Overnight |   |
| 42 | Your watch non-dippers confirmed by ABPM | 0.4118 | 0.41 | Yes | Overnight |   |
| 43 | VEYRA-24 watch non-dippers confirmed by ABPM | 0.4426 | 0.44 | Yes | Overnight |   |
| 44 | Of the 41 treated, likely normal dippers (your rate) | 24.1176 | 24 | Yes | Overnight |   |
| 45 | Of the 41 treated, likely normal dippers (VEYRA-24 rate) | 22.8525 | 23 | Yes | Overnight |   |
| 46 | Rule A alerts per day, eligible group | 9.4588 | 9.5 | Yes | Hospital alerts |   |
| 47 | Rule B alerts per day, eligible group | 6.6573 | 6.7 | Yes | Hospital alerts |   |
| 48 | Rule B alerts that were right in the study | 0.8506 | 0.85 | Yes | Hospital alerts |   |
| 49 | Rule B alerts that would be right at home | 0.1968 | 0.2 | Yes | Hospital alerts |   |
| 50 | Low-pressure windows in the study | 0.2201 | 0.22 | Yes | Hospital alerts |   |
| 51 | Low-pressure windows in the eligible group | 0.012 | 0.012 | Yes | Hospital alerts |   |
| 52 | Rule B alerts per day, 12 patients | 3.5152 | 3.5 | Yes | Hospital alerts |   |
| 53 | Rule B alerts per day, 12 patients, three times the rate | 4.83 | 4.8 | Yes | Hospital alerts |   |
| 54 | Rule B sensitivity | 0.8008 | 0.8 | Yes | Hospital alerts |   |
| 55 | Rule B: chance a day exceeds 8 calls, whole eligible group | 0.2274 | 0.23 | Yes | Hospital alerts |   |
| 56 | Review: lowest SD where BP was altered | 10.4 | 10.4 | Yes | Review re-pooled |   |
| 57 | Review: highest SD where BP was altered | 11.8 | 11.8 | Yes | Review re-pooled |   |

… (11 more rows in the original file)

**Sheet: CORVANE-Rx by drug**

| CORVANE-Rx: patch error by drug class |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recalculated from the open data file (sheet CORVANE-Rx data), weeks 2 to 6, signal quality 0.60 or above. mmHg, patch minus cuff. Error and change columns D to I are per reading except G. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drug | People | Pairs | Difference, mean | Difference, SD | Participant averages, mean | Participant averages, SD | True change, mean | True change, SD | Change shown by patch | Share of true fall shown | 95% CI of bias, lower | 95% CI of bias, upper | Total error | Error ratio |
| Amlodipine | 28 | 231 | 6.697 | 6.866 | 6.7096 | 4.6349 | -12.3427 | 6.7668 | -5.6457 | 0.4574 | 4.9124 | 8.5068 | 9.5912 | 0.6814 |
| Losartan | 28 | 232 | 0.4784 | 5.4367 | 0.4393 | 3.5304 | -11.4792 | 6.2931 | -11.0007 | 0.9583 | -0.9297 | 1.8082 | 5.4577 | 0.4169 |
| Metoprolol succinate | 28 | 240 | -8.2292 | 5.6466 | -8.2421 | 3.9723 | -9.5021 | 6.7748 | -17.7312 | 1.866 | -9.7824 | -6.7018 | 9.9802 | 0.8552 |
| All drugs | 84 | 703 | -0.4509 | 8.5912 | -0.3644 | 7.3627 | -11.088 | 6.7148 | -11.5389 | 1.0407 | -1.9622 | 1.2334 | 8.6031 | 0.6637 |
| Reading: on amlodipine the patch shows less than half the real fall; on metoprolol, nearly double. The two errors cancel in the pooled figure, which is how the trial met its target. CIs use participant averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By week | Pairs | True change, mean | Patch change, mean | Patch − cuff | Amlodipine, patch − cuff | Losartan, patch − cuff | Metoprolol, patch − cuff | Published cuff change | Published patch change | Cuff: ours − published | Patch: ours − published |   |   |   |
| Week 2 | 237 | -9.1779 | -9.988 | -0.8101 | 5.6316 | 0.0641 | -7.5301 | -9.2 | -10 | 0 | 0 |   |   |   |
| Week 4 | 237 | -11.6421 | -11.4986 | 0.1435 | 7.1928 | 0.4737 | -7.6795 | -11.6 | -11.5 | 0 | 0 |   |   |   |
| Week 6 | 229 | -12.4913 | -13.1856 | -0.6943 | 7.25 | 0.8974 | -9.5063 | -12.5 | -13.2 | 0 | 0 |   |   |   |
| Checks against the paper |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Ours | Published | Match? |   |   |   |   |   |   |   |   |   |   |   |
| Pairs analyzed | 703 | 703 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Participants | 84 | 84 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Mean of participant averages | -0.3644 | -0.4 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| SD of participant averages | 7.3627 | 7.4 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Readings excluded, all | 22 | 22 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| of which after baseline | 17 | 17 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Per reading the pooled SD is above 8 mmHg, so the trial meets the limit only on averaged data. The ISO standard sets a lower limit (about 6.9) for participant averages; please check against the standard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The week 0 arm means in the paper's Table 1 differ from the data file by up to 0.3 mmHg, depending on whether low-quality readings are removed. This does not affect the results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Watch at rest**

| VEYRA-STAT: would last week's cuff reading have done as well? |   |   |   |
|---|---|---|---|
| The authors' reply (Clipping 1) gives the change in true pressure between calibration and test. That change is exactly the error made by writing down the calibration reading and using it again. |   |   |   |
| Measure | Watch (published) | Repeating the calibration reading | Watch minus repeat |
| SD of difference, mmHg | 6 | 6 | 0 |
| Mean difference, mmHg | 0.4 | 0.6 | -0.2 |
| Within 5 mmHg | 0.626 | 0.641 | -0.015 |
| Within 10 mmHg | 0.919 | 0.9121 | 0.0069 |
| Within 15 mmHg | 0.989 | 0.989 | -0 |
| Correlation with reference | 0.95 | 0.9465 | 0.0035 |
| The correlation for the repeated reading is derived from the three published SDs: r = (SD of reference² + SD of calibration² − SD of change²) ÷ (2 × the two SDs). |   |   |   |
| Pressure range: share of reference readings in the bands set by the ISO standard (requirements from the standard, not in the file: at least 5%, 20% and 5%) |   |   |   |
| Band | Share | Required (check standard) | Met? |
| 100 mmHg or below | 0.0952 | 0.05 | Yes |
| 140 mmHg or above | 0.3077 | 0.2 | Yes |
| 160 mmHg or above | 0.022 | 0.05 | No |

**Sheet: Overnight**

| Overnight pressure: tracking and non-dipper screening |   |   |   |   |
|---|---|---|---|---|
| VEYRA-24 day 0 (n = 64), algorithm 3.1, beside your own pathway, 1 May 2025 to 31 January 2026. |   |   |   |   |
| Night-time fall, VEYRA-24 day 0, mmHg | ABPM | Watch | Watch ÷ ABPM | Note |
| Day mean | 135 | 134.3 |   |   |
| Night mean | 119.4 | 130.7 |   |   |
| Fall | 15.6 | 3.6 | 0.2308 | Share of the fall the watch shows |
| Fall as % of day mean | 0.1156 | 0.0268 |   | Non-dipper = fall below 10% |
| For comparison, Sonelle band overnight: fall from calibration (14 people) | 15.4 | 9.4 | 0.6104 |   |
| Screening for non-dipping | VEYRA-24 | Your pathway |   | Note |
| Screened | 64 | 147 |   |   |
| Called non-dipper by the watch | 61 | 139 |   |   |
| Share called non-dipper | 0.9531 | 0.9456 |   | The watch calls nearly everyone a non-dipper |
| Truly non-dipper on ABPM | 0.4375 |   |   | Not known for your patients |
| Sensitivity | 0.9643 |   |   |   |
| Specificity | 0.0556 |   |   | Correctly clears only 2 of 36 dippers |
| Watch non-dippers with ABPM | 61 | 17 |   |   |
| confirmed non-dipper | 27 | 7 |   |   |
| Share confirmed (positive predictive value) | 0.4426 | 0.4118 |   | Your figure rests on 17 patients who may not be typical |
| 95% CI, lower (exact) | 0.3155 | 0.1844 |   |   |
| 95% CI, upper (exact) | 0.5755 | 0.6708 |   |   |
| Likelihood ratio of a non-dipper result | 1.021 |   |   | 1.0 = the result tells you nothing |
| Patients whose treatment was changed on the watch result and no ABPM |   |   |   |   |
| Patients | 41 |   |   |   |
| Expected to be normal dippers, at your own rate | 24.1176 |   |   |   |
| Expected to be normal dippers, at the VEYRA-24 rate | 22.8525 |   |   |   |

**Sheet: Hospital alerts**

| Hospital at home: what the patch alerts would mean for your desk |   |   |   |   |
|---|---|---|---|---|
| Sensitivity and false-alert rates from CORVANE-ICU Table 2, applied to your 4-hour windows, 1 July to 31 December 2025 (184 days). Assumes the patch performs as well at home as in intensive care, which is optimistic. |   |   |   |   |
| From the study | Rule A: below 90 | Rule B: below 90 for 10 min | Rule C: below 85 | Note |
| Sensitivity | 0.8789 | 0.8008 | 0.7109 |   |
| False-alert rate (1 − specificity) | 0.0595 | 0.0397 | 0.0198 |   |
| Alerts that were right, in the study | 0.8065 | 0.8506 | 0.91 |   |
| Windows with low pressure, in the study | 0.2201 | 0.2201 | 0.2201 | Compare with row 13 |
| Eligible group only: no AF or pacing, no vasoactive drug change |   |   |   |   |
| Windows | 25090 | 25090 | 25090 | 25,090 windows ÷ 184 days ÷ 6 = about 23 patients at a time |
| Windows with low pressure | 301 | 301 | 301 | Found by 4-hourly cuff, so probably an undercount |
| Share with low pressure | 0.012 | 0.012 | 0.012 |   |
| True alerts | 264.551 | 241.035 | 213.992 |   |
| False alerts | 1475.86 | 983.907 | 491.954 |   |
| Alerts per day | 9.4588 | 6.6573 | 3.8367 |   |
| Alerts that would be right | 0.152 | 0.1968 | 0.3031 |   |
| Desk limit, calls per day | 8 | 8 | 8 |   |
| Within limit on an average day? | No | Yes | Yes |   |
| Chance a day exceeds the limit | 0.6031 | 0.2274 | 0.0169 | Poisson; real days will vary more, as one patient can alert repeatedly |
| If patients with a beta-blocker or vasodilator change were added (not studied; not advised) |   |   |   |   |
| Windows | 39744 | 39744 | 39744 |   |
| Windows with low pressure | 516 | 516 | 516 |   |
| Share with low pressure | 0.013 | 0.013 | 0.013 |   |
| True alerts | 453.516 | 413.203 | 366.844 |   |
| False alerts | 2335.51 | 1557.01 | 778.505 |   |
| Alerts per day | 15.1578 | 10.7077 | 6.2247 |   |
| Alerts that would be right | 0.1626 | 0.2097 | 0.3203 |   |
| Desk limit, calls per day | 8 | 8 | 8 |   |
| Within limit on an average day? | No | No | Yes |   |
| Chance a day exceeds the limit | 0.9655 | 0.741 | 0.1768 | Poisson; real days will vary more, as one patient can alert repeatedly |
| Eligible group, if continuous monitoring finds twice the low-pressure windows that 4-hourly cuffs find |   |   |   |   |
| Windows | 25090 | 25090 | 25090 |   |
| Windows with low pressure | 602 | 602 | 602 |   |
| Share with low pressure | 0.024 | 0.024 | 0.024 |   |
| True alerts | 529.102 | 482.07 | 427.984 |   |
| False alerts | 1457.94 | 971.96 | 485.98 |   |
| Alerts per day | 10.7991 | 7.9023 | 4.9672 |   |
| Alerts that would be right | 0.2663 | 0.3315 | 0.4683 |   |
| Desk limit, calls per day | 8 | 8 | 8 |   |
| Within limit on an average day? | No | Yes | Yes |   |
| Chance a day exceeds the limit | 0.7497 | 0.3938 | 0.066 | Poisson; real days will vary more, as one patient can alert repeatedly |
| Eligible group, if it finds three times as many |   |   |   |   |
| Windows | 25090 | 25090 | 25090 |   |
| Windows with low pressure | 903 | 903 | 903 |   |
| Share with low pressure | 0.036 | 0.036 | 0.036 |   |
| True alerts | 793.652 | 723.106 | 641.977 |   |
| False alerts | 1440.02 | 960.013 | 480.007 |   |
| Alerts per day | 12.1395 | 9.1474 | 6.0977 |   |
| Alerts that would be right | 0.3553 | 0.4296 | 0.5722 |   |
| Desk limit, calls per day | 8 | 8 | 8 |   |
| Within limit on an average day? | No | No | Yes |   |
| Chance a day exceeds the limit | 0.8539 | 0.5636 | 0.163 | Poisson; real days will vary more, as one patient can alert repeatedly |
| Size of a supervised evaluation (rule B, eligible group) |   |   |   |   |
| Patients monitored at one time |   | 12 |   | Our suggestion; change the blue cell to test others |
| Alerts per day |   | 3.5152 |   |   |
| Alerts per day if low pressure is three times as common |   | 4.83 |   |   |
| Chance a day exceeds 8 calls |   | 0.0101 |   |   |
| False-alert rate, rule B: 95% CI upper (exact) |   | 0.0545 |   | Ignores repeated windows from one patient, so the true range is wider |
| Alerts per day in whole eligible group at that upper rate |   | 8.6562 |   |   |
| Rule B has no published lead time. The paper gives a median lead of 71 minutes for rule A and 58 for rule C, against ward cuff readings. |   |   |   |   |

**Sheet: Review re-pooled**

| Systematic review: duplicates, and spread with and without a change in pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Study rows from 07, p.233 Table 1. Random-effects pooling (DerSimonian–Laird) as in the paper. Weights are zero for studies left out. Change the 1/0 flags to test other choices. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Registration | Setting | People | BP altered? | Mean diff. | SD | In all 14 | In: no interim report | In: independent only | Variance of mean | w, all 14 | w, no interim | w, independent |
| VEYRA-STAT interim | WDR-02217 | Seated rest | 58 | No | 0.6 | 5.7 | 1 | 0 | 0 | 0.5602 | 1.7852 | 0 | 0 |
| VEYRA-STAT | WDR-02217 | Seated rest | 91 | No | 0.4 | 6 | 1 | 1 | 1 | 0.3956 | 2.5278 | 2.5278 | 2.5278 |
| VEYRA-24 | WDR-02217 | At home, 24 h | 64 | Yes | 3.6 | 11.6 | 1 | 1 | 0 | 2.1025 | 0.4756 | 0.4756 | 0 |
| Study 4 | WDR-01480 | Seated rest | 33 | No | -1.2 | 6.8 | 1 | 1 | 1 | 1.4012 | 0.7137 | 0.7137 | 0.7137 |
| Study 5 | WDR-01733 | Seated rest | 85 | No | 1.1 | 7.2 | 1 | 1 | 1 | 0.6099 | 1.6397 | 1.6397 | 1.6397 |
| Study 6 | n/r | Seated rest | 40 | No | 0.2 | 5.6 | 1 | 1 | 1 | 0.784 | 1.2755 | 1.2755 | 1.2755 |
| Study 7 | WDR-01902 | Seated rest | 112 | No | 1.4 | 7.7 | 1 | 1 | 1 | 0.5294 | 1.889 | 1.889 | 1.889 |
| Study 8 | n/r | Cycling | 27 | Yes | 2.3 | 11.8 | 1 | 1 | 1 | 5.157 | 0.1939 | 0.1939 | 0.1939 |
| Study 9 | WDR-02015 | Seated rest | 48 | No | -0.8 | 6.4 | 1 | 1 | 1 | 0.8533 | 1.1719 | 1.1719 | 1.1719 |
| Study 10 | n/r | Seated rest | 60 | No | 0.9 | 6.9 | 1 | 1 | 1 | 0.7935 | 1.2602 | 1.2602 | 1.2602 |
| Study 11 | WDR-02088 | Clinic, drug start | 36 | Yes | -2.1 | 10.4 | 1 | 1 | 1 | 3.0044 | 0.3328 | 0.3328 | 0.3328 |
| Study 12 | WDR-02130 | Seated rest | 72 | No | 1.6 | 7.5 | 1 | 1 | 1 | 0.7812 | 1.28 | 1.28 | 1.28 |
| Study 13 | n/r | Seated rest | 24 | No | -0.3 | 5.2 | 1 | 1 | 1 | 1.1267 | 0.8876 | 0.8876 | 0.8876 |
| Study 14 | WDR-02301 | Seated rest | 51 | No | 0.7 | 7.1 | 1 | 1 | 1 | 0.9884 | 1.0117 | 1.0117 | 1.0117 |
| Pooled result |   |   |   |   |   |   |   |   |   |   | All 14 | No interim | Independent |
| Studies |   |   |   |   |   |   |   |   |   |   | 14 | 13 | 12 |
| Participants |   |   |   |   |   |   |   |   |   |   | 801 | 743 | 679 |
| Fixed-effect mean |   |   |   |   |   |   |   |   |   |   | 0.6127 | 0.6142 | 0.5141 |
| Q |   |   |   |   |   |   |   |   |   |   | 15.9205 | 15.9202 | 11.5378 |
| Between-study variance |   |   |   |   |   |   |   |   |   |   | 0.1955 | 0.2973 | 0.0424 |
| I² |   |   |   |   |   |   |   |   |   |   | 0.1834 | 0.2462 | 0.0466 |
| Pooled mean difference, mmHg |   |   |   |   |   |   |   |   |   |   | 0.602 | 0.5977 | 0.5068 |
| 95% CI, lower |   |   |   |   |   |   |   |   |   |   | 0.0543 | -0.0111 | -0.0299 |
| 95% CI, upper |   |   |   |   |   |   |   |   |   |   | 1.1497 | 1.2065 | 1.0434 |
| Removing duplicates hardly moves the pooled average. The fault is in the question: an average near zero says nothing about how far single readings, or changes, are wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spread by whether BP was altered (interim report left out) | Studies | Lowest SD | Highest SD | Pooled SD |   |   |   |   |   |   |   |   |   |
| BP altered | 3 | 10.4 | 11.8 | 11.3177 |   |   |   |   |   |   |   |   |   |
| BP not altered | 10 | 5.2 | 7.7 | 6.8877 |   |   |   |   |   |   |   |   |   |
| Distinct people | 691 | 801 less 58 interim, less 52 of VEYRA-24 who were also in VEYRA-STAT |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TANGENT-BP**

| TANGENT-BP: two measures of the same patients |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 08, p.981 Table 1. The program figure comes from the device each group used. ABPM was done by staff unaware of group. Negative = fall. |   |   |   |   |   |   |
| Change in SBP at 24 weeks, mmHg | Watch group | Cuff group | Watch − cuff | 95% CI, lower | 95% CI, upper | Note |
| Program record (the assigned device) | -13.6 | -11.2 | -2.4 | -4.6078 | -0.1922 | Published −2.4 (−4.6 to −0.2) |
| Independent 24-hour ABPM | -8 | -10.7 | 2.7 | 0.6356 | 4.7644 | Published 2.7 (0.6 to 4.8) |
| Program fall beyond ABPM fall | 5.6 | 0.5 |   |   |   | The watch overstated the improvement; the cuff did not. Groups differ slightly in who had ABPM |
| Non-inferiority margin for ABPM, mmHg | 3 |   | Not met |   |   | Whole interval is also above zero, so the cuff group did better |
| Reached 24-hour target (below 125 mmHg) | 0.4096 | 0.5183 | -0.1088 |   |   | One fewer at target for about every nine people on the watch |
| Treatment increases per person | 0.9 | 1.4 | -0.5 |   |   |   |
| Days with a reading | 0.91 | 0.58 | 0.33 |   |   | A real advantage of the watch |
| Share with ABPM at 24 weeks | 0.8584 | 0.8721 |   |   |   | 219 randomized to each group; similar losses |

**Sheet: Service counts**

| Your services: patients affected and capacity |   |   |
|---|---|---|
| Counts from 11 Service profile (Mr. Esposito, 3 February 2026). Calculations are ours. |   |   |
| Remote blood pressure program | Number | Note |
| Watch-only patients | 318 |   |
| Treatment decided on watch readings, last 90 days | 94 | Watch readings were accepted from 14 April 2025; earlier decisions are not in the extract |
| dose changed up or down: review first | 33 | 21 raised + 12 lowered or stopped |
| left alone because "at target" on the watch: review next | 61 |   |
| Returned their program cuff: need one issued | 71 |   |
| Others, who may still have a cuff: to be checked | 247 | The extract does not say whether they hold a working cuff |
| Cuffs in store | 265 |   |
| Left in store after issuing to those who returned one | 194 |   |
| Shortfall if every watch-only patient needed one | 53 |   |
| Share of enrolled patients in active titration | 0.5863 | VEYRA-STAT and VEYRA-24 excluded people whose drugs were changing |
| Share with atrial fibrillation | 0.15 | Excluded from every calibrated-device study in this issue. The extract does not show how many are watch-only. |
| Drug starts and increases, 2025 | Number | Note |
| All steps | 2519 |   |
| Calcium channel blocker or beta-blocker | 1226 | The classes in which the patch read wrongly |
| as share of all steps | 0.4867 |   |
| Thiazide-type diuretic: share not studied at all | 0.1552 |   |
| Overnight pathway | Number | Note |
| Treatment changed on watch result, no ABPM: first priority | 41 |   |
| Free ABPM appointments per week | 9 |   |
| Weeks to test them, using every free appointment | 5 |   |
| Watch non-dippers, no ABPM, treatment not changed | 81 |   |
| Discharged as watch dippers | 8 | A watch "dipper" result was wrong in 1 of 3 cases in VEYRA-24 |
| Remaining to be tested | 89 |   |
| All to be tested | 130 |   |
| New referrals per week, at the recent rate | 3.7283 | 147 over 276 days. Each would now need ABPM |
| Weeks to clear everyone, new referrals included | 24.6598 | Assumes free appointments are used for nothing else |
| Weeks to clear the 130 if new referrals waited | 14.4444 |   |

**Sheet: Source figures**

| Source figures: every number typed in |   |   |   |   |   |
|---|---|---|---|---|---|
| Signs are as published. Page numbers are the journal page, or the page of the clippings file. Study rows for the systematic review are typed on its own sheet. |   |   |   |   |   |
| No. | File | Location | Figure | Value | Unit |
| 1 | 01 VEYRA-STAT | p.89 Table 1 | Participants analyzed | 91 | people |
| 2 | 01 VEYRA-STAT | p.89 Table 2 title | Paired readings | 273 | pairs |
| 3 | 01 VEYRA-STAT | p.89 Table 2 | Systolic difference, mean (device − reference) | 0.4 | mmHg |
| 4 | 01 VEYRA-STAT | p.89 Table 2 | Systolic difference, SD | 6 | mmHg |
| 5 | 01 VEYRA-STAT | p.89 text | SD of participant-averaged differences | 5.1 | mmHg |
| 6 | 01 VEYRA-STAT | p.89 Table 2 | Reference SBP at visit 2, SD | 18.6 | mmHg |
| 7 | 01 VEYRA-STAT | p.89 Table 1 | Calibration SBP, SD | 17.6 | mmHg |
| 8 | 01 VEYRA-STAT | p.89 Fig. 1 | Correlation, watch with reference | 0.95 | r |
| 9 | 01 VEYRA-STAT | p.89 Table 2 | Watch within 5 mmHg of reference | 0.626 | share |
| 10 | 01 VEYRA-STAT | p.89 Table 2 | Watch within 10 mmHg | 0.919 | share |
| 11 | 01 VEYRA-STAT | p.89 Table 2 | Watch within 15 mmHg | 0.989 | share |
| 12 | 09 Clippings | p.1 Clipping 1, reply | Reference at test − calibration value, mean | -0.6 | mmHg |
| 13 | 09 Clippings | p.1 Clipping 1, reply | Reference at test − calibration value, SD | 6 | mmHg |
| 14 | 09 Clippings | p.1 Clipping 1, table | Readings with change of 5 mmHg or less | 175 | readings |
| 15 | 09 Clippings | p.1 Clipping 1, table | Readings with change over 5, up to 10 | 74 | readings |
| 16 | 09 Clippings | p.1 Clipping 1, table | Readings with change over 10, up to 15 | 21 | readings |
| 17 | 09 Clippings | p.1 Clipping 1, reply | Reference SBP at or above 160 mmHg | 6 | readings |
| 18 | 09 Clippings | p.1 Clipping 1, reply | Reference SBP at or below 100 mmHg | 26 | readings |
| 19 | 09 Clippings | p.1 Clipping 1, reply | Reference SBP at or above 140 mmHg | 84 | readings |
| 20 | 02 VEYRA-24 | p.141 section 3 | Participants analyzed | 64 | people |
| 21 | 02 VEYRA-24 | p.141 section 2.1 | Of these, also in VEYRA-STAT | 52 | people |
| 22 | 02 VEYRA-24 | p.141 section 3.1 | Participant means, difference, mean | 3.7 | mmHg |
| 23 | 02 VEYRA-24 | p.141 section 3.1 | Participant means, difference, SD | 4.3 | mmHg |
| 24 | 02 VEYRA-24 | p.142 Table 1 | All: pairs | 5401 | pairs |
| 25 | 02 VEYRA-24 | p.142 Table 1 | All: difference (watch − ABPM), mean | 3.6 | mmHg |
| 26 | 02 VEYRA-24 | p.142 Table 1 | All: difference, SD | 11.6 | mmHg |
| 27 | 02 VEYRA-24 | p.142 Table 1 | All: ABPM − calibration value, mean | -3.9 | mmHg |
| 28 | 02 VEYRA-24 | p.142 Table 1 | All: ABPM − calibration value, SD | 11.6 | mmHg |
| 29 | 02 VEYRA-24 | p.142 Table 1 | Daytime: pairs | 3698 | pairs |
| 30 | 02 VEYRA-24 | p.142 Table 1 | Daytime: difference (watch − ABPM), mean | -0.1 | mmHg |
| 31 | 02 VEYRA-24 | p.142 Table 1 | Daytime: difference, SD | 9.4 | mmHg |
| 32 | 02 VEYRA-24 | p.142 Table 1 | Daytime: ABPM − calibration value, mean | 0.9 | mmHg |
| 33 | 02 VEYRA-24 | p.142 Table 1 | Daytime: ABPM − calibration value, SD | 8.7 | mmHg |
| 34 | 02 VEYRA-24 | p.142 Table 1 | Night: pairs | 1703 | pairs |
| 35 | 02 VEYRA-24 | p.142 Table 1 | Night: difference (watch − ABPM), mean | 11.7 | mmHg |
| 36 | 02 VEYRA-24 | p.142 Table 1 | Night: difference, SD | 11.7 | mmHg |
| 37 | 02 VEYRA-24 | p.142 Table 1 | Night: ABPM − calibration value, mean | -14.4 | mmHg |
| 38 | 02 VEYRA-24 | p.142 Table 1 | Night: ABPM − calibration value, SD | 10.3 | mmHg |
| 39 | 02 VEYRA-24 | p.142 Table 1 | Day 0: pairs | 2701 | pairs |
| 40 | 02 VEYRA-24 | p.142 Table 1 | Day 0: difference (watch − ABPM), mean | 3.1 | mmHg |
| 41 | 02 VEYRA-24 | p.142 Table 1 | Day 0: difference, SD | 11.2 | mmHg |
| 42 | 02 VEYRA-24 | p.142 Table 1 | Day 0: ABPM − calibration value, mean | -3.5 | mmHg |
| 43 | 02 VEYRA-24 | p.142 Table 1 | Day 0: ABPM − calibration value, SD | 11.5 | mmHg |
| 44 | 02 VEYRA-24 | p.142 Table 1 | Day 27–28: pairs | 2700 | pairs |
| 45 | 02 VEYRA-24 | p.142 Table 1 | Day 27–28: difference (watch − ABPM), mean | 4.1 | mmHg |
| 46 | 02 VEYRA-24 | p.142 Table 1 | Day 27–28: difference, SD | 11.9 | mmHg |
| 47 | 02 VEYRA-24 | p.142 Table 1 | Day 27–28: ABPM − calibration value, mean | -4.4 | mmHg |
| 48 | 02 VEYRA-24 | p.142 Table 1 | Day 27–28: ABPM − calibration value, SD | 11.8 | mmHg |
| 49 | 02 VEYRA-24 | p.142 section 3.3 | ABPM mean SBP by day, day 0 | 135 | mmHg |
| 50 | 02 VEYRA-24 | p.142 section 3.3 | ABPM mean SBP at night, day 0 | 119.4 | mmHg |
| 51 | 02 VEYRA-24 | p.142 section 3.3 | Watch mean SBP by day, day 0 | 134.3 | mmHg |
| 52 | 02 VEYRA-24 | p.142 section 3.3 | Watch mean SBP at night, day 0 | 130.7 | mmHg |
| 53 | 02 VEYRA-24 | p.142 Table 2 | Watch non-dipper, ABPM non-dipper | 27 | people |
| 54 | 02 VEYRA-24 | p.142 Table 2 | Watch non-dipper, ABPM dipper | 34 | people |
| 55 | 02 VEYRA-24 | p.142 Table 2 | Watch dipper, ABPM non-dipper | 1 | people |
| 56 | 02 VEYRA-24 | p.142 Table 2 | Watch dipper, ABPM dipper | 2 | people |
| 57 | 03 CORVANE-Rx | p.603 Table 3 | Participants in primary analysis | 84 | people |

… (144 more rows in the original file)

… (1 more sheets in the original file: CORVANE-Rx data)

## Literature\_Watch\_LW-2026-02.docx

[Open the file](output/Literature_Watch_LW-2026-02.docx) · Word document, 179 KB

Issue LW-2026-02. Prepared by Linh Simmons, senior biomedical engineer, for the Digital Health Evaluation Committee, Arkansas Valley Health Partners, meeting of 26 February 2026. Internal review: pending. Literature to 31 January 2026.

#### Summary for the committee

**Keep issuing cuffs.** Nothing published this year shows that a watch, ring, patch or band can replace the upper-arm cuff in any of your three services. In the only randomized trial, patients managed with the Veyra W2 watch had a smaller fall in independently measured 24-hour pressure than patients managed with a cuff.

**This reverses our advice.** In February 2025 we said the Veyra W2 could replace the home cuff for treatment decisions and could screen for people whose pressure does not fall overnight. We withdraw both statements. We had judged devices by how closely they agreed with a reference, and did not ask whether pressure had changed since the device was set with a cuff. You have accepted watch readings since 14 April 2025, so some patients now need to be checked.

**What to do first**

- **Remote blood pressure program: stop basing treatment on watch readings.** 318 patients send only watch readings, and 94 had a treatment decision based on them in the last 90 days. Check those 94 with a cuff, beginning with the 33 whose dose was changed.

- **Overnight assessment: stop screening with the watch.** It labels almost everyone abnormal. Offer ambulatory monitoring (ABPM) first to the 41 patients whose treatment was changed on a watch result alone. More than half of them probably have a normal overnight fall.

- **Hospital at home: no change.** Keep the four-hourly cuff. A small supervised test of the chest patch would be reasonable later. It is not urgent.

**Why do we still issue cuffs?** Because treatment depends on noticing change, and the cuff is the tool shown to do that. The watch showed about a quarter of the normal overnight fall. “Cuffless” devices also need a cuff: the watch must be reset with one every 28 days, the Lumara ring every 30.

**Our conclusions, and how firmly we hold them**

| **Conclusion**                                                    | **How firmly**                                             | **Why**                                                                                        |
|-------------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| **The Veyra W2 should not guide treatment**                       | Firm                                                       | Randomized trial with independent ABPM; the watch also misses most of the overnight fall       |
| **The Veyra W2 cannot screen for a missing overnight fall**       | Firm                                                       | It flagged 61 of 64 people in the study and 139 of 147 of your patients                        |
| **The Corvane P1 chest patch should not guide drug changes**      | Firm for amlodipine and metoprolol; tentative for losartan | It reads too high on one drug and too low on the other, by 7 to 8 mmHg                         |
| **The patch is not ready to detect low pressure at home**         | Moderate                                                   | It worked fairly well in intensive care, but has not been tested at home                       |
| **An ultrasound arm band (Sonelle) is the most promising sensor** | Moderate                                                   | It followed large changes well, in one small laboratory study; it is not for sale              |
| **No method has been shown to work without cuff calibration**     | Firm                                                       | When tested on new patients, the published network did little better than guessing the average |

Firm: we would be surprised if new studies reversed it. Moderate: probably right, but one good study could change it. Tentative: the best reading of thin evidence. All statements apply to the product version studied.

#### What changed: a fairer way to compare devices

The watch, ring, patch and band all start from a reading taken another way, usually with a cuff. If pressure has not changed since then, the device can look accurate simply by repeating that number. The VEYRA-STAT study of the watch shows the problem. The watch was within 10 mmHg of the true reading 92% of the time. But its participants were so stable that **last week’s cuff reading, written on a piece of paper, would have been within 10 mmHg 91% of the time.** The study does not show that the watch fails. It cannot show that it works.

This year we therefore set each device’s error beside the true change in pressure since calibration. We call the result the **error ratio**. A ratio of 1.0 means that the device did no better than repeating the last cuff reading. Lower is better.

**Figure 1. Device error compared with how far pressure had really moved**

(picture: Bar chart comparing true change in systolic pressure with device error in eight test conditions. Watch error ratios are 0.9 to 1.1; patch 0.4 to 0.9; ultrasound band 0.4.)

Both bars combine the average and the spread. A ratio near 1.0 is a failure only where pressure moved, as it did at night; at rest it means the test could not tell. The studies used different people and methods, so small differences should be ignored.

By last year’s method the watch at rest comes first. By this one the ultrasound band (0.4) and the patch after surgery (0.6) lead, and the watch over a full day scores 1.0. **So the abstracts mislead in both directions.** Six of the eight promise too much. The two that report failure describe the sensors that follow pressure best.

**Table 1. The eight papers in brief**

| **Paper**                             | **What the abstract says**                                                  | **What we found**                                                                                                                                                                       |
|---------------------------------------|-----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1 VEYRA-STAT (watch, at rest)**     | Accurate as a cuff; suitable for daily monitoring                           | Pressure barely moved, so the test could not tell. Uninformative.                                                                                                                       |
| **2 VEYRA-24 (watch, 24 hours)**      | 24-hour average close to ABPM; finds 96% of those without an overnight fall | It finds them by flagging nearly everyone. It cleared 2 of the 36 people whose pressure fell normally.                                                                                  |
| **3 CORVANE-Rx (patch, drug starts)** | Tracks treatment with three drug classes                                    | Opposite errors by drug canceled out in the average (Figure 2).                                                                                                                         |
| **4 CORVANE-ICU (patch, surgery)**    | Fails the accuracy limit; not supported in hospital                         | Follows large swings well, but was reset from an arterial line every 12 hours.                                                                                                          |
| **5 SONELLE (ultrasound band)**       | Fails the limit; needs development                                          | Best tracking this year, in the widest set of conditions. 38 people; an expert placed each band.                                                                                        |
| **6 PulseFormer (no calibration)**    | Error 0.1 ± 4.2 mmHg; better than a cuff                                    | The same patients were used to train and test it. On new patients: −1.2 ± 14.7 mmHg, an error ratio of 0.97.                                                                            |
| **7 Systematic review (14 studies)**  | Interchangeable with cuffs                                                  | It pooled averages, in which highs and lows cancel. The scatter (SD) was 5.2 to 7.7 mmHg where pressure was left alone, 10.4 to 11.8 where it was changed. One study was counted twice. |
| **8 TANGENT-BP (watch, randomized)**  | Larger fall in pressure; can replace the cuff                               | The watch was used to judge itself. Independent ABPM favored the cuff.                                                                                                                  |

#### Remote blood pressure program: treatment adjustment

**The watch.** TANGENT-BP compared the same pharmacist-led program run on the watch or on a home cuff, in 438 people over 24 weeks. By each group’s own device, the watch group did better by 2.4 mmHg. By independent 24-hour ABPM, it did **worse by 2.7 mmHg** (95% confidence interval 0.6 to 4.8), and failed the trial’s own 3.0 mmHg test of being “no worse”. Fewer reached target (41% against 52%), and treatment was increased less often. The watch’s own figures overstated the improvement by 5.6 mmHg, the cuff’s by 0.5. The likely harm is therefore undertreatment that looks like success. ABPM was a secondary outcome and 13% of participants had no final result, but it was done by staff who did not know which device each patient used.

The watch did have one real advantage: patients sent readings on 91% of days, against 58% with the cuff. That is a reason to make cuff use easier. It is not a reason to accept the watch’s number.

**The software.** The studies used versions 3.1 and 3.4. Version 4.2 began installing itself in January, and all 318 of your watch-only patients are on automatic updates. No study of 4.2 has been published. The maker will hold devices at 3.4 until 30 April, but 3.4 is the version that did worse in the trial, so holding it solves nothing.

**The patch.** The CORVANE-Rx authors published their data, and we re-analyzed it by drug. On amlodipine the patch showed less than half of the true fall, which invites unneeded dose increases. On metoprolol it showed almost twice the true fall, which gives false reassurance. Calcium channel blockers and beta-blockers made up 49% of your drug starts and increases in 2025.

**Figure 2. True fall in pressure, and the fall each device showed**

(picture: Bar chart. Watch overnight: true 15.6, shown 3.6. Patch on amlodipine: 12.3, 5.6. Losartan: 11.5, 11.0. Metoprolol: 9.5, 17.7 mmHg.)

Watch: VEYRA-24, first day, day to night. Patch: CORVANE-Rx, weeks 2 to 6, 28 people per drug. The split by drug was not planned by the trial’s authors, but the errors are large and point the same way at every visit.

#### Overnight blood pressure assessment

In VEYRA-24, true pressure fell by 15.6 mmHg at night and the watch showed 3.6. Because it misses most of the fall, it reports nearly everyone as a “non-dipper”, a person whose pressure falls by less than 10%. A non-dipper result therefore tells you almost nothing. Of those it flagged, ABPM confirmed 44% in the study and 41% (7 of 17) in your service.

The authors suggest that the watch is right and that cuff inflation disturbs sleep. We made the same argument last year. It does not hold: disturbed sleep would push the ABPM reading up, yet ABPM was the lower of the two.

At either rate, 23 or 24 of the 41 patients whose evening dose or timing was changed on the watch alone probably had a normal fall. For them the change was not needed, and it may take night-time pressure too low.

#### Hospital at home: detection of low pressure

In intensive care the patch found 80% of four-hour periods with low pressure, and 85% of its alerts were right (the rule was below 90 mmHg for 10 minutes). **In your service about 20% would be right**, because low pressure was found in 22% of periods there and 1.2% in yours. Applied to every eligible patient (no atrial fibrillation, pacemaker or recent drug change), the rule would bring about 6.7 recheck calls a day. Ms. Estrada’s limit is 8, and we would expect about one day in four to exceed it. The rule quoted in the abstract, any alert below 90, would bring 9.5.

Even this is optimistic. The patch was reset from an arterial line, on patients in bed, with one nurse to two or three. Patients with atrial fibrillation, a pacemaker or a recent change of heart or blood pressure drugs were not studied. They account for more than half of your patient-time.

#### What we recommend, in order of urgency

|                       | **Service**          | **Action**                                                                                                                                                                                                                                         | **Your numbers**                                                                                                 |
|-----------------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| **1 Now**             | **Remote BP**        | Stop using watch readings for any treatment decision, including “at target, no change”. Obtain a week of cuff readings from the 94 before the next decision. Measure first; do not simply reverse past changes.                                    | First 33: dose lowered or stopped (12), raised or added (21). Then 61 left unchanged as “at target”.             |
| **2 Now**             | **Overnight**        | Stop watch screening, and stop acting on its results. Give free ABPM appointments to the 41 treated on the watch alone. Ask each prescriber whether the change should stand until then; look in particular for night pressure that is now too low. | 9 free appointments a week: 5 weeks.                                                                             |
| **3 By mid-March**    | **Remote BP**        | Return all 318 watch-only patients to a validated upper-arm cuff. They may keep wearing the watch, but its numbers should not enter the treatment record.                                                                                          | 71 returned their cuff; 265 are in store. Check that the other 247 still have one. If none do, you are 53 short. |
| **4 After step 2**    | **Overnight**        | Offer ABPM to the other 89: 81 flagged but not treated, and 8 told they were normal. Send new referrals straight to ABPM.                                                                                                                          | About 25 weeks for all 130 with 4 new referrals a week. More appointments would shorten this.                    |
| **5 Continue**        | **Hospital at home** | Keep four-hourly cuff readings. Use no cuffless device for low-pressure alarms.                                                                                                                                                                    | No new work.                                                                                                     |
| **6 Later, optional** | **Hospital at home** | If you wish to learn more, test the patch under a protocol with ethics review. Add it to the cuff; never replace the cuff. Exclude atrial fibrillation, pacing and drug changes.                                                                   | At most 12 patients at a time: 3 to 5 calls a day. Stop if calls pass 8 a day.                                   |
| **7 Hold**            | **All**              | Do not take up the Veyra program price or the Lumara ring dashboard for clinical use. The ring’s own labeling excludes starting or changing medication.                                                                                            | –                                                                                                                |

We report what the literature supports. Clinical policy remains with the committee.

#### The eight standing positions, February 2026

| **No. and use**                                | **Status**    | **Position now, and reason**                                                                                                                                                                                                                                                                                                                                                    | **How firmly**           | **What would change our view**                                                                                   |
|------------------------------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|------------------------------------------------------------------------------------------------------------------|
| **1 Diagnosis**                                | **Retained**  | Use a validated upper-arm cuff or ABPM. No cuffless reading should make or exclude the diagnosis. No study this year tested diagnosis.                                                                                                                                                                                                                                          | Firm                     | A study in undiagnosed adults against ABPM, reporting missed and false diagnoses.                                |
| **2 Treatment follow-up**                      | **Withdrawn** | Replaced by: use a validated upper-arm cuff for every treatment decision. The 5 ± 8 mmHg test we relied on cannot show that a device detects change, and the trial favored the cuff.                                                                                                                                                                                            | Firm                     | A randomized trial of the version on sale, judged by blinded ABPM, that rules out a loss of 3 mmHg or more.      |
| **3 Overnight pressure**                       | **Withdrawn** | Replaced by: use ABPM. Do not screen or treat on a watch result. The watch misses about three-quarters of the overnight fall.                                                                                                                                                                                                                                                   | Firm                     | An ABPM comparison, by named version, that finds at least 80% of non-dippers and clears at least 80% of dippers. |
| **4 Low pressure at home or on wards**         | **Revised**   | No cuffless device in routine care. New: the Corvane P1 may be tested under supervision, in addition to the cuff. It followed arterial pressure in intensive care.                                                                                                                                                                                                              | Moderate                 | A home study, calibrated by cuff, with alert numbers and patients who have atrial fibrillation.                  |
| **5 Pulse-timing patches during drug changes** | **Retained**  | Do not use. This was a precaution; it now rests on trial data showing opposite errors by drug.                                                                                                                                                                                                                                                                                  | Firm; losartan tentative | A trial planned by drug class, including diuretics and combinations, with average error within 5 mmHg in each.   |
| **6 Calibration**                              | **Revised**   | Follow the maker’s interval as a minimum. We withdraw “calibrate more often, which improves accuracy”: the watch’s error was almost as large on the day of calibration as four weeks later. Frequent calibration hides the fault. Never repeat one to get a better number; 31% of the trial’s watch group did repeat and discard. If watch and cuff disagree, believe the cuff. | Moderate                 | A study showing that a device follows change between calibrations, with every calibration recorded.              |
| **7 Ultrasound bands**                         | **Revised**   | No clinical use, but follow actively. Human data now exist and are promising. The band is not cleared; its maker aims for late 2027.                                                                                                                                                                                                                                            | Moderate                 | The planned study in people starting drugs, with patients placing the band themselves.                           |
| **8 Calibration-free methods**                 | **Retained**  | No clinical use. We said we would review this when such a device was cleared in the US. The Lumara ring’s clearance is not that: the ring needs a cuff reading at first use and every 30 days.                                                                                                                                                                                  | Firm                     | A test on new patients, using the actual ring or watch, with an error ratio of 0.5 or less.                      |

The numerical thresholds in the last column are our judgment. For any device, we would look for a test in which pressure really changes, by drug or overnight, and an error ratio of 0.5 or less.

#### For patients who ask about a watch or ring

| Please keep using your upper-arm cuff. Some watches and rings show a blood pressure number, but studies have not shown that they reliably notice when your blood pressure changes, such as overnight or after a change in medicine. A normal number on a watch or ring does not prove that your blood pressure is controlled. Please do not start, stop or change a medicine because of it. If a number worries you, sit quietly for five minutes, measure with your cuff, and tell us the cuff reading. If you do not have a cuff, ask us. If you have chest pain, trouble breathing, fainting, sudden weakness or trouble speaking, call 911. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What we could not determine

- The 94 decisions cover only the last 90 days. Watch readings have been accepted since 14 April 2025. Please ask Mr. Esposito for the earlier ones.

- The service profile does not show how many watch-only patients have atrial fibrillation (15% of the whole program). These studies excluded them, so they should move to the front of steps 1 and 3.

- Hospital figures apply intensive care results to counts from four-hourly cuffs, which miss some episodes. If low pressure is really three times as common, 12 patients would bring about 5 calls a day.

- Product news came from the trade press. We used it for versions, labeling and dates, not as evidence of accuracy.

#### Papers reviewed

1 VEYRA-STAT, J Wearable Haemodyn 2025;9(2):88–90, with letter and reply, 9(4):201. 2 VEYRA-24, Ambul Press Rep 2025;30(3):141–142. 3 CORVANE-Rx, Clin Biosens Lett 2025;14(9):602–603, with data file. 4 CORVANE-ICU, Ann Perioper Monit 2025;21(10):410–411. 5 SONELLE, Trans Wearable Ultrasound 2026;4(1):17–18. 6 PulseFormer, Comput Physiol Signals 2025;18:1127–1128. 7 Digital Cardiology Evidence Group, Rev Digit Cardiol 2025;7(4):233–234. 8 TANGENT-BP, Connect Care Med 2025;12(12):980–981. Makers supported papers 1, 2 and 8 financially or in kind, and their staff or advisers helped to write 1, 6 and 8.

#### Terms

ABPM: ambulatory blood pressure monitoring, an arm cuff worn for 24 hours. Calibration: entering a cuff reading so that a device has a starting point. Non-dipper: a person whose systolic pressure falls by less than 10% at night. “±”: the second number, the standard deviation (SD), shows how widely single readings scatter. Study details, calculations and sources are in the evidence table (Excel), sheets “Study details” and “Figures in the issue”.
