# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Conoy\_Creek\_U1\_fuel\_failure\_memo.docx

[Open the file](output/Conoy_Creek_U1_fuel_failure_memo.docx) · Word document, 229 KB

**Fairmount Fuel Reliability, LLC**

Memorandum

**To:** Chidi Meyer, Reactor Engineering Supervisor, Conoy Creek Generating Station, Unit 1

**From:** Pamela Novak, Principal

**Date:** December 14, 2026

**Subject:** Cycle 19 fuel failures: evaluation of PST-19-01 and preventive measures

#### What to do on Tuesday

You have two fuel failures, not one. The first is in the 22-39 cell and is suppressed. The second is in the 42-19 cell, which is still withdrawn to 48 at full power. Decide these five things on December 15:

1.  **By 10:00, go to 95% power (1,121 MWe), then insert 42-19 to 00.** Keep 22-39 at 00. This is case P-09. It lasts until 22:00 on December 19.

2.  **Do the B2 to A1 exchange on December 19-20, in the valve testing window, to case P-23.** Both rods stay at 00, 26-39 stays at 08, and power is 99% (1,170 MWe). The January downpower goes away and you meet 1,150 MWe from January 1.

3.  **Cancel the holiday load reduction** on December 24-27.

4.  **Add vessel opening, in-core sipping of 8 bundles and leaker discharge to the April outage.**

5.  **Ask Amy Ford for the pattern that follows P-23, due January 29.** P-23 expires at 8,200 MWd/MTU, at about midnight on February 20. No case covers February 20 to April 10.

The 95% step costs 61 MWe for 4.5 days, or \$382k. The 99% step costs 12 MWe, or \$1.03M to February 20. The slower return we set for December 20-21 costs \$50k. Dropping the January downpower gives back \$744k. **The net cost to February 20 is \$0.72M, against \$24.3M for one forced outage this winter.** If the next pattern also runs at 99%, the net cost to April 10 is \$1.47M.

#### What has failed, where, and how sure we are

|                         | **First failure**                                                                                                         | **Second failure**                                                                                                                                                             |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Control cell**        | 22-39. Confidence 98%.                                                                                                    | 42-19. Confidence 95%.                                                                                                                                                         |
| **Leading bundle**      | 23-40 (KRC306, 41.2 GWd/MTU). Confidence 85%.                                                                             | 41-18 (KRD582, 24.7 GWd/MTU). Confidence 85%.                                                                                                                                  |
| **Rod test**            | Gross activity fell 56% on 22-39, 23% on 22-43 (north) and 10% on 26-43 (northeast). That points to the northeast corner. | Xe-133 rose 62% as 42-19 came out, 26% on 38-19 (west), 23% on 42-15 (south) and 13% on 38-15 (southwest). Highest of the other rods: 9%. That points to the southwest corner. |
| **Cesium in coolant**   | Net Cs-134/Cs-137 ratio 1.17, or 40.7 GWd/MTU. Rules out 21-40 (18.9) and 23-38 (7.1).                                    | Ratio 0.78 with 22-39 suppressed, or 25.5 GWd/MTU. Rules out 41-20 (42.8) and 43-18 (6.8).                                                                                     |
| **Start and condition** | August 11. Open defect. All six gases rose together. Np-239 is up, so coolant is reaching the fuel.                       | October 18, during the return to power. Tight defect. Mostly Xe-133 so far.                                                                                                    |
| **Likely cause**        | Debris fretting, 70%. No rod move or power change for 31 days before it. Wire bristles were left in the system in March.  | Pellet-clad interaction (PCI) from the October 18 ramp, 85%. 42-19 had just gone from 08 to 48, and activity began to rise that afternoon.                                     |

The confidence values are our judgment. The bundle is less certain than the cell, so all four bundles in each cell stay suspect until sipped. No other tested rod responded. The test did not cover 48 peripheral rods, and 14 rods already inserted got only a short stroke.

(picture)

**Figure 1.** Left: the Xe-133 peak filed under 18-43 belongs to 42-19. Right: response of each rod around the two cells. The dark square marks the leading bundle.

The spectra were not scattered. The HPGe laptop ran 17 minutes ahead of the plant computer (shift note, December 7, 11:06). With the clock and the 4.5 minute transport time corrected, every Xe-133 peak above 10% falls on 42-19 or a rod beside it. 38-35 is a false lead: offgas flow fell to 30 scfm during its hold. The 25% rise in its reading becomes -1.2% once adjusted for flow.

#### Question 1: which rods, what notch, what power, how long

| **Period**                     | **22-39** | **42-19** | **26-39**    | **Power**           | **Case** | **MFLCPR (limit 0.970)** | **Smallest LHGR reduction, 22-39 / 42-19 cell (need 65%)** |
|--------------------------------|-----------|-----------|--------------|---------------------|----------|--------------------------|------------------------------------------------------------|
| **12/15 10:00 to 12/19 22:00** | 00        | 00        | 08           | 95%, 1,121 MWe      | P-09     | 0.954                    | 69.1% / 69.1%                                              |
| **12/21 10:00 to 2/20 22:00**  | 00        | 00        | 08           | 99%, 1,170 MWe      | P-23     | 0.961                    | 68.2% / 68.6%                                              |
| **2/20 22:00 to 4/10**         | 00        | 00        | per new case | 1,150 MWe or better | none yet | 0.970 or less            | 65% or more                                                |

From 22:00 on December 19 to 10:00 on December 21 the unit is at 60% and then returning to power. Both rods stay at 00 until their leakers are discharged. Why not the other cases:

- **P-02, today's pattern.** It leaves 42-19 unsuppressed, with 41-18 at 10.8 kW/ft.

- **P-08, both rods in at 100%.** MFLCPR is 0.991. That is why you need the 95%.

- **P-11, 98% in B2.** Pulling 26-39 to 28 cuts the 22-39 cell reduction to 61.2%.

- **P-22, 100% in A1.** Pulling 26-39 to 48 cuts it to 60.0%. Keeping 26-39 at 08 costs 1% power and fixes it.

Rules while suppressed:

- Run at exactly 95%, then exactly 99%. Nothing between was analyzed (NF-AP-412, 4.5).

- Tag 22-39 and 42-19 and put them on the restriction list (4.3). Until April, withdraw no rod beside either cell outside an analyzed exchange.

- **Return to power at no more than 2% per hour above 70%**, and enter that on the standing order (5.2). The 3% limit in 5.1 is for a core with no failure. Your June return after an exchange averaged 2.4% per hour and added no leaker. It matters on December 20: the exchange pulls 34-39, 26-23 and 34-23 from 08 to 48, as you did with 42-19 in October, and peak LHGR in those cells rises by up to 2.7 times.

#### Question 2: the 90 day plan

| **Line**                                 | **Decision**  | **What changes**                                                                                                                                                                                                                              |
|------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Valve and scram testing, 12/19-20** | Change        | Add lines 5 and 7. Scram testing 22:00 to 03:00, exchange 03:00 to 12:00, MG brushes 12:00 to 15:00, valve testing alongside the scram testing. That uses 17 of 18 hours. If the brushes have not started by 13:00, do them in the 2/20 slot. |
| **Scram sample**                         | Change        | Remove 22-39, 42-19, 22-43 and 42-15. Use 38-39, 42-43, 38-43 and 42-47. Also replace 26-15, which sits at 14, with 26-11. The sample stays at 19 rods.                                                                                       |
| **2. Holiday load reduction**            | Cancel        | It cycles failed fuel for a dispatcher request (NF-AP-412, 5.3).                                                                                                                                                                              |
| **3. Winter commitment**                 | Keep          | Met at 1,170 MWe to 2/20. The last eight days depend on the new case.                                                                                                                                                                         |
| **4. Scope freeze, 1/15**                | Keep          | Submit the vessel scope on 12/15.                                                                                                                                                                                                             |
| **5. January exchange**                  | Move to 12/19 | Use P-23, not the target as issued. The core will be at 6,624 MWd/MTU, above the 6,575 minimum. Hold the 1/16 slot as a fallback until 12/21, then release it. If you need it, output stays at 1,121 MWe until then and misses line 3.        |
| **6. Precoat, 2/6**                      | Keep          | No power change and no rod moves.                                                                                                                                                                                                             |
| **7. MG set brushes, 2/20**              | Move to 12/20 | Keep the slot for the next exchange. Lengthen it: rod moves take 9 hours at 60%. Start no later than 22:00 on 2/20.                                                                                                                           |
| **8. April outage**                      | Extend 7 days | 4/10 to 4/26. See question 3.                                                                                                                                                                                                                 |
| **9. 2028 refueling**                    | Keep          | No sipping left for it to do.                                                                                                                                                                                                                 |

#### Question 3: April scope

Yes, add it. Sip all eight bundles in the two cells. Discharge every leaker, with KRC306 and KRD582 expected. If a cell sips clean, sip the cells around it before the head goes back. The cost is \$11.2M: \$3.1M direct and 7 days at \$41/MWh. The alternative is to carry both failures for 320 more days to March 2028. That means \$3.8M of lost output if every pattern runs at 99%, \$19.2M if every pattern needs 95%, and \$11.5M at half and half, which is our planning assumption. A forced outage then adds \$18.6M. At half and half, April pays for itself before any forced outage. At 99% throughout, it pays if the chance of one is above 40%.

#### Question 4: what to watch

| **Measure (offgas corrected to sample time)** | **12/2** | **12/11** | **Come back to the table at**                                                                                      |
|-----------------------------------------------|----------|-----------|--------------------------------------------------------------------------------------------------------------------|
| **Xe-133 on the morning of 12/18**            | \-       | 1,681     | **Above 1,500 uCi/s: hold the exchange and call us.** Expect about 1,305 if 42-19 is right and 1,690 if it is not. |
| **Xe-133, from 12/23**                        | 1,941    | 1,681     | 1,700 uCi/s, or a 30% rise between two samples at steady power                                                     |
| **Sum-of-six at 30 minutes, from 12/23**      | 15,227   | 5,547     | 5,500 uCi/s. At 15,200, plan an early vessel opening.                                                              |
| **DEI-131**                                   | 0.0063   | 0.0022    | 0.005 uCi/g (administrative level 0.02)                                                                            |
| **Np-239**                                    | 4.8E-05  | 3.0E-05   | 4.8E-05 uCi/g                                                                                                      |

The December 23 triggers are close to today's values on purpose. Once 42-19 is in, a return to them means lost suppression or a third failure, and our recommendation would change. Sample daily through December 27, then twice a week. Confirm any trigger with a second sample within 4 hours, then meet within 24 hours. You are not near the Technical Specification: the December 2 peak was 6% of it.

#### Where we stand against the vendor

We agree that 22-39 holds a failure that began in August, that debris is its likely cause, and that 22-39 stays at 00. We disagree on six points:

- **One failure.** With 22-39 at 00, Xe-138 fell 76% but Xe-133 only 13%, to 1,690 uCi/s (average, December 8 to 11). Tramp uranium makes about 2.

- **Stay at 100% in P-02.** P-02 does nothing for the 42-19 cell. LHGR there is 0.8% higher than before the test.

- **The same defect opened in October.** The October gas had 17 times more Xe-133 per unit of Xe-138 than the first failure. An opening defect does not do that.

- **22-39 at notch 12 in January is deep enough.** P-18 cuts the cell by only 35.1%. You need 65%.

- **No change to the holiday reduction or surveillances.** 22-39 and 42-19 are the first two rods on the scram sample.

- **Sip four bundles in 2028.** That leaves the 42-19 cell out and both failures in the core.

#### What your own practice contributed, and what to change

