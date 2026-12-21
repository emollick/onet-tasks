# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-830-2\_DEV-26-117\_to\_121\_Deviation\_Resolution.docx

[Open the file](output/F-830-2_DEV-26-117_to_121_Deviation_Resolution.docx) · Word document, 239 KB

**Deviation Resolution**

| **Customer**                                             | Corvane Orthopedics                                                                                                                                  |
|----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Deviation numbers**                                    | DEV-26-117, DEV-26-118, DEV-26-119, DEV-26-120, DEV-26-121                                                                                           |
| **Process specification / validation report**            | PS-214 Rev F / VR-24-031 Rev 1. Evaluated under QP-830 Rev D.                                                                                        |
| **Product covered (run dates, number of loads, pieces)** | Runs 10/05/2026 to 10/16/2026. 44 loads, 4,727 pieces: 21 loads (2,354 pieces) at Corvane receiving, 23 loads (2,373 pieces) in the Tifft hold cage. |
| **Prepared by / date**                                   | W. Duncan, Validation Engineering / October 22, 2026                                                                                                 |

#### 1. Load dispositions

*One row per load on hold, one disposition per load (QP-830 sec. 3). Loads with code A and no deviation may be grouped, with every load number listed. Give the basis in a few words.*

**33 loads (3,608 pieces) can be released once this form is approved: 19 at Corvane receiving and 14 in the Tifft cage.** One of the 14, L2-1014-04, first needs a log entry. **The other 11 loads (1,119 pieces) stay on hold:** 4 to use as is, 6 to reprocess and 1 reject. All 11 need Corvane’s written agreement before Tifft acts. Two of them are at Corvane receiving: **L2-1007-02** and **L2-1013-03**.

How to read the basis column: °F is the lowest true bath temperature during S3. For every load before the 10/16 probe change that is the TE-203 historian minimum less 1.8 °F. Citric is that day’s titration, except on 10/09 after 13:20, where it is calculated from tank level. S5 is outlet conductivity in µS/cm. Every accepted load also ran S3 for 24 to 26 min, met every other PS-214 limit the log records (L2-1014-04 after its re-rinse) and passed its lot test. The log does not record S2 and S4 times.

