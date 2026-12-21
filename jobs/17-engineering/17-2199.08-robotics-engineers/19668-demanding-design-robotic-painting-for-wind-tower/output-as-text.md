# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PH2\_robot\_design\_report.docx

[Open the file](output/PH2_robot_design_report.docx) · Word document, 233 KB

To: Marilyn Murray, for Henry Bergstrom. From: Noah Hill. 16 July 2026

#### 1. The design and the five points

**One robot serves both bays.** A PX-33 runs on a 69 m rail along the east side of the hall and passes between the bays through the east leaf of the divider. It sprays all three coats on all nine section types. Paint is mixed on the rail carriage, beside the gun. High voltage is used on the topcoat only. The hall runs at 30 °C in place of 20 °C. Stripe coats and touch-up stay with brushes. Each crew is three people.

**Four of the five points hold. The fourth does not: the number is 12 positions, not 16.**

| **Point**                        | **Asked**                         | **Design delivers**                                                                                                              | **Holds?**                |
|----------------------------------|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| 1\. Sections in 2027, two bays   | 900                               | **922** possible in 2027 after start-up, so the 900 are painted. 931 in a normal year.                                           | Yes                       |
| 2\. Air permit unchanged         | 52.5 tons of VOC in any 12 months | **51.6 tons** at the highest, over calendar 2027. 51.1 in a normal year. No modification, but 30 days' notice to the Department. | Yes, narrowly             |
| 3\. Spray paint cost per section | 30% lower                         | **32% lower**: \$3,550 to \$2,413 on the average 2027 section.                                                                   | Yes                       |
| 4\. Positions released           | 16 of 24                          | **12**. Eight go in February 2027, four in October 2027.                                                                         | **No**                    |
| 5\. Capital, with contingency    | \$2.6 million at most             | **\$2,538,740**. Site work outside the quotation is not in it (section 5).                                                       | Yes, for the quoted scope |

**Why 16 fails.** It leaves two people on shift. Site rules need one attendant at the control station whenever the robot sprays, and two people for every hand job. With two, one bay stops whenever the other is sprayed. The hall then paints 886 sections in a normal year, and one absence stops both bays.

**Margins are thin on points 1 and 2.** The paint results come from a laboratory and the 30 °C drying times from data sheets. I ask the committee to approve the money on July 30 on condition that the tests in section 7 pass. The order must then be placed by Friday, August 28 to make the December shutdown. Net saving is \$2,080,000 a year at full release and payback is 1.2 years.

#### 2. Reasons for the main choices

##### One robot, not two

The robot sprays an average section in 1.7 hours out of a 13.4-hour bay cycle. Drying and hand work fill the rest. With one robot a bay waits 10 minutes per section in all for the robot, including its moves between bays. Removing that wait would gain about 12 sections a year. A second robot would add \$901,370 to the request and take it to \$3,440,110.

##### PX-33 on the Division 1 rail, east side

The whole hall is spray area, so equipment in it needs a Class I Division 1 listing. That rules out the GX-40, which has no listing, and the quoted TL-20 rail, which is Division 2. The TL-20X rail is listed. The rail fits only on the east strip; the west strip is 800 mm wide and the rail base is 1,200 mm. From there the smallest diameter, 2,960 mm, needs 2,903 mm of reach on coats 1 and 2, and 2,948 mm on the topcoat, where the gun stands closer. The largest, 4,600 mm, needs 2,191 and 2,233 mm. The PX-33 has 3,250 mm, so 302 mm is in hand at the worst. The PX-26 falls 127 mm short even on the 500 mm riser. No riser is needed.

(picture)

*Figure 1. Cross-section: largest and smallest diameters. Dimensions in mm*

##### Paint mixed on the carriage

From the kitchen, 78 m of hose holds mixed paint, and 5.9 L is lost at each of three flushes per section. With the CM-3 module the loss is 0.6 L. It also answers the gelled hoses of August 2024: no batch of midcoat stands in a pot or a long hose, so the 40-minute pot life at 30 °C does not matter to the robot.

##### High voltage on the topcoat only

The zinc tripped the generator in the trial and gave no panel. The midcoat worked only with 15% thinner, and the permit counts all thinner as emitted. The better transfer does not make up for it. The topcoat sprays as supplied and transfers 86% at the chosen flow, against 75% at best without voltage.

(picture)

*Figure 2. VOC for the 2027 plan, by the permit method*

##### Hall at 30 °C

Drying is most of the cycle. At 20 °C it takes 12.5 hours and the hall could paint 663 sections a year at most, even if no bay ever waited. At 25 °C the ceiling is 815. At 30 °C drying takes 6.5 hours. The log shows that bay hours at 20 °C match the data-sheet drying times to within minutes, so I have used the data sheets at 30 °C.

##### Film targets and settings

Quality accepts each coat to ISO 19840: mean at or above nominal, fewer than 20% of readings below nominal, none below 80% of it. Aiming at nominal would fail. The targets below should pass all but about 1% of coats. Painters now average 82, 207 and 79 µm; most of the paint saving comes from the robot's smaller scatter and better transfer. The zinc also has to fill the blast profile. ISO 19840 takes 25 µm off readings on this profile, so the robot must lay 94 µm to be read as 69. The log supports this.

| **Setting**                     | **Coat 1, zinc**  | **Coat 2, midcoat** | **Coat 3, topcoat** |
|---------------------------------|-------------------|---------------------|---------------------|
| High voltage, thinner           | Off, none         | Off, none           | 70 kV, none         |
| Flow; stand-off                 | 1.6 L/min; 350 mm | 2.8 L/min; 350 mm   | 1.6 L/min; 300 mm   |
| Transfer efficiency, from trial | 75%               | 76%                 | 86%                 |
| Target film; nominal, µm        | 69; 60            | 183; 160            | 67; 60              |
| Gun speed, all types, m/s       | 0.69 to 0.85      | 0.71 to 0.85        | 1.06 to 1.30        |
| Index step, degrees (limit 8)   | 4.9 to 6.4        | 5.5 to 7.1          | 4.9 to 6.4          |
| Spray time per section, min     | 30 to 46          | 26 to 41            | 21 to 31            |

The gun travels along the section and the rotator indexes between strokes. Turning the section continuously would not work: at 0.8 rpm the shell moves at under 0.2 m/s. The strokes close up towards the narrow end, so gun speed rises to match. That keeps the film even at both ends, where Adaeze Richards will measure it. All 27 sets of settings are in the workbook, sheet Settings.

#### 3. How it runs with people in the hall

Robot and people never share a working bay. Anyone who enters first locks off the drives, with the robot parked in the scanned zone by the divider. The robot crosses to the other bay only when neither bay is spraying and that zone is clear.

| **Step**                                  | **Time**            | **Who**              | **Bay and air**             |
|-------------------------------------------|---------------------|----------------------|-----------------------------|
| Set in, earth, clean, mask, stripe coat 1 | 2 h                 | Pair                 | Fresh air, robot locked off |
| Robot sprays; purge                       | Spray time + 15 min | Attendant at station | Empty, fresh air            |
| Dry to midcoat                            | 1 h                 | Nobody               | Locked, dry mode            |
| Stripe coat 2, brush                      | 30 min              | Pair                 | Fresh air, robot locked off |
| Robot sprays; purge                       | Spray time + 15 min | Attendant at station | Empty, fresh air            |
| Dry to topcoat                            | 2 h 30              | Nobody               | Locked, dry mode            |
| Robot sprays; purge                       | Spray time + 15 min | Attendant at station | Empty, fresh air            |
| Dry to handle                             | 3 h                 | Nobody               | Locked, dry mode            |
| Film check, touch-up, unmask, take out    | 1 h 15              | Pair                 | Fresh air, robot locked off |

(picture)

*Figure 3. A typical run with three people on shift, from the workbook simulation*

- **Three on shift is the smallest crew that works.** The pair works in one bay while the attendant watches the robot in the other. Four on shift gives two pairs and 965 sections a year. The fourth stays until the start-up backlog is gone.

- **Divider.** Down whenever one bay sprays and the other has people in it. Only the east leaf opens, and only to pass the robot.

- **Working at 30 °C.** Hand work adds up to 3 h 45 per section. EHS should set the heat-stress limits before start-up. Midcoat for brushing is mixed in pots of 2 L or less and thrown away at the end of the step.

- **Robot down.** Both bays lose their sprayer. Keep two hand pumps and the air-fed hoods. Three people can spray one bay by hand, two sprayers and a pot man, with that bay at 20 °C. The supplier should hold critical spares under the service agreement.

- **Fire.** The zinc and topcoat flash at 27 and 28 °C, below hall temperature. Everything in the hall must be Division 1, spraying must stop if the exhaust fails, and the drums stay closed.

#### 4. What I turned down, and why

| **Who asked**    | **What**                                       | **Answer**                                                                                                                                                                    |
|------------------|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lawrence Griffin | A robot in each bay                            | No. The waiting he fears costs about 12 sections a year. The second robot costs \$901,370 and breaks point 5.                                                                 |
| Lawrence Griffin | Leave the hall at 20 °C                        | No. 663 sections a year at most. His reason was batch mixing, and the robot does not batch.                                                                                   |
| Lawrence Griffin | Brushing stays                                 | Yes, unchanged.                                                                                                                                                               |
| Orrin & Delmar   | High voltage on the midcoat                    | No. 58.9 tons a year against a limit of 52.5.                                                                                                                                 |
| Orrin & Delmar   | Paint mixed in the kitchen                     | No. 66.9 tons a year. The proportioner stays there but feeds unmixed components.                                                                                              |
| Orrin & Delmar   | TL-20 rail                                     | No. Division 2 only.                                                                                                                                                          |
| Orrin & Delmar   | "About 40%" less paint                         | Not supported. The design mixes 31% less. They give no guarantee.                                                                                                             |
| Henry Bergstrom  | 16 positions                                   | No. 12, for the reason in section 1. A faster zinc flow would lift two people to about 900 on paper, but it spends most of the permit margin and leaves no cover for absence. |
| Adaeze Richards  | Same inspection; qualification before shipping | Yes, both. See section 6.                                                                                                                                                     |

