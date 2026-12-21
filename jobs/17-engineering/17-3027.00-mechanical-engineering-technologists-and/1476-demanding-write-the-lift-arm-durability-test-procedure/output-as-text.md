# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Gregory\_SL-28\_arm\_test.docx

[Open the file](output/Note_to_Gregory_SL-28_arm_test.docx) · Word document, 98 KB

To: Gregory Valdez \| From: Test Lab \| 20 March 2026 \| PI-2611, WO 26-0188

| **Short version:** The arms are cracking because they get whipped sideways, not because carts are heavy. We expect Rev D to crack sooner than Rev C. Please hold the tube order until the test says otherwise. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What we think is going on

When a driver pulls away before the arm is stowed, the arm swings sideways, up to 550 lb on truck 3117. The trucks that do this most are the ones that crack. Blue Valley has the heaviest carts and no cracks. Two Rivers has the lightest, and all four of its arms cracked.

(picture: Chart of 28 trucks: cracked trucks are those that often roll with the arm out, whatever the cart weight)

ECN-1187 makes the weld stronger, but the cracks are in the tube right beside it. Rev D's tube is thinner, so sideways stress there goes **up about 14%**, and life drops by about a third. Our estimate for a hard-use truck: about 2.5 years for Rev C, 1.7 for Rev D. You asked for 7. These are estimates, built on one truck and one driver. The test will settle it.

#### What the test does

We push the arm sideways, with the grabber weight hanging on it. An old Rev C arm goes first, to prove the bench makes the same crack the trucks do. Then two Rev D arms, 1,080,000 cycles each. Both must finish with no crack. The lift-only test in the PI would not tell us anything: Rev C would likely pass it.

#### What we need you to decide

1\. **By Fri 3 April: sign the list of changes from the PI** (TP-2611, section 14). We can't start without it.

2\. **Hold the 6 May tube order until both Rev D arms pass.** If one is going to crack early, we should know by about Fri 10 April. A full pass takes until Fri 1 May, with about 8 hours to spare.

3\. **If Rev D cracks, what do we test next?** The test stops and about three weeks of bench time are left. Going back to the 1/4 tube is not enough alone, by our numbers. Please have a fallback picked by 10 April.

4\. **Will you reopen the stow interlock?** The test assumes trucks go without it, as you asked. But the three trucks that have it show no cracks, two of them past 1.2 million lifts. It is the strongest fix we can see.

**Don't wait on the test for these:** truck 3085 (Siouxland) is now about where the others cracked and was last checked in September. And five trucks are listed as cracked with no note that the arm was fixed or changed: 3041, 3043, 3056, 3065, 3084. Please have Doug check all six now.

## TP-2611\_test\_procedure.docx

[Open the file](output/TP-2611_test_procedure.docx) · Word document, 268 KB

Papio Creek Body & Hoist Co. \| Test Lab

TP-2611: SL-28 lift arm, Rev D durability test

| Rev      | 0, for signature, 20 March 2026 | Work order / charge | 26-0188 / 2611-40                      |
|----------|---------------------------------|---------------------|----------------------------------------|
| Project  | PI-2611, G. Valdez, P.E.        | Bench               | Bench 2, Mon 6 April to Fri 1 May 2026 |
| Drawings | 41270 Rev C and Rev D           | Standard            | TS-014 Rev F                           |
| Workbook | TP-2611_workbook.xlsx           | Lab contact         | Shirley McDonald, ph. \_\_\_\_\_\_\_\_ |

#### 1. The test on one page

| **Item**                 | **What we run**                                                                                                                                                          |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Question**             | Does the Rev D arm last 7 years (1,963,500 lifts) on a hard-use truck, one that rolls with the arm out on 62% of lifts, without cracking at the end of the cheek plates? |
| **Load**                 | **Sideways, ±540 lb at the arm**, both directions, at the load line. At the same time a **steady 280 lb down** (85 lb tip adapter + 195 lb on the HA-1 load cell).       |
| **Rate**                 | **2.8 Hz**, sine                                                                                                                                                         |
| **Arms, in order**       | **1. C-417** (Rev C, old design) **2. D-01** (Rev D) **3. D-02** (Rev D). D-03 stays in Rack 4 as a spare.                                                               |
| **Cycles**               | C-417: until it cracks, 250,000 at most. D-01 and D-02: **1,080,000 each**.                                                                                              |
| **How load is set**      | By the four gages on the arm, **not by the side load cell**. At speed the cell reads low, about 480 lb when the arm is seeing 540.                                       |
| **Crack check (MT)**     | All four cheek plate corners, every 25,000 cycles to 200,000, then at the counts in section 8. Level II only.                                                            |
| **Failure**              | A crack 0.25 in or longer, or 10% loss of stiffness from the cycle 1,000 value                                                                                           |
| **Pass**                 | D-01 **and** D-02 both reach 1,080,000 cycles with no failure                                                                                                            |
| **If a Rev D arm fails** | **Stop the test. Leave the arm on the bench. Call Shirley.**                                                                                                             |

#### 2. Why we push it sideways

Rev C arms are cracking in the tube wall, at the weld across the outer end of the cheek plates. Lifting the cart is not what does it. When the driver pulls away before the arm is stowed, the arm whips sideways about six times. The strain record from truck 3117 shows it, and in the field the trucks that do it most are the ones that crack.

(picture: Strain record from one stop: steady lift load and a burst of sideways swings when the truck pulls away)

**Figure 1.** One stop from truck 3117 (stop 8), gages turned into pounds at the load line.

C-417 goes first to prove the test. If the bench cracks it in the same place, in about the cycles the field says it should take, we can believe what the bench says about Rev D. **Rev D is expected to crack early,** near 115,000 cycles, because its tube is thinner. Nobody should be surprised, and nobody should turn the load down to save it.

#### 3. Arms

| **Order**  | **Arm** | **What it is**                                                                                                     | **Gages on by** | **Gages at**            |
|------------|---------|--------------------------------------------------------------------------------------------------------------------|-----------------|-------------------------|
| 1          | C-417   | Rev C, new, service stock                                                                                          | Fri 3 April     | 17.00 in from pivot C/L |
| 2          | D-01    | Rev D. Used for the 5 March pull check, which was too few pulls to matter. **Take it off Bench 2 before 6 April.** | Tue 7 April     | 22.00 in from pivot C/L |
| 3          | D-02    | Rev D, new                                                                                                         | Mon 20 April    | 22.00 in from pivot C/L |
| Spare      | D-03    | Rev D, new. Use only if Shirley says so.                                                                           |                 |                         |
| Do not use | C-388   | Off truck 3117. It has 438,200 lifts on it already, so it cannot stand in for a new Rev C.                         |                 |                         |

#### 4. Get the arm ready (off the bench, the day before)

1\. Paint-mark the serial number and **FWD / AFT**. With the lug pointing down, stand at the grabber end and look back at the pivot: **FWD is on your right**.

2\. Strip paint to bare metal 2 in around all four cheek plate corners. Chemical stripper or a soft wheel. **Do not grind or sand the weld or its edge.** That changes the part we are testing.

3\. Mark the corners **FT, FB, AT, AB** (fwd/aft, top/bottom) as in Figure 2.

4\. MT all four corners. Any crack found now: tag the arm, do not mount it, call Shirley. Also measure and write down undercut at each end weld. Over 0.010 in: call Shirley before mounting.

5\. Put on four gages, CEA-06-250UW-350 or the same type, quarter bridge, 3-wire, gage factor per the pack, **along the length of the arm**. Centers 0.50 in from the side of the tube and **3.00 in past the end of the cheek plate** (see table above).

(picture: Tube cross section with gages G1 to G4 and crack corners FT, FB, AT, AB)

**Figure 2.** Looking from the grabber end back toward the pivot. Green = gages (3.00 in past the plate end). Red = corners to MT. Elkhorn's sketch has the same FWD/AFT labels but says it looks from the pivot; go by the labels.

#### 5. Put it on the bench

(picture: Bench setup, side view and looking down, with actuators, gages and dimensions)

**Figure 3.** Bench 2 setup. Not to scale. HA-3 is on the south reaction wall; it pulls and pushes square to the lift plane.

1\. Hydraulics off and locked out (SH-06). Hoist the arm into the pivot stand. Production pin and bushings. Dummy lift cylinder link at the lug. Arm level.

2\. Tip adapter still **off**. With the arm just sitting there, **zero all four gages**.

3\. Bolt on the 85 lb tip adapter. V should go to about **+39** on C-417 or **+45** on a D arm (±5). V and S are explained below.

4\. With each rod end unpinned, zero its load cell. Then pin HA-1 (down) and HA-3 (side) to the adapter at the load line, 74.00 in from the pivot C/L. Both square to the arm, within 1 degree.

5\. Put blocking or a slack strap under the tip so that a broken arm drops no more than 1 in. Leave clear room for ±1 in of side movement.

6\. Close the guard. Set the limits in section 7 before pressure goes over 200 psi.

##### The two numbers to watch: V and S

Set these up as calculated channels. They take out temperature drift, so a warm or cold shop does not matter.

[TABLE]

#### 6. Check it, then set the load

Do this on every arm. Nothing here counts as test cycles. Keep it under about 500 cycles.

1\. **Down.** HA-1 in load control, ramp to **195 lb down** on its cell. V should read the value in the table.

2\. **Side, slow.** HA-3 in load control, 0.1 Hz, ±540 lb on its cell, 3 cycles. Each gage should be within 5% or 10 microstrain of the table, whichever is bigger, with the right sign. **Wrong sign means a swapped wire or FWD and AFT mixed up.** Fix it before going on.

3\. Write down S from that slow pull. **That is the S target for this arm.** It should be within 5% of the table. If not, stop and find out why.

