# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## desk\_splits.csv

[Open the file](output/desk_splits.csv) · CSV table, 2 KB

| split | desk | segments | note |
|---|---|---|---|
| Today | 1 | OC-01 OC-02 OC-03 | As staffed 1 June 2026. Used to check the model against the shift observations |
| Today | 2 | OC-04 OC-05 OC-06 |   |
| Today | 3 | OC-07 OC-08 OC-09 |   |
| Today | 4 | OC-10 OC-11 OC-12 |   |
| Today | 5 | OC-13 OC-14 OC-15 |   |
| Draft | 1 | OC-01 OC-02 OC-03 | B. Palmer draft of 1 June 2026 |
| Draft | 2 | OC-04 OC-05 OC-06 |   |
| Draft | 3 | OC-07 OC-08 OC-09 NB-5 |   |
| Draft | 4 | OC-10 OC-11 OC-12 NB-4 |   |
| Draft | 5 | OC-13 OC-14 OC-15 |   |
| Draft | 6 | NB-1 NB-2 NB-3 |   |
| Rec-1Sep | 1 | OC-01 OC-02 OC-03 | Recommended from 06:00 on 1 September 2026. NB-4 held by the seller in Houston |
| Rec-1Sep | 2 | OC-04 OC-05 |   |
| Rec-1Sep | 3 | OC-06 OC-07 OC-08 OC-09 |   |
| Rec-1Sep | 4 | OC-10 OC-11 OC-12 OC-13 |   |
| Rec-1Sep | 5 | OC-14 OC-15 NB-5 |   |
| Rec-1Sep | 6 | NB-1 NB-2 NB-3 |   |
| Rec-Final | 1 | OC-01 OC-02 OC-03 | Recommended once Desk 2 has finished the NB-4 training set |
| Rec-Final | 2 | OC-04 OC-05 NB-4 |   |
| Rec-Final | 3 | OC-06 OC-07 OC-08 OC-09 |   |
| Rec-Final | 4 | OC-10 OC-11 OC-12 OC-13 |   |
| Rec-Final | 5 | OC-14 OC-15 NB-5 |   |
| Rec-Final | 6 | NB-1 NB-2 NB-3 |   |
| Fallback-1Sep | 1 | OC-01 OC-02 OC-03 | If the third training set (OC-06 to Desk 3) is late: OC-06 stays on Desk 2 |
| Fallback-1Sep | 2 | OC-04 OC-05 OC-06 |   |
| Fallback-1Sep | 3 | OC-07 OC-08 OC-09 |   |
| Fallback-1Sep | 4 | OC-10 OC-11 OC-12 OC-13 |   |
| Fallback-1Sep | 5 | OC-14 OC-15 NB-5 |   |
| Fallback-1Sep | 6 | NB-1 NB-2 NB-3 |   |
| Nearest-3-sets | 1 | OC-01 OC-02 OC-03 | Closest of the splits that need only three training sets. Takes all five Nueces Bend segments on 1 September. Fails |
| Nearest-3-sets | 2 | OC-04 OC-05 NB-4 |   |
| Nearest-3-sets | 3 | OC-06 OC-07 OC-08 OC-09 |   |
| Nearest-3-sets | 4 | OC-10 OC-11 OC-12 NB-1 |   |
| Nearest-3-sets | 5 | OC-13 OC-14 OC-15 |   |
| Nearest-3-sets | 6 | NB-2 NB-3 NB-5 |   |

## Desk\_workload\_results.xlsx

[Open the file](output/Desk_workload_results.xlsx) · Excel workbook, 63 KB

**Sheet: Summary**

| Desk workload simulation, six-desk split for Nueces Bend |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prepared for Stephanie Reid, June 2026. Tests are those of the CRM Plan, Section 6.4, Rev 4, applied to each desk and each shift. Simulation: desk\_workload\_sim.py, 200 runs of the ten weeks, seed 2026. |   |   |   |   |   |   |
| Answer |   |   |   |   |   |   |
| Brittany's draft does not pass. Desks 3 and 4 fail Test B on both shifts and Test A on nights. |   |   |   |   |   |   |
| A six-desk split does pass. It needs four training sets; only three can be finished before 1 September. No split that takes all five Nueces Bend segments on 1 September passes with three sets or fewer (25,978 tried). |   |   |   |   |   |   |
| So NB-4 stays with the seller in Houston for September and October (\$77,000) and moves to Desk 2 after the fourth set finishes on 9 October. Both stages pass. A seventh desk is not needed. |   |   |   |   |   |   |
| Limits (Table 6-1). The PASS/FAIL cells in this workbook read these two cells |   |   |   |   |   |   |
| A. Hours busy more than 42 min, at most, % |   |   | 7 |   |   |   |
| B. P1 upsets started within 3 min, at least, % |   |   | 95 |   |   |   |
| The splits side by side: worst desk and shift on each test |   |   |   |   |   |   |
| Split | Training sets | Nueces Bend left with the seller | Highest Test A, % | Lowest Test B, % | Desk-shift results failed | Result |
| Brittany's draft | 2 | None | 9.7298 | 92.6075 | 6 | FAIL |
| Recommended, 1 September | 3 | NB-4 | 5.3429 | 98.1083 | 0 | PASS |
| Recommended, final | 4 | None | 5.3429 | 98.1083 | 0 | PASS |
| Fallback, 1 September | 2 | NB-4 | 5.1626 | 98.1768 | 0 | PASS |
| Nearest with three sets | 3 | None | 8.1443 | 98.0742 | 1 | FAIL |
| Who holds what |   |   |   |   |   |   |
| Desk | Today | Recommended from 06:00, 1 September | Recommended final, from 06:00, 13 October |   |   | Training set |
| Desk 1 | OC-01, OC-02, OC-03 | OC-01, OC-02, OC-03 | OC-01, OC-02, OC-03 |   |   | None |
| Desk 2 | OC-04, OC-05, OC-06 | OC-04, OC-05 | OC-04, OC-05, NB-4 |   |   | NB-4 (fourth, finishes 9 October) |
| Desk 3 | OC-07, OC-08, OC-09 | OC-06, OC-07, OC-08, OC-09 | OC-06, OC-07, OC-08, OC-09 |   |   | OC-06 (third) |
| Desk 4 | OC-10, OC-11, OC-12 | OC-10, OC-11, OC-12, OC-13 | OC-10, OC-11, OC-12, OC-13 |   |   | OC-13 (first) |
| Desk 5 | OC-13, OC-14, OC-15 | OC-14, OC-15, NB-5 | OC-14, OC-15, NB-5 |   |   | NB-5 (second) |
| Desk 6 | Corpus Christi crew | NB-1, NB-2, NB-3 | NB-1, NB-2, NB-3 |   |   | None; crew already qualified |
| Seller, Houston | - | NB-4 | None |   |   |   |
| Cost of leaving NB-4 with the seller (Schedule C) |   |   |   |   |   |   |
| Case | Calendar months | Charge per segment per month, \$ | Cost, \$ |   |   |   |
| NB-4 moves in October (plan) | 2 | 38500 | 77000 |   |   |   |
| NB-4 slips into November | 3 | 38500 | 115500 |   |   |   |
| Sheets |   |   |   |   |   |   |
| Side by side | The draft and the recommended split in one view |   |   |   |   |   |
| Results by desk and shift | Both tests, every desk, day and night, for each split |   |   |   |   |   |
| Inputs | Rules, standard times, assumptions and where each came from |   |   |   |   |   |
| Arrivals | Logged work by segment and shift, as it went into the model |   |   |   |   |   |
| Data checks | What was wrong or odd in the files and what was done |   |   |   |   |   |
| Shared power | The P1 upsets that arrive together, which is why the draft fails Test B |   |   |   |   |   |
| Training and steps | Order of training and what passes at each step |   |   |   |   |   |
| All splits tried | How many splits were tested and the ones that pass |   |   |   |   |   |
| Sensitivity | Results with the main assumptions changed |   |   |   |   |   |
| Alarm rates 6.6 | Alarm-rate comparison for Karen Turner |   |   |   |   |   |
| Shift check | Model against the 40 watched shifts |   |   |   |   |   |

**Sheet: Side by side**

| Both tests by desk and shift: the draft and the recommended split |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Figures come from the results sheet. Red is outside the limit: Test A over 7.0%, or Test B under 95.0%. |   |   |   |   |   |   |   |
| Brittany's draft |   |   |   |   |   |   |   |
| Desk | Segments | Average busy, day, % | Average busy, night, % | Test A, day, % | Test A, night, % | Test B, day, % | Test B, night, % |
| 1 | OC-01, OC-02, OC-03 | 32.313 | 31.741 | 1.0588 | 2.2463 | 99.9444 | 99.8684 |
| 2 | OC-04, OC-05, OC-06 | 31.7693 | 30.2387 | 1.4295 | 1.8753 | 99.4087 | 99.2536 |
| 3 | OC-07, OC-08, OC-09, NB-5 | 38.8706 | 41.2071 | 3.2488 | 7.618 | 93.3141 | 92.925 |
| 4 | OC-10, OC-11, OC-12, NB-4 | 37.7458 | 42.9034 | 3.6918 | 9.7298 | 92.9441 | 92.6075 |
| 5 | OC-13, OC-14, OC-15 | 29.6439 | 28.9 | 0.731 | 1.4199 | 99.7752 | 99.7121 |
| 6 | NB-1, NB-2, NB-3 | 26.3728 | 35.9264 | 0.3523 | 4.6198 | 99.8435 | 99.0972 |
| Recommended, from 1 September (NB-4 with the seller) |   |   |   |   |   |   |   |
| Desk | Segments | Average busy, day, % | Average busy, night, % | Test A, day, % | Test A, night, % | Test B, day, % | Test B, night, % |
| 1 | OC-01, OC-02, OC-03 | 32.313 | 31.741 | 1.0588 | 2.2463 | 99.9444 | 99.8684 |
| 2 | OC-04, OC-05 | 19.9707 | 18.43 | 0.0931 | 0.2268 | 100 | 99.6037 |
| 3 | OC-06, OC-07, OC-08, OC-09 | 41.0694 | 38.5205 | 5.0919 | 5.3429 | 98.1083 | 99.1132 |
| 4 | OC-10, OC-11, OC-12, OC-13 | 37.4432 | 38.0143 | 3.1011 | 5.1626 | 99.724 | 98.1768 |
| 5 | OC-14, OC-15, NB-5 | 29.686 | 33.0458 | 0.6654 | 2.5251 | 99.4454 | 99.4173 |
| 6 | NB-1, NB-2, NB-3 | 26.3728 | 35.9264 | 0.3523 | 4.6198 | 99.8435 | 99.0972 |
| Recommended, final, from 13 October |   |   |   |   |   |   |   |
| Desk | Segments | Average busy, day, % | Average busy, night, % | Test A, day, % | Test A, night, % | Test B, day, % | Test B, night, % |
| 1 | OC-01, OC-02, OC-03 | 32.313 | 31.741 | 1.0588 | 2.2463 | 99.9444 | 99.8684 |
| 2 | OC-04, OC-05, NB-4 | 29.816 | 33.6827 | 0.8536 | 3.2824 | 99.2246 | 98.812 |
| 3 | OC-06, OC-07, OC-08, OC-09 | 41.0694 | 38.5205 | 5.0919 | 5.3429 | 98.1083 | 99.1132 |
| 4 | OC-10, OC-11, OC-12, OC-13 | 37.4432 | 38.0143 | 3.1011 | 5.1626 | 99.724 | 98.1768 |
| 5 | OC-14, OC-15, NB-5 | 29.686 | 33.0458 | 0.6654 | 2.5251 | 99.4454 | 99.4173 |
| 6 | NB-1, NB-2, NB-3 | 26.3728 | 35.9264 | 0.3523 | 4.6198 | 99.8435 | 99.0972 |

**Sheet: Results by desk and shift**