#### 5. Cost and payback

| **Capital**                           | **\$**        | **Annual saving at the 2027 plan**  | **\$**        |
|---------------------------------------|---------------|-------------------------------------|---------------|
| Robot PX-33                           | 318,000       | Spray paint and thinner             | 1,023,225     |
| Rail TL-20X, 69 m                     | 648,600       | Cleaner                             | 2,078         |
| Applicator EX-2                       | 56,000        | Waste disposal                      | 8,715         |
| High voltage generator, earth monitor | 38,000        | Gas, warmer hall                    | −48,105       |
| Proportioner K-3                      | 142,000       | 12 positions at \$96,500            | 1,158,000     |
| Mix module CM-3                       | 74,000        | Service agreement                   | −64,000       |
| Servo index drives, two               | 128,000       | **Net annual saving**               | **2,079,912** |
| Cell safety                           | 118,000       | **Simple payback, years**           | **1.2**       |
| Controls, software, engineering       | 385,000       |                                     |               |
| Installation and commissioning        | 210,000       | If no position were released, years | 2.8           |
| Training and first spares             | 62,000        | If only the first eight go, years   | 1.5           |
| Divider leaf drive and interlock      | 28,000        |                                     |               |
| **Supplier scope**                    | **2,207,600** |                                     |               |
| Contingency, 15%                      | 331,140       |                                     |               |
| **Capital request**                   | **2,538,740** |                                     |               |

These follow FIN-CR-11: quoted prices, 15% on the whole supplier scope, whole positions only, no margin on extra volume. The saving is against hand spraying the same 900 sections at today's unit use. In 2027 itself the released positions are worth about \$790,000, because they go in two stages.

**Not in the \$2,538,740:** building work, the shaped seal where the divider leaf closes over the rail, compressed air and power to the cell, and test panels and paint. The supplier excludes them and no price is on file. The room under \$2.6 million is \$61,260. Plant Engineering should price them before July 30. If they come to more than that, point 5 fails on total project cost.

#### 6. How and when it goes in

| **Date**                 | **What**                                                                                                          |
|--------------------------|-------------------------------------------------------------------------------------------------------------------|
| July 30                  | Committee approves, on condition that section 7 passes                                                            |
| August 3 to 26           | Tests and checks in section 7. Decision on August 26                                                              |
| By August 28, 2026       | Order placed. 16 weeks to site is December 18. The quotation runs to September 30                                 |
| September 2026           | Notice to the Department (permit condition 28.1). Latest date November 18                                         |
| December 19 to 31        | Installation: 12 working days, both bays empty, no work on December 25. January 2 and 3 spare                     |
| January 4 to 22, 2027    | Bay 1 commissioned. One HT-98 and one HT-118 section qualified, Quality as witness. Bay 2 sprays by hand at 20 °C |
| January 25 to February 5 | Bay 2 commissioned. Bay 1 runs on the robot                                                                       |
| February 8               | Both bays on the robot at 30 °C. Eight positions released, four people on shift                                   |
| October 4                | Last four positions released, if four weeks in September with three on shift have kept to plan                    |

**Start-up costs output.** The hall falls up to 29 sections behind plan by early February and catches up in the week of July 19. Thuy Sims should hold that many painted sections as stock or move first-quarter releases. If the order slips past August 28, installation misses the shutdown and needs 12 working days with both bays empty in production.

**Qualification.** I propose 98-4 and 118-4: the smallest diameter and the largest area. After that, Quality measures the first section of each of the other seven types at both ends before it ships.

**Permit ceiling.** At 51.5 kg a section the permit allows 924 sections in 12 months. That is close to the hall's own limit of 931, so volume above the 2027 plan needs a permit modification, and the last one took 14 months. EHS should check the rolling total monthly from January.

#### 7. What must be proven before the order

| **Test**                                                                                                                                                                                                                                 | **Pass**                                                                                                 | **If it fails**                                                                                                                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Repeat spray trial** at Orrin & Delmar with the design settings and paint at 30 °C. Zinc on blasted Medium (G) steel; midcoat over zinc; topcoat at 70 kV over cured zinc and midcoat. The May trial used smooth, bare steel at 23 °C. | Transfer at least 74% zinc, 75% midcoat, 85% topcoat. Film on target, scatter no worse than 8%, no runs. | Slow the midcoat to 2.0 L/min, which buys 0.6 tons and costs 15 sections a year. If high voltage does not work over cured epoxy, VOC is 53.0 tons and point 2 fails. |
| **Drying at 30 °C.** One section in bay 1, hand-sprayed with 20 L midcoat batches, steel temperature logged.                                                                                                                             | Steel averages 29.5 °C or more (909 sections a year). Each coat ready in 1 h, 2 h 30 and 3 h.            | At 29 °C the fourth person has to stay: 921 sections a year, and only eight positions go. At 28 °C even four people paint 890, and point 1 fails.                    |
| **Reach and clearance study** by the supplier, with the real gun, hose and carriage, on 98-4 and on the door frame, lugs and louvre of 118-1.                                                                                            | Every stroke reached with no contact and 500 mm kept to the columns.                                     | Move the rail 50 mm west, to the 150 mm limit, or add a riser.                                                                                                       |
| **Division 1 listings in writing** for the robot, rail, gun, high voltage generator, index drives and leaf drive. The quotation is silent on the last four.                                                                              | A certificate for each item in the hall, or its position outside.                                        | No order.                                                                                                                                                            |
| **Site work priced**, and the supplier's commissioning length confirmed.                                                                                                                                                                 | \$61,260 or less. Five weeks for both bays.                                                              | Go back to the committee with the total.                                                                                                                             |

#### 8. Assumptions that matter most

- Stoppages stay at last year's 1,015 bay-hours. Pump repacks go and robot faults arrive. The design has 414 bay-hours a year in hand beyond that.

- Today's use is from the booth log: 604 sections, four VOID lines left out. By the permit method it gives 48.9 tons, the figure Gregory Chavez reports.

- Permit margin is 1.4 tons in a normal year. A loss of 2.9% in transfer efficiency across all coats would use it up.

- July to December 2026 is painted at the January to June rate. Start-up weeks, line-fill time and robot transfer time are my estimates.

The full list is in the workbook, sheet Assumptions. Layout, reach and dimensions are on the general arrangement drawing.

## PH2\_robot\_general\_arrangement.dxf

[Open the file](output/PH2_robot_general_arrangement.dxf) · CAD drawing (DXF), 229 KB

```
Drawing with 287 objects on the layers 0, Defpoints, A-WALL, A-COLS, A-DIVIDER, A-DOOR, C-TRENCH, M-ROTATOR, M-CENTRE, M-SECTION-ENV, A-DIMS, A-TEXT, A-TITLE, R-RAIL, R-ROBOT, R-ROBOT-ALT, R-REACH, R-ZONE, R-DIMS, R-TEXT, R-SECTION, R-SECTION-ALT, VP, SHEET
Text in the drawing:
BAY 1
BAY 2
HEADSTOCK
HEADSTOCK
TAILSTOCK
TAILSTOCK
EXHAUST TRENCH
EXHAUST TRENCH
DOOR 1
DOOR 2
WEST WALL
EAST WALL
118-2: OD 4,600, length 20,800
98-4 (dashed): OD 3,540 to 2,960, length 28,400
118-5, longest: OD 3,700 to 3,060, length 29,600
1 ROBOT PX-33, EX-2 APPLICATOR, CM-3 MIX MODULE ON CARRIAGE
2 RAIL TL-20X, 23 LENGTHS OF 3 m
3 EAST LEAF: POWERED, INTERLOCKED. OPENS ONLY TO PASS THE ROBOT. SHAPED SEAL OVER RAIL
4 PARKING AND TRANSFER ZONE, SCANNED. PARK POSITIONS x 35,600 AND x 38,400
5 INDEX DRIVES, BOTH HEADSTOCKS
WEST LEAF, KEPT DOWN
A
A
B
B
SUPPLY PLENUM, FILTER CEILING
TRENCH
TRENCH
REACH R3,250 TO WRIST
OD 4,600
118-2
COATS 1 AND 2
NEEDS 2,191, HAS 3,250: 1,059 IN HAND
ROTATOR AXIS
FLOOR +0
SUPPLY PLENUM, FILTER CEILING
TRENCH
TRENCH
REACH R3,250 TO WRIST
OD 2,960
98-4 TOP END
COATS 1 AND 2
NEEDS 2,903, HAS 3,250: 347 IN HAND
ROTATOR AXIS
FLOOR +0
```

## PH2\_robot\_general\_arrangement.pdf

[Open the file](output/PH2_robot_general_arrangement.pdf) · PDF, 643 KB

1 drawn or scanned page (643 KB).

## PH2\_robot\_process\_workbook.xlsx

[Open the file](output/PH2_robot_process_workbook.xlsx) · Excel workbook, 3.1 MB

**Sheet: Summary**

