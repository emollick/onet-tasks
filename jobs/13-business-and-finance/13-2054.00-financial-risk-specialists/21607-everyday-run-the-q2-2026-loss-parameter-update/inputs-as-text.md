# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-STD-014\_Loss\_Parameter\_Standard\_v3.2.docx

[Open the file](inputs/CR-STD-014_Loss_Parameter_Standard_v3.2.docx) · Word document, 40 KB

Core Commercial portfolio. Effective 1 January 2026.

#### 1. Scope

This standard sets how 12-month probability of default (PD) and loss given default (LGD) are estimated each quarter for the Core Commercial portfolio, and how they are used to compute expected loss and the one-year loss distribution. The as-of date is the last day of the quarter.

#### 2. Default

An obligor is in default from the earliest of 90 days past due, a bankruptcy filing, placement on non-accrual, or repossession of the equipment. The default date is recorded in the default events extract. Default is an obligor-level event. All contracts of a defaulted obligor are in default.

A defaulted obligor shows grade D at each quarter-end until the workout ends. If the default is cured, the obligor is regraded 1 to 7 and counts as performing again from the first quarter-end at which it carries that grade.

#### 3. PD

- Form five annual cohorts, at the as-of date less five, four, three, two and one years. A cohort holds every obligor graded 1 to 7 at that date.

- Obligors graded D or NR (not yet rated) at the cohort date are left out.

- An obligor counts as a default if it has a default date after the cohort date and on or before the date one year later. One obligor counts once per cohort.

- Obligors that pay off or leave without defaulting stay in the denominator. No withdrawal adjustment is made.

- The PD for a grade is pooled defaults divided by pooled obligors over the five cohorts, at the grade held on the cohort date.

- The interval is the 95% two-sided exact binomial (Clopper-Pearson) interval on the pooled counts.

#### 4. LGD

- Use defaults dated within the five years ending on the as-of date.

- Use events with status CLOSED or CURED. Treat an event still open 24 months or more after default as complete with no further recovery. Leave out other open events, and report how many there are.

- Discount every cash flow, recoveries and costs alike, to the default date at the contract rate of the event: amount / (1 + rate)^(days / 365). Costs and NSF reversals are negative in the extract.

- Event LGD is 1 less the sum of discounted cash flows divided by exposure at default (EAD). It is floored at 0% and is not capped.

- The LGD for an equipment class is the EAD-weighted average of event LGDs. Report the simple average beside it.

- The interval is a 95% percentile bootstrap: resample events within the class, at least 10,000 times, and recompute the weighted average.

#### 5. Changing an approved parameter

The approved set stays in force until the Credit Risk Committee changes it. Each quarter the approved value is compared with the 95% interval of the new estimate.

| **Approved value**   | **Prior quarter action** | **This quarter action**                                        |
|----------------------|--------------------------|----------------------------------------------------------------|
| Inside the interval  | Any                      | None. An earlier watch is cleared.                             |
| Outside the interval | None                     | Watch. The approved value stays.                               |
| Outside the interval | Watch                    | Change. Propose the new estimate, PD to 0.01% and LGD to 0.1%. |

The proposed set is the approved set with the changes made. Parameters on watch keep their approved value in it.

#### 6. Expected loss

- Exposure is net investment on own-book performing contracts at the as-of date. Leave out grade D contracts, which are reserved individually by the Controller, and contracts funded on a non-recourse basis (NRD), where the funder bears the credit loss.

- Expected loss is net investment x PD of the obligor grade x LGD of the contract equipment class. NR obligors carry the Grade 5 PD.

- When a change is proposed, report expected loss on both the approved and the proposed set.

#### 7. One-year loss distribution

Simulate defaults with a one-factor Gaussian model at obligor level. Obligor i defaults when √ρ · Z + √(1 − ρ) · εᵢ is below Φ⁻¹(PDᵢ), where Z and εᵢ are independent standard normals.

- Asset correlation ρ is 8% for all obligors.

- All own-book contracts of an obligor default together. LGD is fixed at the class value.

- Run at least 100,000 trials and record the seed.

- Report the mean, standard deviation, and 50th, 90th, 95th, 99th, 99.5th and 99.9th percentiles. Unexpected loss is the 99.9th percentile less expected loss.

- When a change is proposed, run both sets.

The appetite limit is a 1-in-100 (99th percentile) loss of no more than 4.25% of own-book performing net investment. A result above the limit is reported to the Chief Risk Officer the same day.

#### 8. Supplementary tests

Tests on a segment may be added when the Committee or the Chief Risk Officer asks for one. The analyst chooses the method, states it in the workbook and reports the size of the effect with a 95% interval. Segment findings do not change the approved set on their own.

#### 9. Workbook

Results are issued as Loss_Parameters_YYYYQn.xlsx with Summary, Approved, PD, LGD, Expected Loss, Loss Distribution and Run Log tabs. Counts, exposures and parameters sit in cells so that a reviewer can recompute rates and expected loss. The Run Log ties inputs to the extract control totals.

#### Version history

| **Version** | **Date**   | **Change**                                                              |
|-------------|------------|-------------------------------------------------------------------------|
| 3.0         | 1 Jul 2023 | Five annual cohorts replace quarterly overlapping cohorts               |
| 3.1         | 1 Oct 2024 | Aged open events treated as complete at 24 months, previously 36        |
| 3.2         | 1 Jan 2026 | Two-quarter rule in section 5. Appetite limit moved from 4.50% to 4.25% |

## Loss\_Parameters\_2026Q1.xlsx

[Open the file](inputs/Loss_Parameters_2026Q1.xlsx) · Excel workbook, 22 KB

**Sheet: Summary**

| Core Commercial loss parameters, 2026Q1 |   |   |   |   |
|---|---|---|---|---|
| As of 31 March 2026. For the Credit Risk Committee, 23 April 2026. |   |   |   |   |
| No parameter changes this quarter. Three parameters go on watch. |   |   |   |   |
| Headline | 2026Q1 | 2025Q4 |   |   |
| Own-book performing net investment (\$) | 463,166,581.49 | 455218340 |   |   |
| One-year expected loss (\$) | 5,869,134.84 | 5712400 |   |   |
| Expected loss rate | 0.0127 | 0.0125 |   |   |
| 1-in-100 loss (\$) | 18704586 | 18215000 |   |   |
| 1-in-100 loss, % of net investment | 0.0404 | 0.04 |   |   |
| Appetite limit | 0.0425 | 0.0425 |   |   |
| On watch | Approved | 2026Q1 estimate | 95% interval | Action |
| Grade 3 PD | 0.0115 | 0.0075 | 0.49% to 1.10% | Watch, first quarter outside |
| Grade 4 PD | 0.018 | 0.0256 | 2.05% to 3.15% | Watch, first quarter outside |
| Construction LGD | 0.44 | 0.3168 | 24.8% to 39.8% | Watch, first quarter outside |
| Grade 3 defaults and Construction recoveries are running better than approved. Grade 4 defaults are running worse. |   |   |   |   |
| Each parameter changes only if the approved value is outside the interval again in 2026Q2. |   |   |   |   |
| The 1-in-100 loss is inside the 4.25% limit. |   |   |   |   |