| Results by desk and by shift |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average busy includes rounds and handover. The 90% range shows what other ten-week samples of the same traffic could have given; the test is applied to the result, not the range. 1,634 clock hours scored (816 day, 818 night). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Split | Desk | Segments | Shift | Average busy, % | Test A: hours over 42 min, % | 90% range | Test A | Test B: P1 started in 3 min, % | 90% range | Test B | P1 upsets in ten weeks | P1 wait, 95th percentile, min | P2 wait, average, min | P2 wait, 95th percentile, min |
| Brittany's draft | 1 | OC-01, OC-02, OC-03 | Day | 32.313 | 1.0588 | 0.8 to 1.3 | PASS | 99.9444 | 99.9 to 100.0 | PASS | 108 | 0 | 0.8482 | 4.9467 |
| Brittany's draft | 1 | OC-01, OC-02, OC-03 | Night | 31.741 | 2.2463 | 1.8 to 2.8 | PASS | 99.8684 | 99.7 to 100.0 | PASS | 114 | 0 | 1.1422 | 6.8017 |
| Brittany's draft | 2 | OC-04, OC-05, OC-06 | Day | 31.7693 | 1.4295 | 1.0 to 1.9 | PASS | 99.4087 | 98.5 to 100.0 | PASS | 104 | 0 | 0.8373 | 4.4651 |
| Brittany's draft | 2 | OC-04, OC-05, OC-06 | Night | 30.2387 | 1.8753 | 1.4 to 2.4 | PASS | 99.2536 | 98.5 to 99.8 | PASS | 138 | 0 | 1.2891 | 7.4167 |
| Brittany's draft | 3 | OC-07, OC-08, OC-09, NB-5 | Day | 38.8706 | 3.2488 | 2.6 to 3.9 | PASS | 93.3141 | 90.3 to 96.3 | FAIL | 156 | 5.4872 | 0.8592 | 4.3502 |
| Brittany's draft | 3 | OC-07, OC-08, OC-09, NB-5 | Night | 41.2071 | 7.618 | 6.5 to 8.8 | FAIL | 92.925 | 89.8 to 96.0 | FAIL | 160 | 7.2299 | 1.5222 | 8.7665 |
| Brittany's draft | 4 | OC-10, OC-11, OC-12, NB-4 | Day | 37.7458 | 3.6918 | 3.0 to 4.4 | PASS | 92.9441 | 90.4 to 95.5 | FAIL | 179 | 5.8828 | 0.9602 | 5.1316 |
| Brittany's draft | 4 | OC-10, OC-11, OC-12, NB-4 | Night | 42.9034 | 9.7298 | 8.4 to 11.1 | FAIL | 92.6075 | 90.1 to 95.2 | FAIL | 186 | 7.271 | 1.6501 | 9.7739 |
| Brittany's draft | 5 | OC-13, OC-14, OC-15 | Day | 29.6439 | 0.731 | 0.5 to 1.0 | PASS | 99.7752 | 99.5 to 100.0 | PASS | 109 | 0 | 0.6904 | 4.098 |
| Brittany's draft | 5 | OC-13, OC-14, OC-15 | Night | 28.9 | 1.4199 | 1.0 to 1.9 | PASS | 99.7121 | 99.4 to 100.0 | PASS | 99 | 0 | 0.7942 | 4.8179 |
| Brittany's draft | 6 | NB-1, NB-2, NB-3 | Day | 26.3728 | 0.3523 | 0.2 to 0.5 | PASS | 99.8435 | 99.7 to 100.0 | PASS | 115 | 0 | 0.8109 | 4.1657 |
| Brittany's draft | 6 | NB-1, NB-2, NB-3 | Night | 35.9264 | 4.6198 | 3.9 to 5.4 | PASS | 99.0972 | 97.4 to 100.0 | PASS | 108 | 0 | 1.1443 | 7.185 |
| Recommended, 1 September | 1 | OC-01, OC-02, OC-03 | Day | 32.313 | 1.0588 | 0.8 to 1.3 | PASS | 99.9444 | 99.9 to 100.0 | PASS | 108 | 0 | 0.8482 | 4.9467 |
| Recommended, 1 September | 1 | OC-01, OC-02, OC-03 | Night | 31.741 | 2.2463 | 1.8 to 2.8 | PASS | 99.8684 | 99.7 to 100.0 | PASS | 114 | 0 | 1.1422 | 6.8017 |
| Recommended, 1 September | 2 | OC-04, OC-05 | Day | 19.9707 | 0.0931 | 0.0 to 0.2 | PASS | 100 | 100.0 to 100.0 | PASS | 64 | 0 | 0.6307 | 3.9056 |
| Recommended, 1 September | 2 | OC-04, OC-05 | Night | 18.43 | 0.2268 | 0.1 to 0.4 | PASS | 99.6037 | 99.1 to 100.0 | PASS | 82 | 0 | 0.7122 | 5.8367 |
| Recommended, 1 September | 3 | OC-06, OC-07, OC-08, OC-09 | Day | 41.0694 | 5.0919 | 4.3 to 5.9 | PASS | 98.1083 | 96.9 to 99.2 | PASS | 157 | 0 | 1.0608 | 5.2958 |
| Recommended, 1 September | 3 | OC-06, OC-07, OC-08, OC-09 | Night | 38.5205 | 5.3429 | 4.5 to 6.2 | PASS | 99.1132 | 98.0 to 99.9 | PASS | 159 | 0 | 1.5557 | 8.6 |
| Recommended, 1 September | 4 | OC-10, OC-11, OC-12, OC-13 | Day | 37.4432 | 3.1011 | 2.5 to 3.7 | PASS | 99.724 | 99.5 to 99.9 | PASS | 154 | 0 | 0.9215 | 5.117 |
| Recommended, 1 September | 4 | OC-10, OC-11, OC-12, OC-13 | Night | 38.0143 | 5.1626 | 4.2 to 6.1 | PASS | 98.1768 | 97.0 to 99.3 | PASS | 164 | 0 | 1.1268 | 6.4185 |
| Recommended, 1 September | 5 | OC-14, OC-15, NB-5 | Day | 29.686 | 0.6654 | 0.5 to 0.9 | PASS | 99.4454 | 98.8 to 99.9 | PASS | 119 | 0 | 0.5746 | 3.21 |
| Recommended, 1 September | 5 | OC-14, OC-15, NB-5 | Night | 33.0458 | 2.5251 | 1.9 to 3.2 | PASS | 99.4173 | 98.7 to 99.9 | PASS | 127 | 0 | 0.9894 | 5.9879 |
| Recommended, 1 September | 6 | NB-1, NB-2, NB-3 | Day | 26.3728 | 0.3523 | 0.2 to 0.5 | PASS | 99.8435 | 99.7 to 100.0 | PASS | 115 | 0 | 0.8109 | 4.1657 |
| Recommended, 1 September | 6 | NB-1, NB-2, NB-3 | Night | 35.9264 | 4.6198 | 3.9 to 5.4 | PASS | 99.0972 | 97.4 to 100.0 | PASS | 108 | 0 | 1.1443 | 7.185 |
| Recommended, final | 1 | OC-01, OC-02, OC-03 | Day | 32.313 | 1.0588 | 0.8 to 1.3 | PASS | 99.9444 | 99.9 to 100.0 | PASS | 108 | 0 | 0.8482 | 4.9467 |
| Recommended, final | 1 | OC-01, OC-02, OC-03 | Night | 31.741 | 2.2463 | 1.8 to 2.8 | PASS | 99.8684 | 99.7 to 100.0 | PASS | 114 | 0 | 1.1422 | 6.8017 |
| Recommended, final | 2 | OC-04, OC-05, NB-4 | Day | 29.816 | 0.8536 | 0.6 to 1.2 | PASS | 99.2246 | 98.3 to 100.0 | PASS | 118 | 0 | 0.7932 | 4.674 |
| Recommended, final | 2 | OC-04, OC-05, NB-4 | Night | 33.6827 | 3.2824 | 2.7 to 3.9 | PASS | 98.812 | 97.7 to 99.6 | PASS | 133 | 0 | 1.0583 | 6.6864 |
| Recommended, final | 3 | OC-06, OC-07, OC-08, OC-09 | Day | 41.0694 | 5.0919 | 4.3 to 5.9 | PASS | 98.1083 | 96.9 to 99.2 | PASS | 157 | 0 | 1.0608 | 5.2958 |
| Recommended, final | 3 | OC-06, OC-07, OC-08, OC-09 | Night | 38.5205 | 5.3429 | 4.5 to 6.2 | PASS | 99.1132 | 98.0 to 99.9 | PASS | 159 | 0 | 1.5557 | 8.6 |
| Recommended, final | 4 | OC-10, OC-11, OC-12, OC-13 | Day | 37.4432 | 3.1011 | 2.5 to 3.7 | PASS | 99.724 | 99.5 to 99.9 | PASS | 154 | 0 | 0.9215 | 5.117 |
| Recommended, final | 4 | OC-10, OC-11, OC-12, OC-13 | Night | 38.0143 | 5.1626 | 4.2 to 6.1 | PASS | 98.1768 | 97.0 to 99.3 | PASS | 164 | 0 | 1.1268 | 6.4185 |
| Recommended, final | 5 | OC-14, OC-15, NB-5 | Day | 29.686 | 0.6654 | 0.5 to 0.9 | PASS | 99.4454 | 98.8 to 99.9 | PASS | 119 | 0 | 0.5746 | 3.21 |
| Recommended, final | 5 | OC-14, OC-15, NB-5 | Night | 33.0458 | 2.5251 | 1.9 to 3.2 | PASS | 99.4173 | 98.7 to 99.9 | PASS | 127 | 0 | 0.9894 | 5.9879 |
| Recommended, final | 6 | NB-1, NB-2, NB-3 | Day | 26.3728 | 0.3523 | 0.2 to 0.5 | PASS | 99.8435 | 99.7 to 100.0 | PASS | 115 | 0 | 0.8109 | 4.1657 |
| Recommended, final | 6 | NB-1, NB-2, NB-3 | Night | 35.9264 | 4.6198 | 3.9 to 5.4 | PASS | 99.0972 | 97.4 to 100.0 | PASS | 108 | 0 | 1.1443 | 7.185 |
| Fallback, 1 September | 1 | OC-01, OC-02, OC-03 | Day | 32.313 | 1.0588 | 0.8 to 1.3 | PASS | 99.9444 | 99.9 to 100.0 | PASS | 108 | 0 | 0.8482 | 4.9467 |
| Fallback, 1 September | 1 | OC-01, OC-02, OC-03 | Night | 31.741 | 2.2463 | 1.8 to 2.8 | PASS | 99.8684 | 99.7 to 100.0 | PASS | 114 | 0 | 1.1422 | 6.8017 |
| Fallback, 1 September | 2 | OC-04, OC-05, OC-06 | Day | 31.7693 | 1.4295 | 1.0 to 1.9 | PASS | 99.4087 | 98.5 to 100.0 | PASS | 104 | 0 | 0.8373 | 4.4651 |
| Fallback, 1 September | 2 | OC-04, OC-05, OC-06 | Night | 30.2387 | 1.8753 | 1.4 to 2.4 | PASS | 99.2536 | 98.5 to 99.8 | PASS | 138 | 0 | 1.2891 | 7.4167 |
| Fallback, 1 September | 3 | OC-07, OC-08, OC-09 | Day | 29.2664 | 0.5165 | 0.3 to 0.7 | PASS | 99.7692 | 99.6 to 99.9 | PASS | 117 | 0 | 0.662 | 3.7024 |
| Fallback, 1 September | 3 | OC-07, OC-08, OC-09 | Night | 26.7161 | 1.0403 | 0.7 to 1.4 | PASS | 99.1019 | 97.5 to 100.0 | PASS | 103 | 0 | 0.8786 | 5.4153 |
| Fallback, 1 September | 4 | OC-10, OC-11, OC-12, OC-13 | Day | 37.4432 | 3.1011 | 2.5 to 3.7 | PASS | 99.724 | 99.5 to 99.9 | PASS | 154 | 0 | 0.9215 | 5.117 |
| Fallback, 1 September | 4 | OC-10, OC-11, OC-12, OC-13 | Night | 38.0143 | 5.1626 | 4.2 to 6.1 | PASS | 98.1768 | 97.0 to 99.3 | PASS | 164 | 0 | 1.1268 | 6.4185 |
| Fallback, 1 September | 5 | OC-14, OC-15, NB-5 | Day | 29.686 | 0.6654 | 0.5 to 0.9 | PASS | 99.4454 | 98.8 to 99.9 | PASS | 119 | 0 | 0.5746 | 3.21 |
| Fallback, 1 September | 5 | OC-14, OC-15, NB-5 | Night | 33.0458 | 2.5251 | 1.9 to 3.2 | PASS | 99.4173 | 98.7 to 99.9 | PASS | 127 | 0 | 0.9894 | 5.9879 |
| Fallback, 1 September | 6 | NB-1, NB-2, NB-3 | Day | 26.3728 | 0.3523 | 0.2 to 0.5 | PASS | 99.8435 | 99.7 to 100.0 | PASS | 115 | 0 | 0.8109 | 4.1657 |
| Fallback, 1 September | 6 | NB-1, NB-2, NB-3 | Night | 35.9264 | 4.6198 | 3.9 to 5.4 | PASS | 99.0972 | 97.4 to 100.0 | PASS | 108 | 0 | 1.1443 | 7.185 |
| Nearest with three sets | 1 | OC-01, OC-02, OC-03 | Day | 32.313 | 1.0588 | 0.8 to 1.3 | PASS | 99.9444 | 99.9 to 100.0 | PASS | 108 | 0 | 0.8482 | 4.9467 |
| Nearest with three sets | 1 | OC-01, OC-02, OC-03 | Night | 31.741 | 2.2463 | 1.8 to 2.8 | PASS | 99.8684 | 99.7 to 100.0 | PASS | 114 | 0 | 1.1422 | 6.8017 |
| Nearest with three sets | 2 | OC-04, OC-05, NB-4 | Day | 29.816 | 0.8536 | 0.6 to 1.2 | PASS | 99.2246 | 98.3 to 100.0 | PASS | 118 | 0 | 0.7932 | 4.674 |
| Nearest with three sets | 2 | OC-04, OC-05, NB-4 | Night | 33.6827 | 3.2824 | 2.7 to 3.9 | PASS | 98.812 | 97.7 to 99.6 | PASS | 133 | 0 | 1.0583 | 6.6864 |
| Nearest with three sets | 3 | OC-06, OC-07, OC-08, OC-09 | Day | 41.0694 | 5.0919 | 4.3 to 5.9 | PASS | 98.1083 | 96.9 to 99.2 | PASS | 157 | 0 | 1.0608 | 5.2958 |
| Nearest with three sets | 3 | OC-06, OC-07, OC-08, OC-09 | Night | 38.5205 | 5.3429 | 4.5 to 6.2 | PASS | 99.1132 | 98.0 to 99.9 | PASS | 159 | 0 | 1.5557 | 8.6 |
| Nearest with three sets | 4 | OC-10, OC-11, OC-12, NB-1 | Day | 35.4419 | 2.046 | 1.5 to 2.6 | PASS | 98.1994 | 96.9 to 99.3 | PASS | 168 | 0 | 0.946 | 5.2174 |
| Nearest with three sets | 4 | OC-10, OC-11, OC-12, NB-1 | Night | 36.4274 | 4.5269 | 3.8 to 5.3 | PASS | 98.7558 | 97.7 to 99.6 | PASS | 172 | 0 | 1.2063 | 6.9101 |
| Nearest with three sets | 5 | OC-13, OC-14, OC-15 | Day | 29.6439 | 0.731 | 0.5 to 1.0 | PASS | 99.7752 | 99.5 to 100.0 | PASS | 109 | 0 | 0.6904 | 4.098 |

… (13 more rows in the original file)

**Sheet: Inputs**