4\. **Stiffness.** Still at 0.1 Hz, ±400 lb, 3 cycles. Write down the side stroke, peak to valley. D-01 gave about 1.05 in on 5 March.

5\. **Bring up the speed.** Cut the side command to ±250 lb, then go to 2.8 Hz. Turn the command up slowly until **S is on target**. The side load cell will then read about **±480 lb. That is right. Do not turn it up to 540.**

6\. Check that the S trace is a clean sine and centered on zero (average within ±5). If the wave is flat or lopsided, call Shirley.

7\. When S has held within 1.5% of target for 100 cycles, **set the counter to zero**. Leave the command alone and start.

| **Microstrain**                   | **C-417**  | **D-01, D-02** |
|-----------------------------------|------------|----------------|
| V, 195 lb on HA-1 cell + adapter  | +129       | +147           |
| **S target, about** (slow ±540)   | 221        | 252            |
| G1 at 540 toward FWD / toward AFT | -92 / +349 | -104 / +399    |
| G2 at 540 toward FWD / toward AFT | +349 / -92 | +399 / -104    |
| G3 at 540 toward FWD / toward AFT | -349 / +92 | -399 / +104    |
| G4 at 540 toward FWD / toward AFT | +92 / -349 | +104 / -399    |

**Why the cell reads low.** The 85 lb adapter sits outboard of the cell. At 2.8 Hz its own weight swinging back and forth adds about 13% that the cell never sees. Setting the cell to 540 would overload the arm and put on about 44% extra damage.

#### 7. Running

| **Watch**                            | **Normal**                                                      | **Bench trips and stops at**                   |
|--------------------------------------|-----------------------------------------------------------------|------------------------------------------------|
| **S, half peak-to-valley**           | Target ±1.5% (about 248 to 255 on a D arm, 217 to 224 on C-417) | Target ±3%                                     |
| **Side load cell**                   | About ±480 lb. Write down the value at cycle 1,000              | Cycle 1,000 value ±5%                          |
| **Side stroke, half peak-to-valley** | About 0.71 in. Write down the value at cycle 1,000              | 10% over the cycle 1,000 value (about 0.78 in) |
| **Down load cell (HA-1)**            | 195 lb                                                          | 165 or 225 lb                                  |
| **V, average**                       | 147 on a D arm, 129 on C-417                                    | ±10%                                           |

- **Never run with nobody in the lab.** Last person out shuts it down.

- **Every 30 minutes** fill in a line on the running log (Appendix A).

- If S drifts past 1.5%, nudge the side command to bring it back and log it. If it needs more than 3% in a shift, stop and look for a crack.

- **Stop at cycle 1,000.** Repeat the slow ±400 lb stiffness check. This is the number every later check is compared to.

- Keep to 2.8 Hz. The side valve runs out at about 3.2 Hz and is at 87% now. Slower than 2.7 Hz will not finish by 1 May. Any rate change is Shirley's call, and section 6 steps 5 to 7 are repeated without zeroing the counter.

- Lose one gage: use the good pair. Top pair S = (G2 − G1) / 2, bottom pair S = (G4 − G3) / 2. Fix it at the next MT stop. Lose one in each pair: stop.

##### Every morning and every night

- **Start (06:00):** pressure off, adapter hanging. Read V and S. If either moved more than 10 from the night before, call Shirley before running. Warm the oil up with the side at ±100 lb, 1 Hz, for 5 minutes. Bring S back to target and carry on from the saved count.

- **Shift change (14:00):** both shifts read the log together and look at the four corners with a flashlight.

- **Shut down (by 22:00):** ramp the side to zero, then the down load. Pressure off. Write down V, S and the count. Save the data file.

##### After a trip

Do not just reset it. Look at which channel tripped and look at all four corners. If it was **S, side load or stroke**, run the slow ±400 lb stiffness check and do an MT before restarting. If it was something plain (power, oil level, loose wire), fix it, log it, carry on.

#### 8. Stops: MT and stiffness

| **MT needs a Level II, and only Minh and Shirley are.** Second shift: on the way to 200,000, do not run past an MT count without one of them. Stop and wait. After 200,000 you may run up to 75,000 past an MT count and have it done in the morning, but **never past the final count**. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

1\. Ramp to zero, pressure off, **lock out**, open the guard. Adapter stays on.

2\. Clean the four corners. Wet fluorescent MT with the yoke, white light down, UV on. **First pass: yoke legs along the length of the arm,** one on the plate and one on the tube, across the end weld. That finds the crack we expect, which runs up or down along the end of the plate on the tube side. Second pass: yoke turned 90 degrees.

3\. Look over the other welds (pivot sleeve, lug, grabber flange) with a flashlight. MT anything that looks wrong. A 0.25 in crack there is a failure too.

4\. Fill in the MT record (Appendix B). For any indication: corner, length along the surface to 0.01 in, photo with a scale, and mark both ends with the cycle count.

5\. Close up, pressure on. Repeat the slow ±400 lb stiffness check. Compare stroke with the cycle 1,000 value.

6\. Bring the load back (section 6, steps 5 to 7, counter **not** zeroed).

| **What you find**                                                    | **What you do**                                                            |
|----------------------------------------------------------------------|----------------------------------------------------------------------------|
| **Nothing, stroke within 10%**                                       | Carry on to the next stop.                                                 |
| **Crack shorter than 0.25 in**                                       | Record it. Carry on, but MT again in 10,000 cycles and every 10,000 after. |
| **Crack 0.25 in or longer**                                          | **Failure.** Go to section 9.                                              |
| **Slow stroke 11% or more above cycle 1,000 (= stiffness down 10%)** | **Failure,** even with no crack showing. MT everything. Go to section 9.   |

##### Planned stops

Dates are the plan if nothing goes wrong. The count is what matters, not the clock. **Shaded = second shift, so Minh or Shirley has to be there** (day shift taken as 06:00 to 14:00).

| **Count** | **C-417**                  | **D-01**          | **D-02**          |
|-----------|----------------------------|-------------------|-------------------|
| 25,000    | Tue 7 Apr, 09:15           | Thu 9 Apr, 08:00  | Tue 21 Apr, 18:45 |
| 50,000    | Tue 7 Apr, 12:15           | Thu 9 Apr, 11:00  | Tue 21 Apr, 21:45 |
| 75,000    | Tue 7 Apr, 15:15           | Thu 9 Apr, 14:00  | Wed 22 Apr, 09:15 |
| 100,000   | Tue 7 Apr, 18:15           | Thu 9 Apr, 17:00  | Wed 22 Apr, 12:15 |
| 125,000   | Tue 7 Apr, 21:15           | Thu 9 Apr, 20:00  | Thu 23 Apr, 07:45 |
| 150,000   | Wed 8 Apr, 08:45           | Fri 10 Apr, 07:30 | Thu 23 Apr, 10:30 |
| 175,000   | Wed 8 Apr, 11:30           | Fri 10 Apr, 10:30 | Thu 23 Apr, 13:30 |
| 200,000   | Wed 8 Apr, 14:30           | Fri 10 Apr, 13:30 | Thu 23 Apr, 16:30 |
| 300,000   | MT every 25,000 to 250,000 | Mon 13 Apr, 08:15 | Fri 24 Apr, 11:30 |
| 500,000   |                            | Wed 15 Apr, 13:15 | Mon 27 Apr, 16:15 |
| 750,000   |                            | Fri 17 Apr, 07:30 | Wed 29 Apr, 10:45 |
| 1,080,000 |                            | Tue 21 Apr, 09:45 | Fri 1 May, 13:00  |

#### 9. Pass, fail, stop

| **Arm**           | **Result**                                                                                                  | **What happens next**                                                                                                                                                                                        |
|-------------------|-------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C-417**         | Crack 0.25 in or longer at a cheek plate corner, between 80,000 and 250,000 cycles. Expect it near 170,000. | Test is good. Take the arm off, tag it, keep it. Mount D-01 once Shirley signs hold point 2.                                                                                                                 |
| **C-417**         | Cracks before 80,000, or somewhere else first                                                               | **Hold.** Load may be too high or the setup wrong. Shirley decides.                                                                                                                                          |
| **C-417**         | No 0.25 in crack at 250,000                                                                                 | **Hold.** Bench is not doing what the trucks do. Do not mount a D arm. Shirley and Gregory decide.                                                                                                           |
| **D-01 or D-02**  | Any failure before 1,080,000                                                                                | **Rev D has not passed (TS-014 6.3). Test stops.** Save data, photograph, pressure off, lock out, leave the arm on the bench. Call Shirley the same shift. Do not mount the next arm. Shirley tells Gregory. |
| **D-01 and D-02** | Both reach 1,080,000, final MT clean, stiffness within 10%                                                  | **Pass.** 90% reliability at 90% confidence (TS-014 6.1).                                                                                                                                                    |
| **Anything else** | You are not sure                                                                                            | Stop the bench. A stopped bench costs an hour. A lost arm costs the answer.                                                                                                                                  |

#### 10. Order of work and hold points

[TABLE]

**There is only about 8 hours of slack in the whole plan.** Tell Shirley the same day if more than 2 hours are lost.

#### 11. Keep

- Peak and valley of G1 to G4, V, S, both loads, both strokes: every cycle to 1,000, then every 100th cycle, plus any trip.

- Ten seconds of full trace (1,000 samples/s) at cycle 1,000, at each MT stop and at the end.

- Slow pulls, running log, MT records, photos, trip list, load cell and gage cal papers.

- All tested arms, tagged with serial and final count. Do not cut them up.

#### 12. Hazards

- **Stored energy and hydraulics (SH-06).** Guard closed and interlocked above 200 psi. Pressure off and locked out before anyone reaches in, including for MT.

- **The arm may break.** It is being run to cracking. Tip blocked or strapped. Nobody inside the guard with pressure on.

- **Suspended load (SH-11).** Arm 105 lb (Rev C) or 97 lb (Rev D), adapter 85 lb. Hoist, not hands.