**Sheet: Approved**

| Approved parameter set |   |   |   |
|---|---|---|---|
| Approved by the Credit Risk Committee 19 November 2025, effective 1 December 2025. No changes since. |   |   |   |
| Risk grade | Approved 12-month PD | Equipment class | Approved LGD |
| 1 | 0.0025 | TRK | 0.42 |
| 2 | 0.006 | CON | 0.44 |
| 3 | 0.0115 | MHE | 0.45 |
| 4 | 0.018 | FSV | 0.6 |
| 5 | 0.041 | MED | 0.45 |
| 6 | 0.074 | MFG | 0.38 |
| 7 | 0.165 |   |   |
| NR accounts carry the Grade 5 PD (CR-STD-014 section 6). |   |   |   |

**Sheet: PD**

| 12-month PD by risk grade |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Core Commercial portfolio. As of 31 March 2026. Run under CR-STD-014 v3.2. Cohorts at 31 March 2021 to 2025, pooled. |   |   |   |   |   |   |   |   |   |   |
| Risk grade | Obligor-years | Defaults | Observed PD | 95% lower | 95% upper | Approved PD | Outside interval? | 2025Q4 status | 2026Q1 action |   |
| 1 | 1200 | 6 | 0.005 | 0.0018 | 0.0109 | 0.0025 | No | None | None |   |
| 2 | 2100 | 10 | 0.0048 | 0.0023 | 0.0087 | 0.006 | No | None | None |   |
| 3 | 3335 | 25 | 0.0075 | 0.0049 | 0.011 | 0.0115 | Yes | None | Watch |   |
| 4 | 3400 | 87 | 0.0256 | 0.0205 | 0.0315 | 0.018 | Yes | None | Watch |   |
| 5 | 2348 | 98 | 0.0417 | 0.034 | 0.0506 | 0.041 | No | None | None |   |
| 6 | 1442 | 117 | 0.0811 | 0.0676 | 0.0964 | 0.074 | No | None | None |   |
| 7 | 764 | 128 | 0.1675 | 0.1417 | 0.1959 | 0.165 | No | None | None |   |
| Total | 14589 | 471 | 0.0323 |   |   |   |   |   |   |   |
| By cohort |   |   |   |   |   |   |   |   |   |   |
| Risk grade | 2021-03-31 obligors | 2021-03-31 defaults | 2022-03-31 obligors | 2022-03-31 defaults | 2023-03-31 obligors | 2023-03-31 defaults | 2024-03-31 obligors | 2024-03-31 defaults | 2025-03-31 obligors | 2025-03-31 defaults |
| 1 | 229 | 1 | 239 | 1 | 251 | 2 | 249 | 2 | 232 | 0 |
| 2 | 407 | 2 | 412 | 2 | 403 | 1 | 442 | 3 | 436 | 2 |
| 3 | 637 | 5 | 677 | 5 | 660 | 1 | 669 | 8 | 692 | 6 |
| 4 | 635 | 12 | 660 | 14 | 698 | 17 | 686 | 17 | 721 | 27 |
| 5 | 432 | 15 | 461 | 17 | 497 | 21 | 486 | 23 | 472 | 22 |
| 6 | 264 | 11 | 292 | 19 | 296 | 33 | 305 | 32 | 285 | 22 |
| 7 | 146 | 13 | 150 | 22 | 165 | 21 | 149 | 30 | 154 | 42 |
| Total | 2750 | 59 | 2891 | 80 | 2970 | 96 | 2986 | 115 | 2992 | 121 |
| Default rate |   | 0.0215 |   | 0.0277 |   | 0.0323 |   | 0.0385 |   | 0.0404 |
| Grades 1 and 2 invert by 0.02 points on six and ten defaults. Within noise, both approved PDs stand. |   |   |   |   |   |   |   |   |   |   |

**Sheet: LGD**

| LGD by equipment class |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Commercial portfolio. As of 31 March 2026. Run under CR-STD-014 v3.2. Defaults 1 April 2021 to 31 March 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Equipment class | Events used | of which aged open | Open, excluded | EAD of events used | LGD, EAD-weighted | LGD, simple average | 95% lower | 95% upper | Approved LGD | Outside interval? | 2025Q4 status | 2026Q1 action |
| TRK | 129 | 0 | 40 | 22,088,764.39 | 0.5045 | 0.5035 | 0.3562 | 0.6385 | 0.42 | No | None | None |
| CON | 67 | 1 | 18 | 19,853,499.45 | 0.3168 | 0.3876 | 0.2482 | 0.398 | 0.44 | Yes | None | Watch |
| MHE | 66 | 0 | 15 | 6,471,888.12 | 0.4624 | 0.5119 | 0.379 | 0.5761 | 0.45 | No | None | None |
| FSV | 46 | 0 | 12 | 4,167,435.18 | 0.517 | 0.5695 | 0.3851 | 0.6626 | 0.6 | No | None | None |
| MED | 46 | 1 | 14 | 6,824,272.98 | 0.4509 | 0.4323 | 0.3781 | 0.5201 | 0.45 | No | None | None |
| MFG | 49 | 1 | 14 | 8,759,702.41 | 0.2803 | 0.3901 | 0.1779 | 0.4149 | 0.38 | No | None | None |
| Total | 403 | 3 | 113 | 68,165,562.53 |   |   |   |   |   |   |   |   |
| Intervals: percentile bootstrap over events within class, 10,000 resamples. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Expected Loss**