| PH2 robotic exterior painting: summary |   |   |   |   |
|---|---|---|---|---|
| Change the yellow cells on the Inputs sheet and the answers move. Only the re-run table lower down holds pasted values. |   |   |   |   |
| Point put to the capital committee | Asked | Design delivers | Holds? | In plain words |
| 1. Sections in 2027 from two bays | 900 | 922 | Yes | Capacity of 2027 with start-up. In a normal year 931. Furthest behind plan: 29 sections, in the first weeks. |
| 2. No change to the air permit: VOC, tons, highest 12 months | 52.5 | 51.5851 | Yes | A normal year of the plan is 51.1 tons. 2027 is higher because some sections are still sprayed by hand. The permit allows 924 sections a year. Needs 30 days' notice, not a modification. |
| 3. Spray paint cost per section, reduction | 0.3 | 0.3202 | Yes | From \$3,550 to \$2,413 per average section. |
| 4. Paint hall positions released | 16 | 12 | No | With 2 on shift the hall paints 886 sections a year. The design needs 3. |
| 5. Capital request with contingency, \$ | 2600000 | 2538740 | Yes | Site work outside the quotation is not included. Margin \$61,260. |
| Other results |   |   |   |   |
| Net annual saving, \$ | 2,079,911.84 |   |   |   |
| Simple payback, years | 1.2 |   |   |   |
| Robot spray time per section, h | 1.6812 |   |   |   |
| Cycle per section with waiting, h | 13.3669 |   |   |   |
| Chance that a section has a failed coat | 0.018 |   |   |   |
| Rail length, m | 69 |   |   |   |
| Reach in hand, worst case, mm | 301.882 |   |   |   |
| VOC 2027 calendar year, tons | 51.5851 |   |   |   |
| Capacity with the crew used until the last release | 965 |   |   |   |
| Checks passed, of 7 | 7 |   |   |   |
| What moves the answers: the workbook re-run with one input changed (pasted values, not live) |   |   |   |   |
| Input changed | Sections a year, design crew / 16 released | VOC tons, normal year | Paint cost cut | Reading |
| None: the design | 931 / 886 | 51.1 | 0.3202 |   |
| Hall at 20 °C | 647 / 629 | 51.1 | 0.3202 | Lawrence Griffin's request |
| Steel 0.5 °C colder than the hall | 909 / 865 | 51.1 | 0.3202 | The least the drying test may show. Four on shift: 946 |
| Steel 1 °C colder than the hall | 888 / 850 | 51.1 | 0.3202 | Four on shift: 921. Then only 8 positions can go |
| Steel 2 °C colder than the hall | 854 / 821 | 51.1 | 0.3202 | Four on shift: 890. The plan is missed |
| Midcoat high voltage on, 1.8 L/min, 15% thinner | 912 / 870 | 58.89 | 0.3407 | O&amp;D's proposal for the midcoat. Breaks the permit |
| Paint mixed in the kitchen only (no CM-3) | 931 / 886 | 66.91 | 0.2568 | O&amp;D's paint supply. Breaks the permit |
| Topcoat high voltage off, 1.4 L/min | 888 / 841 | 53.01 | 0.2937 | If high voltage fails over cured epoxy. Breaks the permit |
| Midcoat flow 2.0 instead of 2.8 L/min | 916 / 874 | 50.48 | 0.3292 | A way back if efficiency falls short: buys permit margin with hall hours |
| Zinc flow 2.2 instead of 1.6 L/min | 942 / 908 | 51.86 | 0.3096 | Two on shift would pass 900 on paper, with the permit margin almost gone in 2027 and nobody to cover an absence |
| Fastest tested flow on every coat | 962 / 926 | 55.66 | 0.2559 | Two on shift would make the plan, but the permit is broken |
| Film targets at 65 / 173 / 64 µm | 355 / 338 | 48.85 | 0.3522 | Cheaper paint, but 3 sections in 4 would fail a coat and the rework eats the hours |
| Sheets |   |   |   |   |
| Inputs | every figure you can change |   |   |   |
| Settings | 27 lines to program from |   |   |   |
| Film, Trial | film targets and transfer efficiency |   |   |   |
| Paint\_VOC | paint, permit and paint cost |   |   |   |
| Cycle, Sim\_design, Sim\_rampup, Sim\_16out, Sequence | hall capacity |   |   |   |
| Crew, Year\_2027 | people, start-up and rolling VOC |   |   |   |
| Reach | layout and reach, same coordinates as the drawing |   |   |   |
| Cost | capital, saving, payback |   |   |   |
| Baseline, Log | today, from the booth log |   |   |   |
| Assumptions | assumptions and checks |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells with blue text can be changed. Grey-blue bars are group headings. Each input shows where it came from; "Assumed" marks a figure nobody gave. |   |   |   |   |   |
| Item | Value | Unit |   |   | Source or reason |
| Plan year |   |   |   |   |   |
| Towers HT-98 | 95 | towers |   |   | Section schedule issue C, 2027 plan |
| Towers HT-118 | 104 | towers |   |   | Section schedule issue C, 2027 plan |
| Design choices |   |   |   |   |   |
| Hall setpoint, both modes | 30 | °C |   |   | Design choice. Any value 15 to 30 (facility data sheet 2) |
| Steel below setpoint | 0 | °C |   |   | 0 in the design: log cycle times at 20 °C match data-sheet times at setpoint. Try 2 for the worst case in facility data sheet 2 |
| People on shift, design (permanent crew) | 3 | people |   |   | Design choice: one pair and one attendant. Takes 2, 3 or 4; more than 4 adds nothing with one robot |
| People on shift until last release | 4 | people |   |   | Design choice: two pairs, or a pair, an attendant and one spare |
| People on shift, Henry Bergstrom's target | 2 | people |   |   | 24 less 16 is 8 positions, two on each of four crews |
| Crews | 4 | crews |   |   | Facility data sheet 6 |
| Positions today | 24 | positions |   |   | Facility data sheet 6 |
| Mixing at the carriage (1 = CM-3, 0 = K-3 in kitchen only) | 1 | 1/0 |   |   | Design choice. Quotation option D |
| Coat settings |   |   |   |   |   |
| Item | Coat 1 zinc | Coat 2 midcoat | Coat 3 topcoat | Unit | Source or reason |
| Pump flow at the gun | 1.6 | 2.8 | 1.6 | L/min | Design choice within the flows tested in OD-T-2291 |
| High voltage on (1) or off (0) | 0 | 0 | 1 | 1/0 | Coat 1 tripped in the trial. Coat 2 works only with 15% thinner, which breaks the permit. Coat 3 on |
| Target mean film, corrected | 69 | 183 | 67 | µm | Design choice. Set on sheet Film to pass ISO 19840 in all but about 1% of coats |
| Nominal film | 60 | 160 | 60 | µm | HP-CS-0417 section 4 |
| Largest single reading allowed | 160 | 400 | 160 | µm | HP-CS-0417 section 4 |
| Paint film hidden in the blast profile | 25 | 0 | 0 | µm | ISO 19840 correction for Medium (G). Paint goes on but the corrected reading does not show it. See sheet Film |
| Volume solids | 0.65 | 0.8 | 0.62 | - | Norvane data sheets |
| VOC as supplied | 320 | 185 | 350 | g/L | Norvane data sheets |
| Thinner when high voltage is on | 0 | 0.15 | 0 | of mixed vol. | OD-T-2291 note 2. Permit condition 23 counts it |
| Sag limit, wet film |   | 350 |   | µm | Norvane EB 480. Falls to 290 at 15% thinner |
| Thinner VOC | 870 | 870 | 900 | g/L | Norvane: 100% VOC at the stated density |
| Nominal stroke pitch | 200 | 220 | 200 | mm | Half the effective pattern width in OD-T-2291 (400, 440, 400 mm at 50% overlap) |
| Stand-off, high voltage off | 350 | 350 | 350 | mm | OD-T-2291 conditions |
| Stand-off, high voltage on | 300 | 300 | 300 | mm | OD-T-2291 conditions |
| Tip orifice | 0.019 | 0.021 | 0.017 | in | Coats 1 and 2: middle of the Norvane range. Coat 3: assumed, no size published. O&amp;D to confirm all three |
| Fluid pressure, at least | 120 | 160 | per O&amp;D | bar | Norvane data sheets. Not recorded in the trial; O&amp;D to supply |
| Robot, rail and rotator |   |   |   |   |   |
| Rail speed limit | 1.5 | m/s |   |   | Quotation section 3 |
| Rail acceleration | 2 | m/s² |   |   | Quotation section 3 |
| Index time, start to settled | 3 | s |   |   | Facility data sheet 3 |
| Largest index step | 8 | ° |   |   | Facility data sheet 3 |
| Gun on past each end of the section | 50 | mm |   |   | Assumed: valve timing at about 1 m/s |
| Fill line, earth check, fan check before each coat | 2 | min |   |   | Assumed. Flushing is done during the 15 min purge |
| Move robot to the other bay, divider leaf up and down | 5 | min |   |   | Assumed |
| Rail length not usable | 2.4 | m |   |   | Quotation section 3 |
| Rail module | 3 | m |   |   | Quotation section 2 |
| Flushing |   |   |   |   |   |
| Mixed-paint line length, CM-3 | 3 | m |   |   | Quotation section 3 |
| Mixed-paint line length, K-3 alone | 78 | m |   |   | Quotation section 3 |
| Line bore | 9.5 | mm |   |   | Quotation section 3 |
| Static mixer hold-up | 0.35 | L |   |   | Quotation section 3 |
| Cleaner per litre of hold-up | 3.5 | L/L |   |   | Quotation section 3 |
| Flushes per section | 3 | - |   |   | One at each change of material |
| Cleaner for brushes and pots | 1 | L/section |   |   | Assumed. Today's 7.5 L covers guns, hoses and brushes |
| Air permit |   |   |   |   |   |
| VOC limit, any 12 months | 52.5 | tons |   |   | Permit condition 22.1 |
| Grams in a ton of 2,000 lb | 907185 | g |   |   | Permit condition 22.1 |
| Share emitted from closed drums | 0.3 | - |   |   | Permit condition 23.1 |
| Cleaner density | 870 | g/L |   |   | Norvane C-2 |
| Working time |   |   |   |   |   |
| Scheduled hours per bay, year | 6800 | h |   |   | Facility data sheet 4 |
| Bays | 2 | bays |   |   | Facility data sheet 1 |
| Working weeks | 50 | weeks |   |   | Facility data sheet 4 |