- **The October 18 ramp very likely caused the second failure.** 42-19 had been at 08 since June 6 and went to 48. Power then rose 6.6% per hour above 70%, with a peak of 6.85%. Your limit is 3%. We found no condition report on it. Open one by December 18, and have Reactor Engineering sign each hour of every return above 70%.

- **The second failure was missed for seven weeks.** CR-2026-05102 was closed to the August failure. Reopen it. From now on, evaluate any Xe-133 step after an exchange as a new failure within 7 days.

- **Offgas results have read low since October 22.** The new template reports activity at count start (CHEM-26-118). December 2 was 15,227 uCi/s, not 8,880. Five samples reported below 8,000 were above it. Fix the template and reissue the results before the December 18 sample.

- **Action Level 2 was passed on October 19, not November 18.** The reported value was 8,800. The suppression test was due November 18 and started 17 days late.

- **10 to 20 wire bristles were left in the system** (CR-2026-01877). Reopen LPE-26-04, ban wire wheels on open vessel and reactor coolant work, and inspect both leakers for bristles in April. Specify debris-filter bundles for the next reload.

#### What we assumed

Full output is 1,182 MWe gross and cost is lost gross output at your prices. If the leakers stay in after April, half the patterns run at 99% and half at 95%. The \$3.1M covers replacement bundles and the reload analysis, which must start this month. Transport time is 4.5 minutes at all flows. The five replacement scram rods were not in the June 7 sample; please check. The excuse for line 7 carries over to a longer exchange on February 20-21. The workbook sheet "Memo numbers" links every calculated number in this memo to its source.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Pamela Novak, Principal, Fairmount Fuel Reliability, LLC

Attachment: Conoy_Creek_U1_PST-19-01_workbook.xlsx

## Conoy\_Creek\_U1\_PST-19-01\_workbook.xlsx

[Open the file](output/Conoy_Creek_U1_PST-19-01_workbook.xlsx) · Excel workbook, 459 KB

**Sheet: Read me**

| Conoy Creek Unit 1 - workbook behind the fuel failure memo |   |
|---|---|
| Prepared for C. Meyer, Reactor Engineering, Conoy Creek Unit 1. Supports the memo dated December 14, 2026. |   |
| Blue text is site data or an assumption. Black text is a formula. Yellow rows are the recommendation or the failed cells. Responses, release rates, case tests, exposure and cost all recalculate. |   |
| Sheet | What it holds |
| Memo numbers | Every calculated number in the memo, linked to its source cell |
| Data adjustments | Clock, transport, flow and decay corrections, with their effect |
| Constants | Half-lives, prices, limits, assumptions |
| Rod results | All 137 rods: gross and Xe-133 response |
| Bundle location | Neighbor rods and cesium used to pick the bundle |
| Release rates | 50 grab samples, reported and corrected, with chart |
| Two failures | Nuclide pattern by period |
| Coolant | DEI-131, cesium, Np-239 |
| Case comparison | All 25 predictor cases against the limits |
| Suspect LHGR | Bundle LHGR and reduction from P-01 |
| Exposure | When P-23 can start and when it ends |
| Power ramps | Return rates in June, July, October, December |
| Cost | Derate, April outage, forced outage |
| 90-day plan | Disposition of each line, 12/19-20 schedule, scram sample |
| Watch list | Triggers and how they were set |
| PPC 1-min, HPGe 4-min | Raw test data with adjustments in formula columns |

**Sheet: Memo numbers**

| Calculated numbers in the memo, linked to the cells that produce them |   |   |   |   |
|---|---|---|---|---|
| Column C is live. If an input changes, this column changes and the memo has to follow. |   |   |   |   |
| Topic | Number | Value | Unit | Sheet |
| Location | 22-39 gross response | -0.5636 |   | Rod results |
| Location | 22-43 gross response | -0.2287 |   | Rod results |
| Location | 26-43 gross response | -0.101 |   | Rod results |
| Location | 18-43 gross response | -0.0461 |   | Rod results |
| Location | 42-19 Xe-133 response | 0.6161 |   | Rod results |
| Location | 38-19 Xe-133 response | 0.257 |   | Rod results |
| Location | 42-15 Xe-133 response | 0.2341 |   | Rod results |
| Location | 38-15 Xe-133 response | 0.131 |   | Rod results |
| Location | 18-43 Xe-133 response | 0.044 |   | Rod results |
| Location | Highest Xe-133 response of the other rods | 0.0851 |   | Rod results |
| Location | 18-43 Xe-133 by laptop time | 0.5988 |   | Rod results |
| Location | 38-35 gross, no flow adjustment | 0.2458 |   | Rod results |
| Location | 38-35 gross, flow adjusted | -0.012 |   | Rod results |
| Location | Rods tested | 137 |   | Rod results |
| Location | Short-stroke rods | 14 |   | Rod results |
| Location | Cs exposure, first failure | 40.734 | GWd/MTU | Coolant |
| Location | Cs exposure, second failure | 25.5402 | GWd/MTU | Coolant |
| Location | Net Cs ratio, first | 1.1661 |   | Coolant |
| Location | Net Cs ratio, second | 0.784 |   | Coolant |
| Two failures | Xe-138 change with 22-39 in | -0.7647 |   | Two failures |
| Two failures | Xe-133 change with 22-39 in | -0.1315 |   | Two failures |
| Two failures | Xe-133 average 11/25-12/2, at vessel exit | 1951.13 | uCi/s | Two failures |
| Two failures | Xe-133 average 12/8-12/11, at vessel exit | 1694.55 | uCi/s | Two failures |
| Two failures | Tramp Xe-133 | 2.2702 | uCi/s | Two failures |
| Two failures | Slope, first failure | 0.5937 |   | Two failures |
| Two failures | Slope, October addition | 0.1206 |   | Two failures |
| Two failures | Xe-133 per Xe-138, October addition / first | 17.3758 | times | Two failures |
| Release | Sum-of-six 12/2, corrected | 15226.8 | uCi/s | Release rates |
| Release | Sum-of-six 12/2, reported | 8880 | uCi/s | Release rates |
| Release | Sum-of-six 12/11, corrected | 5547.07 | uCi/s | Release rates |
| Release | Sum-of-six 12/11, reported | 3910 | uCi/s | Release rates |
| Release | Xe-133 12/11 | 1680.88 | uCi/s | Release rates |
| Release | Xe-133 12/2 | 1941.06 | uCi/s | Release rates |
| Location | Offgas flow during the 38-35 hold | 29.5833 | scfm | Rod results |
| Release | Sum-of-six 10/19 | 8800 | uCi/s | Release rates |
| Cases | P-02 gross MWe | 1182 | MWe | Case comparison |
| Cases | P-02 MFLCPR | 0.934 |   | Case comparison |
| Cases | P-02 22-39 cell smallest reduction | 0.6772 |   | Case comparison |
| Cases | P-02 42-19 cell smallest reduction | -0.0076 |   | Case comparison |
| Cases | P-08 gross MWe | 1182 | MWe | Case comparison |
| Cases | P-08 MFLCPR | 0.991 |   | Case comparison |
| Cases | P-08 22-39 cell smallest reduction | 0.6744 |   | Case comparison |
| Cases | P-08 42-19 cell smallest reduction | 0.6748 |   | Case comparison |
| Cases | P-09 gross MWe | 1121 | MWe | Case comparison |
| Cases | P-09 MFLCPR | 0.954 |   | Case comparison |
| Cases | P-09 22-39 cell smallest reduction | 0.6908 |   | Case comparison |
| Cases | P-09 42-19 cell smallest reduction | 0.6912 |   | Case comparison |
| Cases | P-11 gross MWe | 1158 | MWe | Case comparison |
| Cases | P-11 MFLCPR | 0.964 |   | Case comparison |
| Cases | P-11 22-39 cell smallest reduction | 0.6124 |   | Case comparison |
| Cases | P-11 42-19 cell smallest reduction | 0.6904 |   | Case comparison |
| Cases | P-12 gross MWe | 1060 | MWe | Case comparison |
| Cases | P-12 MFLCPR | 0.945 |   | Case comparison |
| Cases | P-12 22-39 cell smallest reduction | 0.6969 |   | Case comparison |
| Cases | P-12 42-19 cell smallest reduction | 0.6975 |   | Case comparison |
| Cases | P-18 gross MWe | 1182 | MWe | Case comparison |
| Cases | P-18 MFLCPR | 0.928 |   | Case comparison |

… (59 more rows in the original file)

**Sheet: Data adjustments**

| Adjustments made to the site data |   |   |   |   |   |
|---|---|---|---|---|---|
| Source files were not altered. Each adjustment is a formula in the sheet named. |   |   |   |   |   |
| No. | Data | Problem | Adjustment | Effect | Sheet |
| 1 | HPGe spectra, 12/4 to 12/7 | Laptop clock 17 min ahead of PPC (shift note 12/7 11:06). Files left as acquired. | Subtract 17 min. | Largest Xe-133 peak moves from test 53 (18-43) to test 52 (42-19). The "scattered" peaks at tests 81 and 123 move to 38-19 and 42-15, both beside 42-19. | HPGe 4-min, Rod results |
| 2 | HPGe and PPC monitor | Gas takes 4.5 min from reactor to sample point. | Subtract 4.5 min. Gross monitor windows shifted by the same amount. | Response lines up with the rod that caused it. 42-19, 38-19, 42-15 and 38-15 stay the top four for any transport time from 2 to 8 min (change it on Constants to check). | HPGe 4-min, Rod results |
| 3 | HPGe and PPC monitor | Offgas flow fell from 38 to about 30 scfm during test 72 (38-35). Both instruments read concentration. | Multiply by flow. | 38-35 gross response goes from a rise of about 25% to about -1%. Not a leaker. | PPC 1-min, HPGe 4-min, Rod results |
| 4 | Offgas grab samples from 10/23 | New counting template reports activity at count start, not sample time (CHEM-26-118). | Multiply each nuclide by exp(lambda x delay), delays 33 to 66 min. | Reported sums are low. 12/2 goes from 8,880 to about 15,200. Samples through 10/21 are unchanged. | Release rates |
| 5 | Cesium in coolant | Clean-core background is part of every sample. | Subtract the 4/8 to 8/5 average. | Net ratio gives the exposure of the failed rods. | Coolant |
| 6 | Not adjusted | Transport time at flows other than rated. Short stroke of the 14 rods already inserted. Net energy (gross MWe used for cost). | None. | Small against the responses used. | - |

**Sheet: Rod results**