| What went into the model |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are the values used. To change them, edit the script or the source file and rerun; this sheet is a record and does not drive the results. |   |   |   |   |   |   |
| Standard times, minutes: mean net time from the May 2026 study, by task and shift |   |   |   |   |   |   |
| Task | Day, timed | Day, mean | Night, timed | Night, mean | Night / day | Study summary (both shifts together) |
| P1 upset | 80 | 8.5288 | 30 | 11.1733 | 1.3101 | 9.25 |
| P2 upset | 100 | 5.033 | 42 | 6.4071 | 1.273 | 5.4394 |
| P3 upset | 70 | 2.41 | 120 | 3.1483 | 1.3064 | 2.8763 |
| Batch change | 110 | 7.3936 | 32 | 9.4812 | 1.2824 | 7.8641 |
| Pump change | 90 | 4.0211 | 38 | 5.1474 | 1.2801 | 4.3555 |
| Call | 50 | 2.614 | 118 | 3.3898 | 1.2968 | 3.1589 |
| Round, per segment, on the hour |   | 2 |   | 2 |   | CRM Plan 6.3 |
| Handover, 05:45 and 17:45 |   | 15 |   | 15 |   | CRM Plan 6.3. Charged to the outgoing controller |
| The study's shift check says nights are no slower (4.95 min against 5.32). That compares all tasks lumped together, and the night sample is mostly calls and P3 upsets, which are short. Task by task, nights take 27% to 31% longer. Using one time for both shifts overstates the days and understates … |   |   |   |   |   |   |
| Spread of handling times (standard deviation / mean) |   | 0.4423 |   | 0.4423 |   | From the 880 observations; a lognormal curve is drawn for each task |
| Rules |   |   |   |   |   |   |
| Rule | Value |   |   |   |   | Source |
| Order of work | P1; then P2; then batch, pump and calls as they arise; then P3; then rounds. P1 interrupts everything except another P1 |   |   |   |   | CRM Plan 6.3 |
| Interrupted task | Picked up where it was left once no P1 is waiting, ahead of anything else in the queue |   |   |   |   | 6.3, as read here |
| End of an upset | Five quiet minutes on the segment |   |   |   |   | 6.2 (Rev 3 onward) |
| Priority | By alarm type, for both companies |   |   |   |   | Table 6-2 |
| Maintenance alarms | Left out before upsets are formed |   |   |   |   | 6.3 |
| Shifts | Day 06:00 to 18:00, night 18:00 to 06:00, San Antonio time |   |   |   |   | 6.2 |
| Desk limits | Five segments; shared leak models stay together (OC-04/05, OC-11/12, NB-2/3); HVL segments (OC-04, OC-05, OC-10, NB-4) only on Desks 2, 4 and 6 |   |   |   |   | 6.5, segments workbook |
| Training sets by 1 September | Three; the fourth finishes 9 October |   |   |   |   | K. Turner, 3 June |
| Seller may keep | Nueces Bend segments only, to 30 November at the latest, \$38,500 per segment per calendar month or part; NB-2 and NB-3 only together; notice by 31 July |   |   |   |   | N. Peters, 5 June |
| Assumptions made here, where the files do not say |   |   |   |   |   |   |
| Assumption | What was done |   |   |   |   | Does it matter? |
| Nueces Bend calls | Not supplied. Each run gives each Nueces Bend segment the call record of one of our fifteen segments, picked at random and moved by whole weeks, so the time-of-day pattern is ours ("about like anybody's"). |   |   |   |   | Little. The result holds at half and at twice the volume. Worth getting the phone records before October. |
| Nueces Bend handling times | Same standard times as ours. The study covered Desks 1 to 5 only. |   |   |   |   | Yes. Desk 6 nights pass at 10% longer and fail at 12% longer. |
| Traffic after cutover | Same as 16 February to 27 April. Ten weeks, so no summer peak or hurricane season. |   |   |   |   | Unknown. The next yearly assessment will show it. |
| Where handover ranks | Straight after P1, because it is tied to the clock. |   |   |   |   | None. Minutes worked and P1 starts do not depend on it. |
| Standard time when a task crosses 06:00 or 18:00 | The time of the shift in which the task arose. |   |   |   |   | Negligible. |
| Move date for NB-4 | 06:00 on Tuesday 13 October, the second working day after the fourth set finishes on Friday 9 October. |   |   |   |   | No cost effect. October is charged whole. |

**Sheet: Arrivals**

| Logged work by segment and shift, 16 February to 27 April 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Upsets after removing maintenance alarms and grouping at five quiet minutes. Counts cover the whole ten weeks. Our alarms are missing from 00:37 on 24 March to 20:01 on 25 March; those hours are not scored. Nueces Bend calls are assigned in the model, not logged. |   |   |   |   |   |   |   |   |   |   |
| Segment | Name | Shift | P1 upsets | P2 upsets | P3 upsets | Batch | Pump | Calls | All tasks | Standard minutes |
| OC-01 | Cotulla Mainline | Day | 23 | 186 | 312 | 91 | 173 | 253 | 1038 | 3914.03 |
| OC-01 | Cotulla Mainline | Night | 24 | 136 | 156 | 81 | 79 | 88 | 564 | 3103.6 |
| OC-02 | Pearsall Lateral | Day | 32 | 87 | 133 | 87 | 87 | 223 | 649 | 2607.33 |
| OC-02 | Pearsall Lateral | Night | 37 | 99 | 204 | 72 | 61 | 101 | 574 | 3028.99 |
| OC-03 | Pearsall-Elmendorf | Day | 53 | 142 | 260 | 84 | 124 | 230 | 893 | 3514.21 |
| OC-03 | Pearsall-Elmendorf | Night | 53 | 90 | 219 | 83 | 130 | 107 | 682 | 3677.13 |
| OC-04 | Yoakum NGL North | Day | 27 | 131 | 123 | 71 | 71 | 240 | 663 | 2623.84 |
| OC-04 | Yoakum NGL North | Night | 49 | 49 | 90 | 29 | 58 | 100 | 375 | 2057.28 |
| OC-05 | Yoakum NGL South | Day | 37 | 140 | 187 | 59 | 101 | 236 | 760 | 2930.11 |
| OC-05 | Yoakum NGL South | Night | 34 | 88 | 157 | 52 | 81 | 120 | 532 | 2754.75 |
| OC-06 | San Marcos Products | Day | 40 | 200 | 248 | 122 | 163 | 257 | 1030 | 4174.69 |
| OC-06 | San Marcos Products | Night | 56 | 151 | 236 | 112 | 111 | 82 | 748 | 4247.42 |
| OC-07 | Kenedy Gathering Trunk | Day | 36 | 74 | 125 | 51 | 91 | 247 | 624 | 2369.38 |
| OC-07 | Kenedy Gathering Trunk | Night | 32 | 70 | 136 | 50 | 82 | 112 | 482 | 2510.03 |
| OC-08 | Live Oak Mainline | Day | 56 | 123 | 187 | 87 | 103 | 233 | 789 | 3213.82 |
| OC-08 | Live Oak Mainline | Night | 55 | 65 | 142 | 54 | 69 | 107 | 492 | 2707.93 |
| OC-09 | Pettus Lateral | Day | 25 | 124 | 249 | 68 | 94 | 240 | 800 | 2945.51 |
| OC-09 | Pettus Lateral | Night | 18 | 80 | 125 | 45 | 56 | 97 | 421 | 2150.96 |
| OC-10 | Karnes Propane | Day | 55 | 86 | 131 | 52 | 74 | 207 | 605 | 2440.76 |
| OC-10 | Karnes Propane | Night | 55 | 84 | 118 | 59 | 52 | 95 | 463 | 2673.33 |
| OC-11 | Victoria Trunk East | Day | 38 | 70 | 193 | 83 | 122 | 255 | 761 | 2912.35 |
| OC-11 | Victoria Trunk East | Night | 36 | 86 | 133 | 67 | 51 | 106 | 479 | 2629.06 |
| OC-12 | Victoria Trunk West | Day | 32 | 79 | 139 | 61 | 108 | 227 | 646 | 2484.19 |
| OC-12 | Victoria Trunk West | Night | 44 | 65 | 123 | 44 | 75 | 110 | 461 | 2471.44 |
| OC-13 | Laredo Products | Day | 29 | 144 | 182 | 93 | 114 | 217 | 779 | 3123.96 |
| OC-13 | Laredo Products | Night | 30 | 124 | 236 | 75 | 106 | 107 | 678 | 3492.12 |
| OC-14 | Carrizo Crude | Day | 37 | 66 | 171 | 79 | 98 | 235 | 686 | 2652.31 |
| OC-14 | Carrizo Crude | Night | 40 | 83 | 115 | 72 | 54 | 127 | 491 | 2731.9 |
| OC-15 | Elmendorf-Southside | Day | 43 | 111 | 231 | 91 | 58 | 223 | 757 | 2971.08 |
| OC-15 | Elmendorf-Southside | Night | 30 | 51 | 107 | 50 | 63 | 99 | 400 | 2132.78 |
| NB-1 | Gardendale Mainline | Day | 47 | 82 | 94 | 34 | 61 | not supplied | 318 | 1536.77 |
| NB-1 | Gardendale Mainline | Night | 39 | 94 | 144 | 49 | 86 | not supplied | 412 | 2398.65 |
| NB-2 | Tilden Crude | Day | 42 | 95 | 145 | 66 | 71 | not supplied | 419 | 1959.27 |
| NB-2 | Tilden Crude | Night | 36 | 170 | 317 | 148 | 129 | not supplied | 800 | 4556.71 |
| NB-3 | Christine Lateral | Day | 31 | 80 | 160 | 60 | 61 | not supplied | 392 | 1741.54 |
| NB-3 | Christine Lateral | Night | 36 | 172 | 223 | 115 | 154 | not supplied | 700 | 4089.39 |
| NB-4 | Fashing NGL | Day | 54 | 129 | 230 | 74 | 83 | not supplied | 570 | 2544.99 |
| NB-4 | Fashing NGL | Night | 52 | 226 | 374 | 169 | 183 | not supplied | 1004 | 5750.8 |
| NB-5 | Whitsett Condensate | Day | 44 | 134 | 187 | 69 | 114 | not supplied | 548 | 2468.92 |
| NB-5 | Whitsett Condensate | Night | 58 | 228 | 316 | 153 | 160 | not supplied | 915 | 5377.97 |
| Total |   |   | 1595 | 4494 | 7358 | 3061 | 3811 | 5081 | 25400 | 119671 |
| Nueces Bend is busiest at night: 3,831 logged tasks on nights against 2,247 on days. This only shows once the seller's UTC times are converted. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Data checks**

| What was odd in the files, and what was done |   |   |
|---|---|---|
| Counts are from the files as delivered. |   |   |
| File | What was found | What was done |
| Our alarm log | 22,445 alarms, 323 in maintenance mode. | Maintenance alarms removed, then grouped: 9,408 upsets. |
| Our alarm log | No alarms from 00:37:43 on 24 March to 20:01:23 on 25 March (server down). | The 45 clock hours from 00:00 on 24 March to 21:00 on 25 March are not scored on any desk. 1,634 hours remain, 9.7 weeks, against the eight required. |
| Our alarm log, ack\_s column | Seconds to acknowledgment. | Not used. The plan says acknowledging is not a start (6.2). |
| Nueces Bend alarm journal | 29,799 alarms, 126 in maintenance. | Maintenance alarms removed, then grouped: 4,039 upsets. |
| Nueces Bend alarm journal | Times are UTC, six hours ahead of us to 8 March and five after. | Converted. Left alone, the night work would have been counted mostly as day work. |
| Nueces Bend alarm journal | The seller's SEV column does not match our priorities: unit trips, tank levels and loss of communication are all HIGH, and leak warnings are only MED. | SEV ignored. Priority set by alarm type from Table 6-2. |
| Nueces Bend alarm journal | Four alarms are exact repeats of another row (same second, same tag). | Kept. They sit inside upsets, so they change no upset count. |
| Nueces Bend operator journal | Times are UTC. No telephone calls. | Times converted. Calls filled in from our own (see Inputs). |
| Both operations logs | Shift notes are mixed in: 570 in ours, 190 in theirs. | Left out (6.2). |
| All logs | Clocks went forward on 8 March, so the ten weeks have 1,679 hours, not 1,680. | Elapsed time used throughout. |
| Handling-time study | Interrupted time is in a separate column. | Net time used (elapsed less interrupted). |
| Handling-time study | One standard time for both shifts is not supported by its own observations. | Separate day and night times used (see Inputs). |
| 2025 assessment | Passed all five desks by a method the plan no longer allows: day and night pooled (Rev 3), 2023 times from day shift only, and each segment drawn at random on its own, so shared power trips could not show. | Not used for any number here. |
| Draft split tab | The "Average busy" column can be reproduced exactly. It leaves out Nueces Bend calls, uses one time for both shifts and averages day with night. | Recomputed by shift. The busiest case is Desk 4 on nights at 42.9%. |

**Sheet: Shared power**

| P1 upsets that arrive together on segments fed from the same substation |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts are P1 upsets on the first segment with a P1 upset on the second within three minutes. A P1 takes about 9 minutes on days and 11 on nights, so when two land on one desk the second starts too late. The cause is inferred from the supply column of the segments workbook and the timing. |   |   |   |   |   |   |   |   |
| Segment | Segment | Electric supply | Together in ten weeks | Expected by chance | Typical gap, seconds | Same desk in Brittany's draft? | Same desk in the recommended split? | What it means |
| OC-08 | NB-1 | Choke Canyon 69 kV sub | 18 | 0.5686 | 16.5 | No | No | Must be kept apart |
| OC-08 | NB-5 | Choke Canyon 69 kV sub | 19 | 0.6743 | 16 | YES | No | Fails Test B in the draft |
| NB-1 | NB-5 | Choke Canyon 69 kV sub | 22 | 0.5225 | 21 | No | No | Must be kept apart |
| OC-10 | NB-4 | Fashing Road 138 kV sub | 22 | 0.6945 | 15 | YES | No | Fails Test B in the draft |
| OC-03 | OC-13 | Nopal Flats 138 kV sub | 18 | 0.3725 | 8 | No | No | Must be kept apart |
| OC-03 | NB-2 | Nopal Flats 138 kV sub | 17 | 0.4924 | 17 | No | No | Must be kept apart |
| OC-13 | NB-2 | Nopal Flats 138 kV sub | 17 | 0.2741 | 11 | No | No | Must be kept apart |
| Across the other 183 pairs of segments the most often any pair coincides is 3 times, which is chance. |   |   |   |   |   |   |   |   |

**Sheet: Training and steps**

| Order of training and what passes at each step |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Both tests and the rules in 6.5 were checked at each step. Worst Test A and Test B are over all desks and both shifts. |   |   |   |   |   |   |
| Step | Training finished | Arrangement | Worst Test A, % | Worst Test B, % | Result | Note |
| 1. Now | None | Desks 1 to 5 as today | 2.2463 | 98.5704 | PASS | Passes today. |
| 2. After the first set | OC-13 to Desk 4 | OC-13 may move to Desk 4 any time after sign-off | 5.1626 | 98.1768 | PASS | Desk 5 is left with OC-14 and OC-15, part of a load already shown to pass. |
| 3. After the second set | NB-5 to Desk 5 | If nothing more is finished by 1 September, OC-06 stays on Desk 2 (fallback). NB-4 stays in Houston | 5.1626 | 98.1768 | PASS | The first two sets are enough to pass on 1 September. |
| 4. 1 September, 06:00 | OC-06 to Desk 3 (third, by 28 August) | Recommended arrangement. NB-4 stays in Houston | 5.3429 | 98.1083 | PASS | Third on purpose: it is the one that can be late, and Desk 3 has a controller on light duty to 30 June. |
| 5. 13 October, 06:00 | NB-4 to Desk 2 (fourth, 9 October) | Final arrangement | 5.3429 | 98.1083 | PASS | Desk 2 is HVL endorsed. It carries only OC-04 and OC-05 while its crew trains. |
| If the second set will be late | OC-13 to Desk 4 only, or none | NB-5 also stays in Houston; OC-13 may stay on Desk 5 | 4.6198 | 98.5704 | PASS | Needs NB-5 named in the 31 July notice too, at a further \$38,500 a month. This is the day to decide. |
| Dates |   |   |   |   |   |   |
| Date | Who | What |   |   |   |   |
| Thursday 18 June | Stephanie Reid, Rebecca Wong | Agree the split and \$77,000 for NB-4 |   |   |   |   |
| By Friday 26 June | Stephanie Reid to Karen Turner | Confirm the order of training |   |   |   |   |
| By Friday 31 July | Nick Peters | Written notice to the seller naming NB-4. Check training progress first and decide whether NB-5 has to be named too |   |   |   |   |
| Friday 28 August | Karen Turner | Three sets finished |   |   |   |   |
| Tuesday 1 September, 06:00 | All desks | Cutover |   |   |   |   |
| Friday 9 October | Karen Turner | Fourth set finished |   |   |   |   |
| Tuesday 13 October, 06:00 | Desk 2 | NB-4 moves in from Houston |   |   |   |   |
| Saturday 31 October |   | Last day before a third month is charged |   |   |   |   |
| Monday 30 November |   | Seller stops. No extension |   |   |   |   |

