# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harding\_target\_layout.pdf

[Open the file](inputs/Harding_target_layout.pdf) · PDF, 53 KB

```
HAUL ROAD
H-01
No. 8 stone
h 48 ft
H-02
No. 53 stone
h 42 ft
H-03
No. 11 stone
h 34 ft
H-04
No. 23 sand
h 40 ft
H-05
No. 73 stone
h 29 ft
H-06
Rip rap, Class 1
h 13 ft
H-07
Pea gravel (bin)
h 12 ft
H-08
Mason sand (bin)
h 11 ft
SCALE HOUSE
LAUNCH PAD
WASH PLANT
RADIAL STACKER
92 ft
SETTLING POND
T1
T2
T3
T4
T5
T6
T7
T8
201
202
203
204
205
206
207
208
209
210
HS-1
HS-2
HS-3
FLIGHT BLOCK 1,150' x 820'
N
0
100
200
300
ft
PLEASANT RUN AGGREGATES, INC.
Survey Department, Indianapolis, IN
HARDING STREET YARD
Drone trial target layout, January 14, 2026
T1-T8 control target
201-210 checkpoint
HS-1 to HS-3 yard control
InGCS Johnson-Marion, ftUS
Drawn: L. Riley   1/19/2026
Sheet 1 of 1   Dwg HARD-UAS-01
```

## Harding\_trial\_Jan2026.xlsx

[Open the file](inputs/Harding_trial_Jan2026.xlsx) · Excel workbook, 15 KB

**Sheet: Setup**

| Harding Street drone trial - setup |   |
|---|---|
| Item | Detail |
| Yard | Harding Street, flight block 1,150 x 820 ft (21.6 ac) |
| Dates | Reference topo Tue 1/13/26 and Wed 1/14/26 AM; flights Wed 1/14/26. No load-out or stacking either day (P. Snyder). |
| Crew | L. Riley (remote pilot), O. Bryant (visual observer, rover, level) |
| Coordinates | InGCS Johnson-Marion, NAD83(2011), US survey feet; NAVD88 (GEOID18) |
| Aircraft | DJI Mavic 3 Enterprise with RTK module, network corrections (INCORS). 4 batteries. |
| Camera | Wide camera, mechanical shutter; 5280 x 3956 px, 3.3 micron pixel, 12.29 mm focal length |
| Flight | Nadir, parallel lines along the long side of the block; 80% front / 70% side overlap set at yard floor; 15 mph |
| Flight A | 200 ft above yard floor; 11 lines, 311 photos, 12 min takeoff to landing |
| Flight B | 300 ft above yard floor; 8 lines, 154 photos, 9 min takeoff to landing |
| Targets | 18 set: T1-T8 used as control in some runs, 201-210 held out as checkpoints in every run. 24 in. checkerboard vinyl, staked at corners. |
| Target positions | N and E from the mean of two rover occupations, 180 s each, about 70 min apart. Elevation from digital level loop out of HS-2, closed 0.011 ft. |
| Rover | Trimble R12i / TSC7, INCORS network RTK. 2 m fixed-height pole with bipod. |
| Processing | Pix4Dmatic for the model, Trimble Business Center for surfaces and volumes (0.5 ft grid). |
| Reference volumes | Rover and robotic total station topo, 10 ft shot spacing plus all crests and toes, TBC surface |

**Sheet: Runs**

| Processing runs. Runs 1-4 use the same photos (Flight A), runs 5-6 the same photos (Flight B) |   |   |   |   |   |
|---|---|---|---|---|---|
| Run | Flight | Height above yard floor (ft) | Software GSD (in/px) | Control targets used | Which |
| 1 | A | 200 | 0.65 | 0 | none (RTK on aircraft only) |
| 2 | A | 200 | 0.65 | 4 | T1-T4 |
| 3 | A | 200 | 0.65 | 5 | T1-T5 |
| 4 | A | 200 | 0.65 | 8 | T1-T8 |
| 5 | B | 300 | 0.97 | 5 | T1-T5 |
| 6 | B | 300 | 0.97 | 8 | T1-T8 |