- **Pinch points.** The tip moves ±0.7 in almost three times a second.

- **MT.** UV eye protection, gloves, ventilation. Wipe up carrier fluid.

#### 13. Where the numbers come from

All worked out in TP-2611_workbook.xlsx. In short:

- **±540 lb.** Highest side load in the truck record is 549 lb, and TS-014 5.2 does not let us go over it. Peak stress at the plate end is about 16,100 psi against a limit of 30,000 (5.3).

- **280 lb down.** What the grabber weighs, and what the truck shows hanging on the arm while it swings.

- **1,080,000 cycles.** Truck 3117's 40 stops were cycle-counted (rainflow, no small cycles dropped) at each plate corner, then scaled up to the 90th percentile truck, which rolls with the arm out on 62% of lifts (3117 does it on 34%). Times 1,963,500 lifts, times 2.22 for two arms (TS-014 6.2). Lift cycles are in that number too. Weld curve slope is 3, AISC/AWS Category E, the class for the end of a welded plate. The count assumes a pull-away on the hard-use trucks is as hard as on 3117; it may be harder.

- **2.8 Hz.** Side valve flow sets the top at 3.2 Hz. Finishing by 1 May sets the bottom at 2.7.

- **Two Rev D arms, not three.** Three would need about 70 hours more than we have.

- **170,000 and 115,000.** Average field life of the eight cracked arms with no known weld defect, turned into bench cycles. The 115,000 assumes Rev D differs only in stress. These are predictions, not pass marks.

#### 14. What differs from PI-2611, and why

TS-014 2.2: the project engineer signs this list before the first cycle.

| **PI-2611 says**                       | **We will do**                                           | **Why**                                                                                                                                                                                                            |
|----------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lift direction only                    | Sideways both ways, with steady 280 lb down              | 92% of the damage on a hard-use truck is from lifts where it rolls with the arm out. Cracks show up at top and bottom corners; lift load alone would only open the top ones.                                       |
| 0 to 500 lb                            | ±540 lb side                                             | Just under the highest side load on the truck.                                                                                                                                                                     |
| 2,000,000 cycles, one per lift         | 1,080,000 cycles per arm                                 | One lift is many cycles of different sizes. This is the same damage as 2.22 service lives. The PI test is about 9% of **one** service life, and **Rev C, the arm that is cracking, would be expected to pass it.** |
| Three Rev D arms                       | Two Rev D arms, after one Rev C                          | Two with the 2.22 factor still meets 90/90. Three do not fit the calendar. The Rev C arm shows the test makes the field crack.                                                                                     |
| Set load so the gages match truck 3117 | Set the same **load** as the truck                       | Rev D's thinner tube strains about 14% more per pound. Matching strain would cut the load 12% and the damage by a third.                                                                                           |
| 3 to 5 Hz                              | 2.8 Hz                                                   | Side valve cannot do more than about 3.2 Hz at this load.                                                                                                                                                          |
| No visible crack at 2,000,000          | No crack 0.25 in by MT, and less than 10% stiffness loss | TS-014 8.1.                                                                                                                                                                                                        |

| **Role**                                 | **Name**             | **Signature** | **Date** |
|------------------------------------------|----------------------|---------------|----------|
| Prepared by                              |                      |               |          |
| Test Lab                                 | Shirley McDonald     |               |          |
| Project engineer, accepts the list above | Gregory Valdez, P.E. |               |          |

#### Appendix A. Running log (copy as needed)

Arm: \_\_\_\_\_\_\_\_ S target: \_\_\_\_\_\_\_\_ Cycle 1,000 values: side cell ±\_\_\_\_\_\_ lb side stroke ±\_\_\_\_\_\_ in slow ±400 lb stroke \_\_\_\_\_\_ in

| **Date** | **Time** | **Count** | **S half-range** | **V avg** | **Side cell, ±lb** | **Down cell, lb** | **Side stroke, ±in** | **Notes** | **Init.** |
|----------|----------|-----------|------------------|-----------|--------------------|-------------------|----------------------|-----------|-----------|
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |
|          |          |           |                  |           |                    |                   |                      |           |           |

#### Appendix B. Setup check and MT record (one sheet per arm)

Arm: \_\_\_\_\_\_\_\_ Date on bench: \_\_\_\_\_\_\_\_ Load cell cal dates: \_\_\_\_\_\_\_\_ Gage factor: \_\_\_\_\_\_\_\_

| **Setup check**                         | **Table value**        | **Reading** | **OK?** |
|-----------------------------------------|------------------------|-------------|---------|
| V after adapter hung                    | 39 (C) / 45 (D)        |             |         |
| V at 195 lb on HA-1                     | 129 (C) / 147 (D)      |             |         |
| Slow ±540: G1 / G2 / G3 / G4 toward FWD | section 6              |             |         |
| Slow ±540: G1 / G2 / G3 / G4 toward AFT | section 6              |             |         |
| S target from slow ±540                 | 221 (C) / 252 (D), ±5% |             |         |
| Slow ±400 lb stroke, before start       | about 1.05 in          |             |         |
| Slow ±400 lb stroke, cycle 1,000        | baseline               |             |         |
| Side cell at 2.8 Hz with S on target    | about ±480 lb          |             |         |

| **Count**   | **Date, time** | **FT** | **FB** | **AT** | **AB** | **Other welds** | **Slow ±400 stroke, in** | **Level II** |
|-------------|----------------|--------|--------|--------|--------|-----------------|--------------------------|--------------|
| Before test |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |
|             |                |        |        |        |        |                 |                          |              |

Corner boxes: write "clear" or the crack length in inches.

## TP-2611\_workbook.xlsx

[Open the file](output/TP-2611_workbook.xlsx) · Excel workbook, 62 KB

**Sheet: Summary**

| TP-2611 supporting workbook: SL-28 lift arm, Rev D durability |   |   |   |
|---|---|---|---|
| Work order 26-0188, charge 2611-40. Blue = typed-in input with its source. Black = live formula. Everything here reads from the other tabs. |   |   |   |
| The test | Value | Unit | Where it comes from |
| Side load at the load line, +/- | 540 | lb | Bench load. Highest side load on the truck was 549 lb |
| Steady down load, total | 280 | lb | 280 lb grabber. 85 lb is the adapter, so HA-1 cell reads 195 |
| Rate | 2.8 | Hz | Rate. Side valve runs out at about 3.2 Hz |
| Cycles, each of two Rev D arms | 1080000 | cycles | Bench load. 1,963,500 lifts at 62% arm-out x 2.22 |
| Peak stress on Rev D | 16072.5 | psi | Limit 30,000 (TS-014 5.3) |
| Hours left over by 1 May, full plan | 8.373 | h | Calendar |
| What we know going in | Value | Unit | Where it comes from |
| 90th percentile arm-out roll | 62 | % | Field list |
| Damage from lifts where the truck rolls with the arm out | 0.924 |   | Bench load, at the 90th percentile truck |
| Rev D stress at the weld toe against Rev C, side load | 1.1449 | x | Bench load. Goes up, not down |
| Rev D life against Rev C | 0.6647 | x | Bench load |
| Expected field life, Rev C / 90th percentile truck | 2.4913 | years | Bench load |
| Expected field life, Rev D / 90th percentile truck | 1.6559 | years | Bench load. 7 wanted |
| C-417 should crack near | 172000 | cycles | Bench load. If it does not, the test is not doing what the trucks do |
| Rev D expected to crack near | 115000 | cycles | Bench load |
| share of the cycles required | 0.106 |   | Bench load |
| Date that would happen | 2026-04-09 |   | Calendar |
| PI test (0 to 500 lb lift, 2,000,000) as a share of Rev C crack dose | 0.2494 |   | Bench load. Rev C would pass it |
| Tabs |   |   |   |
| Inputs | Every number typed in, with its source |   |   |
| Field list | 28 trucks: cart weight, arm-out roll, crack dose, severity |   |   |
| Static cal | Microstrain to pounds, and highest loads in the record |   |   |
| Rainflow | Cycle counts by stop and by corner, pasted from the script |   |   |
| Bench load | Truck damage to bench cycles, limits, and the PI test compared |   |   |
| Rate | Valve flow and tip weight |   |   |
| Gage targets | Setup check readings for each arm |   |   |
| Calendar | Day by day plan and the alternatives |   |   |
| Cross-checks | Weld curve, what-ifs, interlock, open points |   |   |
| Script | The counting script |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Change a blue cell and everything downstream follows. The exception is the rainflow paste: see the Rainflow tab. |   |   |   |
| Item | Value | Unit | Source |
| Tube Ix, Rev C (5x3x1/4) | 10.7 | in4 | ECN-1187 section table (AISC design wall 0.233) |
| Tube Iy, Rev C | 4.81 | in4 | ECN-1187 |
| Tube Sy, Rev C | 3.21 | in3 | ECN-1187 |
| Tube Ix, Rev D (5x3x3/16) | 8.53 | in4 | ECN-1187 (AISC design wall 0.174) |
| Tube Iy, Rev D | 3.85 | in4 | ECN-1187 |
| Tube Sy, Rev D | 2.57 | in3 | ECN-1187 |
| Tube Sx, Rev D | 3.41 | in3 | ECN-1187 |
| Pivot C/L to load line | 74 | in | 41270 Rev C and Rev D |
| Pivot C/L to cheek plate end, Rev C | 14 | in | 41270 Rev C |
| Pivot C/L to cheek plate end, Rev D | 19 | in | 41270 Rev D |
| Plate corner above/below tube centerline | 2 | in | Half of 4.00 plate, centered on tube (41270) |
| Gage station past cheek plate end | 3 | in | 17.00 minus 14.00, T3117\_gage\_cal Gage layout. Kept the same on every bench arm. |
| Gage distance from tube centerline, sideways | 1 | in | Half of 3.00 tube less 0.50 (Gage layout) |
| Gage height above/below tube centerline | 2.5 | in | Half of 5.00 tube |
| Young's modulus | 29000000 | psi | Steel |
| Specified min. yield, tube and plate | 50000 | psi | 41270 notes 2 and 3 (both 50 ksi) |
| Design life, years | 7 | yr | PI-2611 section 2 |
| Lifts per day | 1100 | lifts | PI-2611 section 2 |
| Days per year | 255 | days | PI-2611 section 2 |
| Service target | 1963500 | lifts | 7 x 1,100 x 255 |
| Rev D arms run to full duration | 2 | arms | Lab choice (TS-014 2.2). See Calendar tab for why not three. |
| Duration factor for that number of arms | 2.22 | lives | TS-014 table 6.2 |
| Peak stress limit | 30000 | psi | TS-014 5.3 |
| S-N slope, m | 3 |   | AISC 360 App. 3 / AWS D1.1 Category E (end of a partial-length plate narrower than the part it is welded to). See Cross-checks. |
| Category E constant | 11 | x10^8 ksi3 | Same. Used ONLY as a cross-check. It does not enter the bench cycles. |
| Side test load, +/- | 540 | lb | Lab choice: just under the highest side load in the record (TS-014 5.2) |
| Total steady down load at load line | 280 | lb | Grabber weight, ECN-1187. The truck record shows the same load during the swing (Static cal tab). |
| Tip adapter weight | 85 | lb | Bench workbook. Hangs BELOW the load cell, so the cell does not see it. |
| Test rate | 2.8 | Hz | Lab choice, see Rate tab |
| Bench time per MT stop | 0.5 | h | Bench workbook |
| First setup and checkout | 10 | h | Bench workbook |
| Arm change | 6 | h | Bench workbook, per arm |
| Daily start-up, zero check and shutdown | 0.5 | h/day | ASSUMED. Not in the bench workbook. |