| **Load**                                                                                                                | **Lot** | **Alloy** | **Qty** | **DEV**  | **Code** | **Basis**                                                                                     | **Conditions or instructions**                                                                                |
|-------------------------------------------------------------------------------------------------------------------------|---------|-----------|---------|----------|----------|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **REJECT: 1 load, 36 pieces. Stays on hold. Corvane written agreement needed before return.**                           |         |           |         |          |          |                                                                                               |                                                                                                               |
| L2-1008-03                                                                                                              | C-60366 | 420       | 36      | 118, 121 | **E**    | S3 34 min (limit 30) and 59 min over two cycles (limit 50). Flash attack on 11 jaws. Cycle 2. | Reject all 36, **including the 25 with no findings**; see DEV-26-118. Return to Corvane tagged nonconforming. |
| **REPROCESS: 6 loads, 628 pieces. Stay on hold. Corvane written agreement needed first.**                               |         |           |         |          |          |                                                                                               |                                                                                                               |
| L2-1006-02                                                                                                              | C-60386 | 17-4 PH   | 64      | 117, 121 | **D**    | 135.4 °F; 17-4 PH is validated down to 136 °F.                                                | Reprocess, S3 25 min. See Section 3.                                                                          |
| L2-1006-03                                                                                                              | C-60389 | 420       | 60      | 117, 121 | **D**    | 136.1 °F; 420 is validated down to 140 °F.                                                    | Reprocess, S3 22 min. See Section 3.                                                                          |
| L2-1009-05                                                                                                              | C-60415 | 420       | 132     | 119, 121 | **D**    | 5.9 wt% citric; 420 is validated down to 6.0 wt%.                                             | Reprocess, S3 22 min. See Section 3.                                                                          |
| L2-1009-08                                                                                                              | C-60413 | 316L      | 140     | 119, 121 | **D**    | 5.3 wt% citric; 316L is validated down to 5.5 wt%.                                            | Reprocess, S3 25 min. Basket tag B only. Keep apart from tag A of the same lot (L2-1009-04, code A).          |
| L2-1013-03                                                                                                              | C-60428 | 420       | 56      | 121      | **D**    | 139.1 °F; 420 is validated down to 140 °F.                                                    | **At Corvane receiving, PS-31893.** Keep on hold, return to Tifft. Reprocess, S3 22 min.                      |
| L2-1014-03                                                                                                              | C-60435 | 316L      | 176     | 120, 121 | **D**    | S5 outlet 7.9 µS/cm; validated to 5.0. The 72 h re-rinse window closed 10/17 at 12:12.        | Reprocess, S3 25 min. A re-rinse is no longer allowed. See Section 3.                                         |
| **USE AS IS: 4 loads, 455 pieces. On hold until Corvane agrees in writing. Certificates then amended to cite the DEV.** |         |           |         |          |          |                                                                                               |                                                                                                               |
| L2-1006-01                                                                                                              | C-60385 | 316L      | 160     | 117, 121 | **B**    | 136.8 °F, 6.6 wt%, 25 min. Inside the 316L range (136 °F, 5.5 wt%, 18 min).                   | Hold until Corvane agrees in writing.                                                                         |
| L2-1007-02                                                                                                              | C-60395 | 316L      | 144     | 121      | **B**    | 139.4 °F, 6.5 wt%, 25 min. Inside the 316L range.                                             | **At Corvane receiving, PS-31861.** Hold until Corvane agrees in writing.                                     |
| L2-1009-06                                                                                                              | C-60416 | 17-4 PH   | 105     | 119, 121 | **B**    | 5.7 wt%, 141.8 °F, 25 min. Inside the 17-4 PH range.                                          | Hold until Corvane agrees in writing.                                                                         |
| L2-1015-01                                                                                                              | C-60440 | 17-4 PH   | 46      | 121      | **B**    | 138.8 °F, 7.7 wt%, 25 min. Inside the 17-4 PH range.                                          | Hold until Corvane agrees in writing.                                                                         |
| **ACCEPT, at Corvane receiving: 19 loads, 2,154 pieces. Can be released once this form is approved.**                   |         |           |         |          |          |                                                                                               |                                                                                                               |
| L2-1005-01                                                                                                              | C-60377 | 316L      | 96      | 121      | **A**    | 142.0 °F, 6.6 wt%, S5 1.7                                                                     | Release. PS-31844. Basket tag A                                                                               |
| L2-1005-02                                                                                                              | C-60380 | 17-4 PH   | 120     | 121      | **A**    | 141.4 °F, 6.6 wt%, S5 1.6                                                                     | Release. PS-31844                                                                                             |
| L2-1005-04                                                                                                              | C-60382 | 420       | 108     | 121      | **A**    | 141.2 °F, 6.6 wt%, S5 1.7                                                                     | Release. PS-31844                                                                                             |
| L2-1005-06                                                                                                              | C-60377 | 316L      | 72      | 121      | **A**    | 141.0 °F, 6.6 wt%, S5 1.6                                                                     | Release. PS-31844. Basket tag B                                                                               |
| L2-1006-05                                                                                                              | C-60391 | 316L      | 192     | 121      | **A**    | 141.7 °F, 6.6 wt%, S5 2.2                                                                     | Release. PS-31861                                                                                             |
| L2-1006-06                                                                                                              | C-60392 | 17-4 PH   | 90      | 121      | **A**    | 141.6 °F, 6.6 wt%, S5 2.0                                                                     | Release. PS-31861                                                                                             |
| L2-1007-01                                                                                                              | C-60394 | 17-4 PH   | 48      | 121      | **A**    | 141.8 °F, 6.5 wt%, S5 2.2                                                                     | Release. PS-31861                                                                                             |
| L2-1007-04                                                                                                              | C-60397 | 420       | 144     | 121      | **A**    | 141.3 °F, 6.5 wt%, S5 1.9                                                                     | Release. PS-31861                                                                                             |
| L2-1007-05                                                                                                              | C-60398 | 316L      | 88      | 121      | **A**    | 141.8 °F, 6.5 wt%, S5 1.5                                                                     | Release. PS-31861                                                                                             |
| L2-1008-01                                                                                                              | C-60401 | 316L      | 120     | 121      | **A**    | 141.6 °F, 6.5 wt%, S5 1.2                                                                     | Release. PS-31879                                                                                             |
| L2-1008-02                                                                                                              | C-60402 | 17-4 PH   | 72      | 121      | **A**    | 142.1 °F, 6.5 wt%, S5 1.2                                                                     | Release. PS-31879                                                                                             |
| L2-1008-05                                                                                                              | C-60404 | 316L      | 180     | 121      | **A**    | 141.6 °F, 6.5 wt%, S5 2.1                                                                     | Release. PS-31879                                                                                             |
| L2-1008-06                                                                                                              | C-60406 | 17-4 PH   | 112     | 121      | **A**    | 141.1 °F, 6.5 wt%, S5 1.4                                                                     | Release. PS-31879                                                                                             |
| L2-1012-01                                                                                                              | C-60420 | 17-4 PH   | 68      | 121      | **A**    | 141.2 °F, 7.8 wt%, S5 1.2                                                                     | Release. PS-31887                                                                                             |
| L2-1012-02                                                                                                              | C-60421 | 316L      | 192     | 121      | **A**    | 141.1 °F, 7.8 wt%, S5 2.4                                                                     | Release. PS-31887                                                                                             |
| L2-1012-05                                                                                                              | C-60423 | 316L      | 92      | 121      | **A**    | 141.2 °F, 7.8 wt%, S5 1.2                                                                     | Release. PS-31887                                                                                             |
| L2-1013-01                                                                                                              | C-60425 | 316L      | 152     | 121      | **A**    | 141.4 °F, 7.8 wt%, S5 2.4                                                                     | Release. PS-31893                                                                                             |
| L2-1013-02                                                                                                              | C-60426 | 17-4 PH   | 40      | 121      | **A**    | 142.0 °F, 7.8 wt%, S5 2.0                                                                     | Release. PS-31893                                                                                             |
| L2-1013-05                                                                                                              | C-60430 | 316L      | 168     | 121      | **A**    | 141.6 °F, 7.8 wt%, S5 2.4                                                                     | Release. PS-31893                                                                                             |
| **ACCEPT, in the Tifft hold cage: 14 loads, 1,454 pieces. Can be released once this form is approved.**                 |         |           |         |          |          |                                                                                               |                                                                                                               |
| L2-1009-01                                                                                                              | C-60410 | 316L      | 80      | 121      | **A**    | 141.4 °F, 6.4 wt%, S5 1.1                                                                     | Release.                                                                                                      |
| L2-1009-02                                                                                                              | C-60411 | 17-4 PH   | 44      | 121      | **A**    | 141.1 °F, 6.4 wt%, S5 2.4                                                                     | Release.                                                                                                      |
| L2-1009-04                                                                                                              | C-60413 | 316L      | 160     | 119, 121 | **A**    | 141.3 °F, 6.2 wt% (calculated), S5 1.8                                                        | Release. Basket tag A only; tag B is L2-1009-08, code D.                                                      |
| L2-1014-01                                                                                                              | C-60432 | 316L      | 96      | 121      | **A**    | 142.0 °F, 7.7 wt%, S5 2.6                                                                     | Release.                                                                                                      |
| L2-1014-02                                                                                                              | C-60433 | 420       | 120     | 121      | **A**    | 141.3 °F, 7.7 wt%, S5 4.3                                                                     | Release.                                                                                                      |
| L2-1014-04                                                                                                              | C-60436 | 17-4 PH   | 118     | 120, 121 | **A**    | S5 8.6, re-rinsed 10/14 within 4 h to 1.6 µS/cm. Meets PS-214 sec. 7.1. 141.0 °F, 7.7 wt%.    | Release once M. Weber has added to the log that the totes stayed closed before the re-rinse.                  |
| L2-1014-06                                                                                                              | C-60438 | 17-4 PH   | 70      | 121      | **A**    | 141.1 °F, 7.7 wt%, S5 1.3                                                                     | Release.                                                                                                      |
| L2-1015-02                                                                                                              | C-60441 | 316L      | 148     | 121      | **A**    | 141.5 °F, 7.7 wt%, S5 1.5                                                                     | Release.                                                                                                      |
| L2-1015-04                                                                                                              | C-60443 | 420       | 126     | 121      | **A**    | 141.4 °F, 7.7 wt%, S5 1.7                                                                     | Release.                                                                                                      |
| L2-1015-05                                                                                                              | C-60445 | 17-4 PH   | 96      | 121      | **A**    | 141.7 °F, 7.7 wt%, S5 1.4                                                                     | Release.                                                                                                      |
| L2-1016-01                                                                                                              | C-60447 | 316L      | 84      | 121      | **A**    | 141.7 °F, 7.6 wt%, S5 1.6                                                                     | Release.                                                                                                      |
| L2-1016-02                                                                                                              | C-60448 | 420       | 58      | 121      | **A**    | 141.5 °F, 7.6 wt%, S5 1.6                                                                     | Release.                                                                                                      |
| L2-1016-03                                                                                                              | C-60450 | 17-4 PH   | 66      | None     | **A**    | 143.4 °F, 7.6 wt%, S5 1.4. Ran on the new TE-203.                                             | Release.                                                                                                      |
| L2-1016-04                                                                                                              | C-60451 | 316L      | 188     | None     | **A**    | 143.2 °F, 7.6 wt%, S5 1.2. Ran on the new TE-203.                                             | Release.                                                                                                      |