| One-year expected loss |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Core Commercial portfolio. As of 31 March 2026. Run under CR-STD-014 v3.2. Own-book performing net investment, approved parameters. |   |   |   |   |   |   |   |   |
| Net investment (\$) |   |   |   |   |   |   |   |   |
| Risk grade | PD | TRK | CON | MHE | FSV | MED | MFG | Total |
| 1 | 0.0025 | 6,247,644.46 | 9,907,348.61 | 3,557,302.45 | 2,735,375.68 | 5,923,540.38 | 4,277,072.85 | 32,648,284.43 |
| 2 | 0.006 | 15,019,031.55 | 15,516,183.75 | 9,376,173.84 | 5,401,019.68 | 8,645,268.44 | 11,402,928.40 | 65,360,605.66 |
| 3 | 0.0115 | 35,347,090.19 | 23,409,881.83 | 12,895,956.28 | 8,176,101.81 | 10,617,606.34 | 12,888,807.14 | 103,335,443.59 |
| 4 | 0.018 | 35,621,874.39 | 34,638,770.57 | 10,866,821.17 | 9,505,635.63 | 13,824,593.74 | 10,538,670.75 | 114,996,366.25 |
| 5 | 0.041 | 24,656,455.61 | 22,874,884.96 | 9,294,758.44 | 7,126,872.89 | 10,938,556.22 | 9,557,036.58 | 84,448,564.70 |
| 6 | 0.074 | 8,149,950.01 | 7,637,106.79 | 3,341,510.38 | 2,919,922.70 | 5,310,150.25 | 9,509,865.27 | 36,868,505.40 |
| 7 | 0.165 | 3,066,913.08 | 4,969,679.95 | 2,926,472.42 | 1,821,673.10 | 2,626,131.28 | 3,274,747.99 | 18,685,617.82 |
| NR | 0.041 | 897347 | 4,633,307.76 | 596973 | 379221 | 156370 | 159976 | 6,823,193.64 |
| Total |   | 129,006,305.94 | 123,587,164.22 | 52,855,967.73 | 38,065,822.23 | 58,042,216.83 | 61,609,104.54 | 463,166,581.49 |
| Expected loss (\$) |   |   |   |   |   |   |   |   |
| Risk grade | PD | TRK | CON | MHE | FSV | MED | MFG | Total |
| LGD |   | 0.42 | 0.44 | 0.45 | 0.6 | 0.45 | 0.38 |   |
| 1 | 0.0025 | 6560.03 | 10898.1 | 4001.97 | 4103.06 | 6663.98 | 4063.22 | 36290.3 |
| 2 | 0.006 | 37848 | 40962.7 | 25315.7 | 19443.7 | 23342.2 | 25998.7 | 172911 |
| 3 | 0.0115 | 170726 | 118454 | 66736.6 | 56415.1 | 54946.1 | 56324.1 | 523602 |
| 4 | 0.018 | 269301 | 274339 | 88021.3 | 102661 | 111979 | 72084.5 | 918386 |
| 5 | 0.041 | 424584 | 412663 | 171488 | 175321 | 201816 | 148899 | 1,534,771.45 |
| 6 | 0.074 | 253300 | 248664 | 111272 | 129645 | 176828 | 267417 | 1,187,126.92 |
| 7 | 0.165 | 212537 | 360799 | 217291 | 180346 | 194990 | 205327 | 1,371,289.00 |
| NR | 0.041 | 15452.3 | 83584.9 | 11014.1 | 9328.83 | 2885.03 | 2492.42 | 124758 |
| Total |   | 1,390,309.80 | 1,550,364.63 | 695141 | 677263 | 773451 | 782606 | 5,869,134.84 |
| EL rate |   | 0.0108 | 0.0125 | 0.0132 | 0.0178 | 0.0133 | 0.0127 | 0.0127 |

**Sheet: Loss Distribution**

| One-year loss distribution |   |   |
|---|---|---|
| Core Commercial portfolio. As of 31 March 2026. Run under CR-STD-014 v3.2. Approved parameters. |   |   |
| Measure | Loss (\$) | % of net investment |
| Mean of simulated losses | 5876666 | 0.0127 |
| Standard deviation | 3823648 | 0.0083 |
| 50th percentile | 5007391 | 0.0108 |
| 90th percentile | 10887190 | 0.0235 |
| 95th percentile | 13207898 | 0.0285 |
| 99th percentile (1-in-100) | 18704586 | 0.0404 |
| 99.5th percentile | 21026573 | 0.0454 |
| 99.9th percentile | 26636498 | 0.0575 |
| Expected loss (analytic) | 5,869,134.84 | 0.0127 |
| Unexpected loss at 99.9% | 20,767,363.16 | 0.0448 |
| Appetite limit, 1-in-100 loss | 0.0425 |   |
| 1-in-100 loss | 0.0404 |   |
| Headroom | 0.0021 |   |
| Headroom (\$) | 979994 |   |
| 100,000 trials, 3,004 obligors, asset correlation 8%, LGD fixed by class, seed 20260331. |   |   |

**Sheet: Run Log**

| Run log |   |
|---|---|
| Item | Detail |
| Run date | 14 April 2026 |
| Prepared by | Wei Garrett |
| Reviewed by | Delia Cole, 16 April 2026 |
| Rating history | rating\_history\_2026Q1.csv |
| Default events | default\_events\_2026Q1.xlsx, 516 events |
| Portfolio tape | portfolio\_tape\_20260331.csv, 4,979 contracts, \$482,834,075.66 |
| Removed: grade D | 185 contracts, \$13,122,082.00 |
| Removed: non-recourse funded | 86 contracts, \$6,545,412.17 |
| Own-book performing | 4,708 contracts, \$463,166,581.49 |
| Software | Python 3.12, numpy, scipy |
| Seeds | Bootstrap and simulation both 20260331 |

## default\_events\_2026Q2.xlsx

[Open the file](inputs/default_events_2026Q2.xlsx) · Excel workbook, 105 KB

**Sheet: Events**