**Sheet: Targets**

| Surveyed target coordinates (InGCS Johnson-Marion ftUS / NAVD88) |   |   |   |   |   |
|---|---|---|---|---|---|
| Point | Use | Northing | Easting | Elev (level) | Location |
| T1 | Control | 266332 | 776302 | 676.949 | NW corner, by fence |
| T2 | Control | 266462 | 777327 | 680.323 | NE corner |
| T3 | Control | 265766 | 777418 | 681.885 | SE corner, by settling pond berm |
| T4 | Control | 265638 | 776393 | 678.659 | SW corner, behind scale house |
| T5 | Control | 266051 | 776858 | 679.04 | Centre, between bins and No. 73 pile |
| T6 | Control | 266396 | 776810 | 678.652 | North mid-side |
| T7 | Control | 265703 | 776901 | 679.955 | South mid-side |
| T8 | Control | 266116 | 777370 | 681.374 | East mid-side (west side is haul road, no target) |
| 201 | Checkpoint | 266257 | 776370 | 677.288 |   |
| 202 | Checkpoint | 266305 | 776668 | 677.974 |   |
| 203 | Checkpoint | 266268 | 776903 | 679.152 |   |
| 204 | Checkpoint | 266388 | 777204 | 680.312 |   |
| 205 | Checkpoint | 266260 | 777303 | 680.872 |   |
| 206 | Checkpoint | 266093 | 777040 | 679.874 |   |
| 207 | Checkpoint | 265991 | 776717 | 678.745 |   |
| 208 | Checkpoint | 265801 | 776423 | 678.639 |   |
| 209 | Checkpoint | 265709 | 776667 | 679.534 |   |
| 210 | Checkpoint | 265784 | 777286 | 681.183 |   |

**Sheet: Checkpoints**

| Checkpoint coordinates read from each model |   |   |   |   |
|---|---|---|---|---|
| Run | Point | Model N | Model E | Model elev |
| 1 | 201 | 266257 | 776370 | 677.517 |
| 1 | 202 | 266305 | 776668 | 678.221 |
| 1 | 203 | 266268 | 776903 | 679.44 |
| 1 | 204 | 266388 | 777204 | 680.602 |
| 1 | 205 | 266260 | 777303 | 681.179 |
| 1 | 206 | 266093 | 777040 | 680.159 |
| 1 | 207 | 265991 | 776717 | 679.004 |
| 1 | 208 | 265801 | 776423 | 678.876 |
| 1 | 209 | 265709 | 776667 | 679.835 |
| 1 | 210 | 265784 | 777286 | 681.449 |
| 2 | 201 | 266258 | 776370 | 677.35 |
| 2 | 202 | 266305 | 776668 | 678.14 |
| 2 | 203 | 266268 | 776903 | 679.302 |
| 2 | 204 | 266388 | 777204 | 680.414 |
| 2 | 205 | 266260 | 777303 | 680.962 |
| 2 | 206 | 266093 | 777040 | 680.047 |
| 2 | 207 | 265991 | 776717 | 678.924 |
| 2 | 208 | 265801 | 776423 | 678.711 |
| 2 | 209 | 265709 | 776667 | 679.655 |
| 2 | 210 | 265784 | 777286 | 681.267 |
| 3 | 201 | 266257 | 776370 | 677.31 |
| 3 | 202 | 266305 | 776668 | 678.074 |
| 3 | 203 | 266268 | 776903 | 679.086 |
| 3 | 204 | 266388 | 777204 | 680.288 |
| 3 | 205 | 266260 | 777303 | 680.899 |
| 3 | 206 | 266093 | 777040 | 679.926 |
| 3 | 207 | 265991 | 776717 | 678.774 |
| 3 | 208 | 265801 | 776423 | 678.674 |
| 3 | 209 | 265709 | 776667 | 679.5 |
| 3 | 210 | 265784 | 777286 | 681.06 |
| 4 | 201 | 266257 | 776370 | 677.36 |
| 4 | 202 | 266305 | 776668 | 677.978 |
| 4 | 203 | 266268 | 776903 | 679.104 |
| 4 | 204 | 266388 | 777204 | 680.301 |
| 4 | 205 | 266260 | 777303 | 680.766 |
| 4 | 206 | 266093 | 777040 | 679.902 |
| 4 | 207 | 265991 | 776717 | 678.751 |
| 4 | 208 | 265801 | 776423 | 678.714 |
| 4 | 209 | 265709 | 776667 | 679.573 |
| 4 | 210 | 265784 | 777286 | 681.107 |
| 5 | 201 | 266258 | 776370 | 677.241 |
| 5 | 202 | 266305 | 776668 | 678.206 |
| 5 | 203 | 266268 | 776903 | 679.228 |
| 5 | 204 | 266388 | 777204 | 680.211 |
| 5 | 205 | 266260 | 777303 | 680.692 |
| 5 | 206 | 266093 | 777040 | 679.678 |
| 5 | 207 | 265991 | 776717 | 678.828 |
| 5 | 208 | 265801 | 776423 | 678.667 |
| 5 | 209 | 265709 | 776667 | 679.609 |
| 5 | 210 | 265784 | 777286 | 681.284 |
| 6 | 201 | 266257 | 776370 | 677.416 |
| 6 | 202 | 266305 | 776668 | 677.938 |
| 6 | 203 | 266268 | 776903 | 679.155 |
| 6 | 204 | 266388 | 777204 | 680.347 |
| 6 | 205 | 266260 | 777303 | 680.756 |
| 6 | 206 | 266093 | 777040 | 680.002 |
| 6 | 207 | 265991 | 776717 | 678.606 |
| 6 | 208 | 265801 | 776423 | 678.728 |

