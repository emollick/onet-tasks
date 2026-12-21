# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TLS-3\_RevC\_Safety\_Review\_Memo.docx

[Open the file](output/TLS-3_RevC_Safety_Review_Memo.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Bruce Smith, General Manager, Plant 14; Janice Sanchez, Capital Projects

**From:** Judith Weber, Director, Engineering Safety

**Cc:** Jorge Cox, Plant Engineering

**Date:** August 20, 2026

**Subject:** TLS-3 shuttle: release eight packages Friday, hold two

##### Decision

**Release eight of the ten packages on Friday, August 21. Hold two: P03 (mast and hoist) and P06 (main control panel).** Three of the eight go as submitted. Five go with the changes in the table made before work starts.

The design as submitted does not meet PES-114. We found 13 deficiencies. Five could seriously hurt someone in everyday running. All 13 can be fixed, and the fixed machine still makes the round trip in 86.8 seconds against your limit of 90. No waiver is needed. The quoted options add \$12,805. The lint walk panels, taller infill panels and a few small items are not priced yet.

If Halden-Reuter resubmits P03 and P06 by Wednesday, August 26, we will answer by Friday, August 28. By their own dates, that keeps the Labor Day rail work and the November 16 start-up.

##### Disposition of the ten packages

| **Package**                         | **Disp.** | **Change before work starts (B), or what clears the hold (C)**                                                                                                                                                                                                                                                                                       |
|-------------------------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P01 Rails, embeds, end stops        | **B**     | Move the west end stop and its embeds 140 mm east. Jorge tapes column C-7 first. Drawing to the embed fabricator by Monday, August 24.                                                                                                                                                                                                               |
| P02 Chassis, travel drive, wheels   | **A**     | None.                                                                                                                                                                                                                                                                                                                                                |
| P03 Mast, hoist, carriage, lock pin | **C**     | **Clears when** the revised drawing shows a second hoist brake, a 25 kN lock pin with its larger holes, and a pin switch that disables the hoist, with the brake safety calculation redone.                                                                                                                                                          |
| P04 Fence and gates                 | **B**     | Locking switches on all three gates. Infill panels along the dryers raised to 2,500 mm. Mesh panels added on the lint walk, 2,200 mm above the grating, ordered once Jorge has measured.                                                                                                                                                             |
| P05 Rework station                  | **B**     | Light curtain instead of three beams, set 1,800 mm from the shuttle instead of 1,600. Bollards move out with it. Reset button at the bay.                                                                                                                                                                                                            |
| P06 Main control panel              | **C**     | **Clears when** the revised drawings show a 100 kA fused distribution block in place of the 10 kA one, a rating for the main disconnect, and separate control of the two hoist brakes; the safety logic and calculations cover the speed limit, gate locks, bay reset and pin switch; and the lockout table lists all seven energy sources, not two. |
| P07 Air panel and piping            | **B**     | Lockable air shutoff outside the fence. Bleed valve and gauge at each belt tension cylinder.                                                                                                                                                                                                                                                         |
| P08 Carriage belt conveyor          | **A**     | None.                                                                                                                                                                                                                                                                                                                                                |
| P09 Drives                          | **B**     | Order both with the SX-40 safety card, not SX-10. Same lead time. This is the longest-lead item, so it should go Friday.                                                                                                                                                                                                                             |
| P10 Cable chain and tray            | **A**     | None.                                                                                                                                                                                                                                                                                                                                                |

A = released as submitted. B = released with the stated changes, no resubmittal. C = hold, revise and resubmit.

##### What is wrong, and the fix

- **Rework bay.** The shuttle needs about 1.6 seconds to stop after the beams break. A person walks 2.5 m in that time, and the bay is 1.6 m deep. With the reach allowance the standard adds, the beams would have to be 3.35 m away. The aisle leaves room for 1.85 m at most. The fix is a faster controlled stop (the SX-40 card), a light curtain, a safety-rated speed limit of 1.3 m/s, and a 1.8 m bay. That needs 1.74 m. The aisle stays at 128 in against the 126 in you must keep. The machine also restarts by itself one second after the beams clear, with the operator still in the bay. A reset button at the bay fixes that.

- **Gates.** Anyone opening G1 or G3 can be at the shuttle in 0.6 seconds, well before it stops. The gates must stay locked until it has.

- **Raised carriage.** One brake, on one control wire, holds 1,350 kg over anyone beneath. A second, separate brake means no single failure drops it. The service lock pin is rated 10 kN and needs 19.9.

- **Lint walk.** Your dryer attendant walks it every two hours with the line running, 352 mm from the shuttle behind a 42 in rail. Halden-Reuter checked distances from the floor only. Mesh panels close it without stopping the line.

- **West end.** The drawing shows column C-7 as bare steel. With its concrete, the gap where a person could be crushed is 369 mm, not the required 500. The stop bolts to embeds in the slab, so this has to be right before September.

- **Panel and air.** The control panel is labeled for a 65 kA short circuit, but one part is good for 10 and your supply can deliver 37.6. After the air is shut off, the belt cylinders stay at 80 psi while the gauge reads zero, and the shutoff cannot be locked.

All thirteen findings, the calculations and the options we rejected are in the attached workbook.

##### Bruce: why not release everything and start slow?

You are right that waiting has a cost. Two back injuries since January is reason to get this machine running, and this plan keeps the start-up date. Releasing all ten would not get it there sooner, because the held items would be cut in steel and wired before they were right.

- **Starting slow does not work.** At 0.6 m/s, with everything else as drawn, the bay still needs to be 2.07 m deep and is 1.6. The speed is an ordinary drive setting that can be turned back up. The trip to D7 would take 115 seconds, and D5 and D6 would also miss 90, so the tunnel would wait.

- **An attendant** cannot stop the shuttle in time, and PES-114 does not accept one as a safeguard.

- **Tulsa is not the same machine.** It was tested with the SX-40 card. Rev C removed that card to save \$2,300, and our shuttle would take about 1.4 seconds to brake instead of 1.0. Nothing we were sent shows whether Tulsa has a lint walk or a column like ours. A clean record there does not cover either.

- **Fixing it in the field** is not practical for embeds in concrete, holes in the mast, or a second brake.

##### Janice: what you can resequence around

It is two packages, not a blanket no, and the table says what clears each. Your 94-second press cycle and 90-second round trip stand. Running at 1.3 m/s instead of 1.6 adds 4 seconds to the D7 trip and leaves 3.2 in hand. At 1.6 no curtain they quoted fits inside the aisle limit. The drives go Friday. P01 has no slack: 11 days from August 24 is September 4, the day the line goes down. Started August 28, P03 is ready October 16 and P06 October 23, the same day as the drives. Of the \$12,805, \$5,345 puts back items cut after the 60 % review that Halden-Reuter logged as having no effect on function. Please ask them to price the lint walk and infill panels now.

##### What we assumed

There was no time for vendor questions, so the decision rests on these. The workbook says what happens if each is wrong.

- Tulsa stop times apply to our shuttle with the SX-40 card. We will measure ours at site acceptance: 1.045 seconds or less from curtain broken to stopped, loaded, at 1.3 m/s.

- The SX-40 card gives the safety-rated stop and speed limit with the encoder already specified.

- C-7 stands where plant drawing A-114 puts it. Our margin is 9 mm, so the tape check decides.

- The lint walk steel can carry the panels.

- The second brake needs no change to the chassis (P02), and the cable chain (P10) has room for its cable and the pin switch.

##### Who does what next

| **Who**            | **What**                                                                                                                             | **By**      |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Jorge Cox          | Tape from the C-7 concrete to the west side of D1. 635 mm (25 in) or more: the embed drawing can go. Less: call me before it issues. | Fri, Aug 21 |
| Janice Sanchez     | Written release of P01, P02, P04, P05, P07 to P10 with the conditions above; written hold on P03 and P06                             | Fri, Aug 21 |
| Halden-Reuter      | Revised end-stop drawing (M-103) to the embed fabricator                                                                             | Mon, Aug 24 |
| Halden-Reuter      | Resubmit P03 and P06                                                                                                                 | Wed, Aug 26 |
| Jorge Cox          | Measure the lint walk, confirm its steel, and confirm the dryer door air valve and press disconnect can be locked out                | Wed, Aug 26 |
| Engineering Safety | Answer on P03 and P06                                                                                                                | Fri, Aug 28 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Judith Weber, Director, Engineering Safety

Attachment: TLS-3 Rev C Safety Review Workbook (Excel)

## TLS-3\_RevC\_Safety\_Review\_Workbook.xlsx

[Open the file](output/TLS-3_RevC_Safety_Review_Workbook.xlsx) · Excel workbook, 72 KB

**Sheet: Dispositions**

| TLS-3 fabrication packages: disposition under PES-114 3.3 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A = released as submitted.  B = released with the stated changes made before work starts, no resubmittal.  C = hold, revise and resubmit. |   |   |   |   |   |   |   |   |   |
| Package | Content | Disposition | Changes before work starts (B) or what clears the hold (C) | Findings | Lead time (weeks) | Start | Ready | Days to start-up | Latest start |
| P01 | Floor rails, embeds, end stops, buffers | B | West end stop and embeds 140 mm east (free buffer face X = 1,740). Jorge tapes C-7 to D1 first: 635 mm (25 in) or more. Drawing to embed fabricator by Monday 24 August. | F-09 | 1.5714 | 2026-08-24 | 2026-09-04 | 73 | 2026-11-05 |
| P02 | Shuttle chassis, travel gearmotor, wheels | A | None | none | 6 | 2026-08-21 | 2026-10-02 | 45 | 2026-10-05 |
| P03 | Mast, hoist, hoist brake, carriage weldment, lock pin | C | Resubmit M-303 with second brake on cross-shaft, 25 kN pin with 32 mm holes and bearing check, pin interlock, and the SF-5 calculation. | F-04, F-05, F-06 | 7 | 2026-08-28 | 2026-10-16 | 31 | 2026-09-28 |
| P04 | Perimeter fence, gates G1 to G3 | B | Guard-locking switches on three gates. Infill panels 2,500 high. Add mesh panels on lint walk, 2,200 above grating (order these after Jorge field-measures). | F-03, F-07, F-08 | 4 | 2026-08-21 | 2026-09-18 | 59 | 2026-10-19 |
| P05 | Rework station | B | 30 mm curtain in place of LC-1. Sensing plane 1,800 from shuttle line, bollard face 1,950. Manual reset station on the aisle side. | F-01, F-02 | 3 | 2026-08-21 | 2026-09-11 | 66 | 2026-10-26 |
| P06 | Main control panel MCP-3 | C | Resubmit E-401 (Class J block, DS-1 rating), E-402 (two brake channels, gate locks, pin, reset), cause-and-effect matrix, safety calculations for every function including SLS and standstill release, and the energy table. | F-01, F-02, F-03, F-04, F-06, F-10, F-13 | 8 | 2026-08-28 | 2026-10-23 | 24 | 2026-09-21 |
| P07 | Pneumatic panel and field piping | B | Lockable exhaust valve outside the guard, bleed and gauge at each check valve. | F-11, F-12 | 3 | 2026-08-21 | 2026-09-11 | 66 | 2026-10-26 |
| P08 | Carriage belt conveyor | A | None | none | 5 | 2026-08-21 | 2026-09-25 | 52 | 2026-10-12 |
| P09 | Drives VFD-1 and VFD-2 | B | Order both with card SX-40, not SX-10. Same lead time. | F-01, F-03, F-04 | 9 | 2026-08-21 | 2026-10-23 | 24 | 2026-09-14 |
| P10 | Cable chain, festoon, cable tray | A | None. Assumes room in the chain for two more cables (second brake, pin switch). | none | 4 | 2026-08-21 | 2026-09-18 | 59 | 2026-10-19 |
|   | Totals |   | A: 3    B: 5    C: 2 |   |   |   |   |   |   |
|   | Start-up date (T-014) |   | 2026-11-16 |   |   |   |   |   |   |
|   | Quoted options, total |   | 12805 |   |   |   |   |   |   |
|   | D7 round trip after changes |   | 86.8 s at 1.3 m/s; limit 90 s |   |   |   |   |   |   |
| Ready = start plus Halden-Reuter lead time. It excludes shipping, factory test and installation, so "latest start" is the absolute limit. T-014 says a package returned after 28 August moves start-up day for day. |   |   |   |   |   |   |   |   |   |
| Any change of disposition goes through the Director, Engineering Safety. No PES-114 deviation is proposed or needed. |   |   |   |   |   |   |   |   |   |

**Sheet: Findings**

| TLS-3 Rev C safety review: findings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Submittal HR-26117 Rev C (T-014, 7 August 2026) against PES-114 Rev 4. Thirteen deficiencies. Numbers in the three shaded columns are live from the calculation sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Priority | Where in the submittal | Requirement | What we found | Required | As submitted | After change | Change needed | Quoted option | Owner | Package | Closed when | Calculation |
| F-01 | Critical | M-305; SC, sheet Safety distance; cause-and-effect matrix; VE-09 | PES-114 5.3, 5.4; ISO 13855:2010 | LC-1 is too close. The calculation uses the 0.6 m/s empty, controlled-stop mean, and omits 87 ms of response. The machine ordered runs at 1.6 m/s loaded, and its SX-10 card can only cut torque (STO), which takes longer. A walking person reaches the shuttle before it stops. | ≥ 3,351 mm | 1,600 mm | needs 1,741, has 1,800 mm | 1) SX-40 card in VFD-1, SS1 stop from LC-1. 2) Limit travel to 1.3 m/s with SLS at PL d, trip setting no higher than 1.35 m/s (P-112 alone is not a safety function). 3) 30 mm curtain, 200 to 2,000 mm, in place of LC-1. 4) Sensing plane 1,800 from the shuttle line, side panels 200 longer, bollard … | OP-01, OP-07 | Ruth Rivera, H-R | P05, P06, P09 | Rev D M-305 and distance calculation. Site test: curtain broken to standstill in 1.045 s or less, loaded, ten runs | 2 Rework distance |
| F-02 | Critical | FD section 4; cause-and-effect matrix, LC-1 row; matrix note 4 | PES-114 5.7 | LC-1 restarts the machine by itself 1.0 s after the beams clear. The operator is standing in the bay at that moment, past the beams, and nothing detects him. | Manual reset | Auto, 1.0 s | Manual reset | Manual reset for the bay curtain. Button on the aisle side of the bay, out of reach from inside, with full view of the bay and a mirror for the strip along the fence. Delete the automatic restart from FD section 4 and the matrix. The operator does not have to walk to MCP-3. | OP-04 | Ruth Rivera, H-R | P05, P06 | Rev D FD, matrix and M-305 show it. Function test at site | none |
| F-03 | Critical | M-304 gate schedule; VE-07; matrix note 3; SC Safety distance row 13 | PES-114 5.3, 5.6; ISO 14119:2013; ISO 13855:2010 | G1, G2 and G3 have no guard locking and no distance calculation. A person is at the shuttle about 0.6 s after opening G1 or G3; it takes about 1.6 s to stop. The same is true at G2 (1,200 mm). | ≥ 2,493 mm | 900 (G1, G3), 1,200 (G2) mm | Locked until standstill | Guard-locking switch on all three gates, released by SC-1 only when both drives are proved at standstill. Inside release stays (PES-114 5.8). PG-1 is 5,250 mm away and needs no lock. | OP-05 x 3, OP-06, OP-07 | Ruth Rivera, H-R | P04, P06, P09 | Rev D M-304, E-402 and matrix. Function test at site | 6 Gates |
| F-04 | Critical | SC function SF-5; E-402; M-303 notes 1, 2; FD section 7 | PES-114 6.1, 6.2; ISO 13849-1:2015 | SF-5 is claimed as Category 3, PL d. E-402 shows one channel: one standard output, one relay, one wire, one coil, one brake, ahead of a reducer that is not self-locking. One fault drops a 1,350 kg carriage. EN-2 can see the fall but there is nothing left to stop it. | PFHd &lt; 1.0E-06, 2 channels | Cat 1 at best, PL c, 1.14E-06 | Cat 3, PL d, 4.68E-08 | Second spring-applied brake on the cross-shaft, downstream of the reducer. Control the two brakes from separate safety outputs so no single output, relay, wire or coil fault releases both. SX-40 SBC on VFD-2. Test each brake alone at start of shift and at least every 24 h; a failed test locks out … | OP-08, OP-07 | Ruth Rivera, H-R | P03, P06, P09 | Rev D M-303 and E-402 show both channels input to output; SF-5 reissued with category, MTTFd, DCavg, PFHd and CCF score | 7 Hoist and pin |
| F-05 | High | M-303 note 3; matrix note 5; DS HLP-1 | PES-114 7.2 | The lock pin is rated 10 kN. The submittal says the chains carry half. The pin is there for when they do not, and it may have to hold a loaded carriage (FD section 8). | ≥ 19.9 kN | 10 kN | 25 kN | 25 kN pin set. 32 mm holes in mast and carriage. Check mast and carriage plate in bearing for 19.9 kN on the west mast alone. The 16 kN set is too small, loaded or empty. | OP-10 | Ruth Rivera, H-R | P03 | Rev D M-303 with hole size and bearing check | 7 Hoist and pin |
| F-06 | High | M-303 notes 4, 5; cause-and-effect matrix, HLP-1 row | PES-114 7.3 | Pin in only lights a lamp. VFD-2 can drive the hoist against the pin with someone beneath. | Interlocked | Lamp only | Interlocked | Wire the pin set two-channel switch to SC-1. STO on both drives and both brakes set unless the pin is proved home in its storage clip. Add to the matrix as a safety function at PL d. | OP-10 | Ruth Rivera, H-R | P03, P06 | Rev D matrix and E-402. Function test at site | none |
| F-07 | Critical | Matrix note 2; M-102; FD section 10; M-101 | PES-114 5.2; ISO 13857:2019 Table 2 | Distances were checked from the floor only. The dryer attendant walks the lint walk every two hours with the line running, and can reach over or through its 42 in guardrail to the raised carriage and the mast. | ≥ 1,500 mm | 352 mm | needs 0 (over), 200 (through); has 352 mm | Mesh panels on the shuttle side of the lint walk, along D2 to D7 (about 16.2 m) and returned at both ends. Top 2,200 mm above the grating, openings 40 x 40 or smaller, no gap over 40 mm. 2,000 mm is not enough for the mast top. Lint screens stay accessible. Fit before first powered travel. | Not quoted | Ruth Rivera, H-R (panels); Jorge Cox, Plant 14 (field measure, walk steel) | P04 | Rev D M-304 shows panels to field dimensions; Jorge confirms walk steel carries them | 5 Reach distances |
| F-08 | Medium | M-101 note 5; M-304 | PES-114 5.2; ISO 13857:2019 Table 2 | The infill panels along the dryer line are 2,200 high and only 250 mm from the moving shuttle and mast. The 900 mm check in matrix note 2 covers the south fence only. | ≥ 400 mm | 250 mm | needs 100, has 250 mm | Raise the infill panels to 2,500 mm: 5.0 m in total, at the west end, both sides of the press guard, between dryers and at the east end. 2,400 is not enough. The rest of the fence stays at 2,200. | Not quoted | Ruth Rivera, H-R | P04 | Rev D M-304 | 5 Reach distances |
| F-09 | High | M-103 (520 CLR); matrix 4.2; FD section 10 | PES-114 4.2, 4.4 | M-103 measures from bare steel to the free buffer. C-7 has 3 in of concrete on each face (plant data Rev 2, sent 29 July), and the buffer gives 75 mm. A person between the shuttle and C-7 can be crushed. | ≥ 500 mm | 369 mm | 509 mm clear, 60 mm travel | Move the west end stop and its embeds 140 mm east: free buffer face at X = 1,740 (allowed range 1,732 to 1,750). Rails do not change. Before issue, tape from the C-7 concrete to the west side of D1: 635 mm (25 in) or more is good. Do not cut the encasement; it is part of the fire rating. | Not quoted | Ruth Rivera, H-R (M-103); Jorge Cox, Plant 14 (tape check) | P01 | Rev D M-103 issued by Monday 24 August with the taped dimension on it | 4 Ends and aisle |
| F-10 | High | DS, MCP-3 power; E-401 note 1; VE-11 | PES-114 9.1; UL 508A Supplement SB | The 65 kA nameplate is the main breaker rating. The panel is only as strong as its weakest power component, and PDB-1 is 10 kA. DS-1 is not listed at all. | ≥ 37.6 kA | 10 kA | 65 kA | Fused Class J distribution block in place of PDB-1. Add DS-1 to the component table with a rating of at least 37.6 kA. Reissue the panel rating from the table. | OP-11 | Ruth Rivera, H-R | P06 | Rev D E-401 and component table | 8 Panel and air |
| F-11 | High | P-501 note 1; VE-04; FD section 8 row 2 | PES-114 8.1, 8.3; 29 CFR 1910.147 | There is no lockable air isolation. SOV-1 is a solenoid valve: it cannot be locked, and it opens again when control power returns. | Lockable | Not lockable | Lockable | Lockable exhaust ball valve ahead of PRV-1, outside the guard line, 600 to 1,700 mm above floor. Show the location of PP-1 on M-101. | OP-12 | Ruth Rivera, H-R | P07 | Rev D P-501, before purchase | 9 Energy isolation |
| F-12 | High | P-501 notes 2, 3; DS CV-1, CV-2, PI-1 | PES-114 8.1; 29 CFR 1910.147 | After the air is dumped, CV-1 and CV-2 hold 80 psi in the belt tension cylinders. PI-1 is upstream and reads zero, so the verification step in FD section 8 gives a false all-clear. | Relieved, verified | 80 psi, 1,719 N each | Bled, gauge at cylinder | Manual bleed at each check valve, and a gauge (or test port) on the cylinder side of each. Add both to the lockout steps. | OP-13 x 2; gauges not quoted | Ruth Rivera, H-R | P07 | Rev D P-501, before purchase | 8 Panel and air |
| F-13 | Medium | FD section 8 energy table; matrix 8.1, 8.2 | PES-114 8.1, 8.2; 29 CFR 1910.147 | The energy table lists two sources and says DS-1 isolates everything. It leaves out the raised carriage, trapped air, the dryer doors (which cycle on a fault reset), CB-1, and 120 VAC at TB-9. | 7 sources | 2 sources | 7 sources | Reissue the energy source table and isolation diagram from sheet 9. Remove "single-point". Plant 14 confirms V-D3 and the MP-3 disconnect can be locked. | none | Ruth Rivera, H-R; Jorge Cox, Plant 14 (V-D3, MP-3) | P06 | Rev D FD section 8 and diagram. Lockout verified at site acceptance | 9 Energy isolation |
| Priority. Critical: serious injury possible in everyday running. High: serious injury possible in service, a fault or an overrun. Medium: real gap, lower exposure or documentation.   H-R = Halden-Reuter.   FD, SC, DS, matrix = functional description, safety calculations, device schedule, compliance … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every submitted or standard value the calculations use. Blue = typed in from the source named. Change a blue cell and everything downstream follows. |   |   |   |
| Layout (mm, plan coordinates of M-101: X west to east, Y = 0 at dryer load fronts) |   |   |   |
| Item | Value | Unit | Source or method |
| Dryer load fronts to shuttle, north side | 250 | mm | M-101 note 1, M-102 |
| Shuttle width | 1800 | mm | M-101 note 1 |
| Load fronts to shuttle line (outermost moving surface, south) | 2050 | mm | Sum. DXF envelope at Y = -2,050 |
| Bay depth as drawn, shuttle line to LC-1 sensing plane | 1600 | mm | M-305 |
| Sensing plane to bollard face | 150 | mm | M-305 note 2, must be kept whatever the bay depth |
| Shuttle line to south fence | 900 | mm | M-304 note 1 |
| Load fronts to face of MCP-3 | 3550 | mm | M-101 DXF, panel outline |
| Gate leaf width | 1000 | mm | M-304, swings out |
| Column C-7 bare steel, east face | 1080 | mm | M-101 DXF, from plant drawing A-114 |
| Concrete encasement on each face | 3 | in | IDS-14-L3 Rev 2 section 3. Floor to 84 in (2,134 mm) |
| West edge of shuttle at D1 load position (also west side of D1) | 1800 | mm | M-101 DXF, D1 center 3,000 less half of 2,400 chassis |
| West buffer, free face, as drawn | 1600 | mm | M-103 note 8 |
| East buffer, free face | 23800 | mm | M-103 note 9 |
| East edge of shuttle at D7 load position | 23600 | mm | M-101 DXF, shuttle envelope |
| Buffer stroke | 75 | mm | FD section 2 |
| East fence | 24800 | mm | M-101 DXF |
| End limit switch trips past D1 position | 40 | mm | M-103 note 4 |
| Press gate PG-1 to dryer load front plane | 5000 | mm | M-101 DXF, north side of press guard |
| Plant interface (IDS-14-L3 Rev 2) |   |   |   |
| Item | Value | Unit | Source or method |
| Load fronts to rack posts, at the rework station | 285.438 | in | Section 2, 285-7/16 in, taped |
| Minimum clear aisle, obstruction to obstruction | 126 | in | Section 2, not negotiable |
| Lint walk grating above floor | 118 | in | Section 4 |
| Lint walk guardrail height | 42 | in | Section 4 |
| Guardrail line behind load front plane | 4 | in | Section 4 |
| Fault current at panel location | 37.6 | kA | Section 6, study SC-26-02 |
| Press cycle | 94 | s | Section 1 |
| Round trip limit | 90 | s | Section 1 (94 s less 4 s dryer door wait) |
| Machine (functional description, device schedule) |   |   |   |
| Item | Value | Unit | Source or method |
| Rated travel speed | 1.6 | m/s | FD section 2 |
| Normal acceleration and deceleration | 0.8 | m/s² | FD section 2 |
| Fixed-time elements in round trip | 58 | s | FD section 3 |
| Moving mass, loaded | 3400 | kg | M-102 note 2 |
| Energy per buffer | 2600 | J | FD section 2 |
| Buffers per end | 2 |   | FD section 2 |
| Carriage, empty | 1240 | kg | M-303 |
| Wet cake, maximum | 110 | kg | M-303 |
| Top of hood, raised | 4050 | mm | FD section 2 |
| Mast top, moves with chassis | 4420 | mm | M-102 note 5 |
| Lock pin HLP-1 rated working load | 10 | kN | DS, M-303 note 3 |
| Air pressure in tension cylinders | 80 | psi | DS, CY-1 and CY-2 |
| Tension cylinder bore | 63 | mm | DS |
| Scheduled hours | 6240 | h/yr | IDS section 1 |
| Response times, maker worst case (device schedule) |   |   |   |
| Item | Value | Unit | Source or method |
| LC-1, 3-beam set | 13 | ms | DS, Devices |
| Gate switch | 8 | ms | DS, Devices |
| SI-06 remote input module, includes filter | 12 | ms | DS, Devices |
| Safety network, SI-06 to SC-1 to drives | 54 | ms | DS, Devices |
| SC-1 safety controller | 50 | ms | DS, Devices |
| Drive option card (SX-10 and SX-40 alike) | 21 | ms | DS, Devices |
| OP-01 light curtain, 30 mm resolution | 20 | ms | DS, Quoted options |
| OP-02 light curtain, 14 mm resolution | 34 | ms | DS, Quoted options |
| Values from the standards |   |   |   |
| Item | Value | Unit | Source or method |

