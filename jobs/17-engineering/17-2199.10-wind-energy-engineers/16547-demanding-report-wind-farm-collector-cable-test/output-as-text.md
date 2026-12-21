# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBW\_Collector\_System\_Test\_Report.docx

[Open the file](output/CBW_Collector_System_Test_Report.docx) · Word document, 377 KB

**Owner's Collector System Test Report**

Cottonwood Breaks Wind Energy Center, Ellis County, Oklahoma

**To** Keith Alexander, Vice President of Generation

**From** Victoria Yazzie, P.E., Manager, Wind Engineering

**Copy** Maria Bradley, Project Manager

**Date** January 23, 2026

**Reference** Contract RH-2024-0417-C03; specification CBW-TS-34-07 Rev 2; transmittal SLC‑T‑0088

#### 1. Recommendation

**We recommend that you release 19 of the 48 turbines, 85.5 MW, for energization on February 2.** The records do not support the release of all eight circuits, which Sandhill Line & Cable has requested. Of the 50 cable sections, 36 are accepted and 14 are not.

Twelve of the 14 sections need only a correct or complete test. The other two have a defect that a splice crew must repair, and no splice crew is available before February 9. If we use the four test days that Sandhill has offered, and every retest passes, **40 turbines, 180 MW, can be energized on February 2** (Figure 1).

Table 1. Turbines and megawatts by stage

| **Stage**                                        | **Turbines** | **MW**    | **Which turbines**                   |
|--------------------------------------------------|--------------|-----------|--------------------------------------|
| February 2, on the records held today            | 19           | 85.5      | T01-T06, T19-T27, T31, T32, T43, T44 |
| Added by the January 26-29 retests, if all pass  | 21           | 94.5      | T07-T18, T33, T34, T37-T42, T45      |
| **Available on February 2, if all retests pass** | **40**       | **180.0** | All except the eight below           |
| After February 2                                 | 8            | 36.0      | T28-T30, T35, T36, T46-T48           |

We ask you to decide three things:

1.  Release the 19 turbines in the first row for February 2, subject to the conditions in Section 7.

2.  Approve use of the four test days. They are contract standby time, and Sandhill will make no charge. Sandhill needs our list of sections by noon today. We will send you a signed supplement on Friday, January 30, listing the added turbines whose sections passed, for your release.

3.  Hold the remaining eight turbines until the work in Section 6 is done and accepted.

#### 2. How the cable was judged

Each section is a three-phase cable run between two points on the one-line diagram. Each phase is tested alone. A turbine may be released only when **every** section between it and the substation has been accepted for the first four tests in Table 2 (specification 2.1). A jacket failure must be repaired before Substantial Completion, but it does not prevent energization (specification 2.2).

Table 2. Tests and limits

| **Test**                      | **What it tells us**                                                                     | **Limit**                                                                                     |
|-------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **Withstand (3.4)**           | Whether the insulation, joints and ends hold well above working voltage                  | 44 kV rms for 360 voltage cycles: 60 minutes at 0.1 Hz, longer at a lower frequency           |
| **Tan delta (3.5)**           | Insulation condition. High, rising or unsteady values point to moisture or a poor joint. | At 20 kV rms: mean 1.5, standard deviation 0.10. Rise from 10 to 30 kV rms: 1.0. (All x 10⁻³) |
| **Neutral resistance (3.6)**  | Whether the copper neutral wires are continuous and well joined                          | Each phase no more than 10% above the calculated value, corrected to 25 C                     |
| **Phasing, continuity (3.8)** | Whether each conductor is continuous and correctly tagged                                | Correct at both ends                                                                          |
| **Jacket (3.7)**              | Whether the outer covering is intact                                                     | 5 kV dc for one minute, leakage no more than 0.5 mA per 1,000 ft                              |

Test voltages are in kV rms, the usual measure of alternating voltage. Some instruments display the peak of the wave, which is 1.414 times higher. The difference matters in Section 3.1.

(picture: One-line map of the eight circuits showing which turbines are released today, which are added if the retests pass, and which remain after February 2)

Figure 1. Release status of each turbine and cable section

#### 3. Results

Thirty-six sections are accepted. Table 3 lists the 14 that are not. Appendix A gives the results for all 50. Phasing and continuity passed on every section. All but one of the 150 jackets passed.

Table 3. Sections not accepted

| **Section**                                                       | **Phases** | **Reason**                                                                                                      | **What clears it**        |
|-------------------------------------------------------------------|------------|-----------------------------------------------------------------------------------------------------------------|---------------------------|
| **C6-05, C6-06, C7-01, C7-02, C7-05, C7-06, C8-03, C8-05, C8-06** | All        | Rental set read kV peak, so the cable was tested at 31 kV rms, not 44. Tan delta was also taken at low voltage. | Retest                    |
| **C2-01**                                                         | All        | Held for 180 cycles. 360 are required.                                                                          | Retest, 120-minute holds  |
| **C3-01**                                                         | B          | Only 5,530 ft of 9,480 ft was connected during the test.                                                        | Retest B phase            |
| **C6-03**                                                         | All        | Cable was cut and jointed after the tests. The new joints have had no high-voltage test.                        | Retest                    |
| **C5-04**                                                         | A          | Tan delta standard deviation is 0.152. The limit is 0.10.                                                       | Joint repair, then retest |
| **C8-04**                                                         | B          | Neutral resistance is 17.9% above calculated. The limit is 10%.                                                 | Joint repair, then retest |

##### 3.1 Nine sections tested at the wrong voltage

On January 12 Sandhill replaced a failed test set with rental set HX62-0408. The crew used "the same 44 kV hold we used on the 60A sets" (daily report DFR-029). The 60A sets display kV rms. The rental set's calibration certificate states that it displays kV peak. Its 44 kV peak is 31.1 kV rms, about 71% of the required voltage. It should have been set to 62.

The recorded current confirms this. For a known cable and frequency, current is proportional to voltage. On every phase tested with the 60A sets, the current matches the displayed voltage. On all 27 phases tested with the rental set, the current is 71% of that value, which is the ratio of rms to peak.

The tan delta steps were low by the same ratio, at about 7, 14 and 21 kV rms in place of 10, 20 and 30. These readings were low and steady, so we have no sign of a defect. They still do not show that the cable meets the specification. Section C1-03 shows why: its C phase passed tan delta on November 25, and then broke down 17 minutes into the 44 kV hold.

##### 3.2 C2-01: hold too short

This section is too long for the test set at 0.1 Hz, so Sandhill correctly lowered the frequency to 0.05 Hz. At half the frequency the hold must double to 120 minutes. All three phases were held for 60 minutes and received half the required cycles. Sandhill held the two similar sections, C1-01 and C5-01, for the full 120 minutes. An added hour will not complete the test, because an interrupted hold starts again from zero (3.4c). C2-01 carries all six turbines on circuit C2.

##### 3.3 C3-01: part of B phase not tested

C3-01 runs through junction cabinet JB3. On December 17 the A and C phases measured 0.90 microfarad, as expected for 9,480 ft. The B phase measured 0.52, which is 58% of that and matches the 5,530 ft from the substation to JB3. Daily report DFR-020 records that the B-phase elbow at JB3 was seated on December 18, the day after the test. The B-phase cable from JB3 to T13, with its joint and ends, has had no high-voltage test. A and C passed. C3-01 carries all six turbines on circuit C3.

##### 3.4 C6-03: cut and repaired after the test

C6-03 passed on December 11. On January 8 another contractor's ripper cut all three phases. Sandhill made one joint on each phase on January 9, and the neutral and jacket tests on January 12 were good. No tan delta or withstand test has been made since the repair. Sandhill's summary reports the December 11 result.

##### 3.5 C5-04: unstable tan delta on A phase

The A-phase reading climbed steadily at 20 and 30 kV (Figure 2). Its mean and rise are inside the limits, but its standard deviation, 0.152, is not. The highest on any other phase is 0.037. Sandhill's summary averages the three phases, which hides it.

(picture: Line chart: phase A climbs from 0.82 to 1.72 over the three voltage steps while phases B and C stay level)

Figure 2. Tan delta readings on C5-04, December 4, 2025

A steady climb under voltage usually points to moisture in a joint or end. The crew had dried the ends and fitted guard rings before the test, so surface moisture is unlikely. The A-phase joint, SP-131 at 2,071 ft, was made in rain at 94% relative humidity, the highest in the log. It is the probable cause, but this is not proven. The phase did hold 44 kV for 60 minutes. That does not remove the tan delta requirement.

##### 3.6 C8-04: high neutral resistance on B phase

Neutral resistance is measured on pairs of phases. Solving the three pairs for each phase gives A +0.2%, **B +17.9%** and C +0.5% against the calculated value at 25 C. Sandhill reported the worst pair, +2.4% before temperature correction. A pair averages a good phase with a bad one, and the specification sets the limit for each phase. The B-phase joint, SP-170 at 2,006 ft, is logged with a split bolt in place of the crimp used on A and C. That connection is the probable cause.

##### 3.7 Accepted sections that need comment

- **C4-04: accepted. No excavation is needed.** Sandhill's high reading comes from the length used in the calculation, not from the joints. The cable schedule shows 3,260 ft. The footage marks on the cable give 3,851 ft, and the measured capacitance agrees within 2%. Daily report DFR-003 records that the trench was routed around a gas line crossing. On the correct length, all three phases are within 1% of the calculated value.

- **C4-05: accepted for energization, with the B-phase jacket open.** The jacket would not hold above 1.7 kV. The phase passed all four tests required for release.

- **C1-03: accepted.** The C phase broke down on November 25, was repaired on December 2, and then passed every test.

- **C6-01: accepted.** The log shows split bolts in two C-phase neutral joints, SP-142 and SP-145. The measured neutral is sound today. Because the same connector appears at the C8-04 fault, Sandhill should explain or replace them.

#### 4. Turbines for February 2 on today's records

Table 4. Release by circuit, on the records held today

| **Circuit** | **Released** | **Turbines** | **MW**   | **Held by**                                                |
|-------------|--------------|--------------|----------|------------------------------------------------------------|
| **C1**      | T01-T06      | 6            | 27.0     | None                                                       |
| **C2**      | None         | 0            | 0.0      | C2-01 holds T07-T12                                        |
| **C3**      | None         | 0            | 0.0      | C3-01 holds T13-T18                                        |
| **C4**      | T19-T24      | 6            | 27.0     | None                                                       |
| **C5**      | T25-T27      | 3            | 13.5     | C5-04 holds T28-T30                                        |
| **C6**      | T31, T32     | 2            | 9.0      | C6-03 holds T33-T36; C6-05 and C6-06 also hold T35 and T36 |
| **C7**      | None         | 0            | 0.0      | C7-01 holds T37-T42; C7-02, C7-05 and C7-06 also open      |
| **C8**      | T43, T44     | 2            | 9.0      | C8-03 holds T45-T48; C8-04, C8-05 and C8-06 also open      |
| **Total**   | ** **        | **19**       | **85.5** | **29 turbines, 130.5 MW, held**                            |

The feeders are radial with no ties, so an accepted section beyond one that is not accepted cannot be energized.

#### 5. Use of the four test days

We should use all four days. Sandhill will have one test set, 60A-1127, which reads kV rms. The limit is 11 hours on test per day. Each phase takes 45 minutes plus the hold, and a section must be finished on the day it is started. A full section therefore takes 5.25 hours at 0.1 Hz, and C2-01 takes 8.25 hours at 0.05 Hz.

Table 5. Test plan, January 26 to 29, in order of work

[TABLE]

**Why these sections.** We compared every combination that fits in the four days. With C5-04 set aside, 40 turbines is the most that can be reached. Testing C6-05 in place of C8-03 gives the same total, but T35 would then also depend on C6-03 passing. C3-01 goes first because 1.75 hours of testing clears six turbines.

**Why not C5-04.** A passing retest of its A phase would add three turbines in place of T45, or 42 in all. We do not recommend it. The phase failed with dried ends and guard rings fitted, and nothing has been corrected since. The climb in its readings needs a repair, not a second reading. C8-04 cannot be cleared by a test at all, so testing C8-05 or C8-06 now would release nothing.

**If a test fails.** No splice crew can come before February 9, so a section that fails will hold its turbines past February 2. Each day has only 0.5 to 1 hour to spare. If C7-01 fails, C7 drops out and Thursday should go to C6-05 and C6-06, which would add T35 and T36 if C6-03 has passed.

**For each retest,** Sandhill should record the display units and compare capacitance and current with the expected values in the workbook before starting the hold. This would have caught both the rental set error and the open elbow on C3-01. Sandhill should send the exports at the end of each day. Monday and Tuesday also need the substation riser bays for C2, C3 and C7, so Red Hills must keep other contractors clear of them.

#### 6. What remains after February 2

Table 6. Work remaining if all January retests pass

[TABLE]

The remaining tests need about 24.5 hours, or three test days. They could be finished in the week of February 9 if both joints are repaired early that week. Sandhill has not confirmed those dates. Any section that fails in January joins this list.

#### 7. Conditions for energizing on February 2

- **Isolation.** Sandhill is to disconnect, park and ground each cable that is not released, at the end nearest the substation (2.3). If all retests pass, the points are T27 (C5-04), T34 (C6-05) and T45 (C8-04). On today's records they are the substation ends of C2-01, C3-01 and C7-01, and T27, T32 and T44.

- **Parking stands.** Three points with three phases need nine stands. Sandhill counted six spares on December 15 (DFR-017) and should confirm that it has enough.

- **Surge arresters.** The one-line diagram places arresters at the substation and at the last turbine on each feeder or branch. Circuits C5, C6 and C8 will end short of their last turbines. Harmon Tilley Engineers should confirm by January 30 whether temporary arresters are needed at those ends.

#### 8. Reply to Sandhill

Table 7. Answers to transmittal SLC-T-0088 and the email of January 19

| **Sandhill's request or proposal**                                    | **Our answer**                                                                                                            | **Basis**              |
|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------|
| Release C1 through C8 for February 2                                  | **In part.** 19 turbines now, up to 40 with the retests.                                                                  | Sections 3 to 5        |
| Accept milestone M-6, Collector Testing Complete                      | **No.** Fourteen sections are not accepted. Submit again when all 50 are.                                                 | Section 3              |
| Excavate C4-04 and remake three neutral connections, as extra work    | **No.** Do not excavate. No extra is approved. The neutral meets the specification. Correct the as-built length.          | Section 3.7            |
| Leave the C4-05 B-phase jacket as it is                               | **No.** It may be energized, but the jacket must be repaired and retested before Substantial Completion.                  | Specification 2.2, 3.7 |
| Use the test crew January 26 to 29; section list due noon, January 23 | **Yes, all four days.** C3-01 (B phase), C2-01, C7-01, C7-02, C6-03, C8-03, C7-05, C7-06, in that order.                  | Section 5              |
| Open the C4-04 joint pit on February 9                                | **Use the splice crew elsewhere:** joints SP-131 on C5-04 (A phase) and SP-170 on C8-04 (B phase), then the C4-05 jacket. | Section 6              |

Three statements in the summary should be corrected in the next issue. Not all 150 phases held 44 kV rms for the required cycles. Tan delta is not within the limits on every section. Neutral resistance should be reported by phase, corrected to 25 C.

#### 9. Basis and assumptions

- The specification takes its withstand level from IEEE Std 400.2-2013 without stating the figure. We used 44 kV rms (62 kV peak), the acceptance level for 35 kV class cable. Sandhill's 44 kV target and the rated output on the 60A certificates agree with it.

- The specification does not say which tests follow a joint repair. We require all of them on the repaired phase, because a new joint needs the same proof as the original.

- Megawatts are turbine ratings, 4.5 MW each. This report covers the collector cables only. Turbine, transformer, fiber and substation tests are outside it.

- We reviewed Sandhill's records. We did not witness the tests. The calculations are in the workbook issued with this report.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Victoria Yazzie, P.E., Manager, Wind Engineering

Red Hills Generation & Transmission Cooperative, Inc.

#### Appendix A. Results by section

Each figure is the worst of the three phases, including phases whose test is not valid. The workbook gives the results phase by phase. Tan delta figures are in units of 10⁻³; limits are mean 1.5, rise 1.0, standard deviation 0.10. Neutral is the difference from the calculated value at 25 C; the limit is +10%. Phasing passed on every section. "Not valid" means the readings were taken at the wrong voltage, or do not cover the cable now installed.

Table A-1. Section-by-section results