… (3 more rows in the original file)

**Sheet: Rover vs level**

| Rover elevation at each target, two 180 s occupations, against the level |   |   |   |
|---|---|---|---|
| Point | Rover occ. 1 elev | Rover occ. 2 elev | Level elev |
| T1 | 676.914 | 676.928 | 676.949 |
| T2 | 680.32 | 680.254 | 680.323 |
| T3 | 681.889 | 681.897 | 681.885 |
| T4 | 678.63 | 678.649 | 678.659 |
| T5 | 679.116 | 678.992 | 679.04 |
| T6 | 678.708 | 678.625 | 678.652 |
| T7 | 679.834 | 679.945 | 679.955 |
| T8 | 681.287 | 681.336 | 681.374 |
| 201 | 677.284 | 677.288 | 677.288 |
| 202 | 677.956 | 677.982 | 677.974 |
| 203 | 679.163 | 679.154 | 679.152 |
| 204 | 680.329 | 680.294 | 680.312 |
| 205 | 680.969 | 680.892 | 680.872 |
| 206 | 679.816 | 679.915 | 679.874 |
| 207 | 678.72 | 678.755 | 678.745 |
| 208 | 678.748 | 678.607 | 678.639 |
| 209 | 679.567 | 679.57 | 679.534 |
| 210 | 681.213 | 681.155 | 681.183 |
| Occ. 1 between 10:06 and 11:08, occ. 2 between 11:15 and 12:12, same order. |   |   |   |

**Sheet: Volumes**