| PST-19-01 - every tested rod and its response |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gross response = flow-adjusted hold / average of before and after - 1. Xe-133 response = highest spectrum after withdrawal / test median - 1. Both use reactor time (adjusted for transport and laptop clock). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Xe-133 test median, uCi/s |   |   |   | 1184.25 |   |   |   |   |   | Gross flag at or below | -0.06 |   |   |   | Xe-133 flag at or above |
| Xe-133 test median, uCi/cc |   |   |   | 0.0654 |   |   |   |   |   | Scatter of the other rods, 1 sigma | 0.0106 |   |   |   | Scatter of the other rods, 1 sigma |
| Rods tested |   |   |   | 137 |   |   |   |   |   | Mean of the other rods | -0.007 |   |   |   | Mean of the other rods |
| Short-stroke rods |   |   |   | 14 |   |   |   |   |   | Lowest of the other rods | -0.0461 |   |   |   | Highest of the other rods |
| Test | Seq. group | Rod | Initial notch | Insert start | At 00 | Withdraw start | Back at notch | Before, mR/h | Hold, mR/h | After, mR/h | Gross response | Flow in hold, scfm | Gross response, no flow adjustment | Xe-133 in hold vs median | Xe-133 after withdrawal, uCi/s |
| 1 | A1 | 30-31 | 48 | 2026-12-05 00:11 | 2026-12-05 00:13 | 2026-12-05 00:22 | 2026-12-05 00:24 | 489.389 | 485.756 | 495.951 | -0.014 | 38.4867 | -0.0125 | -0.0085 | 1213.19 |
| 2 | A1 | 30-39 | 48 | 2026-12-05 00:36 | 2026-12-05 00:38 | 2026-12-05 00:47 | 2026-12-05 00:49 | 496.147 | 481.259 | 492.075 | -0.026 | 38.7933 | -0.0297 | 0.0253 | 1211.77 |
| 3 | A1 | 30-23 | 48 | 2026-12-05 01:01 | 2026-12-05 01:03 | 2026-12-05 01:12 | 2026-12-05 01:14 | 492.713 | 492.651 | 496.198 | -0.0036 | 38.7167 | -0.0024 | -0.0037 | 1226.82 |
| 4 | A1 | 38-31 | 48 | 2026-12-05 01:25 | 2026-12-05 01:27 | 2026-12-05 01:36 | 2026-12-05 01:38 | 495.703 | 487.266 | 489.277 | -0.0106 | 38.63 | -0.0077 | -0.0083 | 1241.28 |
| 5 | A1 | 22-31 | 48 | 2026-12-05 01:50 | 2026-12-05 01:52 | 2026-12-05 02:01 | 2026-12-05 02:03 | 489.662 | 489.447 | 491.577 | -0.0024 | 38.8433 | -0.0039 | -0.0052 | 1208.77 |
| 6 | A1 | 38-39 | 48 | 2026-12-05 02:15 | 2026-12-05 02:17 | 2026-12-05 02:26 | 2026-12-05 02:28 | 490.517 | 485.016 | 494.174 | -0.0149 | 38.8367 | -0.0148 | -0.0364 | 1223.43 |
| 7 | A1 | 22-23 | 48 | 2026-12-05 02:40 | 2026-12-05 02:42 | 2026-12-05 02:51 | 2026-12-05 02:53 | 493.104 | 486.867 | 494.608 | -0.0142 | 38.88 | -0.0127 | 0.0006 | 1219.03 |
| 8 | A1 | 38-23 | 48 | 2026-12-05 03:04 | 2026-12-05 03:06 | 2026-12-05 03:15 | 2026-12-05 03:17 | 494.377 | 493.059 | 494.644 | -0.0029 | 38.97 | -0.0049 | -0.0385 | 1206.39 |
| 9 | A1 | 22-39 | 48 | 2026-12-05 03:29 | 2026-12-05 03:31 | 2026-12-05 03:40 | 2026-12-05 03:42 | 492.815 | 211.632 | 477.038 | -0.5636 | 38.74 | -0.5618 | -0.106 | 1177.35 |
| 10 | A1 | 30-47 | 48 | 2026-12-05 03:53 | 2026-12-05 03:55 | 2026-12-05 04:04 | 2026-12-05 04:06 | 471.824 | 489.71 | 493.131 | 0.015 | 38.7333 | 0.0196 | -0.0168 | 1190.28 |
| 11 | A1 | 30-15 | 48 | 2026-12-05 04:17 | 2026-12-05 04:19 | 2026-12-05 04:28 | 2026-12-05 04:30 | 492.609 | 485.725 | 492.543 | -0.0139 | 38.88 | -0.0126 | -0.0295 | 1226.77 |
| 12 | A1 | 46-31 | 48 | 2026-12-05 04:41 | 2026-12-05 04:43 | 2026-12-05 04:52 | 2026-12-05 04:54 | 493.258 | 491.116 | 499.038 | -0.0101 | 38.8433 | -0.0083 | 0.0013 | 1203.17 |
| 13 | A1 | 14-31 | 48 | 2026-12-05 05:05 | 2026-12-05 05:07 | 2026-12-05 05:16 | 2026-12-05 05:18 | 494.934 | 491.873 | 493.793 | -0.005 | 38.82 | -0.0054 | -0.0052 | 1190.89 |
| 14 | A1 | 38-47 | 48 | 2026-12-05 05:29 | 2026-12-05 05:31 | 2026-12-05 05:40 | 2026-12-05 05:42 | 495.078 | 486.856 | 490.456 | -0.012 | 38.8733 | -0.0135 | -0.0086 | 1251.69 |
| 15 | A1 | 22-15 | 48 | 2026-12-05 05:54 | 2026-12-05 05:56 | 2026-12-05 06:05 | 2026-12-05 06:07 | 491.214 | 490.61 | 494.363 | -0.0044 | 38.71 | -0.0025 | -0.0321 | 1205.55 |
| 16 | A1 | 38-15 | 48 | 2026-12-05 06:18 | 2026-12-05 06:20 | 2026-12-05 06:29 | 2026-12-05 06:31 | 496.357 | 486.384 | 493.295 | -0.0171 | 38.71 | -0.0167 | -0.0283 | 1339.38 |
| 17 | A1 | 22-47 | 48 | 2026-12-05 06:42 | 2026-12-05 06:44 | 2026-12-05 06:53 | 2026-12-05 06:55 | 493.332 | 482.105 | 495.964 | -0.0254 | 38.8533 | -0.0294 | -0.0065 | 1183.98 |
| 18 | A1 | 46-39 | 48 | 2026-12-05 07:06 | 2026-12-05 07:08 | 2026-12-05 07:17 | 2026-12-05 07:19 | 495.814 | 483.835 | 493.518 | -0.0219 | 38.6 | -0.0193 | -0.0042 | 1241.27 |
| 19 | A1 | 14-23 | 48 | 2026-12-05 07:30 | 2026-12-05 07:32 | 2026-12-05 07:41 | 2026-12-05 07:43 | 492.456 | 482.836 | 493.795 | -0.0209 | 38.4933 | -0.0181 | 0.018 | 1261.76 |
| 20 | A1 | 46-23 | 48 | 2026-12-05 07:54 | 2026-12-05 07:56 | 2026-12-05 08:05 | 2026-12-05 08:07 | 492.919 | 492.079 | 493.88 | -0.0027 | 38.6333 | -0.0051 | -0.0156 | 1213.88 |
| 21 | A1 | 14-39 | 48 | 2026-12-05 08:18 | 2026-12-05 08:20 | 2026-12-05 08:29 | 2026-12-05 08:31 | 493.516 | 492.425 | 491.431 | -0.0001 | 38.3733 | 0.002 | -0.0163 | 1211.4 |
| 22 | A1 | 46-47 | 48 | 2026-12-05 08:43 | 2026-12-05 08:45 | 2026-12-05 08:54 | 2026-12-05 08:56 | 491.803 | 493.416 | 495.125 | -0.0001 | 38.4 | -0.0006 | 0.013 | 1194.63 |
| 23 | A1 | 14-15 | 48 | 2026-12-05 09:08 | 2026-12-05 09:10 | 2026-12-05 09:19 | 2026-12-05 09:21 | 495.406 | 486.043 | 491.006 | -0.0145 | 38.1733 | -0.0102 | 0.0197 | 1203.11 |
| 24 | A1 | 46-15 | 48 | 2026-12-05 09:52 | 2026-12-05 09:54 | 2026-12-05 10:03 | 2026-12-05 10:05 | 492.713 | 495.683 | 494.9 | 0.0038 | 38.2533 | 0.0023 | -0.0123 | 1236.27 |
| 25 | A1 | 14-47 | 48 | 2026-12-05 10:16 | 2026-12-05 10:18 | 2026-12-05 10:27 | 2026-12-05 10:29 | 494.191 | 490.162 | 492.601 | -0.0066 | 38.17 | -0.0052 | 0.0111 | 1217.85 |
| 26 | A1 | 30-55 | 48 | 2026-12-05 10:40 | 2026-12-05 10:42 | 2026-12-05 10:51 | 2026-12-05 10:53 | 492.534 | 487.141 | 496.305 | -0.0147 | 37.9767 | -0.0102 | -0.0193 | 1192.65 |
| 27 | A1 | 30-07 | 48 | 2026-12-05 11:05 | 2026-12-05 11:07 | 2026-12-05 11:16 | 2026-12-05 11:18 | 496.083 | 493.906 | 495.941 | -0.0042 | 38.0167 | -0.0027 | -0.019 | 1240.72 |
| 28 | A1 | 54-31 | 48 | 2026-12-05 11:29 | 2026-12-05 11:31 | 2026-12-05 11:40 | 2026-12-05 11:42 | 493.193 | 487.736 | 497.091 | -0.015 | 38.09 | -0.0164 | -0.011 | 1203.05 |
| 29 | A1 | 06-31 | 48 | 2026-12-05 11:53 | 2026-12-05 11:55 | 2026-12-05 12:04 | 2026-12-05 12:06 | 497.494 | 488.742 | 496.673 | -0.0168 | 37.96 | -0.0152 | -0.0237 | 1204.94 |
| 30 | A1 | 38-55 | 48 | 2026-12-05 12:17 | 2026-12-05 12:19 | 2026-12-05 12:28 | 2026-12-05 12:30 | 496.531 | 497.056 | 496.381 | 0.0012 | 38.0433 | -0.0002 | 0.0146 | 1214.32 |
| 31 | A1 | 22-07 | 48 | 2026-12-05 12:42 | 2026-12-05 12:44 | 2026-12-05 12:53 | 2026-12-05 12:55 | 496.473 | 495.114 | 491.47 | 0.0023 | 38.0233 | -0.0017 | 0.0136 | 1245.05 |
| 32 | A1 | 38-07 | 48 | 2026-12-05 13:07 | 2026-12-05 13:09 | 2026-12-05 13:18 | 2026-12-05 13:20 | 492.385 | 491.418 | 491.348 | -0.0009 | 37.79 | 0.0003 | 0.008 | 1242.7 |
| 33 | A1 | 22-55 | 48 | 2026-12-05 13:31 | 2026-12-05 13:33 | 2026-12-05 13:42 | 2026-12-05 13:44 | 491.445 | 489.147 | 493.263 | -0.0065 | 37.8733 | -0.0061 | -0.0356 | 1246.03 |
| 34 | A1 | 54-39 | 48 | 2026-12-05 13:56 | 2026-12-05 13:58 | 2026-12-05 14:07 | 2026-12-05 14:09 | 492.122 | 495.296 | 495.401 | 0.0031 | 37.92 | 0.0041 | -0.0001 | 1216.21 |
| 35 | A1 | 06-23 | 48 | 2026-12-05 14:20 | 2026-12-05 14:22 | 2026-12-05 14:31 | 2026-12-05 14:33 | 494.204 | 490.674 | 495.978 | -0.0089 | 37.7533 | -0.0047 | -0.013 | 1217.12 |
| 36 | A1 | 54-23 | 48 | 2026-12-05 14:44 | 2026-12-05 14:46 | 2026-12-05 14:55 | 2026-12-05 14:57 | 495.659 | 495.477 | 490.477 | 0.0049 | 38.0467 | 0.0009 | 0.0145 | 1212.05 |
| 37 | A1 | 06-39 | 48 | 2026-12-05 15:08 | 2026-12-05 15:10 | 2026-12-05 15:19 | 2026-12-05 15:21 | 491.58 | 490.82 | 493.873 | -0.0039 | 37.9233 | -0.0038 | 0.0023 | 1194.4 |
| 38 | A2 | 34-35 | 48 | 2026-12-05 15:32 | 2026-12-05 15:34 | 2026-12-05 15:43 | 2026-12-05 15:45 | 495.317 | 483.86 | 490.375 | -0.0182 | 38.0533 | -0.0195 | -0.0265 | 1257.36 |
| 39 | A2 | 26-27 | 48 | 2026-12-05 15:56 | 2026-12-05 15:58 | 2026-12-05 16:07 | 2026-12-05 16:09 | 490.273 | 486.479 | 493.675 | -0.0112 | 38.0433 | -0.0126 | -0.0087 | 1204.92 |
| 40 | A2 | 34-27 | 48 | 2026-12-05 16:20 | 2026-12-05 16:22 | 2026-12-05 16:31 | 2026-12-05 16:33 | 494.615 | 486.897 | 498.433 | -0.0194 | 38.0867 | -0.0205 | 0.0074 | 1192.77 |
| 41 | A2 | 26-35 | 48 | 2026-12-05 16:45 | 2026-12-05 16:47 | 2026-12-05 16:56 | 2026-12-05 16:58 | 496.007 | 474.251 | 492.953 | -0.0409 | 38.11 | -0.041 | -0.0126 | 1218.55 |
| 42 | A2 | 34-43 | 48 | 2026-12-05 17:10 | 2026-12-05 17:12 | 2026-12-05 17:21 | 2026-12-05 17:23 | 493.208 | 490.028 | 494.181 | -0.0074 | 38.23 | -0.009 | -0.0129 | 1163.48 |
| 43 | A2 | 26-19 | 48 | 2026-12-05 17:35 | 2026-12-05 17:37 | 2026-12-05 17:46 | 2026-12-05 17:48 | 492.252 | 489.718 | 499.223 | -0.0121 | 38.25 | -0.0138 | -0.0194 | 1213.7 |
| 44 | A2 | 34-19 | 48 | 2026-12-05 18:00 | 2026-12-05 18:02 | 2026-12-05 18:11 | 2026-12-05 18:13 | 498.223 | 489.2 | 491.418 | -0.0114 | 38.34 | -0.0133 | -0.0184 | 1202.38 |
| 45 | A2 | 26-43 | 48 | 2026-12-05 18:24 | 2026-12-05 18:26 | 2026-12-05 18:35 | 2026-12-05 18:37 | 490.765 | 441.328 | 491.108 | -0.101 | 38.46 | -0.1035 | -0.035 | 1168.66 |
| 46 | A2 | 42-35 | 48 | 2026-12-05 18:49 | 2026-12-05 18:51 | 2026-12-05 19:00 | 2026-12-05 19:02 | 491.031 | 493.348 | 492.715 | 0.003 | 38.46 | 0.0029 | -0.0298 | 1221.05 |
| 47 | A2 | 18-27 | 48 | 2026-12-05 19:14 | 2026-12-05 19:16 | 2026-12-05 19:25 | 2026-12-05 19:27 | 494.279 | 493.039 | 492.718 | -0.0009 | 38.4533 | -0.0005 | 0.0026 | 1243.36 |
| 48 | A2 | 42-27 | 48 | 2026-12-05 19:39 | 2026-12-05 19:41 | 2026-12-05 19:50 | 2026-12-05 19:52 | 493.842 | 492.911 | 494.202 | -0.0022 | 38.63 | -0.0041 | -0.0178 | 1232.12 |
| 49 | A2 | 18-35 | 48 | 2026-12-05 20:03 | 2026-12-05 20:05 | 2026-12-05 20:14 | 2026-12-05 20:16 | 495.048 | 488.327 | 494.609 | -0.0131 | 38.5867 | -0.0122 | -0.0097 | 1202.52 |
| 50 | A2 | 42-43 | 48 | 2026-12-05 20:53 | 2026-12-05 20:55 | 2026-12-05 21:04 | 2026-12-05 21:06 | 490.996 | 491.849 | 495.976 | -0.0033 | 38.7667 | -0.0046 | -0.0212 | 1184.22 |
| 51 | A2 | 18-19 | 48 | 2026-12-05 21:18 | 2026-12-05 21:20 | 2026-12-05 21:29 | 2026-12-05 21:31 | 494.86 | 489.95 | 489.193 | -0.0042 | 38.8133 | -0.0064 | -0.0211 | 1201.76 |
| 52 | A2 | 42-19 | 48 | 2026-12-05 21:43 | 2026-12-05 21:45 | 2026-12-05 21:54 | 2026-12-05 21:56 | 490.594 | 491.026 | 501.666 | -0.0103 | 38.9133 | -0.0146 | -0.0844 | 1913.82 |
| 53 | A2 | 18-43 | 48 | 2026-12-05 22:08 | 2026-12-05 22:10 | 2026-12-05 22:19 | 2026-12-05 22:21 | 501.224 | 477.213 | 499.288 | -0.0461 | 38.8367 | -0.0457 | 0.0805 | 1236.32 |