… (22 more rows in the original file)

**Sheet: 1 Stop times**

| 1  Stopping time to use, PES-114 5.4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Greater of the highest of at least ten valid runs, or mean + 3 sample standard deviations. Run 65 was voided by the tester and is excluded (ten valid runs remain). |   |   |   |   |   |   |   |   |   |   |
| Axis | Stop | Set speed (m/s) | Load | Valid runs | Highest (s) | Mean (s) | Std dev (s) | Mean + 3s (s) | Use (s) | Governs |
| TRAVEL | SS1 | 0.6 | EMPTY | 10 | 0.395 | 0.3842 | 0.0069 | 0.4049 | 0.4049 | mean + 3s |
| TRAVEL | SS1 | 1 | EMPTY | 10 | 0.628 | 0.6118 | 0.0106 | 0.6436 | 0.6436 | mean + 3s |
| TRAVEL | SS1 | 1.3 | EMPTY | 10 | 0.802 | 0.7914 | 0.0069 | 0.8122 | 0.8122 | mean + 3s |
| TRAVEL | SS1 | 1.6 | EMPTY | 10 | 0.993 | 0.9756 | 0.0084 | 1.0008 | 1.0008 | mean + 3s |
| TRAVEL | SS1 | 0.6 | LOADED | 10 | 0.417 | 0.4041 | 0.0098 | 0.4336 | 0.4336 | mean + 3s |
| TRAVEL | SS1 | 1 | LOADED | 10 | 0.658 | 0.6406 | 0.0096 | 0.6694 | 0.6694 | mean + 3s |
| TRAVEL | SS1 | 1.3 | LOADED | 10 | 0.84 | 0.8286 | 0.0075 | 0.8512 | 0.8512 | mean + 3s |
| TRAVEL | SS1 | 1.6 | LOADED | 10 | 1.03 | 1.0213 | 0.0061 | 1.0397 | 1.0397 | mean + 3s |
| TRAVEL | STO | 0.6 | EMPTY | 10 | 0.565 | 0.5528 | 0.0101 | 0.5831 | 0.5831 | mean + 3s |
| TRAVEL | STO | 1 | EMPTY | 10 | 0.875 | 0.8542 | 0.0109 | 0.8869 | 0.8869 | mean + 3s |
| TRAVEL | STO | 1.3 | EMPTY | 10 | 1.102 | 1.0865 | 0.0071 | 1.1079 | 1.1079 | mean + 3s |
| TRAVEL | STO | 1.6 | EMPTY | 10 | 1.332 | 1.3246 | 0.0065 | 1.3441 | 1.3441 | mean + 3s |
| TRAVEL | STO | 0.6 | LOADED | 10 | 0.604 | 0.578 | 0.0109 | 0.6106 | 0.6106 | mean + 3s |
| TRAVEL | STO | 1 | LOADED | 10 | 0.902 | 0.8949 | 0.0048 | 0.9094 | 0.9094 | mean + 3s |
| TRAVEL | STO | 1.3 | LOADED | 10 | 1.15 | 1.1259 | 0.0131 | 1.1651 | 1.1651 | mean + 3s |
| TRAVEL | STO | 1.6 | LOADED | 10 | 1.397 | 1.3814 | 0.0105 | 1.413 | 1.413 | mean + 3s |
| HOIST UP | STO | 0.25 | EMPTY | 10 | 0.149 | 0.141 | 0.0063 | 0.1598 | 0.1598 | mean + 3s |
| HOIST DOWN | STO | 0.25 | EMPTY | 10 | 0.197 | 0.189 | 0.0078 | 0.2125 | 0.2125 | mean + 3s |
| HOIST UP | STO | 0.25 | LOADED | 10 | 0.151 | 0.1376 | 0.0066 | 0.1574 | 0.1574 | mean + 3s |
| HOIST DOWN | STO | 0.25 | LOADED | 10 | 0.218 | 0.2082 | 0.0066 | 0.2281 | 0.2281 | mean + 3s |
| STO = torque off at once with the brake set. This is the stop Rev C commands from LC-1 and the gates (cause-and-effect matrix; card SX-10 supports STO only). |   |   |   |   |   |   |   |   |   |   |
| SS1 = monitored ramp, then torque off. Tulsa was tested with card SX-40, which has it. Rev C deleted that card (VE-09). |   |   |   |   |   |   |   |   |   |   |
| The test used new brake linings. An STO stop relies on the brake, so it lengthens as linings wear. An SS1 stop is made by the drive ramp. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Rework distance**