**Sheet: All splits tried**

| Every split tried, by number of training sets |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every way of moving segments between the six desks that obeys Section 6.5. "Closest" is the worst desk as a share of its limit, so 1.00 or less passes. Ranked on up to 100 runs per desk; the results sheet uses 200. |   |   |   |   |   |   |   |   |   |   |
| Nueces Bend left with the seller on 1 September | Sets | Splits tried | Splits that pass | Closest to the limit |   |   |   |   |   |   |
| None: we take all five | 0 | 1 | 0 | 5.9436 |   |   |   |   |   |   |
| None: we take all five | 1 | 53 | 0 | 2.3941 |   |   |   |   |   |   |
| None: we take all five | 2 | 1439 | 0 | 1.2614 |   |   |   |   |   |   |
| None: we take all five | 3 | 24485 | 0 | 1.1582 |   |   |   |   |   |   |
| None: we take all five | 4 | 286800 | 33 | 0.7538 |   |   |   |   |   |   |
| NB-1 | 0 | 1 | 0 | 3.7868 |   |   |   |   |   |   |
| NB-1 | 1 | 59 | 0 | 1.2614 |   |   |   |   |   |   |
| NB-1 | 2 | 1554 | 0 | 1.1582 |   |   |   |   |   |   |
| NB-1 | 3 | 24235 | 0 | 1.1582 |   |   |   |   |   |   |
| NB-2 and NB-3 | 0 | 1 | 0 | 1.7647 |   |   |   |   |   |   |
| NB-2 and NB-3 | 1 | 64 | 4 | 0.6422 |   |   |   |   |   |   |
| NB-2 and NB-3 | 2 | 1901 | 162 | 0.3847 |   |   |   |   |   |   |
| NB-2 and NB-3 | 3 | 33724 | 2691 | 0.3847 |   |   |   |   |   |   |
| NB-4 | 0 | 1 | 0 | 2.3941 |   |   |   |   |   |   |
| NB-4 | 1 | 62 | 0 | 1.1582 |   |   |   |   |   |   |
| NB-4 | 2 | 1725 | 27 | 0.6542 |   |   |   |   |   |   |
| NB-4 | 3 | 28636 | 606 | 0.6422 |   |   |   |   |   |   |
| NB-5 | 0 | 1 | 0 | 2.557 |   |   |   |   |   |   |
| NB-5 | 1 | 59 | 0 | 1.2614 |   |   |   |   |   |   |
| NB-5 | 2 | 1554 | 3 | 0.7538 |   |   |   |   |   |   |
| NB-5 | 3 | 24235 | 80 | 0.6542 |   |   |   |   |   |   |
| No full takeover passes with three sets or fewer, so one Nueces Bend item has to stay with the seller until the fourth set is done. |   |   |   |   |   |   |   |   |   |   |
| Leaving NB-1 alone never passes. Leaving NB-2 and NB-3 passes but costs twice as much. NB-4 or NB-5 costs the same; NB-4 is the busier of the two and gives more arrangements that pass. |   |   |   |   |   |   |   |   |   |   |
| The four-set splits that pass, best first (no segment left with the seller) |   |   |   |   |   |   |   |   |   |   |
| Segments that move, in no particular order | Sets | Highest Test A, % | Lowest Test B, % | Share of limit | Desk 1 | Desk 2 | Desk 3 | Desk 4 | Desk 5 | Desk 6 |
| OC-01 to Desk 5, OC-06 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 5.2763 | 98.2293 | 0.7538 | OC-02, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12 | OC-01, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-01 to Desk 4, OC-06 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 5.2763 | 98.195 | 0.7538 | OC-02, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-01, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 3, OC-13 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 5.2763 | 98.189 | 0.7538 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12, OC-13 | OC-14, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 4, OC-06 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 5.2763 | 97.8837 | 0.7538 | OC-01, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-02, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 3, OC-15 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 5.2763 | 97.1746 | 0.7538 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12, OC-15 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 3, OC-14 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 5.2763 | 96.56 | 0.7538 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12, OC-14 | OC-13, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 3, OC-15 to Desk 1, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 5.3435 | 97.1746 | 0.7634 | OC-01, OC-02, OC-03, OC-15 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 5, OC-06 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 5.346 | 98.2293 | 0.7637 | OC-01, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12 | OC-02, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-01 to Desk 5, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 1 | 4 | 5.956 | 98.6062 | 0.8509 | OC-02, OC-03, NB-5 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-01, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 5, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 1 | 4 | 5.956 | 98.5 | 0.8509 | OC-01, OC-03, NB-5 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-02, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-08 to Desk 5, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 3 | 4 | 5.956 | 98.4667 | 0.8509 | OC-01, OC-02, OC-03 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-09, NB-5 | OC-11, OC-12, NB-4 | OC-08, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 3, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 1 | 4 | 5.956 | 98.05 | 0.8509 | OC-01, OC-03, NB-5 | OC-04, OC-05, OC-06, OC-10 | OC-02, OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-01 to Desk 3, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 1 | 4 | 5.956 | 97.7323 | 0.8509 | OC-02, OC-03, NB-5 | OC-04, OC-05, OC-06, OC-10 | OC-01, OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-03 to Desk 3, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 1 | 4 | 5.956 | 97.7244 | 0.8509 | OC-01, OC-02, NB-5 | OC-04, OC-05, OC-06, OC-10 | OC-03, OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-10 to Desk 2, OC-13 to Desk 3, NB-4 to Desk 4, NB-5 to Desk 5 | 4 | 5.956 | 97.6667 | 0.8509 | OC-01, OC-02, OC-03 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09, OC-13 | OC-11, OC-12, NB-4 | OC-14, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-10 to Desk 2, OC-14 to Desk 3, NB-4 to Desk 4, NB-5 to Desk 5 | 4 | 5.956 | 97.5259 | 0.8509 | OC-01, OC-02, OC-03 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09, OC-14 | OC-11, OC-12, NB-4 | OC-13, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-10 to Desk 2, OC-15 to Desk 1, NB-4 to Desk 4, NB-5 to Desk 5 | 4 | 5.956 | 97.1746 | 0.8509 | OC-01, OC-02, OC-03, OC-15 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09 | OC-11, OC-12, NB-4 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-10 to Desk 2, OC-15 to Desk 3, NB-4 to Desk 4, NB-5 to Desk 5 | 4 | 5.956 | 97.1746 | 0.8509 | OC-01, OC-02, OC-03 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-08, OC-09, OC-15 | OC-11, OC-12, NB-4 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-03 to Desk 4, OC-06 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.154 | 97.6755 | 0.8791 | OC-01, OC-02, NB-5 | OC-04, OC-05, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-03, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-08 to Desk 1, OC-10 to Desk 2, NB-4 to Desk 4, NB-5 to Desk 3 | 4 | 6.5465 | 98.3049 | 0.9352 | OC-01, OC-02, OC-03, OC-08 | OC-04, OC-05, OC-06, OC-10 | OC-07, OC-09, NB-5 | OC-11, OC-12, NB-4 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-01 to Desk 5, OC-06 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.8533 | 98.288 | 0.979 | OC-02, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-01, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 5, OC-06 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.8533 | 98.288 | 0.979 | OC-01, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-02, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-08 to Desk 1, NB-4 to Desk 2, NB-5 to Desk 3 | 4 | 6.8533 | 98.288 | 0.979 | OC-01, OC-02, OC-03, OC-08 | OC-04, OC-05, NB-4 | OC-07, OC-09, NB-5 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-08 to Desk 5, NB-4 to Desk 2, NB-5 to Desk 3 | 4 | 6.8533 | 98.288 | 0.979 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-07, OC-09, NB-5 | OC-06, OC-10, OC-11, OC-12 | OC-08, OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-02 to Desk 3, OC-06 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.8533 | 98.05 | 0.979 | OC-01, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-02, OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-01 to Desk 3, OC-06 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.8533 | 97.7323 | 0.979 | OC-02, OC-03, NB-5 | OC-04, OC-05, NB-4 | OC-01, OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-03 to Desk 3, OC-06 to Desk 4, NB-4 to Desk 2, NB-5 to Desk 1 | 4 | 6.8533 | 97.7244 | 0.979 | OC-01, OC-02, NB-5 | OC-04, OC-05, NB-4 | OC-03, OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, OC-15 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-13 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 6.8533 | 97.6667 | 0.979 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09, OC-13 | OC-06, OC-10, OC-11, OC-12 | OC-14, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-14 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 6.8533 | 97.5259 | 0.979 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09, OC-14 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-15, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-15 to Desk 1, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 6.8533 | 97.1746 | 0.979 | OC-01, OC-02, OC-03, OC-15 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 4, OC-15 to Desk 3, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 6.8533 | 97.1746 | 0.979 | OC-01, OC-02, OC-03 | OC-04, OC-05, NB-4 | OC-07, OC-08, OC-09, OC-15 | OC-06, OC-10, OC-11, OC-12 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |
| OC-06 to Desk 3, OC-15 to Desk 2, NB-4 to Desk 2, NB-5 to Desk 5 | 4 | 6.9389 | 97.1746 | 0.9913 | OC-01, OC-02, OC-03 | OC-04, OC-05, OC-15, NB-4 | OC-06, OC-07, OC-08, OC-09 | OC-10, OC-11, OC-12 | OC-13, OC-14, NB-5 | NB-1, NB-2, NB-3 |

… (2 more rows in the original file)

**Sheet: Sensitivity**

| Does the answer change if the assumptions do? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Worst desk and shift for each split. 100 runs per case, so the base case can differ from the results sheet by about 0.1. |   |   |   |   |   |   |   |   |   |
|   | Brittany's draft |   |   | Recommended, 1 September |   |   | Recommended, final |   |   |
| Case | Test A, % | Test B, % | Result | Test A, % | Test B, % | Result | Test A, % | Test B, % | Result |
| Base case | 9.7249 | 92.6559 | FAIL | 5.2763 | 98.189 | PASS | 5.2763 | 98.189 | PASS |
| Handling times 5% longer, all segments | 11.4132 | 92.5161 | FAIL | 6.5392 | 98.0127 | PASS | 6.5392 | 98.0127 | PASS |
| Handling times 6% longer, all segments | 11.7861 | 92.4785 | FAIL | 6.8431 | 97.9809 | PASS | 6.8431 | 97.9809 | PASS |
| Handling times 7% longer, all segments | 12.1553 | 92.4247 | FAIL | 7.1569 | 97.9299 | FAIL | 7.1569 | 97.9299 | FAIL |
| Handling times 10% longer, all segments | 13.2103 | 92.2903 | FAIL | 8.163 | 97.7898 | FAIL | 8.163 | 97.7898 | FAIL |
| Handling times 5% shorter, all segments | 8.077 | 92.871 | FAIL | 4.2555 | 98.3598 | PASS | 4.2555 | 98.3598 | PASS |
| Nueces Bend tasks take 10% longer than ours | 11.1919 | 92.5215 | FAIL | 6.6406 | 98.189 | PASS | 6.6406 | 98.189 | PASS |
| Nueces Bend tasks take 12% longer than ours | 11.5147 | 92.4839 | FAIL | 7.1467 | 98.189 | FAIL | 7.1467 | 98.189 | FAIL |
| Nueces Bend tasks take 15% longer than ours | 11.9914 | 92.4301 | FAIL | 7.8643 | 98.189 | FAIL | 7.8643 | 98.189 | FAIL |
| Nueces Bend tasks take 20% longer than ours | 12.7922 | 92.3817 | FAIL | 9.0966 | 98.189 | FAIL | 9.0966 | 98.189 | FAIL |
| Nueces Bend calls half of ours | 9.313 | 92.6828 | FAIL | 5.2763 | 98.189 | PASS | 5.2763 | 98.189 | PASS |
| Nueces Bend calls 1.5 times ours | 9.868 | 92.6559 | FAIL | 5.2763 | 98.189 | PASS | 5.2763 | 98.189 | PASS |
| Nueces Bend calls twice ours | 10.2347 | 92.6882 | FAIL | 5.6675 | 98.189 | PASS | 5.6675 | 98.189 | PASS |
| Handling times drawn from the 880 timed tasks, no fitted curve | 9.5599 | 92.7043 | FAIL | 5.2543 | 98.0892 | PASS | 5.2543 | 98.0892 | PASS |
| Upset ends after 10 quiet minutes (old Rev 2 rule) | 8.9328 | 92.5475 | FAIL | 4.8301 | 98.0701 | PASS | 4.8301 | 98.0701 | PASS |
| Different random seed | 9.6137 | 92.629 | FAIL | 5.3606 | 97.9427 | PASS | 5.3606 | 97.9427 | PASS |
| Left wrong on purpose, to show what each correction does |   |   |   |   |   |   |   |   |   |
| One standard time for both shifts | 5.4963 | 92.7151 | FAIL | 8.2169 | 97.8535 | FAIL | 8.2169 | 97.8535 | FAIL |
| No Nueces Bend calls | 9.2127 | 92.6667 | FAIL | 5.2763 | 98.189 | PASS | 5.2763 | 98.189 | PASS |
| Shared power trips broken apart | 8.2421 | 97.4385 | FAIL | 5.0907 | 97.7559 | PASS | 5.0907 | 97.7559 | PASS |
| How much the size of the time study matters |   |   |   |   |   |   |   |   |   |
| The timed tasks were resampled 200 times, the standard times recomputed, and each split tested again (10 runs each). |   |   |   |   |   |   |   |   |   |
| Split | Times tried | Times passed | Test A, median | Test A, 5th percentile | Test A, 95th percentile |   |   |   |   |
| Today, Desks 1-5 | 200 | 200 | 2.2127 | 1.6864 | 2.9835 |   |   |   |   |
| Brittany's draft | 200 | 0 | 9.5171 | 7.7506 | 11.6534 |   |   |   |   |
| Recommended, 1 September | 200 | 196 | 5.5392 | 4.6559 | 6.7616 |   |   |   |   |
| Recommended, final | 200 | 196 | 5.5392 | 4.6559 | 6.7616 |   |   |   |   |
| Fallback, 1 September | 200 | 197 | 5.1773 | 4.1675 | 6.5287 |   |   |   |   |
| Nearest with three sets | 200 | 50 | 7.6895 | 6.1339 | 9.8325 |   |   |   |   |
| The margin is thin: standard times about 6% longer than measured are the most the recommended split can take. Desk 3 is the first to go over. |   |   |   |   |   |   |   |   |   |