| **Section** | **From-to** | **Length (ft)** | **Withstand date** | **kV rms / cycles** | **Withstand result** | **Tan delta mean** | **Tan delta rise** | **Std. dev.** | **Tan delta result** | **Neutral vs calc.** | **Neutral result** | **Jacket** | **Result**       | **Reason or note**                |
|-------------|-------------|-----------------|--------------------|---------------------|----------------------|--------------------|--------------------|---------------|----------------------|----------------------|--------------------|------------|------------------|-----------------------------------|
| **C1-01**   | SUB-T01     | 12,400          | 11/18/25           | 44 / 360            | Pass                 | 0.84               | 0.14               | 0.016         | Pass                 | +0.1%                | Pass               | Pass       | Accepted         |                                   |
| **C1-02**   | T01-T02     | 1,940           | 11/19/25           | 44 / 360            | Pass                 | 0.77               | 0.14               | 0.021         | Pass                 | 0.0%                 | Pass               | Pass       | Accepted         |                                   |
| **C1-03**   | T02-T03     | 2,260           | 12/04/25           | 44 / 360            | Pass                 | 0.73               | 0.16               | 0.030         | Pass                 | +0.3%                | Pass               | Pass       | Accepted         | Passed after December 2 repair    |
| **C1-04**   | T03-T04     | 1,880           | 11/20/25           | 44 / 360            | Pass                 | 0.78               | 0.16               | 0.021         | Pass                 | +1.5%                | Pass               | Pass       | Accepted         |                                   |
| **C1-05**   | T04-T05     | 2,050           | 11/20/25           | 44 / 360            | Pass                 | 0.80               | 0.14               | 0.023         | Pass                 | +0.6%                | Pass               | Pass       | Accepted         |                                   |
| **C1-06**   | T05-T06     | 2,310           | 11/24/25           | 44 / 360            | Pass                 | 0.70               | 0.15               | 0.029         | Pass                 | 0.0%                 | Pass               | Pass       | Accepted         |                                   |
| **C2-01**   | SUB-JB2     | 14,150          | 12/08/25           | 44 / 180            | Not met              | 0.80               | 0.16               | 0.024         | Pass                 | +0.5%                | Pass               | Pass       | **Not accepted** | 180 cycles; 360 needed            |
| **C2-02**   | JB2-T07     | 2,480           | 12/09/25           | 44 / 360            | Pass                 | 0.79               | 0.15               | 0.021         | Pass                 | +0.9%                | Pass               | Pass       | Accepted         |                                   |
| **C2-03**   | T07-T08     | 1,910           | 12/09/25           | 44 / 360            | Pass                 | 0.83               | 0.15               | 0.029         | Pass                 | +1.3%                | Pass               | Pass       | Accepted         |                                   |
| **C2-04**   | T08-T09     | 2,140           | 12/10/25           | 44 / 360            | Pass                 | 0.74               | 0.14               | 0.016         | Pass                 | +1.0%                | Pass               | Pass       | Accepted         |                                   |
| **C2-05**   | JB2-T10     | 3,060           | 12/12/25           | 44 / 360            | Pass                 | 0.69               | 0.14               | 0.027         | Pass                 | +0.6%                | Pass               | Pass       | Accepted         |                                   |
| **C2-06**   | T10-T11     | 1,870           | 12/12/25           | 44 / 360            | Pass                 | 1.02               | 0.16               | 0.031         | Pass                 | +0.1%                | Pass               | Pass       | Accepted         |                                   |
| **C2-07**   | T11-T12     | 2,220           | 12/15/25           | 44 / 360            | Pass                 | 0.76               | 0.14               | 0.014         | Pass                 | +1.0%                | Pass               | Pass       | Accepted         |                                   |
| **C3-01**   | SUB-T13     | 9,480           | 12/17/25           | 44 / 360            | Not met              | 0.65               | 0.14               | 0.017         | Not valid            | +0.9%                | Pass               | Pass       | **Not accepted** | B phase: JB3-T13 not connected    |
| **C3-02**   | T13-T14     | 1,985           | 12/18/25           | 44 / 360            | Pass                 | 0.79               | 0.17               | 0.018         | Pass                 | -0.3%                | Pass               | Pass       | Accepted         |                                   |
| **C3-03**   | T14-T15     | 2,115           | 12/19/25           | 44 / 360            | Pass                 | 0.83               | 0.15               | 0.019         | Pass                 | +0.4%                | Pass               | Pass       | Accepted         |                                   |
| **C3-04**   | T15-T16     | 2,640           | 12/19/25           | 44 / 360            | Pass                 | 0.70               | 0.17               | 0.013         | Pass                 | +0.1%                | Pass               | Pass       | Accepted         |                                   |
| **C3-05**   | T16-T17     | 1,890           | 12/22/25           | 44 / 360            | Pass                 | 0.77               | 0.15               | 0.030         | Pass                 | +0.4%                | Pass               | Pass       | Accepted         |                                   |
| **C3-06**   | T17-T18     | 3,420           | 12/23/25           | 44 / 360            | Pass                 | 0.70               | 0.16               | 0.008         | Pass                 | +0.8%                | Pass               | Pass       | Accepted         |                                   |
| **C4-01**   | SUB-T19     | 6,900           | 12/01/25           | 44 / 360            | Pass                 | 0.83               | 0.10               | 0.016         | Pass                 | +0.3%                | Pass               | Pass       | Accepted         |                                   |
| **C4-02**   | T19-T20     | 2,020           | 12/02/25           | 44 / 360            | Pass                 | 0.83               | 0.17               | 0.023         | Pass                 | +1.6%                | Pass               | Pass       | Accepted         | B hold restarted and completed    |
| **C4-03**   | T20-T21     | 1,960           | 12/03/25           | 44 / 360            | Pass                 | 0.81               | 0.16               | 0.010         | Pass                 | +1.0%                | Pass               | Pass       | Accepted         |                                   |
| **C4-04**   | T21-T22     | 3,851           | 12/03/25           | 44 / 360            | Pass                 | 0.83               | 0.14               | 0.024         | Pass                 | +0.5%                | Pass               | Pass       | Accepted         | Length corrected from 3,260 ft    |
| **C4-05**   | T22-T23     | 2,110           | 12/04/25           | 44 / 360            | Pass                 | 0.77               | 0.13               | 0.026         | Pass                 | +0.4%                | Pass               | **B fail** | Accepted         | B-phase jacket to be repaired     |
| **C4-06**   | T23-T24     | 2,275           | 12/05/25           | 44 / 360            | Pass                 | 0.82               | 0.10               | 0.023         | Pass                 | +0.7%                | Pass               | Pass       | Accepted         |                                   |
| **C5-01**   | SUB-T25     | 11,900          | 12/01/25           | 44 / 360            | Pass                 | 0.82               | 0.14               | 0.037         | Pass                 | +1.0%                | Pass               | Pass       | Accepted         |                                   |
| **C5-02**   | T25-T26     | 2,075           | 12/02/25           | 44 / 360            | Pass                 | 0.75               | 0.14               | 0.026         | Pass                 | 0.0%                 | Pass               | Pass       | Accepted         |                                   |
| **C5-03**   | T26-T27     | 2,350           | 12/03/25           | 44 / 360            | Pass                 | 0.84               | 0.17               | 0.019         | Pass                 | +0.1%                | Pass               | Pass       | Accepted         |                                   |
| **C5-04**   | T27-T28     | 3,980           | 12/04/25           | 44 / 360            | Pass                 | 1.10               | 0.65               | 0.152         | **Fail**             | +1.0%                | Pass               | Pass       | **Not accepted** | A phase: std. dev. over the limit |
| **C5-05**   | T28-T29     | 1,925           | 12/05/25           | 44 / 360            | Pass                 | 0.73               | 0.14               | 0.015         | Pass                 | +0.8%                | Pass               | Pass       | Accepted         |                                   |
| **C5-06**   | T29-T30     | 2,180           | 12/08/25           | 44 / 360            | Pass                 | 0.82               | 0.15               | 0.018         | Pass                 | +1.3%                | Pass               | Pass       | Accepted         |                                   |
| **C6-01**   | SUB-T31     | 8,300           | 12/09/25           | 44 / 360            | Pass                 | 0.78               | 0.15               | 0.022         | Pass                 | -0.1%                | Pass               | Pass       | Accepted         | Split bolts in two C joints       |
| **C6-02**   | T31-T32     | 1,890           | 12/10/25           | 44 / 360            | Pass                 | 0.67               | 0.16               | 0.019         | Pass                 | +0.7%                | Pass               | Pass       | Accepted         |                                   |
| **C6-03**   | T32-T33     | 2,730           | 12/11/25           | 44 / 360            | Not met              | 0.81               | 0.16               | 0.031         | Not valid            | +1.1%                | Pass               | Pass       | **Not accepted** | January 9 joints not tested       |
| **C6-04**   | T33-T34     | 2,045           | 12/12/25           | 44 / 360            | Pass                 | 0.82               | 0.13               | 0.019         | Pass                 | +1.4%                | Pass               | Pass       | Accepted         |                                   |
| **C6-05**   | T34-T35     | 2,390           | 01/14/26           | 31 / 360            | Not met              | 0.73               | 0.07               | 0.024         | Not valid            | +0.1%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C6-06**   | T35-T36     | 1,975           | 01/15/26           | 31 / 360            | Not met              | 0.76               | 0.15               | 0.023         | Not valid            | +0.9%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C7-01**   | SUB-JB7     | 7,750           | 01/12/26           | 31 / 360            | Not met              | 0.73               | 0.12               | 0.023         | Not valid            | +0.6%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C7-02**   | JB7-T37     | 2,860           | 01/13/26           | 31 / 360            | Not met              | 0.70               | 0.12               | 0.033         | Not valid            | +0.5%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C7-03**   | T37-T38     | 1,930           | 01/05/26           | 44 / 360            | Pass                 | 0.73               | 0.11               | 0.027         | Pass                 | +1.1%                | Pass               | Pass       | Accepted         |                                   |
| **C7-04**   | T38-T39     | 2,085           | 01/05/26           | 44 / 360            | Pass                 | 1.05               | 0.15               | 0.020         | Pass                 | 0.0%                 | Pass               | Pass       | Accepted         |                                   |
| **C7-05**   | JB7-T40     | 3,310           | 01/13/26           | 31 / 360            | Not met              | 0.78               | 0.13               | 0.029         | Not valid            | +0.1%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C7-06**   | T40-T41     | 2,005           | 01/14/26           | 31 / 360            | Not met              | 0.74               | 0.14               | 0.017         | Not valid            | +0.5%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C7-07**   | T41-T42     | 2,440           | 01/06/26           | 44 / 360            | Pass                 | 0.76               | 0.18               | 0.024         | Pass                 | +0.2%                | Pass               | Pass       | Accepted         |                                   |
| **C8-01**   | SUB-T43     | 9,900           | 01/07/26           | 44 / 360            | Pass                 | 0.80               | 0.14               | 0.014         | Pass                 | +0.4%                | Pass               | Pass       | Accepted         |                                   |
| **C8-02**   | T43-T44     | 2,160           | 01/08/26           | 44 / 360            | Pass                 | 0.80               | 0.15               | 0.030         | Pass                 | +1.2%                | Pass               | Pass       | Accepted         |                                   |
| **C8-03**   | T44-T45     | 1,995           | 01/15/26           | 31 / 360            | Not met              | 0.67               | 0.11               | 0.023         | Not valid            | +0.7%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C8-04**   | T45-T46     | 3,870           | 01/06/26           | 44 / 360            | Pass                 | 0.74               | 0.16               | 0.013         | Pass                 | +17.9%               | **Fail**           | Pass       | **Not accepted** | B phase: neutral over the limit   |
| **C8-05**   | T46-T47     | 2,030           | 01/16/26           | 31 / 360            | Not met              | 0.74               | 0.12               | 0.013         | Not valid            | +0.6%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |
| **C8-06**   | T47-T48     | 2,265           | 01/16/26           | 31 / 360            | Not met              | 0.77               | 0.11               | 0.033         | Not valid            | +1.0%                | Pass               | Pass       | **Not accepted** | Tested at 31 kV rms, not 44       |

#### Appendix B. Records reviewed

- Specification CBW-TS-34-07 Rev 2, June 12, 2025; one-line diagram CB-E-201 Rev C, August 29, 2025

- As-built cable schedule and reel pull record Rev B, November 14, 2025; Halvorsen HC-35-WF cable data sheet, Issue 11

- Instrument exports: withstand log and tan delta readings; calibration certificates AM-25-3318, AM-25-3319 and NT-118-2025

- Neutral, jacket and phasing tests; splice and termination log; daily field reports DFR-001 to DFR-033

- Sandhill transmittal SLC-T-0088 and email from J. Torres, January 19, 2026

## CBW\_Collector\_Test\_Results\_and\_Calculations.xlsx

[Open the file](output/CBW_Collector_Test_Results_and_Calculations.xlsx) · Excel workbook, 210 KB

**Sheet: Read me**

| Cottonwood Breaks Wind Energy Center: collector cable test results and calculations |   |   |
|---|---|---|
| Companion to the Owner's Collector System Test Report, January 23, 2026. Contract RH-2024-0417-C03. Specification CBW-TS-34-07 Rev 2. |   |   |
| Results |   |   |
| Sections accepted | 36 | of 50 |
| Sections not accepted | 14 | C2-01, C3-01, C5-04, C6-03, C6-05, C6-06, C7-01, C7-02, C7-05, C7-06, C8-03, C8-04, C8-05, C8-06 |
| Turbines, records today | 19 | 85.5 MW: T01-T06, T19-T27, T31, T32, T43, T44 |
| Turbines, if all retests pass | 40 | 180.0 MW: all except T28-T30, T35, T36 and T46-T48 |
| Sheets |   |   |
| Sections |   | One row per section, with Sandhill's reported values beside ours |
| Phases |   | One row per phase, 150 rows, with the reason for each phase not accepted |
| Release |   | Path from each turbine to the substation, today and after the retests |
| Test days |   | Day-by-day plan, times, expected readings, alternatives, and time needed later |
| Open items |   | Work left, who does it, and when |
| Basis |   | Limits, cable data, test set data. Change a value here and every sheet follows. |
| Withstand |   | Every hold, with voltage in kV rms, cycles and current check |
| Tan delta |   | Every reading, with mean and standard deviation |
| Length check |   | Schedule, footage marks and capacitance compared |
| Reel marks |   | Footage marks as recorded |
| Neutral |   | Loop readings solved for each phase and corrected to 25 C |
| Jacket |   | Leakage against the limit for the length |
| How to read it |   |   |
| Blue figures |   | Inputs taken from the source records. Black figures are formulas or labels. |
| NOT MET |   | The withstand did not meet spec 3.4 in voltage, cycles, length connected, or cable condition. It does not mean the cable broke down. |
| NOT VALID |   | Tan delta readings are not at the spec voltages, or do not cover the cable now installed. |
| FAIL |   | A valid measurement is outside its limit. |
| Sources |   |   |
| CBW-TS-34-07 Rev 2, Collector Cable Testing, June 12, 2025 |   |   |
| CB-E-201 Rev C, Collector One-Line Diagram, August 29, 2025 |   |   |
| As-Built Collector Cable Schedule and Reel Pull Record, Rev B, November 14, 2025 |   |   |
| Halvorsen HC-35-WF cable data sheet, Issue 11 |   |   |
| VLF withstand log export and VLF tan delta readings (instrument exports) |   |   |
| Neutral, jacket and phasing test workbook; splice and termination log |   |   |
| VLF set calibration certificates AM-25-3318, AM-25-3319, NT-118-2025 |   |   |
| Daily Field Reports DFR-001 to DFR-033, November 17, 2025 to January 16, 2026 |   |   |
| SLC-T-0088, Collector Cable Test Summary, January 19, 2026; J. Torres email, January 19, 2026 |   |   |

**Sheet: Sections**