| 2  Rework bay: minimum distance for LC-1, ISO 13855:2010 |   |   |   |
|---|---|---|---|
| S = K (t1 + t2) + C.  t1 = every device in the chain.  t2 = stopping time from sheet 1, loaded, at the greatest speed. |   |   |   |
| Response chain |   |   |   |
| Item | Value | Unit | Source or method |
| t1 with LC-1 (3-beam) | 0.15 | s | LC-1 + SI-06 + network + SC-1 + drive card. The submittal counts only LC-1 + SC-1 (63 ms) |
| t1 with OP-01 (30 mm curtain) | 0.157 | s |   |
| t1 with OP-02 (14 mm curtain) | 0.171 | s |   |
| As submitted, corrected one step at a time |   |   |   |
| Item | Value | Unit | Source or method |
| Submitted result | 1565.52 | mm | SS1, 0.6 m/s, empty, mean of ten. Submittal shows 1,565 with t2 rounded to 0.384 |
| + full response chain | 1704.72 | mm | Adds SI-06 12 ms, network 54 ms, drive card 21 ms |
| + highest or mean + 3s, not the mean | 1737.88 | mm | PES-114 5.4 |
| + loaded, not empty | 1783.72 | mm | PES-114 5.3, greatest load |
| + 1.6 m/s, not 0.6 m/s | 2753.5 | mm | PES-114 5.3, greatest speed |
| + STO stop, as Rev C is wired and ordered | 3350.8 | mm | Distance the Rev C design needs |
| Provided | 1600 | mm | M-305 |
| Result | DOES NOT MEET |   | PES-114 5.3 |
| Beam broken to standstill, as submitted | 1.563 | s |   |
| The offer to run Rev C at 0.6 m/s (P-112), everything else as drawn |   |   |   |
| Item | Value | Unit | Source or method |
| Distance needed at 0.6 m/s, STO, loaded | 2066.99 | mm | P-112 is also a standard parameter, not a safety function (device schedule), so it cannot be credited |
| Result at 0.6 m/s | DOES NOT MEET |   |   |
| Room available |   |   |   |
| Item | Value | Unit | Source or method |
| Load fronts to rack posts | 7250.11 | mm | 285-7/16 in |
| Aisle to be kept | 3200.4 | mm | 126 in |
| Deepest bay that keeps the aisle | 1849.71 | mm | Rack line less aisle, shuttle line and bollard offset |
| Selected design: OP-01 curtain, SX-40 card with SS1, 1.3 m/s, bay 1,800 |   |   |   |
| Item | Value | Unit | Source or method |
| Distance needed at 1.3 m/s | 1741.18 | mm | Tulsa loaded SS1 runs 61 to 71 |
| Provided | 1800 | mm |   |
| Result | MEETS |   |   |
| Margin | 58.822 | mm |   |
| t2 at the SLS trip setting | 0.8826 | s | Straight line between the 1.3 and 1.6 m/s results |
| Distance needed at the SLS trip setting | 1791.43 | mm | Sets the upper limit for the SLS parameter |
| Result at SLS trip | MEETS |   |   |
| Site acceptance limit: curtain broken to standstill | 1.045 | s | Whole chain, loaded, at 1.3 m/s, ten runs, PES-114 5.4 rule |
| Same limit on the PES-114 5.4 stopping time alone | 0.888 | s | Comparable with the Tulsa file (0.851 s) |
| Fastest speed that fits the deepest bay, OP-01 | 1.408 | m/s | Interpolated. 1.3 m/s is chosen because it was tested |