| event\_id | obligor\_id | default\_date | trigger | equip\_class | ead | contract\_rate | status | closed\_date | workout\_note |
|---|---|---|---|---|---|---|---|---|---|
| DE21-0001 | OB104609 | 2021-04-07 | REPO | MED | 4286.15 | 0.0528 | CLOSED | 2021-10-22 |   |
| DE21-0002 | OB112972 | 2021-04-19 | NACR | MHE | 68817.9 | 0.0544 | CLOSED | 2022-03-28 |   |
| DE21-0003 | OB110993 | 2021-04-21 | BKCY | TRK | 146522 | 0.0806 | CLOSED | 2022-09-27 |   |
| DE21-0004 | OB114843 | 2021-04-21 | 90DPD | TRK | 160845 | 0.0564 | CLOSED | 2022-06-22 |   |
| DE21-0005 | OB112667 | 2021-04-28 | 90DPD | MED | 334041 | 0.0597 | CLOSED | 2022-05-29 |   |
| DE21-0006 | OB104346 | 2021-05-05 | 90DPD | CON | 529213 | 0.0677 | CLOSED | 2021-09-07 |   |
| DE21-0007 | OB110071 | 2021-05-12 | BKCY | MFG | 83007.8 | 0.0718 | CLOSED | 2022-05-12 |   |
| DE21-0008 | OB108350 | 2021-05-13 | REPO | CON | 23915.4 | 0.0731 | CLOSED | 2022-01-11 |   |
| DE21-0009 | OB118673 | 2021-05-18 | REPO | MHE | 163611 | 0.0652 | CLOSED | 2022-01-06 |   |
| DE21-0010 | OB115459 | 2021-05-25 | NACR | TRK | 99518.8 | 0.0609 | CLOSED | 2021-10-22 |   |
| DE21-0011 | OB116331 | 2021-05-26 | REPO | CON | 183424 | 0.0656 | CLOSED | 2022-04-13 |   |
| DE21-0012 | OB110229 | 2021-05-27 | BKCY | CON | 308627 | 0.0552 | CLOSED | 2022-12-26 |   |
| DE21-0013 | OB101087 | 2021-05-31 | 90DPD | MFG | 17293.6 | 0.0813 | CLOSED | 2022-03-10 |   |
| DE21-0014 | OB113331 | 2021-06-03 | 90DPD | FSV | 47203.3 | 0.0599 | CLOSED | 2023-05-23 |   |
| DE21-0015 | OB110923 | 2021-06-14 | BKCY | CON | 88626.7 | 0.0576 | CURED | 2021-10-22 |   |
| DE21-0016 | OB118880 | 2021-06-16 | 90DPD | MHE | 165952 | 0.0806 | CLOSED | 2021-12-03 |   |
| DE21-0017 | OB115233 | 2021-06-22 | 90DPD | MED | 26504.4 | 0.058 | CURED | 2022-02-05 |   |
| DE21-0018 | OB104739 | 2021-07-04 | 90DPD | MHE | 73609.4 | 0.042 | CLOSED | 2022-02-13 |   |
| DE21-0019 | OB113749 | 2021-07-06 | 90DPD | MFG | 238916 | 0.0638 | CLOSED | 2022-03-24 |   |
| DE21-0020 | OB107868 | 2021-07-24 | 90DPD | MFG | 19116.7 | 0.0785 | CLOSED | 2022-11-10 |   |
| DE21-0021 | OB115202 | 2021-08-03 | 90DPD | MHE | 425641 | 0.0823 | CLOSED | 2023-07-14 |   |
| DE21-0022 | OB118257 | 2021-08-11 | 90DPD | TRK | 115548 | 0.0594 | CLOSED | 2023-04-28 |   |
| DE21-0023 | OB105320 | 2021-08-18 | 90DPD | FSV | 194695 | 0.0607 | CLOSED | 2022-07-11 |   |
| DE21-0024 | OB116145 | 2021-08-22 | BKCY | MHE | 124647 | 0.0533 | CLOSED | 2022-09-09 |   |
| DE21-0025 | OB112639 | 2021-08-25 | BKCY | MFG | 38455.3 | 0.0701 | CLOSED | 2022-11-10 |   |
| DE21-0026 | OB111770 | 2021-09-11 | 90DPD | TRK | 90508.8 | 0.0562 | CLOSED | 2024-08-08 |   |
| DE21-0027 | OB105829 | 2021-09-17 | BKCY | MFG | 22061.3 | 0.0639 | CLOSED | 2022-05-24 |   |
| DE21-0028 | OB111094 | 2021-09-23 | 90DPD | MHE | 9549.24 | 0.0686 | CLOSED | 2022-11-13 |   |
| DE21-0029 | OB110634 | 2021-10-02 | 90DPD | FSV | 28845.6 | 0.0548 | CLOSED | 2022-07-17 |   |
| DE21-0030 | OB111391 | 2021-10-02 | BKCY | MHE | 443831 | 0.0599 | CLOSED | 2022-06-27 |   |
| DE21-0031 | OB116299 | 2021-10-02 | 90DPD | MFG | 95203.9 | 0.0716 | CLOSED | 2022-07-02 |   |
| DE21-0032 | OB119660 | 2021-10-03 | BKCY | TRK | 54511.8 | 0.0452 | CLOSED | 2023-07-11 |   |
| DE21-0033 | OB110668 | 2021-10-05 | REPO | MED | 115216 | 0.0455 | CLOSED | 2022-09-14 |   |
| DE21-0034 | OB114357 | 2021-10-05 | NACR | FSV | 51567.2 | 0.0589 | CLOSED | 2022-08-10 |   |
| DE21-0035 | OB108635 | 2021-10-07 | 90DPD | CON | 292083 | 0.0681 | CLOSED | 2022-10-11 |   |
| DE21-0036 | OB112441 | 2021-10-12 | NACR | TRK | 87010.6 | 0.0712 | CLOSED | 2022-08-06 |   |
| DE21-0037 | OB104166 | 2021-10-16 | 90DPD | MHE | 10755.4 | 0.0537 | CLOSED | 2022-11-22 |   |
| DE21-0038 | OB112353 | 2021-10-17 | 90DPD | TRK | 39324.8 | 0.0728 | CLOSED | 2022-11-21 |   |
| DE21-0039 | OB106919 | 2021-10-20 | 90DPD | CON | 14251.9 | 0.066 | CLOSED | 2022-11-18 |   |
| DE21-0040 | OB114015 | 2021-10-22 | 90DPD | MHE | 27937 | 0.0658 | CLOSED | 2022-08-02 |   |
| DE21-0041 | OB118902 | 2021-10-24 | REPO | TRK | 87308.1 | 0.0684 | CURED | 2022-02-28 |   |
| DE21-0042 | OB116270 | 2021-11-07 | 90DPD | TRK | 28704 | 0.066 | CLOSED | 2023-02-15 |   |
| DE21-0043 | OB118522 | 2021-11-10 | 90DPD | FSV | 72293.8 | 0.0486 | CLOSED | 2022-08-06 |   |
| DE21-0044 | OB118207 | 2021-11-21 | 90DPD | FSV | 341793 | 0.061 | CLOSED | 2022-10-18 |   |
| DE21-0045 | OB119475 | 2021-11-25 | BKCY | MHE | 36176 | 0.0688 | CLOSED | 2022-06-03 |   |
| DE21-0046 | OB113611 | 2021-11-30 | 90DPD | MHE | 31856.3 | 0.072 | CLOSED | 2022-11-24 |   |
| DE21-0047 | OB119593 | 2021-12-10 | BKCY | TRK | 152071 | 0.0576 | CLOSED | 2022-06-19 |   |
| DE21-0048 | OB114501 | 2021-12-11 | 90DPD | CON | 172973 | 0.0655 | CLOSED | 2024-03-10 |   |
| DE21-0049 | OB110827 | 2021-12-15 | REPO | MFG | 203296 | 0.042 | CLOSED | 2023-11-01 |   |
| DE21-0050 | OB118626 | 2021-12-19 | NACR | FSV | 78752.8 | 0.0618 | CLOSED | 2022-08-15 |   |
| DE21-0051 | OB109459 | 2021-12-21 | NACR | MHE | 24329.3 | 0.0499 | CLOSED | 2022-09-27 |   |
| DE21-0052 | OB112450 | 2021-12-24 | 90DPD | MFG | 19710.6 | 0.0719 | CLOSED | 2022-08-11 |   |
| DE21-0053 | OB105127 | 2021-12-29 | 90DPD | TRK | 101430 | 0.0637 | CURED | 2022-02-27 |   |
| DE21-0054 | OB109380 | 2021-12-31 | 90DPD | FSV | 74924.6 | 0.0662 | CLOSED | 2022-08-23 |   |
| DE22-0001 | OB113943 | 2022-01-01 | BKCY | CON | 112833 | 0.0622 | CLOSED | 2022-07-29 |   |
| DE22-0002 | OB117421 | 2022-01-21 | 90DPD | CON | 63308.6 | 0.0781 | CLOSED | 2023-06-09 |   |
| DE22-0003 | OB114190 | 2022-02-17 | 90DPD | MFG | 439121 | 0.0721 | CURED | 2022-07-21 |   |
| DE22-0004 | OB115361 | 2022-02-27 | REPO | TRK | 117303 | 0.0758 | CLOSED | 2023-07-24 |   |
| DE22-0005 | OB116123 | 2022-03-08 | NACR | TRK | 15813.6 | 0.0688 | CLOSED | 2022-08-07 |   |