| Pile volumes by run (cubic yards) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pile | Product | Base used | Footprint (sq ft) | Height (ft) | Density 1/26 (ton/cy) | Reference | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Run 6 |
| H-01 | No. 8 stone | TIN from toe | 27100 | 48 | 1.35 | 17940 | 18012 | 18030 | 18012 | 17994 | 17635 | 17653 |
| H-02 | No. 53 stone | TIN from toe | 20420 | 42 | 1.5 | 12070 | 12010 | 12034 | 11998 | 12010 | 11841 | 11841 |
| H-03 | No. 11 stone | TIN from toe | 12960 | 34 | 1.35 | 6040 | 6082 | 6076 | 6088 | 6088 | 5907 | 5913 |
| H-04 | No. 23 sand | TIN from toe | 18380 | 40 | 1.4 | 10070 | 10100 | 10110 | 10090 | 10100 | 9909 | 9919 |
| H-05 | No. 73 stone | TIN from toe | 8950 | 29 | 1.48 | 3460 | 3429 | 3432 | 3436 | 3439 | 3363 | 3370 |
| H-06 | Rip rap, Class 1 | TIN from toe | 2120 | 13 | 1.3 | 388 | 400 | 399 | 398 | 397 | 360 | 362 |
| H-07 | Pea gravel (bin) | Stored floor HARD\_FLOOR\_2024 | 5200 | 12 | 1.38 | 1580 | 1639 | 1618 | 1590 | 1589 | 1549 | 1551 |
| H-08 | Mason sand (bin) | Stored floor HARD\_FLOOR\_2024 | 4320 | 11 | 1.35 | 1120 | 1166 | 1150 | 1128 | 1127 | 1097 | 1099 |

**Sheet: Time log**

| Time log |   |   |   |
|---|---|---|---|
| Date | Start | End | What |
| 1/13 | 07:45 | 16:30 | Reference topo, both (O. Bryant, L. Riley). Piles 1-5 walked. |
| 1/14 | 07:30 | 09:30 | Reference topo finished: pile 6, bins 7 and 8 |
| 1/14 | 09:40 | 09:55 | Signed in again with yard office, tailgate talk, PPE, radio check ch. 4 |
| 1/14 | 09:55 | 10:05 | Rover up, checked HS-1 (0.03 H, 0.04 V) and HS-2 (0.02 H, 0.03 V) |
| 1/14 | 10:05 | 11:10 | 18 targets laid and occupied, first round |
| 1/14 | 11:15 | 12:15 | Second round of occupations |
| 1/14 | 12:15 | 12:30 | Aircraft out, batteries warmed in truck, LAANC confirmed, Paul cleared loaders |
| 1/14 | 12:34 | 12:46 | Flight A |
| 1/14 | 12:55 | 13:04 | Flight B |
| 1/14 | 13:05 | 13:15 | Loaders released, rover check on HS-1 (0.02 H, 0.05 V) |
| 1/14 | 13:15 | 14:40 | Level loop through all targets from HS-2, closed 0.011 ft |
| 1/14 | 14:40 | 15:10 | Targets pulled, packed, signed out |
| 1/15 | 08:00 | 12:10 | Office: image import, processing runs 1-6, volumes |

## Henry\_Ward\_inventory\_accuracy.eml

[Open the file](inputs/Henry_Ward_inventory_accuracy.eml) · email, 2 KB

```
From: Henry Ward <hward@pleasantrunagg.com>
To: Sharon Wright <swright@pleasantrunagg.com>
Cc: Paul Snyder <psnyder@pleasantrunagg.com>
Date: Thu, 22 Jan 2026 14:37:09 -0500
Subject: RE: Drone inventory - what Accounting needs from it

Sharon,

Talked it over with the auditors this morning. They have no problem with the drone. What they want is a written method, the test behind it, and proof each month that it worked. Specifically:

1. Accuracy against a careful ground survey of the same piles:
   - piles of 1,000 tons or more: within 3%
   - piles under 1,000 tons: within 5%
   - yard total: within 1.5%
2. At least 3 surveyed check points per yard every month that were NOT used to fit the model, with the misses shown on the report.
3. Date and time each yard was measured. We use scale tickets and production to roll from that time to midnight on the last day, so last two working days is still fine.
4. Tons by 10:00 AM on the first working day of the month. For February that is Monday, March 2.
5. Densities still come from QC, not from Survey. Report layout stays as it is except for the check points.

If a yard can't be flown and you go back to walking it, just say so on that yard's report.

Thanks,
Henry

Henry Ward, Controller
Pleasant Run Aggregates, Inc.
(317) 555-0122


> On Jan 21, 2026, at 4:05 PM, Sharon Wright wrote:
>
> Henry, Layla ran the drone test at Harding last week. Before I change
> the procedure, how close does it have to be for your people, and do the
> auditors need anything we don't give you now?
>
> Sharon
```