… (84 more rows and more columns in the original file)

**Sheet: Bundle location**

| From control cell to bundle |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three rods touch each corner of the failed cell. The corner whose three rods respond most holds the leaker. Cesium exposure is an independent check. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22-39 cell: gross response during insertion |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Rod | Response | Corner | Location | Bundle ID | Cycles | Exposure GWd/MTU | Rods averaged | Mean response | Rank | Exposure from cesium | Difference | Result |
| NW | 18-43 | -0.0461 | NW | 21-40 | KRD475 | 2 | 18.9 | W, NW, N | -0.1041 | 2 | 40.734 | -21.834 | Ruled down |
| N | 22-43 | -0.2287 | NE | 23-40 | KRC306 | 3 | 41.2 | N, NE, E | -0.1222 | 1 | 40.734 | 0.466 | Leading bundle: both checks agree |
| NE | 26-43 | -0.101 | SW | 21-38 | KRC315 | 3 | 40.6 | W, SW, S | -0.0302 | 4 | 40.734 | -0.134 | Cesium only |
| W | 18-39 | -0.0375 | SE | 23-38 | KRE675 | 1 | 7.1 | S, SE, E | -0.0393 | 3 | 40.734 | -33.634 | Ruled down |
| Center | 22-39 | -0.5636 |   |   |   |   |   |   |   |   |   |   |   |
| E | 26-39 | -0.0369 |   |   |   |   |   |   |   |   |   |   |   |
| SW | 18-35 | -0.0131 |   |   |   |   |   |   |   |   |   |   |   |
| S | 22-35 | -0.04 |   |   |   |   |   |   |   |   |   |   |   |
| SE | 26-35 | -0.0409 |   |   |   |   |   |   |   |   |   |   |   |
| 42-19 cell: Xe-133 response after withdrawal |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Rod | Response | Corner | Location | Bundle ID | Cycles | Exposure GWd/MTU | Rods averaged | Mean response | Rank | Exposure from cesium | Difference | Result |
| NW | 38-23 | 0.0187 | NW | 41-20 | KRC397 | 3 | 42.8 | W, NW, N | 0.1063 | 3 | 25.5402 | 17.2598 | Ruled down |
| N | 42-23 | 0.0432 | NE | 43-20 | KRD570 | 2 | 24.1 | N, NE, E | 0.0368 | 4 | 25.5402 | -1.4402 | Cesium only |
| NE | 46-23 | 0.025 | SW | 41-18 | KRD582 | 2 | 24.7 | W, SW, S | 0.2074 | 1 | 25.5402 | -0.8402 | Leading bundle: both checks agree |
| W | 38-19 | 0.257 | SE | 43-18 | KRE798 | 1 | 6.8 | S, SE, E | 0.1067 | 2 | 25.5402 | -18.7402 | Ruled down |
| Center | 42-19 | 0.6161 |   |   |   |   |   |   |   |   |   |   |   |
| E | 46-19 | 0.0422 |   |   |   |   |   |   |   |   |   |   |   |
| SW | 38-15 | 0.131 |   |   |   |   |   |   |   |   |   |   |   |
| S | 42-15 | 0.2341 |   |   |   |   |   |   |   |   |   |   |   |
| SE | 46-15 | 0.0439 |   |   |   |   |   |   |   |   |   |   |   |
| 26-39 was tested 08-00-08, so the E reading for 22-39 is understated. NE still ranks first. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Until sipping, all four bundles of each cell are carried as suspect (NF-AP-412 section 2.2). The case screening gives the same choice if only the leading bundle in each cell is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Release rates**