**Sheet: Alarm rates 6.6**

| Alarm rate reaching the controller, by desk (CRM Plan 6.6) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recommended final split. All alarms outside maintenance mode, our own and Nueces Bend, in fixed 10-minute periods, with the server outage left out. Nueces Bend points and settings as they are today. |   |   |   |   |   |   |   |   |   |   |   |   |
| Benchmarks used |   |   |   |   |   |   |   |   |   |   |   |   |
| Average rate, very likely to be acceptable: about this many alarms per 10 minutes |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Average rate, most that is manageable: about this many alarms per 10 minutes |   |   |   |   |   | 2 |   |   |   |   |   |   |
| Share of 10-minute periods in flood, at most about, % |   |   |   |   |   | 1 |   |   |   |   |   |   |
| These are the per-controller figures published in ISA-18.2 and carried into API RP 1167. Neither standard was in the folder, so Karen should check them against the current editions before this goes on file. They are targets to report against, not a Section 6 pass/fail test. |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended, final (from 13 October) |   |   |   |   |   |   |   |   |   |   |   |   |
| Desk | Segments | Shift | Average per 10 min | Alarms per day | Average against benchmark | Periods with more than 10 alarms, % | Flood against benchmark | Time in flood, ISA start and stop, % | Most in one period | P1, % | P2, % | P3, % |
| 1 | OC-01, OC-02, OC-03 | Day | 0.5703 | 82.1176 | Acceptable | 0.0408 | Within | 0.0408 | 12 | 5.265 | 34.2765 | 60.4585 |
| 1 | OC-01, OC-02, OC-03 | Night | 0.4774 | 68.7433 | Acceptable | 0.0204 | Within | 0.0204 | 12 | 7.9385 | 33.6748 | 58.3867 |
| 1 | OC-01, OC-02, OC-03 | All | 0.5238 | 75.4223 | Acceptable | 0.0306 | Within | 0.0306 | 12 | 6.4849 | 34.0019 | 59.5131 |
| 2 | OC-04, OC-05, NB-4 | Day | 0.935 | 134.647 | Acceptable | 1.4093 | OVER | 1.5931 | 26 | 5.7886 | 32.4814 | 61.73 |
| 2 | OC-04, OC-05, NB-4 | Night | 1.1714 | 168.675 | Manageable | 2.0986 | OVER | 2.282 | 24 | 4.9052 | 30.2313 | 64.8635 |
| 2 | OC-04, OC-05, NB-4 | All | 1.0533 | 151.682 | Manageable | 1.7544 | OVER | 1.938 | 26 | 5.2968 | 31.2288 | 63.4744 |
| 3 | OC-06, OC-07, OC-08, OC-09 | Day | 0.6859 | 98.7647 | Acceptable | 0 | Within | 0 | 10 | 7.5938 | 36.3609 | 56.0453 |
| 3 | OC-06, OC-07, OC-08, OC-09 | Night | 0.5442 | 78.3667 | Acceptable | 0.1019 | Within | 0.1019 | 13 | 9.1726 | 30.3257 | 60.5017 |
| 3 | OC-06, OC-07, OC-08, OC-09 | All | 0.615 | 88.5532 | Acceptable | 0.051 | Within | 0.051 | 13 | 8.2932 | 33.6872 | 58.0196 |
| 4 | OC-10, OC-11, OC-12, OC-13 | Day | 0.5846 | 84.1765 | Acceptable | 0.0204 | Within | 0.0204 | 11 | 8.7352 | 33.2635 | 58.0014 |
| 4 | OC-10, OC-11, OC-12, OC-13 | Night | 0.5683 | 81.8289 | Acceptable | 0.0407 | Within | 0.0407 | 13 | 9.7885 | 32.2338 | 57.9778 |
| 4 | OC-10, OC-11, OC-12, OC-13 | All | 0.5764 | 83.0012 | Acceptable | 0.0306 | Within | 0.0306 | 13 | 9.255 | 32.7553 | 57.9897 |
| 5 | OC-14, OC-15, NB-5 | Day | 0.8374 | 120.588 | Acceptable | 1.1846 | OVER | 1.3072 | 24 | 6.0244 | 30.5366 | 63.439 |
| 5 | OC-14, OC-15, NB-5 | Night | 1.1074 | 159.462 | Manageable | 2.1801 | OVER | 2.445 | 30 | 5.2438 | 32.8611 | 61.8951 |
| 5 | OC-14, OC-15, NB-5 | All | 0.9726 | 140.049 | Acceptable | 1.683 | OVER | 1.8768 | 30 | 5.5794 | 31.8616 | 62.559 |
| 6 | NB-1, NB-2, NB-3 | Day | 1.1479 | 165.294 | Manageable | 2.9616 | OVER | 3.4109 | 27 | 6.3701 | 32.331 | 61.2989 |
| 6 | NB-1, NB-2, NB-3 | Night | 1.7484 | 251.765 | Manageable | 4.4214 | OVER | 5.2975 | 34 | 3.7758 | 31.8727 | 64.3515 |
| 6 | NB-1, NB-2, NB-3 | All | 1.4485 | 208.583 | Manageable | 3.6924 | OVER | 4.3554 | 34 | 4.8025 | 32.0541 | 63.1434 |
| What this shows |   |   |   |   |   |   |   |   |   |   |   |   |
| Average rates are within the manageable benchmark on every desk. Desk 6 is the highest at about 209 alarms a day, 252 on nights expressed as a daily rate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Desks 2, 5 and 6 are in flood more often than the 1% benchmark. Each holds Nueces Bend segments. Desks 1, 3 and 4 hold none and are well within it. |   |   |   |   |   |   |   |   |   |   |   |   |
| 51% of Nueces Bend alarms repeat the same tag within a minute. Ours arrive at 2.3 alarms to an upset, theirs at 7.3. Tests A and B count upsets, so they do not see this. |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings come across unchanged and rationalization is on the 2027 plan. Fixing the repeating Nueces Bend points first, before the full rationalization, would bring the flood figures down soonest. |   |   |   |   |   |   |   |   |   |   |   |   |
| On priority mix, all desks are short of the usual pattern of about 80% low, 15% medium and 5% high: P2 is close to a third everywhere. |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended, 1 September to 13 October (NB-4 in Houston) |   |   |   |   |   |   |   |   |   |   |   |   |
| Desk | Segments | Shift | Average per 10 min | Alarms per day | Average against benchmark | Periods with more than 10 alarms, % | Flood against benchmark | Time in flood, ISA start and stop, % | Most in one period | P1, % | P2, % | P3, % |
| 1 | OC-01, OC-02, OC-03 | Day | 0.5703 | 82.1176 | Acceptable | 0.0408 | Within | 0.0408 | 12 | 5.265 | 34.2765 | 60.4585 |
| 1 | OC-01, OC-02, OC-03 | Night | 0.4774 | 68.7433 | Acceptable | 0.0204 | Within | 0.0204 | 12 | 7.9385 | 33.6748 | 58.3867 |
| 1 | OC-01, OC-02, OC-03 | All | 0.5238 | 75.4223 | Acceptable | 0.0306 | Within | 0.0306 | 12 | 6.4849 | 34.0019 | 59.5131 |
| 2 | OC-04, OC-05 | Day | 0.3243 | 46.7059 | Acceptable | 0 | Within | 0 | 10 | 6.5491 | 38.665 | 54.7859 |
| 2 | OC-04, OC-05 | Night | 0.238 | 34.2689 | Acceptable | 0.0204 | Within | 0.0204 | 14 | 11.2158 | 31.0788 | 57.7055 |
| 2 | OC-04, OC-05 | All | 0.2811 | 40.4798 | Acceptable | 0.0102 | Within | 0.0102 | 14 | 8.5269 | 35.4499 | 56.0232 |
| 3 | OC-06, OC-07, OC-08, OC-09 | Day | 0.6859 | 98.7647 | Acceptable | 0 | Within | 0 | 10 | 7.5938 | 36.3609 | 56.0453 |
| 3 | OC-06, OC-07, OC-08, OC-09 | Night | 0.5442 | 78.3667 | Acceptable | 0.1019 | Within | 0.1019 | 13 | 9.1726 | 30.3257 | 60.5017 |
| 3 | OC-06, OC-07, OC-08, OC-09 | All | 0.615 | 88.5532 | Acceptable | 0.051 | Within | 0.051 | 13 | 8.2932 | 33.6872 | 58.0196 |
| 4 | OC-10, OC-11, OC-12, OC-13 | Day | 0.5846 | 84.1765 | Acceptable | 0.0204 | Within | 0.0204 | 11 | 8.7352 | 33.2635 | 58.0014 |
| 4 | OC-10, OC-11, OC-12, OC-13 | Night | 0.5683 | 81.8289 | Acceptable | 0.0407 | Within | 0.0407 | 13 | 9.7885 | 32.2338 | 57.9778 |
| 4 | OC-10, OC-11, OC-12, OC-13 | All | 0.5764 | 83.0012 | Acceptable | 0.0306 | Within | 0.0306 | 13 | 9.255 | 32.7553 | 57.9897 |
| 5 | OC-14, OC-15, NB-5 | Day | 0.8374 | 120.588 | Acceptable | 1.1846 | OVER | 1.3072 | 24 | 6.0244 | 30.5366 | 63.439 |
| 5 | OC-14, OC-15, NB-5 | Night | 1.1074 | 159.462 | Manageable | 2.1801 | OVER | 2.445 | 30 | 5.2438 | 32.8611 | 61.8951 |
| 5 | OC-14, OC-15, NB-5 | All | 0.9726 | 140.049 | Acceptable | 1.683 | OVER | 1.8768 | 30 | 5.5794 | 31.8616 | 62.559 |
| 6 | NB-1, NB-2, NB-3 | Day | 1.1479 | 165.294 | Manageable | 2.9616 | OVER | 3.4109 | 27 | 6.3701 | 32.331 | 61.2989 |
| 6 | NB-1, NB-2, NB-3 | Night | 1.7484 | 251.765 | Manageable | 4.4214 | OVER | 5.2975 | 34 | 3.7758 | 31.8727 | 64.3515 |
| 6 | NB-1, NB-2, NB-3 | All | 1.4485 | 208.583 | Manageable | 3.6924 | OVER | 4.3554 | 34 | 4.8025 | 32.0541 | 63.1434 |
| Brittany's draft, for comparison |   |   |   |   |   |   |   |   |   |   |   |   |
| Desk | Segments | Shift | Average per 10 min | Alarms per day | Average against benchmark | Periods with more than 10 alarms, % | Flood against benchmark | Time in flood, ISA start and stop, % | Most in one period | P1, % | P2, % | P3, % |
| 1 | OC-01, OC-02, OC-03 | Day | 0.5703 | 82.1176 | Acceptable | 0.0408 | Within | 0.0408 | 12 | 5.265 | 34.2765 | 60.4585 |
| 1 | OC-01, OC-02, OC-03 | Night | 0.4774 | 68.7433 | Acceptable | 0.0204 | Within | 0.0204 | 12 | 7.9385 | 33.6748 | 58.3867 |
| 1 | OC-01, OC-02, OC-03 | All | 0.5238 | 75.4223 | Acceptable | 0.0306 | Within | 0.0306 | 12 | 6.4849 | 34.0019 | 59.5131 |
| 2 | OC-04, OC-05, OC-06 | Day | 0.5372 | 77.3529 | Acceptable | 0 | Within | 0 | 10 | 6.616 | 38.289 | 55.0951 |
| 2 | OC-04, OC-05, OC-06 | Night | 0.4503 | 64.8411 | Acceptable | 0.0407 | Within | 0.0407 | 16 | 10.181 | 31.5385 | 58.2805 |

… (13 more rows in the original file)

**Sheet: Shift check**

| Model against the 40 shifts watched from February to April |   |   |   |   |   |
|---|---|---|---|---|---|
| Busy minutes out of 720, rounds and handover included. The model replays the work logged on the same shift of the same day. |   |   |   |   |   |
| Shift start | Shift | Desk | Observed, min | Model, min | Model less observed |
| 2026-02-24 06:00 | Day | 1 | 223 | 234.983 | 11.983 |
| 2026-02-24 18:00 | Night | 1 | 213 | 213.662 | 0.6622 |
| 2026-02-26 06:00 | Day | 2 | 241 | 243.715 | 2.7146 |
| 2026-02-26 18:00 | Night | 2 | 184 | 178.654 | -5.3457 |
| 2026-03-03 06:00 | Day | 3 | 214 | 233.148 | 19.1478 |
| 2026-03-03 18:00 | Night | 3 | 209 | 224.22 | 15.2203 |
| 2026-03-05 06:00 | Day | 4 | 167 | 162.16 | -4.8396 |
| 2026-03-05 18:00 | Night | 4 | 216 | 209.348 | -6.6518 |
| 2026-03-10 06:00 | Day | 5 | 209 | 215.351 | 6.3506 |
| 2026-03-10 18:00 | Night | 5 | 192 | 190.243 | -1.757 |
| 2026-03-12 06:00 | Day | 1 | 251 | 247.629 | -3.3715 |
| 2026-03-12 18:00 | Night | 1 | 247 | 254.98 | 7.9802 |
| 2026-03-17 06:00 | Day | 2 | 255 | 255.889 | 0.8893 |
| 2026-03-17 18:00 | Night | 2 | 168 | 181.121 | 13.1213 |
| 2026-03-19 06:00 | Day | 3 | 217 | 216.077 | -0.9225 |
| 2026-03-19 18:00 | Night | 3 | 173 | 171.613 | -1.3866 |
| 2026-03-22 06:00 | Day | 4 | 210 | 215.294 | 5.2939 |
| 2026-03-22 18:00 | Night | 4 | 261 | 239.074 | -21.9258 |
| 2026-03-27 06:00 | Day | 5 | 185 | 179.732 | -5.2682 |
| 2026-03-27 18:00 | Night | 5 | 254 | 262.411 | 8.4109 |
| 2026-03-31 06:00 | Day | 1 | 243 | 253.598 | 10.5983 |
| 2026-03-31 18:00 | Night | 1 | 199 | 220.475 | 21.4748 |
| 2026-04-02 06:00 | Day | 2 | 193 | 190.123 | -2.8774 |
| 2026-04-02 18:00 | Night | 2 | 178 | 176.58 | -1.4203 |
| 2026-04-04 06:00 | Day | 3 | 198 | 196.18 | -1.8198 |
| 2026-04-04 18:00 | Night | 3 | 228 | 224.869 | -3.1311 |
| 2026-04-07 06:00 | Day | 4 | 283 | 256.53 | -26.4698 |
| 2026-04-07 18:00 | Night | 4 | 213 | 214.479 | 1.4786 |
| 2026-04-09 06:00 | Day | 5 | 158 | 163.266 | 5.2655 |
| 2026-04-09 18:00 | Night | 5 | 210 | 206.577 | -3.4226 |
| 2026-04-14 06:00 | Day | 1 | 277 | 252.86 | -24.1402 |
| 2026-04-14 18:00 | Night | 1 | 207 | 200.176 | -6.8239 |
| 2026-04-16 06:00 | Day | 2 | 219 | 224.466 | 5.4657 |
| 2026-04-16 18:00 | Night | 2 | 259 | 257.504 | -1.4956 |
| 2026-04-18 06:00 | Day | 3 | 218 | 218.564 | 0.5641 |
| 2026-04-18 18:00 | Night | 3 | 229 | 220.339 | -8.6608 |
| 2026-04-21 06:00 | Day | 4 | 209 | 222.783 | 13.7826 |
| 2026-04-21 18:00 | Night | 4 | 206 | 180.68 | -25.3203 |
| 2026-04-23 06:00 | Day | 5 | 250 | 238.294 | -11.7058 |
| 2026-04-23 18:00 | Night | 5 | 223 | 220.382 | -2.618 |
| Average, day |   |   | 221 | 221.032 | 0.032 |
| Average, night |   |   | 213.45 | 212.369 | -1.0806 |