… (496 more rows in the original file)

**Sheet: Cashflows**

| event\_id | post\_date | txn\_code | amount |
|---|---|---|---|
| DE21-0001 | 2021-05-14 | REPO | -257.17 |
| DE21-0001 | 2021-06-28 | PMT | 100.19 |
| DE21-0001 | 2021-07-23 | PMT | 100.19 |
| DE21-0001 | 2021-08-12 | SALE | 2884.28 |
| DE21-0001 | 2021-08-12 | REMK | -201.9 |
| DE21-0001 | 2021-08-17 | PMT | 100.19 |
| DE21-0001 | 2021-09-11 | PMT | 100.19 |
| DE21-0001 | 2021-09-17 | LEGL | -342.89 |
| DE21-0001 | 2021-10-06 | PMT | 100.19 |
| DE21-0002 | 2021-06-21 | REPO | -3579.75 |
| DE21-0002 | 2021-08-31 | SALE | 14170.7 |
| DE21-0002 | 2021-08-31 | REMK | -991.95 |
| DE21-0002 | 2021-11-15 | GUAR | 845.17 |
| DE21-0002 | 2022-01-30 | LEGL | -3964.91 |
| DE21-0002 | 2022-03-05 | GUAR | 845.17 |
| DE21-0003 | 2021-07-26 | REPO | -5556.8 |
| DE21-0003 | 2021-11-28 | SALE | 72414.2 |
| DE21-0003 | 2021-11-28 | REMK | -5068.99 |
| DE21-0003 | 2022-07-05 | LEGL | -5064.93 |
| DE21-0003 | 2022-08-26 | PMT | 45281.5 |
| DE21-0003 | 2022-08-30 | NSF | -45281.5 |
| DE21-0004 | 2021-07-08 | REPO | -5633.76 |
| DE21-0004 | 2021-11-01 | PMT | 4386.31 |
| DE21-0004 | 2021-11-14 | SALE | 31962.5 |
| DE21-0004 | 2021-11-14 | REMK | -2237.37 |
| DE21-0004 | 2022-01-09 | PMT | 4386.31 |
| DE21-0004 | 2022-03-18 | PMT | 4386.31 |
| DE21-0004 | 2022-03-22 | NSF | -4386.31 |
| DE21-0004 | 2022-04-13 | LEGL | -838.14 |
| DE21-0004 | 2022-05-25 | PMT | 4386.31 |
| DE21-0005 | 2021-07-10 | REPO | -3116.81 |
| DE21-0005 | 2021-10-02 | SALE | 148023 |
| DE21-0005 | 2021-10-02 | REMK | -10361.6 |
| DE21-0005 | 2021-11-15 | PMT | 24791 |
| DE21-0005 | 2022-02-08 | PMT | 24791 |
| DE21-0005 | 2022-03-25 | LEGL | -2755.71 |
| DE21-0005 | 2022-05-03 | PMT | 24791 |
| DE21-0006 | 2021-05-29 | REPO | -2137.42 |
| DE21-0006 | 2021-06-29 | PMT | 36485.4 |
| DE21-0006 | 2021-07-17 | SALE | 227222 |
| DE21-0006 | 2021-07-17 | REMK | -15905.5 |
| DE21-0006 | 2021-07-18 | PMT | 36485.4 |
| DE21-0006 | 2021-08-06 | PMT | 36485.4 |
| DE21-0006 | 2021-08-14 | LEGL | -1790.15 |
| DE21-0006 | 2021-08-26 | PMT | 36485.4 |
| DE21-0007 | 2021-07-18 | REPO | -3073.78 |
| DE21-0007 | 2021-11-09 | SALE | 7703.68 |
| DE21-0007 | 2021-11-09 | REMK | -539.26 |
| DE21-0007 | 2022-03-13 | LEGL | -1668.54 |
| DE21-0007 | 2022-04-18 | INS | 2441.45 |
| DE21-0008 | 2021-06-27 | REPO | -1434.93 |
| DE21-0008 | 2021-08-10 | SALE | 12981.4 |
| DE21-0008 | 2021-08-10 | REMK | -908.7 |
| DE21-0008 | 2021-11-30 | LEGL | -1913.23 |
| DE21-0008 | 2021-12-24 | INS | 5499.54 |
| DE21-0009 | 2021-06-30 | REPO | -3661.56 |
| DE21-0009 | 2021-09-12 | PMT | 13530.4 |
| DE21-0009 | 2021-09-17 | SALE | 98117.4 |
| DE21-0009 | 2021-09-17 | REMK | -6868.22 |

… (2,782 more rows in the original file)

**Sheet: Codes**

| field | code | meaning |
|---|---|---|
| trigger | 90DPD | 90 or more days past due |
| trigger | BKCY | Bankruptcy filing by obligor |
| trigger | NACR | Placed on non-accrual before 90 days |
| trigger | REPO | Equipment repossessed or surrendered |
| status | CLOSED | Workout complete, balance charged off or collected |
| status | CURED | Arrears cleared, remaining balance returned to accrual |
| status | OPEN | Still in workout at 30 Jun 2026 |
| txn\_code | SALE | Equipment sale proceeds |
| txn\_code | GUAR | Guarantor payment |
| txn\_code | PMT | Obligor payment |
| txn\_code | INS | Insurance proceeds |
| txn\_code | NSF | Reversal of returned obligor payment |
| txn\_code | CURE | Balance returned to accrual on cure |
| txn\_code | REPO | Repossession, transport and storage cost |
| txn\_code | REMK | Remarketing commission |
| txn\_code | LEGL | Outside counsel and filing cost |
| equip\_class | TRK | Transportation (trucks, trailers) |
| equip\_class | CON | Construction |
| equip\_class | MHE | Material handling |
| equip\_class | FSV | Food service |
| equip\_class | MED | Medical / dental |
| equip\_class | MFG | Machine tools / manufacturing |