**Sheet: 2b Options compared**

| 2b  Every quoted way to fix the rework bay |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A workable option must fit the deepest bay AND keep the D7 round trip at or under 90 s. STO = card SX-10 as submitted. SS1 = card SX-40. |   |   |   |   |   |   |   |   |
| Protective device | Stop | Speed (m/s) | t1 (s) | t2 (s) | Distance needed (mm) | Deepest bay (mm) | D7 round trip (s) | Workable? |
| LC-1, 3 beams (submitted) | STO | 0.6 | 0.15 | 0.6106 | 2066.99 | 1849.71 | 114.833 | no: too deep and slow |
| LC-1, 3 beams (submitted) | STO | 1 | 0.15 | 0.9094 | 2544.97 | 1849.71 | 93.7 | no: too deep and slow |
| LC-1, 3 beams (submitted) | STO | 1.3 | 0.15 | 1.1651 | 2954.08 | 1849.71 | 86.7885 | no: too deep |
| LC-1, 3 beams (submitted) | STO | 1.6 | 0.15 | 1.413 | 3350.8 | 1849.71 | 82.75 | no: too deep |
| LC-1, 3 beams (submitted) | SS1 | 0.6 | 0.15 | 0.4336 | 1783.72 | 1849.71 | 114.833 | no: too slow |
| LC-1, 3 beams (submitted) | SS1 | 1 | 0.15 | 0.6694 | 2161.07 | 1849.71 | 93.7 | no: too deep and slow |
| LC-1, 3 beams (submitted) | SS1 | 1.3 | 0.15 | 0.8512 | 2451.98 | 1849.71 | 86.7885 | no: too deep |
| LC-1, 3 beams (submitted) | SS1 | 1.6 | 0.15 | 1.0397 | 2753.5 | 1849.71 | 82.75 | no: too deep |
| OP-01, 30 mm curtain | STO | 0.6 | 0.157 | 0.6106 | 1356.19 | 1849.71 | 114.833 | no: too slow |
| OP-01, 30 mm curtain | STO | 1 | 0.157 | 0.9094 | 1834.17 | 1849.71 | 93.7 | no: too slow |
| OP-01, 30 mm curtain | STO | 1.3 | 0.157 | 1.1651 | 2243.28 | 1849.71 | 86.7885 | no: too deep |
| OP-01, 30 mm curtain | STO | 1.6 | 0.157 | 1.413 | 2640 | 1849.71 | 82.75 | no: too deep |
| OP-01, 30 mm curtain | SS1 | 0.6 | 0.157 | 0.4336 | 1072.92 | 1849.71 | 114.833 | no: too slow |
| OP-01, 30 mm curtain | SS1 | 1 | 0.157 | 0.6694 | 1450.27 | 1849.71 | 93.7 | no: too slow |
| OP-01, 30 mm curtain | SS1 | 1.3 | 0.157 | 0.8512 | 1741.18 | 1849.71 | 86.7885 | YES |
| OP-01, 30 mm curtain | SS1 | 1.6 | 0.157 | 1.0397 | 2042.7 | 1849.71 | 82.75 | no: too deep |
| OP-02, 14 mm curtain | STO | 0.6 | 0.171 | 0.6106 | 1250.59 | 1849.71 | 114.833 | no: too slow |
| OP-02, 14 mm curtain | STO | 1 | 0.171 | 0.9094 | 1728.57 | 1849.71 | 93.7 | no: too slow |
| OP-02, 14 mm curtain | STO | 1.3 | 0.171 | 1.1651 | 2137.68 | 1849.71 | 86.7885 | no: too deep |
| OP-02, 14 mm curtain | STO | 1.6 | 0.171 | 1.413 | 2534.4 | 1849.71 | 82.75 | no: too deep |
| OP-02, 14 mm curtain | SS1 | 0.6 | 0.171 | 0.4336 | 967.323 | 1849.71 | 114.833 | no: too slow |
| OP-02, 14 mm curtain | SS1 | 1 | 0.171 | 0.6694 | 1344.67 | 1849.71 | 93.7 | no: too slow |
| OP-02, 14 mm curtain | SS1 | 1.3 | 0.171 | 0.8512 | 1635.58 | 1849.71 | 86.7885 | YES |
| OP-02, 14 mm curtain | SS1 | 1.6 | 0.171 | 1.0397 | 1937.1 | 1849.71 | 82.75 | no: too deep |
| Two options work. OP-01 is chosen: it has enough margin, costs \$1,440 less than OP-02, and the coarser beams are less likely to trip on airborne lint (judgment). |   |   |   |   |   |   |   |   |
| OP-03 (laser scanner) is not considered: it is Type 3 and PES-114 5.5 requires Type 4 for access detection. |   |   |   |   |   |   |   |   |
| The SX-40 card is essential. With the STO-only card no quoted device works at a speed the plant can run. |   |   |   |   |   |   |   |   |