**Sheet: Field list**

| What the field trucks say |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 trucks from D. Moretti's list. Cracking follows how often the truck rolls with the arm out, not cart weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Chart feed. #N/A is on purpose: it keeps a point off the plot. |   |   |
| Unit | Customer | Lifts at last MT or crack | Avg cart, lb | Arm-out roll, % | Cracked? | Known weld defect? | Arm-out rolls so far (thousands) | Fatigue dose at plate corner, ksi3 x10^6 | Dose vs average crack dose | Service remark | Roll % | Cracked | Not cracked |
| 3041 | Two Rivers Disposal, Council Bluffs IA | 790200 | 92 | 58 | Y | No | 458.316 | 1516.25 | 1.0723 | Found at PM. Both sides going. | 58 | 92 | #N/A |
| 3042 | Two Rivers Disposal, Council Bluffs IA | 701500 | 96 | 62 | Y | No | 434.93 | 1419.44 | 1.0038 | Arm replaced under warranty | 62 | 96 | #N/A |
| 3043 | Two Rivers Disposal, Council Bluffs IA | 912000 | 88 | 51 | Y | No | 465.12 | 1582.98 | 1.1195 |   | 51 | 88 | #N/A |
| 3045 | Nishna Waste, Shenandoah IA | 1258000 | 97 | 1 | N | No | 12.58 | 538.332 | 0.3807 | Stow interlock (opt. 118) from new | 1 | #N/A | 97 |
| 3046 | Nishna Waste, Shenandoah IA | 1240400 | 108 | 0 | N | No | 0 | 498.357 | 0.3524 | Stow interlock (opt. 118) from new | 0 | #N/A | 108 |
| 3048 | Prairie Haul, Lincoln NE | 1000600 | 101 | 24 | N | No | 240.144 | 1030.13 | 0.7285 |   | 24 | #N/A | 101 |
| 3049 | Prairie Haul, Lincoln NE | 1025900 | 99 | 19 | N | No | 194.921 | 922.011 | 0.6521 |   | 19 | #N/A | 99 |
| 3052 | Blue Valley Sanitation, Beatrice NE | 1172700 | 166 | 6 | N | No | 70.362 | 655.196 | 0.4634 | Yard waste in with trash Apr-Nov | 6 | #N/A | 166 |
| 3053 | Blue Valley Sanitation, Beatrice NE | 1190100 | 171 | 4 | N | No | 47.604 | 602.661 | 0.4262 | Grabber pads replaced twice | 4 | #N/A | 171 |
| 3056 | Siouxland Cart Service, Sioux City IA | 684300 | 148 | 62 | Y | No | 424.266 | 1384.64 | 0.9792 |   | 62 | 148 | #N/A |
| 3057 | Siouxland Cart Service, Sioux City IA | 540900 | 152 | 71 | Y | No | 384.039 | 1221.81 | 0.8641 | C-233, sent to lab | 71 | 152 | #N/A |
| 3060 | Two Rivers Disposal, Council Bluffs IA | 655800 | 94 | 65 | Y | No | 426.27 | 1378.43 | 0.9748 | C-260, sent to lab | 65 | 94 | #N/A |
| 3064 | Elkhorn Ridge Refuse, Fremont NE | 829800 | 112 | 43 | N | No | 356.814 | 1266.67 | 0.8958 | Retaped stripes, nothing at arm | 43 | #N/A | 112 |
| 3065 | Elkhorn Ridge Refuse, Fremont NE | 808000 | 109 | 52 | Y | No | 420.16 | 1423.6 | 1.0068 |   | 52 | 109 | #N/A |
| 3071 | Prairie Haul, Lincoln NE | 796000 | 104 | 28 | N | No | 222.88 | 902.774 | 0.6385 |   | 28 | #N/A | 104 |
| 3072 | Prairie Haul, Lincoln NE | 398700 | 97 | 31 | Y | Yes | 123.597 | 483.466 | 0.3419 | Paint bubbled at toe. C-301, sent to lab | 31 | 97 | #N/A |
| 3075 | Nishna Waste, Shenandoah IA | 876900 | 102 | 1 | N | No | 8.769 | 375.249 | 0.2654 | Stow interlock (opt. 118) from new | 1 | #N/A | 102 |
| 3080 | Blue Valley Sanitation, Beatrice NE | 846500 | 163 | 9 | N | No | 76.185 | 539.368 | 0.3814 |   | 9 | #N/A | 163 |
| 3081 | Blue Valley Sanitation, Beatrice NE | 824700 | 158 | 7 | N | No | 57.729 | 482.336 | 0.3411 |   | 7 | #N/A | 158 |
| 3084 | Siouxland Cart Service, Sioux City IA | 702600 | 155 | 60 | Y | No | 421.56 | 1384.91 | 0.9794 |   | 60 | 155 | #N/A |
| 3085 | Siouxland Cart Service, Sioux City IA | 598400 | 149 | 55 | N | No | 329.12 | 1101.26 | 0.7788 | Last MT was in Sept | 55 | #N/A | 149 |
| 3090 | Elkhorn Ridge Refuse, Fremont NE | 645000 | 115 | 38 | N | No | 245.1 | 900.225 | 0.6366 |   | 38 | #N/A | 115 |
| 3091 | Elkhorn Ridge Refuse, Fremont NE | 623600 | 111 | 45 | N | No | 280.62 | 984.533 | 0.6963 |   | 45 | #N/A | 111 |
| 3098 | Prairie Haul, Lincoln NE | 586300 | 103 | 22 | N | No | 128.986 | 572.933 | 0.4052 |   | 22 | #N/A | 103 |
| 3110 | Siouxland Cart Service, Sioux City IA | 461500 | 151 | 47 | N | No | 216.905 | 752.753 | 0.5324 |   | 47 | #N/A | 151 |
| 3116 | Sarpy Residential Hauling, Papillion NE | 444800 | 105 | 41 | N | No | 182.368 | 655.709 | 0.4637 |   | 41 | #N/A | 105 |
| 3117 | Sarpy Residential Hauling, Papillion NE | 432700 | 107 | 34 | N | No | 147.118 | 558.648 | 0.3951 | Instrumented truck, Feb 2026 | 34 | #N/A | 107 |
| 3118 | Sarpy Residential Hauling, Papillion NE | 445800 | 98 | 57 | N | No | 254.106 | 843.748 | 0.5967 |   | 57 | #N/A | 98 |
|   | Result | Value |   |   | Note |   |   |   |   |   |   |   |   |
|   | 90th percentile arm-out roll, % | 62 |   |   | TS-014 3.2 severity. Same answer (62) if the three interlock trucks are left out. |   |   |   |   |   |   |   |   |
|   | Trucks / cracked | 28 / 9 |   |   |   |   |   |   |   |   |   |   |   |
|   | Avg cart weight: cracked trucks, lb | 114.556 |   |   |   |   |   |   |   |   |   |   |   |
|   | Avg cart weight: uncracked trucks, lb | 122.105 |   |   | About the same. Cart weight does not sort the trucks. |   |   |   |   |   |   |   |   |
|   | Avg arm-out roll: cracked, % | 56.8889 |   |   |   |   |   |   |   |   |   |   |   |
|   | Avg arm-out roll: uncracked, % | 25.3158 |   |   | This one does. |   |   |   |   |   |   |   |   |
|   | Fewest arm-out rolls at a crack, good welds (thousands) | 384.039 |   |   |   |   |   |   |   |   |   |   |   |
|   | Most arm-out rolls at a crack, good welds (thousands) | 465.12 |   |   |   |   |   |   |   |   |   |   |   |
|   | Most arm-out rolls with a clean MT (thousands) | 356.814 |   |   | Every clean arm has fewer arm-out rolls than every cracked good-weld arm. |   |   |   |   |   |   |   |   |
|   | Average dose at crack, good welds, ksi3 | 1,414,008,306.78 |   |   | Rev C crack dose. Unit 3072 (C-301, 0.042 in undercut) is left out. |   |   |   |   |   |   |   |   |
|   | Lowest, good welds | 1,221,808,507.16 |   |   |   |   |   |   |   |   |   |   |   |
|   | Highest, good welds | 1,582,980,822.60 |   |   | Cracks were found at PM, some already over 1 in long, so true first-crack doses are lower than these. |   |   |   |   |   |   |   |   |
|   | Unit 3085 arm-out rolls TODAY (thousands) | 378.51 |   |   | Lifts to date, 3 Mar. Last MT was 9 Sep 2025. It is now about where the others cracked: MT it now. |   |   |   |   |   |   |   |   |
|   | Unit 3064 arm-out rolls TODAY (thousands) | 360.598 |   |   | Clean 16 Feb. Next one to watch. |   |   |   |   |   |   |   |   |
|   | Units 3041, 3043, 3056, 3065 and 3084 are listed as cracked with no note that the arm was changed, repaired or pulled. 3041 has run about 298,000 lifts since. Service needs to confirm. |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Static cal**