## extract\_notes\_2026Q2.txt

[Open the file](inputs/extract_notes_2026Q2.txt) · text, 2 KB

```
CORE COMMERCIAL EXTRACTS 2026Q2
As of 30 June 2026. Pulled 10 July 2026 from the lease system and the workout ledger.
Selam Gibson, Risk Data

CONTROL TOTALS
rating_history_2026Q2.csv       6,142 obligors
                                at 2026Q2: 3,072 graded 1-7, 6 NR, 132 D
default_events_2026Q2.xlsx
  Events                        555 events, EAD $90,753,451.25
  Cashflows                     2,841 rows, net $46,024,348.05
portfolio_tape_20260630.csv     5,002 contracts, net investment $485,583,093.54

RATING HISTORY
One row per obligor on book at any quarter-end from 2021Q1 to 2026Q2.
Columns 2021Q1 ... 2026Q2 hold the grade at that quarter-end.
  1-7    risk grade, 1 best
  NR     booked, not yet rated
  D      in default
  blank  not on book
primary_class is the obligor's main equipment class, set at onboarding.
Grades are as held at the time. They are not restated later.

DEFAULT EVENTS
One row per default dated after 31 March 2021. An obligor can appear more than once.
equip_class is the obligor's primary class. ead is total net investment on the default date.
contract_rate is the balance-weighted rate of the obligor's contracts on the default date.
Cashflows hold everything posted through 30 June 2026. Code meanings are on the Codes tab.

PORTFOLIO TAPE
One row per contract.
  net_investment   net investment in the lease or loan, $
  contract_rate    annual implicit rate
  risk_grade       obligor grade at 30 June 2026
  accrual_status   ACC accruing, NACC non-accrual
  funding          OB own book, NRD non-recourse discounted to a funder
equip_class is the contract's own class. It can differ from the obligor's primary class.
Obligor names are masked. Obligor IDs match across all three files.
```

## portfolio\_tape\_20260630.csv

[Open the file](inputs/portfolio_tape_20260630.csv) · CSV table, 399 KB