**Sheet: 3 Round trip**

| 3  Round trip to each dryer |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Time = 58 s fixed + 2 x travel. Travel = d/v + v/a, or 2 x root(d/a) when the move is too short to reach speed v. Limit 90 s. |   |   |   |   |   |   |
| Speed (m/s) | Distance (m) | 1.6 | 1.3 | 1.1388 | 1 | 0.6 |
| D1 | 2.8 | 65.4833 | 65.5577 | 65.7644 | 66.1 | 68.8333 |
| D2 | 2.8 | 65.4833 | 65.5577 | 65.7644 | 66.1 | 68.8333 |
| D3 | 5.56 | 68.95 | 69.8038 | 70.6115 | 71.62 | 78.0333 |
| D4 | 8.32 | 72.4 | 74.05 | 75.4587 | 77.14 | 87.2333 |
| D5 | 11.08 | 75.85 | 78.2962 | 80.3058 | 82.66 | 96.4333 |
| D6 | 13.84 | 79.3 | 82.5423 | 85.1529 | 88.18 | 105.633 |
| D7 | 16.6 | 82.75 | 86.7885 | 90 | 93.7 | 114.833 |
| The third speed column is the slowest speed that still makes 90 s to D7, solved from d/v + v/a = 16 s. Shaded cells miss the 90 s limit. |   |   |   |   |   |   |
| So the usable window is about 1.14 m/s (throughput) to 1.41 m/s (aisle, sheet 2). 1.3 m/s sits inside it and was tested at Tulsa. |   |   |   |   |   |   |
| Distances are dryer centers less the pick position at X = 5,800 (FD section 2). Rework stops are already allowed for in the 90 s (IDS section 1). |   |   |   |   |   |   |