## Layla\_field\_notes\_Harding.txt

[Open the file](inputs/Layla_field_notes_Harding.txt) · text, 4 KB

```
HARDING TRIAL - my notes + Oscar's comments
L. Riley, typed up 1/19/26

WEATHER 1/14: 28 F at start, 34 by noon. Wind NW 9 gust 14. High thin cloud. Ground dry and bare, snow from the 6th all gone.

TARGETS
- 24" vinyl checkerboards, stake all 4 corners. One at 206 flapped until we put the 4th stake in.
- Set them on flat hard ground at yard floor level, 15 ft or more off any pile toe, out of wheel paths. None on piles.
- Corner targets went about 60 ft in from the block corners. Any closer to the edge and they only show in a few photos.
- West mid-side was the haul road so we skipped it.
- Frost on the checkerboards till about 9:30, wiped them off.
- Took about 3.5 min each to lay and shoot, incl. driving between.
- I'd like to swap to permanent painted targets someday but loaders tear up everything. Not for this rev.

ROVER ON TARGETS (Oscar)
- Same pole every time, 2 m fixed, bipod, point on the centre of the checkerboard. Set height in TSC7 to 2.000 m and leave it.
- One 180 s shot is not good enough on elevation by itself, we saw a 0.12 in there. Do two rounds and mean them. We had about 70 min between rounds so the satellites moved.
- If the two rounds differ by more than 0.15 V, shoot a third.
- Use the Oct 2024 control. The old state plane list is still in some of the data collectors, delete it.

FLYING
- Height you type in the app is above the TAKEOFF point, not above the yard floor. Same thing at Harding, not the same at Smith Valley.
- Overlap is set at yard floor. It gets thinner on top of the piles since they're closer to the camera. Want at least 70 front / 60 side left at the top of the tallest pile. At Harding w/ 80/70 we had about 74/61 on top of pile 1 from 200 ft. App takes side overlap in steps of 5. Front at 80 everywhere is fine, M3E keeps up at 15 mph.
- Batteries: in the cold plan on 22 min of flying each, then land (30% left). Kept them in the cab with the heat on. Always carry one more than you need.
- Allow about 2 min per flight for takeoff, climb and coming home on top of line time.
- Wait for RTK FIX before takeoff and watch that it holds. Photos without a fix have junk positions.
- Sun: between about 10:30 and 2:30 this time of year. Earlier and the north sides of the piles are black.
- LAANC came back in seconds for 200 ft at Harding. I asked the day before. Kentucky Ave grid is 150 and they don't go above that without weeks of paperwork, so plan on 150.
- No snow on the piles. An inch over the whole yard is a few hundred yards of material we don't have. Same goes for standing water at the toes, model gets lumpy there.

OFFICE
- Aircraft heights are ellipsoid. First import I forgot the geoid and the whole yard came in about 110 ft low. Set output to InGCS Johnson-Marion ftUS, NAVD88, GEOID18 before adding targets.
- Mark each target in at least 8 photos. Checkpoints get marked too but set as CHECK, not control.
- Classify the cloud, then clean conveyors, loaders, people by hand. Radial stacker boom left a fin on pile 4 until I cut it.
- Toe: draw on the orthophoto with the surface on. Base is a TIN from the toe, same model, so a small overall height error drops out.
- Bins are different. They go against the stored floor, so if the model is high by 0.2 the whole floor area is high by 0.2. That's what you see on 7 and 8 in run 1.
- Draw the bin line inside the block walls so the walls don't count.
- Touching piles: split on the valley line, ask the yard lead which is which.
- 4 hrs in the office for six runs. One run with five targets was about 1 hr start to finish plus volumes, call it 2 per yard.

OSCAR
- Walking Harding took the two of us a day and a quarter. Keep the walk in the book for days we can't fly, but that 25 ft grid in Rev 2 is too loose for the big piles. 10 to 15 ft is what we used for the trial, plus crests and toes.
- Anything you can't or shouldn't walk, shoot it reflectorless from the ground with the robot, two setups or more so you see all sides.
- Crew of two is right. One flies, one watches.
```