## desk\_workload\_sim.py

[Open the file](output/desk_workload_sim.py) · Python code, 32 KB

```
#!/usr/bin/env python3
"""
DESK WORKLOAD SIMULATION - San Antonio control center
=====================================================
Runs the two workload tests in Section 6.4 of the Control Room Management Plan (Rev 4) on any
assignment of segments to desks, and counts alarm rates for Section 6.6.

TO RERUN
    1. Put the logs, the time study and the segments workbook in one folder, names as delivered.
    2. Edit desk_splits.csv (one row per desk, segments separated by spaces). Add as many splits
       as you like; each needs its own name in the first column.
    3. python desk_workload_sim.py --inputs <folder>
       Results go to desk_sim_results.xlsx and to the screen. About a minute for 200 runs.

    Other switches
       --runs 200        number of simulated ten-week runs
       --seed 2026       same seed, same answer
       --splits FILE     another split file
       --out FILE        another results workbook
       --search          also try every possible split, over 300,000 of them (see search(); adds some minutes)
       --sensitivity     also rerun with the main assumptions changed, and allow for
                         the size of the time study
       --selftest        check the queue rules on small made-up cases, then stop

    Needs Python 3.10+, numpy, pandas, openpyxl. Nothing else.

HOW IT WORKS
    The logged work is replayed at the minute it actually arose, so anything that happened at the
    same moment on two segments happens at the same moment in the model. Each run then draws a
    fresh handling time for every task, from a lognormal with the mean the May study found for
    that task on that shift. One controller per desk works the queue by the rules in 6.3.
    Random numbers belong to the segment, not the desk, so two splits are compared on identical work.

WHAT WAS DONE TO THE DATA
    - Nueces Bend times are UTC and are converted to San Antonio time (clocks changed 8 March).
    - Priority comes from the alarm type (Table 6-2), never from the seller's SEV column.
    - Maintenance-mode alarms are removed before upsets are formed (6.3). Shift notes are not counted.
    - An upset ends when a segment has had five quiet minutes (6.2).
    - Our alarm server kept no history from 24 to 25 March. All desks' hours from 00:00 on 24 March
      to 21:00 on 25 March are left out of the scoring.
    - Standard times are by task AND shift. The study's "nights are no slower" compares all tasks
      lumped together; task by task, nights take about 30% longer.
    - Nueces Bend calls were not supplied. Each run gives each Nueces Bend segment the call record
      of one of our fifteen segments, picked at random and moved by whole weeks.
"""
import argparse, heapq, itertools, sys, time
from pathlib import Path
import numpy as np
import pandas as pd

TZ = "America/Chicago"
F_ALARM, F_OPS = "OCP_alarm_log_16Feb-27Apr2026.csv", "OCP_operations_log.csv"
F_NBALARM, F_NBOPS = "NuecesBend_alarm_journal.csv", "NuecesBend_operator_journal.csv"
F_STUDY, F_SEGS = "Handling_time_study_May2026.xlsx", "Segments_and_desks.xlsx"

START, END = "2026-02-16 06:00", "2026-04-27 06:00"            # San Antonio time
OUTAGE = ("2026-03-24 00:00", "2026-03-25 21:00")              # whole clock hours not scored
QUIET_MIN = 5.0                                                # 6.2
ROUND_MIN, HANDOVER_MIN, HANDOVER_HOURS = 2.0, 15.0, (5, 17)   # 6.3; handover starts at minute 45
LIMIT_BUSY_MIN, LIMIT_A, LIMIT_START_MIN, LIMIT_B = 42.0, 7.0, 3.0, 95.0   # 6.4
MAX_SEGMENTS = 5                                               # 6.5
SETS_BY_CUTOVER = 3                                            # K. Turner, 3 June: three sets by 28 August
NB_PRIORITY = {"EMERG_SD": 1, "HH_PRESS": 1, "LEAK_CALC": 1,   # Table 6-2
               "PMP_TRIP": 2, "LL_SUCT": 2, "TK_HH": 2,
               "RTU_FAIL": 3, "FLOW_DV": 3, "TEMP_HI": 3}
# Order of work (6.3). The plan does not say where handover ranks; it is put straight after P1
# because it is tied to the clock. This cannot change Test A or Test B (see PROOF in search()).
RANK = {"P1": 0, "HANDOVER": 1, "P2": 2, "BATCH": 3, "PUMP": 3, "CALL": 3, "P3": 4, "ROUND": 5}
TASKS = ["P1", "P2", "P3", "BATCH", "PUMP", "CALL"]


# ---------------------------------------------------------------- reading and preparing the data
def read_data(folder, quiet=QUIET_MIN):
    f = Path(folder)
    a = pd.read_csv(f / F_ALARM)
    a = pd.DataFrame({"seg": a.segment, "t": pd.to_datetime(a.alarm_time).dt.tz_localize(TZ),
                      "code": a.alarm_code, "pri": a.pri, "maint": a["mode"].eq("M")})
    n = pd.read_csv(f / F_NBALARM)
    n = pd.DataFrame({"seg": n.LINE, "t": pd.to_datetime(n.TS_UTC, utc=True).dt.tz_convert(TZ),
                      "code": n.ALM_TYPE, "pri": n.ALM_TYPE.map(NB_PRIORITY), "maint": n.STATE.eq("MAINT")})
    alarms = pd.concat([a, n], ignore_index=True).sort_values(["seg", "t"], kind="stable")
    if alarms.pri.isna().any():
        sys.exit("Alarm type missing from Table 6-2: %s" % alarms[alarms.pri.isna()].code.unique())
    o = pd.read_csv(f / F_OPS)
    o = pd.DataFrame({"seg": o.segment, "t": pd.to_datetime(o.time).dt.tz_localize(TZ), "kind": o.code})
    p = pd.read_csv(f / F_NBOPS)
    p = pd.DataFrame({"seg": p.LINE, "t": pd.to_datetime(p.TS_UTC, utc=True).dt.tz_convert(TZ), "kind": p.ENTRY_TYPE})
    ops = pd.concat([o, p], ignore_index=True)
    ops = ops[ops.kind.isin(["BATCH", "PUMP", "CALL"])]

    live = alarms[~alarms.maint].copy()
    gap = live.groupby("seg").t.diff().dt.total_seconds() / 60
    live["upset"] = (gap.isna() | (gap >= quiet)).cumsum()
    up = live.groupby("upset").agg(seg=("seg", "first"), t=("t", "first"), last=("t", "last"),
                                   pri=("pri", "min"), alarms=("pri", "size")).reset_index(drop=True)
    up["kind"] = "P" + up.pri.astype(int).astype(str)
    return alarms, live, up, ops


def read_study(folder):
    s = pd.read_excel(Path(folder) / F_STUDY, sheet_name="Observations")
    s.columns = ["obs", "start", "shift", "seg", "task", "elapsed", "interrupted", "observer"]
    s["kind"] = s.task.str.replace(" upset", "")
    s["net"] = s.elapsed - s.interrupted.fillna(0)
    t = s.groupby(["kind", "shift"]).net.agg(["size", "mean", "std"])
    cv = float(np.exp(np.log((t["std"] / t["mean"]).to_numpy()).mean()))     # one spread for all tasks
    mean = {(k, sh): float(t.loc[(k, sh), "mean"]) for k in TASKS for sh in ("Day", "Night")}
    return s, mean, cv


class Clock:
    """Turns times into minutes from 06:00 on 16 February, and back into clock hours."""
    def __init__(self):
        self.t0, self.t1 = pd.Timestamp(START, tz=TZ), pd.Timestamp(END, tz=TZ)
        self.hours = pd.date_range(self.t0, self.t1, freq="h", inclusive="left")
        self.n = len(self.hours)
        h = np.array([x.hour for x in self.hours])
        self.hour_of_day, self.is_day = h, (h >= 6) & (h < 18)
        lo, hi = (pd.Timestamp(x, tz=TZ) for x in OUTAGE)
        self.scored = np.array([not (lo <= x < hi) for x in self.hours])
        self.shift_no = np.r_[0, np.cumsum(np.diff(self.is_day.astype(int)) != 0)]
        self.handover = np.array([i * 60 + 45 for i in range(self.n) if h[i] in HANDOVER_HOURS], float)

    def minutes(self, t):
        return (t - self.t0).dt.total_seconds().to_numpy() / 60

    def hour_index(self, m):
        return np.clip((np.asarray(m) // 60).astype(int), 0, self.n - 1)


class Work:
    """Logged work by segment, plus the random draws for each run."""
    def __init__(self, folder, seed=2026, quiet=QUIET_MIN, time_factor=1.0, night_times=True, nb_calls=1.0,
                 nb_time_factor=1.0, break_links=False, empirical=False):
        self.ck = Clock()
        self.alarms, self.live, self.upsets, self.ops = read_data(folder, quiet)
        self.study, self.mean, self.cv = read_study(folder)
        self.seed, self.k, self.nbk, self.nb_calls = seed, time_factor, nb_time_factor, nb_calls
        self.break_links = break_links
        if not night_times:          # the study's own summary: one time for both shifts
            for k in TASKS:
                both = self.study[self.study.kind == k].net.mean()
                self.mean[(k, "Day")] = self.mean[(k, "Night")] = float(both)
        self.emp = None
        if empirical:                # draw from the timed tasks themselves instead of a lognormal
            g = self.study.groupby(["kind", "shift"]).net
            self.emp = {key: v.to_numpy() for key, v in g}
        self.segs = sorted(set(self.upsets.seg), key=lambda s: (s[:2] != "OC", s))
        self.own = [s for s in self.segs if s.startswith("OC")]
        ev = pd.concat([self.upsets[["seg", "t", "kind"]], self.ops[["seg", "t", "kind"]]])
        ev["m"] = self.ck.minutes(ev.t)
        self.ev = {s: (g.m.to_numpy(), g.kind.to_numpy()) for s, g in ev.sort_values("m").groupby("seg")}
        c = self.ops[self.ops.kind == "CALL"]
        self.call_wall = {s: c[c.seg == s].t.dt.tz_localize(None) for s in self.own}
        self._cache = {}

    def draw(self, run, seg):
        """Arrival minute, task kind, handling minutes and P1 flag of every task on one segment in one run."""
        key = (run, seg)
        if key in self._cache:
            return self._cache[key]
        rng = np.random.default_rng([self.seed, run, self.segs.index(seg)])
        m, kind = self.ev[seg]
        if seg not in self.own and self.nb_calls > 0:
            w0, span = pd.Timestamp(START), pd.Timestamp(END) - pd.Timestamp(START)
            parts, left = [], self.nb_calls
            while left > 0:
                wall = self.call_wall[self.own[rng.integers(len(self.own))]]
                wall = w0 + (wall - w0 + pd.Timedelta(weeks=int(rng.integers(1, 10)))) % span
                if left < 1:
                    wall = wall[rng.random(len(wall)) < left]
                parts.append(self.ck.minutes(wall.dt.tz_localize(TZ, nonexistent="shift_forward")))
                left -= 1
            cm = np.concatenate(parts)
            m, kind = np.r_[m, cm], np.r_[kind, np.full(len(cm), "CALL", dtype=object)]
        day = self.ck.is_day[self.ck.hour_index(m)]
        if self.break_links:         # slide each segment by its own number of days: same work, no shared causes
            m = (m + 3 * 1440 * self.segs.index(seg)) % (self.ck.n * 60)
        mu = np.empty(len(m))
        for k in TASKS:
            q = kind == k
            mu[q & day], mu[q & ~day] = self.mean[(k, "Day")], self.mean[(k, "Night")]
        if self.emp is None:
            s2 = np.log(1 + self.cv ** 2)
            s = mu * np.exp(np.sqrt(s2) * rng.standard_normal(len(m)) - s2 / 2)
        else:
            s = np.empty(len(m))
            for k in TASKS:
                for sh, q in (("Day", (kind == k) & day), ("Night", (kind == k) & ~day)):
                    s[q] = rng.choice(self.emp[(k, sh)], q.sum())
        s = s * self.k * (1.0 if seg in self.own else self.nbk)
        self._cache[key] = (m, kind, s, kind == "P1")
        return self._cache[key]


# ---------------------------------------------------------------- the desk
def run_desk(arrive, rank, service, n_hours):
    """One controller, one queue. Returns busy minutes in each clock hour and each task's start time.
    P1 (rank 0) interrupts anything that is not P1; the interrupted task is picked up where it was
    left once no P1 is waiting. Otherwise the lowest rank goes next, oldest first, uninterrupted."""
    order = np.argsort(arrive, kind="stable")
    A, R, S = arrive[order].tolist(), rank[order].tolist(), service[order].tolist()
    n, i, t = len(A), 0, 0.0
    start = [None] * n
    queue, held = [], None            # held = (task, minutes still to do)
    cur, left = None, 0.0
    spans = []                        # worked intervals
    while True:
        if cur is None:
            if queue and (held is None or queue[0][0] == 0):
                cur = heapq.heappop(queue)[2]
                left, start[cur] = S[cur], t
            elif held is not None:
                cur, left = held
                held = None
            elif i < n:
                t = max(t, A[i])
                heapq.heappush(queue, (R[i], A[i], i)); i += 1
                while i < n and A[i] <= t:
                    heapq.heappush(queue, (R[i], A[i], i)); i += 1
                continue
            else:
                break
        finish = t + left
        if i < n and A[i] < finish:   # something arrives before this task is done
            spans.append((t, A[i])); left = finish - A[i]; t = A[i]
            heapq.heappush(queue, (R[i], A[i], i)); i += 1
            if R[i - 1] == 0 and R[cur] != 0:
                held, cur = (cur, left), None
        else:
            spans.append((t, finish)); t = finish; cur = None
    sp = np.array(spans)
    a, b = sp[:, 0], sp[:, 1]
    edges = np.arange(n_hours + 1) * 60.0
    # minutes worked up to each hour edge, then differences
    cum = np.r_[0, np.cumsum(b - a)]
    k = np.searchsorted(a, edges, side="right")
    done = cum[k]
    last = np.maximum(k - 1, 0)
    done = done - np.where(k > 0, np.maximum(b[last] - edges, 0), 0)
    st = np.empty(n); st[order] = start
    return np.diff(done), st


def desk_tasks(work, run, segs):
    ck = work.ck
    d = [work.draw(run, s) for s in segs]
    hrs = np.arange(ck.n) * 60.0
    arrive = np.concatenate([x[0] for x in d] + [hrs] * len(segs) + [ck.handover])
    kind = np.concatenate([x[1] for x in d] + [np.full(ck.n * len(segs), "ROUND", dtype=object),
                                               np.full(len(ck.handover), "HANDOVER", dtype=object)])
    serv = np.concatenate([x[2] for x in d] + [np.full(ck.n * len(segs), ROUND_MIN), np.full(len(ck.handover), HANDOVER_MIN)])
    return arrive, kind, serv


def simulate(work, segs, runs):
    """All runs of one desk. Returns a dict for each shift, and the hourly averages."""
    ck = work.ck
    over, busy = np.zeros((runs, ck.n)), np.zeros((runs, ck.n))
    n_shift = ck.shift_no.max() + 1
    p1_all, p1_ok = np.zeros((runs, n_shift)), np.zeros((runs, n_shift))
    p2w = {True: [], False: []}; p1w = {True: [], False: []}
    for r in range(runs):
        a, k, s = desk_tasks(work, r, segs)
        b, st = run_desk(a, np.array([RANK[x] for x in k]), s, ck.n)
        busy[r], over[r] = b, b > LIMIT_BUSY_MIN
        h = ck.hour_index(a); ok = ck.scored[h]
        q = (k == "P1") & ok; w = st[q] - a[q]
        np.add.at(p1_all[r], ck.shift_no[h[q]], 1)
        np.add.at(p1_ok[r], ck.shift_no[h[q]], w <= LIMIT_START_MIN)
        for day in (True, False):
            p1w[day].append(w[ck.is_day[h[q]] == day])
            q2 = (k == "P2") & ok & (ck.is_day[h] == day)
            p2w[day].append(st[q2] - a[q2])
    out = {}
    rng = np.random.default_rng(work.seed)
    o_h = over.mean(0)
    for day, name in ((True, "Day"), (False, "Night")):
        q = ck.scored & (ck.is_day == day)
        # range: resample whole shifts, to show what another ten weeks of the same traffic could give
        ids = np.unique(ck.shift_no[q])
        hrs_s = np.array([(q & (ck.shift_no == i)).sum() for i in ids]); ov_s = np.array([o_h[q & (ck.shift_no == i)].sum() for i in ids])
        al_s, okk = p1_all.mean(0)[ids], p1_ok.mean(0)[ids]
        pick = rng.integers(len(ids), size=(4000, len(ids)))
        bA = 100 * ov_s[pick].sum(1) / hrs_s[pick].sum(1); bB = 100 * okk[pick].sum(1) / np.maximum(al_s[pick].sum(1), 1e-9)
        A, B = 100 * over[:, q].mean(), 100 * okk.sum() / al_s.sum()
        w1, w2 = np.concatenate(p1w[day]), np.concatenate(p2w[day])
        out[name] = dict(busy=100 * busy[:, q].mean() / 60, A=A, A_lo=np.percentile(bA, 5), A_hi=np.percentile(bA, 95),
                         B=B, B_lo=np.percentile(bB, 5), B_hi=np.percentile(bB, 95), hours=int(q.sum()), p1=al_s.sum(),
                         p1_wait95=np.percentile(w1, 95), p2_wait=w2.mean(), p2_wait95=np.percentile(w2, 95),
                         A_pass=A <= LIMIT_A, B_pass=B >= LIMIT_B)
    return out, busy.mean(0), o_h


# ---------------------------------------------------------------- checks on a split
def read_segments(folder):
    s = pd.read_excel(Path(folder) / F_SEGS, sheet_name="Segments", header=3).dropna(subset=["Product"])
    s = s.set_index("Segment")
    c = pd.read_excel(Path(folder) / F_SEGS, sheet_name="Desk crews").set_index("Desk")
    held = {int(d): set(x.replace(" ", "").split(",")) for d, x in c["Crew holds (segments)"].items()}
    hvl = {int(d) for d, x in c["HVL endorsement"].items() if str(x).lower().startswith("y")}
    return s, held, hvl


def rules(split, info):
    """Section 6.5 rules and the training sets a split needs. split = {desk: [segments]}."""
    seg, held, hvl = info
    bad, sets = [], []
    where = {}
    for d, ss in split.items():
        if len(ss) > MAX_SEGMENTS: bad.append(f"Desk {d} has more than {MAX_SEGMENTS} segments")
        for s in ss:
            if s in where: bad.append(f"{s} is on two desks")
            where[s] = d
            if seg.loc[s, "HVL"] == "Y" and d not in hvl: bad.append(f"{s} is HVL; Desk {d} is not endorsed")
            if s not in held[d]: sets.append(f"{s} to Desk {d}")
    for m, g in seg.groupby("CPM leak model"):
        if len({where.get(s) for s in g.index}) > 1: bad.append(f"{' and '.join(g.index)} share {m} but are split")
    return bad, sets, [s for s in seg.index if s not in where]


# ---------------------------------------------------------------- alarm rates, 6.6
def alarm_rates(work, segs):
    """Alarms reaching the controller, in fixed 10-minute periods on the clock."""
    ck = work.ck
    live = work.live[work.live.seg.isin(segs)]
    m = ck.minutes(live.t)
    c = np.bincount(np.clip((m // 10).astype(int), 0, ck.n * 6 - 1), minlength=ck.n * 6)
    ok, day = np.repeat(ck.scored, 6), np.repeat(ck.is_day, 6)
    flood = np.zeros(len(c), bool); on = False        # ISA-18.2 flood: starts above 10, ends below 5
    for i, x in enumerate(c):
        on = (x > 10) if not on else (x >= 5)
        flood[i] = on
    out = {}
    for name, q in (("Day", ok & day), ("Night", ok & ~day), ("Both", ok)):
        pr = live.pri[np.isin(np.clip((m // 10).astype(int), 0, len(c) - 1), np.flatnonzero(q))]
        out[name] = dict(alarms=int(c[q].sum()), periods=int(q.sum()), per10=c[q].mean(), perday=c[q].mean() * 144,
                         over10=100 * (c[q] > 10).mean(), flood=100 * flood[q].mean(), peak=int(c[q].max()),
                         p1=100 * (pr == 1).mean(), p2=100 * (pr == 2).mean(), p3=100 * (pr == 3).mean())
    return out


# ---------------------------------------------------------------- trying every split
def quick(work, segs, runs):
    """Same tests without the queue.
    PROOF this is exact: the controller is never idle while work waits, so minutes worked in an hour
    do not depend on the order of work (Test A). Only another P1 can delay a P1, so P1 waits come
    from the P1 upsets alone (Test B). main() compares this with the full simulation every time."""
    ck, r = work.ck, []
    hrs = np.arange(ck.n) * 60.0
    for run in range(runs):
        d = [work.draw(run, x) for x in segs]
        a = np.concatenate([x[0] for x in d] + [hrs, ck.handover])
        s = np.concatenate([x[2] for x in d] + [np.full(ck.n, ROUND_MIN * len(segs)), np.full(len(ck.handover), HANDOVER_MIN)])
        o = np.argsort(a, kind="stable"); aa, ss = a[o], s[o]
        cs = np.cumsum(ss); st = cs - ss + np.maximum.accumulate(aa - (cs - ss))
        e = np.arange(ck.n + 1) * 60.0
        i = np.searchsorted(st, e, side="right") - 1; j = np.maximum(i, 0)
        done = np.where(i >= 0, (cs - ss)[j] + np.minimum(e - st[j], ss[j]), 0)
        b = np.diff(done)
        pa, ps = np.concatenate([x[0][x[3]] for x in d]), np.concatenate([x[2][x[3]] for x in d])
        o = np.argsort(pa, kind="stable"); pa, ps = pa[o], ps[o]; cs = np.cumsum(ps)
        w = cs - ps + np.maximum.accumulate(pa - (cs - ps)) - pa; h = ck.hour_index(pa)
        row = []
        for day in (True, False):
            row.append(100 * (b[ck.scored & (ck.is_day == day)] > LIMIT_BUSY_MIN).mean())
        for day in (True, False):
            row.append(100 * (w[(ck.scored & (ck.is_day == day))[h]] <= LIMIT_START_MIN).mean())
        r.append(row)
    return np.mean(r, axis=0)


def search(work, info, max_sets=4, first=12, runs=100):
    """Every split of the twenty segments over six desks that obeys 6.5 and needs no more than
    max_sets training sets, with and without a Nueces Bend segment left with the seller.
    Desks are screened on a few runs; any desk within reach of a limit is done again on many."""
    seg, held, hvl = info
    home = {s: d for d, ss in held.items() for s in ss}
    units = [tuple(g.index) for _, g in seg.groupby("CPM leak model")]
    memo = {}
    def test(ss):
        if not ss: return np.array([0, 0, 100, 100.0])
        if ss not in memo:
            v = quick(work, list(ss), first)
            if v[:2].max() < LIMIT_A + 3 and v[2:].min() > LIMIT_B - 2: v = quick(work, list(ss), runs)
            memo[ss] = v
        return memo[ss]
    rows = []
    for out in [()] + [u for u in units if u[0].startswith("NB")]:
        us = [u for u in units if u != out]
        top = min(max_sets, SETS_BY_CUTOVER) if out else max_sets     # a held segment only matters on 1 September
        for n in range(top + 1):
            for mv in itertools.combinations(us, n):
                sets = sum(len(u) for u in mv)
                if sets > top: continue
                opts = [[d for d in held if d != home[u[0]] and not (any(seg.loc[s, "HVL"] == "Y" for s in u) and d not in hvl)] for u in mv]
                for ds in itertools.product(*opts):
                    a = {s: d for s, d in home.items() if s not in out}
                    for u, d in zip(mv, ds): a.update({s: d for s in u})
                    desks = {d: tuple(sorted((s for s in a if a[s] == d), key=work.segs.index)) for d in held}
                    if max(map(len, desks.values())) > MAX_SEGMENTS: continue
                    t = np.array([test(x) for x in desks.values()])
                    A, B = t[:, :2].max(), t[:, 2:].min()
                    rows.append(dict(held_by_seller=" ".join(out) or "none", sets=sets,
                                     moves=", ".join(f"{s} to Desk {d}" for u, d in zip(mv, ds) for s in u) or "none",
                                     worst_A=A, worst_B=B, desk_shift_tests_failed=int((t[:, :2] > LIMIT_A).sum() + (t[:, 2:] < LIMIT_B).sum()),
                                     passes=bool(A <= LIMIT_A and B >= LIMIT_B),
                                     **{f"desk_{d}": " ".join(x) for d, x in desks.items()}))
    df = pd.DataFrame(rows)
    # how far past the limits, as a share of each limit; below 1 passes
    df["worst_share_of_limit"] = np.maximum(df.worst_A / LIMIT_A, (100 - df.worst_B) / (100 - LIMIT_B))
    return df.sort_values(["held_by_seller", "sets", "worst_share_of_limit"])


SENSITIVITY = [
    ("Base case", {}),
    ("Handling times 5% longer, all segments", dict(time_factor=1.05)),
    ("Handling times 6% longer, all segments", dict(time_factor=1.06)),
    ("Handling times 7% longer, all segments", dict(time_factor=1.07)),
    ("Handling times 10% longer, all segments", dict(time_factor=1.10)),
    ("Handling times 5% shorter, all segments", dict(time_factor=0.95)),
    ("Nueces Bend tasks take 10% longer than ours", dict(nb_time_factor=1.10)),
    ("Nueces Bend tasks take 12% longer than ours", dict(nb_time_factor=1.12)),
    ("Nueces Bend tasks take 15% longer than ours", dict(nb_time_factor=1.15)),
    ("Nueces Bend tasks take 20% longer than ours", dict(nb_time_factor=1.20)),
    ("Nueces Bend calls half of ours", dict(nb_calls=0.5)),
    ("Nueces Bend calls 1.5 times ours", dict(nb_calls=1.5)),
    ("Nueces Bend calls twice ours", dict(nb_calls=2.0)),
    ("Handling times drawn from the 880 timed tasks, no fitted curve", dict(empirical=True)),
    ("Upset ends after 10 quiet minutes (old Rev 2 rule)", dict(quiet=10.0)),
    ("Different random seed", dict(seed=7)),
    ("WRONG ON PURPOSE: one standard time for both shifts", dict(night_times=False)),
    ("WRONG ON PURPOSE: no Nueces Bend calls", dict(nb_calls=0.0)),
    ("WRONG ON PURPOSE: shared power trips broken apart", dict(break_links=True)),
]


def study_error(work, splits, draws=200, runs=10):
    """How much the size of the time study matters. The timed tasks are resampled within each task and
    shift, the standard times recomputed, and every split tested again on those times."""
    rng, keep = np.random.default_rng(work.seed), dict(work.mean)
    g = {k: v.to_numpy() for k, v in work.study.groupby(["kind", "shift"]).net}
    rows = []
    for i in range(draws):
        work.mean = {k: rng.choice(v, len(v)).mean() for k, v in g.items()}; work._cache.clear(); memo = {}
        for name, sp in splits.items():
            t = []
            for ss in sp.values():
                k = tuple(sorted(ss))
                if k not in memo: memo[k] = quick(work, list(k), runs)
                t.append(memo[k])
            t = np.array(t)
            rows.append(dict(split=name, draw=i + 1, worst_A=t[:, :2].max(), worst_B=t[:, 2:].min(),
                             passes=bool(t[:, :2].max() <= LIMIT_A and t[:, 2:].min() >= LIMIT_B)))
    work.mean = keep; work._cache.clear()
    d = pd.DataFrame(rows)
    return d.groupby("split", sort=False).agg(draws=("passes", "size"), passed=("passes", "sum"), worst_A_5th=("worst_A", lambda v: v.quantile(.05)),
        worst_A_median=("worst_A", "median"), worst_A_95th=("worst_A", lambda v: v.quantile(.95)), worst_B_5th=("worst_B", lambda v: v.quantile(.05)),
        worst_B_median=("worst_B", "median"), worst_B_95th=("worst_B", lambda v: v.quantile(.95))).reset_index()


def selftest():
    """Small cases with known answers."""
    def go(rows, hours=2):
        a, k, s = zip(*rows)
        return run_desk(np.array(a, float), np.array([RANK[x] for x in k]), np.array(s, float), hours)
    b, st = go([(0, "BATCH", 10), (4, "P1", 6), (5, "P2", 3)])
    assert st.tolist() == [0, 4, 16] and b[0] == 19              # P1 interrupts; batch resumes before P2
    b, st = go([(0, "P1", 9), (1, "P1", 5)]);            assert st.tolist() == [0, 9]          # P1 waits for P1
    b, st = go([(0, "CALL", 5), (1, "P3", 1), (2, "PUMP", 1), (3, "P2", 1)]); assert st.tolist() == [0, 7, 6, 5]
    b, st = go([(0, "ROUND", 2), (0, "P3", 4)]);         assert st.tolist() == [4, 0]
    b, st = go([(50, "BATCH", 30)]);                     assert b.tolist() == [10, 20]         # work runs into the next hour
    b, st = go([(0, "BATCH", 10), (2, "P1", 4), (3, "P1", 4)]); assert st.tolist() == [0, 2, 6] and b[0] == 18
    print("Self-test passed.")


# ---------------------------------------------------------------- running it
def load_splits(path):
    d = pd.read_csv(path, dtype={"segments": str})
    return {n: {int(r.desk): (r.segments.split() if isinstance(r.segments, str) else []) for r in g.itertuples()} for n, g in d.groupby("split", sort=False)}


def results_table(work, splits, runs):
    memo, rows = {}, []
    for name, sp in splits.items():
        for d, ss in sp.items():
            key = tuple(sorted(ss))
            if key not in memo: memo[key] = simulate(work, list(key), runs)
            for sh, v in memo[key][0].items():
                rows.append(dict(split=name, desk=d, segments=" ".join(ss), shift=sh, **v))
    return pd.DataFrame(rows), memo


def main():
    ap = argparse.ArgumentParser(description="Desk workload simulation, CRM Plan Section 6")
    here = Path(__file__).resolve().parent
    ap.add_argument("--inputs", default=str(here.parent / "inputs")); ap.add_argument("--splits", default=str(here / "desk_splits.csv"))
    ap.add_argument("--out", default="desk_sim_results.xlsx"); ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--seed", type=int, default=2026); ap.add_argument("--search", action="store_true")
    ap.add_argument("--sensitivity", action="store_true"); ap.add_argument("--selftest", action="store_true")
    g = ap.parse_args()
    selftest()
    if g.selftest: return
    t0 = time.time()
    work, info, splits = Work(g.inputs, g.seed), read_segments(g.inputs), load_splits(g.splits)
    unknown = {s for sp in splits.values() for ss in sp.values() for s in ss} - set(work.segs)
    if unknown: sys.exit(f"Segment names in {g.splits} that are not in the logs: {sorted(unknown)}")
    res, memo = results_table(work, splits, g.runs)
    gap = max(np.abs(quick(work, list(k), g.runs) - [v[0]["Day"]["A"], v[0]["Night"]["A"], v[0]["Day"]["B"], v[0]["Night"]["B"]]).max() for k, v in memo.items())
    print(f"Largest difference between the simulation and the direct calculation: {gap:.4f} points")
    sheets = {"Results": res}

    rule_rows = []
    for name, sp in splits.items():
        bad, sets, missing = rules(sp, info); r = res[res.split == name]
        ok = bool(r.A_pass.all() and r.B_pass.all() and not bad)
        rule_rows.append(dict(split=name, tests_and_rules="PASS" if ok else "FAIL", rule_breaks="; ".join(bad) or "none",
                              training_sets=len(sets), sets="; ".join(sets) or "none", not_on_a_desk=" ".join(missing) or "none"))
        print(f"\n{name}: {'PASS' if ok else 'FAIL'}   training sets: {'; '.join(sets) or 'none'}   not on a desk: {' '.join(missing) or 'none'}")
        for b in bad: print("   RULE BROKEN:", b)
        print(r[["desk", "segments", "shift", "busy", "A", "B"]].round(1).to_string(index=False))
    sheets["Splits"] = pd.DataFrame(rule_rows)
    sheets["Alarm rates"] = pd.DataFrame([dict(split=n, desk=d, segments=" ".join(ss), shift=sh, **v) for n, sp in splits.items()
                                          for d, ss in sp.items() for sh, v in alarm_rates(work, ss).items()])

    # whole-shift observations against the same shifts in the model
    ob = pd.read_excel(Path(g.inputs) / F_STUDY, sheet_name="Shift observations", header=2)
    ob.columns = ["start", "shift", "desk", "observed"]
    _, held, _ = info
    for i, r in ob.iterrows():
        key = tuple(sorted(held[int(r.desk)])); h = int(work.ck.hour_index((r.start.tz_localize(TZ) - work.ck.t0).total_seconds() / 60))
        if key not in memo: memo[key] = simulate(work, list(key), g.runs)
        ob.loc[i, "model"] = memo[key][1][h:h + 12].sum()
    sheets["Shift check"] = ob
    print("\nBusy minutes per 12-hour shift, observed and model:\n", ob.groupby("shift")[["observed", "model"]].mean().round(1).to_string())
    up = work.upsets.assign(shift=np.where(work.ck.is_day[work.ck.hour_index(work.ck.minutes(work.upsets.t))], "Day", "Night"))
    op = work.ops.assign(shift=np.where(work.ck.is_day[work.ck.hour_index(work.ck.minutes(work.ops.t))], "Day", "Night"))
    sheets["Arrivals"] = pd.concat([up, op]).groupby(["seg", "shift", "kind"]).size().unstack(fill_value=0)[TASKS].reset_index()
    sheets["Standard times"] = pd.DataFrame([dict(task=k, shift=s, mean_min=m, n=int(((work.study.kind == k) & (work.study["shift"] == s)).sum())) for (k, s), m in work.mean.items()])

    if g.sensitivity:
        rows = []
        for label, kw in SENSITIVITY:
            w = Work(g.inputs, **({"seed": g.seed} | kw)); m2 = {}
            for name, sp in splits.items():
                for d, ss in sp.items():
                    k = tuple(sorted(ss))
                    if k not in m2: m2[k] = quick(w, list(k), min(g.runs, 100))
                    v = m2[k]
                    rows.append(dict(case=label, split=name, desk=d, A_day=v[0], A_night=v[1], B_day=v[2], B_night=v[3],
                                     passes=bool(v[:2].max() <= LIMIT_A and v[2:].min() >= LIMIT_B)))
        sheets["Sensitivity"] = pd.DataFrame(rows)
        sheets["Study error"] = study_error(work, splits)
        print("\nAllowing for the size of the time study:\n", sheets["Study error"].round(2).to_string(index=False))
    if g.search:
        s = search(work, info); by = ["held_by_seller", "sets"]
        tot = s.groupby(by).agg(tried=("passes", "size"), passed=("passes", "sum"), closest_share_of_limit=("worst_share_of_limit", "min")).reset_index()
        sheets["Search summary"] = tot
        sheets["Search best"] = s.groupby(by).head(60)      # the sixty best of each kind
        print("\nEvery split, by training sets needed:\n", tot.round(3).to_string(index=False))
    with pd.ExcelWriter(g.out) as x:
        for n, d in sheets.items(): d.to_excel(x, sheet_name=n, index=False)
    print(f"\nWrote {g.out} in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
```