| **Totals**  | **Loads** | **Pieces** |
|-------------|-----------|------------|
| A Accept    | 33        | 3,608      |
| B Use as is | 4         | 455        |
| C Re-rinse  | 0         | 0          |
| D Reprocess | 6         | 628        |
| E Reject    | 1         | 36         |
| All         | **44**    | **4,727**  |

#### 2. Resolution by deviation

*Repeat this block for each deviation.*

##### DEV-26-117: Tank 3 bath temperature low

[TABLE]

| **Corrective action (aimed at the cause)**                                                                                                                                                                                                             | **Owner**  | **Due**    | **How we will know it worked**                                                                                                         |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Move the TE-203 low alarm from 135 to 141 °F and add a high alarm at 149 °F, so each sounds before a limit is crossed even with the probe 1.0 °F off. Block hoist load-in to Tank 3 below 144.0 °F (healthy loads pull the bath down by up to 2.0 °F). | T. Jenkins | 11/06/2026 | Test signals at 140.9 and 149.1 °F sound the alarm; 143.9 °F blocks load-in. No immersion below 140 °F in the next 30 production days. |
| Fit a current monitor with alarm on each element, EH-3A, B and C, so one failed element is seen the same hour.                                                                                                                                         | T. Jenkins | 11/20/2026 | Opening each element circuit in turn sounds the alarm within 5 min.                                                                    |
| Put the alarm points and the 144.0 °F load-in minimum in PS-214. Check every Line 2 alarm against its limit now and at each later revision.                                                                                                            | W. Duncan  | 11/20/2026 | Signed comparison shows every Line 2 alarm inside its PS-214 limit.                                                                    |

