# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SP-07\_Rev3\_Stockpile\_Inventory\_2026.docx

[Open the file](output/SP-07_Rev3_Stockpile_Inventory_2026.docx) · Word document, 201 KB

#### 1. Purpose

To measure finished product stockpiles at each yard at month end so that Accounting can book inventory tons. The normal method is now a drone flight. Measuring from the ground (robot and rover) is the backup for days a yard can’t be flown.

#### 2. Scope

2.1 Covers all finished product piles and bins at all yards. Does not cover raw shot rock, overburden or pit volumes (see SP-09).

2.2 Work is done on the last two working days of the month. Tons are due to Accounting by 10:00 AM on the first working day of the new month.

2.3 Site Safety Rule SSR-14 applies to everything here. If this procedure and SSR-14 ever disagree, follow the stricter one.

#### 3. Responsibilities

| **Who**         | **Does what**                                                                                                                                          |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Survey Manager  | Approves the procedure and the monthly report. Decides when a yard goes to the backup method.                                                          |
| Party chief     | Runs the field work, measures targets, checks control, signs the field sheet. Is also the remote pilot or the visual observer. The crew is two people. |
| Remote pilot    | Holds a current FAA Part 107 certificate. Checks weather and LAANC, makes the go/no-go call, flies.                                                    |
| Visual observer | Watches the aircraft and the block on every flight and has no other job while it is up. Helps with targets before and after.                           |
| Yard lead       | Stops loaders and trucks, calls the block clear by radio, releases piles before anyone walks on them, confirms product names.                          |
| Survey office   | Processes the photos, checks the model against the checkpoints, prepares the report.                                                                   |
| QC lab          | Issues loose density for each product. Survey does not change densities.                                                                               |

#### 4. Equipment

| **For**   | **Bring**                                                                                                                                              |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Flying    | DJI Mavic 3 Enterprise with RTK module, controller, batteries per Table 1 in the fire-rated bag. In cold weather keep the batteries in the heated cab. |
| Targets   | 24 in. vinyl checkerboards: 9 for most yards, 13 for Southport. 4 stakes each, hammer, rag for frost.                                                  |
| Measuring | GNSS rover and data collector, 2 m fixed-height pole with bipod.                                                                                       |
| Safety    | Hard hat, safety glasses, steel-toe boots, Class 2 vest (Class 3 before sunrise, after sunset, in fog or snow), yard radio, truck strobe and flag.     |
| Backup    | Robotic total station with tripod and backsight, 100 ft tape, wood lath and paint.                                                                     |
| Paper     | Field sheet (Attachment A), last month’s pile sketch, this procedure.                                                                                  |

#### 5. Datum and control

5.1 Horizontal: NAD83(2011), InGCS Johnson-Marion, US survey feet. Vertical: NAVD88, GEOID18.

5.2 Corrections: INCORS network RTK. Fixed solution only. Do not store shots with PDOP over 4.

5.3 Before starting and before leaving, check into two yard control points. Agreement must be 0.10 ft horizontal and 0.10 ft vertical. If not, re-initialize and try again. If it still does not check, call the Survey Manager and do not measure.

5.4 Use only the October 2024 yard control list. Delete the 2016 State Plane East / GEOID12B list from every data collector. Quick test that you have the right list: HS-1 at Harding reads N 265682.722, E 776539.450, elev. 678.369.

#### 6. Field procedure

**Yard settings**

6.1 Use the settings in Table 1 and read your yard’s line in Table 2 before you leave the shop. They only work from the takeoff point listed.

**Table 1. Settings for each yard**

[TABLE]

\* Estimates from the Harding trial, with about 2 minutes per flight added for takeoff and return. HARD is the timed flight. If the app shows any one flight over 20 minutes, split it. With four batteries in the kit, KYAV, HARD and MASS make one day, and SPRT and SMVY the other.

6.2 **The height you type is above the takeoff point, not above the yard floor.** If you have to take off from anywhere else, shoot the new spot with the rover and work it out: type 200 (150 at KYAV), minus the takeoff elevation, plus the yard floor elevation. Yard floors: HARD 678, KYAV 702, SPRT 667, SMVY 653, MASS 786. Leave terrain follow off. Figure 1 shows Smith Valley.

6.3 If the yard lead says any pile is taller than the limit in Table 1, call the survey office before you fly. The overlap gets thin on top of tall piles and will need changing.

**Table 2. What is different about each yard**