| Gages to pounds: truck 3117 static pull, 10 Feb 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| N. Hussain's readings. Adding and subtracting the four gages splits down load from side load and cancels the +13/+14 warm-up drift. |   |   |   |   |   |   |   |   |
| Pull | Load, lb (+down / +fwd) | G1 | G2 | G3 | G4 | V = (G1+G2-G3-G4)/4 | S = (-G1+G2-G3+G4)/4 | Tip movement, in |
| Down | 0 | 1 | -1 | 1 | -3 | 0.5 | -1.5 | 0 |
| Down | 200 | 90 | 93 | -90 | -93 | 91.5 | 0 | 0.16 |
| Down | 400 | 187 | 183 | -182 | -185 | 184.25 | -1.75 | 0.31 |
| Down | 600 | 280 | 276 | -272 | -279 | 276.75 | -2.75 | 0.48 |
| Down | 400 | 188 | 186 | -183 | -186 | 185.75 | -1.25 | 0.33 |
| Down | 0 | 0 | 4 | 1 | 2 | 0.25 | 1.25 | 0 |
| Sideways, toward front of truck | 0 | 0 | 0 | 1 | -1 | 0 | -0.5 | 0 |
| Sideways, toward front of truck | 150 | -63 | 63 | -64 | 64 | 0 | 63.5 | 0.2 |
| Sideways, toward front of truck | 300 | -126 | 121 | -127 | 124 | -0.5 | 124.5 | 0.39 |
| Sideways, toward front of truck | 450 | -184 | 183 | -186 | 187 | -0.5 | 185 | 0.59 |
| Sideways, toward front of truck | 300 | -125 | 122 | -125 | 124 | -0.5 | 124 | 0.39 |
| Sideways, toward front of truck | 0 | -1 | 2 | 1 | -1 | 0.25 | 0.25 | 0 |
| Sideways, toward rear of truck | 0 | 0 | -2 | 1 | 0 | -0.75 | -0.75 | 0 |
| Sideways, toward rear of truck | -150 | 62 | -59 | 63 | -64 | 1 | -62 | 0.2 |
| Sideways, toward rear of truck | -300 | 123 | -121 | 126 | -121 | -0.75 | -122.75 | 0.4 |
| Sideways, toward rear of truck | -450 | 187 | -184 | 183 | -189 | 2.25 | -185.75 | 0.59 |
| Sideways, toward rear of truck | -300 | 122 | -121 | 124 | -123 | 0 | -122.5 | 0.39 |
| Sideways, toward rear of truck | 0 | 1 | 2 | 2 | -1 | 0.5 | -0.5 | 0 |
| Result | Value | Unit |   | Check |   |   |   |   |
| Down sensitivity, V per lb | 0.4612 | ue/lb |   | Regression, 6 points |   |   |   |   |
| Side sensitivity, S per lb | 0.4121 | ue/lb |   | Regression, 12 points, both directions |   |   |   |   |
| Beam theory, down | 0.4592 | ue/lb |   | 57.00 in arm at the gages, Rev C tube |   |   |   |   |
| Beam theory, side | 0.4086 | ue/lb |   |   |   |   |   |   |
| Measured / theory, down | 1.0043 |   |   | Within about 1%: section properties and gage positions are good |   |   |   |   |
| Measured / theory, side | 1.0084 |   |   |   |   |   |   |   |
| Highest loads in the 40-stop record | Value | Unit |   | Note |   |   |   |   |
| Highest V in record (pasted from script) | 260.5 | ue |   | Stop 31 |   |   |   |   |
| Highest S, toward front | 226.25 | ue |   | Stop 30, truck pulling away with arm out |   |   |   |   |
| Highest S, toward rear | -178.5 | ue |   | Stop 30 |   |   |   |   |
| Highest down load | 564.839 | lb |   |   |   |   |   |   |
| Highest side load | 549.039 | lb |   | This is the TS-014 5.2 ceiling for the side axis |   |   |   |   |
| Highest side load the other way | 433.165 | lb |   |   |   |   |   |   |
| Average down load while the arm swings (pasted) | 281.856 | lb |   | 280 lb grabber hanging, nothing else. So the bench holds 280 lb down while it works the arm sideways. |   |   |   |   |
| Arm swing frequency on the truck (pasted) | 5 | Hz |   | About 6 swings over 100 lb range per pull-away. One lift is NOT one cycle. |   |   |   |   |

**Sheet: Rainflow**