##### DEV-26-118: S3 immersion over time, hoist fault

[TABLE]

| **Corrective action (aimed at the cause)**                                                                                                                                 | **Owner**  | **Due**    | **How we will know it worked**                                                                           |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------|----------------------------------------------------------------------------------------------------------|
| Put the HO-2 contactor on the preventive maintenance list with a replacement interval set from the failed part’s run hours. Inspect the other Line 2 hoist contactors now. | T. Jenkins | 11/06/2026 | Contactor is on the PM schedule with its first date set. No hoist fault in the next 90 days.             |
| Add an S3 over-time alarm at set time plus 1 min, and a second at 1 min before the load’s maximum.                                                                         | T. Jenkins | 11/06/2026 | Timed test with an empty hoist sounds both alarms. No S3 time over limit in the next 30 production days. |
| Keep the hand crank on a marked hook at Tank 3. Drill each shift in lifting a load out by hand.                                                                            | M. Weber   | 10/26/2026 | Each shift has a load clear of the bath within 2 min of a simulated fault.                               |

##### DEV-26-119: Citric acid concentration low

[TABLE]

| **Corrective action (aimed at the cause)**                                                                                                                                                         | **Owner**                          | **Due**                    | **How we will know it worked**                                                                  |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|----------------------------|-------------------------------------------------------------------------------------------------|
| Add an LT-205 high alarm at 390 gal. Acid is topped up at 6.2 wt%, and 6.2 wt% at 380 gal is still 6.04 wt% at 390. Until it is live, the line lead logs LT-205 before each load and stops at 390. | T. Jenkins (alarm); M. Weber (log) | 11/06/2026; log from 10/23 | A 390 gal test signal sounds the alarm. Level entry present for every load until then.          |
| Replace V-31 with a self-closing valve, so a top-up needs someone holding it open.                                                                                                                 | T. Jenkins (S. Murray to approve)  | 11/20/2026                 | Valve shuts on release in ten trials. Level never above 390 gal in the next 30 production days. |
| Revise PS-214 sec. 4: above 390 gal, stop loading, tell the lab and titrate before the next load.                                                                                                  | W. Duncan                          | 11/20/2026                 | Every level alarm in the first 90 days has a titration logged before the next load.             |