**Sheet: 4 Ends and aisle**

| 4  End clearance at C-7, buffers and aisle |   |   |   |
|---|---|---|---|
| PES-114 4.2, 4.3, 4.4, 4.5 |   |   |   |
| West end, as submitted |   |   |   |
| Item | Value | Unit | Source or method |
| East face of C-7 with encasement | 1156.2 | mm | Plant data Rev 2. A-114 and M-103 show bare steel |
| Clearance claimed on M-103 | 520 | mm | Bare steel to the FREE buffer face |
| Clearance, bare steel, buffer compressed | 445 | mm | Fails even without the encasement |
| Actual clearance, buffer compressed | 368.8 | mm |   |
| Result | DOES NOT MEET |   | PES-114 4.2. Encasement is 2,134 mm high, so it counts over the full 2,000 mm |
| West end, required position of the free buffer face |   |   |   |
| Item | Value | Unit | Source or method |
| Not less than | 1731.2 | mm | 500 mm clear with buffer compressed |
| Not more than | 1750 | mm | 50 mm travel kept at D1 |
| Selected | 1740 | mm |   |
| Move east from Rev C | 140 | mm | Rails, gauge and length do not change |
| Clearance with buffer compressed | 508.8 | mm |   |
| Result, PES-114 4.2 | MEETS |   |   |
| Travel kept at D1 | 60 | mm |   |
| Result, PES-114 4.4 | MEETS |   |   |
| Limit switch trips before contact by | 20 | mm | Must stay positive |
| Field check before the embed drawing is issued: tape from east face of C-7 concrete to west side of D1 |   |   |   |
| Item | Value | Unit | Source or method |
| Expected | 643.8 | mm | 25-3/8 in |
| Smallest reading that allows X = 1,740 | 635 | mm | 25 in. Below this, do not issue the drawing |
| Smallest reading with any stop position | 625 | mm | 24-5/8 in, stop at X = 1,750. Below this the buffers must change to a shorter stroke |
| East end and buffers |   |   |   |
| Item | Value | Unit | Source or method |
| East clearance, buffer compressed | 925 | mm | M-103 shows 1,000 to the free face |
| Result | MEETS |   |   |
| Kinetic energy, loaded, 1.6 m/s | 4352 | J | PES-114 4.3 |
| Buffer capacity per end | 5200 | J |   |
| Result | MEETS |   |   |
| Kinetic energy, loaded, 1.3 m/s | 2873 | J |   |
| Aisle L3-S, rack posts to nearest obstruction |   |   |   |
| Item | Value | Unit | Source or method |
| As submitted, bollards | 3450.11 | mm | Meets 3,200 |
| With 1,800 bay, bollards | 3250.11 | mm |   |
| Result | MEETS |   | PES-114 4.5 |
| Same, in inches | 127.957 | in | 126 in required |
| At MCP-3 | 3700.11 | mm | Also the working depth in front of the panel (1,067 needed, 9.3) |
| At G1 and G3 with the leaf open square | 3300.11 | mm | Still above 3,200 |