## Note\_to\_Stephanie\_six\_desk\_split.docx

[Open the file](output/Note_to_Stephanie_six_desk_split.docx) · Word document, 39 KB

**To:** Stephanie Reid **From:** Human Factors and Control Room Design **Date:** 17 June 2026

#### Recommendation

Brittany's split does not pass the workload tests in our control room plan. Another six-desk split does, so you do not need a seventh desk. It takes four training sets (one set is one segment taught to one desk's crew), and only three can be finished by 1 September. The seller should therefore keep NB-4 through October, at **\$77,000** (two months at \$38,500).

**Please ask Rebecca on the 18th for the \$77,000, and for her agreement to give the seller written notice by 31 July.**

#### Where the draft falls down

The plan applies two tests to every desk, days and nights separately. Desks 1, 2, 5 and 6 pass. Desks 3 and 4 do not (failures shaded).

| **Test**                                    | **Limit**      | **Desk 3 day** | **Desk 3 night** | **Desk 4 day** | **Desk 4 night** |
|---------------------------------------------|----------------|----------------|------------------|----------------|------------------|
| **A. Hours with more than 42 busy minutes** | 7.0% at most   | 3.2%           | **7.6%**         | 3.7%           | **9.7%**         |
| **B. P1 upsets started within 3 minutes**   | 95.0% at least | **93.3%**      | **92.9%**        | **92.9%**      | **92.6%**        |