##### DEV-26-120: Final rinse conductivity high

[TABLE]

| **Corrective action (aimed at the cause)**                                                                                                                                                                                                | **Owner**                         | **Due**    | **How we will know it worked**                                                          |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|------------|-----------------------------------------------------------------------------------------|
| Change MB-4 on condition, not only by date: before the next load once S5 outlet passes 3.0 µS/cm, and at 30 days regardless. (Normal loads ran 1.1 to 2.6. The 4.3 on L2-1014-02 would have triggered the change before either bad load.) | M. Weber                          | 10/30/2026 | No S5 outlet above 5.0 µS/cm in the next three bottle lives.                            |
| Give the S5 meter an alarm at 3.0 µS/cm and block transfer to S6 above 5.0.                                                                                                                                                               | T. Jenkins (S. Murray to approve) | 11/20/2026 | A 5.1 µS/cm test input holds the hoist at S5.                                           |
| When S5 is missed, decide on the re-rinse the same shift, and write the 72 h deadline on the hold tag.                                                                                                                                    | M. Weber                          | 11/06/2026 | Every S5 miss in the next 90 days is re-rinsed, or has a written decision, inside 72 h. |

##### DEV-26-121: TE-203 found out of tolerance at calibration

[TABLE]

| **Corrective action (aimed at the cause)**                                                                                                     | **Owner**  | **Due**    | **How we will know it worked**                                                               |
|------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------|----------------------------------------------------------------------------------------------|
| Revise F-612: add a pass/fail box. On a fail, stop Line 2, hold every load since the last good check, and call W. Duncan and S. Rivera.        | S. Rivera  | 10/30/2026 | Trial with a staged 1.8 °F difference: line stopped and both calls made the same shift.      |
| Check TE-203 against HR-07 every production day before the first load instead of weekly, so an error reaches back one day at most.             | M. Weber   | 10/26/2026 | 30 production days in a row recorded, none missed.                                           |
| Fit a sealed connection head on TE-203. Add a gasket and moisture check to each quarterly calibration. Inspect the other Line 2 RTD heads now. | T. Jenkins | 11/06/2026 | Head dry and TE-203 within ±1.0 °F as found at the next quarterly calibration, January 2027. |

#### 3. Rework instructions

*Order of work, recipe settings, limits, testing and release for each load to be re-rinsed or reprocessed. Enter "None" if not needed.*

No load is re-rinsed (code C). Six loads get one full reprocess, S1 through S6, under PS-214 sec. 7.2. Each runs alone under a new load number, never combined with another load.

##### 3.1 Before the first reprocess load

| **Gate: all must be met**                                                                                                              | **Who**    | **Target**            |
|----------------------------------------------------------------------------------------------------------------------------------------|------------|-----------------------|
| Corvane’s written agreement to the D dispositions (Section 4)                                                                          | S. Rivera  | After the 10/23 board |
| Tank 3 9-point survey on a loaded bath, using a dummy load. Spread 3.0 °F maximum (DEV-26-117)                                         | T. Jenkins | 10/23                 |
| TE-203 against HR-07 on three consecutive routine loads, each within ±1.0 °F (DEV-26-121). Reprocess loads do not count as these three | T. Jenkins | 10/26                 |
| Hand crank at Tank 3 and the by-hand lift drilled on the shift that will run the rework (DEV-26-118)                                   | M. Weber   | 10/26                 |
| L2-1013-03 back from Corvane, in its own totes, 56 pieces counted in. The other five loads need not wait for it                        | S. Rivera  | Before load 6         |

##### 3.2 Order of work and S3 time

[TABLE]