| **Yard** | **Watch for**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HARD     | The main haul road runs along the west edge, **inside the block**. Trucks on it have to stop too. Keep T1 and T4 off the road and put nothing on the west mid-side. The stacker boom (92 ft) shows in the model over H-04, so note which way it was pointing. 2 bins.                                                                                                                                                                                                                                                                                                                                         |
| KYAV     | 150 ft is the airspace limit. Never go above it, including the return-to-home height. Sand piles K-04 and K-05 usually touch: ask the yard lead which product is on each side and photograph the joint. Keep people and cars clear of the takeoff spot in the employee lot.                                                                                                                                                                                                                                                                                                                                   |
| SPRT     | Two flights: land and change the battery halfway. Surge pile **S-01 is over the reclaim tunnel: never walk on it** and keep targets away from it. It moves whenever the plant runs, so ask the yard lead to hold the plant while you fly, and write down the times. The block is 1,800 ft long: agree a spot with the yard lead where the observer can keep the aircraft in sight at the far end. 3 bins.                                                                                                                                                                                                     |
| SMVY     | You take off from a bench **35 ft above the pit floor, so type 165, not 200** (Figure 1). All targets go on the pit floor, none on the bench. Use SV-2, on the pit floor, as one of your two control points.                                                                                                                                                                                                                                                                                                                                                                                                  |
| MASS     | The silos (165 ft, NE corner) are too tall to fly over at 200 ft. Cut that corner out of the flight plan so lines and turns stay **at least 50 ft away from the silos**, measured level. The nearest pile toe is 90 ft off, so it is still covered. Visitor parking is on that side of the yard: take off well clear of the silos, where the straight line home does not pass them. Put the NE corner target in the gap between the silos and the nearest pile, with open sky for the rover. The RAP pile has big chunks at the toe: photograph the toe all the way around. Stay off the rail siding. 4 bins. |

(picture: Side view of Smith Valley. Takeoff bench at elevation 688, pit floor at 653. Typing 165 ft above takeoff gives 200 ft above the pit floor.)

**Figure 1. Smith Valley: why you type 165 (not to scale)**

**The day before**

6.4 Request LAANC for HARD and KYAV. **No authorization, no flight.** Check the forecast against 6.11 and check for temporary flight restrictions. Charge everything and load the flight plan. Tell the yard lead what time you will need loaders stopped.

**When you arrive**

6.5 Sign in with the yard lead. Get the site hazard briefing if you need it (current MSHA Part 46 training is required). Do a radio check before you walk in. Strobe on, flag up, park where you are told.

6.6 Agree pile numbers and products with the yard lead. Ask which piles touch and which were worked today. Pile numbers are the yard letter (H Harding, K Kentucky, S Southport, V Smith Valley, M Mass Ave) and two digits, such as H-01. Numbers stay with the location and are not reused during the year.

6.7 Set up the rover and check two control points (5.3).

**Targets**

6.8 Lay the targets and checkpoints as in Figure 2. Both use the same checkerboard and are measured the same way. Control targets fit the model to the ground. Checkpoints are held back to prove the model is right.

> • Put them on flat, hard ground at yard floor level, out of wheel paths, at least 15 ft from any pile toe. Never on a pile.
>
> • Stake all four corners, or the wind lifts them. Wipe off frost.
>
> • If you have to move one, keep neighbors along the outside no more than 1,030 ft apart, and each center target no more than 625 ft from the corners around it. That is the widest spacing we tested. If you can’t, add a target.
>
> • Keep checkpoints at least 100 ft from any control target. In a yard with bins, put one near the bins.
>
> • Decide which are checkpoints before you fly and don’t swap them later.

**Figure 2. Target layout**

(picture: Two target layouts. Most yards: four corner targets and one in the center, with four checkpoints between them. Southport: eight targets, with corners, two mid-sides and two interior, and five checkpoints.)

6.9 Measure every target and checkpoint **twice**. Use the 2 m pole on its bipod with the point on the center of the checkerboard, the height in the data collector set to 2.000 m, and a 180-second shot. Go around them all once, then go around again in the same order **at least 60 minutes after** the first shot on each. One shot alone can be off by more than 0.10 ft in elevation.

6.10 Write both elevations on the field sheet. If they differ by more than 0.15 ft, take a third shot and use the two that agree best. If no two are within 0.15 ft, call the survey office. You can fly between the two rounds to save time.

**Fly**

6.11 Go only if all of these are true:

> • Wind and gusts 23 mph or less. Visibility 3 miles or more. No rain, snow or freezing fog.
>
> • Cloud base at least 700 ft above the yard floor (650 ft at KYAV).
>
> • Between 10:30 AM and 2:30 PM in winter. Earlier or later, the north sides of the piles are too dark. The Survey Manager can allow longer hours as the sun gets higher. Daylight only.
>
> • No snow on the piles or yard, and no water standing at the toes.
>
> • LAANC approval in hand where Table 1 says you need it.

6.12 Set up the flight: height and overlap from Table 1, camera straight down, lines along the long side of the block, 15 mph, return-to-home height the same as the flight height. Put in a warm battery. **Wait for RTK FIX before takeoff.**

6.13 Ask the yard lead to stop loaders and trucks, with operators in their cabs, and to call the block clear by radio. Nobody on foot in the block except the survey crew.

6.14 Fly. The pilot or the observer must be able to see the aircraft at all times. Watch that RTK stays on FIX. Land by 22 minutes on any battery, with about 30% left. If a person or vehicle comes in, hold or land. When you are down, tell the yard lead the block is open.

6.15 For any crash, flyaway, injury or contact with equipment, call Safety at once: **(317) 555-0148**. Take a swollen or dropped battery out of service.

**Before you leave**

6.16 Check on the controller that the number of photos matches the plan, the photos are sharp, every target shows, and RTK was fixed the whole way. If not, fly it again now.

6.17 Finish the second round on the targets, check two control points again (5.3), then pull the targets. Write down the start and finish time at the yard, the flight times, and any pile that was worked during the survey. Sign out.

**Backup: measuring from the ground**

6.18 **If you can’t fly, call the Survey Manager right away.** First choice is to fly later in the two-day window. The backup is slow: Harding took two people a day and a quarter. If there is snow on the piles, no method gives a right answer, so wait and call.

6.19 **Robot first.** Keep people off the piles wherever you can. Shoot each pile reflectorless from the ground with the robotic total station, from two or more setups so you see all sides. Check each setup to a second control point within the limits in 5.3. Never stand below a loaded-out face.

6.20 **Walk only what the robot can’t see, and only if every one of these is true:**

> • The pile is not over a reclaim tunnel or draw point, running or not. At Southport that rules out S-01 for good.
>
> • The pile is not frozen, undercut or snow-covered.
>
> • You stay 10 ft back from the edge of any loaded-out face.
>
> • If the pile is over 10 ft tall: the yard lead has released it, loading and stacking on it are stopped, and a second person is watching from the ground with a radio and doing nothing else.

If a pile can’t be measured under these rules, don’t measure it. Call the Survey Manager.

6.21 From the robot or the rover, store shots on a 10 to 15 ft grid (GS), plus all crests (CRST) and grade breaks (BRK). Shoot the toe (TOE) every 10 to 15 ft and at every change in direction. Put at least 10 shots on top of any pile, however small. The old 25 ft grid is too loose for big piles.

6.22 For bins, shoot the face toe, the face crest and the material line along the walls. Where two piles touch, shoot the valley between them (VAL) and note which product is on each side.

6.23 Write on the field sheet that the yard was measured from the ground, and why. It goes on that yard’s report.

#### 7. Office processing

**Flown yards (allow 2 hours per yard)**

7.1 In Pix4Dmatic, set the output to InGCS Johnson-Marion ftUS, NAVD88, GEOID18 **before** adding targets. Aircraft heights are ellipsoid: if the yard comes in about 110 ft low, the geoid was missed.

7.2 Average the two rover rounds for each target. Mark every control target in at least 8 photos. Mark the checkpoints too, but set them as **CHECK**, not control.

7.3 Compare the checkpoints with 8.2 **before** running any volumes.

7.4 Classify the point cloud, then clean out conveyors, loaders and people by hand. At HARD look for the stacker boom over H-04.

7.5 Build the top surface in TBC on a 0.5 ft grid. Draw each toe on the orthophoto with the surface turned on, and build the base from that toe line (TIN).

7.6 For bins, use the stored floor re-shot in November 2024 as the base. Draw the bin line inside the block walls so the walls don’t count. Watch bins closely: a model that is 0.2 ft high adds 0.2 ft over the whole floor.

7.7 Split touching piles along the valley line, using the yard lead’s notes for which is which.

**Yards measured from the ground**

7.8 Import to TBC. Build the base from the TOE shots, or use the stored floor for bins. Build the top surface with CRST, BRK and VAL as breaklines.

**All yards**

7.9 Compute volume between surfaces in cubic yards. Multiply by the current QC density to get tons.

7.10 Compare each pile with last month. Where the change is more than 15% and the yard lead cannot explain it from production and tickets, re-measure.