## SP-07\_Rev2\_Stockpile\_Inventory\_2017.docx

[Open the file](inputs/SP-07_Rev2_Stockpile_Inventory_2017.docx) · Word document, 40 KB

#### 1. Purpose

To measure finished product stockpiles at each yard at month end so that Accounting can book inventory tons.

#### 2. Scope

2.1 Covers all finished product piles and bins at all yards. Does not cover raw shot rock, overburden or pit volumes (see SP-09).

2.2 Work is done on the last two working days of the month.

#### 3. Responsibilities

| **Who**           | **Does what**                                                            |
|-------------------|--------------------------------------------------------------------------|
| Survey Manager    | Approves the procedure and the monthly report                            |
| Party chief       | Runs the field work, checks control, signs the field sheet               |
| Instrument person | Walks piles, keeps pile sketch                                           |
| Yard lead         | Stops load-out on the pile being measured; confirms product names        |
| QC lab            | Issues loose density for each product. Survey does not change densities. |

#### 4. Equipment

GNSS rover and data collector, 2 m pole, 100 ft tape, yard radio, hard hat, vest, steel-toe boots, safety glasses, wood lath and paint, copy of the last month's pile sketch.

#### 5. Datum and control

5.1 Horizontal: NAD83(2011), Indiana State Plane East, US survey feet. Vertical: NAVD88, GEOID12B.

5.2 Corrections: INCORS network RTK. Fixed solution only. Do not store shots with PDOP over 4.

5.3 Before starting and before leaving, check into two yard control points. Agreement must be 0.10 ft horizontal and 0.10 ft vertical. If not, re-initialize and try again. If it still does not check, call the Survey Manager and do not measure.

#### 6. Field procedure

6.1 Sign in at the yard office. Get the radio channel and tell the yard lead which piles you will start with.

6.2 Agree pile numbers and products with the yard lead. Pile numbers are the yard letter (H Harding, K Kentucky, S Southport, V Smith Valley, M Mass Ave) and two digits, such as H-01. Numbers stay with the location and are not reused during the year.

6.3 Walk the toe of each pile and store a shot every 15 to 25 ft and at every change in direction (code TOE).

6.4 Walk the pile. Store crest lines (CRST), grade breaks (BRK) and ground shots (GS) on a grid of 25 ft or less. Put at least 10 shots on top of any pile, however small.

6.5 For bins, shoot the face toe, the face crest and the material line along the walls. Use the stored floor surface for the base.

6.6 Where two piles touch, shoot the valley between them (VAL) and note which product is on each side.

6.7 Note on the field sheet the start and finish time at each yard, and any pile that was worked during the survey.

#### 7. Office processing

7.1 Import to TBC. Build the base surface from the TOE shots, or use the stored floor for bins. Build the top surface with CRST, BRK and VAL as breaklines.

7.2 Compute volume between surfaces in cubic yards. Multiply by the current QC density to get tons.

7.3 Compare each pile with last month. Where the change is more than 15% and the yard lead cannot explain it from production and tickets, re-measure.

#### 8. Checks and acceptance

8.1 Control checks at start and finish within 5.3.

8.2 Second person reviews contours of every pile for spikes and missed toes before tons are released.

#### 9. Records

9.1 Job folder: P:\Survey\SP07\YYYY-MM\CODE, where CODE is the yard code (HARD, KYAV, SPRT, SMVY, MASS). Raw data in \raw, TBC project in \tbc, report in \out.

9.2 Report to Accounting: yard, pile number, product, cubic yards, density, tons, date and time measured.

9.3 Keep field sheets and raw data seven years.

#### 10. Revision history

| **Rev.** | **Date**  | **Change**                                                    | **By**                |
|----------|-----------|---------------------------------------------------------------|-----------------------|
| 0        | 8/15/2011 | First issue, total station method                             | S. Wright             |
| 1        | 3/10/2014 | Changed to GNSS rover                                         | S. Wright             |
| 2        | 4/3/2017  | GEOID12B, stored floor surfaces for bins, MASS terminal added | O. Bryant / S. Wright |