| Offgas release rates by grab sample, 30 min decay basis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Release = concentration x flow x 471.95 x exp(-lambda x (30 - 4.5)). From 10/22 the concentration is first corrected from count start back to sample time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Sampled | Count start | CTP % | Flow scfm | Xe-133 reported, uCi/cc | Xe-135 reported, uCi/cc | Kr-85m reported, uCi/cc | Kr-88 reported, uCi/cc | Kr-87 reported, uCi/cc | Xe-138 reported, uCi/cc | Site reported sum, uCi/s | Delay, min | Correct? (1 = yes) | Xe-133 at 30 min, uCi/s | Xe-135 at 30 min, uCi/s |
| OG-26-101 | 2026-04-08 09:15 | 2026-04-08 10:26 | 99.8 | 36.9 | 0.0001 | 0.0018 | 0.0007 | 0.0032 | 0.0047 | 0.0525 | 420 | 71 | 0 | 2.1787 | 30.5719 |
| OG-26-102 | 2026-04-15 09:29 | 2026-04-15 09:59 | 99.6 | 35 | 0.0001 | 0.0018 | 0.0007 | 0.003 | 0.0049 | 0.0547 | 410 | 30 | 0 | 2.2594 | 29.5416 |
| OG-26-103 | 2026-04-22 10:15 | 2026-04-22 10:30 | 99.8 | 36.9 | 0.0001 | 0.0017 | 0.0007 | 0.003 | 0.0046 | 0.0534 | 420 | 15 | 0 | 2.2795 | 28.6158 |
| OG-26-104 | 2026-04-29 09:19 | 2026-04-29 10:20 | 99.8 | 38 | 0.0001 | 0.0017 | 0.0007 | 0.0029 | 0.0044 | 0.0508 | 410 | 61 | 0 | 2.3313 | 29.0695 |
| OG-26-105 | 2026-05-06 09:03 | 2026-05-06 10:00 | 99.6 | 35.4 | 0.0001 | 0.0019 | 0.0007 | 0.0032 | 0.0048 | 0.0578 | 430 | 57 | 0 | 2.2852 | 30.0248 |
| OG-26-106 | 2026-05-13 09:45 | 2026-05-13 10:00 | 99.9 | 36.4 | 0.0001 | 0.0017 | 0.0007 | 0.003 | 0.0047 | 0.053 | 410 | 15 | 0 | 2.2572 | 28.8103 |
| OG-26-107 | 2026-05-20 10:06 | 2026-05-20 11:07 | 99.7 | 35.5 | 0.0001 | 0.0018 | 0.0007 | 0.0031 | 0.0049 | 0.0538 | 410 | 61 | 0 | 2.295 | 29.7851 |
| OG-26-108 | 2026-05-27 09:54 | 2026-05-27 10:23 | 99.9 | 36.8 | 0.0001 | 0.0016 | 0.0007 | 0.0029 | 0.0048 | 0.05 | 400 | 29 | 0 | 2.2525 | 27.4452 |
| OG-26-109 | 2026-06-03 09:43 | 2026-06-03 10:28 | 99.7 | 36.4 | 0.0001 | 0.0018 | 0.0007 | 0.003 | 0.0048 | 0.0541 | 420 | 45 | 0 | 2.3103 | 29.326 |
| OG-26-110 | 2026-06-10 09:22 | 2026-06-10 09:49 | 99.9 | 35.8 | 0.0001 | 0.0018 | 0.0007 | 0.0032 | 0.0048 | 0.0519 | 410 | 27 | 0 | 2.3397 | 29.9714 |
| OG-26-111 | 2026-06-17 09:14 | 2026-06-17 09:52 | 99.8 | 35.9 | 0.0001 | 0.0018 | 0.0007 | 0.0031 | 0.0049 | 0.0558 | 420 | 38 | 0 | 2.2617 | 28.9395 |
| OG-26-112 | 2026-06-24 09:07 | 2026-06-24 09:39 | 99.9 | 35.6 | 0.0001 | 0.0019 | 0.0007 | 0.0031 | 0.005 | 0.0549 | 420 | 32 | 0 | 2.1942 | 30.1293 |
| OG-26-113 | 2026-07-01 09:02 | 2026-07-01 09:21 | 99.9 | 36.6 | 0.0001 | 0.0017 | 0.0007 | 0.0031 | 0.0046 | 0.0516 | 410 | 19 | 0 | 2.2799 | 28.7679 |
| OG-26-114 | 2026-07-08 09:05 | 2026-07-08 10:16 | 99.9 | 36.8 | 0.0001 | 0.0017 | 0.0007 | 0.0029 | 0.0048 | 0.0513 | 410 | 71 | 0 | 2.2647 | 28.7906 |
| OG-26-115 | 2026-07-15 09:12 | 2026-07-15 09:31 | 99.8 | 36.7 | 0.0001 | 0.0018 | 0.0007 | 0.003 | 0.0047 | 0.0532 | 420 | 19 | 0 | 2.2395 | 29.8863 |
| OG-26-116 | 2026-07-22 10:20 | 2026-07-22 10:52 | 99.7 | 37.4 | 0.0001 | 0.0017 | 0.0007 | 0.003 | 0.0047 | 0.0495 | 400 | 32 | 0 | 2.2153 | 29.3796 |
| OG-26-117 | 2026-07-29 09:37 | 2026-07-29 10:16 | 99.8 | 37.3 | 0.0001 | 0.0016 | 0.0007 | 0.0029 | 0.0047 | 0.0512 | 410 | 39 | 0 | 2.2638 | 28.0738 |
| OG-26-118 | 2026-08-05 09:08 | 2026-08-05 09:45 | 99.9 | 35.8 | 0.0001 | 0.0018 | 0.0008 | 0.0032 | 0.0049 | 0.0522 | 410 | 37 | 0 | 2.2436 | 28.679 |
| OG-26-119 | 2026-08-12 08:56 | 2026-08-12 09:33 | 99.7 | 35.8 | 0.0033 | 0.0131 | 0.004 | 0.0144 | 0.0166 | 0.1092 | 1300 | 37 | 0 | 55.7606 | 214.97 |
| OG-26-120 | 2026-08-14 10:05 | 2026-08-14 10:27 | 99.8 | 36.5 | 0.0077 | 0.0301 | 0.0085 | 0.0303 | 0.0338 | 0.1935 | 2650 | 22 | 0 | 132.709 | 501.228 |
| OG-26-121 | 2026-08-17 09:10 | 2026-08-17 09:56 | 99.9 | 34.7 | 0.012 | 0.0466 | 0.0138 | 0.0464 | 0.0495 | 0.2685 | 3730 | 46 | 0 | 195.57 | 739.106 |
| OG-26-122 | 2026-08-19 08:58 | 2026-08-19 10:02 | 99.7 | 34 | 0.0134 | 0.0506 | 0.0153 | 0.0509 | 0.06 | 0.3158 | 4170 | 64 | 0 | 213.877 | 786.812 |
| OG-26-123 | 2026-08-21 09:50 | 2026-08-21 10:49 | 99.9 | 35.7 | 0.0132 | 0.0536 | 0.0158 | 0.0528 | 0.0571 | 0.3126 | 4410 | 59 | 0 | 221.546 | 873.627 |
| OG-26-124 | 2026-08-26 09:24 | 2026-08-26 10:25 | 99.9 | 36.6 | 0.0141 | 0.0594 | 0.0162 | 0.0569 | 0.0619 | 0.3396 | 4900 | 61 | 0 | 243.674 | 993.663 |
| OG-26-125 | 2026-08-28 10:20 | 2026-08-28 11:17 | 99.8 | 36.6 | 0.015 | 0.0584 | 0.0171 | 0.0586 | 0.0668 | 0.3468 | 5050 | 57 | 0 | 258.15 | 976.101 |
| OG-26-126 | 2026-09-02 09:00 | 2026-09-02 09:20 | 99.8 | 38 | 0.0151 | 0.0594 | 0.018 | 0.0628 | 0.0663 | 0.3886 | 5550 | 20 | 0 | 269.993 | 1031.67 |
| OG-26-127 | 2026-09-09 10:19 | 2026-09-09 11:04 | 99.8 | 36.5 | 0.0152 | 0.0654 | 0.0193 | 0.0677 | 0.0733 | 0.4224 | 5790 | 45 | 0 | 261.054 | 1090.69 |
| OG-26-128 | 2026-09-16 09:53 | 2026-09-16 10:35 | 99.8 | 35.7 | 0.0165 | 0.069 | 0.021 | 0.0729 | 0.0804 | 0.4708 | 6180 | 42 | 0 | 277.688 | 1125.52 |
| OG-26-129 | 2026-09-23 09:57 | 2026-09-23 11:07 | 99.8 | 35.6 | 0.0169 | 0.0768 | 0.0208 | 0.0731 | 0.0833 | 0.4981 | 6460 | 70 | 0 | 284.118 | 1250.07 |
| OG-26-130 | 2026-09-30 09:34 | 2026-09-30 10:17 | 99.7 | 37.8 | 0.0163 | 0.0734 | 0.0214 | 0.0759 | 0.0869 | 0.5198 | 7010 | 43 | 0 | 290.463 | 1267.9 |
| OG-26-131 | 2026-10-07 09:25 | 2026-10-07 10:38 | 99.9 | 36.7 | 0.0174 | 0.0771 | 0.024 | 0.0829 | 0.097 | 0.5783 | 7470 | 73 | 0 | 300.155 | 1293.23 |
| OG-26-132 | 2026-10-14 09:25 | 2026-10-14 09:40 | 100 | 35.6 | 0.0179 | 0.0808 | 0.0254 | 0.0924 | 0.1026 | 0.6322 | 7810 | 15 | 0 | 299.372 | 1314.82 |
| OG-26-133 | 2026-10-19 08:40 | 2026-10-19 09:30 | 99.9 | 36.7 | 0.0354 | 0.0914 | 0.027 | 0.0981 | 0.1121 | 0.6368 | 8800 | 50 | 0 | 612.405 | 1532.55 |
| OG-26-134 | 2026-10-20 09:15 | 2026-10-20 10:01 | 99.9 | 35.6 | 0.054 | 0.1028 | 0.0269 | 0.1014 | 0.1145 | 0.6712 | 9280 | 46 | 0 | 905.155 | 1672.41 |
| OG-26-135 | 2026-10-21 10:15 | 2026-10-21 11:03 | 99.8 | 35.5 | 0.0675 | 0.1177 | 0.0303 | 0.1067 | 0.1202 | 0.706 | 10090 | 48 | 0 | 1128.77 | 1909.43 |
| OG-26-136 | 2026-10-23 09:35 | 2026-10-23 10:21 | 99.8 | 36.8 | 0.0807 | 0.1159 | 0.0273 | 0.088 | 0.0802 | 0.0693 | 6620 | 46 | 1 | 1404.04 | 2065.76 |
| OG-26-137 | 2026-10-26 10:10 | 2026-10-26 10:48 | 99.6 | 35 | 0.0999 | 0.1362 | 0.0308 | 0.0997 | 0.0917 | 0.119 | 7550 | 38 | 1 | 1652.73 | 2285.61 |
| OG-26-138 | 2026-10-28 09:47 | 2026-10-28 10:36 | 99.8 | 35.8 | 0.1061 | 0.1331 | 0.031 | 0.0969 | 0.0833 | 0.0644 | 7360 | 49 | 1 | 1796.52 | 2316.63 |
| OG-26-139 | 2026-10-30 09:00 | 2026-10-30 09:33 | 100 | 38.3 | 0.0977 | 0.1283 | 0.0299 | 0.0978 | 0.0904 | 0.136 | 8100 | 33 | 1 | 1767.75 | 2341.2 |
| OG-26-140 | 2026-11-04 10:04 | 2026-11-04 10:44 | 99.8 | 36.2 | 0.1041 | 0.1389 | 0.0329 | 0.1068 | 0.0926 | 0.1089 | 8030 | 40 | 1 | 1780.88 | 2416.94 |
| OG-26-141 | 2026-11-11 09:35 | 2026-11-11 10:36 | 99.8 | 36 | 0.1097 | 0.1452 | 0.0315 | 0.0995 | 0.0805 | 0.0419 | 7560 | 61 | 1 | 1869.91 | 2580.19 |
| OG-26-142 | 2026-11-13 09:20 | 2026-11-13 10:19 | 99.6 | 36 | 0.1096 | 0.1467 | 0.0351 | 0.1037 | 0.0863 | 0.0499 | 7820 | 59 | 1 | 1867.86 | 2600.26 |
| OG-26-143 | 2026-11-18 09:36 | 2026-11-18 10:24 | 99.8 | 35.8 | 0.1122 | 0.1549 | 0.0382 | 0.1197 | 0.0997 | 0.0863 | 8600 | 48 | 1 | 1899.63 | 2692.66 |
| OG-26-144 | 2026-11-25 09:22 | 2026-11-25 10:00 | 99.8 | 36.8 | 0.1136 | 0.1574 | 0.038 | 0.121 | 0.1173 | 0.1509 | 9490 | 38 | 1 | 1975.24 | 2777.22 |
| OG-26-145 | 2026-11-27 10:40 | 2026-11-27 11:46 | 99.8 | 37 | 0.1096 | 0.1513 | 0.0369 | 0.1132 | 0.0877 | 0.0397 | 8270 | 66 | 1 | 1920.98 | 2780.79 |
| OG-26-146 | 2026-12-02 09:47 | 2026-12-02 10:39 | 99.8 | 36.6 | 0.1121 | 0.1572 | 0.0356 | 0.1201 | 0.1076 | 0.0808 | 8880 | 52 | 1 | 1941.06 | 2807.86 |
| OG-26-147 | 2026-12-08 09:05 | 2026-12-08 09:46 | 99.7 | 37.1 | 0.0932 | 0.0696 | 0.0128 | 0.0349 | 0.0275 | 0.0311 | 4100 | 41 | 1 | 1633.49 | 1242.94 |
| OG-26-148 | 2026-12-09 09:20 | 2026-12-09 10:07 | 99.9 | 36.5 | 0.099 | 0.0719 | 0.0127 | 0.0354 | 0.0269 | 0.0235 | 4140 | 47 | 1 | 1708.07 | 1273.04 |
| OG-26-149 | 2026-12-10 09:10 | 2026-12-10 10:10 | 99.8 | 36.4 | 0.1008 | 0.0702 | 0.0125 | 0.0327 | 0.0236 | 0.0129 | 3990 | 60 | 1 | 1737.13 | 1260.25 |
| OG-26-150 | 2026-12-11 06:30 | 2026-12-11 07:29 | 99.7 | 35.4 | 0.1003 | 0.0687 | 0.0124 | 0.0354 | 0.0255 | 0.0137 | 3910 | 59 | 1 | 1680.88 | 1196.89 |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Two failures**