… (42 more rows in the original file)

**Sheet: Settings**

| Process settings: each coat on each section type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Program from this sheet. Straight strokes along the section at 3 o'clock on the east side, rotator still, index during rail reversal. Gun speed rises towards the top flange as the diameter falls. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Type | Coat | Material | HV kV | Thinner % vol | Flow L/min | Tip in | Min. fluid pressure bar | Stand-off mm | Target film, corrected µm | Film applied µm | Wet film µm | OD bottom mm | OD top mm | Length mm |
| 98-1/1 | 98-1 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4300 | 4300 | 17600 |
| 98-1/2 | 98-1 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4300 | 4300 | 17600 |
| 98-1/3 | 98-1 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4300 | 4300 | 17600 |
| 98-2/1 | 98-2 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4300 | 4060 | 22400 |
| 98-2/2 | 98-2 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4300 | 4060 | 22400 |
| 98-2/3 | 98-2 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4300 | 4060 | 22400 |
| 98-3/1 | 98-3 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4060 | 3540 | 26000 |
| 98-3/2 | 98-3 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4060 | 3540 | 26000 |
| 98-3/3 | 98-3 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4060 | 3540 | 26000 |
| 98-4/1 | 98-4 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 3540 | 2960 | 28400 |
| 98-4/2 | 98-4 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 3540 | 2960 | 28400 |
| 98-4/3 | 98-4 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 3540 | 2960 | 28400 |
| 118-1/1 | 118-1 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4600 | 4600 | 14800 |
| 118-1/2 | 118-1 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4600 | 4600 | 14800 |
| 118-1/3 | 118-1 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4600 | 4600 | 14800 |
| 118-2/1 | 118-2 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4600 | 4600 | 20800 |
| 118-2/2 | 118-2 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4600 | 4600 | 20800 |
| 118-2/3 | 118-2 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4600 | 4600 | 20800 |
| 118-3/1 | 118-3 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4600 | 4300 | 24800 |
| 118-3/2 | 118-3 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4600 | 4300 | 24800 |
| 118-3/3 | 118-3 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4600 | 4300 | 24800 |
| 118-4/1 | 118-4 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 4300 | 3700 | 28000 |
| 118-4/2 | 118-4 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 4300 | 3700 | 28000 |
| 118-4/3 | 118-4 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 4300 | 3700 | 28000 |
| 118-5/1 | 118-5 | 1 | ZR 620 | 0 | 0 | 1.6 | 0.019 | 120 | 350 | 69 | 94 | 144.615 | 3700 | 3060 | 29600 |
| 118-5/2 | 118-5 | 2 | EB 480 | 0 | 0 | 2.8 | 0.021 | 160 | 350 | 183 | 183 | 228.75 | 3700 | 3060 | 29600 |
| 118-5/3 | 118-5 | 3 | PU 95 | 70 | 0 | 1.6 | 0.017 | per O&amp;D | 300 | 67 | 67 | 108.064 | 3700 | 3060 | 29600 |
| 1. Gun speed at distance s from the bottom flange = speed at bottom x OD bottom / OD at s. This keeps the film even although the strokes close up towards the top. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Stroke n is sprayed at rotator angle (n - 1) x index step. Odd strokes run from the bottom flange, even strokes return. The last stroke laps the first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. x is the hall coordinate on the arrangement drawing. Trigger on and off at 50 mm past each end (input "Gun on past each end"). Tip height is 2,600 mm above floor, gun level and square to the shell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Tip radius is measured from the rotator axis. The arm follows the taper in a straight line between the two values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Material is at hall temperature at the gun, up to 30 °C. The trial was at 23 °C. Pressure and tip are starting values from the Norvane sheets; O&amp;D to confirm both at the repeat trial. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. No-spray windows and gun lift-offs for lugs, louvre frame, brackets and door frame come from the first-off survey of each type. They are not in this table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Coat 1 is sprayed over a wet brushed stripe, coat 2 likewise. Coat 3 has no stripe. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Film**

| Film targets and the chance of passing ISO 19840 |   |   |   |   |   |
|---|---|---|---|---|---|
| Accepted when the mean is at or above nominal, fewer than 20% of readings are below nominal, and none is below 80% of nominal. |   |   |   |   |   |
| Item | Zinc | Midcoat | Topcoat |   |   |
| Nominal, µm | 60 | 160 | 60 |   |   |
| Target mean, corrected, µm | 69 | 183 | 67 |   |   |
| Robot scatter, share of mean | 0.08 | 0.08 | 0.0601 |   | Mean over the trial runs at the same voltage |
| Scatter of single readings, µm | 5.5187 | 14.639 | 4.0236 |   |   |
| Target above nominal, in scatters | 1.6308 | 1.5711 | 1.7397 |   | 20% of readings fall below nominal at 0.84. Aiming there passes only about half the time |
| Readings below nominal allowed | 9 | 9 | 9 |   | Fewer than 20% |
| Highest reading expected (mean + 3 scatters), µm | 85.556 | 226.917 | 79.0708 |   |   |
| Highest reading allowed, µm | 160 | 400 | 160 |   |   |
| Film applied incl. blast profile, µm | 94 | 183 | 67 |   | This is what the gun has to deliver |
| Wet film, µm | 144.615 | 228.75 | 108.064 |   |   |
| Sag limit, µm | none given | 350 | none given |   |   |
| Chance that a coat fails | 0.0063 | 0.0093 | 0.0026 |   |   |
| Chance that any coat on a section fails | 0.018 |   |   |   |   |
| Failed coats per section | 0.0181 |   |   |   |   |
| Today, hand, mean µm | 82.0209 | 207.222 | 79.226 |   |   |
| Working: chance of failure for each size of section-to-section shift |   |   |   |   |   |
| Shift, in standard deviations | Zinc | Midcoat | Topcoat | Weight |   |
| -3 | 0.1283 | 0.1975 | 0.2086 | 0.0111 |   |
| -2.5 | 0.0643 | 0.105 | 0.0822 | 0.0439 |   |
| -2 | 0.0309 | 0.0519 | 0.0257 | 0.1353 |   |
| -1.5 | 0.0153 | 0.0251 | 0.0065 | 0.3247 |   |
| -1 | 0.0084 | 0.0128 | 0.0014 | 0.6065 |   |
| -0.5 | 0.0053 | 0.0073 | 0.0003 | 0.8825 |   |
| 0 | 0.0037 | 0.0048 | 0.0001 | 1 |   |
| 0.5 | 0.0028 | 0.0034 | 0 | 0.8825 |   |
| 1 | 0.0021 | 0.0026 | 0 | 0.6065 |   |
| 1.5 | 0.0016 | 0.002 | 0 | 0.3247 |   |
| 2 | 0.0012 | 0.0015 | 0 | 0.1353 |   |
| 2.5 | 0.0009 | 0.0012 | 0 | 0.0439 |   |
| 3 | 0.0007 | 0.0009 | 0 | 0.0111 |   |
| Evidence that the blast profile swallows 25 µm of zinc |   |   |   |   |   |
| Share of sprayed solids found on the steel, hand, log year | Zinc | Midcoat | Topcoat |   |   |
| On the corrected reading alone | 0.4751 | 0.6593 | 0.6191 |   | The same painters seem to lose far more zinc than topcoat. Add 25 µm and the two agree. The paint is in the profile, and the robot has to fill it too. |
| Adding the profile film to the zinc | 0.6199 | 0.6593 | 0.6191 |   |   |

**Sheet: Trial**