**Attachment A. Stockpile field sheet**

| **Yard:**   | **Date:**    | **Crew:**  |
|-------------|--------------|------------|
| Start time: | Finish time: | Weather:   |
| Rover S/N:  | Pole height: | Yard lead: |

**Control checks**

| **Point** | **Time** | **dH (ft)** | **dV (ft)** | **OK?** |
|-----------|----------|-------------|-------------|---------|
|           |          |             |             |         |
|           |          |             |             |         |
|           |          |             |             |         |
|           |          |             |             |         |

**Piles**

| **Pile** | **Product** | **Worked today? (Y/N)** | **Base (toe / floor)** | **Notes** |
|----------|-------------|-------------------------|------------------------|-----------|
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |
|          |             |                         |                        |           |

Party chief signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## SSR-14\_Drones\_and\_Survey\_Crews.pdf

[Open the file](inputs/SSR-14_Drones_and_Survey_Crews.pdf) · PDF, 4 KB

```
SSR-14  11/17/2025
Page 1
PLEASANT RUN
AGGREGATES, INC.
Safety Department
SITE SAFETY RULE SSR-14
Drones and survey crews in active yards
Issued 11/17/2025
N. Pena, Safety
Manager
1. Everyone
1.1   Applies to all yards, employees and contractors. Current MSHA Part 46 training and site hazard
briefing are required before going past the scale house.
1.2   Hard hat, safety glasses, steel-toe boots and Class 2 vest. Class 3 vest before sunrise, after sunset
and in fog or snow.
1.3   Sign in and out with the yard lead and carry a radio on the yard channel. Do a radio check before
walking into the yard.
1.4   Survey truck: strobe on, flag up, parked where the yard lead says.
2. Drone flights
2.1   Remote pilot in command must hold a current FAA Part 107 certificate. The company also requires a
visual observer on every flight, with no other job while the aircraft is up.
2.2   Aircraft stays in sight of the pilot or observer at all times.
2.3   Maximum height is the lowest of: 400 ft above ground, the LAANC authorized height in controlled
airspace, or the height in the approved survey procedure. No LAANC authorization, no flight.
2.4   Stay at least 50 ft above the tallest structure in the flight block. Where that is not practical, keep at
least 50 ft away from the structure horizontally.
2.5   Before takeoff the yard lead stops loaders and trucks in the block, with operators in their cabs, and
calls the block clear by radio. No flight over people on foot other than the survey crew. If someone
walks in, hold or land.
2.6   No flight when wind or gusts are over 23 mph, visibility is under 3 statute miles, cloud base is less
than 500 ft above the planned flight height, or there is rain, snow or freezing fog. Daylight only.
2.7   Batteries travel in the fire-rated bag. A swollen or dropped battery is taken out of service.
2.8   Any crash, flyaway, injury or contact with equipment is called in to Safety at once, (317) 555-0148.
Safety decides on FAA and MSHA reports.
3. People on stockpiles
3.1   Use a method that keeps people off the pile whenever there is one.
3.2   Nobody walks on a pile taller than 10 ft unless the yard lead has released it, loading and stacking on
that pile are stopped, and a second person is watching from the ground with a radio.
3.3   Stay 10 ft back from the edge of any loaded-out face and never stand below one.
3.4   Never walk on a pile over a reclaim tunnel or draw point, running or not. Material can bridge
over a void.
3.5   No one on piles that are frozen, undercut or snow-covered.
4. Stopping work
4.1   Anyone can stop the job by radio. Work starts again when the yard lead and the crew agree.
```

## Yard\_list\_and\_control.xlsx

[Open the file](inputs/Yard_list_and_control.xlsx) · Excel workbook, 9 KB

**Sheet: Yards**