| contract\_no | obligor\_id | equip\_class | state | book\_date | term\_mo | remaining\_mo | orig\_cost | net\_investment | contract\_rate | risk\_grade | days\_past\_due | accrual\_status | funding |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CC-18-29922 | OB113425 | MFG | VA | 2018-12-27 | 84 | 0 | 82853.96 | 13375.66 | 0.042 | D | 572 | NACC | OB |
| CC-19-30539 | OB114067 | MHE | MD | 2019-04-08 | 96 | 10 | 52290.8 | 6762.83 | 0.0635 | 6 | 0 | ACC | OB |
| CC-19-30962 | OB104626 | FSV | IL | 2019-06-08 | 84 | 0 | 37519.65 | 1041.57 | 0.0463 | D | 94 | NACC | OB |
| CC-19-30972 | OB114551 | TRK | VA | 2019-06-08 | 84 | 0 | 20653.87 | 3710.54 | 0.081 | D | 470 | NACC | OB |
| CC-19-31193 | OB107001 | CON | PA | 2019-07-13 | 84 | 1 | 808990.11 | 11781.96 | 0.0606 | 5 | 0 | ACC | OB |
| CC-19-31321 | OB115003 | CON | PA | 2019-08-01 | 84 | 2 | 105976.9 | 3360.93 | 0.0889 | 2 | 0 | ACC | OB |
| CC-19-31340 | OB104266 | MED | CT | 2019-08-05 | 84 | 2 | 45186.19 | 1251.17 | 0.0455 | 7 | 10 | ACC | OB |
| CC-19-31359 | OB113087 | FSV | PA | 2019-08-08 | 84 | 2 | 40726.32 | 1219.8 | 0.0703 | 6 | 0 | ACC | OB |
| CC-19-31365 | OB115060 | TRK | PA | 2019-08-08 | 84 | 2 | 80833.64 | 2275.88 | 0.0507 | 1 | 0 | ACC | OB |
| CC-19-31416 | OB115106 | MFG | MA | 2019-08-12 | 84 | 2 | 322454.33 | 9362.81 | 0.0604 | 5 | 0 | ACC | OB |
| CC-19-31420 | OB115106 | MFG | MA | 2019-08-12 | 84 | 2 | 505962.75 | 15827.65 | 0.0844 | 5 | 0 | ACC | OB |
| CC-19-31432 | OB115116 | MFG | IN | 2019-08-15 | 84 | 2 | 153627.07 | 4505.9 | 0.0636 | 3 | 0 | ACC | OB |
| CC-19-31492 | OB115181 | FSV | GA | 2019-08-25 | 84 | 2 | 20727.55 | 592.21 | 0.0553 | 4 | 0 | ACC | OB |
| CC-19-31587 | OB115300 | FSV | PA | 2019-09-13 | 84 | 3 | 15000.0 | 722.7 | 0.0944 | 7 | 0 | ACC | OB |
| CC-19-31621 | OB109259 | MED | PA | 2019-09-21 | 84 | 3 | 37361.08 | 1711.4 | 0.0776 | 5 | 18 | ACC | OB |
| CC-19-31673 | OB115407 | FSV | OH | 2019-09-27 | 84 | 3 | 17150.55 | 748.13 | 0.0617 | 7 | 0 | ACC | OB |
| CC-19-31785 | OB110817 | TRK | OH | 2019-10-22 | 84 | 4 | 147196.24 | 8742.32 | 0.0694 | 4 | 0 | ACC | OB |
| CC-19-31815 | OB112769 | CON | VA | 2019-10-27 | 84 | 4 | 27685.69 | 1616.0 | 0.0637 | D | 90 | NACC | OB |
| CC-19-31861 | OB115646 | MHE | NY | 2019-10-31 | 84 | 4 | 117843.93 | 6649.19 | 0.0527 | 4 | 0 | ACC | OB |
| CC-19-31876 | OB115659 | CON | PA | 2019-11-03 | 84 | 5 | 68012.71 | 4997.2 | 0.0669 | 2 | 0 | ACC | OB |
| CC-19-32014 | OB113735 | FSV | OH | 2019-11-22 | 84 | 5 | 69964.85 | 5210.39 | 0.0714 | 3 | 0 | ACC | OB |
| CC-19-32043 | OB115853 | TRK | NC | 2019-11-24 | 84 | 5 | 249148.03 | 17271.74 | 0.0478 | 2 | 0 | ACC | OB |
| CC-19-32185 | OB115988 | MFG | OH | 2019-12-13 | 84 | 6 | 171497.77 | 15620.25 | 0.0789 | 3 | 0 | ACC | OB |
| CC-19-32218 | OB112543 | MED | GA | 2019-12-20 | 72 | 0 | 72088.35 | 3596.37 | 0.065 | D | 370 | NACC | OB |
| CC-19-32228 | OB108299 | MFG | IL | 2019-12-22 | 84 | 6 | 190031.48 | 16982.18 | 0.0724 | 6 | 29 | ACC | OB |
| CC-19-32251 | OB116065 | MHE | MD | 2019-12-25 | 84 | 6 | 73774.75 | 6509.8 | 0.0681 | D | 341 | NACC | OB |
| CC-20-32299 | OB112205 | CON | NY | 2020-01-05 | 84 | 7 | 160464.87 | 17074.06 | 0.0805 | 2 | 0 | ACC | OB |
| CC-20-32331 | OB116176 | MED | MD | 2020-01-08 | 84 | 7 | 207395.2 | 22672.33 | 0.09 | 2 | 0 | ACC | OB |
| CC-20-32381 | OB116194 | MFG | MA | 2020-01-11 | 84 | 7 | 115840.75 | 12069.38 | 0.0732 | 3 | 0 | ACC | OB |
| CC-20-32416 | OB116218 | TRK | DE | 2020-01-16 | 84 | 7 | 69633.08 | 6947.44 | 0.0584 | 3 | 0 | ACC | OB |
| CC-20-32437 | OB116248 | FSV | MD | 2020-01-17 | 84 | 7 | 84879.57 | 8496.2 | 0.0595 | 2 | 0 | ACC | OB |
| CC-20-32487 | OB116303 | CON | NJ | 2020-01-27 | 84 | 7 | 370489.31 | 39286.0 | 0.0793 | 3 | 0 | ACC | OB |
| CC-20-32552 | OB111134 | MED | DE | 2020-02-07 | 84 | 8 | 40918.71 | 4659.96 | 0.0588 | 7 | 0 | ACC | OB |
| CC-20-32625 | OB116458 | MFG | PA | 2020-02-16 | 72 | 0 | 80539.71 | 2704.11 | 0.0675 | D | 287 | NACC | OB |
| CC-20-32691 | OB116528 | TRK | PA | 2020-02-26 | 84 | 8 | 352528.65 | 41160.15 | 0.0674 | D | 119 | NACC | OB |
| CC-20-32727 | OB106964 | CON | CT | 2020-03-01 | 60 | 0 | 245549.96 | 32460.6 | 0.0583 | D | 700 | NACC | OB |
| CC-20-32816 | OB116721 | CON | MA | 2020-03-17 | 84 | 9 | 149351.99 | 19707.83 | 0.07 | 6 | 0 | ACC | OB |
| CC-20-32828 | OB116747 | TRK | VA | 2020-03-19 | 84 | 9 | 111494.47 | 14373.06 | 0.0618 | 3 | 0 | ACC | OB |
| CC-20-32907 | OB116812 | TRK | PA | 2020-04-02 | 84 | 10 | 166909.02 | 23725.66 | 0.06 | D | 782 | NACC | OB |
| CC-20-32977 | OB116876 | MFG | GA | 2020-04-11 | 84 | 10 | 108234.76 | 15529.22 | 0.0633 | 3 | 0 | ACC | OB |
| CC-20-33007 | OB103238 | MED | TX | 2020-04-18 | 84 | 10 | 279151.27 | 40913.08 | 0.0709 | 2 | 0 | ACC | OB |
| CC-20-33019 | OB108992 | MED | VA | 2020-04-19 | 84 | 10 | 31491.8 | 4540.0 | 0.065 | 7 | 0 | ACC | OB |
| CC-20-33044 | OB115758 | TRK | FL | 2020-04-23 | 84 | 10 | 155461.6 | 22880.05 | 0.0724 | 6 | 0 | ACC | OB |
| CC-20-33054 | OB116984 | MED | GA | 2020-04-24 | 84 | 10 | 95624.08 | 12909.09 | 0.042 | 7 | 0 | ACC | OB |
| CC-20-33064 | OB116992 | MED | GA | 2020-04-25 | 84 | 10 | 20265.02 | 3034.06 | 0.0786 | 2 | 0 | ACC | OB |
| CC-20-33132 | OB117070 | MED | NJ | 2020-05-03 | 84 | 11 | 37530.33 | 5709.41 | 0.0511 | 6 | 0 | ACC | OB |
| CC-20-33137 | OB117086 | MED | VA | 2020-05-04 | 84 | 11 | 93884.18 | 14578.41 | 0.0584 | 6 | 43 | ACC | OB |
| CC-20-33256 | OB102195 | MHE | PA | 2020-05-23 | 84 | 11 | 98412.26 | 15551.71 | 0.0647 | 5 | 0 | ACC | OB |
| CC-20-33277 | OB110032 | CON | OH | 2020-05-26 | 84 | 11 | 490915.72 | 78093.78 | 0.0671 | 2 | 0 | ACC | OB |
| CC-20-33281 | OB117223 | FSV | IL | 2020-05-28 | 84 | 11 | 27154.61 | 4267.41 | 0.0627 | 7 | 0 | ACC | OB |
| CC-20-33301 | OB117255 | CON | MD | 2020-06-01 | 84 | 12 | 64852.34 | 11376.42 | 0.0721 | 7 | 0 | ACC | OB |
| CC-20-33319 | OB109980 | MED | TX | 2020-06-06 | 84 | 12 | 254712.66 | 45237.71 | 0.0767 | 1 | 0 | ACC | OB |
| CC-20-33413 | OB117358 | CON | PA | 2020-06-18 | 84 | 12 | 212932.73 | 37443.48 | 0.073 | 1 | 0 | ACC | OB |
| CC-20-33422 | OB117370 | MFG | IL | 2020-06-19 | 60 | 0 | 98559.61 | 14718.69 | 0.0538 | D | 711 | NACC | OB |
| CC-20-33494 | OB117440 | TRK | OH | 2020-07-02 | 72 | 1 | 246235.89 | 4179.44 | 0.0705 | 4 | 0 | ACC | OB |
| CC-20-33526 | OB114837 | MHE | PA | 2020-07-06 | 84 | 13 | 172490.18 | 31716.52 | 0.0609 | 6 | 0 | ACC | OB |
| CC-20-33552 | OB111372 | MHE | FL | 2020-07-10 | 72 | 1 | 34501.49 | 561.73 | 0.0554 | 5 | 0 | ACC | OB |
| CC-20-33556 | OB117492 | TRK | NC | 2020-07-10 | 72 | 1 | 100475.64 | 1689.6 | 0.0671 | D | 732 | NACC | OB |
| CC-20-33569 | OB117502 | CON | MA | 2020-07-11 | 84 | 13 | 689907.05 | 120448.48 | 0.042 | 4 | 0 | ACC | OB |

… (4,943 more rows in the original file)