| Spray trial OD-T-2291 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Runs copied from the supplier report. The table on the right averages them; the design takes transfer efficiency from it by straight line between tested flows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Material | HV kV | Thinner % | Flow L/min | Speed m/s | Pattern mm | Transfer eff. % | Film mean µm | Film SD µm | Film by formula µm | Material | HV | Flow 1 | Flow 2 | Flow 3 |
| 1 | ZR 620 | 0 | 0 | 1.6 | 1.06 | 400 | 75.5 | 61.5917 | 5.1729 | 61.7296 | ZR 620 | 0 | 1.6 | 2.2 | 2.8 |
| 2 | ZR 620 | 0 | 0 | 1.6 | 1.1 | 400 | 74.4 | 59.075 | 4.4902 | 58.6182 | EB 480 | 0 | 2 | 2.8 | 3.6 |
| 3 | ZR 620 | 0 | 0 | 1.6 | 1.04 | 400 | 75.1 | 62.425 | 4.9918 | 62.5833 | EB 480 | 70 | 1.8 | 2.4 |   |
| 4 | ZR 620 | 0 | 0 | 2.2 | 1.42 | 400 | 72.1 | 60.2667 | 4.8265 | 60.5065 | PU 95 | 0 | 1.4 | 2 |   |
| 5 | ZR 620 | 0 | 0 | 2.2 | 1.38 | 400 | 72.5 | 62.2833 | 4.7196 | 62.6057 | PU 95 | 70 | 1.2 | 1.6 | 2.2 |
| 6 | ZR 620 | 0 | 0 | 2.2 | 1.37 | 400 | 71.4 | 62.4333 | 5.2493 | 62.1058 |   |   |   |   |   |
| 7 | ZR 620 | 0 | 0 | 2.8 | 1.63 | 400 | 66.4 | 62.2083 | 4.9749 | 61.7832 |   |   |   |   |   |
| 8 | ZR 620 | 0 | 0 | 2.8 | 1.72 | 400 | 67.1 | 59.1 | 4.9659 | 59.1676 | Design point | HV on? | Table row | Flow | Transfer eff. |
| 9 | ZR 620 | 0 | 0 | 2.8 | 1.6 | 400 | 67.5 | 63.5583 | 4.826 | 63.9844 | Zinc | 0 | 1 | 1.6 | 0.75 |
| 12 | EB 480 | 0 | 0 | 2 | 0.61 | 440 | 78.4 | 158.158 | 12.024 | 155.787 | Midcoat | 0 | 2 | 2.8 | 0.76 |
| 13 | EB 480 | 0 | 0 | 2 | 0.61 | 440 | 79.5 | 158.142 | 13.286 | 157.973 | Topcoat | 1 | 5 | 1.6 | 0.86 |
| 14 | EB 480 | 0 | 0 | 2 | 0.6 | 440 | 79.1 | 158.833 | 12.7021 | 159.798 | If zinc high voltage is set to 1 the result is an error on purpose: no zinc panel was ever made with it. |   |   |   |   |
| 15 | EB 480 | 0 | 0 | 2.8 | 0.79 | 440 | 76.5 | 162.4 | 12.9801 | 164.327 |   |   |   |   |   |
| 16 | EB 480 | 0 | 0 | 2.8 | 0.78 | 440 | 76.1 | 165.908 | 13.9291 | 165.563 |   |   |   |   |   |
| 17 | EB 480 | 0 | 0 | 2.8 | 0.79 | 440 | 75.4 | 164.142 | 12.4934 | 161.964 |   |   |   |   |   |
| 18 | EB 480 | 0 | 0 | 3.6 | 0.95 | 440 | 70.5 | 160.483 | 13.4797 | 161.914 |   |   |   |   |   |
| 19 | EB 480 | 0 | 0 | 3.6 | 0.93 | 440 | 69.4 | 164.7 | 12.5037 | 162.815 |   |   |   |   |   |
| 20 | EB 480 | 0 | 0 | 3.6 | 0.96 | 440 | 70.1 | 158.483 | 12.6839 | 159.318 |   |   |   |   |   |
| 23 | EB 480 | 70 | 15 | 1.8 | 0.52 | 440 | 87.4 | 161.017 | 9.0179 | 159.441 |   |   |   |   |   |
| 24 | EB 480 | 70 | 15 | 1.8 | 0.51 | 440 | 88.5 | 162.15 | 10.3726 | 164.613 |   |   |   |   |   |
| 25 | EB 480 | 70 | 15 | 1.8 | 0.5 | 440 | 88.1 | 166.983 | 10.0107 | 167.146 |   |   |   |   |   |
| 26 | EB 480 | 70 | 15 | 2.4 | 0.7 | 440 | 85.4 | 155.283 | 9.9464 | 154.308 |   |   |   |   |   |
| 27 | EB 480 | 70 | 15 | 2.4 | 0.66 | 440 | 86.5 | 163.683 | 9.1729 | 165.768 |   |   |   |   |   |
| 28 | EB 480 | 70 | 15 | 2.4 | 0.68 | 440 | 86.1 | 160.908 | 9.6608 | 160.149 |   |   |   |   |   |
| 29 | PU 95 | 0 | 0 | 1.4 | 0.85 | 400 | 75.1 | 63.525 | 5.0887 | 63.9086 |   |   |   |   |   |
| 30 | PU 95 | 0 | 0 | 1.4 | 0.88 | 400 | 74.4 | 61.8 | 4.7115 | 61.1545 |   |   |   |   |   |
| 31 | PU 95 | 0 | 0 | 1.4 | 0.91 | 400 | 75.5 | 59.55 | 5.0146 | 60.0128 |   |   |   |   |   |
| 32 | PU 95 | 0 | 0 | 2 | 1.16 | 400 | 71.5 | 63.0667 | 4.7853 | 63.6925 |   |   |   |   |   |
| 33 | PU 95 | 0 | 0 | 2 | 1.16 | 400 | 71.1 | 63.175 | 5.0429 | 63.3362 |   |   |   |   |   |
| 34 | PU 95 | 0 | 0 | 2 | 1.2 | 400 | 70.4 | 61.0833 | 5.1372 | 60.6222 |   |   |   |   |   |
| 35 | PU 95 | 70 | 0 | 1.2 | 0.9 | 400 | 87.5 | 59.8833 | 3.8525 | 60.2778 |   |   |   |   |   |
| 36 | PU 95 | 70 | 0 | 1.2 | 0.9 | 400 | 87.1 | 59.9917 | 3.59 | 60.0022 |   |   |   |   |   |
| 37 | PU 95 | 70 | 0 | 1.2 | 0.9 | 400 | 86.4 | 60.125 | 3.3791 | 59.52 |   |   |   |   |   |
| 38 | PU 95 | 70 | 0 | 1.6 | 1.14 | 400 | 85.4 | 62.1083 | 3.4883 | 61.9275 |   |   |   |   |   |
| 39 | PU 95 | 70 | 0 | 1.6 | 1.18 | 400 | 86.5 | 60.45 | 3.6351 | 60.5989 |   |   |   |   |   |
| 40 | PU 95 | 70 | 0 | 1.6 | 1.15 | 400 | 86.1 | 62.0917 | 3.953 | 61.8922 |   |   |   |   |   |
| 41 | PU 95 | 70 | 0 | 2.2 | 1.53 | 400 | 80.5 | 59.5 | 3.324 | 59.805 |   |   |   |   |   |
| 42 | PU 95 | 70 | 0 | 2.2 | 1.51 | 400 | 80.1 | 60.325 | 3.6362 | 60.296 |   |   |   |   |   |
| 43 | PU 95 | 70 | 0 | 2.2 | 1.48 | 400 | 79.4 | 61.4417 | 3.9325 | 60.9806 |   |   |   |   |   |
| Film by formula = flow x solids / (1 + thinner) x transfer efficiency / (gun speed x pitch). It matches the measured mean in every run, so it sets the gun speeds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Runs 10, 11 (zinc, tripped at 22 kV), 21 (midcoat unthinned) and 22 (midcoat 10% thinner) gave no usable panel and are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Paint\_VOC**

| Paint and VOC with the robot |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 2027 plan. Permit method of condition 23. |   |   |   |   |   |   |   |   |
| Paint sprayed per section, from the settings |   |   |   |   |   |   |   |   |
| Type | Zinc L | Midcoat L | Topcoat L | Sections | Zinc L/year | Midcoat L/year | Topcoat L/year | VOC sprayed per section, kg |
| 98-1 | 46.1047 | 71.9679 | 30.0453 | 95 | 4379.94 | 6836.95 | 2854.3 | 38.5834 |
| 98-2 | 56.9721 | 88.9316 | 37.1273 | 95 | 5412.35 | 8448.5 | 3527.09 | 47.678 |
| 98-3 | 60.0796 | 93.7824 | 39.1524 | 95 | 5707.56 | 8909.33 | 3719.48 | 50.2786 |
| 98-4 | 56.1088 | 87.5842 | 36.5648 | 95 | 5330.34 | 8320.5 | 3473.65 | 46.9556 |
| 118-1 | 41.519 | 64.8099 | 27.0569 | 104 | 4317.98 | 6740.23 | 2813.92 | 34.7459 |
| 118-2 | 58.2381 | 90.9079 | 37.9523 | 104 | 6056.76 | 9454.42 | 3947.04 | 48.7375 |
| 118-3 | 67.1216 | 104.775 | 43.7415 | 104 | 6980.65 | 10896.6 | 4549.12 | 56.1718 |
| 118-4 | 68.0878 | 106.283 | 44.3712 | 104 | 7081.13 | 11053.4 | 4614.6 | 56.9804 |
| 118-5 | 60.8102 | 94.9228 | 39.6285 | 104 | 6324.26 | 9871.97 | 4121.36 | 50.89 |
| Total or mean | 57.3233 | 89.4799 | 37.3562 | 900 | 51591 | 80531.9 | 33620.6 | 47.9719 |
| Year |   |   |   |   |   |   |   |   |
| Item | Zinc | Midcoat | Topcoat | Cleaner | Total |   |   | Note |
| Line and mixer hold-up, L | 0.5626 |   |   |   |   |   |   |   |
| Sprayed, L | 51591 | 80531.9 | 33620.6 |   | 165743 |   |   | Mixed paint before thinner |
| Lost at flushing, L | 506.382 | 506.382 | 506.382 |   | 1519.15 |   |   |   |
| Mixed in all, L | 52097.4 | 81038.3 | 34127 |   | 167263 |   |   |   |
| Thinner, L | 0 | 0 | 0 |   | 0 |   |   |   |
| Stripe and touch-up, L | 1662.48 | 2421.85 | 1293.69 |   | 5378.02 |   |   | By hand, unchanged per m² |
| Cleaner, L |   |   |   | 6217.01 | 6217.01 |   |   |   |
| VOC from paint sprayed, tons | 18.1982 | 16.4227 | 12.9711 |   | 47.592 |   |   |   |
| VOC from stripe and touch-up, tons | 0.5864 | 0.4939 | 0.4991 |   | 1.5794 |   |   |   |
| VOC from flushing and cleaner, tons | 0.0536 | 0.031 | 0.0586 | 1.7887 | 1.9318 |   |   | Closed drums, 30% counted |
| VOC in a full year, tons | 18.8382 | 16.9475 | 13.5288 | 1.7887 | 51.1032 |   |   |   |
| Permit limit, tons |   |   |   |   | 52.5 |   |   |   |
| Margin, tons |   |   |   |   | 1.3968 |   |   |   |
| VOC per section, kg |   |   |   |   | 51.5112 |   |   |   |
| Sections a year that use up the permit |   |   |   |   | 924 |   |   | The permit now limits the hall, not only the hours |
| Hand spraying the same plan, tons |   |   |   |   | 75.0108 |   |   |   |
| Transfer efficiency loss that uses up the margin, all coats |   |   |   |   | 0.0285 |   |   | Relative. Multiply each efficiency by one less this figure |
| Break-even transfer efficiency, one coat at a time |   |   |   |   |   |   |   |   |
|   | Zinc | Midcoat | Topcoat |   |   |   |   |   |
| Design | 0.75 | 0.76 | 0.86 |   |   |   |   |   |
| Break-even: permit limit just met | 0.6965 | 0.7004 | 0.7764 |   |   |   |   |   |
| Go / no-go figure at the repeat trial | 0.74 | 0.75 | 0.85 |   |   |   |   | Half of the margin spent if all three come in at this figure |
| Spray paint cost (FIN-CR-11: all paint mixed, thrown away or not) |   |   |   |   |   |   |   |   |
| Cost a year, \$ |   |   |   |   | 2,171,881.91 |   |   |   |
| Cost per average section, \$ |   |   |   |   | 2413.2 |   |   |   |
| Today per average section, \$ |   |   |   |   | 3550.12 |   |   |   |
| Reduction |   |   |   |   | 0.3202 |   |   |   |
| Reduction in litres of paint mixed |   |   |   |   | 0.3057 |   |   |   |
| Permit total if one choice is changed (2027 plan) |   |   |   |   |   |   |   |   |
| Case | Zinc eff. | Midcoat eff. | Topcoat eff. | Midcoat thinner | Hold-up L | VOC tons | Over limit? | What changes |
| Design | 0.75 | 0.76 | 0.86 | 0 | 0.5626 | 51.1032 | Within | As above |
| As quoted by O&amp;D | 0.75 | 0.88 | 0.86 | 0.15 | 5.8788 | 74.9034 | Over | High voltage on the midcoat at the best tested flow, paint mixed in the kitchen |
| High voltage on the midcoat | 0.75 | 0.88 | 0.86 | 0.15 | 0.5626 | 58.8905 | Over | 15% thinner outweighs the better efficiency |
| Paint mixed in the kitchen | 0.75 | 0.76 | 0.86 | 0 | 5.8788 | 66.9096 | Over | 78 m of mixed paint lost at each flush |
| No high voltage on the topcoat | 0.75 | 0.76 | 0.75 | 0 | 0.5626 | 53.0057 | Over | Best tested efficiency without it |
| Fastest tested flow on all coats | 0.67 | 0.7 | 0.8 | 0 | 0.5626 | 55.6566 | Over | The only way two people on shift could get near the plan |