**The 420 loads must not go over 50 min of S3 in total.** That is why they are set to 22 min and why each has its own maximum. The usual 25 min recipe would put L2-1006-03 over. They run last, after the first three loads have shown the line is steady. Planned start is 10/27, once the gates are met.

##### 3.3 Steps for each load

1\. **Identify.** Count the pieces against the table. Open a new log line with a new load number, cycle no. 2, remark “Reprocess of L2-xxxx-xx”. For L2-1009-08 take basket tag B only. If you see etch, flash attack or rust, stop and call W. Duncan; another cycle does not correct etch or flash attack.

2\. **Bath, start of day.** Titrate before the first load. Run only at 6.0 to 9.0 wt%. At 6.2 or below, add acid and titrate again.

3\. **Bath, before each load.** V-31 shut. LT-205 at 375 to 390 gal; above 390, stop and titrate. TE-203 at 144.0 °F or higher and steady, setpoint 145 °F. S5 inlet 1.0 µS/cm or less.

4\. **Load.** Same alloy only, 4 baskets and 60 lb maximum. Add three new coupons of the same alloy.

5\. **S1, S2.** S1 at 145 °F (135 to 155) for 12 min (10 to 15). S2 for 2 min minimum.

6\. **S3.** Start a hand timer at load-in and stay at the panel. Pick up at the set time. If the hoist does not lift, crank the load out at once; it must be out before its maximum. TE-203 must stay at 140 to 150 °F throughout. Log time in and out.

7\. **S4.** In the spray within 60 s of leaving S3. 1 min minimum.

8\. **S5.** 6 min (5 min minimum). Read the outlet before moving. If it is above 5.0 µS/cm, leave the load in S5 until it is 5.0 or lower.

9\. **S6.** 170 °F (160 to 180) for 22 min (20 min minimum). Put the load in closed totes, tag it HOLD and return it to the cage.

##### 3.4 Testing and release

| **Check**                | **316L and 17-4 PH (loads 1 to 3)**                                                                      | **420 (loads 4 to 6)**                                                                                      |
|--------------------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Lot test, three coupons  | ASTM A967 Practice D, copper sulfate. No copper deposit                                                  | ASTM A967 Practice B, high humidity, 24 h. No rust. Do not use Practice D                                   |
| Visual                   | 10 pieces, unaided eye, 1000 lux. No stain, etch, smut or water marks                                    | Same, and also check the cutting edges of the same 10 pieces at 10×. This is an extra check for this rework |
| Record review, W. Duncan | Historian: TE-203 140 to 150 °F for every minute of S3, level 390 gal or less. All log entries in limits | Same, and total S3 over both cycles 50 min or less                                                          |

**Release.** S. Rivera releases each load when all checks pass. The original certificate of conformance is withdrawn for all six D loads and any issued for L2-1008-03; each reprocessed load gets a new one that cites its deviation.

**If something is missed.** S5 outlet only: one re-rinse is allowed if S5 starts within 72 h of the end of dry, the totes stayed closed and S3 was in limits. Anything in S3, the lot test or the visual: hold the load and call W. Duncan. There is no third cycle, so a load that still cannot be accepted is a reject.

#### 4. Approval

| **Role**                     | **Name**  | **Signature** | **Date** |
|------------------------------|-----------|---------------|----------|
| Validation Engineering       | W. Duncan |               |          |
| Quality Manager              | S. Rivera |               |          |
| Customer agreement (B, D, E) |           |               |          |

#### Attachment 1. Temperature and acid, load by load

**Lowest true S3 temperature, all 44 loads.** TE-203 minimum between S3 in and S3 out, less 1.8 °F up to the probe change on 10/16. Labelled loads fell below 140 °F. Loads coded D or E above the line are there for acid, rinse or time.

(picture: Scatter of corrected minimum S3 temperature for 44 loads against 140 and 136 °F limits)

**Citric acid on Friday 10/09.** Calculated as 6.4 wt% × 380 gal ÷ LT-205 level. Shaded bars are the S3 immersions; the figure given is the lowest during each. The end point, 5.2 wt%, matches Monday’s titration.

(picture)

Sources: L2 historian export (1-minute TE-203 and LT-205), Line 2 load log printed 10/19/2026, bath titrations, Form F-612 weekly checks, calibration record in DEV-26-121.