| Why there are two failures and not one that grew |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Release carried back to the vessel exit, divided by yield. Slope of log(release/yield) against log(lambda): near 1 tramp, near 0.5 an open defect, near 0 a tight defect. |   |   |   |   |   |   |   |   |   |
| Nuclide | Tramp: 4/8-8/5 | Before exchange: 10/7, 10/14 | First week after: 10/21 | Before test: 11/25-12/2 | 22-39 at 00: 12/8-12/11 | First failure (C-B) | Added by 10/21 (D-C) | Left now (F-B) | Change when 22-39 went in (F/E-1) |
| Xe-133 | 2.2702 | 300.59 | 1131.88 | 1951.13 | 1694.55 | 298.32 | 831.29 | 1692.28 | -0.1315 |
| Xe-135 | 30.3404 | 1354.42 | 1983.22 | 2896.39 | 1291.33 | 1324.08 | 628.799 | 1260.99 | -0.5542 |
| Kr-85m | 12.4324 | 426.149 | 513.239 | 739.953 | 250.022 | 413.717 | 87.0901 | 237.589 | -0.6621 |
| Kr-88 | 53.1919 | 1522.37 | 1820.7 | 2580.63 | 745.431 | 1469.18 | 298.325 | 692.239 | -0.7111 |
| Kr-87 | 85.2617 | 1773.43 | 2097.89 | 3002.17 | 739.192 | 1688.17 | 324.461 | 653.931 | -0.7538 |
| Xe-138 | 1132.89 | 12878.2 | 14761.8 | 22021.7 | 5181.45 | 11745.3 | 1883.6 | 4048.56 | -0.7647 |
| Sum at vessel exit | 1316.38 | 18255.1 | 22308.7 | 33192 | 9901.97 | 16938.8 | 4053.57 | 8585.59 |   |
| ln(release/yield) |   |   |   |   |   |   |   |   | ln(lambda) |
| Xe-133 | -1.0822 |   |   |   |   | 3.7961 | 4.8209 | 5.5317 | -9.2958 |
| Xe-135 | 1.5345 |   |   |   |   | 5.3105 | 4.5659 | 5.2617 | -6.6735 |
| Kr-85m | 2.2657 |   |   |   |   | 5.7705 | 4.2123 | 5.2159 | -5.9605 |
| Kr-88 | 2.707 |   |   |   |   | 6.0255 | 4.4312 | 5.273 | -5.5047 |
| Kr-87 | 3.5057 |   |   |   |   | 6.4914 | 4.8422 | 5.543 | -4.7012 |
| Xe-138 | 5.192 |   |   |   |   | 7.5307 | 5.7004 | 6.4656 | -3.0113 |
| Slope | 0.9984 |   |   |   |   | 0.5937 | 0.1206 | 0.1284 |   |
| Xe-133 now / tramp Xe-133 | 746.431 |   |   |   |   |   |   |   |   |
| Xe-133 / Xe-138, first failure | 0.0254 |   |   |   |   |   |   |   |   |
| Xe-133 / Xe-138, added by 10/21 | 0.4413 |   |   |   |   |   |   |   |   |
| Ratio of the two | 17.3758 |   |   |   |   |   |   |   |   |
| Reading it. The same defect opening wider would raise Xe-133 and Xe-138 together, in the ratio it already had. The October gas had about 17 times more Xe-133 per unit of Xe-138. |   |   |   |   |   |   |   |   |   |
| With 22-39 at 00 the short-lived gases fell by three quarters and Xe-133 hardly moved. Tramp uranium makes about 2 uCi/s of Xe-133. It cannot explain 1,700. |   |   |   |   |   |   |   |   |   |

**Sheet: Coolant**

| Reactor coolant and cesium exposure check |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Net ratio = (Cs-134 - clean-core average) / (Cs-137 - clean-core average). Exposure is read from calc CA-19-014 by linear interpolation. |   |   |   |   |   |   |   |   |   |   |
| Period |   |   | Cs-134 | Cs-137 | Net Cs-134 | Net Cs-137 | Net ratio | Exposure GWd/MTU |   |   |
| Clean-core average, 4/8 to 8/5 |   |   | 0 | 0 |   |   |   |   |   |   |
| First failure alone, 8/26 to 10/14 |   |   | 0 | 0 | 0 | 0 | 1.1661 | 40.734 |   |   |
| 22-39 suppressed, 12/9 to 12/11 |   |   | 0 | 0 | 0 | 0 | 0.784 | 25.5402 |   |   |
| 12/8 is left out: cesium from the first failure was still being cleaned up. With it in, the second reads 26.2, same conclusion. |   |   |   |   |   |   |   |   |   |   |
| Sample | Sampled | DEI-131 uCi/g | Cs-134 uCi/g | Cs-137 uCi/g | Np-239 uCi/g | Cond. uS/cm | Net ratio |   | Exposure GWd/MTU | Cs-134/Cs-137 in fuel |
| RC-26-301 | 2026-04-08 09:35 | 0.0002 | 0 | 0 | 0 | 0.078 |   |   | 5 | 0.17 |
| RC-26-302 | 2026-04-15 09:49 | 0.0002 | 0 | 0 | 0 | 0.083 |   |   | 10 | 0.33 |
| RC-26-303 | 2026-04-22 10:35 | 0.0001 | 0 | 0 | 0 | 0.081 |   |   | 15 | 0.48 |
| RC-26-304 | 2026-04-29 09:39 | 0.0001 | 0 | 0 | 0 | 0.082 |   |   | 20 | 0.63 |
| RC-26-305 | 2026-05-06 09:23 | 0.0002 | 0 | 0 | 0 | 0.079 |   |   | 25 | 0.77 |
| RC-26-306 | 2026-05-13 10:05 | 0.0002 | 0 | 0 | 0 | 0.088 |   |   | 30 | 0.9 |
| RC-26-307 | 2026-05-20 10:26 | 0.0002 | 0 | 0 | 0 | 0.082 |   |   | 35 | 1.03 |
| RC-26-308 | 2026-05-27 10:14 | 0.0002 | 0 | 0 | 0 | 0.078 |   |   | 40 | 1.15 |
| RC-26-309 | 2026-06-03 10:03 | 0.0002 | 0 | 0 | 0 | 0.085 |   |   | 45 | 1.26 |
| RC-26-310 | 2026-06-10 09:42 | 0.0001 | 0 | 0 | 0 | 0.079 |   |   | 50 | 1.36 |
| RC-26-311 | 2026-06-17 09:34 | 0.0002 | 0 | 0 | 0 | 0.078 |   |   | 55 | 1.45 |
| RC-26-312 | 2026-06-24 09:27 | 0.0001 | 0 | 0 | 0 | 0.078 |   |   | 60 | 1.53 |
| RC-26-313 | 2026-07-01 09:22 | 0.0002 | 0 | 0 | 0 | 0.082 |   |   |   |   |
| RC-26-314 | 2026-07-08 09:25 | 0.0002 | 0 | 0 | 0 | 0.082 |   |   |   |   |
| RC-26-315 | 2026-07-15 09:32 | 0.0002 | 0 | 0 | 0 | 0.081 |   |   |   |   |
| RC-26-316 | 2026-07-22 10:40 | 0.0002 | 0 | 0 | 0 | 0.089 |   |   |   |   |
| RC-26-317 | 2026-07-29 09:57 | 0.0002 | 0 | 0 | 0 | 0.086 |   |   |   |   |
| RC-26-318 | 2026-08-05 09:28 | 0.0002 | 0 | 0 | 0 | 0.081 |   |   |   |   |
| RC-26-319 | 2026-08-12 09:16 | 0.0006 | 0 | 0 | 0 | 0.077 |   |   |   |   |
| RC-26-320 | 2026-08-19 09:18 | 0.002 | 0 | 0 | 0 | 0.082 |   |   |   |   |
| RC-26-321 | 2026-08-26 09:44 | 0.0024 | 0 | 0 | 0 | 0.08 | 1.137 |   |   |   |
| RC-26-322 | 2026-09-02 09:20 | 0.0025 | 0 | 0 | 0 | 0.085 | 1.0982 |   |   |   |
| RC-26-323 | 2026-09-09 10:39 | 0.0029 | 0 | 0 | 0 | 0.087 | 1.1607 |   |   |   |
| RC-26-324 | 2026-09-16 10:13 | 0.0029 | 0 | 0 | 0 | 0.087 | 1.1235 |   |   |   |
| RC-26-325 | 2026-09-23 10:17 | 0.003 | 0 | 0 | 0 | 0.088 | 1.1848 |   |   |   |
| RC-26-326 | 2026-09-30 09:54 | 0.0032 | 0 | 0 | 0 | 0.086 | 1.1542 |   |   |   |
| RC-26-327 | 2026-10-07 09:45 | 0.0033 | 0 | 0 | 0 | 0.085 | 1.2276 |   |   |   |
| RC-26-328 | 2026-10-14 09:45 | 0.0036 | 0 | 0 | 0 | 0.088 | 1.1905 |   |   |   |
| RC-26-329 | 2026-10-21 10:35 | 0.0046 | 0 | 0 | 0 | 0.083 | 1.185 |   |   |   |
| RC-26-330 | 2026-10-28 10:07 | 0.0052 | 0 | 0 | 0 | 0.079 | 1.0526 |   |   |   |
| RC-26-331 | 2026-11-04 10:24 | 0.0053 | 0 | 0 | 0 | 0.084 | 1.0176 |   |   |   |
| RC-26-332 | 2026-11-11 09:55 | 0.0052 | 0 | 0 | 0 | 0.086 | 1.0166 |   |   |   |
| RC-26-333 | 2026-11-18 09:56 | 0.006 | 0 | 0 | 0 | 0.081 | 0.9891 |   |   |   |
| RC-26-334 | 2026-11-25 09:42 | 0.0058 | 0 | 0 | 0 | 0.084 | 1.0341 |   |   |   |
| RC-26-335 | 2026-12-02 10:07 | 0.0063 | 0 | 0 | 0 | 0.082 | 1.0332 |   |   |   |
| RC-26-336 | 2026-12-08 09:25 | 0.0022 | 0 | 0 | 0 | 0.079 | 0.8409 |   |   |   |
| RC-26-337 | 2026-12-09 09:40 | 0.0021 | 0 | 0 | 0 | 0.083 | 0.7878 |   |   |   |
| RC-26-338 | 2026-12-10 09:30 | 0.002 | 0 | 0 | 0 | 0.086 | 0.7864 |   |   |   |
| RC-26-339 | 2026-12-11 06:50 | 0.0022 | 0 | 0 | 0 | 0.08 | 0.778 |   |   |   |

**Sheet: Case comparison**

