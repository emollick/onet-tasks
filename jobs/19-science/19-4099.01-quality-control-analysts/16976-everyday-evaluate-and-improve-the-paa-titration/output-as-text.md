# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QC-M-014\_review\_memo.docx

[Open the file](output/QC-M-014_review_memo.docx) · Word document, 138 KB

To: Russell Maldonado, Regina Lockhart From: Kavita George August 2026

**The repeats come from the burette, not from Dana.** Oxy-5 uses under 4 mL of thiosulfate, and we read it on a 50 mL burette. That alone makes about one good pair in seven miss the 3% limit. A 10 mL burette fixes it.

**The PAA we report runs low, by about 0.07 points on Oxy-5 and 0.19 on Oxy-15.** Warm flasks lose PAA before the KI goes in. Skipping the blank hides part of that. No batch from February to July changes from pass to fail.

**Most of the avoidable lab time is daily standardization, not repeats:** 94 hours in six months, against 11 hours of repeats.

I recommend keeping the 0.25 g sample and the 0.1 N titrants, and changing how we read, chill, time and standardize. It costs **\$203.40** once. It should give back about **155 hours and \$2,500 of reagent a year**, and the first batch can start about 45 minutes earlier.

**Decisions needed.** Russell: sign for the \$203.40 order. Regina: agree to the settings in Table 1 and the pass limits in Table 3, so validation can start.

#### What is causing the repeats

From February through July, 16 of 108 Oxy-5 batches (15%) missed on the first pair. None of the 63 Oxy-15 batches did. Every miss was on PAA, never on H₂O₂.

**It is not one analyst.** Dana missed 6 of 33, Jason 5 of 43 and O. Fowler 5 of 32. Gaps that size are what chance gives (p = 0.56). The fairer test is how far apart each person's duplicates land, and there the three are the same (Figure 1). Jason, working ice cold on the bench with the current burette, scattered just as much.

**It is the reading.** On the 50 mL burette a result scatters by 0.05 to 0.06 mL, whatever the volume. Oxy-15 uses 10 mL, so that is 0.6%. Oxy-5 uses 3.7 mL, so it is 1.5%. Scatter of that size predicts a 15% miss rate on Oxy-5, which is what we see. On the 10 mL burette Jason's scatter fell to 0.4% over 35 flasks. Uneven temperature and timing account for only about 7% of the disagreement.

(picture: Left: PAA scatter by analyst and setup. Right: PAA lost against minutes at 5, 15 and 25 °C)

*Figure 1 (left): Oxy-5 scatter is the same for everyone until the burette changes. Figure 2 (right): PAA lost in the flask in Jason's July trial, with the fitted loss rate.*

#### Is the PAA number right?

Not quite. Two errors pull in opposite directions:

|                                                    | **Oxy-5** | **Oxy-15** |
|----------------------------------------------------|-----------|------------|
| **PAA lost in a warm flask before KI (reads low)** | -2.1%     | -1.5%      |
| **Blank of 0.03 mL never subtracted (reads high)** | +0.8%     | +0.3%      |
| **Average reported PAA**                           | 5.60%     | 15.17%     |
| **Average with both corrected**                    | 5.68%     | 15.36%     |
| **Batches out of spec once corrected**             | 0 of 107  | 0 of 63    |

Rev 3 says "a handful of ice if available" and sets no temperature or time limit. Our flasks averaged 18 °C, and Oxy-5 waited 9 minutes for KI. At 5 °C Jason saw no loss at 8 minutes. The worst case was A26-089 on June 24, with the ice machine down: flasks at 27 to 29 °C, reading about 0.2 points low. H₂O₂ is barely affected.

**Expect a step up from the February to July numbers:** about +0.05 on Oxy-5 and +0.11 on Oxy-15, with no change in the product. Regina may want that noted on the trend charts. High batches will also have less room: the highest corrected Oxy-5 batch is 5.86 against a limit of 5.90. Jason tested the loss on Oxy-5 only. The Oxy-15 figure assumes the same rate, which our routine log supports, and validation will test it directly.

#### Where the lab time goes

In six months we spent 101 hours on first pairs, **94 hours standardizing** (44 minutes every working day) and 11 hours on repeats. A repeat still hurts: it holds the batch another 54 minutes on average.

Daily standardization buys very little. Ceric holds steady in the bottle, and thiosulfate slides about 0.05% a week. I reran the log using one value per week, plus a new one for each new bottle. The largest difference from the daily value was 0.25%, or 0.014 points of PAA on Oxy-5.

#### What to change

**Table 1. Proposed settings.** The sample (0.25 g), both 0.1 N titrants, 10 mL of KI and duplicate testing stay as they are.

| **Setting**                        | **Rev 3 now**                      | **Oxy-5, new**                                                                                                                                         | **Oxy-15, new**                                                           |
|------------------------------------|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| **Sample**                         | About 0.25 g                       | 0.25 g; accept 0.23 to 0.28 g                                                                                                                          | Same                                                                      |
| **Thiosulfate burette**            | 50 mL, read to 0.05 mL             | **10 mL Class A, read to 0.01 mL**                                                                                                                     | 50 mL, as now. It uses about 10 mL, so the small one would need refilling |
| **Flask temperature**              | Ice "if available"                 | **Ice-water pan and fridge-cold acid. 5 to 8 °C at sample add, never above 10 °C before KI**                                                           | Same                                                                      |
| **Time, sample to KI**             | No limit                           | **Aim for 6 min, 8 min at most**                                                                                                                       | Same                                                                      |
| **Ceric addition (50 mL burette)** | Slowly throughout                  | Fast to 25 mL, then slower, dropwise at the end                                                                                                        | Fast to 11 mL, then the same                                              |
| **Starch**                         | With the KI                        | Near the end, at pale straw                                                                                                                            | Same                                                                      |
| **Blank**                          | None                               | Subtract the mean of 3 blanks, read on the 10 mL burette. Run weekly and with each new KI or acid lot. Over 0.05 mL: remake the KI                     | Same                                                                      |
| **Standardizing**                  | Daily, before the first batch      | **Weekly, in triplicate, on the last afternoon of the week, and for every new bottle.** Within 0.3% of last week's value on the same bottle, or repeat | Same                                                                      |
| **Duplicate limit, PAA**           | 3.0%                               | **2.0%**                                                                                                                                               | **2.0%**                                                                  |
| **Duplicate limit, H₂O₂**          | 2.0%                               | 1.0%                                                                                                                                                   | 1.5%                                                                      |
| **If a pair misses**               | Discard, rerun until a pair agrees | Keep it and run a second pair. If all four agree within 3.0% (high to low), report the mean of four. If not, hold the batch and call QA                | Same                                                                      |

Two notes. If the ice machine is down, fridge-cold acid and gel packs will do, but no flask starts above 10 °C. And the tighter PAA limit must not go in before the burette: on the old one, 35% of Oxy-5 pairs would miss 2.0%.

**Table 2. What each change buys and costs.**

| **Change**                            | **What it buys**                                                                                                                   | **What it costs**                                                                                                      |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| **10 mL burette for Oxy-5**           | First-pair misses drop from 15% to 1 or 2% at most, even at the tighter limit. Saves about 19 hours a year and the 54-minute holds | \$96.40. Jason's becomes the spare                                                                                     |
| **Ice pan, time limit, faster ceric** | Cuts the PAA loss from about 2% to 0.5%, and takes the season out of the number                                                    | \$43.00 for two pans, \$64.00 for a certified thermometer. A few minutes of set-up, roughly offset by the faster ceric |
| **Blank**                             | Removes a 0.8% high error on Oxy-5, 0.3% on Oxy-15                                                                                 | About 13 hours and \$120 of KI a year                                                                                  |
| **Late starch**                       | A sharper endpoint. Jason saw it; we have no number for it                                                                         | Nothing                                                                                                                |
| **Weekly standardizing**              | About 149 hours and \$2,400 of reagent a year. Frees 45 minutes before the first batch                                             | A day's titrant value can be off by up to 0.25%                                                                        |
| **New limits and miss rule**          | Catches real problems sooner. Stops us discarding sound data                                                                       | Nothing                                                                                                                |
| **Total**                             | **About 155 hours and \$2,500 a year**                                                                                             | **\$203.40 before tax, delivery included**                                                                             |

#### What I looked at and would not do