| Results by section: 50 sections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each result is a live formula that reads the Phases sheet. "Accepted" means all three phases meet spec 3.4, 3.5, 3.6 and 3.8, which is the release test in spec 2.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A jacket failure is an open item (spec 2.2). It does not stop energization. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accepted |   | 36 | sections | 114 | phases |   |   |   |   |   |   |   |   |   |   |
| Not accepted |   | 14 | sections | 36 | phases |   |   |   |   |   |   |   |   |   |   |
| Section | From | To | Cable | Length used (ft) | Withstand, lowest kV rms | Cycles, lowest | Withstand (3.4) | Tan delta mean, worst phase | Tip-up, worst phase | Std dev, worst phase | Tan delta (3.5) | Neutral, worst phase | Neutral (3.6) | Phasing (3.8) | Section result |
| C1-01 | SUB | T01 | 1250 kcmil Al | 12400 | 43.9846 | 360 | PASS | 0.8436 | 0.1431 | 0.0156 | PASS | 0.0013 | PASS | PASS | ACCEPTED |
| C1-02 | T01 | T02 | 1250 kcmil Al | 1940 | 43.9714 | 360 | PASS | 0.7748 | 0.1437 | 0.0212 | PASS | 0.0003 | PASS | PASS | ACCEPTED |
| C1-03 | T02 | T03 | 500 kcmil Al | 2260 | 43.9714 | 360 | PASS | 0.7278 | 0.1618 | 0.0297 | PASS | 0.0027 | PASS | PASS | ACCEPTED |
| C1-04 | T03 | T04 | 500 kcmil Al | 1880 | 43.9857 | 360 | PASS | 0.7762 | 0.1583 | 0.0206 | PASS | 0.015 | PASS | PASS | ACCEPTED |
| C1-05 | T04 | T05 | 4/0 AWG Al | 2050 | 44 | 360 | PASS | 0.8036 | 0.14 | 0.0226 | PASS | 0.006 | PASS | PASS | ACCEPTED |
| C1-06 | T05 | T06 | 4/0 AWG Al | 2310 | 44 | 360 | PASS | 0.7036 | 0.1495 | 0.0294 | PASS | 0.0005 | PASS | PASS | ACCEPTED |
| C2-01 | SUB | JB2 | 1250 kcmil Al | 14150 | 43.9714 | 180 | NOT MET | 0.8031 | 0.1614 | 0.0245 | PASS | 0.0053 | PASS | PASS | NOT ACCEPTED |
| C2-02 | JB2 | T07 | 500 kcmil Al | 2480 | 43.9857 | 360 | PASS | 0.791 | 0.1482 | 0.0206 | PASS | 0.0089 | PASS | PASS | ACCEPTED |
| C2-03 | T07 | T08 | 4/0 AWG Al | 1910 | 43.9714 | 360 | PASS | 0.8334 | 0.1466 | 0.029 | PASS | 0.0133 | PASS | PASS | ACCEPTED |
| C2-04 | T08 | T09 | 4/0 AWG Al | 2140 | 43.9857 | 360 | PASS | 0.7396 | 0.143 | 0.0157 | PASS | 0.01 | PASS | PASS | ACCEPTED |
| C2-05 | JB2 | T10 | 500 kcmil Al | 3060 | 43.9857 | 360 | PASS | 0.6917 | 0.1411 | 0.0266 | PASS | 0.0056 | PASS | PASS | ACCEPTED |
| C2-06 | T10 | T11 | 4/0 AWG Al | 1870 | 43.9857 | 360 | PASS | 1.0215 | 0.1608 | 0.0306 | PASS | 0.0011 | PASS | PASS | ACCEPTED |
| C2-07 | T11 | T12 | 4/0 AWG Al | 2220 | 43.9857 | 360 | PASS | 0.7594 | 0.1414 | 0.0139 | PASS | 0.01 | PASS | PASS | ACCEPTED |
| C3-01 | SUB | T13 | 1250 kcmil Al | 9480 | 43.9857 | 360 | NOT MET | 0.6528 | 0.1447 | 0.017 | NOT VALID | 0.0087 | PASS | PASS | NOT ACCEPTED |
| C3-02 | T13 | T14 | 1250 kcmil Al | 1985 | 43.9857 | 360 | PASS | 0.791 | 0.1683 | 0.018 | PASS | -0.0028 | PASS | PASS | ACCEPTED |
| C3-03 | T14 | T15 | 500 kcmil Al | 2115 | 44.0143 | 360 | PASS | 0.8267 | 0.1492 | 0.0193 | PASS | 0.0036 | PASS | PASS | ACCEPTED |
| C3-04 | T15 | T16 | 500 kcmil Al | 2640 | 43.9571 | 360 | PASS | 0.7045 | 0.1691 | 0.0132 | PASS | 0.0012 | PASS | PASS | ACCEPTED |
| C3-05 | T16 | T17 | 4/0 AWG Al | 1890 | 43.9857 | 360 | PASS | 0.768 | 0.1517 | 0.03 | PASS | 0.0044 | PASS | PASS | ACCEPTED |
| C3-06 | T17 | T18 | 4/0 AWG Al | 3420 | 43.9857 | 360 | PASS | 0.6961 | 0.1629 | 0.008 | PASS | 0.0079 | PASS | PASS | ACCEPTED |
| C4-01 | SUB | T19 | 1250 kcmil Al | 6900 | 44 | 360 | PASS | 0.8331 | 0.1004 | 0.0164 | PASS | 0.0031 | PASS | PASS | ACCEPTED |
| C4-02 | T19 | T20 | 1250 kcmil Al | 2020 | 43.9714 | 360 | PASS | 0.828 | 0.1659 | 0.0232 | PASS | 0.0161 | PASS | PASS | ACCEPTED |
| C4-03 | T20 | T21 | 500 kcmil Al | 1960 | 44.0143 | 360 | PASS | 0.8145 | 0.1568 | 0.0097 | PASS | 0.01 | PASS | PASS | ACCEPTED |
| C4-04 | T21 | T22 | 500 kcmil Al | 3851 | 43.9714 | 360 | PASS | 0.8345 | 0.1449 | 0.0243 | PASS | 0.0053 | PASS | PASS | ACCEPTED |
| C4-05 | T22 | T23 | 4/0 AWG Al | 2110 | 43.9286 | 360 | PASS | 0.7736 | 0.1334 | 0.0261 | PASS | 0.0045 | PASS | PASS | ACCEPTED |
| C4-06 | T23 | T24 | 4/0 AWG Al | 2275 | 43.9857 | 360 | PASS | 0.8167 | 0.0988 | 0.0233 | PASS | 0.0067 | PASS | PASS | ACCEPTED |
| C5-01 | SUB | T25 | 1250 kcmil Al | 11900 | 43.9846 | 360 | PASS | 0.8241 | 0.143 | 0.0366 | PASS | 0.0097 | PASS | PASS | ACCEPTED |
| C5-02 | T25 | T26 | 1250 kcmil Al | 2075 | 43.9857 | 360 | PASS | 0.7505 | 0.1409 | 0.0259 | PASS | 0.0005 | PASS | PASS | ACCEPTED |
| C5-03 | T26 | T27 | 500 kcmil Al | 2350 | 43.9714 | 360 | PASS | 0.837 | 0.174 | 0.0189 | PASS | 0.0006 | PASS | PASS | ACCEPTED |
| C5-04 | T27 | T28 | 500 kcmil Al | 3980 | 43.9714 | 360 | PASS | 1.1006 | 0.6514 | 0.152 | FAIL | 0.0096 | PASS | PASS | NOT ACCEPTED |
| C5-05 | T28 | T29 | 4/0 AWG Al | 1925 | 44 | 360 | PASS | 0.7282 | 0.1399 | 0.0148 | PASS | 0.0077 | PASS | PASS | ACCEPTED |
| C5-06 | T29 | T30 | 4/0 AWG Al | 2180 | 43.9714 | 360 | PASS | 0.8244 | 0.1515 | 0.0178 | PASS | 0.0128 | PASS | PASS | ACCEPTED |
| C6-01 | SUB | T31 | 1250 kcmil Al | 8300 | 43.9857 | 360 | PASS | 0.7831 | 0.1532 | 0.0223 | PASS | -0.0011 | PASS | PASS | ACCEPTED |
| C6-02 | T31 | T32 | 1250 kcmil Al | 1890 | 44 | 360 | PASS | 0.6715 | 0.1578 | 0.0187 | PASS | 0.0073 | PASS | PASS | ACCEPTED |
| C6-03 | T32 | T33 | 500 kcmil Al | 2730 | 43.9571 | 360 | NOT MET | 0.8116 | 0.1613 | 0.0315 | NOT VALID | 0.0112 | PASS | PASS | NOT ACCEPTED |
| C6-04 | T33 | T34 | 500 kcmil Al | 2045 | 44 | 360 | PASS | 0.8163 | 0.1346 | 0.0188 | PASS | 0.0136 | PASS | PASS | ACCEPTED |
| C6-05 | T34 | T35 | 4/0 AWG Al | 2390 | 31.0925 | 360 | NOT MET | 0.7275 | 0.0711 | 0.0244 | NOT VALID | 0.0007 | PASS | PASS | NOT ACCEPTED |
| C6-06 | T35 | T36 | 4/0 AWG Al | 1975 | 31.0925 | 360 | NOT MET | 0.7628 | 0.1479 | 0.0227 | NOT VALID | 0.0089 | PASS | PASS | NOT ACCEPTED |
| C7-01 | SUB | JB7 | 1250 kcmil Al | 7750 | 31.0925 | 360 | NOT MET | 0.7334 | 0.1214 | 0.0232 | NOT VALID | 0.0055 | PASS | PASS | NOT ACCEPTED |
| C7-02 | JB7 | T37 | 500 kcmil Al | 2860 | 31.0925 | 360 | NOT MET | 0.7037 | 0.1244 | 0.033 | NOT VALID | 0.0055 | PASS | PASS | NOT ACCEPTED |
| C7-03 | T37 | T38 | 4/0 AWG Al | 1930 | 43.9571 | 360 | PASS | 0.7334 | 0.1134 | 0.0275 | PASS | 0.0106 | PASS | PASS | ACCEPTED |
| C7-04 | T38 | T39 | 4/0 AWG Al | 2085 | 43.9857 | 360 | PASS | 1.0481 | 0.1502 | 0.0202 | PASS | 0.0002 | PASS | PASS | ACCEPTED |
| C7-05 | JB7 | T40 | 500 kcmil Al | 3310 | 31.1127 | 360 | NOT MET | 0.7769 | 0.1271 | 0.0289 | NOT VALID | 0.0012 | PASS | PASS | NOT ACCEPTED |
| C7-06 | T40 | T41 | 4/0 AWG Al | 2005 | 31.0723 | 360 | NOT MET | 0.7352 | 0.138 | 0.0173 | NOT VALID | 0.0048 | PASS | PASS | NOT ACCEPTED |
| C7-07 | T41 | T42 | 4/0 AWG Al | 2440 | 43.9857 | 360 | PASS | 0.764 | 0.1835 | 0.024 | PASS | 0.0024 | PASS | PASS | ACCEPTED |
| C8-01 | SUB | T43 | 1250 kcmil Al | 9900 | 43.9714 | 360 | PASS | 0.7965 | 0.1395 | 0.0142 | PASS | 0.0042 | PASS | PASS | ACCEPTED |
| C8-02 | T43 | T44 | 1250 kcmil Al | 2160 | 43.9571 | 360 | PASS | 0.7997 | 0.1525 | 0.0304 | PASS | 0.0121 | PASS | PASS | ACCEPTED |
| C8-03 | T44 | T45 | 500 kcmil Al | 1995 | 31.0824 | 360 | NOT MET | 0.6731 | 0.1118 | 0.0225 | NOT VALID | 0.0066 | PASS | PASS | NOT ACCEPTED |
| C8-04 | T45 | T46 | 500 kcmil Al | 3870 | 43.9857 | 360 | PASS | 0.7394 | 0.1649 | 0.013 | PASS | 0.1791 | FAIL | PASS | NOT ACCEPTED |
| C8-05 | T46 | T47 | 4/0 AWG Al | 2030 | 31.0925 | 360 | NOT MET | 0.7388 | 0.1212 | 0.0129 | NOT VALID | 0.0056 | PASS | PASS | NOT ACCEPTED |
| C8-06 | T47 | T48 | 4/0 AWG Al | 2265 | 31.1026 | 360 | NOT MET | 0.7716 | 0.1085 | 0.0325 | NOT VALID | 0.0102 | PASS | PASS | NOT ACCEPTED |

… (more columns in the original file)

**Sheet: Phases**

| Results by section and phase: 150 phases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Withstand, tan delta, length, neutral, jacket and phasing results drawn from the calculation sheets. Limits are on the Basis sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tan delta is in units of 10^-3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Phase | Withstand test ID | Test set | Withstand date | kV rms applied | Cycles received (360 needed) | Length tested / length used | Withstand (3.4) | Tan delta test ID | kV rms at the U0 step | Mean at U0 (limit 1.5) | Tip-up (limit 1.0) | Std dev at U0 (limit 0.10) | Tan delta (3.5) | Neutral vs calc., 25 C (limit +10%) |
| C1-01 | A | 7001 | 60A-1127 | 2025-11-18 | 44 | 360 | 1.015 | PASS | 7001 | 20.0125 | 0.7349 | 0.1431 | 0.0156 | PASS | -0.0046 |
| C1-01 | B | 7002 | 60A-1127 | 2025-11-18 | 43.9846 | 360 | 1.0088 | PASS | 7002 | 19.975 | 0.5847 | 0.1354 | 0.0087 | PASS | -0.0008 |
| C1-01 | C | 7003 | 60A-1127 | 2025-11-18 | 44 | 360 | 1.0161 | PASS | 7003 | 19.975 | 0.8436 | 0.0996 | 0.0054 | PASS | 0.0013 |
| C1-02 | A | 7004 | 60A-1127 | 2025-11-19 | 43.9714 | 360 | 0.9934 | PASS | 7004 | 20 | 0.6002 | 0.1375 | 0.0212 | PASS | -0.0012 |
| C1-02 | B | 7005 | 60A-1127 | 2025-11-19 | 44.0429 | 360 | 0.9935 | PASS | 7005 | 19.9875 | 0.7748 | 0.1437 | 0.0107 | PASS | -0.0007 |
| C1-02 | C | 7006 | 60A-1127 | 2025-11-19 | 43.9857 | 360 | 0.9881 | PASS | 7006 | 20.025 | 0.5895 | 0.057 | 0.017 | PASS | 0.0003 |
| C1-03 | A | 7016 | 60A-1127 | 2025-11-25 | 43.9857 | 360 | 1.0013 | PASS | 7016 | 20.0125 | 0.6282 | 0.077 | 0.0132 | PASS | 0.0027 |
| C1-03 | B | 7017 | 60A-1127 | 2025-11-25 | 44.0286 | 360 | 1.0009 | PASS | 7017 | 19.9625 | 0.7278 | 0.1361 | 0.0297 | PASS | -0.0132 |
| C1-03 | C | 7032 | 60A-1127 | 2025-12-04 | 43.9714 | 360 | 1.0065 | PASS | 7032 | 20 | 0.6245 | 0.1618 | 0.0164 | PASS | -0.0048 |
| C1-04 | A | 7007 | 60A-1127 | 2025-11-20 | 43.9857 | 360 | 1.0114 | PASS | 7007 | 20 | 0.7174 | 0.1583 | 0.0206 | PASS | 0.015 |
| C1-04 | B | 7008 | 60A-1127 | 2025-11-20 | 44.0429 | 360 | 1.0131 | PASS | 7008 | 20.025 | 0.7136 | 0.0696 | 0.0068 | PASS | -0.0021 |
| C1-04 | C | 7009 | 60A-1127 | 2025-11-20 | 44 | 360 | 1.0082 | PASS | 7009 | 20.0125 | 0.7762 | 0.0795 | 0.0118 | PASS | 0.0086 |
| C1-05 | A | 7010 | 60A-1127 | 2025-11-20 | 44 | 360 | 0.9946 | PASS | 7010 | 19.9875 | 0.6462 | 0.1386 | 0.0226 | PASS | 0.0014 |
| C1-05 | B | 7011 | 60A-1127 | 2025-11-20 | 44.0143 | 360 | 0.9926 | PASS | 7011 | 20.0375 | 0.8036 | 0.0705 | 0.0085 | PASS | -0.0005 |
| C1-05 | C | 7012 | 60A-1127 | 2025-11-20 | 44 | 360 | 0.9932 | PASS | 7012 | 20 | 0.7295 | 0.14 | 0.0055 | PASS | 0.006 |
| C1-06 | A | 7013 | 60A-1127 | 2025-11-24 | 44 | 360 | 0.9976 | PASS | 7013 | 19.9875 | 0.7036 | 0.1445 | 0.0087 | PASS | -0.0008 |
| C1-06 | B | 7014 | 60A-1127 | 2025-11-24 | 44.0286 | 360 | 1.0017 | PASS | 7014 | 19.9875 | 0.7014 | 0.1495 | 0.0158 | PASS | -0.0055 |
| C1-06 | C | 7015 | 60A-1127 | 2025-11-24 | 44.0143 | 360 | 0.9988 | PASS | 7015 | 20 | 0.6524 | 0.078 | 0.0294 | PASS | 0.0005 |
| C2-01 | A | 7039 | 60A-1127 | 2025-12-08 | 43.9714 | 180 | 0.9941 | NOT MET | 7039 | 19.9875 | 0.7909 | 0.135 | 0.0096 | PASS | -0.0003 |
| C2-01 | B | 7040 | 60A-1127 | 2025-12-08 | 44.0143 | 180 | 0.9987 | NOT MET | 7040 | 20.0125 | 0.8031 | 0.0605 | 0.0056 | PASS | -0.005 |
| C2-01 | C | 7041 | 60A-1127 | 2025-12-08 | 44 | 180 | 0.996 | NOT MET | 7041 | 19.9875 | 0.5916 | 0.1614 | 0.0245 | PASS | 0.0053 |
| C2-02 | A | 7042 | 60A-1127 | 2025-12-09 | 43.9857 | 360 | 0.9971 | PASS | 7042 | 20.0125 | 0.7776 | 0.1359 | 0.0087 | PASS | 0.0089 |
| C2-02 | B | 7043 | 60A-1127 | 2025-12-09 | 44.0286 | 360 | 1.0036 | PASS | 7043 | 20 | 0.791 | 0.1482 | 0.0094 | PASS | -0.0072 |
| C2-02 | C | 7044 | 60A-1127 | 2025-12-09 | 43.9857 | 360 | 1.0008 | PASS | 7044 | 19.9875 | 0.7153 | 0.0755 | 0.0206 | PASS | -0.0044 |
| C2-03 | A | 7045 | 60A-1127 | 2025-12-09 | 44.0429 | 360 | 1.0089 | PASS | 7045 | 20.0125 | 0.611 | 0.0954 | 0.029 | PASS | 0.0067 |
| C2-03 | B | 7046 | 60A-1127 | 2025-12-09 | 44 | 360 | 1.003 | PASS | 7046 | 19.9875 | 0.8334 | 0.1466 | 0.0236 | PASS | 0.0045 |
| C2-03 | C | 7047 | 60A-1127 | 2025-12-09 | 43.9714 | 360 | 1.0103 | PASS | 7047 | 20.025 | 0.613 | 0.1071 | 0.0151 | PASS | 0.0133 |
| C2-04 | A | 7048 | 60A-1127 | 2025-12-10 | 43.9857 | 360 | 1.0005 | PASS | 7048 | 19.9875 | 0.7396 | 0.143 | 0.0157 | PASS | -0.0022 |
| C2-04 | B | 7049 | 60A-1127 | 2025-12-10 | 44.0286 | 360 | 1 | PASS | 7049 | 20 | 0.7272 | 0.1273 | 0.0069 | PASS | 0.0025 |
| C2-04 | C | 7050 | 60A-1127 | 2025-12-10 | 44 | 360 | 1.0005 | PASS | 7050 | 19.975 | 0.6589 | 0.0656 | 0.006 | PASS | 0.01 |
| C2-05 | A | 7051 | 60A-1127 | 2025-12-12 | 43.9857 | 360 | 0.9897 | PASS | 7051 | 20.025 | 0.6917 | 0.0859 | 0.0266 | PASS | -0.0041 |
| C2-05 | B | 7052 | 60A-1127 | 2025-12-12 | 44 | 360 | 0.9924 | PASS | 7052 | 19.9875 | 0.6484 | 0.1411 | 0.0177 | PASS | 0.0056 |
| C2-05 | C | 7053 | 60A-1127 | 2025-12-12 | 43.9857 | 360 | 0.9889 | PASS | 7053 | 19.975 | 0.6066 | 0.0775 | 0.0244 | PASS | -0.0008 |
| C2-06 | A | 7054 | 60A-1127 | 2025-12-12 | 44 | 360 | 1.0192 | PASS | 7054 | 19.9875 | 0.9831 | 0.1608 | 0.0101 | PASS | 0.0011 |
| C2-06 | B | 7055 | 60A-1127 | 2025-12-12 | 43.9857 | 360 | 1.0168 | PASS | 7055 | 20.025 | 0.9881 | 0.1459 | 0.0029 | PASS | -0.0014 |
| C2-06 | C | 7056 | 60A-1127 | 2025-12-12 | 44 | 360 | 1.0118 | PASS | 7056 | 20.0125 | 1.0215 | 0.1541 | 0.0306 | PASS | -0.0068 |
| C2-07 | A | 7120 | 60A-1163 | 2025-12-15 | 43.9857 | 360 | 0.9946 | PASS | 7120 | 20.0125 | 0.7559 | 0.0719 | 0.0135 | PASS | 0.01 |
| C2-07 | B | 7121 | 60A-1163 | 2025-12-15 | 44 | 360 | 0.9927 | PASS | 7121 | 19.975 | 0.6244 | 0.1192 | 0.0139 | PASS | -0.0066 |
| C2-07 | C | 7122 | 60A-1163 | 2025-12-15 | 44.0143 | 360 | 0.9951 | PASS | 7122 | 19.9875 | 0.7594 | 0.1414 | 0.0124 | PASS | -0.0015 |
| C3-01 | A | 7057 | 60A-1127 | 2025-12-17 | 44 | 360 | 1.0043 | PASS | 7057 | 20.0125 | 0.6528 | 0.0714 | 0.017 | PASS | 0.003 |
| C3-01 | B | 7058 | 60A-1127 | 2025-12-17 | 44 | 360 | 0.585 | NOT MET | 7058 | 20.0125 | 0.5992 | 0.1447 | 0.0146 | NOT VALID | -0.0032 |
| C3-01 | C | 7059 | 60A-1127 | 2025-12-17 | 43.9857 | 360 | 1.0053 | PASS | 7059 | 20.025 | 0.635 | 0.1284 | 0.0106 | PASS | 0.0087 |
| C3-02 | A | 7060 | 60A-1127 | 2025-12-18 | 44.0143 | 360 | 0.9971 | PASS | 7060 | 19.9625 | 0.791 | 0.0611 | 0.0138 | PASS | -0.0028 |
| C3-02 | B | 7061 | 60A-1127 | 2025-12-18 | 44 | 360 | 1.002 | PASS | 7061 | 20.0125 | 0.601 | 0.1045 | 0.018 | PASS | -0.0059 |
| C3-02 | C | 7062 | 60A-1127 | 2025-12-18 | 43.9857 | 360 | 0.9945 | PASS | 7062 | 19.9875 | 0.677 | 0.1683 | 0.0099 | PASS | -0.0049 |
| C3-03 | A | 7063 | 60A-1127 | 2025-12-19 | 44.0286 | 360 | 0.993 | PASS | 7063 | 20.0125 | 0.8267 | 0.114 | 0.0037 | PASS | -0.006 |
| C3-03 | B | 7064 | 60A-1127 | 2025-12-19 | 44.0143 | 360 | 0.9915 | PASS | 7064 | 19.9875 | 0.6376 | 0.1492 | 0.0083 | PASS | -0.0042 |
| C3-03 | C | 7065 | 60A-1127 | 2025-12-19 | 44.0143 | 360 | 0.991 | PASS | 7065 | 19.9875 | 0.6138 | 0.1466 | 0.0193 | PASS | 0.0036 |
| C3-04 | A | 7066 | 60A-1127 | 2025-12-19 | 44.0429 | 360 | 1.0135 | PASS | 7066 | 20.0125 | 0.6359 | 0.0969 | 0.0123 | PASS | -0.0017 |
| C3-04 | B | 7067 | 60A-1127 | 2025-12-19 | 43.9857 | 360 | 1.0093 | PASS | 7067 | 20 | 0.7045 | 0.1096 | 0.0132 | PASS | -0.0017 |
| C3-04 | C | 7068 | 60A-1127 | 2025-12-19 | 43.9571 | 360 | 1.0134 | PASS | 7068 | 20 | 0.5991 | 0.1691 | 0.0093 | PASS | 0.0012 |
| C3-05 | A | 7069 | 60A-1127 | 2025-12-22 | 43.9857 | 360 | 1.002 | PASS | 7069 | 20.0125 | 0.7214 | 0.0499 | 0.0119 | PASS | 0.004 |
| C3-05 | B | 7070 | 60A-1127 | 2025-12-22 | 43.9857 | 360 | 1.0022 | PASS | 7070 | 20 | 0.768 | 0.1517 | 0.03 | PASS | -0.0039 |
| C3-05 | C | 7071 | 60A-1127 | 2025-12-22 | 44.0286 | 360 | 1.0057 | PASS | 7071 | 20.0125 | 0.7089 | 0.0624 | 0.0169 | PASS | 0.0044 |
| C3-06 | A | 7072 | 60A-1127 | 2025-12-23 | 44.0143 | 360 | 1.0004 | PASS | 7072 | 20 | 0.6961 | 0.0762 | 0.008 | PASS | -0.0016 |
| C3-06 | B | 7073 | 60A-1127 | 2025-12-23 | 44.0143 | 360 | 1.0017 | PASS | 7073 | 20 | 0.6365 | 0.116 | 0.0063 | PASS | 0.0079 |