**Sheet: 5 Reach distances**

| 5  Reaching over guards, ISO 13857:2019 Table 2 (high risk) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Between table values the safer value is used, not an interpolated one. Everything below the top of the moving part counts as hazard, so the largest value up to that height governs. |   |   |   |   |   |   |   |   |   |   |
| Lint walk, reaching over the 42 in guardrail |   |   |   |   |   |   |   |   |   |   |
| Grating above floor | 2997.2 | mm |   |   |   |   |   |   |   |   |
| Guardrail height above grating | 1066.8 | mm |   |   |   |   |   |   |   |   |
| Raised carriage, top above grating | 1052.8 | mm | 4,050 less 2,997 |   |   |   |   |   |   |   |
| Mast top above grating | 1422.8 | mm | 4,420 less 2,997. Passes on every trip |   |   |   |   |   |   |   |
| Horizontal distance, guardrail to shuttle | 351.6 | mm | 4 in plus 250 mm |   |   |   |   |   |   |   |
| Distance needed with the guardrail | 1500 | mm | Table column 1,000 (rail is 1,067) |   |   |   |   |   |   |   |
| Result | DOES NOT MEET |   |   |   |   |   |   |   |   |   |
| Distance needed with a 2,000 panel above grating | 500 | mm | Mast top lies between 1,400 and 1,600, so the 1,600 row counts. 2,000 is not enough |   |   |   |   |   |   |   |
| Distance needed with a 2,200 panel above grating | 0 | mm | Selected height. Standard fence panel |   |   |   |   |   |   |   |
| Result | MEETS |   | Also meets reach-through: 40 x 40 mesh needs 200 mm |   |   |   |   |   |   |   |
| Infill panels on the dryer line (2,200 high), from the floor on the north side |   |   |   |   |   |   |   |   |   |   |
| Distance, panel to shuttle | 250 | mm | Panels stand at Y = 0, shuttle envelope at Y = -250 (M-101 note 1) |   |   |   |   |   |   |   |
| Distance needed, 2,200 panel | 400 | mm |   |   |   |   |   |   |   |   |
| Result | DOES NOT MEET |   |   |   |   |   |   |   |   |   |
| Distance needed, 2,400 panel (OP-17 height) | 300 | mm | Still not enough |   |   |   |   |   |   |   |
| Distance needed, 2,500 panel | 100 | mm | Selected height |   |   |   |   |   |   |   |
| Result | MEETS |   |   |   |   |   |   |   |   |   |
| Length of panel to raise | 5000 | mm | M-101 DXF: west end 1,400, two press gaps of 300, five dryer gaps of 360, east end 1,200 |   |   |   |   |   |   |   |
| South fence (2,200 high), from the aisle floor |   |   |   |   |   |   |   |   |   |   |
| Distance needed, 2,200 fence | 400 | mm |   |   |   |   |   |   |   |   |
| Result, 900 provided | MEETS |   | No change needed. OP-17 (2,400 fence) is not required |   |   |   |   |   |   |   |
| ISO 13857:2019 Table 2, horizontal distance c (mm) |   |   |   |   |   |   |   |   |   |   |
| Height of hazard a (mm), down; guard height b (mm), across | 1000 | 1200 | 1400 | 1600 | 1800 | 2000 | 2200 | 2400 | 2500 | 2700 |
| 0 | 1100 | 500 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 200 | 1200 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 400 | 1400 | 1200 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 600 | 1400 | 1300 | 800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 800 | 1500 | 1300 | 900 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1000 | 1500 | 1400 | 1000 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1200 | 1500 | 1400 | 1100 | 900 | 700 | 0 | 0 | 0 | 0 | 0 |
| 1400 | 1500 | 1400 | 1100 | 900 | 800 | 0 | 0 | 0 | 0 | 0 |
| 1600 | 1500 | 1400 | 1100 | 900 | 800 | 500 | 0 | 0 | 0 | 0 |
| 1800 | 1500 | 1400 | 1100 | 900 | 800 | 600 | 0 | 0 | 0 | 0 |
| 2000 | 1400 | 1300 | 1100 | 900 | 800 | 600 | 400 | 0 | 0 | 0 |
| 2200 | 1300 | 1200 | 1000 | 900 | 800 | 600 | 400 | 300 | 0 | 0 |
| 2400 | 1100 | 1000 | 900 | 800 | 700 | 600 | 400 | 300 | 100 | 0 |
| 2600 | 900 | 800 | 700 | 600 | 600 | 500 | 400 | 300 | 100 | 0 |
| 2700 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Sheet: 6 Gates**