**Sheet: Cycle**

| Bay cycle and hall capacity |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Time one section holds a bay, before any waiting for people or robot. Waiting comes from the three Sim sheets. |   |   |   |   |   |   |   |   |   |
| Drying and gas at the chosen setpoint |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   |   |   |
| Steel temperature | 30 | °C |   |   |   |   |   |   |   |
| Dry: zinc to midcoat | 1 | h |   |   |   |   |   |   |   |
| Dry: midcoat to topcoat | 2.5 | h |   |   |   |   |   |   |   |
| Dry: topcoat to handle | 3 | h |   |   |   |   |   |   |   |
| Gas, fresh-air mode | 20.6 | \$/h |   |   |   |   |   |   |   |
| Gas, dry mode | 5.6 | \$/h |   |   |   |   |   |   |   |
| Hand-work steps and purges | 4.5 | h |   |   |   |   |   |   |   |
| Cycle by section type, h |   |   |   |   |   |   |   |   |   |
| Type | Spray zinc | Spray midcoat | Spray topcoat | Line fill and checks | Hand work, purge | Drying | Cycle, no waiting | Sections 2027 |   |
| 98-1 | 0.5369 | 0.48 | 0.3696 | 0.1 | 4.5 | 6.5 | 12.4866 | 95 |   |
| 98-2 | 0.6501 | 0.581 | 0.4434 | 0.1 | 4.5 | 6.5 | 12.7746 | 95 |   |
| 98-3 | 0.6792 | 0.6066 | 0.4612 | 0.1 | 4.5 | 6.5 | 12.8469 | 95 |   |
| 98-4 | 0.6311 | 0.5638 | 0.4275 | 0.1 | 4.5 | 6.5 | 12.7225 | 95 |   |
| 118-1 | 0.4933 | 0.4408 | 0.3427 | 0.1 | 4.5 | 6.5 | 12.3768 | 104 |   |
| 118-2 | 0.6675 | 0.5961 | 0.4562 | 0.1 | 4.5 | 6.5 | 12.8198 | 104 |   |
| 118-3 | 0.76 | 0.6787 | 0.5165 | 0.1 | 4.5 | 6.5 | 13.0552 | 104 |   |
| 118-4 | 0.7659 | 0.6843 | 0.5189 | 0.1 | 4.5 | 6.5 | 13.0691 | 104 |   |
| 118-5 | 0.6826 | 0.6092 | 0.462 | 0.1 | 4.5 | 6.5 | 12.8538 | 104 |   |
| Mean over the plan | 0.653 | 0.5833 | 0.445 | 0.1 | 4.5 | 6.5 | 12.7812 | 900 |   |
| Mean robot spray time per section, h | 1.6812 |   |   |   |   |   |   |   |   |
| Hall capacity, sections a year |   |   |   |   |   |   |   |   |   |
| Item | Design crew | Until last release | 16 released | Upper bound, no waiting |   |   |   |   |   |
| People on shift | 3 | 4 | 2 | n/a |   |   |   |   |   |
| Cycle, no waiting, h | 12.7812 | 12.7812 | 12.7812 | 12.7812 |   |   |   |   |   |
| Waiting for people or robot, h | 0.5858 | 0.1217 | 1.2661 | 0 |   |   |   |   |   |
| Cycle with waiting, h | 13.3669 | 12.9029 | 14.0473 | 12.7812 |   |   |   |   |   |
| Scheduled hours, both bays | 13600 | 13600 | 13600 | 13600 |   |   |   |   |   |
| Stoppages, h | 1014.9 | 1014.9 | 1014.9 | 1014.9 |   |   |   |   | As the log year |
| Lost to failed coats, h | 130.411 | 130.411 | 130.411 | 130.411 |   |   |   |   | Failed coats x 8 h, at the plan volume |
| Sections a year | 931 | 965 | 886 | 974 |   |   |   |   |   |
| Sections a working week | 18.62 | 19.3 | 17.72 | 19.48 |   |   |   |   |   |
| The most the hall could paint at other steel temperatures. Waiting comes on top: re-run the workbook with the setpoint or steel input changed |   |   |   |   |   |   |   |   |   |
| Steel temperature °C | Drying h | Cycle h, no waiting | Sections, no waiting at all |   |   |   |   |   |   |
| 20 | 12.5 | 18.7812 | 663 |   |   |   |   |   | Lawrence Griffin's request: leave the hall at 20 °C. Not enough even with no waiting. |
| 25 | 9 | 15.2812 | 815 |   |   |   |   |   |   |
| 28 | 7.5 | 13.7812 | 903 |   |   |   |   |   | Setpoint 30 °C with the steel 2 °C colder. With waiting it misses the plan: see Summary |
| 29 | 7 | 13.2812 | 937 |   |   |   |   |   |   |
| 30 | 6.5 | 12.7812 | 974 |   |   |   |   |   |   |
| Hours in hand at the plan volume |   |   |   |   |   |   |   |   |   |
| Bay-hours left over in a year, design crew | 414.375 |   |   |   |   |   |   |   |   |
| Robot in use, share of scheduled hours of one bay | 0.3681 |   |   |   |   |   |   |   |   |

**Sheet: Crew**

| Crew |   |   |   |   |
|---|---|---|---|---|
| Who each hour of work needs, and what each crew size can paint. |   |   |   |   |
| Item | Design crew | Until last release | 16 released | Today |
| People on shift | 3 | 4 | 2 | 6 |
| Positions on the manning table | 12 | 16 | 8 | 24 |
| Positions released | 12 | 8 | 16 | 0 |
| Pair work per section, h | 3.75 | 3.75 | 3.75 | 3.75 |
| Attendant or spray crew time per section, h | 1.7812 | 1.7812 | 1.7812 | 3.8164 |
| Person-hours per section | 9.2812 | 9.2812 | 9.2812 | 18.9491 |
| Waiting per section for a pair, h | 0.4272 | 0 | 1.0418 |   |
| Waiting per section to spray, h | 0.1604 | 0.1193 | 0.2247 |   |
| Sections a year the hall can paint | 931 | 965 | 886 | 604 |
| Meets 900? | Yes | Yes | No | No |
| Can hand work go on in one bay while the other sprays? | Yes | Yes | No | Yes |
| One person absent: hall still runs? | Yes, slower | Yes | No: nobody may work alone | Yes |
| Site rules that set the crew: |   |   |   |   |
| EHS-22: while a bay is being sprayed one attendant stays at the control station and does nothing else. |   |   |   |   |
| EHS-09: nobody works alone in a bay. Standard work: every hand step needs two people for the full time. |   |   |   |   |
| So spraying in one bay and hand work in the other takes three people. With two, one activity stops for the other. |   |   |   |   |
| A fourth person gives two pairs, so neither bay waits for hand work. The gain is the difference between the first two columns. |   |   |   |   |

**Sheet: Year\_2027**