#### 8. Checks and acceptance

8.1 Control checks at start and finish within 5.3.

8.2 **Every flown yard, every month:** at least 3 checkpoints that were not used to fit the model. The miss is model elevation minus surveyed elevation. To pass:

> • RMSE of the misses is 0.10 ft or better. (Square each miss, average them, take the square root.)
>
> • No single miss is over 0.20 ft, high or low.

8.3 If a yard fails, check the target marks, pole height, coordinates and geoid, then reprocess. Do not drop a checkpoint because it misses, and do not turn one into control. Leave one out only if it was moved, damaged or hidden, and say so on the report. If it still fails, fly again or use the backup. No tons go out for that yard until it passes.

8.4 Second person reviews contours of every pile for spikes and missed toes before tons are released.

8.5 **Why 200 ft and five targets.** We tested two heights and several target counts at Harding Street on January 14, 2026. Ten checkpoints were held out of every run. Volumes were compared with a careful ground survey of the same eight piles. The rule was the highest flight and fewest targets that met every limit. Table 3 has the results.

**Table 3. Harding trial results (bold numbers are over the limit)**

| **Run**   | **Height (ft)** | **Control targets** | **Check RMSE (ft)** | **Largest miss (ft)** | **Worst pile, 1,000 tons or more** | **Pile under 1,000 tons** | **Yard total** | **Result**            |
|-----------|-----------------|---------------------|---------------------|-----------------------|------------------------------------|---------------------------|----------------|-----------------------|
| **Limit** |                 |                     | 0.10                | 0.20                  | 3%                                 | 5%                        | 1.5%           |                       |
| 1         | 200             | 0                   | **0.27**            | **0.31**              | **+4.1%**                          | +3.1%                     | +0.3%          | Fails                 |
| 2         | 200             | 4                   | **0.13**            | 0.18                  | +2.7%                              | +2.8%                     | +0.3%          | Fails                 |
| 3         | 200             | 5                   | 0.06                | 0.12                  | +0.8%                              | +2.6%                     | +0.1%          | **Passes: chosen**    |
| 4         | 200             | 8                   | 0.06                | 0.11                  | +0.8%                              | +2.3%                     | +0.1%          | Passes, extra targets |
| 5         | 300             | 5                   | **0.13**            | **0.23**              | −2.8%                              | **−7.2%**                 | **−1.9%**      | Fails                 |
| 6         | 300             | 8                   | **0.12**            | **0.201**             | −2.6%                              | **−6.7%**                 | **−1.8%**      | Fails                 |

Checkpoint limits are from the Survey Manager. Volume limits are from the Controller, January 22, 2026. Percentages are drone minus ground survey; the yard total is in tons. Runs 1 to 4 use one set of photos, and runs 5 and 6 another. Seven piles are over 1,000 tons and one (H-06 rip rap) is under.

8.6 **What the trial does not cover.** No height between 200 and 300 ft was tested. Trial target elevations came from a level; monthly ones come from two rover rounds. Putting the trial’s own rover averages into run 3 gives an estimated RMSE of 0.065 ft and a largest miss of 0.12 ft, still inside the limits. KYAV is flown lower because of the airspace, and the other yards have not been tested against a ground survey. The monthly checkpoints are the proof for each yard.

8.7 **How the other yards were set.** Target spacing is no wider than in run 3. Side overlap is 75% where 70% would leave less than 60% on top of the tallest winter pile. Flight height clears the tallest structure by more than 50 ft everywhere except the MASS silos, where we stay 50 ft away instead. Four checkpoints are laid (five at Southport) so that losing one still leaves the 3 required.

#### 9. Records

9.1 Job folder: P:\Survey\SP07\YYYY-MM\CODE, where CODE is the yard code (HARD, KYAV, SPRT, SMVY, MASS). Photos, rover files, LAANC approval and scanned field sheet in \raw, Pix4D project in \pix4d, TBC project in \tbc, report in \out.

9.2 Report to Accounting, same layout as before: yard, pile number, product, cubic yards, density, tons, date and time measured. Add each checkpoint with its miss, and the RMSE. If a yard was measured from the ground, say so on that yard’s report.

9.3 Keep field sheets, photos and raw data seven years.

#### 10. Revision history