## rating\_history\_2026Q2.csv

[Open the file](inputs/rating_history_2026Q2.csv) · CSV table, 360 KB

| obligor\_id | relationship\_since | primary\_class | state | 2021Q1 | 2021Q2 | 2021Q3 | 2021Q4 | 2022Q1 | 2022Q2 | 2022Q3 | 2022Q4 | 2023Q1 | 2023Q2 | 2023Q3 | 2023Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OB100359 | 2014-01-03 | TRK | PA | 2 | 2 |   |   |   |   |   |   |   |   |   |   |
| OB100396 | 2014-01-06 | TRK | MD | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| OB100404 | 2014-01-06 | MHE | NJ | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | D | D | D |
| OB100478 | 2014-01-15 | TRK | MD | 5 | 4 | 4 | 4 |   |   |   |   |   |   |   |   |
| OB100491 | 2014-01-16 | MED | NJ | 3 | 3 | 3 | 3 | 3 | 3 | 3 |   |   |   |   |   |
| OB100499 | 2014-01-17 | CON | FL | 4 | 4 | 4 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 5 | 5 |
| OB100505 | 2014-01-18 | TRK | MA | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| OB100526 | 2014-01-19 | MFG | NY | 3 | 3 | 4 | 5 | 5 | 5 |   |   |   |   |   |   |
| OB100531 | 2014-01-20 | CON | TX | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |   |   |   |
| OB100554 | 2014-01-24 | CON | IN | 6 | 6 |   |   |   |   |   |   |   |   |   |   |
| OB100564 | 2014-01-27 | MED | IN | 6 |   |   |   |   |   |   |   |   |   |   |   |
| OB100595 | 2014-01-31 | TRK | PA | 3 | 3 | 4 | 4 |   |   |   |   |   |   |   |   |
| OB100616 | 2014-02-03 | MED | IL | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 4 | 4 | 4 | 4 |
| OB100634 | 2014-02-07 | TRK | PA | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 7 | 7 | 7 |
| OB100656 | 2014-02-11 | MHE | NJ | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 3 | 3 | 3 |
| OB100674 | 2014-02-11 | TRK | PA | 3 | 3 | 3 |   |   |   |   |   |   |   |   |   |
| OB100679 | 2014-02-12 | FSV | MD | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| OB100744 | 2014-02-24 | TRK | MD | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| OB100763 | 2014-02-28 | TRK | OH | 4 | 4 | 5 | 5 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| OB100802 | 2014-03-05 | CON | PA | 2 | 2 | 2 | 3 | 3 |   |   |   |   |   |   |   |
| OB100851 | 2014-03-09 | MHE | MA | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 6 | 6 | 6 |
| OB100883 | 2014-03-12 | MED | NC | 4 | 5 | 5 |   |   |   |   |   |   |   |   |   |
| OB100896 | 2014-03-13 | TRK | PA | 7 | 7 | 7 | 7 |   |   |   |   |   |   |   |   |
| OB100897 | 2014-03-14 | FSV | MD | D | D |   |   |   |   |   |   |   |   |   |   |
| OB100952 | 2014-03-18 | MED | NY | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| OB100972 | 2014-03-20 | CON | OH | 7 | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 6 |   |   |
| OB101002 | 2014-03-23 | MED | NY | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| OB101034 | 2014-03-25 | TRK | MA | 4 | 4 | 4 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| OB101055 | 2014-03-27 | CON | NY | 4 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |   |   |   |
| OB101083 | 2014-03-30 | TRK | FL | 2 |   |   |   |   |   |   |   |   |   |   |   |
| OB101087 | 2014-03-31 | MFG | NC | 5 | D | D | D |   |   |   |   |   |   |   |   |
| OB101103 | 2014-04-02 | MHE | NJ | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 |
| OB101121 | 2014-04-04 | TRK | NY | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| OB101124 | 2014-04-05 | TRK | VA | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| OB101127 | 2014-04-05 | MFG | FL | 1 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |
| OB101143 | 2014-04-08 | MFG | NY | 7 | 7 | 7 |   |   |   |   |   |   |   |   |   |
| OB101166 | 2014-04-09 | MFG | NJ | 2 | 2 | 2 | 2 | 4 | 4 | 4 | 4 | 4 |   |   |   |
| OB101213 | 2014-04-16 | TRK | PA | 1 |   |   |   |   |   |   |   |   |   |   |   |
| OB101244 | 2014-04-19 | TRK | NJ | 6 | 6 | 6 |   |   |   |   |   |   |   |   |   |
| OB101252 | 2014-04-20 | MFG | FL | 7 | 7 | 7 | 7 | 7 | 7 | 7 |   |   |   |   |   |
| OB101262 | 2014-04-22 | MFG | PA | 5 |   |   |   |   |   |   |   |   |   |   |   |
| OB101268 | 2014-04-24 | MHE | PA | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |   |   |
| OB101278 | 2014-04-27 | MHE | FL | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 |   |   |   |
| OB101294 | 2014-04-27 | TRK | PA | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| OB101297 | 2014-04-28 | MHE | PA | 1 | 1 | 1 | 1 | 1 | 3 | 2 | 2 | 2 | 2 |   |   |
| OB101304 | 2014-04-30 | MED | PA | 5 | 5 |   |   |   |   |   |   |   |   |   |   |
| OB101317 | 2014-05-01 | FSV | GA | 5 |   |   |   |   |   |   |   |   |   |   |   |
| OB101344 | 2014-05-02 | MHE | IN | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 |
| OB101362 | 2014-05-05 | MHE | CT | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| OB101368 | 2014-05-05 | TRK | PA | 2 | 2 |   |   |   |   |   |   |   |   |   |   |
| OB101376 | 2014-05-07 | MED | NY | 6 | 6 | 6 | 6 |   |   |   |   |   |   |   |   |
| OB101411 | 2014-05-15 | TRK | OH | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |
| OB101419 | 2014-05-20 | MED | PA | 5 | 5 | 5 | 6 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| OB101424 | 2014-05-21 | CON | OH | 6 | 6 | 6 | 6 | 6 | 5 | 5 | 5 | 5 |   |   |   |
| OB101454 | 2014-05-28 | MED | NY | 6 | 6 | 6 | 6 | 6 | D | D | D |   |   |   |   |
| OB101475 | 2014-05-30 | TRK | GA | 7 | 7 | 7 | 7 |   |   |   |   |   |   |   |   |
| OB101476 | 2014-05-31 | MHE | NY | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| OB101478 | 2014-06-02 | TRK | OH | D | D | D | D | D | D | D | D | D | D |   |   |
| OB101495 | 2014-06-05 | TRK | NJ | 7 | 7 | 7 | 7 |   |   |   |   |   |   |   |   |

… (6,083 more rows and more columns in the original file)