| 2027 week by week, and the rolling 12-month VOC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start-up weeks, crew release and the plan by quarter. Output is held to the plan once the backlog is cleared. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week | Monday | Bay 1 | Bay 2 | Robot capacity | Hand capacity | Plan this week | Painted | Of which by hand | Plan, running total | Painted, running total | Behind plan | VOC tons | Month | Working days | VOC tons |
| 1 | 2027-01-04 | Commission | Hand | 4.825 | 6.0469 | 18.0769 | 10.8719 | 6.0469 | 18.0769 | 10.8719 | 7.205 | 0.778 | 2026-01-01 | 23 | 4.0187 |
| 2 | 2027-01-11 | Commission | Hand | 4.825 | 6.0469 | 18.0769 | 10.8719 | 6.0469 | 36.1538 | 21.7438 | 14.41 | 0.778 | 2026-02-01 | 24 | 4.1577 |
| 3 | 2027-01-18 | Commission | Hand | 4.825 | 6.0469 | 18.0769 | 10.8719 | 6.0469 | 54.2308 | 32.6158 | 21.615 | 0.778 | 2026-03-01 | 26 | 4.363 |
| 4 | 2027-01-25 | Robot | Commission | 14.475 | 0 | 18.0769 | 14.475 | 0 | 72.3077 | 47.0908 | 25.2169 | 0.8219 | 2026-04-01 | 26 | 4.1845 |
| 5 | 2027-02-01 | Robot | Commission | 14.475 | 0 | 18.0769 | 14.475 | 0 | 90.3846 | 61.5658 | 28.8189 | 0.8219 | 2026-05-01 | 26 | 4.2813 |
| 6 | 2027-02-08 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 108.462 | 80.8658 | 27.5958 | 1.0959 | 2026-06-01 | 25 | 3.892 |
| 7 | 2027-02-15 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 126.538 | 100.166 | 26.3727 | 1.0959 | 2026-07-01 | 27 | 4.4815 |
| 8 | 2027-02-22 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 144.615 | 119.466 | 25.1496 | 1.0959 | 2026-08-01 | 26 | 4.3155 |
| 9 | 2027-03-01 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 162.692 | 138.766 | 23.9266 | 1.0959 | 2026-09-01 | 26 | 4.3155 |
| 10 | 2027-03-08 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 180.769 | 158.066 | 22.7035 | 1.0959 | 2026-10-01 | 27 | 4.4815 |
| 11 | 2027-03-15 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 198.846 | 177.366 | 21.4804 | 1.0959 | 2026-11-01 | 25 | 4.1495 |
| 12 | 2027-03-22 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 216.923 | 196.666 | 20.2573 | 1.0959 | 2026-12-01 | 16 | 2.6557 |
| 13 | 2027-03-29 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 235 | 215.966 | 19.0342 | 1.0959 | 2027-01-01 |   | 3.1558 |
| 14 | 2027-04-05 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 253.077 | 235.266 | 17.8112 | 1.0959 | 2027-02-01 |   | 4.1096 |
| 15 | 2027-04-12 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 271.154 | 254.566 | 16.5881 | 1.0959 | 2027-03-01 |   | 4.9315 |
| 16 | 2027-04-19 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 289.231 | 273.866 | 15.365 | 1.0959 | 2027-04-01 |   | 4.7488 |
| 17 | 2027-04-26 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 307.308 | 293.166 | 14.1419 | 1.0959 | 2027-05-01 |   | 4.7488 |
| 18 | 2027-05-03 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 325.385 | 312.466 | 12.9189 | 1.0959 | 2027-06-01 |   | 4.7488 |
| 19 | 2027-05-10 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 343.462 | 331.766 | 11.6958 | 1.0959 | 2027-07-01 |   | 4.8316 |
| 20 | 2027-05-17 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 361.538 | 351.066 | 10.4727 | 1.0959 | 2027-08-01 |   | 4.4479 |
| 21 | 2027-05-24 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 379.615 | 370.366 | 9.2496 | 1.0959 | 2027-09-01 |   | 4.4479 |
| 22 | 2027-05-31 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 397.692 | 389.666 | 8.0266 | 1.0959 | 2027-10-01 |   | 4.3685 |
| 23 | 2027-06-07 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 415.769 | 408.966 | 6.8035 | 1.0959 | 2027-11-01 |   | 4.3618 |
| 24 | 2027-06-14 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 433.846 | 428.266 | 5.5804 | 1.0959 | 2027-12-01 |   | 2.6842 |
| 25 | 2027-06-21 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 451.923 | 447.566 | 4.3573 | 1.0959 |   |   |   |
| 26 | 2027-06-28 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 470 | 466.866 | 3.1342 | 1.0959 | Highest |   |   |
| 27 | 2027-07-05 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 488.077 | 486.166 | 1.9112 | 1.0959 | Permit limit |   |   |
| 28 | 2027-07-12 | Robot | Robot | 19.3 | 0 | 18.0769 | 19.3 | 0 | 506.154 | 505.466 | 0.6881 | 1.0959 | January to June 2026 are from the log. July to 18 December 2026 are taken at the same rate per working day. |   |   |
| 29 | 2027-07-19 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.765 | 0 | 524.231 | 524.231 | 0 | 1.0655 | 2027 hand sections are counted at the 2027 average hand figure. |   |   |
| 30 | 2027-07-26 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 542.308 | 542.308 | 0 | 1.0264 | 2027 weeks are spread over their six working days. |   |   |
| 31 | 2027-08-02 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 560.385 | 560.385 | 0 | 1.0264 |   |   |   |
| 32 | 2027-08-09 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 578.462 | 578.462 | 0 | 1.0264 |   |   |   |
| 33 | 2027-08-16 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 596.538 | 596.538 | 0 | 1.0264 |   |   |   |
| 34 | 2027-08-23 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 614.615 | 614.615 | 0 | 1.0264 |   |   |   |
| 35 | 2027-08-30 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 632.692 | 632.692 | 0 | 1.0264 |   |   |   |
| 36 | 2027-09-06 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 650.769 | 650.769 | 0 | 1.0264 |   |   |   |
| 37 | 2027-09-13 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 668.846 | 668.846 | 0 | 1.0264 |   |   |   |
| 38 | 2027-09-20 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 686.923 | 686.923 | 0 | 1.0264 |   |   |   |
| 39 | 2027-09-27 | Robot | Robot | 19.3 | 0 | 18.0769 | 18.0769 | 0 | 705 | 705 | 0 | 1.0264 |   |   |   |
| 40 | 2027-10-04 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 722.727 | 722.727 | 0 | 1.0066 |   |   |   |
| 41 | 2027-10-11 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 740.455 | 740.455 | 0 | 1.0066 |   |   |   |
| 42 | 2027-10-18 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 758.182 | 758.182 | 0 | 1.0066 |   |   |   |
| 43 | 2027-10-25 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 775.909 | 775.909 | 0 | 1.0066 |   |   |   |
| 44 | 2027-11-01 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 793.636 | 793.636 | 0 | 1.0066 |   |   |   |
| 45 | 2027-11-08 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 811.364 | 811.364 | 0 | 1.0066 |   |   |   |
| 46 | 2027-11-15 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 829.091 | 829.091 | 0 | 1.0066 |   |   |   |
| 47 | 2027-11-22 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 846.818 | 846.818 | 0 | 1.0066 |   |   |   |
| 48 | 2027-11-29 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 864.545 | 864.545 | 0 | 1.0066 |   |   |   |
| 49 | 2027-12-06 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 882.273 | 882.273 | 0 | 1.0066 |   |   |   |
| 50 | 2027-12-13 | Robot | Robot | 18.62 | 0 | 17.7273 | 17.7273 | 0 | 900 | 900 | 0 | 1.0066 |   |   |   |
| Year |   |   |   | 922 |   |   | 900 | 18.1408 |   |   | 28.8189 | 51.5851 |   |   |   |
| E56 is what the hall could paint in 2027. H56 is what it paints against the plan. L56 is the furthest behind plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week in which the backlog is cleared |   |   |   | 29 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Reach**