| **Rev.** | **Date**  | **Change**                                                                                                                                                                                                          | **By**                        |
|----------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| 0        | 8/15/2011 | First issue, total station method                                                                                                                                                                                   | S. Wright                     |
| 1        | 3/10/2014 | Changed to GNSS rover                                                                                                                                                                                               | S. Wright                     |
| 2        | 4/3/2017  | GEOID12B, stored floor surfaces for bins, MASS terminal added                                                                                                                                                       | O. Bryant / S. Wright         |
| 3        | 2/23/2026 | Drone flight is the normal method, from the Harding trial. Yard settings and monthly checkpoints added. Ground survey is the backup, rewritten to SSR-14. Datum now InGCS Johnson-Marion, GEOID18. New field sheet. | Ryan \_\_\_\_\_\_\_\_\_\_\_\_ |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

S. Wright, PS, Survey Manager

**Attachment A. Stockpile field sheet** One sheet per yard. Paragraph numbers are in SP-07.

| **Yard:**  | **Date:**       | **Yard lead / radio ch.:** | **Method:** ☐ Flown ☐ Robot ☐ Walked |
|------------|-----------------|----------------------------|--------------------------------------|
| Pilot:     | Observer:       | Arrive: Leave:             | If not flown, why:                   |
| Rover S/N: | Pole: 2.000 m ☐ | Temp: Wind / gust:         | LAANC no. (HARD, KYAV):              |

**Control checks** (two at start, two at finish; limit 0.10 ft H and 0.10 ft V)

| **Point** | **Time** | **dH (ft)** | **dV (ft)** | **OK?** | **Point** | **Time** | **dH (ft)** | **dV (ft)** | **OK?** |
|-----------|----------|-------------|-------------|---------|-----------|----------|-------------|-------------|---------|
| **S:**    |          |             |             |         | **F:**    |          |             |             |         |
| **S:**    |          |             |             |         | **F:**    |          |             |             |         |

**Go / no-go** (6.11 to 6.13). All must be checked before takeoff.

[TABLE]

**Flight. Type in the app: HARD 199 \| KYAV 150 \| SPRT 199 \| SMVY 165 \| MASS 200**

| **Flight** | **Height typed** | **Overlap F / S** | **Takeoff** | **Land** | **Battery % left** | **RTK FIX all the way?** | **Photos taken / planned** |
|------------|------------------|-------------------|-------------|----------|--------------------|--------------------------|----------------------------|
| 1          |                  |                   |             |          |                    |                          |                            |
| 2          |                  |                   |             |          |                    |                          |                            |
| Re-fly     |                  |                   |             |          |                    |                          |                            |

**Targets** (two rounds, 60+ minutes apart) and **Piles**

| **Point** | **Rd 1 time** | **Rd 1 elev** | **Rd 2 time** | **Rd 2 elev** | **Diff** |     | **Pile** | **Product** | **Worked today?** | **Base: toe / floor** | **Notes** |
|-----------|---------------|---------------|---------------|---------------|----------|-----|----------|-------------|-------------------|-----------------------|-----------|
| **T1**    |               |               |               |               |          |     |          |             |                   |                       |           |
| **T2**    |               |               |               |               |          |     |          |             |                   |                       |           |
| **T3**    |               |               |               |               |          |     |          |             |                   |                       |           |
| **T4**    |               |               |               |               |          |     |          |             |                   |                       |           |
| **T5**    |               |               |               |               |          |     |          |             |                   |                       |           |
| **T6**\*  |               |               |               |               |          |     |          |             |                   |                       |           |
| **T7**\*  |               |               |               |               |          |     |          |             |                   |                       |           |
| **T8**\*  |               |               |               |               |          |     |          |             |                   |                       |           |
| **201**   |               |               |               |               |          |     |          |             |                   |                       |           |
| **202**   |               |               |               |               |          |     |          |             |                   |                       |           |
| **203**   |               |               |               |               |          |     |          |             |                   |                       |           |
| **204**   |               |               |               |               |          |     |          |             |                   |                       |           |
| **205**\* |               |               |               |               |          |     |          |             |                   |                       |           |
|           |               |               |               |               |          |     |          |             |                   |                       |           |

\* Southport only. Diff over 0.15 ft: take a third shot and write it in the notes below.

**If anyone walks on a pile** (6.20). Never S-01. Never frozen, undercut or snow-covered.

| Pile(s): | ☐ Released by yard lead | ☐ Loading and stacking stopped | ☐ Second person watching, with radio |
|----------|-------------------------|--------------------------------|--------------------------------------|

**Before you leave**

| ☐ Photos checked ☐ Second round done ☐ Control checked ☐ Targets pulled ☐ Yard lead told block is open ☐ Signed out |
|---------------------------------------------------------------------------------------------------------------------|

Notes (third shots, moved targets, stacker direction, plant running):

Party chief signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