| Cycle counting, 40 stops |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted in a script (Script tab), results pasted here. ASTM E1049 rainflow, stop by stop, on stress at each cheek plate corner. No small cycles dropped (TS-014 4.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Damage below is the sum of n x (stress range)^3 in ksi3. Blue is pasted. The script used 0.461193 and 0.412083 ue/lb; if the Static cal slopes are changed, re-run the script. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Rolled with arm out? | Max down, lb | Max side fwd, lb | Max side aft, lb | C Fwd top | C Aft top | C Fwd bottom | C Aft bottom | D Fwd top | D Aft top | D Fwd bottom | D Aft bottom | D side only | D down only |
| 1 | N | 402.76 | 63.0941 | -58.8474 | 393.019 | 301.892 | 301.892 | 393.019 | 595.586 | 457.003 | 457.003 | 595.586 | 57.9473 | 328.584 |
| 2 | N | 465.64 | 58.8474 | -63.7008 | 437.57 | 390.176 | 390.176 | 437.57 | 663.464 | 591.541 | 591.541 | 663.464 | 55.266 | 420.303 |
| 3 | Y | 423.359 | 254.803 | -220.829 | 1532.3 | 1590.49 | 1590.49 | 1532.3 | 2306.49 | 2395.18 | 2395.18 | 2306.49 | 1627.98 | 354.596 |
| 4 | N | 433.116 | 57.634 | -63.0941 | 405.933 | 391.082 | 391.082 | 405.933 | 615.252 | 593.087 | 593.087 | 615.252 | 60.4706 | 371.427 |
| 5 | Y | 403.302 | 321.537 | -260.263 | 2588.35 | 2440 | 2440 | 2588.35 | 3891.63 | 3670.57 | 3670.57 | 3891.63 | 3143.7 | 328.319 |
| 6 | N | 444.499 | 47.3206 | -66.1275 | 378.395 | 368.894 | 368.894 | 378.395 | 573.941 | 559.617 | 559.617 | 573.941 | 36.2292 | 393.914 |
| 7 | N | 439.079 | 46.7139 | -59.454 | 384.154 | 345.97 | 345.97 | 384.154 | 582.352 | 524.667 | 524.667 | 582.352 | 46.173 | 382.807 |
| 8 | Y | 458.051 | 343.984 | -283.317 | 3275.95 | 3099.07 | 3099.07 | 3275.95 | 4924.71 | 4661.84 | 4661.84 | 4924.71 | 4083.89 | 411.399 |
| 9 | N | 364.273 | 54.6007 | -71.5875 | 343.935 | 349.683 | 349.683 | 343.935 | 520.518 | 529.5 | 529.5 | 520.518 | 71.0821 | 282.695 |
| 10 | Y | 495.454 | 370.678 | -322.144 | 4167.27 | 3868.19 | 3868.19 | 4167.27 | 6265.29 | 5812.8 | 5812.8 | 6265.29 | 5139.47 | 475.971 |
| 11 | N | 370.236 | 50.9606 | -50.9606 | 315.988 | 344.07 | 344.07 | 315.988 | 478.73 | 521.376 | 521.376 | 478.73 | 47.0609 | 290.844 |
| 12 | N | 445.041 | 44.8939 | -59.454 | 346.056 | 413.047 | 413.047 | 346.056 | 524.731 | 625.995 | 625.995 | 524.731 | 44.1925 | 392.136 |
| 13 | Y | 494.912 | 208.089 | -163.195 | 1050.15 | 1051.18 | 1051.18 | 1050.15 | 1584.32 | 1586.27 | 1586.27 | 1584.32 | 856.242 | 468.215 |
| 14 | Y | 374.572 | 232.356 | -182.002 | 1258.59 | 1203.92 | 1203.92 | 1258.59 | 1895.49 | 1813.49 | 1813.49 | 1895.49 | 1247.65 | 303.122 |
| 15 | N | 392.46 | 44.2872 | -80.6876 | 346.366 | 319.316 | 319.316 | 346.366 | 524.609 | 484.304 | 484.304 | 524.609 | 50.5146 | 315.854 |
| 16 | N | 443.957 | 61.8807 | -83.1143 | 385.967 | 405.889 | 405.889 | 385.967 | 584.883 | 615.278 | 615.278 | 584.883 | 70.609 | 387.645 |
| 17 | N | 391.918 | 55.2073 | -66.1275 | 344.257 | 335.722 | 335.722 | 344.257 | 521.667 | 508.849 | 508.849 | 521.667 | 49.0911 | 317.785 |
| 18 | Y | 448.836 | 333.671 | -285.137 | 2969.95 | 2714.23 | 2714.23 | 2969.95 | 4466.11 | 4079.17 | 4079.17 | 4466.11 | 3582.06 | 397.373 |
| 19 | N | 439.621 | 79.4743 | -71.5875 | 451.589 | 376.226 | 376.226 | 451.589 | 683.919 | 569.678 | 569.678 | 683.919 | 79.1453 | 383.423 |
| 20 | N | 410.349 | 69.1608 | -80.6876 | 385.545 | 378.676 | 378.676 | 385.545 | 583.79 | 573.779 | 573.779 | 583.79 | 85.2435 | 342.401 |
| 21 | Y | 459.677 | 297.27 | -240.85 | 2298.8 | 2157.38 | 2157.38 | 2298.8 | 3458.9 | 3247.54 | 3247.54 | 3458.9 | 2531.72 | 413.049 |
| 22 | N | 420.106 | 68.5542 | -63.7008 | 367.371 | 340.106 | 340.106 | 367.371 | 556.113 | 515.789 | 515.789 | 556.113 | 55.8362 | 349.994 |
| 23 | Y | 421.19 | 396.158 | -332.457 | 4685.79 | 4319.13 | 4319.13 | 4685.79 | 7041.51 | 6488.3 | 6488.3 | 7041.51 | 6020.03 | 360.566 |
| 24 | N | 527.979 | 68.5542 | -66.7341 | 532.6 | 540.343 | 540.343 | 532.6 | 807.417 | 819.673 | 819.673 | 807.417 | 72.9614 | 536.313 |
| 25 | N | 425.527 | 49.1406 | -54.6007 | 343.223 | 407.05 | 407.05 | 343.223 | 520.574 | 616.979 | 616.979 | 520.574 | 48.3872 | 368.494 |
| 26 | N | 488.949 | 44.2872 | -66.7341 | 424.698 | 490.058 | 490.058 | 424.698 | 643.471 | 743.05 | 743.05 | 643.471 | 62.8111 | 458.664 |
| 27 | Y | 439.079 | 276.643 | -248.736 | 2008.75 | 1934.15 | 1934.15 | 2008.75 | 3022.29 | 2911.52 | 2911.52 | 3022.29 | 2185.56 | 382.689 |
| 28 | N | 399.507 | 48.5339 | -67.9475 | 316.183 | 317.786 | 317.786 | 316.183 | 479.199 | 482.044 | 482.044 | 479.199 | 50.4594 | 320.126 |
| 29 | N | 364.273 | 80.6876 | -71.5875 | 313.981 | 351.239 | 351.239 | 313.981 | 475.312 | 531.837 | 531.837 | 475.312 | 76.447 | 285.513 |
| 30 | Y | 359.936 | 549.04 | -433.165 | 10794.7 | 10157.6 | 10157.6 | 10794.7 | 16210.6 | 15248.8 | 15248.8 | 16210.6 | 15072.4 | 273.804 |
| 31 | N | 564.839 | 52.174 | -56.4207 | 635.386 | 545.47 | 545.47 | 635.386 | 963.841 | 827.663 | 827.663 | 963.841 | 46.6678 | 618.456 |
| 32 | Y | 405.47 | 182.002 | -134.075 | 792.209 | 735.893 | 735.893 | 792.209 | 1195.47 | 1110.34 | 1110.34 | 1195.47 | 546.473 | 339.632 |
| 33 | N | 475.94 | 60.0607 | -52.7806 | 431.847 | 405.098 | 405.098 | 431.847 | 654.845 | 614.356 | 614.356 | 654.845 | 51.0995 | 440.598 |
| 34 | N | 371.862 | 46.1072 | -52.7806 | 355.421 | 279.501 | 279.501 | 355.421 | 538.444 | 423.973 | 423.973 | 538.444 | 47.9746 | 292.267 |
| 35 | N | 389.75 | 60.0607 | -50.9606 | 290.741 | 401.223 | 401.223 | 290.741 | 441.02 | 607.923 | 607.923 | 441.02 | 45.9116 | 317.17 |
| 36 | Y | 462.388 | 251.163 | -212.942 | 1611.78 | 1488.58 | 1488.58 | 1611.78 | 2427.74 | 2242.24 | 2242.24 | 2427.74 | 1581.36 | 421.281 |
| 37 | N | 510.09 | 50.9606 | -42.4672 | 438.942 | 407.607 | 407.607 | 438.942 | 666.265 | 618.278 | 618.278 | 666.265 | 38.2974 | 500.733 |
| 38 | N | 435.826 | 69.1608 | -55.814 | 368.311 | 363.383 | 363.383 | 368.311 | 558.666 | 550.607 | 550.607 | 558.666 | 62.1585 | 375.742 |
| 39 | Y | 416.312 | 264.51 | -234.176 | 1740.64 | 1688.85 | 1688.85 | 1740.64 | 2619.03 | 2542.94 | 2542.94 | 2619.03 | 1958.24 | 350.633 |
| 40 | N | 442.331 | 47.3206 | -50.3539 | 345.579 | 357.608 | 357.608 | 345.579 | 524.084 | 542.247 | 542.247 | 524.084 | 44.9418 | 381.556 |
| Average, rolled |   |   |   |   | 2912.52 | 2746.33 | 2746.33 | 2912.52 | 4379.26 | 4129.36 | 4129.36 | 4379.26 | 3541.2 | 377.189 |
| Average, not rolled |   |   |   |   | 387.81 | 381.812 | 381.812 | 387.81 | 587.796 | 578.811 | 578.811 | 587.796 | 56.0376 | 379.056 |
| Ratio |   |   |   |   | 7.5102 | 7.1929 | 7.1929 | 7.5102 | 7.4503 | 7.1342 | 7.1342 | 7.4503 | 63.1932 | 0.9951 |
| Share of stops rolled with arm out, this record |   |   |   |   | 0.35 | Life average for this truck on the Service list is 34%. The record is typical for the truck, but the truck is NOT the 90th percentile. |   |   |   |   |   |   |   |   |
| Joining factor |   |   |   |   | 1.036 | Pasted. Stops counted one by one miss the cycles that pair a peak in one stop with a valley in another. 1,000-stop routes at 62% arm-out, built from these stops and counted end to end, give 3.6% more. |   |   |   |   |   |   |   |   |
| Rev C damage per lift, rolled |   |   |   |   | 3017.37 |   |   |   |   |   |   |   |   |   |
| Rev C damage per lift, not rolled |   |   |   |   | 401.771 |   |   |   |   |   |   |   |   |   |
| Rev D damage per lift, rolled |   |   |   |   | 4536.91 | Worst corner used: fwd top / aft bottom. |   |   |   |   |   |   |   |   |
| Rev D damage per lift, not rolled |   |   |   |   | 608.957 |   |   |   |   |   |   |   |   |   |
| Histogram, Rev D, fwd top corner: the cycles behind those numbers (14 rolled stops, 26 not rolled) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bin from, ksi | Cycles, rolled | Eff. range, ksi | Damage |   | Cycles, not rolled | Eff. range, ksi | Damage |   |   |   |   |   |   |   |
| 0 | 6544.5 | 0.2421 | 92.88 |   | 12994.5 | 0.2398 | 179.087 |   |   |   |   |   |   |   |
| 1 | 125 | 1.4899 | 413.437 |   | 211 | 1.4767 | 679.521 |   |   |   |   |   |   |   |
| 2 | 30 | 2.3637 | 396.163 |   | 24 | 2.2615 | 277.606 |   |   |   |   |   |   |   |
| 3 | 12 | 3.4453 | 490.74 |   | 1 | 3.0042 | 27.1123 |   |   |   |   |   |   |   |
| 4 | 10 | 4.3879 | 844.804 |   | 4 | 4.8419 | 454.045 |   |   |   |   |   |   |   |

… (20 more rows in the original file)

**Sheet: Bench load**

| From truck data to bench numbers |   |   |   |   |
|---|---|---|---|---|
| Same damage at the plate corner on the bench as in service, times the TS-014 duration factor. |   |   |   |   |
| Step | Rev C | Rev D | Unit | How |
| Moment arm, load line to plate end | 60 | 55 | in |   |
| Corner stress per lb DOWN | 11.215 | 12.8957 | psi/lb | Moment x 2.00 in / Ix (plate corner is 2.00 in off center, not at the top face) |
| Corner stress per lb SIDE | 18.6916 | 21.4008 | psi/lb | Moment / Sy (plate end weld is on the side wall, full distance off center) |
| Rev D / Rev C, down |   | 1.1499 |   | Same load, more stress at the weld toe |
| Rev D / Rev C, side |   | 1.1449 |   | ECN-1187 checks the weld throat only. Elkhorn found the cracks in the TUBE at the weld toe. |
| Rev D life / Rev C life, same use |   | 0.6647 |   | Cubed. Rev D should last about two thirds as long as Rev C |
| Damage per lift at the 90th percentile truck | 2023.44 | 3044.29 | ksi3 | Rolled and not-rolled lifts mixed at the TS-014 severity |
| share of that from lifts rolled with the arm out | 0.9245 | 0.924 |   |   |
| Damage in the service target | 3,973,024,533.79 | 5,977,458,300.29 | ksi3 | x 1,963,500 lifts |
| x duration factor |   | 13,269,957,426.65 | ksi3 | TS-014 6.2 |
| Bench stress range, side +/- load | 20.1869 | 23.1128 | ksi | Steady 280 lb down adds no range |
| Damage per bench cycle | 8226.4 | 12347 | ksi3 |   |
| Cycles required, each Rev D arm, exact |   | 1,074,755.22 | cycles | TS-014 4.3 |
| CYCLES REQUIRED, EACH REV D ARM |   | 1080000 | cycles | Rounded up to the next 10,000 |
| Cycles when the arm should crack, if bench = field | 171887 | 114523 | cycles | Average field crack dose (Field list). For Rev D this assumes the same weld class; only the stress changes. |
| from the lowest field dose | 148523 | 98956.2 | cycles |   |
| from the highest field dose | 192427 | 128208 | cycles |   |
| as a share of the cycles required |   | 0.106 |   |   |
| Expected field life, 90th percentile truck, lifts | 698814 | 464479 | lifts |   |
| Expected field life, years at 1,100 a day | 2.4913 | 1.6559 | years | Against 7 wanted |
| C-417 stops if no crack by | 250000 |   | cycles | Lab choice: about 1.3 times the longest-lasting field arm |
| C-417 crack earlier than this means check the setup | 80000 |   | cycles | Lab choice: about half the expected number |
| Check: side load against highest in record, lb | 540 | 549.039 | lb | TS-014 5.2. Left: test. Right: highest found. |
|   | OK |   |   |   |
| Check: down load against highest in record, lb | 280 | 564.839 | lb | TS-014 5.2 |
|   | OK |   |   |   |
| Check: peak stress at the plate corner section | 14018.7 | 16072.5 | psi | Side plus down, at the extreme tube corner |
|   |   | OK, limit 30,000 |   |   |
| What the test in PI-2611 section 3 would show |   |   |   |   |
| Stress range at corner, 0 to 500 lb down | 5.6075 | 6.4478 | ksi |   |
| Damage in 2,000,000 cycles | 352,640,682.82 | 536,131,063.02 | ksi3 |   |
| As a share of the field crack dose | 0.2494 | 0.3792 |   | Rev C, the arm that cracks in the field, would be expected to PASS this test. So a Rev D pass would mean nothing. |
| As a share of one service life at the 90th percentile |   | 0.0897 |   |   |
| Gage matching (PI section 3, third bullet) |   |   |   |   |
| Side strain at the gages per lb, 3.00 in past the plate end | 0.4086 | 0.4657 | ue/lb |   |
| Load on Rev D if its gages were set to the truck (Rev C) strain |   | 0.8774 | of truck load | The thinner tube strains more per pound, so matching strain would under-load it. The truck puts in a LOAD. We match load. |
| Damage that would leave |   | 0.6754 |   |   |

**Sheet: Rate**

| How fast the bench can go |   |   |   |
|---|---|---|---|
| Two limits: oil through the side servovalve, and the weight of the tip adapter outboard of the load cell. |   |   |   |
| Item | Value | Unit | Note |
| Side actuator piston area | 1.35 | in2 | Bench workbook, HA-3 |
| Side servovalve, full flow | 5 | gpm | Bench workbook. The pump (12 gpm) is not the limit. |
| Side tip movement per lb, Rev D | 0.0013 | in/lb | Pull check, 5 Mar, D-01, both directions |
| Stroke at test load, +/- | 0.7087 | in | Actuator has +/-3.0 |
| Side oil flow at test rate | 4.3722 | gpm | Peak of a sine wave |
| share of the valve | 0.8744 |   | Keep under about 90% so the wave stays a sine |
| Fastest the valve allows | 3.202 | Hz | The top of the 3 to 5 Hz in the PI cannot be reached at this load |
| Weight moving at the tip | 108.28 | lb | Adapter plus about a quarter of the arm (cantilever rule) |
| Sideways natural frequency on the bench | 8.2945 | Hz | Estimate |
| Arm load / load cell reading at test rate | 1.1286 |   | The cell sits between the rod and the adapter. At speed it reads LOW: it misses the push from the adapter swinging. |
| Expected side load cell reading at test rate, +/- | 478.464 | lb | So the load is set by the arm gages, not by the cell |
| Extra damage if the cell were set to 540 instead | 0.4376 |   | Why this matters |
| Rate, Hz | Valve used, gpm | Share | Arm load / cell reading |
| 1 | 1.5615 | 0.3123 | 1.0147 |
| 2 | 3.123 | 0.6246 | 1.0617 |
| 2.5 | 3.9038 | 0.7808 | 1.0999 |
| 2.8 | 4.3722 | 0.8744 | 1.1286 |
| 3 | 4.6845 | 0.9369 | 1.1505 |
| 3.5 | 5.4653 | 1.0931 | 1.2166 |
| 4 | 6.2461 | 1.2492 | 1.303 |
| 5 | 7.8076 | 1.5615 | 1.5708 |
| Red = valve cannot do it. |   |   |   |
| Down actuator: steady load, almost no flow. Load cell should read | 195 | lb | 280 lb total less the 85 lb adapter already hanging there |

**Sheet: Gage targets**

| What the gages should read |   |   |   |   |
|---|---|---|---|---|
| Beam theory for each arm. Used to check the setup. The running target is the arm's own slow-pull reading at 540 lb. |   |   |   |   |
| Microstrain | C-417 (gages at 17.00) | D-01, D-02 (gages at 22.00) | Unit | Note |
| Gage station from pivot | 17 | 22 | in | 3.00 in past the plate end on both |
| V per lb down | 0.4592 | 0.5255 | ue/lb |   |
| S per lb side | 0.4086 | 0.4657 | ue/lb | Truck cal gave 0.412 on Rev C |
| V with adapter hung, no actuator | 39.0348 | 44.6699 | ue | Gages zeroed with the adapter OFF |
| V with 280 lb total down | 128.585 | 147.148 | ue |   |
| S at 540 lb side | 220.661 | 251.5 | ue |   |
| S low limit in running | 217.351 | 247.728 | ue | -1.5% (532 lb) |
| S high limit in running | 223.971 | 255.273 | ue | +1.5% (548 lb). Highest in the record is 549. |
| Slow pull checks, fwd | C-417 | D arms |   |   |
| G1 at 280 down, 540 fwd | -92.0757 | -104.352 | ue |   |
| G2 at 280 down, 540 fwd | 349.246 | 398.648 | ue |   |
| G3 at 280 down, 540 fwd | -349.246 | -398.648 | ue |   |
| G4 at 280 down, 540 fwd | 92.0757 | 104.352 | ue |   |
| G1 at 280 down, 540 aft | 349.246 | 398.648 | ue |   |
| G2 at 280 down, 540 aft | -92.0757 | -104.352 | ue |   |
| G3 at 280 down, 540 aft | 92.0757 | 104.352 | ue |   |
| G4 at 280 down, 540 aft | -349.246 | -398.648 | ue |   |

**Sheet: Calendar**

| April calendar |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Can it be done by Friday 1 May? Plan below is the longest case we are signing up for: C-417 cracks late and both Rev D arms go the full distance. |   |   |   |   |   |   |   |   |
| Task | Cycles | Run hours | MT stops | Bench hours | Running total, h | Ends | Note |   |
| Setup and checkout, both actuators |   |   |   | 10 | 10 | Mon 6 Apr, about 16:15 |   |   |
| C-417 on |   |   |   | 6 | 16 | Tue 7 Apr, about 06:45 |   |   |
| C-417 run | 200000 | 19.8413 | 8 | 23.8413 | 39.8413 | Wed 8 Apr, about 15:05 | Plan to 200,000. MT every 25,000 |   |
| D-01 on (C-417 off) |   |   |   | 6 | 45.8413 | Wed 8 Apr, about 21:05 |   |   |
| D-01 run | 1080000 | 107.143 | 12 | 113.143 | 158.984 | Tue 21 Apr, about 10:14 | MT 25,000 to 200,000 by 25,000s, then 300,000, 500,000, 750,000 and the end |   |
| D-02 on (D-01 off) |   |   |   | 6 | 164.984 | Tue 21 Apr, about 16:14 |   |   |
| D-02 run | 1080000 | 107.143 | 12 | 113.143 | 278.127 | Fri 1 May, about 13:22 | Same |   |
| Hours left over by 1 May |   |   |   | 8.373 | Net of the daily start-up and shutdown allowance. Less than one day. |   |   |   |
| Slowest rate that still finishes, Hz |   |   |   | 2.7033 |   |   |   |   |
| Date | Day | Staffed, h | Net bench, h | Running total, h | On the bench at close |   | D-arm cycles at close |   |
| start |   |   |   | 0 |   |   |   |   |
| 2026-04-06 | Mon | 16 | 15.5 | 15.5 | C-417 on |   |   |   |
| 2026-04-07 | Tue | 16 | 15.5 | 31 | C-417 run |   |   |   |
| 2026-04-08 | Wed | 16 | 15.5 | 46.5 | D-01 run |   | 6000 |   |
| 2026-04-09 | Thu | 16 | 15.5 | 62 | D-01 run |   | 154000 |   |
| 2026-04-10 | Fri | 16 | 15.5 | 77.5 | D-01 run |   | 302000 |   |
| 2026-04-11 | Sat | 0 | 0 | 77.5 | Closed or bench down |   |   |   |
| 2026-04-12 | Sun | 0 | 0 | 77.5 | Closed or bench down |   |   |   |
| 2026-04-13 | Mon | 16 | 15.5 | 93 | D-01 run |   | 450000 |   |
| 2026-04-14 | Tue | 0 | 0 | 93 | Closed or bench down |   |   | Pump filter and oil change, bench down all day |
| 2026-04-15 | Wed | 16 | 15.5 | 108.5 | D-01 run |   | 598000 |   |
| 2026-04-16 | Thu | 16 | 15.5 | 124 | D-01 run |   | 746000 |   |
| 2026-04-17 | Fri | 16 | 15.5 | 139.5 | D-01 run |   | 894000 |   |
| 2026-04-18 | Sat | 0 | 0 | 139.5 | Closed or bench down |   |   |   |
| 2026-04-19 | Sun | 0 | 0 | 139.5 | Closed or bench down |   |   |   |
| 2026-04-20 | Mon | 16 | 15.5 | 155 | D-01 run |   | 1042000 |   |
| 2026-04-21 | Tue | 16 | 15.5 | 170.5 | D-02 run |   | 53000 |   |
| 2026-04-22 | Wed | 8 | 7.5 | 178 | D-02 run |   | 124000 | Second shift off, plant electrical work |
| 2026-04-23 | Thu | 16 | 15.5 | 193.5 | D-02 run |   | 272000 |   |
| 2026-04-24 | Fri | 16 | 15.5 | 209 | D-02 run |   | 420000 |   |
| 2026-04-25 | Sat | 0 | 0 | 209 | Closed or bench down |   |   |   |
| 2026-04-26 | Sun | 0 | 0 | 209 | Closed or bench down |   |   |   |
| 2026-04-27 | Mon | 16 | 15.5 | 224.5 | D-02 run |   | 568000 |   |
| 2026-04-28 | Tue | 16 | 15.5 | 240 | D-02 run |   | 716000 |   |
| 2026-04-29 | Wed | 16 | 15.5 | 255.5 | D-02 run |   | 864000 |   |
| 2026-04-30 | Thu | 16 | 15.5 | 271 | D-02 run |   | 1012000 |   |
| 2026-05-01 | Fri | 16 | 15.5 | 286.5 | Done |   |   |   |
| Total |   | 296 | 286.5 |   |   |   |   |   |
| Other ways to spend the same four weeks |   |   |   |   |   |   |   |   |
| Case | Rev D arms | Duration factor | Rate, Hz | Cycles per arm | Total bench hours | Hours left over | Fits? |   |
| THE PLAN: C-417 to 200,000, two Rev D | 2 | 2.22 | 2.8 | 1080000 | 278.127 | 8.373 | Yes |   |
| C-417 runs to its 250,000 cap | 2 | 2.22 | 2.8 | 1080000 | 284.087 | 2.4127 | Yes |   |
| Three Rev D arms plus C-417 | 3 | 1.94 | 2.8 | 940000 | 355.603 | -69.1032 | No |   |
| Three Rev D arms plus C-417, at the valve limit | 3 | 1.94 | 3.2 | 940000 | 318.153 | -31.6528 | No |   |
| Three Rev D arms, no C-417 | 3 | 1.94 | 2.8 | 940000 | 325.762 | -39.2619 | No |   |
| Two Rev D arms, side load at +/-490 | 2 | 2.22 | 2.8 | 1440000 | 349.556 | -63.0556 | No |   |
| Two Rev D arms at 2.0 Hz | 2 | 2.22 | 2 | 1080000 | 371.778 | -85.2778 | No |   |
| What we expect to happen: D-01 cracks early and the test stops (TS-014 6.3) |   |   |   |   |   |   |   |   |
| D-01 bench hours to the expected crack |   |   |   | 13.8614 |   |   |   |   |
| Running total, with C-417 at its expected number |   |   |   | 56.4136 |   |   |   |   |
| Date |   |   |   | 2026-04-09 |   |   |   |   |
| Latest, taking the plan hours for C-417 and 220,000 cycles on D-01 |   |   |   | 2026-04-10 | 220,000 is about twice the expected number |   |   |   |
| MT stops: planned date, time and shift |   |   |   |   |   |   |   |   |
| TS-014 8.2 needs a Level II. Only M. Washington (days) and S. McDonald are. Day shift taken as 06:00 to 14:00. Assumes nothing goes wrong, so read the times as a guide. |   |   |   |   |   |   |   |   |
| Arm | Stop no. | Cycles | Bench hours at stop | Date | Clock | Shift |   |   |
| C-417 | 1 | 25000 | 18.4802 | 2026-04-07 | 09:13 | Days |   |   |
| C-417 | 2 | 50000 | 21.4603 | 2026-04-07 | 12:12 | Days |   |   |

… (30 more rows in the original file)

**Sheet: Cross-checks**

| Cross-checks and what-ifs |   |   |   |
|---|---|---|---|
| None of these change the bench numbers. They show whether the numbers can be believed. |   |   |   |
| Does the weld curve agree with the field? | Rev C | Rev D | Note |
| Category E design life, 90th percentile truck, lifts | 543629 | 361333 | Lower-bound design curve, N = 11x10^8 / range^3. Quoted from memory of the published standard; check the edition we hold before citing it outside the lab. |
| Field average at crack, same truck, lifts | 698814 | 464479 | Field arms go a bit past the design curve, as good welds should. The slope and the stress location hold up. |
| Field / curve | 1.2855 | 1.2855 |   |
| If the severity is off: cycles each Rev D arm would need |   |   |   |
| Case | Arm-out roll, % | Cycles per arm | Note |
| As planned | 62 | 1080000 |   |
| Fleet middle | 39.5 | 770000 |   |
| Worst truck on the list (3057) | 71 | 1200000 |   |
| 90th percentile truck, pull-aways 10% harder than 3117 | 62 | 1410000 | Two Rivers and Siouxland are on piece rate. We have strain from one driver on one route only. |
| Every truck with the stow interlock | 1 | 230000 | Share of lifts as seen at Nishna, 0 to 1% |
| Interlock: expected lifts to crack if the arm never rolls out of stow (1% of lifts) |   |   |   |
|   | Rev C | Rev D | Note |
| Expected lifts to crack | 3,304,321.05 | 2,181,317.02 | Average, not a 90/90 figure. Field agrees so far: the three interlock trucks are clean, two of them past 1.2 million lifts. |
| Years at 1,100 a day | 11.7801 | 7.7765 |   |
| How much better the joint has to get (no interlock, 90th percentile) |   |   |   |
| Stress at the toe, as a share of Rev C, for an average arm to last 7 years | 0.7087 |   | Rev D is at 1.15 times Rev C |
| and to pass this test (x 2.22) | 0.5432 |   | A bigger weld does not do this. Less sideways load, more side section at the plate end, or a better end detail would. |
| what the 1/4 tube with the longer 19.00 plates would give | 0.9167 |   | Better than Rev C, nowhere near enough without the interlock |
| ECN-1187 check calculation, redone |   |   |   |
| Weld throat stress, psi | 1519.04 | 681.916 | Arithmetic is right: down 55%. But it is the weld throat, in lift. The cracks are in the tube wall at the toe. |
| Tube stress at plate corner, side, per 100 lb, psi | 1869.16 | 2140.08 | Not in the ECN. Goes UP on Rev D: the tube got thinner (Sy 3.21 to 2.57) faster than the plate got longer. |
| Not checked, or could not be |   |   |   |
| - One truck, one driver, 40 stops. Contractor-bag stops and missed grabs were cut out of the record (run log), so down loads are on the light side. 92% of the damage at the 90th percentile is from arm-out lifts, so this matters little, but ask N. Hussain on the 23rd what was dropped. |   |   |   |
| - Gages were zeroed with the arm stowed. Taken as no bending in that position. A steady offset would not change any range. |   |   |   |
| - No gages on the side walls. Corner stress is beam theory from the top and bottom gages. The static cal agrees with beam theory to about 1%. |   |   |   |
| - Rev D crack estimate assumes the 3/8 plate end is the same weld class as the 1/4. A thicker plate is if anything a little worse. |   |   |   |

**Sheet: Script**

- Script used for the counting
- Python 3, pandas and numpy. Reads T3117\_route\_2026-02-11.csv as received.
- # Rainflow per ASTM E1049 (simplified method for half and full cycles, 5.4.4)
- import pandas as pd, numpy as np
- def turning(x):
- x=np.asarray(x,float); x=x\[np.r\_\[True,np.diff(x)!=0\]\]; d=np.diff(x)
- return x\[np.r\_\[True,d\[1:\]\*d\[:-1\]&lt;0,True\]\]
- def rainflow(x):
- out,st=\[\],\[\]
- for v in turning(x):
- st.append(v)
- while len(st)&gt;=3:
- X=abs(st\[-1\]-st\[-2\]); Y=abs(st\[-2\]-st\[-3\])
- if X&lt;Y: break
- if len(st)==3: out.append((Y,.5)); st.pop(0)
- else: out.append((Y,1.)); del st\[-3:-1\]
- out+=\[(abs(a-b),.5) for a,b in zip(st\[:-1\],st\[1:\])\]
- return np.array(out)
- # Units: gages in microstrain, loads in lb, stress in ksi
- d = pd.read\_csv('T3117\_route\_2026-02-11.csv', comment='#')
- KV, KS = 0.461193, 0.412083                       # ue per lb, Static cal tab
- d\['P'\] = ( d.G1 + d.G2 - d.G3 - d.G4)/4/KV        # down load at load line
- d\['Q'\] = (-d.G1 + d.G2 - d.G3 + d.G4)/4/KS        # side load, + toward front
- psi\_per\_lb = {'C': (60\*2/10.7, 60/3.21), 'D': (55\*2/8.53, 55/2.57)}   # (down, side)
- corner = {'Fwd top': (1,-1), 'Aft top': (1,1), 'Fwd bottom': (-1,-1), 'Aft bottom': (-1,1)}
- for stop, x in d.groupby('stop'):
- rolled = ((x.stow\_sw == 0) &amp; (x.speed\_mph &gt; 2)).any()     # Service's own definition
- for rev, (kp, kq) in psi\_per\_lb.items():
- for name, (a, b) in corner.items():
- c = rainflow((a\*x.P\*kp + b\*x.Q\*kq)/1000)
- print(stop, rolled, rev, name, (c\[:,1\]\*c\[:,0\]\*\*3).sum())
- # Joining factor: 8 routes of 1,000 stops, each stop drawn at random from the 14 rolled
- # stops (chance 0.62) or the 26 others, strung end to end and counted as one history.
- # Damage / sum of the single-stop damages = 1.036 (worst corner, both revs; spread under 0.001).