| Pleasant Run Aggregates - stockpile yards, updated 2/6/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Yard | Code | County | Yard lead | Radio ch. | Block length (ft) | Block width (ft) | Block area (ac) | Piles (Jan count) | Tallest pile at winter peak (ft) | Tallest structure in block (ft above yard floor) | Structure | Launch point | Launch elev (ft) | Yard floor elev (ft) |
| 1 | Harding Street | HARD | Marion | Paul Snyder | 4 | 1150 | 820 | 21.6 | 8 | 48 | 92 | Radial stacker at wash plant, boom up | Gravel pad N of scale house | 679 | 678 |
| 2 | Kentucky Avenue | KYAV | Marion | Cynthia Scott | 2 | 1050 | 900 | 21.7 | 11 | 40 | 78 | Transfer tower, belt 3 | Employee lot, NE corner | 702 | 702 |
| 3 | Southport Road | SPRT | Marion | Jennifer Castro | 6 | 1800 | 1000 | 41.3 | 14 | 62 | 110 | Primary crusher lattice and headlight mast | Contractor pad at S gate | 668 | 667 |
| 4 | Smith Valley | SMVY | Johnson | Jennifer Castro | 5 | 1200 | 700 | 19.3 | 7 | 55 | 80 | Screen house | Bench at scale house, above the pit | 688 | 653 |
| 5 | Massachusetts Avenue terminal | MASS | Marion | Paul Snyder | 4 | 700 | 450 | 7.2 | 5 | 30 | 165 | Asphalt silo bank, NE corner of block, 90 ft from nearest pile toe. Next tallest is the 46 ft drag conveyor. | Visitor parking | 786 | 786 |
| Airspace and grid ceilings checked by L. Riley 2/5/2026. Pile heights from January inventory. Flight blocks cover all piles plus 60 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Control**

| Yard control, observed Oct 2024 (static GNSS to INCORS, levelled within each yard) |   |   |   |   |   |
|---|---|---|---|---|---|
| Yard | Point | Northing | Easting | Elev | Description |
| HARD | HS-1 | 265683 | 776539 | 678.369 | Brass cap in concrete, by flagpole at scale house |
| HARD | HS-2 | 266563 | 777409 | 679.327 | 5/8 in. rebar with red cap PRA CONTROL, NE fence corner |
| HARD | HS-3 | 265564 | 777288 | 676.587 | Mag nail in asphalt, S edge of settling pond drive |
| KYAV | KA-1 | 273366 | 765936 | 702.447 | Brass cap in concrete, NE corner employee lot |
| KYAV | KA-2 | 272374 | 764834 | 701.907 | 5/8 in. rebar with red cap PRA CONTROL, SW gate |
| KYAV | KA-3 | 272345 | 765343 | 702.222 | Mag nail in asphalt, behind QC trailer |
| SPRT | SP-1 | 251042 | 780173 | 667.338 | Brass cap in concrete, contractor pad, S gate |
| SPRT | SP-2 | 252175 | 780282 | 666.979 | 5/8 in. rebar with red cap PRA CONTROL, N property corner |
| SPRT | SP-3 | 251528 | 781189 | 668.352 | Mag nail in asphalt, E side of shop apron |
| SMVY | SV-1 | 229074 | 772709 | 689.114 | Brass cap in concrete, scale house bench |
| SMVY | SV-2 | 229296 | 773440 | 654.847 | 5/8 in. rebar with red cap PRA CONTROL, pit floor by pump skid |
| SMVY | SV-3 | 229570 | 772747 | 689.384 | Mag nail in asphalt, top of ramp |
| MASS | MA-1 | 300514 | 799291 | 785.114 | Brass cap in concrete, visitor parking island |
| MASS | MA-2 | 300603 | 798634 | 787.4 | 5/8 in. rebar with red cap PRA CONTROL, W gate |
| MASS | MA-3 | 300080 | 799291 | 785.584 | Mag nail in asphalt, SE corner by rail fence |
| InGCS Johnson-Marion, NAD83(2011), US survey feet. NAVD88, GEOID18. |   |   |   |   |   |
| Replaces the State Plane East / GEOID12B list dated 2016. Stored bin floors were re-shot on these values Nov 2024. |   |   |   |   |   |