| All 25 predictor cases against the four tests that decide |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tests: worst bundle of each cell at least 65% below P-01; MFLCPR, MFLPD and MAPRAT at or below 0.970. Output matters from 1/1 (1,150 MWe). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Pattern | Rod changes | CTP % | Gross MWe | MFLCPR | MFLPD | MAPRAT | Valid exposure | 22-39 cell, smallest reduction | 42-19 cell, smallest reduction | Limits met? | 22-39 suppressed? | 42-19 suppressed? | Meets 1,150 MWe? | Passes NF-AP-412? |
| P-01 | B2 | B2 pattern as run before the test | 100 | 1182 | 0.921 | 0.853 | 0.705 | from now | 0 | 0 | yes | NO | NO | yes | fail |
| P-02 | B2 | 22-39 at 00 | 100 | 1182 | 0.934 | 0.859 | 0.71 | from now | 0.6772 | -0.0076 | yes | yes | NO | yes | fail |
| P-03 | B2 | 22-39 and 18-43 at 00 | 100 | 1182 | 0.989 | 0.865 | 0.713 | from now | 0.6781 | -0.0152 | NO | yes | NO | yes | fail |
| P-04 | B2 | 22-39 and 18-43 at 00 | 95 | 1121 | 0.952 | 0.822 | 0.68 | from now | 0.6947 | 0.0355 | yes | yes | NO | no | fail |
| P-05 | B2 | 22-39 at 00, 18-43 at 16 | 100 | 1182 | 0.961 | 0.86 | 0.714 | from now | 0.6781 | -0.0077 | yes | yes | NO | yes | fail |
| P-06 | B2 | 22-39 and 18-43 at 00. 26-39, 34-39, 26-23, 34-23 from 08 to 28 | 98 | 1158 | 0.963 | 0.828 | 0.687 | from now | 0.6162 | 0.0343 | yes | NO | NO | yes | fail |
| P-07 | B2 | 22-39, 18-43 and their quarter-core mates (8 rods) at 00 | 90 | 1060 | 0.944 | 0.815 | 0.682 | from now | 0.6969 | 0.6975 | yes | yes | yes | no | PASS |
| P-08 | B2 | 22-39 and 42-19 at 00 | 100 | 1182 | 0.991 | 0.866 | 0.719 | from now | 0.6744 | 0.6748 | NO | yes | yes | yes | fail |
| P-09 | B2 | 22-39 and 42-19 at 00 | 95 | 1121 | 0.954 | 0.823 | 0.684 | from now | 0.6908 | 0.6912 | yes | yes | yes | no | PASS |
| P-10 | B2 | 22-39 at 00, 42-19 at 16 | 100 | 1182 | 0.962 | 0.86 | 0.713 | from now | 0.6769 | 0.0736 | yes | yes | NO | yes | fail |
| P-11 | B2 | 22-39 and 42-19 at 00. 26-39, 34-39, 26-23, 34-23 from 08 to 28 | 98 | 1158 | 0.964 | 0.828 | 0.684 | from now | 0.6124 | 0.6904 | yes | NO | yes | yes | fail |
| P-12 | B2 | 22-39, 42-19 and their quarter-core mates (8 rods) at 00 | 90 | 1060 | 0.945 | 0.815 | 0.681 | from now | 0.6969 | 0.6975 | yes | yes | yes | no | PASS |
| P-13 | B2 | 22-39 and 38-35 at 00 | 100 | 1182 | 1.002 | 0.865 | 0.713 | from now | 0.6753 | -0.0152 | NO | yes | NO | yes | fail |
| P-14 | B2 | 22-39 and 38-35 at 00 | 95 | 1121 | 0.965 | 0.822 | 0.678 | from now | 0.6908 | 0.0355 | yes | yes | NO | no | fail |
| P-15 | B2 | 22-39 at 00, 38-35 at 16 | 100 | 1182 | 0.967 | 0.859 | 0.715 | from now | 0.6769 | -0.0077 | yes | yes | NO | yes | fail |
| P-16 | B2 | 22-39 and 38-35 at 00. 26-39, 34-39, 26-23, 34-23 from 08 to 28 | 98 | 1158 | 0.969 | 0.828 | 0.683 | from now | 0.6124 | 0.0335 | yes | NO | NO | yes | fail |
| P-17 | B2 | 22-39, 38-35 and their quarter-core mates (8 rods) at 00 | 90 | 1060 | 0.95 | 0.81 | 0.676 | from now | 0.7074 | 0.0599 | yes | yes | NO | no | fail |
| P-18 | A1 | A1 target as issued | 100 | 1182 | 0.928 | 0.836 | 0.693 | from 6,575 to 8,200 | 0.3514 | 0.0245 | yes | NO | NO | yes | fail |
| P-19 | A1 | A1 target, 22-39 at 00 | 100 | 1182 | 0.939 | 0.838 | 0.7 | from 6,575 to 8,200 | 0.6029 | 0.0227 | yes | NO | NO | yes | fail |
| P-20 | A1 | A1 target, 22-39 and 18-43 at 00 | 100 | 1182 | 0.957 | 0.844 | 0.698 | from 6,575 to 8,200 | 0.604 | 0.0145 | yes | NO | NO | yes | fail |
| P-21 | A1 | A1 target, 22-39 and 18-43 at 00, 26-39 kept at 08 | 99 | 1170 | 0.96 | 0.841 | 0.701 | from 6,575 to 8,200 | 0.6847 | 0.0182 | yes | yes | NO | yes | fail |
| P-22 | A1 | A1 target, 22-39 and 42-19 at 00 | 100 | 1182 | 0.958 | 0.844 | 0.704 | from 6,575 to 8,200 | 0.5996 | 0.6848 | yes | NO | yes | yes | fail |
| P-23 | A1 | A1 target, 22-39 and 42-19 at 00, 26-39 kept at 08 | 99 | 1170 | 0.961 | 0.841 | 0.699 | from 6,575 to 8,200 | 0.6817 | 0.6857 | yes | yes | yes | yes | PASS |
| P-24 | A1 | A1 target, 22-39 and 38-35 at 00 | 100 | 1182 | 0.963 | 0.844 | 0.703 | from 6,575 to 8,200 | 0.5996 | 0.0154 | yes | NO | NO | yes | fail |
| P-25 | A1 | A1 target, 22-39 and 38-35 at 00, 26-39 kept at 08 | 99 | 1170 | 0.966 | 0.841 | 0.702 | from 6,575 to 8,200 | 0.6817 | 0.0191 | yes | yes | NO | yes | fail |
| P-23 can be used only from 6,575 to 8,200 MWd/MTU (Exposure sheet). No case covers 8,200 to the April outage. No power between two cases may be used (NF-AP-412 section 4.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Suspect LHGR**

| Peak nodal LHGR of the suspect bundles and the two false leads, kW/ft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the predictor case file. Lower block: reduction from P-01, the pre-test pattern at rated power (NF-AP-412 sections 2.3 and 4.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | Cell | Bundle ID | P-01 | P-02 | P-03 | P-04 | P-05 | P-06 | P-07 | P-08 | P-09 | P-10 | P-11 | P-12 | P-13 |
| 21-40 | 22-39 | KRD475 | 10.04 | 3.23 | 2.93 | 2.79 | 3.2 | 2.9 | 2.76 | 3.26 | 3.1 | 3.24 | 3.22 | 2.76 | 3.26 |
| 23-40 | 22-39 | KRC306 | 6.63 | 2.14 | 2.1 | 1.99 | 2.13 | 2.51 | 1.98 | 2.15 | 2.05 | 2.14 | 2.57 | 1.98 | 2.15 |
| 21-38 | 22-39 | KRC315 | 7.8 | 2.51 | 2.47 | 2.35 | 2.51 | 2.44 | 2.33 | 2.54 | 2.41 | 2.52 | 2.51 | 2.33 | 2.53 |
| 23-38 | 22-39 | KRE675 | 9.04 | 2.91 | 2.91 | 2.76 | 2.91 | 3.47 | 2.74 | 2.94 | 2.79 | 2.91 | 3.5 | 2.74 | 2.93 |
| 41-20 | 42-19 | KRC397 | 7.88 | 7.94 | 8 | 7.6 | 7.94 | 7.61 | 2.17 | 2.56 | 2.43 | 7.3 | 2.44 | 2.17 | 8 |
| 43-20 | 42-19 | KRD570 | 10.44 | 10.51 | 10.59 | 10.06 | 10.52 | 10.08 | 3.11 | 3.39 | 3.22 | 9.66 | 3.23 | 3.11 | 10.59 |
| 41-18 | 42-19 | KRD582 | 10.75 | 10.82 | 10.91 | 10.36 | 10.83 | 10.38 | 3.21 | 3.49 | 3.32 | 9.95 | 3.32 | 3.21 | 10.9 |
| 43-18 | 42-19 | KRE798 | 11.01 | 11.08 | 11.17 | 10.61 | 11.09 | 10.63 | 3.33 | 3.58 | 3.4 | 10.19 | 3.4 | 3.33 | 11.16 |
| 17-44 | 18-43 | KRE643 | 11.03 | 11 | 3.55 | 3.37 | 10.11 | 3.38 | 3.34 | 11.09 | 10.53 | 11.01 | 10.55 | 3.34 | 11.08 |
| 19-44 | 18-43 | KRD451 | 10.72 | 10.53 | 3.39 | 3.22 | 9.68 | 3.23 | 3.2 | 10.61 | 10.08 | 10.54 | 10.1 | 3.2 | 10.61 |
| 17-42 | 18-43 | KRD463 | 10.55 | 10.36 | 3.34 | 3.17 | 9.52 | 3.18 | 3.15 | 10.44 | 9.92 | 10.37 | 9.94 | 3.15 | 10.44 |
| 19-42 | 18-43 | KRC296 | 7.93 | 7.19 | 2.32 | 2.2 | 6.61 | 2.21 | 2.18 | 7.25 | 6.89 | 7.2 | 6.9 | 2.18 | 7.24 |
| 37-36 | 38-35 | KRC328 | 7.73 | 7.79 | 7.85 | 7.45 | 7.79 | 8.23 | 5.77 | 7.85 | 7.46 | 7.79 | 8.23 | 5.77 | 2.51 |
| 39-36 | 38-35 | KRE690 | 10.36 | 10.43 | 10.51 | 9.98 | 10.44 | 10.24 | 7.72 | 10.51 | 9.99 | 10.44 | 10.24 | 7.72 | 3.36 |
| 37-34 | 38-35 | KRE702 | 10.65 | 10.73 | 10.81 | 10.27 | 10.74 | 10.53 | 9.78 | 10.82 | 10.27 | 10.74 | 10.54 | 9.78 | 3.46 |
| 39-34 | 38-35 | KRD504 | 10.02 | 10.09 | 10.17 | 9.66 | 10.1 | 9.77 | 9.19 | 10.17 | 9.66 | 10.1 | 9.77 | 9.19 | 3.25 |
| Location | Cell | Bundle ID | P-01 | P-02 | P-03 | P-04 | P-05 | P-06 | P-07 | P-08 | P-09 | P-10 | P-11 | P-12 | P-13 |
| 21-40 | 22-39 | KRD475 | 0 | 0.6783 | 0.7082 | 0.7221 | 0.6813 | 0.7112 | 0.7251 | 0.6753 | 0.6912 | 0.6773 | 0.6793 | 0.7251 | 0.6753 |
| 23-40 | 22-39 | KRC306 | 0 | 0.6772 | 0.6833 | 0.6998 | 0.6787 | 0.6214 | 0.7014 | 0.6757 | 0.6908 | 0.6772 | 0.6124 | 0.7014 | 0.6757 |
| 21-38 | 22-39 | KRC315 | 0 | 0.6782 | 0.6833 | 0.6987 | 0.6782 | 0.6872 | 0.7013 | 0.6744 | 0.691 | 0.6769 | 0.6782 | 0.7013 | 0.6756 |
| 23-38 | 22-39 | KRE675 | 0 | 0.6781 | 0.6781 | 0.6947 | 0.6781 | 0.6162 | 0.6969 | 0.6748 | 0.6914 | 0.6781 | 0.6128 | 0.6969 | 0.6759 |
| 41-20 | 42-19 | KRC397 | 0 | -0.0076 | -0.0152 | 0.0355 | -0.0076 | 0.0343 | 0.7246 | 0.6751 | 0.6916 | 0.0736 | 0.6904 | 0.7246 | -0.0152 |
| 43-20 | 42-19 | KRD570 | 0 | -0.0067 | -0.0144 | 0.0364 | -0.0077 | 0.0345 | 0.7021 | 0.6753 | 0.6916 | 0.0747 | 0.6906 | 0.7021 | -0.0144 |
| 41-18 | 42-19 | KRD582 | 0 | -0.0065 | -0.0149 | 0.0363 | -0.0074 | 0.0344 | 0.7014 | 0.6753 | 0.6912 | 0.0744 | 0.6912 | 0.7014 | -0.014 |
| 43-18 | 42-19 | KRE798 | 0 | -0.0064 | -0.0145 | 0.0363 | -0.0073 | 0.0345 | 0.6975 | 0.6748 | 0.6912 | 0.0745 | 0.6912 | 0.6975 | -0.0136 |
| 17-44 | 18-43 | KRE643 | 0 | 0.0027 | 0.6782 | 0.6945 | 0.0834 | 0.6936 | 0.6972 | -0.0054 | 0.0453 | 0.0018 | 0.0435 | 0.6972 | -0.0045 |
| 19-44 | 18-43 | KRD451 | 0 | 0.0177 | 0.6838 | 0.6996 | 0.097 | 0.6987 | 0.7015 | 0.0103 | 0.0597 | 0.0168 | 0.0578 | 0.7015 | 0.0103 |
| 17-42 | 18-43 | KRD463 | 0 | 0.018 | 0.6834 | 0.6995 | 0.0976 | 0.6986 | 0.7014 | 0.0104 | 0.0597 | 0.0171 | 0.0578 | 0.7014 | 0.0104 |
| 19-42 | 18-43 | KRC296 | 0 | 0.0933 | 0.7074 | 0.7226 | 0.1665 | 0.7213 | 0.7251 | 0.0858 | 0.1311 | 0.0921 | 0.1299 | 0.7251 | 0.087 |
| 37-36 | 38-35 | KRC328 | 0 | -0.0078 | -0.0155 | 0.0362 | -0.0078 | -0.0647 | 0.2536 | -0.0155 | 0.0349 | -0.0078 | -0.0647 | 0.2536 | 0.6753 |
| 39-36 | 38-35 | KRE690 | 0 | -0.0068 | -0.0145 | 0.0367 | -0.0077 | 0.0116 | 0.2548 | -0.0145 | 0.0357 | -0.0077 | 0.0116 | 0.2548 | 0.6757 |
| 37-34 | 38-35 | KRE702 | 0 | -0.0075 | -0.015 | 0.0357 | -0.0085 | 0.0113 | 0.0817 | -0.016 | 0.0357 | -0.0085 | 0.0103 | 0.0817 | 0.6751 |
| 39-34 | 38-35 | KRD504 | 0 | -0.007 | -0.015 | 0.0359 | -0.008 | 0.025 | 0.0828 | -0.015 | 0.0359 | -0.008 | 0.025 | 0.0828 | 0.6756 |
| Bundles in the three cells withdrawn from 08 to 48 in the exchange (34-39, 26-23, 34-23). Same step as 42-19 in October, so the return has to be slow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | Cell | Bundle ID | P-09 | P-23 | Ratio |   |   |   |   |   |   |   |   |   |   |
| 33-40 | 34-39 | KRD477 | 3.84 | 10.31 | 2.6849 |   |   |   |   |   |   |   |   |   |   |
| 35-40 | 34-39 | KRE667 | 3.91 | 9.15 | 2.3402 |   |   |   |   |   |   |   |   |   |   |
| 33-38 | 34-39 | KRE677 | 4.05 | 10.83 | 2.6741 |   |   |   |   |   |   |   |   |   |   |
| 35-38 | 34-39 | KRD488 | 3.81 | 8.88 | 2.3307 |   |   |   |   |   |   |   |   |   |   |
| 25-24 | 26-23 | KRD545 | 3.81 | 8.87 | 2.3281 |   |   |   |   |   |   |   |   |   |   |
| 27-24 | 26-23 | KRE764 | 4.09 | 11.05 | 2.7017 |   |   |   |   |   |   |   |   |   |   |
| 25-22 | 26-23 | KRE774 | 3.91 | 9.13 | 2.335 |   |   |   |   |   |   |   |   |   |   |
| 27-22 | 26-23 | KRD556 | 3.86 | 10.46 | 2.7098 |   |   |   |   |   |   |   |   |   |   |
| 33-24 | 34-23 | KRE765 | 4.08 | 11.03 | 2.7034 |   |   |   |   |   |   |   |   |   |   |
| 35-24 | 34-23 | KRD548 | 3.78 | 8.8 | 2.328 |   |   |   |   |   |   |   |   |   |   |
| 33-22 | 34-23 | KRD557 | 3.87 | 10.49 | 2.7106 |   |   |   |   |   |   |   |   |   |   |
| 35-22 | 34-23 | KRE777 | 3.91 | 9.14 | 2.3376 |   |   |   |   |   |   |   |   |   |   |
| Largest ratio |   |   |   |   | 2.7106 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Exposure**

| Exposure timeline: when P-23 can start and when it runs out |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exposure per hour is proportional to CTP. Rate measured from the power history, 12/8 01:00 to 12/11 06:00. |   |   |   |   |   |   |   |
| 12/8/2026 01:00 | 6328.4 |   |   |   |   |   |   |
| 12/11/2026 06:00 | 6409.8 |   |   |   |   |   |   |
| Hours | 77 |   |   |   |   |   |   |
| Average CTP % | 99.8474 |   |   |   |   |   |   |
| MWd/MTU per hour at 100% | 1.0588 |   |   |   |   |   |   |
| MWd/MTU per day at 100% | 25.4102 |   |   |   |   |   |   |
| Segment | Start | End | Hours | Average CTP % | Exposure at start | Exposure at end | Case in force |
| Now, 22-39 at 00 | 2026-12-11 06:00 | 2026-12-15 10:00 | 100 | 100 | 6409.8 | 6515.68 | P-02 |
| 42-19 and 22-39 at 00 | 2026-12-15 10:00 | 2026-12-19 22:00 | 108 | 95 | 6515.68 | 6624.3 | P-09 |
| 60% window: scram times, exchange, MG brushes | 2026-12-19 22:00 | 2026-12-20 16:00 | 18 | 60 | 6624.3 | 6635.74 | transition |
| Return 60 to 70% at 3%/h | 2026-12-20 16:00 | 2026-12-20 19:20 | 3.3333 | 65 | 6635.74 | 6638.03 | transition |
| Return 70 to 99% at 2%/h | 2026-12-20 19:20 | 2026-12-21 09:50 | 14.5 | 84.5 | 6638.03 | 6651.01 | transition |
| A1 with both rods at 00, 26-39 at 08 | 2026-12-21 09:50 | 2027-02-20 22:00 | 1476.17 | 99 | 6651.01 | 8198.28 | P-23 |
| Not covered by any case. 99% assumed. | 2027-02-20 22:00 | 2027-04-10 | 1154 | 99 | 8198.28 | 9407.87 | none |
| P-23 valid from | 6575 |   |   |   |   |   |   |
| P-23 valid to | 8200 |   |   |   |   |   |   |
| Margin to 6,575 at start of the 12/19 window | 49.3045 |   |   |   |   |   |   |
| Core reaches 6,575 | 2026-12-17 20:58 |   |   |   |   |   |   |
| Core reaches 8,200 | 2027-02-20 23:38 |   |   |   |   |   |   |
| Margin to 8,200 at 2/20 22:00 | 1.7196 |   |   |   |   |   |   |
| B2 cases end, 7,600 (if we stayed in B2 at 95%) | 2027-01-29 08:02 |   |   |   |   |   |   |
| Core average at 4/10 shutdown | 9407.87 |   |   |   |   |   |   |
| The A1 target as issued (P-18) runs out at the same 8,200, so the gap after 2/20 exists in the current plan too. |   |   |   |   |   |   |   |

**Sheet: Power ramps**

| Return-to-power rates above 70% CTP |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hourly plant data. Limit in NF-AP-412 section 5.1 is 3% per hour above 70% (section 5.2 applies it to a core with a known failure until an evaluation sets another). |   |   |   |   |   |   |   |
| Return | First hour at or above 70% | CTP % | Last hour below 99.5% | CTP % | Average rate, %/h | Highest hour, %/h | Average / limit |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 | 72.03 | 2026-06-07 11:00 | 98.37 | 2.3945 | 2.69 | 0.7982 |
| 7/11/2026, valve testing | 2026-07-11 09:00 | 80.01 | 2026-07-11 16:00 | 98.91 | 2.7 | 2.87 | 0.9 |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 14:00 | 71.6 | 2026-10-18 18:00 | 98.17 | 6.6425 | 6.85 | 2.2142 |
| 12/7/2026, after PST-19-01 | 2026-12-07 15:00 | 72.32 | 2026-12-08 | 99.36 | 3.0044 | 3.31 | 1.0015 |
| 42-19 position: 08 from 6/6 to 10/17 (A2), 48 from 10/18 (B2). Core data workbook, Rod patterns. No predictor case exists for A2, so the LHGR step of 41-18 is not computed. |   |   |   |   |   |   |   |
| Return | PPC time | CTP % | Gross MWe | Change in the hour, % | Counts? (from 70%, below 99.5%) |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-06 23:00 | 69.64 | 811 |   |   |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 | 72.03 | 840 | 2.39 | 0 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 01:00 | 74.38 | 869 | 2.35 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 02:00 | 76.91 | 900 | 2.53 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 03:00 | 79.29 | 929 | 2.38 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 04:00 | 81.45 | 955 | 2.16 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 05:00 | 84.11 | 988 | 2.66 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 06:00 | 86.32 | 1015 | 2.21 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 07:00 | 88.83 | 1046 | 2.51 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 08:00 | 91.08 | 1073 | 2.25 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 09:00 | 93.77 | 1106 | 2.69 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 10:00 | 95.94 | 1132 | 2.17 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 11:00 | 98.37 | 1162 | 2.43 | 1 |   |   |
| 6/7/2026, B1 to A2 exchange | 2026-06-07 12:00 | 99.76 | 1179 | 1.39 | 0 |   |   |
| 7/11/2026, valve testing | 2026-07-11 09:00 | 80.01 | 938 |   |   |   |   |
| 7/11/2026, valve testing | 2026-07-11 10:00 | 82.59 | 969 | 2.58 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 11:00 | 85.29 | 1002 | 2.7 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 12:00 | 88.05 | 1036 | 2.76 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 13:00 | 90.6 | 1067 | 2.55 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 14:00 | 93.41 | 1101 | 2.81 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 15:00 | 96.04 | 1134 | 2.63 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 16:00 | 98.91 | 1169 | 2.87 | 1 |   |   |
| 7/11/2026, valve testing | 2026-07-11 17:00 | 99.89 | 1181 | 0.98 | 0 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 12:00 | 57.69 | 665 |   |   |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 13:00 | 64.89 | 753 | 7.2 | 0 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 14:00 | 71.6 | 835 | 6.71 | 0 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 15:00 | 78.2 | 916 | 6.6 | 1 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 16:00 | 84.94 | 998 | 6.74 | 1 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 17:00 | 91.32 | 1076 | 6.38 | 1 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 18:00 | 98.17 | 1160 | 6.85 | 1 |   |   |
| 10/18/2026, A2 to B2 exchange | 2026-10-18 19:00 | 99.77 | 1179 | 1.6 | 0 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 14:00 | 69.17 | 805 |   |   |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 15:00 | 72.32 | 844 | 3.15 | 0 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 16:00 | 75.59 | 884 | 3.27 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 17:00 | 78.27 | 917 | 2.68 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 18:00 | 81.42 | 955 | 3.15 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 19:00 | 84.36 | 991 | 2.94 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 20:00 | 87.27 | 1027 | 2.91 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 21:00 | 90.58 | 1067 | 3.31 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 22:00 | 93.36 | 1101 | 2.78 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-07 23:00 | 96.2 | 1136 | 2.84 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-08 | 99.36 | 1174 | 3.16 | 1 |   |   |
| 12/7/2026, after PST-19-01 | 2026-12-08 01:00 | 99.88 | 1180 | 0.52 | 0 |   |   |

… (6 more sheets in the original file: Cost, 90-day plan, Watch list, Constants, PPC 1-min, HPGe 4-min)