- **Shared power.** An upset is a run of alarms on one segment. P1 is the most urgent kind: a station shutdown, very high pressure or a leak warning. The draft puts NB-5 with OC-08, both fed from the Choke Canyon substation, and NB-4 with OC-10, both fed from Fashing Road. About twice a week, each pair goes into P1 upset within seconds. Each upset takes 9 to 11 minutes and the controller can only work one at a time, so the second waits too long.

- **Busy nights.** The 40% average mixes day with night, leaves out Nueces Bend phone calls and uses one handling time for both shifts. Nueces Bend is busiest at night, and the May study shows that each kind of task takes about 30% longer then.

#### The split that passes

| **Desk**   | **From 1 September**       | **From 13 October** | **New to crew** | **Test A, day / night** | **Test B, day / night** |
|------------|----------------------------|---------------------|-----------------|-------------------------|-------------------------|
| **1**      | OC-01, OC-02, OC-03        | No change           | Nothing         | 1.1% / 2.2%             | 99.9% / 99.9%           |
| **2**      | OC-04, OC-05               | Adds NB-4           | NB-4            | 0.9% / 3.3%             | 99.2% / 98.8%           |
| **3**      | OC-06, OC-07, OC-08, OC-09 | No change           | OC-06           | 5.1% / 5.3%             | 98.1% / 99.1%           |
| **4**      | OC-10, OC-11, OC-12, OC-13 | No change           | OC-13           | 3.1% / 5.2%             | 99.7% / 98.2%           |
| **5**      | OC-14, OC-15, NB-5         | No change           | NB-5            | 0.7% / 2.5%             | 99.4% / 99.4%           |
| **6**      | NB-1, NB-2, NB-3           | No change           | Nothing         | 0.4% / 4.6%             | 99.8% / 99.1%           |
| **Seller** | NB-4                       | Nothing             |                 |                         |                         |

Results are for the final split. The September arrangement passes too; only Desk 2 differs, and it is lighter. No desk holds two segments on the same substation.

#### Training, in this order

1.  **OC-13 to Desk 4.**

2.  **NB-5 to Desk 5.** With these two done and NB-4 in Houston, every desk passes on 1 September.

3.  **OC-06 to Desk 3,** done by 28 August. If it runs late, OC-06 stays on Desk 2 and every desk still passes.

4.  **NB-4 to Desk 2,** done on 9 October. Desk 2 already has the endorsement for highly volatile liquids.

#### The morning of Tuesday 1 September

Handover starts at 05:45 as usual. At 06:00:

- Desk 6 takes NB-1, NB-2 and NB-3, and Desk 5 takes NB-5, from the Corpus Christi room, which then closes.

- NB-4 goes to the seller's Houston room. Nick needs to settle with the seller how that handover is made.

- Desk 5 gives OC-13 to Desk 4. Desk 2 gives OC-06 to Desk 3. Desk 1 does not change.

NB-4 comes to Desk 2 at 06:00 on Tuesday 13 October, the second working day after its training ends.

#### Why not something simpler

- **Take all five segments on 1 September.** We tried every split that needs three training sets or fewer, 25,978 of them. None passes. The closest has Desk 6 over the Test A limit on nights, at 8.1% against 7.0%.

- **Add a seventh desk.** It could not be staffed before the second quarter of 2027, and the seller stops on 30 November.

#### What could change this

- **The margin is thin.** The model matches the 40 shifts we watched (day 221 busy minutes in both; night 213 watched, 212 in the model). But if tasks took 7% longer than we timed, Desk 3 would fail. If Nueces Bend tasks took 12% longer than ours, Desk 6 would fail on nights. We have no timings for Nueces Bend, so we should time Desk 6 and watch Desks 3 and 4 in September. Allowing for the size of the time study, this split passed 196 times out of 200 and the draft never did.

- **Nueces Bend calls are an assumption.** We had no phone records, so we used our own call volumes. The split still passes at twice that volume.

- **Late training costs money.** If the fourth set runs past October, November costs another \$38,500, and 30 November is final. If on 31 July the second set looks unlikely to finish by 28 August, name NB-5 in the notice too, at \$38,500 a month. It cannot be added later.

- **Alarm floods.** Average alarm rates are manageable on every desk. But Desks 2, 5 and 6 would be in flood (more than 10 alarms) 1.8%, 1.7% and 3.7% of 10-minute periods, against an industry benchmark of about 1%. The cause is repeating Nueces Bend alarms. This is not a pass/fail test, but the worst repeaters should be fixed ahead of the 2027 alarm review.

#### Decisions needed

| **By**      | **Who**            | **What**                                                                     |
|-------------|--------------------|------------------------------------------------------------------------------|
| **18 June** | Stephanie, Rebecca | Agree the split and the \$77,000                                             |
| **26 June** | Stephanie to Karen | Confirm the training order                                                   |
| **31 July** | Nick               | Written notice to the seller naming NB-4, after a check on training progress |