… (94 more rows and more columns in the original file)

**Sheet: Release**

| Turbines that may be energized, by path to the substation (spec 2.1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A turbine is released only if its own feeding section is accepted and the point upstream is released. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "After test days" adds the sections on the Test days sheet, on the assumption that every one of them passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Turbines | MW |   |   |   |   |   |   |   |   |   |
| On the records held today |   |   |   |   | 19 | 85.5 |   |   |   |   |   |   |   |   |   |
| If every test on January 26 to 29 passes |   |   |   |   | 40 | 180 |   |   |   |   |   |   |   |   |   |
| Point | Circuit | Fed by section | Upstream point | Section accepted today | Released today | Section accepted or on the test plan | Released if all retests pass | First section holding it today | After retests, held by | Circuit | Turbines | Released today | MW today | After retests | MW after retests |
| T01 | C1 | C1-01 | SUB | YES | YES | YES | YES |   |   | C1 | 6 | 6 | 27 | 6 | 27 |
| T02 | C1 | C1-02 | T01 | YES | YES | YES | YES |   |   | C2 | 6 | 0 | 0 | 6 | 27 |
| T03 | C1 | C1-03 | T02 | YES | YES | YES | YES |   |   | C3 | 6 | 0 | 0 | 6 | 27 |
| T04 | C1 | C1-04 | T03 | YES | YES | YES | YES |   |   | C4 | 6 | 6 | 27 | 6 | 27 |
| T05 | C1 | C1-05 | T04 | YES | YES | YES | YES |   |   | C5 | 6 | 3 | 13.5 | 3 | 13.5 |
| T06 | C1 | C1-06 | T05 | YES | YES | YES | YES |   |   | C6 | 6 | 2 | 9 | 4 | 18 |
| JB2 | C2 | C2-01 | SUB | NO | NO | YES | YES | C2-01 |   | C7 | 6 | 0 | 0 | 6 | 27 |
| T07 | C2 | C2-02 | JB2 | YES | NO | YES | YES | C2-01 |   | C8 | 6 | 2 | 9 | 3 | 13.5 |
| T08 | C2 | C2-03 | T07 | YES | NO | YES | YES | C2-01 |   | Total | 48 | 19 | 85.5 | 40 | 180 |
| T09 | C2 | C2-04 | T08 | YES | NO | YES | YES | C2-01 |   |   |   |   |   |   |   |
| T10 | C2 | C2-05 | JB2 | YES | NO | YES | YES | C2-01 |   |   |   |   |   |   |   |
| T11 | C2 | C2-06 | T10 | YES | NO | YES | YES | C2-01 |   |   |   |   |   |   |   |
| T12 | C2 | C2-07 | T11 | YES | NO | YES | YES | C2-01 |   |   |   |   |   |   |   |
| T13 | C3 | C3-01 | SUB | NO | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T14 | C3 | C3-02 | T13 | YES | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T15 | C3 | C3-03 | T14 | YES | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T16 | C3 | C3-04 | T15 | YES | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T17 | C3 | C3-05 | T16 | YES | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T18 | C3 | C3-06 | T17 | YES | NO | YES | YES | C3-01 |   |   |   |   |   |   |   |
| T19 | C4 | C4-01 | SUB | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T20 | C4 | C4-02 | T19 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T21 | C4 | C4-03 | T20 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T22 | C4 | C4-04 | T21 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T23 | C4 | C4-05 | T22 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T24 | C4 | C4-06 | T23 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T25 | C5 | C5-01 | SUB | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T26 | C5 | C5-02 | T25 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T27 | C5 | C5-03 | T26 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T28 | C5 | C5-04 | T27 | NO | NO | NO | NO | C5-04 | C5-04 |   |   |   |   |   |   |
| T29 | C5 | C5-05 | T28 | YES | NO | YES | NO | C5-04 | C5-04 |   |   |   |   |   |   |
| T30 | C5 | C5-06 | T29 | YES | NO | YES | NO | C5-04 | C5-04 |   |   |   |   |   |   |
| T31 | C6 | C6-01 | SUB | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T32 | C6 | C6-02 | T31 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T33 | C6 | C6-03 | T32 | NO | NO | YES | YES | C6-03 |   |   |   |   |   |   |   |
| T34 | C6 | C6-04 | T33 | YES | NO | YES | YES | C6-03 |   |   |   |   |   |   |   |
| T35 | C6 | C6-05 | T34 | NO | NO | NO | NO | C6-03 | C6-05 |   |   |   |   |   |   |
| T36 | C6 | C6-06 | T35 | NO | NO | NO | NO | C6-03 | C6-05 |   |   |   |   |   |   |
| JB7 | C7 | C7-01 | SUB | NO | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T37 | C7 | C7-02 | JB7 | NO | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T38 | C7 | C7-03 | T37 | YES | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T39 | C7 | C7-04 | T38 | YES | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T40 | C7 | C7-05 | JB7 | NO | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T41 | C7 | C7-06 | T40 | NO | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T42 | C7 | C7-07 | T41 | YES | NO | YES | YES | C7-01 |   |   |   |   |   |   |   |
| T43 | C8 | C8-01 | SUB | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T44 | C8 | C8-02 | T43 | YES | YES | YES | YES |   |   |   |   |   |   |   |   |
| T45 | C8 | C8-03 | T44 | NO | NO | YES | YES | C8-03 |   |   |   |   |   |   |   |
| T46 | C8 | C8-04 | T45 | NO | NO | NO | NO | C8-03 | C8-04 |   |   |   |   |   |   |
| T47 | C8 | C8-05 | T46 | NO | NO | NO | NO | C8-03 | C8-04 |   |   |   |   |   |   |
| T48 | C8 | C8-06 | T47 | NO | NO | NO | NO | C8-03 | C8-04 |   |   |   |   |   |   |

**Sheet: Test days**

| Use of the four test days, January 26 to 29, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One test set (60A-1127), one phase at a time, 11 hours (660 minutes) on test per day at most. Source: J. Torres email, January 19, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time per phase = 45 minutes for moving, hookup, tan delta and discharge, plus the withstand hold. The hold is 360 cycles divided by the frequency. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Order | Section | Phases to test | No. of phases | Test frequency (Hz) | Hold (min) | Minutes per phase | Minutes, section | Minutes, day | Hours, day | Within 11 h | Expected capacitance, per phase (microfarad) | Expected current at 44 kV rms (mA) | Adds to February 2, if passed |
| Monday, January 26 | 1 | C3-01 | B | 1 | 0.1 | 60 | 105 | 105 |   |   |   | 0.8968 | 24.7932 | T13-T18: 6 turbines, 27 MW |
| Monday, January 26 | 2 | C2-01 | A B C | 3 | 0.05 | 120 | 165 | 495 | 600 | 10 | YES | 1.3386 | 18.5033 | T07-T12: 6 turbines, 27 MW |
| Tuesday, January 27 | 1 | C7-01 | A B C | 3 | 0.1 | 60 | 105 | 315 |   |   |   | 0.7331 | 20.2687 | Opens the path to both C7 branches |
| Tuesday, January 27 | 2 | C7-02 | A B C | 3 | 0.1 | 60 | 105 | 315 | 630 | 10.5 | YES | 0.1845 | 5.0999 | T37-T39: 3 turbines, 13.5 MW |
| Wednesday, January 28 | 1 | C6-03 | A B C | 3 | 0.1 | 60 | 105 | 315 |   |   |   | 0.1761 | 4.868 | T33, T34: 2 turbines, 9 MW |
| Wednesday, January 28 | 2 | C8-03 | A B C | 3 | 0.1 | 60 | 105 | 315 | 630 | 10.5 | YES | 0.1287 | 3.5574 | T45: 1 turbine, 4.5 MW |
| Thursday, January 29 | 1 | C7-05 | A B C | 3 | 0.1 | 60 | 105 | 315 |   |   |   | 0.2135 | 5.9023 | T40: 1 turbine, 4.5 MW (needs C7-01) |
| Thursday, January 29 | 2 | C7-06 | A B C | 3 | 0.1 | 60 | 105 | 315 | 630 | 10.5 | YES | 0.0976 | 2.6995 | T41, T42: 2 turbines, 9 MW (needs C7-01 and C7-05) |
| Before each hold, Sandhill should record the display units (kV rms), and compare capacitance and current with the expected values. A capacitance more than 5% low means part of the section is not connected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C2-01 needs the full 120 minutes on each phase. The 60 minutes held on December 8 cannot be added to (spec 3.4c). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacitance of every retest section is within the set rating: 1.0 microfarad at 0.1 Hz, 2.0 microfarad at 0.05 Hz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If C7-01 fails, C7-02, C7-05 and C7-06 cannot add turbines by February 2. Use the Thursday slots for C6-05 and C6-06 (T35, T36), provided C6-03 has passed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alternatives checked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All combinations of the sections whose retest could add turbines were compared against four days of 660 minutes. Base is the 19 turbines released today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Choice |   |   |   | Turbines added | Total turbines | Total MW | Comment |   |   |   |   |   |   |   |
| Plan above |   |   |   | 21 | 40 | 180 | Best result for the retests we recommend. |   |   |   |   |   |   |   |
| Plan above with C6-05 in place of C8-03 |   |   |   | 21 | 40 | 180 | Equal (T35 for T45). C8-03 preferred: it does not depend on C6-03 passing. |   |   |   |   |   |   |   |
| C6-05 and C6-06 in place of C7-05 and C7-06 |   |   |   | 20 | 39 | 175.5 | One turbine fewer. |   |   |   |   |   |   |   |
| C5-04 A in place of C8-03 |   |   |   | 23 | 42 | 189 | On paper T28-T30 for T45. Not adopted: the A phase failed with clean, dried ends and guard rings fitted. A repeat with nothing changed does not correct the cause. See Open items. |   |   |   |   |   |   |   |
| Time needed for the tests left after February 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Phases | No. of phases | Minutes per phase | Minutes | Note |   |   |   |   |   |   |   |   |   |
| C5-04 | A | 1 | 105 | 105 | After joint SP-131 is remade |   |   |   |   |   |   |   |   |   |
| C8-04 | B | 1 | 105 | 105 | After the neutral at SP-170 is remade |   |   |   |   |   |   |   |   |   |
| C6-05 | A B C | 3 | 105 | 315 |   |   |   |   |   |   |   |   |   |   |
| C6-06 | A B C | 3 | 105 | 315 |   |   |   |   |   |   |   |   |   |   |
| C8-05 | A B C | 3 | 105 | 315 |   |   |   |   |   |   |   |   |   |   |
| C8-06 | A B C | 3 | 105 | 315 |   |   |   |   |   |   |   |   |   |   |
| Total |   |   |   | 1470 | 24.5 hours on test, or three days at 11 hours (two sections a day, then the two single phases) |   |   |   |   |   |   |   |   |   |

**Sheet: Open items**

| What remains, and who must do it |   |   |   |   |   |
|---|---|---|---|---|---|
| Sections still not accepted if every retest on January 26 to 29 passes, with the other items to close. |   |   |   |   |   |
| Item | Where | What is needed | Who | When | Turbines held |
| 1 | C5-04 A | Repeat tan delta to confirm, then remake joint SP-131 at 2,071 ft. Retest neutral, jacket, tan delta and withstand on A phase. | Sandhill splice and test crews | From Mon., February 9 | T28-T30 |
| 2 | C8-04 B | Open joint SP-170 at 2,006 ft. Replace the split bolt and remake the B-phase neutral. Retest neutral, jacket, tan delta and withstand on B phase. | Sandhill splice and test crews | From Mon., February 9 | T46-T48 |
| 3 | C8-05, C8-06 | Tan delta and withstand on all phases at 44 kV rms. | Sandhill test crew | Week of February 9 | T47, T48 |
| 4 | C6-05, C6-06 | Tan delta and withstand on all phases at 44 kV rms. | Sandhill test crew | Week of February 9 | T35, T36 |
| 5 | C4-05 B | Locate the jacket fault, repair, and repeat the 5 kV dc test. C4-05 must be off and grounded, so T23 and T24 are out of service for the work. | Sandhill; Red Hills for the outage | Before Substantial Completion | None |
| 6 | C4-04 | Correct the as-built length from 3,260 ft to the surveyed length (about 3,850 ft) and issue the T21-T22 redline (DFR-003). | Sandhill document control | Before Substantial Completion | None |
| 7 | C6-01 C, SP-142 and SP-145 | Explain the split bolts used in place of crimps. Replace them or give the joint maker's written approval. Measure the neutral again. | Sandhill | Before Substantial Completion | None |
| 8 | T27, T34, T45 | Confirm whether temporary surge arresters are needed where an energized feeder ends short of its last turbine. One-line note 5 puts arresters only at the last turbine. | Harmon Tilley Engineers; Red Hills | Before February 2 | Condition of energizing |
| 9 | T27, T34, T45 | Disconnect, park and ground the outgoing cable (spec 2.3). Nine elbows need nine parking stands. Six spares were counted on December 15 (DFR-017). | Sandhill | Before February 2 | Condition of energizing |
| 10 | Release supplement | Review the January 26-29 exports and issue a signed list of added turbines. | Red Hills Wind Engineering | Friday, January 30 | 21, if all pass |

**Sheet: Basis**

| Limits, cable data and test set data |   |   |   |
|---|---|---|---|
| Blue values are inputs from the source named. Every calculation in this workbook reads them from here. |   |   |   |
| Quantity | Value | Unit | Source |
| Withstand level, acceptance, 35 kV class, sinusoidal | 44 | kV rms | Spec 3.4a; IEEE Std 400.2-2013. Equal to 62 kV peak, as the set certificates also show. |
| Tolerance on withstand voltage | 0.01 |   | Our allowance for reading scatter. Set uncertainty is 0.8% (calibration certificates). |
| Base frequency | 0.1 | Hz | Spec 3.4a |
| Hold at base frequency | 60 | min | Spec 3.4a |
| Cycles required | 360 | cycles | Spec 3.4b: same number of cycles at any lower frequency |
| U0 | 20 | kV rms | Spec 1.3 |
| Tolerance on tan delta step voltage | 0.05 |   | Our allowance for identifying a step at the wrong voltage |
| Tan delta: mean at U0, limit | 1.5 | 10^-3 | Spec 3.5 |
| Tan delta: tip-up, limit | 1 | 10^-3 | Spec 3.5 |
| Tan delta: standard deviation at U0, limit | 0.1 | 10^-3 | Spec 3.5 |
| Neutral resistance: allowed excess over calculated | 0.1 |   | Spec 3.6, by phase, corrected to 25 C |
| Jacket leakage limit | 0.5 | mA/1,000 ft | Spec 3.7 |
| Jacket test voltage | 5 | kV dc | Spec 3.7 |
| Capacitance coverage below which a phase was not tested end to end | 0.95 |   | Our screening value. Reels are within 2% of nominal (cable data sheet, note 1). |
| Schedule replaced by footage marks when they differ by more than | 0.05 |   | Our screening value. Marks are within 1% (cable data sheet, note 4). |
| Turbine rating | 4.5 | MW | One-line CB-E-201 Rev C, note 1 |
| Time on test per day, maximum | 660 | min | J. Torres email, January 19, 2026 (11 hours) |
| Moving, hookup, tan delta, discharge, per phase | 45 | min | J. Torres email, January 19, 2026 |
| Cable (per phase) | Capacitance (microfarad/1,000 ft) | Neutral DC resistance, 25 C (ohm/1,000 ft) | Source |
| 1250 kcmil Al | 0.0946 | 0.103 | Halvorsen HC-35-WF data sheet, Issue 11 |
| 500 kcmil Al | 0.0645 | 0.167 | Halvorsen HC-35-WF data sheet, Issue 11 |
| 4/0 AWG Al | 0.0487 | 0.243 | Halvorsen HC-35-WF data sheet, Issue 11 |
| Test set | Factor, display to kV rms | Voltage display | Source |
| 60A-1127 | 1 | kV rms | Certificate AM-25-3318, due 09/22/2026. Rated 1.0 microfarad at 0.1 Hz, 2.0 at 0.05 Hz. |
| 60A-1163 | 1 | kV rms | Certificate AM-25-3319, due 09/22/2026. Same rating. |
| HX62-0408 | 0.7071 | kV peak | Certificate NT-118-2025, due 11/03/2026. "Voltage indication kV peak". Rated 62 kV peak. |

**Sheet: Withstand**

| VLF withstand: every hold in the instrument export (153 tests) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Indicated kV, current, frequency and capacitance are averages of the logged readings. Voltage in kV rms = indicated kV x factor for the set (Basis sheet). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Current check: measured mA rms / (2 x pi x f x C x indicated kV). It is 1.00 when the display reads rms and 0.71 when the display reads peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Date | Start | Set | Section | Phase | Indicated kV | Frequency (Hz) | Hold (min) | End status | Capacitance (microfarad) | Current (mA rms) | Current check | kV rms applied | Cycles received | Hold needed (min) |
| 7001 | 2025-11-18 | 07:34 | 60A-1127 | C1-01 | A | 44 | 0.05 | 120 | COMPLETE | 1.1906 | 16.4592 | 1.0001 | 44 | 360 | 120 |
| 7002 | 2025-11-18 | 10:19 | 60A-1127 | C1-01 | B | 43.9846 | 0.05 | 120 | COMPLETE | 1.1833 | 16.3523 | 1.0001 | 43.9846 | 360 | 120 |
| 7003 | 2025-11-18 | 13:04 | 60A-1127 | C1-01 | C | 44 | 0.05 | 120 | COMPLETE | 1.192 | 16.4754 | 0.9999 | 44 | 360 | 120 |
| 7004 | 2025-11-19 | 07:54 | 60A-1127 | C1-02 | A | 43.9714 | 0.1 | 60 | COMPLETE | 0.1823 | 5.0386 | 1.0003 | 43.9714 | 360 | 60 |
| 7005 | 2025-11-19 | 09:39 | 60A-1127 | C1-02 | B | 44.0429 | 0.1 | 60 | COMPLETE | 0.1823 | 5.0457 | 1 | 44.0429 | 360 | 60 |
| 7006 | 2025-11-19 | 11:24 | 60A-1127 | C1-02 | C | 43.9857 | 0.1 | 60 | COMPLETE | 0.1813 | 5.0129 | 1.0002 | 43.9857 | 360 | 60 |
| 7007 | 2025-11-20 | 07:43 | 60A-1127 | C1-04 | A | 43.9857 | 0.1 | 60 | COMPLETE | 0.1226 | 3.3914 | 1.0006 | 43.9857 | 360 | 60 |
| 7008 | 2025-11-20 | 09:28 | 60A-1127 | C1-04 | B | 44.0429 | 0.1 | 60 | COMPLETE | 0.1228 | 3.3986 | 0.9997 | 44.0429 | 360 | 60 |
| 7009 | 2025-11-20 | 11:13 | 60A-1127 | C1-04 | C | 44 | 0.1 | 60 | COMPLETE | 0.1223 | 3.38 | 1 | 44 | 360 | 60 |
| 7010 | 2025-11-20 | 13:18 | 60A-1127 | C1-05 | A | 44 | 0.1 | 60 | COMPLETE | 0.0993 | 2.7471 | 1.0007 | 44 | 360 | 60 |
| 7011 | 2025-11-20 | 15:03 | 60A-1127 | C1-05 | B | 44.0143 | 0.1 | 60 | COMPLETE | 0.0991 | 2.74 | 0.9998 | 44.0143 | 360 | 60 |
| 7012 | 2025-11-20 | 16:48 | 60A-1127 | C1-05 | C | 44 | 0.1 | 60 | COMPLETE | 0.0992 | 2.7429 | 1.0006 | 44 | 360 | 60 |
| 7013 | 2025-11-24 | 07:41 | 60A-1127 | C1-06 | A | 44 | 0.1 | 60 | COMPLETE | 0.1122 | 3.1029 | 1.0001 | 44 | 360 | 60 |
| 7014 | 2025-11-24 | 09:26 | 60A-1127 | C1-06 | B | 44.0286 | 0.1 | 60 | COMPLETE | 0.1127 | 3.1171 | 0.9999 | 44.0286 | 360 | 60 |
| 7015 | 2025-11-24 | 11:11 | 60A-1127 | C1-06 | C | 44.0143 | 0.1 | 60 | COMPLETE | 0.1124 | 3.1057 | 0.9995 | 44.0143 | 360 | 60 |
| 7016 | 2025-11-25 | 07:51 | 60A-1127 | C1-03 | A | 43.9857 | 0.1 | 60 | COMPLETE | 0.146 | 4.0343 | 1.0001 | 43.9857 | 360 | 60 |
| 7017 | 2025-11-25 | 09:36 | 60A-1127 | C1-03 | B | 44.0286 | 0.1 | 60 | COMPLETE | 0.1459 | 4.0343 | 0.9995 | 44.0286 | 360 | 60 |
| 7018 | 2025-11-25 | 11:21 | 60A-1127 | C1-03 | C | 43.9667 | 0.1 | 17 | BREAKDOWN | 0.1467 | 4.05 | 0.9996 | 43.9667 | 102 | 60 |
| 7019 | 2025-12-01 | 07:49 | 60A-1127 | C4-01 | A | 44 | 0.1 | 60 | COMPLETE | 0.6468 | 17.8857 | 1.0003 | 44 | 360 | 60 |
| 7020 | 2025-12-01 | 09:34 | 60A-1127 | C4-01 | B | 44.0286 | 0.1 | 60 | COMPLETE | 0.6474 | 17.9043 | 0.9997 | 44.0286 | 360 | 60 |
| 7021 | 2025-12-01 | 11:19 | 60A-1127 | C4-01 | C | 44.0571 | 0.1 | 60 | COMPLETE | 0.6501 | 17.9886 | 0.9996 | 44.0571 | 360 | 60 |
| 7090 | 2025-12-01 | 07:39 | 60A-1163 | C5-01 | A | 43.9923 | 0.05 | 120 | COMPLETE | 1.1339 | 15.6715 | 1 | 43.9923 | 360 | 120 |
| 7091 | 2025-12-01 | 10:24 | 60A-1163 | C5-01 | B | 43.9846 | 0.05 | 120 | COMPLETE | 1.1403 | 15.7585 | 1.0001 | 43.9846 | 360 | 120 |
| 7092 | 2025-12-01 | 13:09 | 60A-1163 | C5-01 | C | 44.0077 | 0.05 | 120 | COMPLETE | 1.1339 | 15.6762 | 1 | 44.0077 | 360 | 120 |
| 7022 | 2025-12-02 | 07:35 | 60A-1127 | C4-02 | A | 44.0143 | 0.1 | 60 | COMPLETE | 0.1913 | 5.29 | 1.0001 | 44.0143 | 360 | 60 |
| 7023 | 2025-12-02 | 09:20 | 60A-1127 | C4-02 | B | 44.05 | 0.1 | 22 | SUPPLY LOSS | 0.1912 | 5.2925 | 1.0001 | 44.05 | 132 | 60 |
| 7024 | 2025-12-02 | 10:08 | 60A-1127 | C4-02 | B | 43.9714 | 0.1 | 60 | COMPLETE | 0.1913 | 5.2857 | 1.0002 | 43.9714 | 360 | 60 |
| 7025 | 2025-12-02 | 11:53 | 60A-1127 | C4-02 | C | 44 | 0.1 | 60 | COMPLETE | 0.192 | 5.3086 | 0.9999 | 44 | 360 | 60 |
| 7093 | 2025-12-02 | 07:35 | 60A-1163 | C5-02 | A | 43.9857 | 0.1 | 60 | COMPLETE | 0.1952 | 5.3971 | 1.0003 | 43.9857 | 360 | 60 |
| 7094 | 2025-12-02 | 09:20 | 60A-1163 | C5-02 | B | 43.9857 | 0.1 | 60 | COMPLETE | 0.1943 | 5.3714 | 1.0004 | 43.9857 | 360 | 60 |
| 7095 | 2025-12-02 | 11:05 | 60A-1163 | C5-02 | C | 43.9857 | 0.1 | 60 | COMPLETE | 0.1942 | 5.3671 | 0.9999 | 43.9857 | 360 | 60 |
| 7026 | 2025-12-03 | 07:43 | 60A-1127 | C4-03 | A | 44.0143 | 0.1 | 60 | COMPLETE | 0.1278 | 3.5329 | 0.9999 | 44.0143 | 360 | 60 |
| 7027 | 2025-12-03 | 09:28 | 60A-1127 | C4-03 | B | 44.0143 | 0.1 | 60 | COMPLETE | 0.1278 | 3.5329 | 0.9998 | 44.0143 | 360 | 60 |
| 7028 | 2025-12-03 | 11:13 | 60A-1127 | C4-03 | C | 44.0143 | 0.1 | 60 | COMPLETE | 0.1283 | 3.5471 | 0.9998 | 44.0143 | 360 | 60 |
| 7029 | 2025-12-03 | 13:18 | 60A-1127 | C4-04 | A | 44 | 0.1 | 60 | COMPLETE | 0.2515 | 6.9514 | 0.9998 | 44 | 360 | 60 |
| 7030 | 2025-12-03 | 15:03 | 60A-1127 | C4-04 | B | 43.9714 | 0.1 | 60 | COMPLETE | 0.2518 | 6.9557 | 1 | 43.9714 | 360 | 60 |
| 7031 | 2025-12-03 | 16:48 | 60A-1127 | C4-04 | C | 44.0714 | 0.1 | 60 | COMPLETE | 0.2524 | 6.9871 | 0.9997 | 44.0714 | 360 | 60 |
| 7096 | 2025-12-03 | 07:49 | 60A-1163 | C5-03 | A | 43.9714 | 0.1 | 60 | COMPLETE | 0.1533 | 4.2357 | 1.0003 | 43.9714 | 360 | 60 |
| 7097 | 2025-12-03 | 09:34 | 60A-1163 | C5-03 | B | 43.9857 | 0.1 | 60 | COMPLETE | 0.1534 | 4.2386 | 1.0001 | 43.9857 | 360 | 60 |
| 7098 | 2025-12-03 | 11:19 | 60A-1163 | C5-03 | C | 44 | 0.1 | 60 | COMPLETE | 0.1528 | 4.2243 | 1 | 44 | 360 | 60 |
| 7032 | 2025-12-04 | 07:37 | 60A-1127 | C1-03 | C | 43.9714 | 0.1 | 60 | COMPLETE | 0.1467 | 4.0557 | 1.0006 | 43.9714 | 360 | 60 |
| 7033 | 2025-12-04 | 09:42 | 60A-1127 | C4-05 | A | 43.9857 | 0.1 | 60 | COMPLETE | 0.1034 | 2.8557 | 0.9997 | 43.9857 | 360 | 60 |
| 7034 | 2025-12-04 | 11:27 | 60A-1127 | C4-05 | B | 43.9286 | 0.1 | 60 | COMPLETE | 0.103 | 2.8471 | 1.0011 | 43.9286 | 360 | 60 |
| 7035 | 2025-12-04 | 13:12 | 60A-1127 | C4-05 | C | 44 | 0.1 | 60 | COMPLETE | 0.1032 | 2.8514 | 0.9996 | 44 | 360 | 60 |
| 7099 | 2025-12-04 | 07:42 | 60A-1163 | C5-04 | A | 43.9714 | 0.1 | 60 | COMPLETE | 0.2575 | 7.1157 | 1 | 43.9714 | 360 | 60 |
| 7100 | 2025-12-04 | 09:27 | 60A-1163 | C5-04 | B | 44.0143 | 0.1 | 60 | COMPLETE | 0.2585 | 7.1471 | 0.9997 | 44.0143 | 360 | 60 |
| 7101 | 2025-12-04 | 11:12 | 60A-1163 | C5-04 | C | 43.9857 | 0.1 | 60 | COMPLETE | 0.2591 | 7.1643 | 1.0003 | 43.9857 | 360 | 60 |
| 7036 | 2025-12-05 | 07:36 | 60A-1127 | C4-06 | A | 44.0143 | 0.1 | 60 | COMPLETE | 0.1104 | 3.0529 | 0.9998 | 44.0143 | 360 | 60 |
| 7037 | 2025-12-05 | 09:21 | 60A-1127 | C4-06 | B | 43.9857 | 0.1 | 60 | COMPLETE | 0.1101 | 3.0429 | 0.9997 | 43.9857 | 360 | 60 |
| 7038 | 2025-12-05 | 11:06 | 60A-1127 | C4-06 | C | 44.0286 | 0.1 | 60 | COMPLETE | 0.1099 | 3.0386 | 0.9992 | 44.0286 | 360 | 60 |
| 7102 | 2025-12-05 | 07:40 | 60A-1163 | C5-05 | A | 44.0286 | 0.1 | 60 | COMPLETE | 0.0936 | 2.59 | 0.9998 | 44.0286 | 360 | 60 |
| 7103 | 2025-12-05 | 09:25 | 60A-1163 | C5-05 | B | 44 | 0.1 | 60 | COMPLETE | 0.0937 | 2.5886 | 0.9994 | 44 | 360 | 60 |
| 7104 | 2025-12-05 | 11:10 | 60A-1163 | C5-05 | C | 44.0143 | 0.1 | 60 | COMPLETE | 0.0939 | 2.5971 | 1.0006 | 44.0143 | 360 | 60 |
| 7039 | 2025-12-08 | 07:51 | 60A-1127 | C2-01 | A | 43.9714 | 0.05 | 60 | COMPLETE | 1.3307 | 18.39 | 1.0004 | 43.9714 | 180 | 120 |
| 7040 | 2025-12-08 | 09:36 | 60A-1127 | C2-01 | B | 44.0143 | 0.05 | 60 | COMPLETE | 1.3368 | 18.4814 | 0.9998 | 44.0143 | 180 | 120 |
| 7041 | 2025-12-08 | 11:21 | 60A-1127 | C2-01 | C | 44 | 0.05 | 60 | COMPLETE | 1.3332 | 18.43 | 1 | 44 | 180 | 120 |

… (96 more rows and more columns in the original file)

**Sheet: Tan delta**

| VLF tan delta: all 3,624 readings by test and voltage step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Eight readings per step, units of 10^-3. Standard deviation is the sample value (n-1). With the population formula (n), C5-04 A is 0.142 and still exceeds 0.10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Date | Set | Section | Phase | Step | Indicated kV (mean) | Reading 1 | Reading 2 | Reading 3 | Reading 4 | Reading 5 | Reading 6 | Reading 7 | Reading 8 | Mean |
| 7001 | 2025-11-18 | 60A-1127 | C1-01 | A | 1 | 9.9875 | 0.669 | 0.666 | 0.671 | 0.665 | 0.642 | 0.657 | 0.663 | 0.655 | 0.661 |
| 7001 | 2025-11-18 | 60A-1127 | C1-01 | A | 2 | 20.0125 | 0.739 | 0.746 | 0.74 | 0.731 | 0.75 | 0.738 | 0.699 | 0.736 | 0.7349 |
| 7001 | 2025-11-18 | 60A-1127 | C1-01 | A | 3 | 30 | 0.796 | 0.814 | 0.821 | 0.817 | 0.817 | 0.798 | 0.778 | 0.792 | 0.8041 |
| 7002 | 2025-11-18 | 60A-1127 | C1-01 | B | 1 | 9.9875 | 0.532 | 0.522 | 0.505 | 0.52 | 0.512 | 0.517 | 0.512 | 0.516 | 0.517 |
| 7002 | 2025-11-18 | 60A-1127 | C1-01 | B | 2 | 19.975 | 0.583 | 0.579 | 0.593 | 0.569 | 0.593 | 0.591 | 0.579 | 0.591 | 0.5847 |
| 7002 | 2025-11-18 | 60A-1127 | C1-01 | B | 3 | 30.0125 | 0.644 | 0.635 | 0.653 | 0.648 | 0.639 | 0.664 | 0.69 | 0.646 | 0.6524 |
| 7003 | 2025-11-18 | 60A-1127 | C1-01 | C | 1 | 10 | 0.786 | 0.783 | 0.797 | 0.781 | 0.789 | 0.791 | 0.793 | 0.799 | 0.7899 |
| 7003 | 2025-11-18 | 60A-1127 | C1-01 | C | 2 | 19.975 | 0.854 | 0.837 | 0.842 | 0.844 | 0.842 | 0.844 | 0.848 | 0.838 | 0.8436 |
| 7003 | 2025-11-18 | 60A-1127 | C1-01 | C | 3 | 29.9875 | 0.893 | 0.887 | 0.882 | 0.89 | 0.891 | 0.89 | 0.888 | 0.895 | 0.8895 |
| 7004 | 2025-11-19 | 60A-1127 | C1-02 | A | 1 | 10.0125 | 0.523 | 0.529 | 0.501 | 0.553 | 0.559 | 0.522 | 0.49 | 0.52 | 0.5246 |
| 7004 | 2025-11-19 | 60A-1127 | C1-02 | A | 2 | 20 | 0.595 | 0.58 | 0.605 | 0.612 | 0.64 | 0.58 | 0.611 | 0.579 | 0.6002 |
| 7004 | 2025-11-19 | 60A-1127 | C1-02 | A | 3 | 29.9875 | 0.655 | 0.665 | 0.66 | 0.641 | 0.647 | 0.7 | 0.66 | 0.669 | 0.6621 |
| 7005 | 2025-11-19 | 60A-1127 | C1-02 | B | 1 | 10.0125 | 0.699 | 0.71 | 0.704 | 0.733 | 0.725 | 0.701 | 0.717 | 0.733 | 0.7153 |
| 7005 | 2025-11-19 | 60A-1127 | C1-02 | B | 2 | 19.9875 | 0.782 | 0.774 | 0.784 | 0.791 | 0.761 | 0.771 | 0.774 | 0.761 | 0.7748 |
| 7005 | 2025-11-19 | 60A-1127 | C1-02 | B | 3 | 29.9875 | 0.833 | 0.86 | 0.882 | 0.886 | 0.864 | 0.838 | 0.847 | 0.862 | 0.859 |
| 7006 | 2025-11-19 | 60A-1127 | C1-02 | C | 1 | 10.025 | 0.575 | 0.562 | 0.569 | 0.545 | 0.535 | 0.574 | 0.561 | 0.568 | 0.5611 |
| 7006 | 2025-11-19 | 60A-1127 | C1-02 | C | 2 | 20.025 | 0.583 | 0.605 | 0.564 | 0.571 | 0.614 | 0.601 | 0.586 | 0.592 | 0.5895 |
| 7006 | 2025-11-19 | 60A-1127 | C1-02 | C | 3 | 30 | 0.624 | 0.626 | 0.605 | 0.613 | 0.616 | 0.621 | 0.627 | 0.613 | 0.6181 |
| 7007 | 2025-11-20 | 60A-1127 | C1-04 | A | 1 | 10.025 | 0.603 | 0.6 | 0.613 | 0.636 | 0.669 | 0.65 | 0.616 | 0.62 | 0.6259 |
| 7007 | 2025-11-20 | 60A-1127 | C1-04 | A | 2 | 20 | 0.727 | 0.753 | 0.695 | 0.688 | 0.723 | 0.706 | 0.724 | 0.723 | 0.7174 |
| 7007 | 2025-11-20 | 60A-1127 | C1-04 | A | 3 | 30 | 0.795 | 0.777 | 0.771 | 0.785 | 0.75 | 0.784 | 0.812 | 0.799 | 0.7841 |
| 7008 | 2025-11-20 | 60A-1127 | C1-04 | B | 1 | 10.0125 | 0.681 | 0.675 | 0.68 | 0.697 | 0.689 | 0.682 | 0.678 | 0.681 | 0.6829 |
| 7008 | 2025-11-20 | 60A-1127 | C1-04 | B | 2 | 20.025 | 0.716 | 0.699 | 0.715 | 0.715 | 0.723 | 0.717 | 0.712 | 0.712 | 0.7136 |
| 7008 | 2025-11-20 | 60A-1127 | C1-04 | B | 3 | 30.025 | 0.746 | 0.737 | 0.759 | 0.773 | 0.755 | 0.749 | 0.762 | 0.739 | 0.7525 |
| 7009 | 2025-11-20 | 60A-1127 | C1-04 | C | 1 | 10 | 0.735 | 0.71 | 0.753 | 0.729 | 0.712 | 0.731 | 0.713 | 0.756 | 0.7299 |
| 7009 | 2025-11-20 | 60A-1127 | C1-04 | C | 2 | 20.0125 | 0.773 | 0.758 | 0.785 | 0.761 | 0.777 | 0.779 | 0.786 | 0.791 | 0.7762 |
| 7009 | 2025-11-20 | 60A-1127 | C1-04 | C | 3 | 29.975 | 0.819 | 0.817 | 0.805 | 0.817 | 0.805 | 0.798 | 0.808 | 0.806 | 0.8094 |
| 7010 | 2025-11-20 | 60A-1127 | C1-05 | A | 1 | 10 | 0.588 | 0.579 | 0.577 | 0.605 | 0.587 | 0.621 | 0.604 | 0.559 | 0.59 |
| 7010 | 2025-11-20 | 60A-1127 | C1-05 | A | 2 | 19.9875 | 0.681 | 0.634 | 0.66 | 0.615 | 0.642 | 0.635 | 0.631 | 0.672 | 0.6462 |
| 7010 | 2025-11-20 | 60A-1127 | C1-05 | A | 3 | 29.9875 | 0.751 | 0.748 | 0.682 | 0.754 | 0.78 | 0.714 | 0.711 | 0.689 | 0.7286 |
| 7011 | 2025-11-20 | 60A-1127 | C1-05 | B | 1 | 10.0125 | 0.768 | 0.758 | 0.774 | 0.774 | 0.775 | 0.755 | 0.773 | 0.768 | 0.7681 |
| 7011 | 2025-11-20 | 60A-1127 | C1-05 | B | 2 | 20.0375 | 0.797 | 0.805 | 0.816 | 0.814 | 0.792 | 0.797 | 0.807 | 0.801 | 0.8036 |
| 7011 | 2025-11-20 | 60A-1127 | C1-05 | B | 3 | 29.9625 | 0.833 | 0.842 | 0.842 | 0.837 | 0.843 | 0.846 | 0.834 | 0.832 | 0.8386 |
| 7012 | 2025-11-20 | 60A-1127 | C1-05 | C | 1 | 10.0125 | 0.65 | 0.655 | 0.674 | 0.663 | 0.653 | 0.669 | 0.653 | 0.663 | 0.66 |
| 7012 | 2025-11-20 | 60A-1127 | C1-05 | C | 2 | 20 | 0.729 | 0.728 | 0.732 | 0.732 | 0.734 | 0.724 | 0.737 | 0.72 | 0.7295 |
| 7012 | 2025-11-20 | 60A-1127 | C1-05 | C | 3 | 30.0125 | 0.808 | 0.8 | 0.799 | 0.792 | 0.797 | 0.798 | 0.795 | 0.811 | 0.8 |
| 7013 | 2025-11-24 | 60A-1127 | C1-06 | A | 1 | 9.975 | 0.648 | 0.64 | 0.636 | 0.631 | 0.643 | 0.62 | 0.637 | 0.629 | 0.6355 |
| 7013 | 2025-11-24 | 60A-1127 | C1-06 | A | 2 | 19.9875 | 0.714 | 0.699 | 0.703 | 0.696 | 0.695 | 0.715 | 0.712 | 0.695 | 0.7036 |
| 7013 | 2025-11-24 | 60A-1127 | C1-06 | A | 3 | 30.025 | 0.768 | 0.788 | 0.794 | 0.769 | 0.786 | 0.776 | 0.789 | 0.77 | 0.78 |
| 7014 | 2025-11-24 | 60A-1127 | C1-06 | B | 1 | 9.975 | 0.627 | 0.629 | 0.61 | 0.618 | 0.64 | 0.62 | 0.634 | 0.649 | 0.6284 |
| 7014 | 2025-11-24 | 60A-1127 | C1-06 | B | 2 | 19.9875 | 0.696 | 0.725 | 0.688 | 0.718 | 0.715 | 0.689 | 0.683 | 0.697 | 0.7014 |
| 7014 | 2025-11-24 | 60A-1127 | C1-06 | B | 3 | 29.975 | 0.801 | 0.761 | 0.77 | 0.776 | 0.767 | 0.774 | 0.794 | 0.78 | 0.7779 |
| 7015 | 2025-11-24 | 60A-1127 | C1-06 | C | 1 | 10 | 0.618 | 0.6 | 0.666 | 0.601 | 0.585 | 0.668 | 0.618 | 0.628 | 0.623 |
| 7015 | 2025-11-24 | 60A-1127 | C1-06 | C | 2 | 20 | 0.646 | 0.628 | 0.627 | 0.701 | 0.667 | 0.618 | 0.684 | 0.648 | 0.6524 |
| 7015 | 2025-11-24 | 60A-1127 | C1-06 | C | 3 | 30.0125 | 0.695 | 0.694 | 0.689 | 0.717 | 0.739 | 0.723 | 0.684 | 0.667 | 0.701 |
| 7016 | 2025-11-25 | 60A-1127 | C1-03 | A | 1 | 10.0125 | 0.62 | 0.58 | 0.6 | 0.578 | 0.594 | 0.619 | 0.581 | 0.582 | 0.5942 |
| 7016 | 2025-11-25 | 60A-1127 | C1-03 | A | 2 | 20.0125 | 0.624 | 0.622 | 0.647 | 0.624 | 0.627 | 0.634 | 0.605 | 0.643 | 0.6282 |
| 7016 | 2025-11-25 | 60A-1127 | C1-03 | A | 3 | 29.9875 | 0.641 | 0.668 | 0.663 | 0.689 | 0.688 | 0.662 | 0.681 | 0.678 | 0.6713 |
| 7017 | 2025-11-25 | 60A-1127 | C1-03 | B | 1 | 10 | 0.684 | 0.658 | 0.68 | 0.664 | 0.67 | 0.628 | 0.664 | 0.655 | 0.6629 |
| 7017 | 2025-11-25 | 60A-1127 | C1-03 | B | 2 | 19.9625 | 0.718 | 0.717 | 0.736 | 0.71 | 0.749 | 0.788 | 0.711 | 0.693 | 0.7278 |
| 7017 | 2025-11-25 | 60A-1127 | C1-03 | B | 3 | 30 | 0.823 | 0.783 | 0.809 | 0.788 | 0.81 | 0.773 | 0.802 | 0.804 | 0.799 |
| 7018 | 2025-11-25 | 60A-1127 | C1-03 | C | 1 | 10 | 0.758 | 0.772 | 0.771 | 0.75 | 0.777 | 0.754 | 0.751 | 0.766 | 0.7624 |
| 7018 | 2025-11-25 | 60A-1127 | C1-03 | C | 2 | 20.0375 | 0.843 | 0.873 | 0.801 | 0.825 | 0.84 | 0.823 | 0.851 | 0.853 | 0.8386 |
| 7018 | 2025-11-25 | 60A-1127 | C1-03 | C | 3 | 30.0125 | 0.866 | 0.912 | 0.925 | 0.902 | 0.915 | 0.911 | 0.872 | 0.936 | 0.9049 |
| 7019 | 2025-12-01 | 60A-1127 | C4-01 | A | 1 | 10.0375 | 0.799 | 0.787 | 0.8 | 0.788 | 0.801 | 0.788 | 0.807 | 0.8 | 0.7963 |
| 7019 | 2025-12-01 | 60A-1127 | C4-01 | A | 2 | 20 | 0.845 | 0.824 | 0.833 | 0.841 | 0.832 | 0.811 | 0.848 | 0.831 | 0.8331 |
| 7019 | 2025-12-01 | 60A-1127 | C4-01 | A | 3 | 30 | 0.886 | 0.882 | 0.875 | 0.883 | 0.881 | 0.889 | 0.896 | 0.874 | 0.8832 |

… (396 more rows and more columns in the original file)

**Sheet: Length check**

| Installed length: cable schedule, jacket footage marks and measured capacitance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Capacitance length = measured capacitance / maker's value. Reels are within 2% of nominal and marks are within 1%, so the two should agree within about 3%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Length used = schedule, unless the footage marks differ from it by more than 5%. The only such section is C4-04. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Cable | Schedule length (ft) | Marks A (ft) | Marks B (ft) | Marks C (ft) | Marks mean / schedule | Length used (ft) | Cap. A (microfarad) | Cap. B (microfarad) | Cap. C (microfarad) | Cap. length A (ft) | Cap. length B (ft) | Cap. length C (ft) | Coverage A | Coverage B |
| C1-01 | 1250 kcmil Al | 12400 | 12405 | 12394 | 12409 | 1.0002 | 12400 | 1.1906 | 1.1833 | 1.192 | 12585.8 | 12508.5 | 12600.1 | 1.015 | 1.0088 |
| C1-02 | 1250 kcmil Al | 1940 | 1939 | 1942 | 1934 | 0.9991 | 1940 | 0.1823 | 0.1823 | 0.1813 | 1927.21 | 1927.36 | 1916.94 | 0.9934 | 0.9935 |
| C1-03 | 500 kcmil Al | 2260 | 2262 | 2254 | 2268 | 1.0006 | 2260 | 0.146 | 0.1459 | 0.1467 | 2262.9 | 2262.02 | 2274.64 | 1.0013 | 1.0009 |
| C1-04 | 500 kcmil Al | 1880 | 1885 | 1881 | 1878 | 1.0007 | 1880 | 0.1226 | 0.1228 | 0.1223 | 1901.44 | 1904.54 | 1895.46 | 1.0114 | 1.0131 |
| C1-05 | 4/0 AWG Al | 2050 | 2055 | 2056 | 2048 | 1.0015 | 2050 | 0.0993 | 0.0991 | 0.0992 | 2039.01 | 2034.91 | 2036.08 | 0.9946 | 0.9926 |
| C1-06 | 4/0 AWG Al | 2310 | 2315 | 2312 | 2310 | 1.001 | 2310 | 0.1122 | 0.1127 | 0.1124 | 2304.49 | 2313.88 | 2307.13 | 0.9976 | 1.0017 |
| C2-01 | 1250 kcmil Al | 14150 | 14160 | 14177 | 14158 | 1.0011 | 14150 | 1.3307 | 1.3368 | 1.3332 | 14066.6 | 14130.9 | 14093.3 | 0.9941 | 0.9987 |
| C2-02 | 500 kcmil Al | 2480 | 2476 | 2480 | 2479 | 0.9993 | 2480 | 0.1595 | 0.1605 | 0.1601 | 2472.87 | 2488.82 | 2481.95 | 0.9971 | 1.0036 |
| C2-03 | 4/0 AWG Al | 1910 | 1913 | 1905 | 1915 | 1.0005 | 1910 | 0.0938 | 0.0933 | 0.094 | 1926.96 | 1915.81 | 1929.6 | 1.0089 | 1.003 |
| C2-04 | 4/0 AWG Al | 2140 | 2140 | 2137 | 2146 | 1.0005 | 2140 | 0.1043 | 0.1042 | 0.1043 | 2141.1 | 2139.92 | 2141.1 | 1.0005 | 1 |
| C2-05 | 500 kcmil Al | 3060 | 3057 | 3066 | 3054 | 0.9997 | 3060 | 0.1953 | 0.1959 | 0.1952 | 3028.35 | 3036.77 | 3026.14 | 0.9897 | 0.9924 |
| C2-06 | 4/0 AWG Al | 1870 | 1878 | 1877 | 1868 | 1.0023 | 1870 | 0.0928 | 0.0926 | 0.0921 | 1905.84 | 1901.44 | 1892.05 | 1.0192 | 1.0168 |
| C2-07 | 4/0 AWG Al | 2220 | 2220 | 2217 | 2226 | 1.0005 | 2220 | 0.1075 | 0.1073 | 0.1076 | 2207.98 | 2203.87 | 2209.15 | 0.9946 | 0.9927 |
| C3-01 | 1250 kcmil Al | 9480 | 9475 | 9503 | 9490 | 1.001 | 9480 | 0.9007 | 0.5247 | 0.9016 | 9521.14 | 5546.06 | 9530.66 | 1.0043 | 0.585 |
| C3-02 | 1250 kcmil Al | 1985 | 1985 | 1992 | 1980 | 1.0003 | 1985 | 0.1872 | 0.1882 | 0.1868 | 1979.31 | 1988.98 | 1974.18 | 0.9971 | 1.002 |
| C3-03 | 500 kcmil Al | 2115 | 2119 | 2119 | 2122 | 1.0024 | 2115 | 0.1355 | 0.1353 | 0.1352 | 2100.11 | 2097.01 | 2095.9 | 0.993 | 0.9915 |
| C3-04 | 500 kcmil Al | 2640 | 2642 | 2638 | 2646 | 1.0008 | 2640 | 0.1726 | 0.1719 | 0.1726 | 2675.53 | 2664.67 | 2675.3 | 1.0135 | 1.0093 |
| C3-05 | 4/0 AWG Al | 1890 | 1897 | 1893 | 1894 | 1.0025 | 1890 | 0.0922 | 0.0922 | 0.0926 | 1893.81 | 1894.1 | 1900.85 | 1.002 | 1.0022 |
| C3-06 | 4/0 AWG Al | 3420 | 3415 | 3416 | 3429 | 1 | 3420 | 0.1666 | 0.1668 | 0.1672 | 3421.24 | 3425.93 | 3433.85 | 1.0004 | 1.0017 |
| C4-01 | 1250 kcmil Al | 6900 | 6908 | 6903 | 6918 | 1.0014 | 6900 | 0.6468 | 0.6474 | 0.6501 | 6836.76 | 6843.25 | 6872.09 | 0.9908 | 0.9918 |
| C4-02 | 1250 kcmil Al | 2020 | 2029 | 2023 | 2028 | 1.0033 | 2020 | 0.1913 | 0.1913 | 0.192 | 2021.75 | 2021.9 | 2030.05 | 1.0009 | 1.0009 |
| C4-03 | 500 kcmil Al | 1960 | 1956 | 1954 | 1966 | 0.9993 | 1960 | 0.1278 | 0.1278 | 0.1283 | 1980.73 | 1980.95 | 1988.93 | 1.0106 | 1.0107 |
| C4-04 | 500 kcmil Al | 3260 | 3855 | 3846 | 3853 | 1.1814 | 3851 | 0.2515 | 0.2518 | 0.2524 | 3899 | 3903.43 | 3913.4 | 1.0125 | 1.0136 |
| C4-05 | 4/0 AWG Al | 2110 | 2117 | 2109 | 2108 | 1.0006 | 2110 | 0.1034 | 0.103 | 0.1032 | 2122.32 | 2115.87 | 2118.8 | 1.0058 | 1.0028 |
| C4-06 | 4/0 AWG Al | 2275 | 2282 | 2271 | 2269 | 0.9996 | 2275 | 0.1104 | 0.1101 | 0.1099 | 2267.23 | 2261.37 | 2257.26 | 0.9966 | 0.994 |
| C5-01 | 1250 kcmil Al | 11900 | 11901 | 11916 | 11912 | 1.0008 | 11900 | 1.1339 | 1.1403 | 1.1339 | 11986.3 | 12053.7 | 11986.3 | 1.0072 | 1.0129 |
| C5-02 | 1250 kcmil Al | 2075 | 2083 | 2081 | 2074 | 1.0021 | 2075 | 0.1952 | 0.1943 | 0.1942 | 2063.73 | 2053.76 | 2053.01 | 0.9946 | 0.9898 |
| C5-03 | 500 kcmil Al | 2350 | 2358 | 2355 | 2353 | 1.0023 | 2350 | 0.1533 | 0.1534 | 0.1528 | 2376.3 | 2377.63 | 2368.99 | 1.0112 | 1.0118 |
| C5-04 | 500 kcmil Al | 3980 | 3977 | 3987 | 3988 | 1.001 | 3980 | 0.2575 | 0.2585 | 0.2591 | 3992.91 | 4008.19 | 4017.72 | 1.0032 | 1.0071 |
| C5-05 | 4/0 AWG Al | 1925 | 1926 | 1927 | 1931 | 1.0016 | 1925 | 0.0936 | 0.0937 | 0.0939 | 1922.85 | 1923.73 | 1927.25 | 0.9989 | 0.9993 |
| C5-06 | 4/0 AWG Al | 2180 | 2179 | 2188 | 2174 | 1.0002 | 2180 | 0.107 | 0.1073 | 0.1064 | 2197.42 | 2202.7 | 2184.51 | 1.008 | 1.0104 |
| C6-01 | 1250 kcmil Al | 8300 | 8307 | 8300 | 8315 | 1.0009 | 8300 | 0.79 | 0.7899 | 0.79 | 8350.5 | 8349.89 | 8351.25 | 1.0061 | 1.006 |
| C6-02 | 1250 kcmil Al | 1890 | 1899 | 1899 | 1887 | 1.0026 | 1890 | 0.1816 | 0.1816 | 0.1803 | 1919.96 | 1919.21 | 1906.07 | 1.0159 | 1.0155 |
| C6-03 | 500 kcmil Al | 2730 | 2730 | 2727 | 2737 | 1.0005 | 2730 | 0.178 | 0.1772 | 0.1783 | 2759.47 | 2746.62 | 2764.56 | 1.0108 | 1.0061 |
| C6-04 | 500 kcmil Al | 2045 | 2049 | 2051 | 2047 | 1.002 | 2045 | 0.1329 | 0.1327 | 0.1328 | 2060.91 | 2057.36 | 2058.25 | 1.0078 | 1.006 |
| C6-05 | 4/0 AWG Al | 2390 | 2393 | 2384 | 2389 | 0.9994 | 2390 | 0.1168 | 0.1164 | 0.1167 | 2398.36 | 2390.14 | 2396.89 | 1.0035 | 1.0001 |
| C6-06 | 4/0 AWG Al | 1975 | 1984 | 1977 | 1972 | 1.0014 | 1975 | 0.0972 | 0.0971 | 0.0967 | 1995.31 | 1994.13 | 1986.21 | 1.0103 | 1.0097 |
| C7-01 | 1250 kcmil Al | 7750 | 7745 | 7749 | 7756 | 1 | 7750 | 0.7282 | 0.7292 | 0.7311 | 7697.98 | 7708.09 | 7727.88 | 0.9933 | 0.9946 |
| C7-02 | 500 kcmil Al | 2860 | 2866 | 2856 | 2855 | 0.9997 | 2860 | 0.1843 | 0.1839 | 0.1843 | 2856.92 | 2851.61 | 2856.92 | 0.9989 | 0.9971 |
| C7-03 | 4/0 AWG Al | 1930 | 1925 | 1939 | 1939 | 1.0022 | 1930 | 0.0929 | 0.094 | 0.0941 | 1907.6 | 1929.89 | 1931.94 | 0.9884 | 0.9999 |
| C7-04 | 4/0 AWG Al | 2085 | 2079 | 2084 | 2080 | 0.9981 | 2085 | 0.1019 | 0.1024 | 0.102 | 2092.7 | 2101.79 | 2093.87 | 1.0037 | 1.0081 |
| C7-05 | 500 kcmil Al | 3310 | 3316 | 3311 | 3316 | 1.0013 | 3310 | 0.2158 | 0.2163 | 0.2163 | 3346.4 | 3353.93 | 3353.05 | 1.011 | 1.0133 |
| C7-06 | 4/0 AWG Al | 2005 | 2002 | 2012 | 2000 | 0.9998 | 2005 | 0.0984 | 0.0987 | 0.0982 | 2020.24 | 2027.57 | 2017.31 | 1.0076 | 1.0113 |
| C7-07 | 4/0 AWG Al | 2440 | 2442 | 2438 | 2437 | 0.9996 | 2440 | 0.1189 | 0.1184 | 0.1184 | 2442.07 | 2430.62 | 2432.09 | 1.0008 | 0.9962 |
| C8-01 | 1250 kcmil Al | 9900 | 9895 | 9905 | 9914 | 1.0005 | 9900 | 0.9421 | 0.9457 | 0.9466 | 9959.08 | 9997.28 | 10006.2 | 1.006 | 1.0098 |
| C8-02 | 1250 kcmil Al | 2160 | 2163 | 2162 | 2159 | 1.0006 | 2160 | 0.205 | 0.2043 | 0.2036 | 2166.57 | 2159.17 | 2151.92 | 1.003 | 0.9996 |
| C8-03 | 500 kcmil Al | 1995 | 2002 | 1993 | 2003 | 1.0022 | 1995 | 0.1309 | 0.1301 | 0.1307 | 2029.46 | 2016.83 | 2026.36 | 1.0173 | 1.0109 |
| C8-04 | 500 kcmil Al | 3870 | 3874 | 3862 | 3873 | 0.9999 | 3870 | 0.2502 | 0.2497 | 0.2504 | 3879.51 | 3871.98 | 3881.73 | 1.0025 | 1.0005 |
| C8-05 | 4/0 AWG Al | 2030 | 2036 | 2027 | 2026 | 0.9998 | 2030 | 0.099 | 0.0984 | 0.0985 | 2033.15 | 2019.95 | 2023.47 | 1.0016 | 0.995 |
| C8-06 | 4/0 AWG Al | 2265 | 2265 | 2260 | 2267 | 0.9996 | 2265 | 0.111 | 0.1107 | 0.1112 | 2279.55 | 2272.51 | 2283.66 | 1.0064 | 1.0033 |

… (more columns in the original file)

**Sheet: Reel marks**

| Reel pull record: jacket footage marks at cut ends |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Length = end mark less start mark. Source: as-built cable schedule Rev B, Reel Pulls sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Leg | Pull | Cable | A reel | A start | A end | B reel | B start | B end | C reel | C start | C end | A length (ft) | B length (ft) | C length (ft) |
| C1-01 | - | 1 | 1250 kcmil Al | R41022 | 0 | 2450 | R41025 | 0 | 2450 | R41026 | 417 | 2877 | 2450 | 2450 | 2460 |
| C1-01 | - | 2 | 1250 kcmil Al | R41029 | 653 | 3059 | R41031 | 0 | 2399 | R41033 | 57 | 2452 | 2406 | 2399 | 2395 |
| C1-01 | - | 3 | 1250 kcmil Al | R41035 | 0 | 2514 | R41036 | 0 | 2511 | R41038 | 0 | 2510 | 2514 | 2511 | 2510 |
| C1-01 | - | 4 | 1250 kcmil Al | R41040 | 814 | 3373 | R41042 | 105 | 2662 | R41044 | 0 | 2563 | 2559 | 2557 | 2563 |
| C1-01 | - | 5 | 1250 kcmil Al | R41045 | 0 | 2476 | R41047 | 261 | 2738 | R41049 | 0 | 2481 | 2476 | 2477 | 2481 |
| C1-02 | - | 1 | 1250 kcmil Al | R41050 | 0 | 1939 | R41052 | 65 | 2007 | R41054 | 541 | 2475 | 1939 | 1942 | 1934 |
| C1-03 | - | 1 | 500 kcmil Al | R41056 | 878 | 3140 | R41057 | 820 | 3074 | R41059 | 659 | 2927 | 2262 | 2254 | 2268 |
| C1-04 | - | 1 | 500 kcmil Al | R41061 | 0 | 1885 | R41062 | 641 | 2522 | R41063 | 0 | 1878 | 1885 | 1881 | 1878 |
| C1-05 | - | 1 | 4/0 AWG Al | K41065 | 0 | 2055 | K41068 | 0 | 2056 | K41069 | 896 | 2944 | 2055 | 2056 | 2048 |
| C1-06 | - | 1 | 4/0 AWG Al | K41071 | 0 | 2315 | K41073 | 287 | 2599 | K41075 | 183 | 2493 | 2315 | 2312 | 2310 |
| C2-01 | - | 1 | 1250 kcmil Al | R41077 | 0 | 2813 | R41078 | 0 | 2817 | R41079 | 37 | 2851 | 2813 | 2817 | 2814 |
| C2-01 | - | 2 | 1250 kcmil Al | R41080 | 0 | 2871 | R41083 | 0 | 2882 | R41086 | 0 | 2877 | 2871 | 2882 | 2877 |
| C2-01 | - | 3 | 1250 kcmil Al | R41088 | 92 | 2965 | R41089 | 120 | 2981 | R41090 | 327 | 3196 | 2873 | 2861 | 2869 |
| C2-01 | - | 4 | 1250 kcmil Al | R41091 | 336 | 3247 | R41092 | 116 | 3031 | R41093 | 502 | 3409 | 2911 | 2915 | 2907 |
| C2-01 | - | 5 | 1250 kcmil Al | R41096 | 294 | 2986 | R41097 | 332 | 3034 | R41098 | 323 | 3014 | 2692 | 2702 | 2691 |
| C2-02 | - | 1 | 500 kcmil Al | R41101 | 533 | 3009 | R41103 | 562 | 3042 | R41106 | 526 | 3005 | 2476 | 2480 | 2479 |
| C2-03 | - | 1 | 4/0 AWG Al | K41108 | 13 | 1926 | K41110 | 0 | 1905 | K41111 | 458 | 2373 | 1913 | 1905 | 1915 |
| C2-04 | - | 1 | 4/0 AWG Al | K41114 | 719 | 2859 | K41115 | 137 | 2274 | K41116 | 222 | 2368 | 2140 | 2137 | 2146 |
| C2-05 | - | 1 | 500 kcmil Al | R41118 | 0 | 3057 | R41120 | 495 | 3561 | R41123 | 49 | 3103 | 3057 | 3066 | 3054 |
| C2-06 | - | 1 | 4/0 AWG Al | K41126 | 0 | 1878 | K41127 | 463 | 2340 | K41129 | 0 | 1868 | 1878 | 1877 | 1868 |
| C2-07 | - | 1 | 4/0 AWG Al | K41131 | 0 | 2220 | K41134 | 0 | 2217 | K41135 | 775 | 3001 | 2220 | 2217 | 2226 |
| C3-01 | a | 1 | 1250 kcmil Al | R41137 | 486 | 3330 | R41139 | 0 | 2854 | R41141 | 388 | 3240 | 2844 | 2854 | 2852 |
| C3-01 | a | 2 | 1250 kcmil Al | R41143 | 407 | 3088 | R41146 | 454 | 3145 | R41149 | 184 | 2866 | 2681 | 2691 | 2682 |
| C3-01 | b | 1 | 1250 kcmil Al | R41150 | 440 | 2450 | R41152 | 893 | 2912 | R41154 | 288 | 2298 | 2010 | 2019 | 2010 |
| C3-01 | b | 2 | 1250 kcmil Al | R41157 | 503 | 2443 | R41160 | 635 | 2574 | R41162 | 0 | 1946 | 1940 | 1939 | 1946 |
| C3-02 | - | 1 | 1250 kcmil Al | R41164 | 0 | 1985 | R41167 | 0 | 1992 | R41169 | 624 | 2604 | 1985 | 1992 | 1980 |
| C3-03 | - | 1 | 500 kcmil Al | R41170 | 128 | 2247 | R41172 | 440 | 2559 | R41174 | 364 | 2486 | 2119 | 2119 | 2122 |
| C3-04 | - | 1 | 500 kcmil Al | R41177 | 771 | 3413 | R41180 | 417 | 3055 | R41181 | 0 | 2646 | 2642 | 2638 | 2646 |
| C3-05 | - | 1 | 4/0 AWG Al | K41184 | 50 | 1947 | K41187 | 0 | 1893 | K41190 | 450 | 2344 | 1897 | 1893 | 1894 |
| C3-06 | - | 1 | 4/0 AWG Al | K41191 | 493 | 3908 | K41193 | 0 | 3416 | K41195 | 0 | 3429 | 3415 | 3416 | 3429 |
| C4-01 | - | 1 | 1250 kcmil Al | R41197 | 82 | 2305 | R41200 | 0 | 2223 | R41202 | 0 | 2226 | 2223 | 2223 | 2226 |
| C4-01 | - | 2 | 1250 kcmil Al | R41203 | 0 | 2328 | R41205 | 0 | 2323 | R41207 | 0 | 2333 | 2328 | 2323 | 2333 |
| C4-01 | - | 3 | 1250 kcmil Al | R41210 | 0 | 2357 | R41212 | 0 | 2357 | R41215 | 804 | 3163 | 2357 | 2357 | 2359 |
| C4-02 | - | 1 | 1250 kcmil Al | R41216 | 359 | 2388 | R41218 | 621 | 2644 | R41219 | 0 | 2028 | 2029 | 2023 | 2028 |
| C4-03 | - | 1 | 500 kcmil Al | R41220 | 131 | 2087 | R41221 | 803 | 2757 | R41222 | 0 | 1966 | 1956 | 1954 | 1966 |
| C4-04 | - | 1 | 500 kcmil Al | R41223 | 707 | 2644 | R41226 | 609 | 2532 | R41228 | 492 | 2425 | 1937 | 1923 | 1933 |
| C4-04 | - | 2 | 500 kcmil Al | R41230 | 204 | 2122 | R41233 | 0 | 1923 | R41236 | 669 | 2589 | 1918 | 1923 | 1920 |
| C4-05 | - | 1 | 4/0 AWG Al | K41237 | 680 | 2797 | K41240 | 230 | 2339 | K41241 | 0 | 2108 | 2117 | 2109 | 2108 |
| C4-06 | - | 1 | 4/0 AWG Al | K41243 | 0 | 2282 | K41246 | 0 | 2271 | K41249 | 0 | 2269 | 2282 | 2271 | 2269 |
| C5-01 | a | 1 | 1250 kcmil Al | R41252 | 0 | 2110 | R41255 | 0 | 2121 | R41256 | 307 | 2426 | 2110 | 2121 | 2119 |
| C5-01 | a | 2 | 1250 kcmil Al | R41257 | 581 | 2704 | R41259 | 0 | 2123 | R41262 | 438 | 2572 | 2123 | 2123 | 2134 |
| C5-01 | a | 3 | 1250 kcmil Al | R41263 | 0 | 2001 | R41265 | 379 | 2378 | R41266 | 889 | 2893 | 2001 | 1999 | 2004 |
| C5-01 | b | 1 | 1250 kcmil Al | R41267 | 0 | 2768 | R41269 | 502 | 3276 | R41272 | 0 | 2765 | 2768 | 2774 | 2765 |
| C5-01 | b | 2 | 1250 kcmil Al | R41273 | 0 | 2899 | R41275 | 148 | 3047 | R41277 | 0 | 2890 | 2899 | 2899 | 2890 |
| C5-02 | - | 1 | 1250 kcmil Al | R41279 | 0 | 2083 | R41280 | 827 | 2908 | R41283 | 0 | 2074 | 2083 | 2081 | 2074 |
| C5-03 | - | 1 | 500 kcmil Al | R41286 | 377 | 2735 | R41288 | 0 | 2355 | R41290 | 52 | 2405 | 2358 | 2355 | 2353 |
| C5-04 | - | 1 | 500 kcmil Al | R41293 | 0 | 2079 | R41295 | 887 | 2973 | R41297 | 0 | 2079 | 2079 | 2086 | 2079 |
| C5-04 | - | 2 | 500 kcmil Al | R41298 | 0 | 1898 | R41299 | 64 | 1965 | R41301 | 0 | 1909 | 1898 | 1901 | 1909 |
| C5-05 | - | 1 | 4/0 AWG Al | K41304 | 0 | 1926 | K41305 | 0 | 1927 | K41308 | 0 | 1931 | 1926 | 1927 | 1931 |
| C5-06 | - | 1 | 4/0 AWG Al | K41310 | 0 | 2179 | K41311 | 0 | 2188 | K41312 | 725 | 2899 | 2179 | 2188 | 2174 |
| C6-01 | - | 1 | 1250 kcmil Al | R41313 | 597 | 3409 | R41315 | 496 | 3314 | R41317 | 0 | 2813 | 2812 | 2818 | 2813 |
| C6-01 | - | 2 | 1250 kcmil Al | R41318 | 422 | 3229 | R41321 | 873 | 3671 | R41324 | 0 | 2807 | 2807 | 2798 | 2807 |
| C6-01 | - | 3 | 1250 kcmil Al | R41327 | 0 | 2688 | R41330 | 0 | 2684 | R41333 | 672 | 3367 | 2688 | 2684 | 2695 |
| C6-02 | - | 1 | 1250 kcmil Al | R41334 | 359 | 2258 | R41337 | 0 | 1899 | R41340 | 758 | 2645 | 1899 | 1899 | 1887 |
| C6-03 | - | 1 | 500 kcmil Al | R41343 | 0 | 2730 | R41344 | 259 | 2986 | R41347 | 0 | 2737 | 2730 | 2727 | 2737 |
| C6-04 | - | 1 | 500 kcmil Al | R41349 | 274 | 2323 | R41350 | 570 | 2621 | R41351 | 73 | 2120 | 2049 | 2051 | 2047 |
| C6-05 | - | 1 | 4/0 AWG Al | K41353 | 0 | 2393 | K41354 | 100 | 2484 | K41357 | 0 | 2389 | 2393 | 2384 | 2389 |

… (20 more rows in the original file)

**Sheet: Neutral**

| Concentric neutral resistance by phase, corrected to 25 C (spec 3.6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A loop reading is the sum of two phases. Phase A = (AB + CA - BC)/2, phase B = (AB + BC - CA)/2, phase C = (BC + CA - AB)/2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Correction to 25 C for copper: multiply by (234.5 + 25)/(234.5 + T). Sandhill compared uncorrected loops, which averages two phases and reads 4% to 7% low at trench temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Date | Temp. (F) | Cable | Length used (ft) | A-B (ohm) | B-C (ohm) | C-A (ohm) | Factor to 25 C | Calculated, one phase (ohm) | A at 25 C (ohm) | B at 25 C (ohm) | C at 25 C (ohm) | A vs calc. | B vs calc. | C vs calc. |
| C1-01 | 2025-11-17 | 57 | 1250 kcmil Al | 12400 | 2.4385 | 2.4456 | 2.441 | 1.0447 | 1.2772 | 1.2714 | 1.2762 | 1.2788 | -0.0046 | -0.0008 | 0.0013 |
| C1-05 | 2025-11-17 | 57 | 4/0 AWG Al | 2050 | 0.9541 | 0.9563 | 0.9572 | 1.0447 | 0.4981 | 0.4989 | 0.4979 | 0.5012 | 0.0014 | -0.0005 | 0.006 |
| C1-02 | 2025-11-18 | 56 | 1250 kcmil Al | 1940 | 0.3813 | 0.3816 | 0.3815 | 1.0471 | 0.1998 | 0.1996 | 0.1997 | 0.1999 | -0.0012 | -0.0007 | 0.0003 |
| C1-04 | 2025-11-18 | 55 | 500 kcmil Al | 1880 | 0.6022 | 0.6003 | 0.6054 | 1.0494 | 0.314 | 0.3187 | 0.3133 | 0.3167 | 0.015 | -0.0021 | 0.0086 |
| C1-06 | 2025-11-18 | 56 | 4/0 AWG Al | 2310 | 1.0688 | 1.0695 | 1.072 | 1.0471 | 0.5613 | 0.5609 | 0.5582 | 0.5616 | -0.0008 | -0.0055 | 0.0005 |
| C5-01 | 2025-11-20 | 55 | 1250 kcmil Al | 11900 | 2.351 | 2.3494 | 2.3419 | 1.0494 | 1.2257 | 1.2297 | 1.2375 | 1.228 | 0.0032 | 0.0097 | 0.0019 |
| C1-03 | 2025-11-24 | 55 | 500 kcmil Al | 2260 | 0.7146 | 0.7187 | 0.7211 | 1.0494 | 0.3774 | 0.3762 | 0.3737 | 0.3805 | -0.0032 | -0.0099 | 0.0082 |
| C5-02 | 2025-11-24 | 54 | 1250 kcmil Al | 2075 | 0.4047 | 0.4054 | 0.4059 | 1.0518 | 0.2137 | 0.2131 | 0.2126 | 0.2138 | -0.003 | -0.0054 | 0.0005 |
| C4-01 | 2025-11-25 | 54 | 1250 kcmil Al | 6900 | 1.3493 | 1.3531 | 1.3468 | 1.0518 | 0.7107 | 0.7063 | 0.7129 | 0.7103 | -0.0062 | 0.0031 | -0.0006 |
| C4-02 | 2025-11-25 | 54 | 1250 kcmil Al | 2020 | 0.4009 | 0.4019 | 0.401 | 1.0518 | 0.2081 | 0.2104 | 0.2113 | 0.2114 | 0.011 | 0.0156 | 0.0161 |
| C4-03 | 2025-11-25 | 54 | 500 kcmil Al | 1960 | 0.6257 | 0.6262 | 0.6281 | 1.0518 | 0.3273 | 0.3301 | 0.3281 | 0.3306 | 0.0083 | 0.0022 | 0.01 |
| C4-04 | 2025-11-25 | 54 | 500 kcmil Al | 3851 | 1.223 | 1.2281 | 1.2217 | 1.0518 | 0.6431 | 0.6398 | 0.6465 | 0.6452 | -0.0052 | 0.0053 | 0.0032 |
| C5-03 | 2025-12-02 | 53 | 500 kcmil Al | 2350 | 0.742 | 0.7392 | 0.7422 | 1.0542 | 0.3925 | 0.3927 | 0.3895 | 0.3897 | 0.0006 | -0.0075 | -0.0069 |
| C5-05 | 2025-12-02 | 53 | 4/0 AWG Al | 1925 | 0.8867 | 0.8895 | 0.8915 | 1.0542 | 0.4678 | 0.4684 | 0.4663 | 0.4714 | 0.0014 | -0.0031 | 0.0077 |
| C4-05 | 2025-12-03 | 53 | 4/0 AWG Al | 2110 | 0.9749 | 0.9705 | 0.9727 | 1.0542 | 0.5127 | 0.515 | 0.5127 | 0.5104 | 0.0045 | -0.0001 | -0.0046 |
| C5-04 | 2025-12-03 | 52 | 500 kcmil Al | 3980 | 1.2694 | 1.2594 | 1.2586 | 1.0565 | 0.6647 | 0.6702 | 0.671 | 0.6596 | 0.0083 | 0.0096 | -0.0076 |
| C5-06 | 2025-12-03 | 53 | 4/0 AWG Al | 2180 | 1.0051 | 1.0113 | 0.9985 | 1.0542 | 0.5297 | 0.523 | 0.5365 | 0.5296 | -0.0127 | 0.0128 | -0.0003 |
| C1-03 | 2025-12-03 | 53 | 500 kcmil Al | 2260 | 0.7123 | 0.7096 | 0.7153 | 1.0542 | 0.3774 | 0.3784 | 0.3724 | 0.3756 | 0.0027 | -0.0132 | -0.0048 |
| C4-06 | 2025-12-04 | 52 | 4/0 AWG Al | 2275 | 1.0445 | 1.0496 | 1.0484 | 1.0565 | 0.5528 | 0.5511 | 0.5524 | 0.5565 | -0.003 | -0.0007 | 0.0067 |
| C6-01 | 2025-12-04 | 53 | 1250 kcmil Al | 8300 | 1.6089 | 1.6157 | 1.6134 | 1.0542 | 0.8549 | 0.8468 | 0.8492 | 0.854 | -0.0095 | -0.0066 | -0.0011 |
| C2-01 | 2025-12-05 | 52 | 1250 kcmil Al | 14150 | 2.7516 | 2.7594 | 2.7658 | 1.0565 | 1.4574 | 1.457 | 1.4502 | 1.4652 | -0.0003 | -0.005 | 0.0053 |
| C2-03 | 2025-12-05 | 52 | 4/0 AWG Al | 1910 | 0.8835 | 0.8864 | 0.8874 | 1.0565 | 0.4641 | 0.4673 | 0.4662 | 0.4703 | 0.0067 | 0.0045 | 0.0133 |
| C6-02 | 2025-12-05 | 52 | 1250 kcmil Al | 1890 | 0.3686 | 0.3705 | 0.3693 | 1.0565 | 0.1947 | 0.1941 | 0.1954 | 0.1961 | -0.003 | 0.0035 | 0.0073 |
| C2-02 | 2025-12-08 | 51 | 500 kcmil Al | 2480 | 0.7829 | 0.7777 | 0.784 | 1.0589 | 0.4142 | 0.4179 | 0.4112 | 0.4124 | 0.0089 | -0.0072 | -0.0044 |
| C6-03 | 2025-12-08 | 51 | 500 kcmil Al | 2730 | 0.863 | 0.8657 | 0.8652 | 1.0589 | 0.4559 | 0.4567 | 0.4572 | 0.4595 | 0.0017 | 0.0028 | 0.0079 |
| C2-04 | 2025-12-09 | 51 | 4/0 AWG Al | 2140 | 0.9823 | 0.9883 | 0.986 | 1.0589 | 0.52 | 0.5189 | 0.5213 | 0.5252 | -0.0022 | 0.0025 | 0.01 |
| C2-05 | 2025-12-10 | 51 | 500 kcmil Al | 3060 | 0.9659 | 0.9675 | 0.9628 | 1.0589 | 0.511 | 0.5089 | 0.5139 | 0.5106 | -0.0041 | 0.0056 | -0.0008 |
| C2-06 | 2025-12-11 | 51 | 4/0 AWG Al | 1870 | 0.8581 | 0.8547 | 0.8558 | 1.0589 | 0.4544 | 0.4549 | 0.4538 | 0.4513 | 0.0011 | -0.0014 | -0.0068 |
| C2-07 | 2025-12-11 | 51 | 4/0 AWG Al | 2220 | 1.0206 | 1.0147 | 1.0232 | 1.0589 | 0.5395 | 0.5449 | 0.5359 | 0.5386 | 0.01 | -0.0066 | -0.0015 |
| C6-04 | 2025-12-11 | 51 | 500 kcmil Al | 2045 | 0.6527 | 0.6505 | 0.6494 | 1.0589 | 0.3415 | 0.345 | 0.3462 | 0.3427 | 0.0102 | 0.0136 | 0.0034 |
| C3-01 | 2025-12-12 | 50 | 1250 kcmil Al | 9480 | 1.8399 | 1.8451 | 1.8508 | 1.0613 | 0.9764 | 0.9794 | 0.9734 | 0.9849 | 0.003 | -0.0032 | 0.0087 |
| C3-02 | 2025-12-15 | 50 | 1250 kcmil Al | 1985 | 0.3836 | 0.3832 | 0.3838 | 1.0613 | 0.2045 | 0.2039 | 0.2032 | 0.2035 | -0.0028 | -0.0059 | -0.0049 |
| C3-03 | 2025-12-16 | 50 | 500 kcmil Al | 2115 | 0.6622 | 0.6654 | 0.6648 | 1.0613 | 0.3532 | 0.3511 | 0.3517 | 0.3545 | -0.006 | -0.0042 | 0.0036 |
| C3-04 | 2025-12-17 | 50 | 500 kcmil Al | 2640 | 0.8294 | 0.8306 | 0.8306 | 1.0613 | 0.4409 | 0.4401 | 0.4401 | 0.4414 | -0.0017 | -0.0017 | 0.0012 |
| C3-05 | 2025-12-18 | 49 | 4/0 AWG Al | 1890 | 0.8635 | 0.8637 | 0.8671 | 1.0638 | 0.4593 | 0.4611 | 0.4575 | 0.4613 | 0.004 | -0.0039 | 0.0044 |
| C3-06 | 2025-12-19 | 49 | 4/0 AWG Al | 3420 | 1.5674 | 1.568 | 1.5606 | 1.0638 | 0.8311 | 0.8297 | 0.8376 | 0.8304 | -0.0016 | 0.0079 | -0.0008 |
| C7-04 | 2025-12-19 | 49 | 4/0 AWG Al | 2085 | 0.9521 | 0.9489 | 0.9482 | 1.0638 | 0.5067 | 0.506 | 0.5068 | 0.5026 | -0.0012 | 0.0002 | -0.0079 |
| C7-03 | 2025-12-23 | 47 | 4/0 AWG Al | 1930 | 0.8805 | 0.8829 | 0.8764 | 1.0686 | 0.469 | 0.467 | 0.4739 | 0.4696 | -0.0043 | 0.0106 | 0.0012 |
| C8-04 | 2025-12-23 | 48 | 500 kcmil Al | 3870 | 1.3222 | 1.3237 | 1.2164 | 1.0662 | 0.6463 | 0.6477 | 0.7621 | 0.6493 | 0.0021 | 0.1791 | 0.0046 |
| C7-07 | 2026-01-05 | 45 | 4/0 AWG Al | 2440 | 1.1047 | 1.1051 | 1.1026 | 1.0735 | 0.5929 | 0.5916 | 0.5943 | 0.5921 | -0.0022 | 0.0024 | -0.0014 |
| C8-01 | 2026-01-05 | 45 | 1250 kcmil Al | 9900 | 1.8982 | 1.9064 | 1.897 | 1.0735 | 1.0197 | 1.0139 | 1.0239 | 1.0227 | -0.0057 | 0.0042 | 0.0029 |
| C8-02 | 2026-01-06 | 45 | 1250 kcmil Al | 2160 | 0.4173 | 0.4184 | 0.4162 | 1.0735 | 0.2225 | 0.2228 | 0.2252 | 0.224 | 0.0015 | 0.0121 | 0.0068 |
| C7-01 | 2026-01-08 | 44 | 1250 kcmil Al | 7750 | 1.4842 | 1.4909 | 1.4832 | 1.076 | 0.7983 | 0.7944 | 0.8027 | 0.8016 | -0.0049 | 0.0055 | 0.0042 |
| C7-05 | 2026-01-08 | 44 | 500 kcmil Al | 3310 | 1.0207 | 1.0268 | 1.0226 | 1.076 | 0.5528 | 0.5469 | 0.5514 | 0.5535 | -0.0106 | -0.0025 | 0.0012 |
| C7-02 | 2026-01-09 | 44 | 500 kcmil Al | 2860 | 0.8871 | 0.8832 | 0.8887 | 1.076 | 0.4776 | 0.4802 | 0.4743 | 0.476 | 0.0055 | -0.0069 | -0.0033 |
| C7-06 | 2026-01-09 | 44 | 4/0 AWG Al | 2005 | 0.906 | 0.9035 | 0.8996 | 1.076 | 0.4872 | 0.4853 | 0.4895 | 0.4826 | -0.0039 | 0.0048 | -0.0094 |
| C6-03 | 2026-01-12 | 43 | 500 kcmil Al | 2730 | 0.8491 | 0.8474 | 0.8416 | 1.0785 | 0.4559 | 0.4548 | 0.461 | 0.4529 | -0.0025 | 0.0112 | -0.0066 |
| C6-05 | 2026-01-13 | 43 | 4/0 AWG Al | 2390 | 1.072 | 1.0755 | 1.0698 | 1.0785 | 0.5808 | 0.575 | 0.5812 | 0.5788 | -0.0099 | 0.0007 | -0.0034 |
| C6-06 | 2026-01-13 | 43 | 4/0 AWG Al | 1975 | 0.8903 | 0.8874 | 0.895 | 1.0785 | 0.4799 | 0.4842 | 0.476 | 0.4811 | 0.0089 | -0.0082 | 0.0024 |
| C8-05 | 2026-01-13 | 43 | 4/0 AWG Al | 2030 | 0.9192 | 0.9199 | 0.9192 | 1.0785 | 0.4933 | 0.4953 | 0.4961 | 0.4961 | 0.0041 | 0.0056 | 0.0056 |
| C8-03 | 2026-01-14 | 43 | 500 kcmil Al | 1995 | 0.6205 | 0.6186 | 0.6172 | 1.0785 | 0.3332 | 0.3339 | 0.3354 | 0.3318 | 0.0021 | 0.0066 | -0.0041 |
| C8-06 | 2026-01-14 | 43 | 4/0 AWG Al | 2265 | 1.0222 | 1.0144 | 1.0233 | 1.0785 | 0.5504 | 0.556 | 0.5464 | 0.5476 | 0.0102 | -0.0072 | -0.0051 |

… (more columns in the original file)

… (1 more sheets in the original file: Jacket)