| Layout and reach |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Coordinates as drawing PH2-A-1003: x from door 1 along the hall, y from the west wall, z from floor. |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |
| Rotator axis from west wall | 5000 | mm | PH2-A-1003 |   |   |   |   |   |
| Rotator axis above floor | 2600 | mm | PH2-A-1003 note 4 |   |   |   |   |   |
| East trench edge | 8900 | mm | PH2-A-1003 |   |   |   |   |   |
| Column face, east | 11300 | mm | PH2-A-1003 |   |   |   |   |   |
| Keep-off from trench edge | 150 | mm | PH2-A-1003 note 2 |   |   |   |   |   |
| Rail centre line from west wall | 9700 | mm | Design choice |   |   |   |   |   |
| Rail base width | 1200 | mm | Quotation section 3 |   |   |   |   |   |
| Rail height to robot foot | 450 | mm | Quotation section 3 |   |   |   |   |   |
| Riser | 0 | mm | Design choice: none needed |   |   |   |   |   |
| Shoulder above robot foot | 900 | mm | Quotation section 3 |   |   |   |   |   |
| Reach to wrist centre | 3250 | mm | Quotation section 3, PX-33 |   |   |   |   |   |
| Rear swing radius | 950 | mm | Quotation section 3, PX-33 |   |   |   |   |   |
| Wrist centre to nozzle tip | 250 | mm | Quotation section 3 |   |   |   |   |   |
| Bay 1 headstock face, x | 34200 | mm | PH2-A-1003 |   |   |   |   |   |
| Bay 2 headstock face, x | 39800 | mm | PH2-A-1003 |   |   |   |   |   |
| Hall length | 74000 | mm | PH2-A-1003 |   |   |   |   |   |
| Checks |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Needs | Result |   |   |   |   |
| Shoulder height above floor | 1350 | mm |   |   |   |   |   |   |
| Rail base to trench edge | 200 | mm | 150 | OK |   |   |   |   |
| Rail base to columns, walkway | 1000 | mm | 500 | OK |   |   |   |   |
| Rear swing to columns | 650 | mm | 500 | OK |   |   |   |   |
| Longest run of gun positions | 64800 | mm |   |   |   |   |   |   |
| Stopping distance past each end at the fastest stroke | 474.101 | mm |   |   |   |   |   |   |
| Travel needed | 65748.2 | mm |   |   |   |   |   |   |
| Rail length, whole 3 m modules | 69 | m |   |   |   |   |   |   |
| Travel available | 66600 | mm | 65748.2 | OK |   |   |   |   |
| Rail start, x | 2500 | mm |   |   |   |   |   |   |
| Rail end, x | 71500 | mm |   |   |   |   |   |   |
| Reach to each diameter with PX-33, gun level at the height of the rotator axis |   |   |   |   |   |   |   |   |
| Diameter | OD mm | Stand-off mm | Wrist to robot axis, level mm | Wrist above shoulder mm | Reach needed mm | Reach available mm | In hand mm | Result |
| Largest, coats 1 and 2 | 4600 | 350 | 1800 | 1250 | 2191.46 | 3250 | 1058.54 | Reaches |
| Largest, coat 3 | 4600 | 300 | 1850 | 1250 | 2232.71 | 3250 | 1017.29 | Reaches |
| Smallest, coats 1 and 2 | 2960 | 350 | 2620 | 1250 | 2902.91 | 3250 | 347.088 | Reaches |
| Smallest, coat 3 | 2960 | 300 | 2670 | 1250 | 2948.12 | 3250 | 301.882 | Reaches |
| Best case for each quoted robot on the smallest diameter: rail hard against the 150 mm keep-off, coats 1 and 2 |   |   |   |   |   |   |   |   |
| Robot | Reach mm | Riser mm | Wrist to robot axis, level mm | Wrist above shoulder mm | Reach needed mm | In hand mm | Listed for Division 1? | Result |
| PX-26 | 2550 | 0 | 2570 | 1250 | 2857.87 | -307.866 | Yes | OUT OF REACH |
| PX-26 | 2550 | 250 | 2570 | 1000 | 2757.7 | -207.698 | Yes | OUT OF REACH |
| PX-26 | 2550 | 500 | 2570 | 750 | 2677.2 | -127.2 | Yes | OUT OF REACH |
| PX-33 | 3250 | 0 | 2570 | 1250 | 2857.87 | 392.134 | Yes | Usable |
| PX-33 | 3250 | 250 | 2570 | 1000 | 2757.7 | 492.302 | Yes | Usable |
| PX-33 | 3250 | 500 | 2570 | 750 | 2677.2 | 572.8 | Yes | Usable |
| GX-40 | 3310 | 0 | 2570 | 1250 | 2857.87 | 452.134 | No | Not allowed in the hall |
| GX-40 | 3310 | 250 | 2570 | 1000 | 2757.7 | 552.302 | No | Not allowed in the hall |
| GX-40 | 3310 | 500 | 2570 | 750 | 2677.2 | 632.8 | No | Not allowed in the hall |
| West side: the strip between column face and trench is 800 mm, less the 150 mm keep-off. A 1,200 mm rail base does not fit, so the rail goes on the east strip. |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Capital, saving and payback |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quoted prices OD-26-0611 rev 1. FIN-CR-11 rules. |   |   |   |   |   |   |
| Capital |   |   |   |   |   |   |
| Item | Qty | Unit \$ | Design \$ | Qty | Two robots, with the rail and mixing this hall needs \$ | Note |
| Robot PX-33 | 1 | 318000 | 318000 | 2 | 636000 | Item 1 |
| Rail TL-20X, per metre | 69 | 9400 | 648600 | 66 | 620400 | Option C. TL-20 at 6,800 is Division 2 only; the whole hall is spray area |
| Applicator EX-2 | 1 | 56000 | 56000 | 2 | 112000 | Item 3 |
| High voltage generator and earth monitor | 1 | 38000 | 38000 | 2 | 76000 | Item 4. Topcoat only in the design |
| Proportioner K-3 in existing kitchen | 1 | 142000 | 142000 | 1 | 142000 | Item 5 |
| Second outlet set for K-3 | 0 | 48000 | 0 | 1 | 48000 | Item 6 |
| Mix module CM-3 on the carriage | 1 | 74000 | 74000 | 2 | 148000 | Option D |
| Servo index drive for headstock | 2 | 64000 | 128000 | 2 | 128000 | Item 7. Both bays need it: 0.8 rpm is far slower than the gun speeds |
| Cell safety, first robot | 1 | 118000 | 118000 | 1 | 118000 | Item 8 |
| Cell safety, second robot | 0 | 46000 | 0 | 1 | 46000 | Item 9 |
| Controls, software, engineering, first robot | 1 | 385000 | 385000 | 1 | 385000 | Item 10 |
| Controls, second robot | 0 | 190000 | 0 | 1 | 190000 | Item 11 |
| Installation and commissioning, first robot | 1 | 210000 | 210000 | 1 | 210000 | Item 12 |
| Installation, second robot | 0 | 70000 | 0 | 1 | 70000 | Item 13 |
| Training and first spares | 1 | 62000 | 62000 | 1 | 62000 | Item 14 |
| Divider leaf drive and interlock | 1 | 28000 | 28000 | 0 | 0 | Option E |
| Riser under robot | 0 | 9500 | 0 | 0 | 0 | Option F. Not needed |
| Supplier scope |   |   | 2207600 |   | 2991400 |   |
| Contingency |   |   | 331140 |   | 448710 |   |
| Capital request |   |   | 2538740 |   | 3440110 | Not in the quotation and not in this figure: building work, divider seal over the rail, compressed air and power to the cell, test panels and paint, permits |
| Below (above) the \$2.6 million |   |   | 61260 |   | -840110 |   |
| Supplier's two robots exactly as quoted, with contingency |   |   |   |   | 3072570 | Rail not listed for the hall, paint mixed in the kitchen |
| Annual saving at the 2027 plan |   |   |   |   |   |   |
| Item |   | Today \$ | Design \$ |   | Saving \$ | Note |
| Spray paint and thinner |   | 3,195,106.74 | 2,171,881.91 |   | 1,023,224.84 | All paint mixed. Stripe and touch-up left out, unchanged |
| Cleaner |   | 20106.9 | 18029.3 |   | 2077.58 |   |
| Disposal of paint and spent solvent |   | 15677.1 | 6962.54 |   | 8714.55 |   |
| Gas |   | 111968 | 160073 |   | -48105.1 | Bay hours per section x rate. Waiting is counted in fresh-air mode |
| Positions |   | 2316000 | 1158000 |   | 1158000 | Whole positions off the manning table only |
| Service agreement |   | 0 | 64000 |   | -64000 | Quotation option G |
| Net annual saving |   |   |   |   | 2,079,911.84 |   |
| Simple payback, years |   |   |   |   | 1.2 |   |
| Payback with paint saving only, no positions, years |   |   |   |   | 2.8 |   |
| Payback with the 8 positions that go first, years |   |   |   |   | 1.5 |   |
| Positions saving in 2027 itself, as they are released, \$ |   |   |   |   | 785748 |   |
| The second robot Lawrence Griffin and O&amp;D ask for |   |   |   |   |   |   |
| Extra capital, with contingency, \$ |   |   |   |   | 901370 |   |
| Extra service agreement a year, \$ |   |   |   |   | 48000 |   |
| Time a bay waits to spray with one robot, h per section |   |   |   |   | 0.1604 | Includes moving the robot |
| Sections a year lost to that waiting |   |   |   |   | 12 | A second robot could win back no more than this with the same three people |

**Sheet: Baseline**

| What hand spraying uses today |   |   |   |   |   |
|---|---|---|---|---|---|
| Last 12 months from the booth log, then carried to the 2027 plan by painted area (FIN-CR-11 section 2). |   |   |   |   |   |
| Item | Log year | Per m² | At 2027 plan | Per section 2027 | Note |
| Sections painted | 604 |   | 900 |   | 604, about 12 a week |
| Area painted, m² | 173666 | 1 | 266417 | 296.019 |   |
| ZR 620 mixed, L | 48018.1 | 0.2765 | 73663.5 | 81.8483 | Includes paint thrown away |
| EB 480 mixed, L | 71599.3 | 0.4123 | 109839 | 122.043 |   |
| Thinner, L | 2047.1 | 0.0118 | 3140.41 | 3.4893 |   |
| PU 95 mixed, L | 37422.4 | 0.2155 | 57408.9 | 63.7876 |   |
| Cleaner, L | 4519.6 | 0.026 | 6933.42 | 7.7038 |   |
| Paint and cleaner to disposal, L | 11354.7 | 0.0654 | 17419 | 19.3544 | Counts all cleaner as collected, as the VOC method does |
| VOC, tons | 48.8963 | 0.0003 | 75.0108 | 0.0833 | EHS reports 48.9 for the same period. All thinner is counted as emitted |
| Stripe ZR 620, L | 1083.7 | 0.0062 | 1662.48 | 1.8472 |   |
| Stripe EB 480, L | 1578.7 | 0.0091 | 2421.85 | 2.6909 |   |
| Touch-up PU 95, L | 843.3 | 0.0049 | 1293.69 | 1.4374 |   |
| Cost of spray paint today, mixed paint and thinner |   |   |   |   |   |
| Spray paint cost per m², \$ | 11.9929 |   |   |   |   |
| Spray paint cost per average 2027 section, \$ | 3550.12 |   |   |   |   |
| Spray paint cost at 2027 plan, \$ | 3,195,106.74 |   |   |   |   |
| Time and film |   |   |   |   |   |
| Mean spray time per section, hand, h | 3.8164 |   |   |   | Two sprayers at once |
| Mean net bay hours per section | 20.8124 |   |   |   | In to out less stoppages |
| Same, built from standard steps and data-sheet drying at 20 °C | 20.8164 |   |   |   | Agrees with the log, so data-sheet drying times can be used at the setpoint |
| Stoppages in the year, both bays, h | 1014.9 |   |   |   | Carried forward unchanged. Pump repacks go, robot faults arrive |
| Hours used in the year, both bays | 13585.6 |   |   |   | Scheduled hours are 13,600: the hall is full today |
| Mean film today, zinc / midcoat / topcoat, µm | 82.0209 |   |   |   |   |
|   | 207.222 |   |   |   |   |
|   | 79.226 |   |   |   |   |

… (7 more sheets in the original file: Assumptions, Sections, Sequence, Sim\_design, Sim\_rampup, Sim\_16out, Log)