- **1.0 g sample with 0.5 N ceric for both products (Jason's setup C).** It works: scatter was 0.35% on Oxy-5 and 0.13% on Oxy-15. But it costs about \$2,500 a year more in reagent than my recommendation, for precision we don't need. Oxy-15 would use about 44 mL of a 50 mL burette at the top of spec, with little room to spare. It is my fallback if the 10 mL burette fails validation.

- **Widening the 3% limit.** The repeats would stop, but the number would be no better. A single Oxy-5 result can already be off by about 0.16 points in a window 0.6 wide.

- **Retraining Dana.** Her duplicates agree as well as Jason's.

- **Standardizing monthly, or using the supplier's certificate.** Thiosulfate drifts up to 0.5% over a bottle's life. Going from weekly to monthly would save only about 25 more hours a year.

- **One determination instead of two.** It would save about 18 minutes a batch, but the duplicate is our only check on a bad weighing or endpoint.

#### Proving it before we switch

About 28 bench hours over three weeks. Rev 3 results keep releasing product until Regina signs off.

**Table 3. Validation tests.**

| **Test**            | **What we run**                                                                                     | **Pass if**                                                                                                                                                                                |
|---------------------|-----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Burettes**        | Weigh water from both 10 mL burettes at 2, 4, 6 and 10 mL, 3 times each                             | Every delivery within ±0.02 mL                                                                                                                                                             |
| **Blanks**          | 3 a day for 3 days, two analysts                                                                    | Mean 0.05 mL or less, SD 0.015 mL or less                                                                                                                                                  |
| **Iodine recovery** | Weighed 0.1000 N iodate in a cold flask, about 4 g (10 mL burette) and 10 g (50 mL burette), 5 each | Mean 99.0 to 101.0% at each level                                                                                                                                                          |
| **Precision**       | One lot of each product, all 3 analysts, 6 determinations each, over 2 days                         | PAA scatter within analyst: Oxy-5 0.65% or less, Oxy-15 0.70% or less. Analyst means within 1.0% of each other                                                                             |
| **Cold window**     | Both products at 10 °C, KI at 3 and 10 min, 4 flasks each                                           | 10 min mean no more than 1.5% below the 3 min mean                                                                                                                                         |
| **Old vs. new**     | Both versions on the same sample: 10 Oxy-5 and 6 Oxy-15 batches                                     | Average new minus old lands within 0.06 (Oxy-5) and 0.12 (Oxy-15) of what the loss and blank corrections predict from the logged °C and minutes. At least 15 of 16 new pairs within limits |
| **Weekly titrants** | Keep standardizing daily; compare with the week's first value                                       | Every day within 0.3%                                                                                                                                                                      |

Glassware ships in 3 to 5 working days, so if you both agree by August 21 we could be ready for sign-off in late September. One thing need not wait: Rev 3 already allows ice, so I would ice every flask starting now. Readings would rise right away, by up to about 0.06 on Oxy-5 and 0.12 on Oxy-15, so log the start date.

**Two more points for the redline.** Section 9.2 lets us retest until a pair agrees and report only that pair. On A26-108 that moved the result from 5.61 to 5.42. The new miss rule closes that. Section 6.4 does not say how to measure the 0.3% triplicate limit: 10 of 254 sets fail it measured high to low, and none fail measured from the mean. I would define it as from the mean.

The hours and dollars assume the second half of the year looks like the first, at Tri-County's quoted prices (Q26-3318, good through October 31). The loss and blank corrections rest on one week of Jason's bench work. All the calculations are in QC-M-014_review_workbook.xlsx.

## QC-M-014\_review\_workbook.xlsx

[Open the file](output/QC-M-014_review_workbook.xlsx) · Excel workbook, 175 KB

**Sheet: Summary**

| QC-M-014 PAA / H2O2 titration review: numbers behind the write-up |   |   |   |
|---|---|---|---|
| Data: routine logs Feb 2 to Jul 31, 2026; J. Stewart bench trials July 14 to 17; Tri-County quote Q26-3318. Every figure below links to its sheet. |   |   |   |
| Question | Figure | Value | Sheet |
| Cause of repeats | Oxy-5 first pairs that missed a limit | 0.1481 | Repeats |
|   | Oxy-15 first pairs that missed a limit | 0 | Repeats |
|   | Expected miss rate on Oxy-5 from burette scatter alone (bench setup A) | 0.1339 | Repeats |
|   | Dana's Oxy-5 miss rate | 0.1818 | Repeats |
|   | Other two analysts' Oxy-5 miss rate | 0.1333 | Repeats |
|   | Scatter on Oxy-5 PAA now (log), RSD % | 1.4588 | Repeats |
|   | Scatter with the 10 mL burette (35 flasks), RSD % | 0.441 | Bench T1 setups |
| Is PAA right? | Oxy-5: corrected minus reported, points | 0.0741 | Bias |
|   | Oxy-15: corrected minus reported, points | 0.1899 | Bias |
|   | Oxy-5: lost in warm flask, % of result | -0.021 | Bias |
|   | Oxy-5: blank not subtracted, % of result | 0.0081 | Bias |
|   | Batches outside spec after correction, both products | 0 | Bias |
| Where time goes | Standardizing, hours Feb to Jul | 94.1667 | Time and cost |
|   | First pairs, hours Feb to Jul | 101.083 | Time and cost |
|   | Repeats, hours Feb to Jul | 10.7667 | Time and cost |
|   | Average extra wait per repeated batch, min | 54 | Repeats |
| What it buys | Hours saved per year | 154.929 | Time and cost |
|   | Reagent saved per year | 2482.95 | Time and cost |
|   | To buy now | 203.4 | Time and cost |
|   | Extra reagent per year if setup C were used instead | 2476.76 | Time and cost |
|   | Validation bench hours | 27.8481 | Validation |
| Assumptions |   |   |   |
| •  Six months of log × 2 = one year. Reagent prices are the quoted list prices; what we pay today may differ. |   |   |   |
| •  The Trial 2 loss rate (Oxy-5) is applied to Oxy-15. The routine log backs this up; validation test 5 checks it directly. |   |   |   |
| •  The five July 17 blanks (0.03 mL) are taken to stand for February to July. |   |   |   |
| •  Loss is figured from the temperature at sample add. The flask warms during the titration, so the real loss may be a little larger. |   |   |   |
| •  Corrected values are for judging the method. They are not meant to replace any released result. |   |   |   |
| •  Setup A, B, C are the names used in Jason's bench file. |   |   |   |

**Sheet: Log calc**

| Routine log, Feb 2 to Jul 31, 2026, recalculated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = values from form QC-F-014A (same row order; "Log row" is the row in the original file). Black = calculated here. All 188 results match the log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log row | Date | Batch | Product | Run | Analyst | Start | Finish | N Ce(IV) | N S2O3 | A: g | A: Ce mL | A: S2O3 mL | A: °C | A: min to KI | B: g |
| 5 | 2026-02-02 | A26-001 | Oxy-5 | 1 | OF | 08:41 | 09:17 | 0.1003 | 0.1002 | 0.262 | 34.25 | 3.95 | 11 | 5 | 0.2531 |
| 6 | 2026-02-02 | A26-002 | Oxy-5 | 1 | JS | 11:11 | 11:48 | 0.1003 | 0.1002 | 0.2389 | 31.25 | 3.5 | 12 | 10 | 0.2441 |
| 7 | 2026-02-03 | A26-003 | Oxy-5 | 1 | JS | 08:51 | 09:29 | 0.1003 | 0.1002 | 0.2689 | 35.1 | 4.1 | 18 | 10 | 0.2587 |
| 8 | 2026-02-04 | A26-004 | Oxy-5 | 1 | JS | 08:59 | 09:42 | 0.1002 | 0.1002 | 0.2517 | 32.5 | 3.7 | 16 | 7 | 0.2924 |
| 9 | 2026-02-05 | A26-005 | Oxy-5 | 1 | OF | 08:32 | 09:10 | 0.1003 | 0.1001 | 0.2673 | 35.6 | 4 | 13 | 9 | 0.251 |
| 10 | 2026-02-05 | A26-006 | Oxy-5 | 1 | JS | 11:39 | 12:17 | 0.1003 | 0.1001 | 0.2453 | 32.05 | 3.65 | 16 | 7 | 0.2624 |
| 11 | 2026-02-05 | A26-006 | Oxy-5 | 2 | JS | 12:33 | 13:10 | 0.1003 | 0.1001 | 0.2586 | 33.85 | 3.9 | 15 | 9 | 0.2398 |
| 12 | 2026-02-06 | A26-007 | Oxy-5 | 1 | JS | 08:26 | 09:07 | 0.1004 | 0.1001 | 0.2635 | 34.05 | 3.95 | 16 | 10 | 0.2521 |
| 13 | 2026-02-06 | A26-008 | Oxy-5 | 1 | DM | 12:07 | 12:48 | 0.1004 | 0.1001 | 0.2535 | 33.35 | 3.85 | 10 | 9 | 0.2612 |
| 14 | 2026-02-09 | A26-009 | Oxy-5 | 1 | JS | 08:46 | 09:24 | 0.1003 | 0.1001 | 0.2677 | 34.9 | 4 | 13 | 12 | 0.2345 |
| 15 | 2026-02-09 | A26-010 | Oxy-5 | 1 | OF | 11:19 | 11:55 | 0.1003 | 0.1001 | 0.249 | 33.1 | 3.55 |   | 8 | 0.2629 |
| 16 | 2026-02-10 | A26-011 | Oxy-5 | 1 | OF | 08:47 | 09:24 | 0.1003 | 0.1 | 0.2438 | 31.95 | 3.55 | 18 | 10 | 0.2798 |
| 17 | 2026-02-11 | A26-012 | Oxy-5 | 1 | OF | 09:05 | 09:42 | 0.1003 | 0.1 | 0.254 | 32.9 | 3.8 | 17 | 9 | 0.2455 |
| 18 | 2026-02-12 | B26-001 | Oxy-15 | 1 | JS | 08:59 | 09:31 | 0.1003 | 0.0999 | 0.2624 | 15.65 | 10.65 | 15 | 5 | 0.2424 |
| 19 | 2026-02-12 | A26-013 | Oxy-5 | 1 | JS | 11:36 | 12:15 | 0.1003 | 0.0999 | 0.2562 | 33.75 | 3.75 | 15 | 9 | 0.2487 |
| 20 | 2026-02-13 | B26-002 | Oxy-15 | 1 | JS | 08:25 | 08:54 | 0.1004 | 0.0998 | 0.2445 | 14.75 | 9.65 | 19 | 5 | 0.2676 |
| 21 | 2026-02-13 | A26-014 | Oxy-5 | 1 | OF | 11:11 | 11:53 | 0.1004 | 0.0998 | 0.2451 | 31.8 | 3.7 | 16 | 7 | 0.2509 |
| 22 | 2026-02-16 | B26-003 | Oxy-15 | 1 | JS | 08:54 | 09:22 | 0.1003 | 0.0999 | 0.2438 | 14.65 | 9.9 | 17 | 5 | 0.265 |
| 23 | 2026-02-16 | B26-004 | Oxy-15 | 1 | JS | 11:00 | 11:34 | 0.1003 | 0.0999 | 0.2476 | 15.05 | 9.95 | 16 | 8 | 0.2658 |
| 24 | 2026-02-17 | A26-015 | Oxy-5 | 1 | JS | 08:30 | 09:11 | 0.1004 | 0.1 | 0.2427 | 32.5 | 3.5 | 16 | 9 | 0.2424 |
| 25 | 2026-02-18 | B26-005 | Oxy-15 | 1 | OF | 08:34 | 09:08 | 0.1004 | 0.1001 | 0.2537 | 15.25 | 10.1 | 20 | 6 | 0.2527 |
| 26 | 2026-02-19 | A26-016 | Oxy-5 | 1 | OF | 08:26 | 09:02 | 0.1003 | 0.1001 | 0.2516 | 32.85 | 3.85 | 16 | 8 | 0.2569 |
| 27 | 2026-02-19 | A26-016 | Oxy-5 | 2 | OF | 09:16 | 09:52 | 0.1003 | 0.1001 | 0.2689 | 35.1 | 4 | 13 | 12 | 0.239 |
| 28 | 2026-02-20 | A26-017 | Oxy-5 | 1 | JS | 08:24 | 09:00 | 0.1002 | 0.0999 | 0.2562 | 33.35 | 3.75 | 16 | 8 | 0.2378 |
| 29 | 2026-02-23 | B26-006 | Oxy-15 | 1 | JS | 08:51 | 09:21 | 0.1003 | 0.1 | 0.2544 | 15.55 | 10 | 14 | 7 | 0.2592 |
| 30 | 2026-02-24 | A26-018 | Oxy-5 | 1 | DM | 09:03 | 09:35 | 0.1003 | 0.1001 | 0.2525 | 33.55 | 3.7 | 14 | 11 | 0.2538 |
| 31 | 2026-02-24 | A26-018 | Oxy-5 | 2 | DM | 09:43 | 10:20 | 0.1003 | 0.1001 | 0.2462 | 32.75 | 3.6 | 14 | 11 | 0.2515 |
| 32 | 2026-02-25 | B26-007 | Oxy-15 | 1 | OF | 09:02 | 09:33 | 0.1003 | 0.1001 | 0.2414 | 14.55 | 9.7 | 17 | 6 | 0.2442 |
| 33 | 2026-02-26 | A26-019 | Oxy-5 | 1 | JS | 08:22 | 08:59 | 0.1003 | 0.0999 | 0.2685 | 35.8 | 4 | 17 | 8 | 0.2512 |
| 34 | 2026-02-26 | A26-020 | Oxy-5 | 1 | OF | 11:03 | 11:43 | 0.1003 | 0.0999 | 0.2557 | 33.4 | 3.7 | 19 | 11 | 0.2364 |
| 35 | 2026-02-27 | A26-021 | Oxy-5 | 1 | DM | 08:36 | 09:13 | 0.1005 | 0.0999 | 0.2613 | 35 | 3.85 | 16 | 8 | 0.2487 |
| 36 | 2026-03-02 | A26-022 | Oxy-5 | 1 | JS | 08:29 | 09:08 | 0.1003 | 0.0998 | 0.2421 | 31.55 | 3.65 | 16 | 10 | 0.2323 |
| 37 | 2026-03-02 | B26-008 | Oxy-15 | 1 | OF | 12:06 | 12:38 | 0.1003 | 0.0998 | 0.2454 | 14.85 | 9.85 | 17 | 7 | 0.2466 |
| 38 | 2026-03-03 | A26-023 | Oxy-5 | 1 | OF | 08:35 | 09:15 | 0.1003 | 0.0999 | 0.2481 | 32.65 | 3.5 | 18 | 11 | 0.2487 |
| 39 | 2026-03-03 | A26-023 | Oxy-5 | 2 | OF | 09:25 | 10:05 | 0.1003 | 0.0999 | 0.2632 | 34.7 | 3.85 | 17 | 8 | 0.2368 |
| 40 | 2026-03-04 | B26-009 | Oxy-15 | 1 | DM | 09:09 | 09:45 | 0.1004 | 0.1 | 0.2428 | 15.05 | 9.95 | 15 | 5 | 0.2254 |
| 41 | 2026-03-04 | A26-024 | Oxy-5 | 1 | DM | 12:14 | 12:55 | 0.1004 | 0.1 | 0.2332 | 30.55 | 3.5 | 19 | 9 | 0.2513 |
| 42 | 2026-03-05 | A26-025 | Oxy-5 | 1 | JS | 08:21 | 09:02 | 0.1003 | 0.0999 | 0.2702 | 35 | 4 | 17 | 10 | 0.2596 |
| 43 | 2026-03-05 | B26-010 | Oxy-15 | 1 | JS | 10:18 | 10:44 | 0.1003 | 0.0999 | 0.2656 | 16.1 | 10.65 | 13 | 10 | 0.2349 |
| 44 | 2026-03-06 | B26-011 | Oxy-15 | 1 | JS | 08:57 | 09:23 | 0.1003 | 0.0999 | 0.2593 | 15.4 | 10.35 | 19 | 6 | 0.2642 |
| 45 | 2026-03-09 | B26-012 | Oxy-15 | 1 | JS | 08:22 | 08:49 | 0.1003 | 0.0999 | 0.2371 | 14.35 | 9.55 | 19 | 4 | 0.2606 |
| 46 | 2026-03-10 | A26-026 | Oxy-5 | 1 | OF | 08:41 | 09:18 | 0.1003 | 0.0998 | 0.2472 | 32.85 | 3.6 | 18 | 10 | 0.2468 |
| 47 | 2026-03-11 | A26-027 | Oxy-5 | 1 | JS | 09:09 | 09:48 | 0.1003 | 0.0999 | 0.2492 | 32.7 | 3.65 | 19 | 12 | 0.2544 |
| 48 | 2026-03-11 | A26-028 | Oxy-5 | 1 | JS | 12:45 | 13:25 | 0.1003 | 0.0999 | 0.2505 | 33.4 | 3.65 | 17 | 9 | 0.239 |
| 49 | 2026-03-12 | A26-029 | Oxy-5 | 1 | JS | 08:56 | 09:32 | 0.1003 | 0.0998 | 0.2437 | 31.35 | 3.65 | 16 | 9 | 0.2498 |
| 50 | 2026-03-13 | B26-013 | Oxy-15 | 1 | OF | 08:36 | 09:05 | 0.1003 | 0.0997 | 0.2332 | 14 | 9.4 | 15 | 4 | 0.2725 |
| 51 | 2026-03-13 | B26-014 | Oxy-15 | 1 | DM | 10:41 | 11:16 | 0.1003 | 0.0997 | 0.268 | 16.15 | 10.65 | 14 | 7 | 0.2399 |
| 52 | 2026-03-16 | A26-030 | Oxy-5 | 1 | DM | 08:52 | 09:32 | 0.1003 | 0.1001 | 0.2663 | 34.4 | 3.9 | 12 | 9 | 0.248 |
| 53 | 2026-03-17 | B26-015 | Oxy-15 | 1 | OF | 08:37 | 09:07 | 0.1003 | 0.1 | 0.2492 | 15.1 | 10.05 | 17 | 5 | 0.2428 |
| 54 | 2026-03-18 | B26-016 | Oxy-15 | 1 | DM | 08:51 | 09:18 | 0.1003 | 0.1 | 0.2542 | 15.5 | 10.1 | 16 | 10 | 0.2508 |
| 55 | 2026-03-19 | A26-031 | Oxy-5 | 1 | DM | 08:55 | 09:31 | 0.1004 | 0.1 | 0.255 | 34 | 3.85 | 15 | 9 | 0.2352 |
| 56 | 2026-03-19 | B26-017 | Oxy-15 | 1 | DM | 12:36 | 13:05 | 0.1004 | 0.1 | 0.2499 | 14.85 | 10.05 | 16 | 7 | 0.2415 |
| 57 | 2026-03-20 | A26-032 | Oxy-5 | 1 | DM | 08:52 | 09:33 | 0.1002 | 0.1 | 0.2471 | 33.25 | 3.7 | 19 | 11 | 0.2483 |
| 58 | 2026-03-20 | B26-018 | Oxy-15 | 1 | OF | 11:37 | 12:04 | 0.1002 | 0.1 | 0.2461 | 14.8 | 9.85 | 14 | 7 | 0.2249 |
| 59 | 2026-03-23 | A26-033 | Oxy-5 | 1 | OF | 09:05 | 09:44 | 0.1005 | 0.1 | 0.253 | 33.3 | 3.75 | 21 | 10 | 0.2461 |
| 60 | 2026-03-24 | A26-034 | Oxy-5 | 1 | OF | 08:22 | 08:56 | 0.1004 | 0.1 | 0.2518 | 32.95 | 3.8 | 17 | 11 | 0.2613 |
| 61 | 2026-03-24 | A26-035 | Oxy-5 | 1 | JS | 10:06 | 10:40 | 0.1004 | 0.1 | 0.2504 | 33.45 | 3.75 | 16 | 8 | 0.2312 |

… (131 more rows and more columns in the original file)

**Sheet: Repeats**

| What causes the repeats |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From the routine log (Log calc) and the bench trials. "Misses" = first pair fails a Rev 3 limit (H2O2 2.0%, PAA 3.0%). |   |   |   |   |   |   |   |   |   |
| 1. First pairs by analyst |   |   |   |   |   |   |   |   |   |
| Analyst | Oxy-5 first pairs | Oxy-5 misses | Oxy-5 miss rate | Oxy-5 scatter, RSD % | Oxy-5 scatter, mL S2O3 | Oxy-15 first pairs | Oxy-15 misses | Oxy-15 scatter, RSD % | Oxy-15 scatter, mL S2O3 |
| DM (Dana Myers) | 33 | 6 | 0.1818 | 1.4594 | 0.0542 | 17 | 0 | 0.6256 | 0.063 |
| JS (Jason Stewart) | 43 | 5 | 0.1163 | 1.4855 | 0.0551 | 21 | 0 | 0.5777 | 0.058 |
| OF (O. Fowler) | 32 | 5 | 0.1562 | 1.4214 | 0.0531 | 25 | 0 | 0.6484 | 0.0647 |
| All | 108 | 16 | 0.1481 | 1.4588 | 0.0542 | 63 | 0 | 0.6194 | 0.0621 |
| Dana vs. the other two, Oxy-5: chance of a gap this big from luck alone (Fisher exact, two-sided) |   |   |   |   |   |   |   | 0.5616 | From 6 of 33 vs. 10 of 75 |
| Every H2O2 pair passed. All 17 misses (16 first pairs, 1 second pair) were on PAA, all on Oxy-5. |   |   |   |   |   |   |   |   |   |
| 2. Same scatter in mL, very different in % |   |   |   |   |   |   |   |   |   |
| Setup | Product | S2O3 used, mL | Scatter, mL | Scatter, % of result | Expected miss rate at 3.0% | Actual miss rate in log |   |   |   |
| Routine log (50 mL burette) | Oxy-5 | 3.7181 | 0.0542 | 1.4588 | 0.1459 | 0.1481 |   |   |   |
| Routine log (50 mL burette) | Oxy-15 | 10.027 | 0.0621 | 0.6194 | 0.0006 | 0 |   |   |   |
| Bench A, as now | Oxy-5 | 3.7437 | 0.053 | 1.4153 | 0.1339 |   |   |   |   |
| Bench A, as now | Oxy-15 | 9.8375 | 0.0535 | 0.5434 | 0.0001 |   |   |   |   |
| Bench B, 10 mL burette | Oxy-5 | 3.8075 | 0.0191 | 0.5028 | 0 |   |   |   |   |
| Bench C, 1.0 g | Oxy-5 | 14.8562 | 0.0513 | 0.3456 | 0 |   |   |   |   |
| Bench C, 1.0 g | Oxy-15 | 39.9625 | 0.0512 | 0.1281 | 0 |   |   |   |   |
| The 50 mL burette scatters by about 0.05 to 0.06 mL whatever the volume. On Oxy-5 that is 1.5% of a 3.7 mL reading, so about 1 good pair in 7 has to miss 3.0%. |   |   |   |   |   |   |   |   |   |
| 3. How much of the pair disagreement comes from warm or slow flasks? |   |   |   |   |   |   |   |   |   |
| SD of the A-B gap, Oxy-5, % |   |   |   |   | 2.0284 |   |   |   |   |
| SD of the A-B gap in predicted loss, % |   |   |   |   | 0.5277 |   |   |   |   |
| Share of the variance from temperature and time |   |   |   |   | 0.0677 | The rest is burette reading and endpoint |   |   |   |
| 4. The 16 batches that were repeated |   |   |   |   |   |   |   |   |   |
| Batch | Analyst | First pair PAA % | First pair gap % | Reported PAA % | Change | Runs | Extra wait, min |   |   |
| A26-006 | JS | 5.7688 | 3.6598 | 5.7269 | -0.042 | 2 | 53 |   |   |
| A26-016 | OF | 5.728 | 3.3915 | 5.6984 | -0.0296 | 2 | 50 |   |   |
| A26-018 | DM | 5.4884 | 3.2531 | 5.5828 | 0.0944 | 2 | 45 |   |   |
| A26-023 | OF | 5.5042 | 5.3142 | 5.5445 | 0.0403 | 2 | 50 |   |   |
| A26-042 | JS | 5.613 | 3.3219 | 5.6824 | 0.0695 | 2 | 53 |   |   |
| A26-049 | OF | 5.5724 | 3.5122 | 5.4838 | -0.0885 | 2 | 54 |   |   |
| A26-052 | JS | 5.5757 | 5.1169 | 5.5133 | -0.0624 | 2 | 51 |   |   |
| A26-057 | OF | 5.5805 | 4.3036 | 5.5718 | -0.0086 | 3 | 102 |   |   |
| A26-058 | OF | 5.527 | 3.936 | 5.5277 | 0.0007 | 2 | 48 |   |   |
| A26-059 | DM | 5.6758 | 3.4087 | 5.5674 | -0.1085 | 2 | 49 |   |   |
| A26-067 | DM | 5.616 | 3.6936 | 5.6247 | 0.0087 | 2 | 56 |   |   |
| A26-079 | DM | 5.5105 | 4.22 | 5.5343 | 0.0238 | 2 | 44 |   |   |
| A26-082 | JS | 5.4838 | 4.2133 | 5.4709 | -0.0129 | 2 | 53 |   |   |
| A26-083 | DM | 5.5976 | 3.1256 | 5.696 | 0.0984 | 2 | 51 |   |   |
| A26-104 | JS | 5.5179 | 3.2588 | 5.6333 | 0.1154 | 2 | 50 |   |   |
| A26-108 | DM | 5.6108 | 5.0585 | 5.4231 | -0.1877 | 2 | 55 |   |   |
| Average |   |   |   |   | -0.0056 |   | 54 |   |   |
| The discarded pairs were not bad work. Section 9.2 of Rev 3 throws away sound data and keeps going until a pair happens to agree. |   |   |   |   |   |   |   |   |   |
| 5. The proposed limits, tried on the pairs in the log (old burette, all runs) |   |   |   |   |   |   |   |   |   |
| Limit | Oxy-5 pairs | Oxy-5 over | Largest, % |   | Oxy-15 pairs | Oxy-15 over | Largest, % |   |   |
| PAA 2.0% (both products) | 125 | 44 | 5.3142 |   | 63 | 1 | 2.1404 |   |   |
| H2O2 1.0% Oxy-5, 1.5% Oxy-15 | 125 | 0 | 0.4454 |   | 63 | 1 | 1.8405 |   |   |
| A 2.0% PAA limit on Oxy-5 only works with the 10 mL burette. Do not tighten the limit before the burette is in use. |   |   |   |   |   |   |   |   |   |

**Sheet: Bench T1 setups**

| Bench Trial 1 (burette and sample size) and Trial 3 (blanks) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = J. Stewart bench data as logged. Black = calculated here. RSD = relative standard deviation of single determinations. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary by setup |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Product | n | Mean S2O3, mL | PAA mean, % | PAA SD | PAA RSD, % | Scatter, mL S2O3 | H2O2 mean, % | H2O2 RSD, % | PAA mean, blank corrected | Expected share of good pairs failing 3.0% | Same, at 2.0% | What the setup is |
| A | Oxy-5 | 8 | 3.7437 | 5.7221 | 0.081 | 1.4153 | 0.053 | 22.3165 | 0.163 | 5.6763 | 0.1339 | 0.3177 | 0.25 g, 0.1 N ceric, 50 mL burettes, 10 mL KI |
| B | Oxy-5 | 8 | 3.8075 | 5.724 | 0.0288 | 0.5028 | 0.0191 | 22.306 | 0.1065 | 5.6789 | 0 | 0.0049 | As A, thiosulfate from 10 mL burette |
| C | Oxy-5 | 8 | 14.8562 | 5.6745 | 0.0196 | 0.3456 | 0.0513 | 22.3009 | 0.1391 | 5.6631 | 0 | 0 | 1.0 g, 0.5 N ceric, 50 mL burettes, 25 mL KI |
| A | Oxy-15 | 8 | 9.8375 | 15.2286 | 0.0827 | 0.5434 | 0.0535 | 10.2139 | 0.3113 | 15.1821 | 0.0001 | 0.0093 | 0.25 g, 0.1 N ceric, 50 mL burettes, 10 mL KI |
| C | Oxy-15 | 8 | 39.9625 | 15.2058 | 0.0195 | 0.1281 | 0.0512 | 10.1952 | 0.2924 | 15.1944 | 0 | 0 | 1.0 g, 0.5 N ceric, 50 mL burettes, 25 mL KI |
| Setup B precision pooled with Trial 2 (27 more flasks on the 10 mL burette) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled RSD, setup B, % |   |   |   | 0.441 | 25 degrees of freedom (7 from Trial 1, 18 from Trial 2) |   |   |   |   |   |   |   |   |
| 95% upper limit on that RSD, % |   |   |   | 0.5769 |   |   |   |   |   |   |   |   |   |
| Good pairs failing a 2.0% limit: expected |   |   |   | 0.0013 | Worst case, using the upper limit: |   |   |   | 0.0142 |   |   |   |   |
| A vs. B scatter, chance it is luck (F test) |   |   |   | 0.007 |   |   |   |   |   |   |   |   |   |
| Trial 3 blanks, mL S2O3 (no sample, 10 mL KI) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.03 | 0.02 | 0.04 | 0.03 | 0.03 | Mean | 0.03 | SD | 0.0071 |   |   |   |   |   |
| Note: A and B read 0.05 above C on Oxy-5 as logged. With the blank taken off, the gap drops to about 0.015, inside the scatter. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Batch | Date | Rep | Sample g | N Ce(IV) | N S2O3 | Flask °C / min to KI | Ce mL | S2O3 mL | H2O2 % | PAA % | PAA %, blank corrected |   |
| A | A26-094 | 2026-07-14 | 1 | 0.2564 | 0.0999 | 0.1003 | 5 °C / 5 min | 33.65 | 3.8 | 22.2955 | 5.6509 | 5.6063 |   |
| A | A26-094 | 2026-07-14 | 2 | 0.2421 | 0.0999 | 0.1003 | 8 °C / 6 min | 31.75 | 3.65 | 22.2792 | 5.7484 | 5.7012 |   |
| A | A26-094 | 2026-07-14 | 3 | 0.2509 | 0.0999 | 0.1003 | 7 °C / 6 min | 32.9 | 3.75 | 22.2764 | 5.6988 | 5.6532 |   |
| A | A26-094 | 2026-07-14 | 4 | 0.2432 | 0.0999 | 0.1003 | 7 °C / 6 min | 32 | 3.7 | 22.353 | 5.8008 | 5.7538 |   |
| A | A26-094 | 2026-07-14 | 5 | 0.2601 | 0.0999 | 0.1003 | 6 °C / 6 min | 34.2 | 4 | 22.3375 | 5.8637 | 5.8197 |   |
| A | A26-094 | 2026-07-14 | 6 | 0.247 | 0.0999 | 0.1003 | 7 °C / 5 min | 32.4 | 3.65 | 22.2842 | 5.6344 | 5.5881 |   |
| A | A26-094 | 2026-07-14 | 7 | 0.2498 | 0.0999 | 0.1003 | 7 °C / 5 min | 32.85 | 3.7 | 22.3405 | 5.6476 | 5.6018 |   |
| A | A26-094 | 2026-07-14 | 8 | 0.2461 | 0.0999 | 0.1003 | 8 °C / 6 min | 32.4 | 3.7 | 22.3657 | 5.7325 | 5.686 |   |
| B | A26-094 | 2026-07-14 | 1 | 0.2513 | 0.0999 | 0.1003 | 5 °C / 5 min | 33 | 3.75 | 22.3085 | 5.6897 | 5.6442 |   |
| B | A26-094 | 2026-07-14 | 2 | 0.2629 | 0.0999 | 0.1003 | 5 °C / 6 min | 34.5 | 3.97 | 22.2935 | 5.7577 | 5.7142 |   |
| B | A26-094 | 2026-07-14 | 3 | 0.2422 | 0.0999 | 0.1003 | 8 °C / 6 min | 31.8 | 3.63 | 22.305 | 5.7146 | 5.6673 |   |
| B | A26-094 | 2026-07-14 | 4 | 0.2528 | 0.0999 | 0.1003 | 6 °C / 5 min | 33.15 | 3.81 | 22.277 | 5.7464 | 5.7012 |   |
| B | A26-094 | 2026-07-14 | 5 | 0.2508 | 0.0999 | 0.1003 | 7 °C / 6 min | 32.9 | 3.76 | 22.2853 | 5.7163 | 5.6707 |   |
| B | A26-094 | 2026-07-14 | 6 | 0.2579 | 0.0999 | 0.1003 | 5 °C / 5 min | 33.85 | 3.86 | 22.2975 | 5.7067 | 5.6624 |   |
| B | A26-094 | 2026-07-14 | 7 | 0.2544 | 0.0999 | 0.1003 | 7 °C / 6 min | 33.45 | 3.8 | 22.3372 | 5.6953 | 5.6504 |   |
| B | A26-094 | 2026-07-14 | 8 | 0.2566 | 0.0999 | 0.1003 | 7 °C / 5 min | 33.75 | 3.88 | 22.3443 | 5.7654 | 5.7208 |   |
| C | A26-094 | 2026-07-15 | 1 | 1.0443 | 0.4988 | 0.1002 | 6 °C / 6 min | 27.45 | 15.65 | 22.2983 | 5.7117 | 5.7008 |   |
| C | A26-094 | 2026-07-15 | 2 | 0.9866 | 0.4988 | 0.1002 | 5 °C / 5 min | 25.95 | 14.65 | 22.3126 | 5.6595 | 5.6479 |   |
| C | A26-094 | 2026-07-15 | 3 | 0.9897 | 0.4988 | 0.1002 | 5 °C / 6 min | 26 | 14.7 | 22.2856 | 5.661 | 5.6494 |   |
| C | A26-094 | 2026-07-15 | 4 | 1.0188 | 0.4988 | 0.1002 | 8 °C / 5 min | 26.85 | 15.1 | 22.3568 | 5.6489 | 5.6377 |   |
| C | A26-094 | 2026-07-15 | 5 | 1.0535 | 0.4988 | 0.1002 | 8 °C / 6 min | 27.7 | 15.7 | 22.3049 | 5.6799 | 5.6691 |   |
| C | A26-094 | 2026-07-15 | 6 | 0.9582 | 0.4988 | 0.1002 | 8 °C / 5 min | 25.15 | 14.25 | 22.2657 | 5.6681 | 5.6562 |   |
| C | A26-094 | 2026-07-15 | 7 | 0.9653 | 0.4988 | 0.1002 | 8 °C / 6 min | 25.4 | 14.4 | 22.3216 | 5.6856 | 5.6738 |   |
| C | A26-094 | 2026-07-15 | 8 | 0.966 | 0.4988 | 0.1002 | 6 °C / 5 min | 25.35 | 14.4 | 22.2615 | 5.6815 | 5.6697 |   |
| A | B26-057 | 2026-07-15 | 1 | 0.2471 | 0.0998 | 0.1002 | 6 °C / 5 min | 14.85 | 9.95 | 10.2033 | 15.3472 | 15.3009 |   |
| A | B26-057 | 2026-07-15 | 2 | 0.2505 | 0.0998 | 0.1002 | 7 °C / 6 min | 15.05 | 10.05 | 10.2004 | 15.291 | 15.2454 |   |
| A | B26-057 | 2026-07-15 | 3 | 0.2496 | 0.0998 | 0.1002 | 6 °C / 6 min | 15 | 10 | 10.2032 | 15.2698 | 15.224 |   |
| A | B26-057 | 2026-07-15 | 4 | 0.2501 | 0.0998 | 0.1002 | 7 °C / 5 min | 15.1 | 9.95 | 10.2507 | 15.1631 | 15.1174 |   |
| A | B26-057 | 2026-07-15 | 5 | 0.2442 | 0.0998 | 0.1002 | 6 °C / 5 min | 14.75 | 9.75 | 10.255 | 15.2173 | 15.1705 |   |
| A | B26-057 | 2026-07-15 | 6 | 0.2416 | 0.0998 | 0.1002 | 5 °C / 5 min | 14.5 | 9.65 | 10.1897 | 15.2233 | 15.176 |   |
| A | B26-057 | 2026-07-15 | 7 | 0.2363 | 0.0998 | 0.1002 | 7 °C / 5 min | 14.15 | 9.45 | 10.1667 | 15.2422 | 15.1938 |   |
| A | B26-057 | 2026-07-15 | 8 | 0.2503 | 0.0998 | 0.1002 | 8 °C / 6 min | 15.1 | 9.9 | 10.2425 | 15.0748 | 15.0292 |   |
| C | B26-057 | 2026-07-15 | 1 | 1.0319 | 0.4988 | 0.1002 | 8 °C / 6 min | 12.35 | 41.1 | 10.1527 | 15.1804 | 15.1693 |   |
| C | B26-057 | 2026-07-15 | 2 | 1.0157 | 0.4988 | 0.1002 | 7 °C / 5 min | 12.2 | 40.6 | 10.1894 | 15.2349 | 15.2236 |   |
| C | B26-057 | 2026-07-15 | 3 | 1.0071 | 0.4988 | 0.1002 | 8 °C / 5 min | 12.05 | 40.15 | 10.1501 | 15.1947 | 15.1833 |   |
| C | B26-057 | 2026-07-15 | 4 | 0.9869 | 0.4988 | 0.1002 | 8 °C / 6 min | 11.9 | 39.4 | 10.2289 | 15.216 | 15.2044 |   |
| C | B26-057 | 2026-07-15 | 5 | 1.0399 | 0.4988 | 0.1002 | 8 °C / 5 min | 12.5 | 41.5 | 10.197 | 15.2102 | 15.1992 |   |
| C | B26-057 | 2026-07-15 | 6 | 1.0057 | 0.4988 | 0.1002 | 8 °C / 5 min | 12.1 | 40.1 | 10.2064 | 15.1969 | 15.1855 |   |
| C | B26-057 | 2026-07-15 | 7 | 0.9173 | 0.4988 | 0.1002 | 7 °C / 5 min | 11.05 | 36.55 | 10.2189 | 15.1864 | 15.1739 |   |
| C | B26-057 | 2026-07-15 | 8 | 1.0087 | 0.4988 | 0.1002 | 7 °C / 6 min | 12.15 | 40.3 | 10.2181 | 15.2272 | 15.2159 |   |

**Sheet: Bench T2 temp-time**

| Bench Trial 2: PAA lost in the flask before KI goes in (Oxy-5) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAA here is blank corrected. H2O2 rises as PAA falls, which fits PAA turning back into H2O2 and acetic acid in the diluted acid. |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean result by target temperature and minutes to KI |   |   |   |   |   |   |   |   |   |   |   |   |
| Target °C | Min to KI | PAA mean, % | PAA SD | PAA vs. 5 °C / 3 min, % | H2O2 mean, % | PAA RSD, % |   |   |   |   |   |   |
| 5 | 3 | 5.6787 | 0.008 | 0 | 22.2967 | 0.1413 |   |   |   |   |   |   |
| 5 | 8 | 5.6807 | 0.0236 | 0.035 | 22.2995 | 0.4151 |   |   |   |   |   |   |
| 5 | 15 | 5.6159 | 0.0397 | -1.1056 | 22.3151 | 0.7077 |   |   |   |   |   |   |
| 15 | 3 | 5.6536 | 0.0204 | -0.4414 | 22.2856 | 0.3603 |   |   |   |   |   |   |
| 15 | 8 | 5.6056 | 0.0048 | -1.2881 | 22.3319 | 0.0861 |   |   |   |   |   |   |
| 15 | 15 | 5.5541 | 0.0258 | -2.1942 | 22.3574 | 0.4641 |   |   |   |   |   |   |
| 25 | 3 | 5.6256 | 0.023 | -0.9347 | 22.3174 | 0.4097 |   |   |   |   |   |   |
| 25 | 8 | 5.526 | 0.0266 | -2.6894 | 22.3966 | 0.4819 |   |   |   |   |   |   |
| 25 | 15 | 5.3685 | 0.0171 | -5.4629 | 22.4607 | 0.3178 |   |   |   |   |   |   |
| Pooled RSD within the nine groups, % |   |   |   |   |   | 0.4146 |   |   |   |   |   |   |
| Loss model:  PAA = P0 × exp(-k × min),   k = k20 × exp(-Ea/R × (1/T - 1/293.15)) |   |   |   |   |   |   |   |   |   |   |   |   |
| P0, PAA at time zero, % |   |   | 5.6913 | Fitted by least squares on ln(PAA) to all 27 flasks, using actual °C |   |   |   |   |   |   |   |   |
| k20, loss per minute at 20 °C |   |   | 0.0025 | Fitted. About 0.25% of the PAA per minute at 20 °C |   |   |   |   |   |   |   |   |
| Ea, J/mol |   |   | 58078.4 | Fitted. Loss roughly doubles for each 10 °C |   |   |   |   |   |   |   |   |
| Fit residual SD, % of PAA |   |   | 0.4078 | Close to the scatter between replicate flasks, so the model describes the data |   |   |   |   |   |   |   |   |
| Predicted loss, % of the PAA present |   |   |   |   |   |   |   |   |   |   |   |   |
| Flask °C | 3 min | 5 min | 6 min | 8 min | 9 min | 10 min | 15 min |   |   |   |   |   |
| Minutes | 3 | 5 | 6 | 8 | 9 | 10 | 15 |   |   |   |   |   |
| 5 | 0.2113 | 0.3519 | 0.4222 | 0.5625 | 0.6326 | 0.7026 | 1.052 |   |   |   |   |   |
| 8 | 0.2761 | 0.4598 | 0.5515 | 0.7347 | 0.8262 | 0.9175 | 1.3731 |   |   |   |   |   |
| 10 | 0.329 | 0.5478 | 0.657 | 0.875 | 0.9839 | 1.0926 | 1.6344 |   |   |   |   |   |
| 15 | 0.5044 | 0.8393 | 1.0063 | 1.3394 | 1.5056 | 1.6715 | 2.4967 |   |   |   |   |   |
| 19 | 0.7023 | 1.1677 | 1.3996 | 1.8618 | 2.0921 | 2.3218 | 3.4624 |   |   |   |   |   |
| 20 | 0.7617 | 1.2663 | 1.5177 | 2.0184 | 2.2678 | 2.5166 | 3.7511 |   |   |   |   |   |
| 25 | 1.1338 | 1.8825 | 2.2548 | 2.995 | 3.363 | 3.7296 | 5.5419 |   |   |   |   |   |
| Shaded = inside the proposed window (10 °C or colder, KI in by 8 min). Now: typically 19 °C, 9 min for Oxy-5 and 6 min for Oxy-15. |   |   |   |   |   |   |   |   |   |   |   |   |
| Oxy-15 was not run in Trial 2. The same loss rate is assumed for it. The routine log supports that (Bias sheet), and the validation plan tests it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Target °C | Min to KI | Rep | Sample g | N Ce(IV) | N S2O3 | Actual °C | Ce mL | S2O3 mL | H2O2 % | PAA %, blank corrected | ln residual |
| 2026-07-16 | 5 | 3 | 1 | 0.2633 | 0.0999 | 0.1002 | 4.8 | 34.5 | 3.95 | 22.2663 | 5.6698 | -0.0017 |
| 2026-07-16 | 5 | 3 | 2 | 0.242 | 0.0999 | 0.1002 | 5.6 | 31.75 | 3.64 | 22.2951 | 5.681 | 0.0004 |
| 2026-07-16 | 5 | 3 | 3 | 0.2599 | 0.0999 | 0.1002 | 4.4 | 34.15 | 3.91 | 22.3288 | 5.6853 | 0.001 |
| 2026-07-16 | 5 | 8 | 1 | 0.246 | 0.0999 | 0.1002 | 4.6 | 32.3 | 3.69 | 22.3125 | 5.666 | 0.001 |
| 2026-07-16 | 5 | 8 | 2 | 0.2365 | 0.0999 | 0.1002 | 5.8 | 31 | 3.55 | 22.2746 | 5.6682 | 0.002 |
| 2026-07-16 | 5 | 8 | 3 | 0.2502 | 0.0999 | 0.1002 | 4.4 | 32.85 | 3.78 | 22.3115 | 5.7079 | 0.0083 |
| 2026-07-16 | 5 | 15 | 1 | 0.2477 | 0.0999 | 0.1002 | 4.5 | 32.5 | 3.66 | 22.2965 | 5.581 | -0.0095 |
| 2026-07-16 | 5 | 15 | 2 | 0.2537 | 0.0999 | 0.1002 | 5.6 | 33.3 | 3.8 | 22.3051 | 5.6592 | 0.0055 |
| 2026-07-16 | 5 | 15 | 3 | 0.2506 | 0.0999 | 0.1002 | 5.4 | 32.95 | 3.72 | 22.3437 | 5.6076 | -0.0039 |
| 2026-07-16 | 15 | 3 | 1 | 0.2426 | 0.0999 | 0.1002 | 15.2 | 31.75 | 3.62 | 22.2399 | 5.6355 | -0.0047 |
| 2026-07-16 | 15 | 3 | 2 | 0.259 | 0.0999 | 0.1002 | 15.1 | 34 | 3.89 | 22.3079 | 5.6757 | 0.0024 |
| 2026-07-16 | 15 | 3 | 3 | 0.2548 | 0.0999 | 0.1002 | 15 | 33.45 | 3.81 | 22.3088 | 5.6497 | -0.0023 |
| 2026-07-16 | 15 | 8 | 1 | 0.2557 | 0.0999 | 0.1002 | 15.4 | 33.6 | 3.79 | 22.33 | 5.6 | -0.0022 |
| 2026-07-16 | 15 | 8 | 2 | 0.2424 | 0.0999 | 0.1002 | 14.9 | 31.85 | 3.6 | 22.3284 | 5.6088 | -0.0012 |
| 2026-07-16 | 15 | 8 | 3 | 0.2404 | 0.0999 | 0.1002 | 15.4 | 31.6 | 3.57 | 22.3374 | 5.6079 | -0.0008 |
| 2026-07-16 | 15 | 15 | 1 | 0.2442 | 0.0999 | 0.1002 | 15.2 | 32.15 | 3.6 | 22.3725 | 5.5674 | 0.0037 |
| 2026-07-16 | 15 | 15 | 2 | 0.2592 | 0.0999 | 0.1002 | 15.3 | 34.1 | 3.79 | 22.3563 | 5.5244 | -0.0038 |
| 2026-07-16 | 15 | 15 | 3 | 0.2468 | 0.0999 | 0.1002 | 15.5 | 32.45 | 3.64 | 22.3434 | 5.5705 | 0.0049 |
| 2026-07-17 | 25 | 3 | 1 | 0.263 | 0.0999 | 0.1002 | 24.5 | 34.5 | 3.91 | 22.2783 | 5.6195 | -0.0017 |
| 2026-07-17 | 25 | 3 | 2 | 0.2622 | 0.0999 | 0.1002 | 24.9 | 34.45 | 3.92 | 22.3139 | 5.6511 | 0.0042 |
| 2026-07-17 | 25 | 3 | 3 | 0.2609 | 0.0999 | 0.1002 | 24.9 | 34.35 | 3.87 | 22.36 | 5.6063 | -0.0037 |
| 2026-07-17 | 25 | 8 | 1 | 0.2578 | 0.0999 | 0.1002 | 25.4 | 34 | 3.75 | 22.3983 | 5.4964 | -0.0035 |
| 2026-07-17 | 25 | 8 | 2 | 0.2485 | 0.0999 | 0.1002 | 25.3 | 32.75 | 3.64 | 22.3823 | 5.5335 | 0.003 |
| 2026-07-17 | 25 | 8 | 3 | 0.2554 | 0.0999 | 0.1002 | 25.4 | 33.7 | 3.75 | 22.4093 | 5.548 | 0.0059 |
| 2026-07-17 | 25 | 15 | 1 | 0.2499 | 0.0999 | 0.1002 | 24.6 | 33 | 3.56 | 22.4268 | 5.3806 | -0.0009 |
| 2026-07-17 | 25 | 15 | 2 | 0.2528 | 0.0999 | 0.1002 | 25.7 | 33.45 | 3.58 | 22.4718 | 5.349 | -0.0018 |
| 2026-07-17 | 25 | 15 | 3 | 0.2572 | 0.0999 | 0.1002 | 24.9 | 34.05 | 3.66 | 22.4836 | 5.3759 | -0.0004 |

**Sheet: Bias**

| Is the reported PAA right? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Two errors that pull opposite ways: PAA lost in a warm flask (reads low) and no blank (reads high). Final result for each batch, unless noted. |   |   |   |   |   |   |
|   | Oxy-5 | Oxy-15 | How it is worked out |   |   |   |
| Batches with a temperature logged | 107 | 63 | One Oxy-5 batch (A26-010) had no temperature |   |   |   |
| Average flask °C at sample add | 18.4673 | 18.5952 | Log |   |   |   |
| Average min, sample to KI | 9.1682 | 6.6905 | Log. Oxy-5 is slower because it needs about 33 mL of ceric |   |   |   |
| Average reported PAA, % | 5.6036 | 15.1723 | Log |   |   |   |
| Lost in the flask, % of result | -0.021 | -0.0153 | Trial 2 loss model at each flask's own °C and minutes. Reads low |   |   |   |
| Blank not subtracted, % of result | 0.0081 | 0.003 | 0.03 mL on the average S2O3 volume. Reads high |   |   |   |
| Average corrected PAA, % | 5.6777 | 15.3622 | Both corrections applied flask by flask |   |   |   |
| Corrected minus reported, points PAA | 0.0741 | 0.1899 | Positive = we report low |   |   |   |
| Same, % of result | 0.0132 | 0.0125 |   |   |   |   |
| Largest single batch, points PAA | 0.2178 | 0.3583 | Oxy-5: A26-089, June 24, ice machine down, 27 to 29 °C |   |   |   |
| Lowest corrected batch, % | 5.5206 | 14.9861 |   |   |   |   |
| Highest corrected batch, % | 5.8557 | 15.6764 | Single-batch corrected values still carry the old burette scatter, about ±0.1 on Oxy-5 |   |   |   |
| Spec low, % | 5.3 | 14.5 | QC-M-014 section 1 |   |   |   |
| Spec high, % | 5.9 | 16 | QC-M-014 section 1 |   |   |   |
| Batches outside spec after correction | 0 | 0 | Zero = no release decision changes |   |   |   |
| Loss left under the new window, % (7 °C, 6 min) | 0.005 | 0.005 | Trial 2 model |   |   |   |
| Average we should expect to report after the change, % | 5.649 | 15.2846 | Blank corrected, cold and fast |   |   |   |
| Expected step up on the trend chart, points PAA | 0.0454 | 0.1124 | Same product, better measurement |   |   |   |
| By month: warmer flasks, lower reported PAA (all runs) |   |   |   |   |   |   |
| Month | Oxy-5 flask °C | Oxy-5 reported % | Oxy-5 corrected % | Oxy-15 flask °C | Oxy-15 reported % | Oxy-15 corrected % |
| Feb | 15.2609 | 5.6399 | 5.691 | 17 | 15.203 | 15.3639 |
| Mar | 16.925 | 5.6224 | 5.681 | 15.8846 | 15.2385 | 15.3775 |
| Apr | 19 | 5.5965 | 5.6771 | 18.6364 | 15.1552 | 15.3349 |
| May | 19.7778 | 5.5742 | 5.657 | 19 | 15.1549 | 15.3559 |
| Jun | 20.8095 | 5.5511 | 5.657 | 20.65 | 15.0979 | 15.3321 |
| Jul | 20.3 | 5.6069 | 5.6935 | 20.5 | 15.1764 | 15.4038 |
| Check: does the routine log show the same loss the bench trial predicts? |   |   |   |   |   |   |
| Slope of reported PAA (relative) on predicted loss | Oxy-5 | Oxy-15 | Note |   |   |   |
| Slope | -1.2642 | -0.8905 | Expect -1.0 if the bench loss rate holds in routine work; both products fit. Regression run outside the workbook on the Log calc data. |   |   |   |
| Standard error | 0.1877 | 0.312 |   |   |   |   |
| p value | 0 | 0.0059 |   |   |   |   |
| The correction may be a little small for routine work: the log records temperature at sample add only, and room-temperature ceric warms the flask further. |   |   |   |   |   |   |
| Small item, not corrected: the iodate standardization has no blank either. 0.03 mL on 25 mL would lift N S2O3, and PAA, by about 0.1%. |   |   |   |   |   |   |

**Sheet: Standardization**

| How often do the titrants need standardizing? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = form QC-F-014B, sorted by titrant. Weekly test: use the first value of each week, or of a new bottle, all week. Then compare with what daily standardization gave. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Titrant |   | Days standardized | Average minutes | Times needed, weekly or new bottle | Largest weekly vs. daily gap, % | RMS gap, % | Largest week-to-week change, same bottle, % | Spread over 0.3% (high-low) |   |   |   |   |   |   |   |
| Ceric sulfate |   | 127 | 24.8661 | 27 | 0.2006 | 0.076 | 0.2687 | 7 |   |   |   |   |   |   |   |
| Sodium thiosulfate |   | 127 | 19.622 | 26 | 0.2505 | 0.0897 | 0.2 | 3 |   |   |   |   |   |   |   |
| A 0.25% titrant error is 0.014 points PAA on Oxy-5 and 0.04 on Oxy-15. The day-to-day scatter of a standardization is itself about 0.06%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 of 254 triplicates spread just over 0.3% high to low and were used. Measured from the mean, all pass. Section 6.4 does not say which is meant; the new version should. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift by bottle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Titrant | Lot | Bottle opened | First day | Last day | Days | First N | Last N | Drift, % per week |   |   |   |   |   |   |   |
| Ceric sulfate | CS-25-1187 | 2026-01-26 | 2026-02-02 | 2026-02-27 | 20 | 0.1003 | 0.1005 | 0.0097 |   |   |   |   |   |   |   |
| Ceric sulfate | CS-25-1187 | 2026-03-02 | 2026-03-02 | 2026-04-06 | 25 | 0.1003 | 0.1004 | 0.0229 |   |   |   |   |   |   |   |
| Ceric sulfate | CS-26-0214 | 2026-04-07 | 2026-04-07 | 2026-05-08 | 24 | 0.0998 | 0.0998 | -0.0047 |   |   |   |   |   |   |   |
| Ceric sulfate | CS-26-0214 | 2026-05-11 | 2026-05-11 | 2026-06-12 | 24 | 0.0998 | 0.0999 | 0.0046 |   |   |   |   |   |   |   |
| Ceric sulfate | CS-26-0214 | 2026-06-15 | 2026-06-15 | 2026-07-17 | 24 | 0.0998 | 0.0999 | 0.0057 |   |   |   |   |   |   |   |
| Ceric sulfate | CS-26-0533 | 2026-07-20 | 2026-07-20 | 2026-07-31 | 10 | 0.1002 | 0.1003 | 0.063 |   |   |   |   |   |   |   |
| Sodium thiosulfate | ST-25-0962 | 2026-01-19 | 2026-02-02 | 2026-03-13 | 30 | 0.1002 | 0.0997 | -0.0545 |   |   |   |   |   |   |   |
| Sodium thiosulfate | ST-26-0075 | 2026-03-16 | 2026-03-16 | 2026-05-15 | 44 | 0.1001 | 0.0997 | -0.0391 |   |   |   |   |   |   |   |
| Sodium thiosulfate | ST-26-0075 | 2026-05-18 | 2026-05-18 | 2026-07-10 | 38 | 0.1 | 0.0998 | -0.0386 |   |   |   |   |   |   |   |
| Sodium thiosulfate | ST-26-0391 | 2026-07-13 | 2026-07-13 | 2026-07-31 | 15 | 0.1001 | 0.1001 | -0.0288 |   |   |   |   |   |   |   |
| Ceric holds steady. Its 0.06% per week on the newest bottle rests on 10 days. Thiosulfate slides 0.03 to 0.06% per week after opening, about 0.5% by week 8. A new lot of ceric can jump 0.5%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| So: weekly is safe, monthly is not (thiosulfate would be off by up to 0.36%), and every new bottle needs its own value before use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log row | Date | Titrant | Lot | Bottle opened | Rep 1 | Rep 2 | Rep 3 | Mean N | Minutes | Analyst | High-low spread, % | Bottle age, days | Week no. | Newly standardized under weekly rule? | N used under weekly rule |
| 5 | 2026-02-02 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1001 | 0.1004 | 0.1005 | 0.1003 | 29 | DM | 0.319 | 7 | 1 | 1 | 0.1003 |
| 7 | 2026-02-03 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1002 | 0.1004 | 0.1003 | 29 | OF | 0.1695 | 8 | 1 | 0 | 0.1003 |
| 9 | 2026-02-04 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1002 | 0.1002 | 0.1003 | 0.1002 | 22 | OF | 0.1796 | 9 | 1 | 0 | 0.1003 |
| 11 | 2026-02-05 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1003 | 0.1003 | 0.1003 | 27 | DM | 0.0399 | 10 | 1 | 0 | 0.1003 |
| 13 | 2026-02-06 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1004 | 0.1004 | 0.1004 | 21 | JS | 0.0697 | 11 | 1 | 0 | 0.1003 |
| 15 | 2026-02-09 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1002 | 0.1003 | 0.1003 | 28 | JS | 0.0997 | 14 | 2 | 1 | 0.1003 |
| 17 | 2026-02-10 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1003 | 0.1002 | 0.1003 | 25 | OF | 0.1197 | 15 | 2 | 0 | 0.1003 |
| 19 | 2026-02-11 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1002 | 0.1003 | 0.1003 | 29 | OF | 0.2493 | 16 | 2 | 0 | 0.1003 |
| 21 | 2026-02-12 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1004 | 0.1002 | 0.1003 | 29 | OF | 0.1894 | 17 | 2 | 0 | 0.1003 |
| 23 | 2026-02-13 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1003 | 0.1005 | 0.1004 | 18 | JS | 0.1793 | 18 | 2 | 0 | 0.1003 |
| 25 | 2026-02-16 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1003 | 0.1003 | 0.1003 | 23 | JS | 0.0399 | 21 | 3 | 1 | 0.1003 |
| 27 | 2026-02-17 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1004 | 0.1002 | 0.1004 | 20 | JS | 0.2491 | 22 | 3 | 0 | 0.1003 |
| 29 | 2026-02-18 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1002 | 0.1005 | 0.1004 | 25 | OF | 0.2391 | 23 | 3 | 0 | 0.1003 |
| 31 | 2026-02-19 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1002 | 0.1003 | 0.1003 | 0.1003 | 22 | JS | 0.0399 | 24 | 3 | 0 | 0.1003 |
| 33 | 2026-02-20 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1002 | 0.1002 | 0.1002 | 25 | DM | 0.1197 | 25 | 3 | 0 | 0.1003 |
| 35 | 2026-02-23 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1002 | 0.1003 | 0.1004 | 0.1003 | 34 | DM | 0.1595 | 28 | 4 | 1 | 0.1003 |
| 37 | 2026-02-24 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1002 | 0.1003 | 0.1004 | 0.1003 | 26 | OF | 0.1495 | 29 | 4 | 0 | 0.1003 |
| 39 | 2026-02-25 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1004 | 0.1003 | 0.1003 | 0.1003 | 28 | JS | 0.1894 | 30 | 4 | 0 | 0.1003 |
| 41 | 2026-02-26 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1003 | 0.1002 | 0.1003 | 0.1003 | 23 | OF | 0.1695 | 31 | 4 | 0 | 0.1003 |
| 43 | 2026-02-27 | Ceric sulfate | CS-25-1187 | 2026-01-26 | 0.1005 | 0.1005 | 0.1004 | 0.1005 | 20 | DM | 0.0597 | 32 | 4 | 0 | 0.1003 |
| 45 | 2026-03-02 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1003 | 0.1002 | 0.1003 | 24 | OF | 0.1396 | 0 | 5 | 1 | 0.1003 |
| 47 | 2026-03-03 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1002 | 0.1003 | 0.1003 | 0.1003 | 22 | DM | 0.1197 | 1 | 5 | 0 | 0.1003 |
| 49 | 2026-03-04 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1005 | 0.1003 | 0.1003 | 0.1004 | 30 | JS | 0.1993 | 2 | 5 | 0 | 0.1003 |
| 51 | 2026-03-05 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1003 | 0.1003 | 0.1003 | 27 | JS | 0.0798 | 3 | 5 | 0 | 0.1003 |
| 53 | 2026-03-06 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1002 | 0.1002 | 0.1003 | 0.1003 | 22 | JS | 0.1197 | 4 | 5 | 0 | 0.1003 |
| 55 | 2026-03-09 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1004 | 0.1002 | 0.1003 | 0.1003 | 25 | DM | 0.2194 | 7 | 6 | 1 | 0.1003 |
| 57 | 2026-03-10 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1004 | 0.1003 | 0.1001 | 0.1003 | 20 | DM | 0.2592 | 8 | 6 | 0 | 0.1003 |
| 59 | 2026-03-11 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1004 | 0.1002 | 0.1003 | 0.1003 | 30 | OF | 0.1595 | 9 | 6 | 0 | 0.1003 |
| 61 | 2026-03-12 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1002 | 0.1003 | 0.1003 | 24 | OF | 0.0897 | 10 | 6 | 0 | 0.1003 |
| 63 | 2026-03-13 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1002 | 0.1004 | 0.1003 | 24 | JS | 0.1496 | 11 | 6 | 0 | 0.1003 |
| 65 | 2026-03-16 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1003 | 0.1003 | 0.1003 | 17 | OF | 0.0798 | 14 | 7 | 1 | 0.1003 |
| 67 | 2026-03-17 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1004 | 0.1004 | 0.1003 | 0.1003 | 28 | DM | 0.0698 | 15 | 7 | 0 | 0.1003 |
| 69 | 2026-03-18 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1003 | 0.1003 | 0.1003 | 22 | JS | 0.0897 | 16 | 7 | 0 | 0.1003 |
| 71 | 2026-03-19 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1005 | 0.1003 | 0.1004 | 26 | JS | 0.1793 | 17 | 7 | 0 | 0.1003 |
| 73 | 2026-03-20 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1002 | 0.1003 | 0.1003 | 0.1002 | 27 | JS | 0.1496 | 18 | 7 | 0 | 0.1003 |
| 75 | 2026-03-23 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1007 | 0.1005 | 0.1002 | 0.1005 | 25 | JS | 0.428 | 21 | 8 | 1 | 0.1005 |
| 77 | 2026-03-24 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1003 | 0.1003 | 0.1005 | 0.1004 | 23 | OF | 0.1892 | 22 | 8 | 0 | 0.1005 |
| 79 | 2026-03-25 | Ceric sulfate | CS-25-1187 | 2026-03-02 | 0.1004 | 0.1004 | 0.1003 | 0.1004 | 23 | DM | 0.0797 | 23 | 8 | 0 | 0.1005 |

… (216 more rows and more columns in the original file)

**Sheet: Time and cost**

| Where the lab time goes, and what each option costs per year |   |   |   |   |   |
|---|---|---|---|---|---|
| Log covers 127 working days, taken as half a year (×2). Prices: Tri-County Q26-3318, before tax. Blue = input. No labor rate was given, so time stays in hours. |   |   |   |   |   |
| 1. Lab time |   |   |   |   |   |
|   | Feb to Jul, hours | Per year now, hours | Per year new, hours | Saved, hours | Basis |
| Standardizing both titrants | 94.1667 | 188.333 | 39.3853 | 148.948 | Hands-on minutes in the log. New = weekly or new bottle |
| First pairs | 101.083 | 202.167 | 202.167 | 0 | Start to finish. Faster ceric should trim Oxy-5; ice set-up adds some back. Taken as even |
| Repeat pairs | 10.7667 | 21.5333 | 2.5529 | 18.9804 | New = expected misses at the 2.0% limit, worst case for Oxy-5 |
| Oxy-5 batches | 108 |   |   |   |   |
| Oxy-15 batches | 63 |   |   |   |   |
| Weekly blanks (3) | 0 | 0 | 13 | -13 | Assumed 15 min a week for the set |
| Total | 206.017 | 412.033 | 257.105 | 154.929 |   |
| Standardizing per working day, min | 44.4882 |   |   |   |   |
| Average wait added by a repeat, min | 54 |   |   |   |   |
| Days with only one batch tested | 83 | of 127, so there is room to standardize in an afternoon |   |   |   |
| 2. Prices and volumes |   |   |   |   |   |
| Reagent | Quote price, \$ | Pack, mL or g | \$ per mL or g |   | Catalog no. |
| Ceric sulfate 0.1 N | 214 | 4000 | 0.0535 |   | CE-0100-4 |
| Ceric sulfate 0.5 N | 498 | 4000 | 0.1245 |   | CE-0500-4 |
| Thiosulfate 0.1 N | 92 | 4000 | 0.023 |   | TS-0100-4 |
| KI 10% | 78.5 | 1000 | 0.0785 |   | KI-1000-1 |
| Iodate 0.1000 N | 46 | 1000 | 0.046 |   | PI-0100-1 |
| Sodium oxalate, primary std. | 88 | 100 | 0.88 |   | SO-PS-100 |
| Per determination | Oxy-5 now / B | Oxy-5 C | Oxy-15 now | Oxy-15 C | Basis |
| Ceric, mL | 33.2368 | 26.2312 | 15.2508 | 12.0375 | Log averages; bench averages for C |
| Thiosulfate, mL | 3.7181 | 14.8562 | 10.027 | 39.9625 |   |
| KI, mL | 10 | 25 | 10 | 25 |   |
| Reagent cost, \$ | 2.6487 | 5.57 | 1.8315 | 4.3803 |   |
| Per standardization (triplicate) | Ceric 0.1 N | Ceric 0.5 N | Thiosulfate |   | Basis |
| Titrant, mL | 76.1194 | 76.1194 | 75 |   | Method 6.2 and 6.3. 0.5 N ceric needs about 0.85 g oxalate, not 0.17 g, for a 25 mL reading |
| Oxalate, g | 0.51 | 2.55 |   |   |   |
| Iodate, mL / KI, mL |   |   | 75 | 30 |   |
| Reagent cost, \$ | 4.5212 | 11.7209 | 7.53 |   |   |
| Other inputs |   |   |   |   |   |
| Oxy-5 pair, average min | 38.104 |   |   |   |   |
| Oxy-15 pair, average min | 30.9206 |   |   |   |   |
| Weekly blanks, min per week (assumed) | 15 |   |   |   |   |
| 3. Reagent cost per year |   |   |   |   |   |
|   | Now (Rev 3) | Recommended (B for Oxy-5) | C for both |   | Basis |
| Batch testing | 1785.89 | 1605.78 | 3510.07 |   | Two determinations per pair. Now includes the repeats |
| Standardizing | 3061 | 635.704 | 1024.49 |   | 254 days now; weekly or new bottle for the other two |
| Weekly blanks | 0 | 122.46 | 306.15 |   | KI only |
| Total | 4846.89 | 2363.94 | 4840.71 |   |   |
| C costs more than the recommendation, per year |   |   | 2476.76 |   |   |
| Recommendation saves vs. now, per year |   | 2482.95 |   |   |   |
| C is costed as Jason ran it, 25 mL KI on both. Oxy-5 alone could likely stay at 10 mL, which would trim about \$500, but that was not tested. |   |   |   |   |   |
| 4. What to buy now |   |   |   |   |   |
| Item | Qty | Unit price | Cost |   | Catalog no. and reason |
| Burette, 10 mL, Class A | 1 | 96.4 | 96.4 |   | BR-1050-A. Jason's is the only one; it becomes the spare |
| Pan, HDPE, 12 qt | 2 | 21.5 | 43 |   | PN-0012-H. Ice baths, one spare |
| Thermometer, traceable cert. | 1 | 64 | 64 |   | TH-2200-D. Temperature becomes a pass/fail step; the probe failed Feb 9 |
| Total before tax |   |   | 203.4 |   | Over \$150, so delivery is included |
| Volume check: the log opened a 0.1 N ceric bottle about every 5 weeks and thiosulfate every 8. At 4 L each that matches the volumes above within about 10%. |   |   |   |   |   |
| 5. Sample size limits |   |   |   |   |   |
|   | S2O3 mL at spec high | Ceric mL at H2O2 spec high | KI needed, mL of 10% |   | Basis |
| Oxy-5, 0.28 g, 0.1 N | 4.3444 | 39.5131 | 1.0818 |   | KI counts 2 iodide per PAA to make iodine plus 1 to keep it dissolved as I3- |
| Oxy-15, 0.28 g, 0.1 N | 11.7814 | 18.1102 | 2.9336 |   | Over 10 mL of S2O3, so the 10 mL burette does not fit Oxy-15 |
| Oxy-5, C at 1.05 g, 0.5 N | 16.2915 | 29.6349 | 4.0567 |   |   |
| Oxy-15, C at 1.05 g, 0.5 N | 44.1803 | 13.5826 | 11.0012 |   | Jason is right that 10 mL of KI is too little here |

**Sheet: Validation**

| Validation plan before the new version goes live |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev 3 results keep releasing product until Regina signs off. |   |   |   |   |   |   |
| # | Test | What to run | Determinations | Bench hours | Pass if | Where the number comes from |
| 1 | Burette check | Weigh water delivered at 2, 4, 6 and 10 mL, 3 times each, both 10 mL burettes | 0 | 1 | Every delivery within ±0.02 mL | Class A tolerance in the quote |
| 2 | Blanks | 3 blanks on each of 3 days, at least two analysts | 0 | 0.75 | Mean 0.05 mL or less, SD 0.015 mL or less | Trial 3: 0.03 mL, SD 0.007 |
| 3 | Iodine recovery | Weigh about 4 g (10 mL burette) and 10 g (50 mL burette) of 0.1000 N iodate into the cold flask with acid, ferroin and KI. Titrate. 5 each | 0 | 1.7 | Mean recovery 99.0 to 101.0% at each level | 10 flasks at about 10 min. Expected scatter of a 5-flask mean is about ±0.5% |
| 4 | Precision | One lot of each product. All 3 analysts, 6 determinations each, over 2 days | 36 | 10.3537 | Within-analyst RSD on PAA: Oxy-5 0.65% or less, Oxy-15 0.70% or less. Analyst averages within 1.0% of each other | Bench RSD times the 95% allowance for 15 degrees of freedom |
| 5 | Cold window | Both products at 10 °C, KI at 3 and 10 min, 4 flasks each | 16 | 4.6016 | 10 min average no more than 1.5% below the 3 min average | Model predicts 0.8%. First direct test on Oxy-15 |
| 6 | Side by side | Old pair and new pair from the same sample: 10 Oxy-5 and 6 Oxy-15 production batches. Hours are the extra (new) pair | 32 | 9.4427 | Average new minus old within 0.06 (Oxy-5) and 0.12 (Oxy-15) of the value predicted by the loss model and blank from the logged °C and minutes. At least 15 of 16 new pairs within the new limits | Limits are about 3 standard errors of the average. If flasks are warm as in Feb to Jul, predicted is +0.05 and +0.11 (Bias sheet); if the old pair is iced, near zero |
| 7 | Weekly titrants | Keep standardizing daily for these three weeks. Compare each day with that week's first value | 0 | 0 | Every day within 0.3% | Log: largest gap 0.25% in six months |
|   | Total |   | 84 | 27.8481 |   |   |
| Pace: the log averages about 4 Oxy-5 and 2 to 3 Oxy-15 batches a week, so the side-by-side takes about three weeks. |   |   |   |   |   |   |
| If precision fails on Oxy-5 for all three analysts, setup C (1.0 g, 0.5 N ceric) is the fallback. If only one analyst fails, that is the time to talk about training. |   |   |   |   |   |   |