| 6  Gates: can a person reach the shuttle before it stops? |   |   |   |
|---|---|---|---|
| PES-114 5.3 and 5.6; ISO 13855:2010 applied to an interlocked gate without guard locking. S = K (t1 + t2). |   |   |   |
| Gates G1, G2, G3 and press gate PG-1 |   |   |   |
| Item | Value | Unit | Source or method |
| t1, gate switch to drive | 0.145 | s | Switch + SI-06 + network + SC-1 + card |
| Distance needed as submitted (1.6 m/s, STO, loaded) | 2492.8 | mm | No calculation was submitted (SC sheet Safety distance, row 13) |
| Provided at G1 and G3 | 900 | mm |   |
| Result, G1 and G3 | DOES NOT MEET |   |   |
| Provided at G2 | 1200 | mm | East fence to envelope at D7 (X = 23,600) |
| Result, G2 | DOES NOT MEET |   |   |
| Distance needed with SX-40 at 1.3 m/s | 1593.98 | mm | Still more than 900 or 1,200, so the faster stop alone does not fix the gates |
| Time to walk 900 mm | 0.5625 | s |   |
| Time to stop from gate opening, as submitted | 1.558 | s |   |
| Press gate PG-1 to shuttle | 5250 | mm | Far enough away: locking not needed at PG-1 (response assumed equal to GS-1) |
| Result, PG-1 | MEETS |   |   |

**Sheet: 7 Hoist and pin**

| 7  Raised carriage: SF-5 and lock pin |   |   |   |
|---|---|---|---|
| PES-114 6.1, 6.2, 7.2, 7.3; ISO 13849-1:2015 |   |   |   |
| SF-5 as submitted |   |   |   |
| Item | Value | Unit | Source or method |
| Hoist brake operations per year | 477957 | 1/yr | Two hoist moves per press cycle. Submittal uses 500,000 |
| B10d, brake and relay | 10000000 | cycles | SC, Performance level, row 13 |
| MTTFd before the 100-year cap | 200 | yr | Agrees with submittal (200 yr) |
| PFHd claimed (Category 3) | 0 | 1/h | Needs two channels. E-402 shows one of each: output DO-3, relay KBR-2, wire, coil, brake |
| PFHd for what is drawn (Category 1 at best) | 0 | 1/h | Generous: DO-3 is a standard drive output, not a well-tried safety part. EN-2 sees a fall but nothing else can stop it |
| Result | DOES NOT MEET |   | Highest level reached is PL c; PL d required. One fault drops the carriage |
| SF-5 with OP-08 (second brake on cross-shaft) and SX-40 (SBC, brake test) |   |   |   |
| Item | Value | Unit | Source or method |
| Brakes, Category 3, DCavg 90 % by brake test | 0 | 1/h | Each brake proved separately at start of shift and at least every 24 h. Second brake assumed to have the same B10d |
| Logic and network | 0 | 1/h | SC, Performance level, row 6 |
| Drive STO | 0 | 1/h | SC, Performance level, row 7 |
| Total | 0 | 1/h |   |
| Result | MEETS |   | PL d. Holds even at DCavg 60 % (1.01E-07) |
| Second brake holds alone | 1687.5 | kg | OP-08: 125 % of loaded carriage |
| Lock pin |   |   |   |
| Item | Value | Unit | Source or method |
| Greatest load the pin can be required to hold | 13.2435 | kN | Loaded carriage. FD section 8 says it may have to be pinned with a cake on it. The chains cannot be counted |
| Rating required | 19.8652 | kN | PES-114 7.2 |
| HLP-1, 10 kN | DOES NOT MEET |   |   |
| OP-09 pin | 16 | kN | DS, Quoted options |
| OP-09, 16 kN | DOES NOT MEET |   | Not enough, loaded or empty |
| OP-10, 25 kN | MEETS |   | Selected. 32 mm hole in mast and carriage, so it must be on the drawing before plate is cut |
| OP-09 check with the carriage empty | 18.2466 | kN | Above 16 kN, so removing the cake first does not help |

**Sheet: 8 Panel and air**

| 8  Panel short-circuit rating and stored air |   |   |   |
|---|---|---|---|
| PES-114 8.1 and 9.1; UL 508A Supplement SB |   |   |   |
| MCP-3 power circuit components (kA at 480 V). The panel rating is the lowest of these |   |   |   |
| Item | Value | Unit | Source or method |
| CB-M, main breaker | 65 | kA | Interrupting rating. Not marked current-limiting, so it cannot raise the block behind it |
| PDB-1, distribution block | 10 | kA | Default value, no tested combination |
| VFD-1 with Class J | 100 | kA | DS, MCP-3 power |
| VFD-2 with Class J | 100 | kA | DS, MCP-3 power |
| KM-1, KM-2 with Class CC | 100 | kA | DS, MCP-3 power |
| OL-3 with Class CC | 100 | kA | DS, MCP-3 power |
| Panel rating as submitted | 10 | kA | Nameplate says 65 kA, which is the main breaker alone |
| Fault current available | 37.6 | kA |   |
| Result | DOES NOT MEET |   |   |
| OP-11 fused block, Class J | 100 | kA | DS, Quoted options |
| Panel rating with OP-11 | 65 | kA | Provided DS-1 is also rated at least 37.6 kA. DS-1 is missing from the component list and must be added |
| Result | MEETS |   |   |
| Air trapped in belt tension cylinders CY-1 and CY-2 after SOV-1 dumps |   |   |   |
| Item | Value | Unit | Source or method |
| Force held by each cylinder | 1719.41 | N | CV-1 and CV-2 hold full pressure. PI-1 is upstream and reads zero |
| Same, in pounds | 386.539 | lbf |   |

… (4 more sheets in the original file: 9 Energy isolation, 10 Options and cost, Checked and assumed, Stop data)
