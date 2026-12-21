# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TD-2\_ES-214\_calculations.xlsx

[Open the file](output/TD-2_ES-214_calculations.xlsx) · Excel workbook, 2.3 MB

**Sheet: Summary**

| Spring Creek Biomass, TD-2: calculations behind the ES-214 review |   |   |   |   |
|---|---|---|---|---|
| Result code C. Live links: every figure here is worked on the sheet named beside it. |   |   |   |   |
| Question | As submitted: T3-100, PU-125, AC-10, 2,000 psi | Offer: T3-115, PU-150, AC-60, 1,900 psi | Limit | Where it is worked |
| Platform today, lb (62,000 lb in 1998 + 2011 overlay) | 74705 | 74705 | Log agrees within 1% | Inputs; Press\_log H16 to H18 |
| Heaviest end-tip van in the export, lb | 94860 | 94860 | 100,000 nameplate | Queue O6 |
| Highest cylinder pressure, psi | 2259.78 | 1614.28 | 2,000 rating | Pressure; Selection row 9 |
| Highest pump pressure, psi | 2334.78 | 1689.28 | Relief / 1.10 | Selection row 10 |
| Relief setting the rule needs, psi | 2568.25 | 1858.21 | see next line | Selection row 11 |
| Highest relief setting allowed, psi | 2000 | 1924.93 | 2,000 rating, 200,000 lb bracket | Selection row 14 |
| Vans that stall part way up, as submitted | 1057 | 0 | 0 | Pressure section D |
| 95% of vans wait no more than, min, all to 63 deg | 35.9884 | 45.8032 | 30 | Cycle scenarios 2 and 4 |
| share of vans within 30 min | 0.9304 | 0.8834 | 95% | Cycle |
| hauler charges, \$ a year | 47846.1 | 93969.4 |   | Cycle |
| with chips stopped at 50 deg: 95% wait, min |   | 39.6591 | 30 | Cycle scenario 5 |
| with chips at 50 deg: hauler charges, \$ a year |   | 61313.1 |   | Cycle scenario 5 |
| and booking at 12 vans an hour: 95% wait, min |   | 14.4153 | 30 | Cycle scenario 7 |
| 95% wait if the lost-paperwork visit is counted, all to 63 deg, min |   | 54.9464 | 30 | Cycle scenario 9 |
| with chips at 50 deg |   | 46.3721 | 30 | Cycle scenario 10 |
| with chips at 50 deg and booking |   | 19.9539 | 30 | Cycle scenario 11 |
| Sump oil on a 100 deg F day, back to back at the measured pace, deg F | 253.145 | 123.299 | 140 | Power\_Heat section D |
| at average traffic as submitted; at the heaviest duty for the offer | 205.649 | 132.285 | 140 | Power\_Heat sections D, E |
| Motor peak, share of nameplate | 1.3949 | 1.3217 | Stall below breakdown | Power\_Heat section A |
| Motor heating load (RMS, upper bound), HP | 95.3453 | 104.566 | 125 / 150 | Power\_Heat section A |
| Bracket load if stalled at relief, lb | 157000 | 197410 | 200,000 | Selection row 19 |
| TD-2 cycles in 24 months | 57480 | 57480 |   | Queue O7 |
| Share of like-service cylinders still unrepacked at 24 months |   | 0.6794 | 90% | Seal\_life section B |
| Seal life that can be guaranteed, cycles |   | 39000 | No more than 44,112 (ES-214 5.1) | Seal\_life H41 |
| in months at export traffic |   | 16.2839 |   | Seal\_life section B |
| Sheets, in working order |   |   |   |   |
| Inputs | Every typed number, its source and its name. Judgment is on orange. |   |   |   |
| TC-410 | Catalog tables |   |   |   |
| Time\_study | Stopwatch times and means |   |   |   |
| Scale\_data | The scale-house export, complete |   |   |   |
| Press\_log | The pressure log, complete, with platform weight and payload worked from it |   |   |   |
| Pressure | Peak pressures, the proposal's table checked, vans that stall |   |   |   |
| Lift | Full travel: pressure and thrust for all four cylinders |   |   |   |
| Cycle | Deck times and waiting results, 20 scenarios |   |   |   |
| Queue | Van-by-van waiting |   |   |   |
| Arrivals | Vans by day and hour |   |   |   |
| Power\_Heat | Motor, oil volume, oil temperature |   |   |   |
| Seal\_life | Service history and survival. Contains other customers' names |   |   |   |
| Selection | All standard cylinders, power units and coolers against the limits |   |   |   |
| Sensitivity | Break points for every judgment |   |   |   |
| Colour key: blue = typed from a source file |   |   |   |   |
| Blue on orange = judgment |   |   |   |   |
| Black = formula |   |   |   |   |
| Bold on green = result used in the report |   |   |   |   |

**Sheet: Inputs**

| Inputs: every number used, with its source |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed from a source file. Blue on orange = engineering judgment (break points on the Sensitivity sheet). Names in column D are used in the formulas on every other sheet. |   |   |   |   |   |
| Item | Value | Unit | Name | Source | Note |
| GEOMETRY |   |   |   |   |   |
| Upper cylinder pin A at rest, x | 360 | in | Ax | TD-2\_data\_sheet.pdf s.1 |   |
| Upper cylinder pin A at rest, y | -24 | in | Ay | TD-2\_data\_sheet.pdf s.1 |   |
| Lower cylinder pin B, x | 300 | in | Bx | TD-2\_data\_sheet.pdf s.1 (pit survey 14 Jan 2026) |   |
| Lower cylinder pin B, y | -170 | in | By | TD-2\_data\_sheet.pdf s.1 (pit survey 14 Jan 2026) |   |
| Full tilt | 63 | deg | tilt\_max | TD-2\_data\_sheet.pdf s.1; TRE 25-118 Rev B P-2 |   |
| WEIGHTS AND CENTRES OF GRAVITY |   |   |   |   |   |
| Platform as built in 1998 | 62000 | lb | W\_plat | TD-2\_data\_sheet.pdf s.2 (shop weight 9 Mar 1998) | Does not include the 2011 overlay |
| Platform c.g. along deck | 35 | ft | x\_plat | TD-2\_data\_sheet.pdf s.2 |   |
| Platform c.g. above deck | -1 | ft | h\_plat | TD-2\_data\_sheet.pdf s.2 | 1.0 ft below deck |
| Platform length | 75 | ft | plat\_L | TD-2\_data\_sheet.pdf s.1 |   |
| Platform width | 10 | ft | plat\_B | TD-2\_data\_sheet.pdf s.1 |   |
| 2011 overlay plate thickness | 0.375 | in | ov\_t | TD-2\_data\_sheet.pdf s.5, entry 08/2011 | 3/8 in plate, full length and width |
| Steel plate, weight per sq ft per inch | 40.8 | lb/sq ft/in | steel | Standard handbook value (490 lb/cu ft) | Plain plate. Raised-pattern plate is about 1 lb/sq ft heavier (+750 lb) |
| 2011 curb channel C6 x 8.2 | 8.2 | lb/ft | curb | TD-2\_data\_sheet.pdf s.5, entry 08/2011 | Both sides |
| Overlay c.g. above deck | 0 | ft | h\_ov | Judgment: at deck level | Curb and plate lie within inches of the deck |
| Tractor and empty trailer c.g. along deck | 44.5 | ft | x\_tare | TRE 25-118 Rev B s.4 | Checked against the pressure log, sheet Press\_log |
| Tractor and empty trailer c.g. above deck | 4 | ft | h\_tare | TRE 25-118 Rev B s.4 |   |
| Payload c.g. along deck | 27 | ft | x\_pay | TRE 25-118 Rev B s.4 | Checked against the pressure log |
| Payload c.g. above deck | 8.5 | ft | h\_pay | TRE 25-118 Rev B s.4 |   |
| Nameplate gross truck weight | 100000 | lb | G\_name | TD-2\_data\_sheet.pdf s.2 |   |
| Clevis bracket rating, each cylinder | 200000 | lb | brkt | TD-2\_data\_sheet.pdf s.4, certificate 98-2217 | Applies in any condition, stall at relief included |
| OLD CYLINDERS (used only to read the pressure log) |   |   |   |   |   |
| HT-3 plunger stage 1 | 10.5 | in | ht\_a | TD-2\_data\_sheet.pdf s.3 |   |
| HT-3 plunger stage 2 | 9 | in | ht\_b | TD-2\_data\_sheet.pdf s.3 |   |
| HT-3 plunger stage 3 | 7.5 | in | ht\_c | TD-2\_data\_sheet.pdf s.3 |   |
| HT-3 closed length | 149 | in | hc | TD-2\_data\_sheet.pdf s.3 |   |
| HT-3 stroke | 354 | in | hs | TD-2\_data\_sheet.pdf s.3 |   |
| WIREGRASS REVIEW RULES |   |   |   |   |   |
| Cylinder efficiency, raising | 0.94 | - | eta | WHP\_ES-214 2.2 | Also fits the log: platform-only stroke, sheet Press\_log |
| Line and valve loss, raising | 75 | psi | dp\_line | WHP\_ES-214 2.3 |   |
| Relief margin over highest pump pressure | 1.1 | x | rel\_k | WHP\_ES-214 2.4 |   |
| Pump efficiency | 0.87 | - | eff\_p | WHP\_ES-214 3.1 |   |
| Usable oil over volume raised | 1.15 | x | oil\_k | WHP\_ES-214 3.2 |   |
| Highest sump oil temperature | 140 | deg F | T\_oil | WHP\_ES-214 3.3 |   |
| Least unused stroke, each end | 2 | in | min\_str | WHP\_TC-410 s.1 |   |
| Seal guarantee: share that must have passed | 0.9 | - | surv | WHP\_ES-214 5.1 (Rev F) |   |
| SITE LIMITS |   |   |   |   |   |
| Largest motor | 150 | HP | mot\_max | FW\_TD-2\_what\_is\_fixed.eml (C. Wong, 6 Mar 2026) | Nothing larger before 2028 |
| Small motors, total | 15 | HP | aux\_max | FW\_TD-2\_what\_is\_fixed.eml |   |
| Highest ambient | 100 | deg F | amb | TRE 25-118 Rev B P-6 |   |
| Lowest ambient | 20 | deg F | amb\_lo | TRE 25-118 Rev B P-6 |   |
| Lowest oil temperature for seals | 60 | deg F | oil\_lo | WHP\_TC-410 s.1 |   |
| Waiting limit | 30 | min | w\_lim | TRE 25-118 Rev B P-3; FW\_TD-2\_what\_is\_fixed.eml |   |
| Share of vans inside the limit | 0.95 | - | w\_sh | TRE 25-118 Rev B P-3 |   |
| Hauler charge past the limit | 90 | \$/h | det | FW\_TD-2\_what\_is\_fixed.eml | By the minute |
| Operating weeks a year | 50 | weeks | wks | TRE 25-118 Rev B P-7 |   |
| Weeks covered by the export | 5 | weeks | exp\_w | Scale-house export, 6 Oct to 8 Nov 2025 | 30 receiving days, Monday to Saturday |
| HANDLING TIMES IN THE PROPOSAL |   |   |   |   |   |
| Drive on, chock | 45 | s | m\_on | TRE 25-118 Rev B s.6 |   |
| Hold | 30 | s | m\_hold | TRE 25-118 Rev B s.6 |   |
| Unchock, drive off | 30 | s | m\_off | TRE 25-118 Rev B s.6 |   |
| OIL |   |   |   |   |   |
| Oil weight | 7.2 | lb/gal | oil\_w | WHP\_TC-410 s.5 |   |
| Specific heat | 0.46 | Btu/lb F | oil\_c | WHP\_TC-410 s.5 |   |
| CHOICES MADE IN THIS REVIEW |   |   |   |   |   |
| Relief setting, offered design | 1900 | psi | relief | Judgment, inside the window on sheet Selection | Window is the 1.10 rule to the bracket limit |

… (24 more rows in the original file)

**Sheet: TC-410**

| Catalog TC-410 Issue 11, tables used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Typed from WHP\_TC-410\_catalog.pdf pages 1 and 2. |   |   |   |   |   |   |   |   |   |   |
| Cylinders (s.1) |   |   |   |   |   |   |   |   |   |   |
| Model | Stages | Area 1 | Area 2 | Area 3 | Area 4 | Stroke, in | Closed, in | Rated, psi | Weight, lb |   |
| T3-100 | 3 | 78.5 | 56.7 | 38.5 |   | 354 | 148 | 2000 | 3150 |   |
| T3-115 | 3 | 103.9 | 74.7 | 53.5 |   | 354 | 151 | 2000 | 4080 |   |
| T3-130 | 3 | 132.7 | 99.4 | 70.9 |   | 354 | 159.5 | 2000 | 5260 |   |
| T4-115 | 4 | 103.9 | 74.7 | 53.5 | 35.8 | 372 | 134 | 2000 | 4310 |   |
| Allowable thrust, lb per cylinder, against pin-to-pin length, in (s.2) |   |   |   |   |   |   |   |   |   |   |
| Model | 160 | 200 | 240 | 280 | 320 | 360 | 400 | 440 | 480 | 500 |
| T3-100 | 157000 | 157000 | 157000 | 157000 | 157000 | 157000 | 128000 | 92000 | 67000 | 57000 |
| T3-115 | 207000 | 207000 | 207000 | 207000 | 207000 | 207000 | 207000 | 158000 | 118000 | 103000 |
| T3-130 |   | 265000 | 265000 | 265000 | 265000 | 265000 | 265000 | 253000 | 191000 | 167000 |
| T4-115 | 207000 | 207000 | 207000 | 207000 | 207000 | 207000 | 172000 | 123000 | 87000 | 72000 |
| Power units (s.3) |   |   |   |   |   |   |   |   |   |   |
| Unit | Motor, HP | Raise, gpm | Lower, gpm | Unloaded, HP | Reservoir, gal | Usable, gal | Full-load A | Breakdown x | Service factor |   |
| PU-100 | 100 | 105 | 140 | 7 | 300 | 205 | 116 | 2 | 1.15 |   |
| PU-125 | 125 | 130 | 180 | 8 | 400 | 280 | 144 | 2 | 1.15 |   |
| PU-150 | 150 | 175 | 180 | 9 | 500 | 350 | 173 | 2 | 1.15 |   |
| PU-200 | 200 | 230 | 180 | 12 | 600 | 420 | 230 | 2 | 1.15 |   |
| Coolers (s.4) |   |   |   |   |   |   |   |   |   |   |
| Cooler | Btu/h per F | Motors, HP |   |   |   |   |   |   |   |   |
| AC-10 | 600 | 1.5 |   |   |   |   |   |   |   |   |
| AC-20 | 1250 | 3 |   |   |   |   |   |   |   |   |
| AC-30 | 1900 | 5 |   |   |   |   |   |   |   |   |
| AC-40 | 2600 | 7.5 |   |   |   |   |   |   |   |   |
| AC-60 | 3900 | 10 |   |   |   |   |   |   |   |   |

**Sheet: Time\_study**

| Handling times, stopwatch, dumper TD-1, 2 to 4 December 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from SCB\_TD-1\_time\_study.xlsx (source rows 5 to 33). Same crew, approach and gate will serve TD-2. |   |   |   |   |   |   |   |   |   |   |
| Obs | Date | Product | Drive on, chock, clear, s | Hold, s | Unchock, off, clear, s | Remarks | Used in base (1/0) | On + hold + off, s | No. within product (28) | No. within product (29) |
| 1 | 2025-12-02 | CHIP-PINE | 65 | 41 | 41 |   | 1 | 147 | 1 | 1 |
| 2 | 2025-12-02 | CHIP-PINE | 71 | 40 | 46 |   | 1 | 157 | 2 | 2 |
| 3 | 2025-12-02 | SAWDUST-GRN | 75 | 48 | 42 |   | 1 | 165 | 1 | 1 |
| 4 | 2025-12-02 | CHIP-PINE | 59 | 32 | 41 |   | 1 | 132 | 3 | 3 |
| 5 | 2025-12-02 | BARK | 77 | 75 | 47 |   | 1 | 199 | 1 | 1 |
| 6 | 2025-12-02 | CHIP-PINE | 71 | 37 | 44 |   | 1 | 152 | 4 | 4 |
| 7 | 2025-12-02 | CHIP-PINE | 77 | 41 | 47 |   | 1 | 165 | 5 | 5 |
| 8 | 2025-12-02 | SAWDUST-GRN | 72 | 52 | 44 |   | 1 | 168 | 2 | 2 |
| 9 | 2025-12-02 | CHIP-PINE | 80 | 40 | 51 |   | 1 | 171 | 6 | 6 |
| 10 | 2025-12-02 | CHIP-PINE | 59 | 38 | 41 |   | 1 | 138 | 7 | 7 |
| 11 | 2025-12-03 | BARK | 87 | 89 | 52 |   | 1 | 228 | 2 | 2 |
| 12 | 2025-12-03 | CHIP-PINE | 81 | 24 | 56 |   | 1 | 161 | 8 | 8 |
| 13 | 2025-12-03 | SAWDUST-GRN | 63 | 39 | 45 |   | 1 | 147 | 3 | 3 |
| 14 | 2025-12-03 | CHIP-PINE | 75 | 35 | 59 |   | 1 | 169 | 9 | 9 |
| 15 | 2025-12-03 | CHIP-PINE | 73 | 40 | 61 |   | 1 | 174 | 10 | 10 |
| 16 | 2025-12-03 | CHIP-PINE | 51 | 33 | 50 |   | 1 | 134 | 11 | 11 |
| 17 | 2025-12-03 | CHIP-PINE | 431 | 36 | 49 | Driver left paperwork at scale house, walked back. Not typical, leave out | 0 | 516 | 0 | 12 |
| 18 | 2025-12-03 | BARK | 75 | 82 | 37 |   | 1 | 194 | 3 | 3 |
| 19 | 2025-12-03 | CHIP-PINE | 63 | 29 | 35 |   | 1 | 127 | 12 | 13 |
| 20 | 2025-12-03 | CHIP-PINE | 66 | 28 | 45 |   | 1 | 139 | 13 | 14 |
| 21 | 2025-12-03 | SAWDUST-GRN | 63 | 48 | 59 |   | 1 | 170 | 4 | 4 |
| 22 | 2025-12-03 | CHIP-PINE | 65 | 41 | 51 |   | 1 | 157 | 14 | 15 |
| 23 | 2025-12-04 | CHIP-PINE | 70 | 40 | 52 |   | 1 | 162 | 15 | 16 |
| 24 | 2025-12-04 | BARK | 70 | 76 | 45 |   | 1 | 191 | 4 | 4 |
| 25 | 2025-12-04 | CHIP-PINE | 53 | 37 | 41 |   | 1 | 131 | 16 | 17 |
| 26 | 2025-12-04 | CHIP-PINE | 66 | 32 | 49 |   | 1 | 147 | 17 | 18 |
| 27 | 2025-12-04 | SAWDUST-GRN | 55 | 52 | 39 |   | 1 | 146 | 5 | 5 |
| 28 | 2025-12-04 | CHIP-PINE | 56 | 29 | 45 |   | 1 | 130 | 18 | 19 |
| 29 | 2025-12-04 | CHIP-PINE | 65 | 36 | 50 |   | 1 | 151 | 19 | 20 |
|   |   | Mean, s | 28 obs (17 left out) | All 29 obs | Proposal s.6 |   |   |   |   |   |
|   |   | Drive on, chock, clear | 67.9643 | 80.4828 | 45 |   |   |   |   |   |
|   |   | Hold, pine chips | 35.4211 | 35.45 | 30 |   |   |   |   |   |
|   |   | Hold, bark | 80.5 | 80.5 | 30 |   |   |   |   |   |
|   |   | Hold, sawdust | 47.8 | 47.8 | 30 |   |   |   |   |   |
|   |   | Unchock, drive off | 46.9643 | 47.0345 | 30 |   |   |   |   |   |
|   |   | Fastest whole visit | 127 |   |   |   |   |   |   |   |
|   |   | Visits by product: chips / bark / sawdust | 19 | 4 | 5 |   |   |   |   |   |
|   |   | same, all 29 | 20 | 4 | 5 |   |   |   |   |   |
| Observation 17 (431 s, lost paperwork) is the yard superintendent's "not typical, leave out". The deck was blocked for those 431 s all the same, so every waiting result is worked both ways. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Scale\_data**

| Scale-house export, 6 October to 8 November 2025: all 3,645 tickets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from SCB\_scalehouse\_export\_2025-10-06\_to\_2025-11-08.csv in file order. Workbook row = csv line + 3. Column M marks the vans TD-2 must serve: trailer VAN-ET, status OK. |   |   |   |   |   |   |   |   |   |   |   |   |
| ticket | date | time\_in | hauler | truck\_no | trailer\_type | product | gross\_lb | tare\_lb | net\_lb | status | remarks | TD-2 van |
| 418207 | 2025-10-06 | 05:03 | Seminole Fiber Transport | 315 | VAN-ET | CHIP-PINE | 78840 | 32480 | 46360 | OK |   | 1 |
| 418208 | 2025-10-06 | 05:09 | R&amp;K Trucking | 391 | VAN-ET | CHIP-PINE | 80220 | 31440 | 48780 | OK |   | 1 |
| 418209 | 2025-10-06 | 05:16 | R&amp;K Trucking | 180 | VAN-ET | CHIP-PINE | 80540 | 31720 | 48820 | OK |   | 1 |
| 418210 | 2025-10-06 | 05:33 | R&amp;K Trucking | 121 | VAN-ET | CHIP-PINE | 81360 | 32220 | 49140 | OK |   | 1 |
| 418211 | 2025-10-06 | 05:39 | Timberline Chip Haulers | 249 | VAN-ET | BARK | 88580 | 31940 | 56640 | OK |   | 1 |
| 418212 | 2025-10-06 | 06:01 | Tri-County Timber | 366 | LOG | ROUNDWOOD | 83480 | 29740 | 53740 | OK |   | 0 |
| 418213 | 2025-10-06 | 06:11 | R&amp;K Trucking | 357 | VAN-ET | CHIP-PINE | 83680 | 34740 | 48940 | OK |   | 1 |
| 418214 | 2025-10-06 | 06:19 | Seminole Fiber Transport | 164 | VAN-ET | BARK | 84720 | 31940 | 52780 | OK |   | 1 |
| 418215 | 2025-10-06 | 06:20 | Seminole Fiber Transport | 304 | VAN-ET | SAWDUST-GRN | 81300 | 31720 | 49580 | OK | wet | 1 |
| 418216 | 2025-10-06 | 06:21 | Miller Cty Logging | 172 | LOG | ROUNDWOOD | 83240 | 29400 | 53840 | OK |   | 0 |
| 418217 | 2025-10-06 | 06:23 | Seminole Fiber Transport | 118 | VAN-ET | CHIP-PINE | 80620 | 31780 | 48840 | OK |   | 1 |
| 418218 | 2025-10-06 | 06:25 | Flint River Hauling | 251 | VAN-ET | CHIP-PINE | 79980 | 32100 | 47880 | OK |   | 1 |
| 418219 | 2025-10-06 | 06:30 | Timberline Chip Haulers | 295 | VAN-ET | BARK | 79800 | 31360 | 48440 | OK |   | 1 |
| 418220 | 2025-10-06 | 06:32 | Flint River Hauling | 184 | VAN-WF | CHIP-PINE | 77580 | 34760 | 42820 | OK |   | 0 |
| 418221 | 2025-10-06 | 06:37 | Timberline Chip Haulers | 215 | VAN-ET | CHIP-PINE | 77180 | 31840 | 45340 | OK |   | 1 |
| 418222 | 2025-10-06 | 06:40 | Timberline Chip Haulers | 214 | VAN-ET | CHIP-PINE | 87900 | 31620 | 56280 | OK |   | 1 |
| 418223 | 2025-10-06 | 06:46 | Timberline Chip Haulers | 200 | VAN-ET | CHIP-PINE | 76440 | 31800 | 44640 | OK |   | 1 |
| 418224 | 2025-10-06 | 06:47 | Tri-County Timber | 228 | LOG | ROUNDWOOD | 82000 | 30940 | 51060 | OK |   | 0 |
| 418225 | 2025-10-06 | 06:53 | Timberline Chip Haulers | 263 | VAN-ET | SAWDUST-GRN | 80340 | 32600 | 47740 | OK |   | 1 |
| 418226 | 2025-10-06 | 06:54 | Tri-County Timber | 146 | LOG | ROUNDWOOD | 82240 | 30500 | 51740 | OK |   | 0 |
| 418227 | 2025-10-06 | 06:58 | Flint River Hauling | 221 | VAN-ET | CHIP-PINE | 81200 | 32220 | 48980 | OK |   | 1 |
| 418228 | 2025-10-06 | 07:00 | Seminole Fiber Transport | 311 | VAN-WF | SAWDUST-GRN | 81740 | 32300 | 49440 | OK |   | 0 |
| 418229 | 2025-10-06 | 07:06 | Seminole Fiber Transport | 383 | VAN-ET | BARK | 83740 | 31840 | 51900 | OK |   | 1 |
| 418230 | 2025-10-06 | 07:06 | Seminole Fiber Transport | 147 | VAN-ET | BARK | 83840 | 32320 | 51520 | OK |   | 1 |
| 418231 | 2025-10-06 | 07:12 | Timberline Chip Haulers | 279 | VAN-ET | CHIP-PINE | 79380 | 32160 | 47220 | OK |   | 1 |
| 418232 | 2025-10-06 | 07:13 | Big Pine Logging | 204 | LOG | ROUNDWOOD | 77820 | 29940 | 47880 | OK |   | 0 |
| 418233 | 2025-10-06 | 07:20 | Flint River Hauling | 362 | VAN-ET | BARK | 82820 | 32000 | 50820 | OK |   | 1 |
| 418234 | 2025-10-06 | 07:21 | Seminole Fiber Transport | 371 | VAN-WF | CHIP-PINE | 85640 | 33860 | 51780 | OK |   | 0 |
| 418235 | 2025-10-06 | 07:21 | Flint River Hauling | 270 | VAN-WF | CHIP-PINE | 82080 | 33500 | 48580 | OK |   | 0 |
| 418236 | 2025-10-06 | 07:24 | Seminole Fiber Transport | 127 | VAN-ET | CHIP-PINE | 84980 | 31760 | 53220 | OK |   | 1 |
| 418237 | 2025-10-06 | 07:26 | Timberline Chip Haulers | 367 | VAN-ET | CHIP-PINE | 83940 | 31340 | 52600 | OK |   | 1 |
| 418238 | 2025-10-06 | 07:29 | Flint River Hauling | 193 | VAN-ET | CHIP-PINE | 80720 | 32060 | 48660 | OK |   | 1 |
| 418239 | 2025-10-06 | 07:30 | R&amp;K Trucking | 393 | VAN-ET | CHIP-PINE | 73480 | 31220 | 42260 | OK |   | 1 |
| 418240 | 2025-10-06 | 07:31 | Seminole Fiber Transport | 156 | VAN-ET | CHIP-PINE | 76920 | 31440 | 45480 | OK |   | 1 |
| 418241 | 2025-10-06 | 07:35 | Timberline Chip Haulers | 114 | VAN-ET | BARK | 85440 | 32440 | 53000 | OK |   | 1 |
| 418242 | 2025-10-06 | 07:36 | Seminole Fiber Transport | 258 | VAN-ET | SAWDUST-GRN | 82880 | 31960 | 50920 | OK |   | 1 |
| 418243 | 2025-10-06 | 07:38 | Seminole Fiber Transport | 335 | VAN-ET | CHIP-PINE | 81820 | 30780 | 51040 | OK |   | 1 |
| 418244 | 2025-10-06 | 07:40 | Timberline Chip Haulers | 387 | VAN-ET | SAWDUST-GRN | 84680 | 32160 | 52520 | OK |   | 1 |
| 418245 | 2025-10-06 | 07:41 | Flint River Hauling | 216 | VAN-ET | CHIP-PINE | 82440 | 32980 | 49460 | OK |   | 1 |
| 418246 | 2025-10-06 | 07:41 | Timberline Chip Haulers | 169 | VAN-ET | CHIP-PINE | 78720 | 31900 | 46820 | OK |   | 1 |
| 418247 | 2025-10-06 | 07:49 | Timberline Chip Haulers | 250 | VAN-ET | SAWDUST-GRN | 80180 | 31080 | 49100 | OK |   | 1 |
| 418248 | 2025-10-06 | 07:50 | R&amp;K Trucking | 325 | VAN-ET | SAWDUST-GRN | 82440 | 31540 | 50900 | OK |   | 1 |
| 418249 | 2025-10-06 | 07:51 | Timberline Chip Haulers | 272 | VAN-ET | CHIP-PINE | 80140 | 31360 | 48780 | OK |   | 1 |
| 418250 | 2025-10-06 | 07:53 | Timberline Chip Haulers | 326 | VAN-ET | CHIP-PINE | 77240 | 32060 | 45180 | OK |   | 1 |
| 418251 | 2025-10-06 | 07:53 | Seminole Fiber Transport | 216 | VAN-ET | BARK | 79080 | 33000 | 46080 | OK |   | 1 |
| 418252 | 2025-10-06 | 07:56 | Miller Cty Logging | 346 | LOG | ROUNDWOOD | 77320 | 30400 | 46920 | OK |   | 0 |
| 418253 | 2025-10-06 | 08:02 | Timberline Chip Haulers | 212 | VAN-ET | CHIP-PINE | 81900 | 31900 | 50000 | OK |   | 1 |
| 418254 | 2025-10-06 | 08:18 | Timberline Chip Haulers | 101 | VAN-WF | CHIP-PINE | 83160 | 34180 | 48980 | OK |   | 0 |
| 418255 | 2025-10-06 | 08:23 | Seminole Fiber Transport | 207 | VAN-ET | CHIP-PINE | 75520 | 31660 | 43860 | OK |   | 1 |
| 418256 | 2025-10-06 | 08:27 | R&amp;K Trucking | 125 | VAN-ET | CHIP-PINE | 79000 | 31700 | 47300 | OK |   | 1 |
| 418257 | 2025-10-06 | 08:42 | Seminole Fiber Transport | 193 | VAN-ET | CHIP-PINE | 85880 | 32020 | 53860 | OK |   | 1 |
| 418258 | 2025-10-06 | 08:50 | Timberline Chip Haulers | 241 | VAN-ET | SAWDUST-GRN | 80240 | 31480 | 48760 | OK |   | 1 |
| 418259 | 2025-10-06 | 08:53 | R&amp;K Trucking | 186 | VAN-ET | BARK | 86360 | 31400 | 54960 | OK |   | 1 |
| 418260 | 2025-10-06 | 08:58 | Timberline Chip Haulers | 398 | VAN-ET | CHIP-PINE | 86020 | 32920 | 53100 | OK |   | 1 |
| 418261 | 2025-10-06 | 09:01 | Timberline Chip Haulers | 315 | VAN-ET | CHIP-PINE | 80340 | 32100 | 48240 | OK |   | 1 |
| 418262 | 2025-10-06 | 09:05 | Seminole Fiber Transport | 213 | VAN-ET | CHIP-PINE | 81280 | 32960 | 48320 | OK |   | 1 |
| 418263 | 2025-10-06 | 09:09 | Seminole Fiber Transport | 332 | VAN-WF | BARK | 88340 | 33860 | 54480 | OK |   | 0 |

… (3,588 more rows in the original file)

**Sheet: Press\_log**

| TD-2 pressure and tilt log, 14 May 2025: what the platform weighs and when the load leaves |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from TD2\_pressure\_log\_2025-05-14.csv (PT-1 at the cylinder port, both cylinders common). Columns F to N are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. By cycle |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Ticket | Product | Gross, lb | Tare, lb | Peak PT-1, psi | Peak in stage 3, psi | Payload still aboard: mean, tilt &lt; 35 | mean, 40.5 to 43 | mean, 45 and above | Highest tilt with &gt; 90% aboard | Lowest tilt with &lt; 10% aboard | Stage 3 peak carried to T3-100, psi | Over 2,000 psi rating? |
| 1 |   | PLATFORM ONLY |   |   | 994 | 994 |   |   |   |   |   |   |   |
| 2 | 88214 | CHIP-PINE | 79460 | 31900 | 1577 | 1577 | 1.0015 | 0.2958 | -0.0037 | 36.1 | 43.6 | 1809.6 | under |
| 3 | 88216 | SAWDUST-GRN | 81220 | 32140 | 1824 | 1824 | 1.0052 | 0.9787 | 0.5214 | 51.6 | 57.8 | 2093.04 | OVER |
| 4 | 88219 | CHIP-PINE | 77900 | 31760 | 1613 | 1613 | 0.9977 | 0.4258 | -0.0031 | 37.4 | 45.4 | 1850.91 | under |
| 5 | 88223 | BARK | 83340 | 32300 | 1855 | 1855 | 1.0017 | 1.0193 | 0.7899 | 55.7 | 62.1 | 2128.61 | OVER |
| 6 | 88225 | CHIP-PINE | 80620 | 31980 | 1533 | 1533 | 0.9988 | 0.1596 | -0.0083 | 34.8 | 43.4 | 1759.11 | under |
| 7 | 88227 | BARK | 80980 | 32060 | 1811 | 1811 | 0.9996 | 0.9483 | 0.9941 | 62.1 | not by 62 | 2078.12 | OVER |
| 8 | 88231 | SAWDUST-GRN | 79880 | 32200 | 1816 | 1816 | 1.0025 | 0.9814 | 0.3222 | 47.6 | 53.5 | 2083.86 | OVER |
| B. Platform weight, from the empty stroke (cycle 1) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Added weight since 1998, mean of all raising samples, lb |   |   |   |   |   |   | 12575 |   |   |   |   |   |   |
| Added weight from the 2011 repair entry, lb (Inputs) |   |   |   |   |   |   | 12705 |   |   |   |   |   |   |
| Difference as a share of the platform |   |   |   |   |   |   | -0.0017 |   |   |   |   |   |   |
| Chips: highest tilt at which any chip van still showed 10% aboard, deg |   |   |   |   |   |   | 43.6 |   |   |   |   |   |   |
| Lowering heat from the log, HP-s a cycle (Power\_Heat C35) |   |   |   |   |   |   | 6132.78 | 188.325 | gal, old cylinders |   |   |   |   |
| Lowering efficiency seen in cycle 1 (measured load / calculated load) |   |   |   |   |   |   | 0.9394 |   |   |   |   |   |   |
| How to read it. Moment = 2 x pressure x plunger area x 0.94 x lever arm. Column L takes off the 1998 platform and divides what is left by the overlay's arm. Column M takes off today's platform and the empty truck and divides by the payload's moment: 1 = load all aboard, 0 = empty. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle 7 (packed bark) was still full at 62 deg on the way up and held about 1,090 psi for the first 26 s at full tilt. It is the reason the design load keeps the whole payload aboard to 63 deg. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Elapsed, s | Tilt, deg | PT-1, psi | Valve | Pin to pin, in | Lever arm, in | HT-3 stage | Area, sq in | Moment held, ft-lb | 1998 platform moment, ft-lb | Added weight, lb (cycle 1) | Payload aboard, fraction | Lowering efficiency |
| 1 | 0 | 0 | 14 | REST | 157.848 | 342.101 | 1 | 86.5901 |   | 2170000 |   |   |   |
| 1 | 2 | 0.1 | 20 | REST | 158.445 | 342.046 | 1 | 86.5901 |   | 2,170,104.91 |   |   |   |
| 1 | 4 | 0 | 22 | REST | 157.848 | 342.101 | 1 | 86.5901 |   | 2170000 |   |   |   |
| 1 | 6 | 0.1 | 572 | RAISE | 158.445 | 342.046 | 1 | 86.5901 | 2,654,152.73 | 2,170,104.91 | 12908 |   |   |
| 1 | 8 | 0.7 | 564 | RAISE | 162.025 | 341.708 | 1 | 86.5901 | 2,614,441.32 | 2,170,595.51 | 11836.8 |   |   |
| 1 | 10 | 1.8 | 573 | RAISE | 168.579 | 341.05 | 1 | 86.5901 | 2,651,044.92 | 2,170,876.70 | 12810.8 |   |   |
| 1 | 12 | 2.4 | 572 | RAISE | 172.149 | 340.671 | 1 | 86.5901 | 2,643,479.91 | 2,170,692.83 | 12618.7 |   |   |
| 1 | 14 | 3.3 | 569 | RAISE | 177.495 | 340.078 | 1 | 86.5901 | 2,625,037.90 | 2,169,970.71 | 12155.3 |   |   |
| 1 | 16 | 4.1 | 569 | RAISE | 182.24 | 339.526 | 1 | 86.5901 | 2,620,780.43 | 2,168,879.34 | 12081.6 |   |   |
| 1 | 18 | 5.1 | 574 | RAISE | 188.16 | 338.805 | 1 | 86.5901 | 2,638,198.14 | 2,166,920.56 | 12617.4 |   |   |
| 1 | 20 | 5.8 | 578 | RAISE | 192.296 | 338.281 | 1 | 86.5901 | 2,652,469.48 | 2,165,156.63 | 13061.9 |   |   |
| 1 | 22 | 6.8 | 564 | RAISE | 198.193 | 337.504 | 1 | 86.5901 | 2,582,275.26 | 2,162,076.20 | 11284.7 |   |   |
| 1 | 24 | 7.5 | 569 | RAISE | 202.313 | 336.94 | 1 | 86.5901 | 2,600,819.93 | 2,159,527.97 | 11869.3 |   |   |
| 1 | 26 | 8.4 | 567 | RAISE | 207.6 | 336.193 | 1 | 86.5901 | 2,585,933.56 | 2,155,778.11 | 11595.2 |   |   |
| 1 | 28 | 9.3 | 576 | RAISE | 212.875 | 335.422 | 1 | 86.5901 | 2,620,948.93 | 2,151,496.34 | 12685.5 |   |   |
| 1 | 30 | 10.1 | 569 | RAISE | 217.553 | 334.715 | 1 | 86.5901 | 2,583,642.11 | 2,147,244.64 | 11820.4 |   |   |
| 1 | 32 | 10.9 | 568 | RAISE | 222.222 | 333.989 | 1 | 86.5901 | 2,573,508.88 | 2,142,574.32 | 11702.7 |   |   |
| 1 | 34 | 11.7 | 578 | RAISE | 226.88 | 333.244 | 1 | 86.5901 | 2,612,978.50 | 2,137,486.31 | 12948.8 |   |   |
| 1 | 36 | 12.6 | 584 | RAISE | 232.108 | 332.385 | 1 | 86.5901 | 2,633,290.33 | 2,131,264.25 | 13717.7 |   |   |
| 1 | 38 | 13.6 | 561 | RAISE | 237.9 | 331.402 | 1 | 86.5901 | 2,522,103.64 | 2,123,734.18 | 10929.6 |   |   |
| 1 | 40 | 14.4 | 567 | RAISE | 242.522 | 330.595 | 1 | 86.5901 | 2,542,874.79 | 2,117,244.23 | 11718.3 |   |   |
| 1 | 42 | 15.3 | 575 | RAISE | 247.708 | 329.667 | 1 | 86.5901 | 2,571,509.27 | 2,109,449.73 | 12774.3 |   |   |
| 1 | 44 | 16 | 572 | RAISE | 251.731 | 328.929 | 1 | 86.5901 | 2,552,367.76 | 2,103,027.40 | 12465.3 |   |   |
| 1 | 46 | 17 | 580 | RAISE | 257.462 | 327.852 | 1 | 86.5901 | 2,579,589.09 | 2,093,308.37 | 13560 |   |   |
| 1 | 48 | 17.8 | 577 | RAISE | 262.034 | 326.97 | 1 | 86.5901 | 2,559,347.53 | 2,085,073.89 | 13283.2 |   |   |
| 1 | 50 | 18.7 | 775 | RAISE | 267.162 | 325.958 | 2 | 63.6173 | 2,517,764.75 | 2,075,324.31 | 12456 |   |   |
| 1 | 52 | 19.9 | 786 | RAISE | 273.974 | 324.575 | 2 | 63.6173 | 2,542,665.92 | 2,061,528.77 | 13645.1 |   |   |
| 1 | 54 | 21.2 | 790 | RAISE | 281.321 | 323.034 | 2 | 63.6173 | 2,543,470.63 | 2,045,563.37 | 14241.3 |   |   |
| 1 | 56 | 22.4 | 777 | RAISE | 288.072 | 321.572 | 2 | 63.6173 | 2,490,295.50 | 2,029,891.26 | 13279.4 |   |   |
| 1 | 58 | 23.6 | 764 | RAISE | 294.791 | 320.073 | 2 | 63.6173 | 2,437,215.78 | 2,013,328.76 | 12335.3 |   |   |
| 1 | 60 | 24.8 | 774 | RAISE | 301.479 | 318.537 | 2 | 63.6173 | 2,457,268.10 | 1,995,883.16 | 13553.5 |   |   |
| 1 | 62 | 26 | 763 | RAISE | 308.134 | 316.965 | 2 | 63.6173 | 2,410,387.75 | 1,977,562.09 | 12841.7 |   |   |
| 1 | 64 | 27.2 | 762 | RAISE | 314.755 | 315.356 | 2 | 63.6173 | 2,395,011.23 | 1,958,373.60 | 13091.4 |   |   |
| 1 | 66 | 28.4 | 753 | RAISE | 321.343 | 313.711 | 2 | 63.6173 | 2,354,380.95 | 1,938,326.10 | 12612.8 |   |   |
| 1 | 68 | 29.7 | 750 | RAISE | 328.44 | 311.889 | 2 | 63.6173 | 2,331,382.38 | 1,915,648.82 | 12762.9 |   |   |
| 1 | 70 | 30.9 | 751 | RAISE | 334.955 | 310.171 | 2 | 63.6173 | 2,321,627.67 | 1,893,840.40 | 13294.6 |   |   |
| 1 | 72 | 32.1 | 731 | RAISE | 341.433 | 308.417 | 2 | 63.6173 | 2,247,024.05 | 1,871,201.28 | 11830.6 |   |   |
| 1 | 74 | 33.4 | 741 | RAISE | 348.408 | 306.478 | 2 | 63.6173 | 2,263,443.38 | 1,845,749.67 | 13342 |   |   |

… (893 more rows in the original file)

**Sheet: Pressure**

| Cylinder pressure at each stage change, the points where it peaks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pressure jumps when a smaller plunger takes over, then falls as the platform rises. These are exact stage-change points; the full curve is on sheet Lift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Load cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | Gross, lb | Tare, lb | Payload, lb | Overlay counted | Payload aboard above 40 deg | Where from |   |   |   |   |   |   |   |   |
| 1 Proposal |   | 80000 | 32000 | 48000 | 0 | 0 | TRE 25-118 s.4: legal truck, 1998 platform, load gone by 40 deg |   |   |   |   |   |   |   |   |
| 2 Legal |   | 80000 | 32000 | 48000 | 1 | 1 | Same truck on the platform as it is today, load aboard |   |   |   |   |   |   |   |   |
| 3 Heaviest |   | 94700 | 32820 | 61880 | 1 | 1 | Van in the export that needs the most pressure (Queue column I). Load aboard |   |   |   |   |   | 420600 | is its ticket number |   |
| 4 Nameplate |   | 100000 | 32820 | 67180 | 1 | 1 | TD-2 nameplate limit, load aboard |   |   |   |   |   |   |   |   |
| B. Pressure at the start of each stage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Stage | Pin to pin, in | Tilt, deg | Lever arm, in | Area, sq in | Platform moment (1998), ft-lb | Overlay moment, ft-lb | Empty truck, ft-lb per lb | Payload, ft-lb per lb | Load per cylinder 1, lb | Load 2, lb | Load 3, lb | Load 4, lb | psi 1 Proposal | psi 2 Legal |
| T3-100 | 1 | 157.848 | 0 | 342.101 | 78.5 | 2170000 | 476438 | 44.5 | 27 | 85764.1 | 94120.2 | 101333 | 103843 | 1162.27 | 1275.51 |
| T3-100 | 2 | 266 | 18.4958 | 326.19 | 56.7 | 2,077,581.20 | 451828 | 40.9325 | 22.9089 | 82535.6 | 90846.7 | 97312.9 | 99546.3 | 1548.57 | 1704.5 |
| T3-100 | 3 | 384 | 40.1705 | 295.734 | 38.5 | 1,698,152.06 | 364059 | 31.4234 | 15.1484 | 54854.1 | 76992.6 | 81781.3 | 83410.2 | 1515.73 | 2127.46 |
| T3-115 | 1 | 157.848 | 0 | 342.101 | 103.9 | 2170000 | 476438 | 44.5 | 27 | 85764.1 | 94120.2 | 101333 | 103843 | 878.137 | 963.694 |
| T3-115 | 2 | 269 | 19.0233 | 325.589 | 74.7 | 2,071,697.41 | 450418 | 40.7659 | 22.7548 | 82344.9 | 90645.2 | 97081.5 | 99304 | 1172.7 | 1290.91 |
| T3-115 | 3 | 387 | 40.7527 | 294.76 | 53.5 | 1,684,322.81 | 360918 | 31.0991 | 14.9047 | 54542.5 | 76452.1 | 81182.2 | 82790.2 | 1084.56 | 1520.22 |
| T3-130 | 1 | 159.5 | 0.2767 | 341.948 | 132.7 | 2,170,274.15 | 476432 | 44.4802 | 26.9586 | 85761.3 | 94121.1 | 101327 | 103834 | 687.532 | 754.55 |
| T3-130 | 2 | 277.5 | 20.523 | 323.842 | 99.4 | 2,054,008.98 | 446199 | 40.2733 | 22.3064 | 81770.6 | 90037.6 | 96385.8 | 98576.2 | 875.151 | 963.629 |
| T3-130 | 3 | 395.5 | 42.4128 | 291.941 | 70.9 | 1,643,937.19 | 351756 | 30.1567 | 14.2012 | 53619.4 | 74858.2 | 79417.5 | 80964.4 | 804.54 | 1123.22 |
| T4-115 | 1 | 157.848 | 0 | 342.101 | 103.9 | 2170000 | 476438 | 44.5 | 27 | 85764.1 | 94120.2 | 101333 | 103843 | 878.137 | 963.694 |
| T4-115 | 2 | 227 | 11.7207 | 333.225 | 74.7 | 2,137,349.34 | 466504 | 42.7596 | 24.7103 | 84479 | 92878.8 | 99685.8 | 102044 | 1203.1 | 1322.72 |
| T4-115 | 3 | 320 | 28.1548 | 314.05 | 53.5 | 1,942,491.38 | 420063 | 37.3471 | 19.7945 | 78097.1 | 86122.5 | 91956.7 | 93961 | 1552.93 | 1712.52 |
| T4-115 | 4 | 413 | 45.8833 | 285.849 | 35.8 | 1,555,096.20 | 331659 | 28.1057 | 12.6929 | 51519.9 | 71269.9 | 75451.7 | 76863.7 | 1530.96 | 2117.85 |
| C. The proposal's own table, worked again from its own inputs (section 4): geometry and arithmetic agree |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Pin to pin | Tilt | Lever arm | Area | Printed pin to pin | Printed lever arm | Printed force | Printed psi | Force here | psi here | Difference, psi |   |   |   |
|   |   | 157.848 | 0 | 342.101 | 78.5 | 157.8 | 342.1 | 85764 | 1162 | 85764.1 | 1162.27 | 0.2726 |   |   |   |
|   |   | 266.024 | 18.5 | 326.185 | 56.7 | 266 | 326.2 | 82534 | 1547 | 82534.1 | 1548.54 | 1.5411 |   |   |   |
|   |   | 330.072 | 30 | 311.463 | 56.7 | 330.1 | 311.5 | 77015 | 1444 | 77014.5 | 1444.98 | 0.9795 |   |   |   |
|   |   | 372.729 | 38 | 299.295 | 56.7 | 372.7 | 299.3 | 71399 | 1339 | 71398.8 | 1339.61 | 0.6147 |   |   |   |
|   |   | 384.152 | 40.2 | 295.685 | 38.5 | 384.2 | 295.7 | 54838 | 1516 | 54838.5 | 1515.29 | -0.706 |   |   |   |
|   |   | 433.268 | 50 | 278.277 | 38.5 | 433.3 | 278.3 | 48720 | 1347 | 48720.2 | 1346.23 | -0.7672 |   |   |   |
|   |   | 493.496 | 63 | 252.038 | 38.5 | 493.5 | 252 | 37443 | 1035 | 37442.9 | 1034.62 | -0.3804 |   |   |   |
| D. Which vans in the export the T3-100 cannot lift past stage 3 (Queue column H, load aboard) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bark and sawdust vans |   |   |   |   | 1057 |   |   |   |   |   |   |   |   |   |   |
| of these, needing more than the 2,000 psi rating |   |   |   |   | 1057 |   |   |   |   |   |   |   |   |   |   |
| least and most any of them needs, psi |   |   |   |   | 2058.93 | 2259.78 |   |   |   |   |   |   |   |   |   |
| share of all end-tip vans |   |   |   |   | 0.3678 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lift**

| Full travel, heaviest van in the export, payload aboard to full tilt |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Half-degree steps. Load from moments about the hinge, shared by two cylinders; pressure = load / area / 0.94; stage from pin-to-pin length; allowable thrust interpolated from TC-410 s.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Van: gross, lb |   | 94700 | tare, lb | 32820 |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Relief used for stall, psi: |   |   |   |   | 2000 |   |   |   |   |
| Tilt, deg | Pin to pin, in | Lever arm, in | Platform moment, ft-lb | Empty truck, ft-lb | Payload, ft-lb | Load per cylinder, lb | T3-100 stage | T3-100 psi needed | T3-100 allowable thrust, lb | T3-100 thrust used | T3-100 thrust used if stalled at relief | T3-115 stage | T3-115 psi needed | T3-115 allowable thrust, lb | T3-115 thrust used |
| 0 | 157.848 | 342.101 | 2,646,437.50 | 1460490 | 1670760 | 101333 | 1 | 1373.26 | 157000 | 0.6454 | 1 | 1 | 1037.55 | 207000 | 0.4895 |
| 0.5 | 160.832 | 341.822 | 2,646,877.78 | 1,459,288.77 | 1,666,106.40 | 101321 | 1 | 1373.09 | 157000 | 0.6454 | 1 | 1 | 1037.42 | 207000 | 0.4895 |
| 1 | 163.814 | 341.533 | 2,647,116.48 | 1,457,976.41 | 1,661,325.92 | 101304 | 1 | 1372.86 | 157000 | 0.6452 | 1 | 1 | 1037.25 | 207000 | 0.4894 |
| 1.5 | 166.793 | 341.234 | 2,647,153.60 | 1,456,553.02 | 1,656,418.92 | 101282 | 1 | 1372.57 | 157000 | 0.6451 | 1 | 1 | 1037.02 | 207000 | 0.4893 |
| 2 | 169.769 | 340.925 | 2,646,989.13 | 1,455,018.70 | 1,651,385.78 | 101255 | 1 | 1372.21 | 157000 | 0.6449 | 1 | 1 | 1036.75 | 207000 | 0.4892 |
| 2.5 | 172.743 | 340.606 | 2,646,623.08 | 1,453,373.58 | 1,646,226.88 | 101223 | 1 | 1371.78 | 157000 | 0.6447 | 1 | 1 | 1036.42 | 207000 | 0.489 |
| 3 | 175.714 | 340.279 | 2,646,055.48 | 1,451,617.78 | 1,640,942.62 | 101187 | 1 | 1371.28 | 157000 | 0.6445 | 1 | 1 | 1036.05 | 207000 | 0.4888 |
| 3.5 | 178.682 | 339.942 | 2,645,286.37 | 1,449,751.44 | 1,635,533.38 | 101145 | 1 | 1370.71 | 157000 | 0.6442 | 1 | 1 | 1035.62 | 207000 | 0.4886 |
| 4 | 181.647 | 339.596 | 2,644,315.81 | 1,447,774.69 | 1,629,999.60 | 101098 | 1 | 1370.08 | 157000 | 0.6439 | 1 | 1 | 1035.14 | 207000 | 0.4884 |
| 4.5 | 184.609 | 339.242 | 2,643,143.88 | 1,445,687.69 | 1,624,341.69 | 101046 | 1 | 1369.37 | 157000 | 0.6436 | 1 | 1 | 1034.61 | 207000 | 0.4881 |
| 5 | 187.568 | 338.879 | 2,641,770.66 | 1,443,490.59 | 1,618,560.08 | 100989 | 1 | 1368.59 | 157000 | 0.6432 | 1 | 1 | 1034.02 | 207000 | 0.4879 |
| 5.5 | 190.524 | 338.508 | 2,640,196.26 | 1,441,183.56 | 1,612,655.20 | 100926 | 1 | 1367.75 | 157000 | 0.6428 | 1 | 1 | 1033.38 | 207000 | 0.4876 |
| 6 | 193.476 | 338.128 | 2,638,420.80 | 1,438,766.79 | 1,606,627.52 | 100858 | 1 | 1366.82 | 157000 | 0.6424 | 1 | 1 | 1032.68 | 207000 | 0.4872 |
| 6.5 | 196.425 | 337.74 | 2,636,444.42 | 1,436,240.44 | 1,600,477.49 | 100785 | 1 | 1365.83 | 157000 | 0.6419 | 1 | 1 | 1031.93 | 207000 | 0.4869 |
| 7 | 199.371 | 337.344 | 2,634,267.26 | 1,433,604.72 | 1,594,205.57 | 100706 | 1 | 1364.76 | 157000 | 0.6414 | 1 | 1 | 1031.12 | 207000 | 0.4865 |
| 7.5 | 202.313 | 336.94 | 2,631,889.48 | 1,430,859.83 | 1,587,812.25 | 100621 | 1 | 1363.62 | 157000 | 0.6409 | 1 | 1 | 1030.26 | 207000 | 0.4861 |
| 8 | 205.252 | 336.529 | 2,629,311.28 | 1,428,005.97 | 1,581,298.01 | 100531 | 1 | 1362.4 | 157000 | 0.6403 | 1 | 1 | 1029.34 | 207000 | 0.4857 |
| 8.5 | 208.186 | 336.109 | 2,626,532.85 | 1,425,043.36 | 1,574,663.35 | 100436 | 1 | 1361.11 | 157000 | 0.6397 | 1 | 1 | 1028.36 | 207000 | 0.4852 |
| 9 | 211.118 | 335.682 | 2,623,554.40 | 1,421,972.23 | 1,567,908.77 | 100335 | 1 | 1359.74 | 157000 | 0.6391 | 1 | 1 | 1027.33 | 207000 | 0.4847 |
| 9.5 | 214.045 | 335.247 | 2,620,376.15 | 1,418,792.81 | 1,561,034.79 | 100228 | 1 | 1358.29 | 157000 | 0.6384 | 1 | 1 | 1026.24 | 207000 | 0.4842 |
| 10 | 216.969 | 334.804 | 2,616,998.35 | 1,415,505.34 | 1,554,041.93 | 100116 | 1 | 1356.77 | 157000 | 0.6377 | 1 | 1 | 1025.09 | 207000 | 0.4837 |
| 10.5 | 219.889 | 334.354 | 2,613,421.26 | 1,412,110.08 | 1,546,930.73 | 99998 | 1 | 1355.17 | 157000 | 0.6369 | 1 | 1 | 1023.88 | 207000 | 0.4831 |
| 11 | 222.804 | 333.897 | 2,609,645.15 | 1,408,607.28 | 1,539,701.72 | 99874.3 | 1 | 1353.49 | 157000 | 0.6361 | 1 | 1 | 1022.61 | 207000 | 0.4825 |
| 11.5 | 225.716 | 333.432 | 2,605,670.30 | 1,404,997.21 | 1,532,355.45 | 99744.8 | 1 | 1351.74 | 157000 | 0.6353 | 1 | 1 | 1021.28 | 207000 | 0.4819 |
| 12 | 228.624 | 332.96 | 2,601,497.02 | 1,401,280.14 | 1,524,892.49 | 99609.5 | 1 | 1349.91 | 157000 | 0.6345 | 1 | 1 | 1019.9 | 207000 | 0.4812 |
| 12.5 | 231.528 | 332.481 | 2,597,125.62 | 1,397,456.36 | 1,517,313.41 | 99468.4 | 1 | 1347.99 | 157000 | 0.6336 | 1 | 1 | 1018.45 | 207000 | 0.4805 |
| 13 | 234.427 | 331.995 | 2,592,556.44 | 1,393,526.16 | 1,509,618.77 | 99321.4 | 1 | 1346 | 157000 | 0.6326 | 1 | 1 | 1016.95 | 207000 | 0.4798 |
| 13.5 | 237.322 | 331.501 | 2,587,789.83 | 1,389,489.84 | 1,501,809.18 | 99168.6 | 1 | 1343.93 | 157000 | 0.6316 | 1 | 1 | 1015.39 | 207000 | 0.4791 |
| 14 | 240.213 | 331.001 | 2,582,826.15 | 1,385,347.70 | 1,493,885.21 | 99009.9 | 1 | 1341.78 | 157000 | 0.6306 | 1 | 1 | 1013.76 | 207000 | 0.4783 |
| 14.5 | 243.099 | 330.493 | 2,577,665.78 | 1,381,100.06 | 1,485,847.48 | 98845.2 | 1 | 1339.55 | 157000 | 0.6296 | 1 | 1 | 1012.07 | 207000 | 0.4775 |
| 15 | 245.981 | 329.979 | 2,572,309.11 | 1,376,747.25 | 1,477,696.59 | 98674.6 | 1 | 1337.23 | 157000 | 0.6285 | 1 | 1 | 1010.33 | 207000 | 0.4767 |
| 15.5 | 248.858 | 329.457 | 2,566,756.55 | 1,372,289.59 | 1,469,433.17 | 98498 | 1 | 1334.84 | 157000 | 0.6274 | 1 | 1 | 1008.52 | 207000 | 0.4758 |
| 16 | 251.731 | 328.929 | 2,561,008.52 | 1,367,727.42 | 1,461,057.85 | 98315.3 | 1 | 1332.37 | 157000 | 0.6262 | 1 | 1 | 1006.65 | 207000 | 0.475 |
| 16.5 | 254.599 | 328.394 | 2,555,065.45 | 1,363,061.10 | 1,452,571.27 | 98126.7 | 1 | 1329.81 | 157000 | 0.625 | 1 | 1 | 1004.72 | 207000 | 0.474 |
| 17 | 257.462 | 327.852 | 2,548,927.81 | 1,358,290.98 | 1,443,974.06 | 97931.9 | 1 | 1327.17 | 157000 | 0.6238 | 1 | 1 | 1002.72 | 207000 | 0.4731 |
| 17.5 | 260.321 | 327.303 | 2,542,596.06 | 1,353,417.41 | 1,435,266.90 | 97731.1 | 1 | 1324.45 | 157000 | 0.6225 | 1 | 1 | 1000.67 | 207000 | 0.4721 |
| 18 | 263.175 | 326.747 | 2,536,070.68 | 1,348,440.78 | 1,426,450.43 | 97524.2 | 1 | 1321.65 | 157000 | 0.6212 | 1 | 1 | 998.548 | 207000 | 0.4711 |
| 18.5 | 266.024 | 326.185 | 2,529,352.17 | 1,343,361.46 | 1,417,525.33 | 97311.1 | 2 | 1825.79 | 157000 | 0.6198 | 0.7223 | 1 | 996.366 | 207000 | 0.4701 |
| 19 | 268.868 | 325.616 | 2,522,441.04 | 1,338,179.84 | 1,408,492.28 | 97091.9 | 2 | 1821.68 | 157000 | 0.6184 | 0.7223 | 1 | 994.122 | 207000 | 0.469 |
| 19.5 | 271.707 | 325.04 | 2,515,337.82 | 1,332,896.31 | 1,399,351.97 | 96866.5 | 2 | 1817.45 | 157000 | 0.617 | 0.7223 | 2 | 1379.51 | 207000 | 0.468 |
| 20 | 274.541 | 324.458 | 2,508,043.04 | 1,327,511.27 | 1,390,105.09 | 96634.8 | 2 | 1813.1 | 157000 | 0.6155 | 0.7223 | 2 | 1376.21 | 207000 | 0.4668 |
| 20.5 | 277.37 | 323.869 | 2,500,557.26 | 1,322,025.14 | 1,380,752.35 | 96396.9 | 2 | 1808.64 | 157000 | 0.614 | 0.7223 | 2 | 1372.82 | 207000 | 0.4657 |
| 21 | 280.193 | 323.274 | 2,492,881.06 | 1,316,438.33 | 1,371,294.46 | 96152.8 | 2 | 1804.06 | 157000 | 0.6124 | 0.7223 | 2 | 1369.35 | 207000 | 0.4645 |
| 21.5 | 283.012 | 322.672 | 2,485,015.02 | 1,310,751.27 | 1,361,732.14 | 95902.3 | 2 | 1799.36 | 157000 | 0.6108 | 0.7223 | 2 | 1365.78 | 207000 | 0.4633 |
| 22 | 285.825 | 322.063 | 2,476,959.73 | 1,304,964.39 | 1,352,066.12 | 95645.5 | 2 | 1794.54 | 157000 | 0.6092 | 0.7223 | 2 | 1362.12 | 207000 | 0.4621 |
| 22.5 | 288.633 | 321.449 | 2,468,715.81 | 1,299,078.14 | 1,342,297.14 | 95382.4 | 2 | 1789.61 | 157000 | 0.6075 | 0.7223 | 2 | 1358.38 | 207000 | 0.4608 |
| 23 | 291.435 | 320.827 | 2,460,283.89 | 1,293,092.95 | 1,332,425.93 | 95112.9 | 2 | 1784.55 | 157000 | 0.6058 | 0.7223 | 2 | 1354.54 | 207000 | 0.4595 |
| 23.5 | 294.232 | 320.199 | 2,451,664.61 | 1,287,009.29 | 1,322,453.25 | 94837 | 2 | 1779.37 | 157000 | 0.6041 | 0.7223 | 2 | 1350.61 | 207000 | 0.4581 |
| 24 | 297.024 | 319.565 | 2,442,858.63 | 1,280,827.62 | 1,312,379.87 | 94554.7 | 2 | 1774.08 | 157000 | 0.6023 | 0.7223 | 2 | 1346.59 | 207000 | 0.4568 |
| 24.5 | 299.81 | 318.925 | 2,433,866.61 | 1,274,548.41 | 1,302,206.54 | 94266 | 2 | 1768.66 | 157000 | 0.6004 | 0.7223 | 2 | 1342.48 | 207000 | 0.4554 |
| 25 | 302.59 | 318.278 | 2,424,689.25 | 1,268,172.13 | 1,291,934.04 | 93970.7 | 2 | 1763.12 | 157000 | 0.5985 | 0.7223 | 2 | 1338.27 | 207000 | 0.454 |
| 25.5 | 305.365 | 317.624 | 2,415,327.23 | 1,261,699.29 | 1,281,563.16 | 93669 | 2 | 1757.46 | 157000 | 0.5966 | 0.7223 | 2 | 1333.97 | 207000 | 0.4525 |
| 26 | 308.134 | 316.965 | 2,405,781.28 | 1,255,130.35 | 1,271,094.69 | 93360.7 | 2 | 1751.67 | 157000 | 0.5947 | 0.7223 | 2 | 1329.58 | 207000 | 0.451 |
| 26.5 | 310.897 | 316.299 | 2,396,052.12 | 1,248,465.84 | 1,260,529.41 | 93045.8 | 2 | 1745.77 | 157000 | 0.5926 | 0.7223 | 2 | 1325.1 | 207000 | 0.4495 |
| 27 | 313.654 | 315.627 | 2,386,140.49 | 1,241,706.25 | 1,249,868.14 | 92724.4 | 2 | 1739.74 | 157000 | 0.5906 | 0.7223 | 2 | 1320.52 | 207000 | 0.4479 |

… (75 more rows and more columns in the original file)

**Sheet: Cycle**

| Deck time for each scenario, and the waiting it produces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per scenario. Deck time = drive on + raise + hold + lower + drive off. Waiting results come from the matching column on sheet Queue, which runs all the vans through in order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Oil moved by each cylinder pair, gal (stage areas x travel between pins) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tilt | T3-100 | T3-115 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 63 | 167.932 | 225.635 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 50 | 147.856 | 197.737 |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Scenarios |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Scenario | Cylinder | Raise, gpm | Lower, gpm | Chip tilt, deg | Handling times\* | Arrivals\*\* | Cut, s | Oil, chips, gal | Oil, 63 deg, gal | Drive on, s | Hold chips, s | Hold bark, s | Hold sawdust, s | Drive off, s |
| 1 | Proposal as written: its own handling times | T3-100 | 130 | 180 | 63 | 1 | 1 | 0 | 167.932 | 167.932 | 45 | 30 | 30 | 30 | 30 |
| 2 | Proposal with measured handling (if it could lift) | T3-100 | 130 | 180 | 63 | 2 | 1 | 0 | 167.932 | 167.932 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 3 | T3-115, PU-125, all vans to 63 | T3-115 | 130 | 180 | 63 | 2 | 1 | 0 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 4 | OFFER. T3-115, PU-150, all vans to 63 | T3-115 | 175 | 180 | 63 | 2 | 1 | 0 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 5 | OFFER + chips stop short | T3-115 | 175 | 180 | 50 | 2 | 1 | 0 | 197.737 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 6 | OFFER + booking | T3-115 | 175 | 180 | 63 | 2 | 2 | 0 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 7 | OFFER + chips stop short + booking | T3-115 | 175 | 180 | 50 | 2 | 2 | 0 | 197.737 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 8 | As 7, but vans miss their slot by up to 20 min either way | T3-115 | 175 | 180 | 50 | 2 | 3 | 0 | 197.737 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 9 | As 4, obs 17 counted | T3-115 | 175 | 180 | 63 | 3 | 1 | 0 | 225.635 | 225.635 | 80.4828 | 35.45 | 80.5 | 47.8 | 47.0345 |
| 10 | As 5, obs 17 counted | T3-115 | 175 | 180 | 50 | 3 | 1 | 0 | 197.737 | 225.635 | 80.4828 | 35.45 | 80.5 | 47.8 | 47.0345 |
| 11 | As 7, obs 17 counted | T3-115 | 175 | 180 | 50 | 3 | 2 | 0 | 197.737 | 225.635 | 80.4828 | 35.45 | 80.5 | 47.8 | 47.0345 |
| 12 | As 4, the 28 stopwatch visits dealt out in turn, not averaged | T3-115 | 175 | 180 | 63 | 2 | 1 | 0 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 13 | As 4, all 29 visits dealt out in turn | T3-115 | 175 | 180 | 63 | 3 | 1 | 0 | 225.635 | 225.635 | 80.4828 | 35.45 | 80.5 | 47.8 | 47.0345 |
| 14 | As 4, every van faster by the trial cut | T3-115 | 175 | 180 | 63 | 2 | 1 | 31 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 15 | As 5, chips stop at 46 | T3-115 | 175 | 180 | 46 | 2 | 1 | 0 | 188.618 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 16 | As 5, chips stop at 55 | T3-115 | 175 | 180 | 55 | 2 | 1 | 0 | 208.792 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 17 | T3-115, PU-200 (not possible before 2028) | T3-115 | 230 | 180 | 63 | 2 | 1 | 0 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 18 | PU-200 and chips stop short (not possible before 2028) | T3-115 | 230 | 180 | 50 | 2 | 1 | 0 | 197.737 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 19 | As 4, raise and lower at the guaranteed limits, not the rated times | T3-115 | 175 | 180 | 63 | 2 | 1 | -15.4279 | 225.635 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| 20 | As 7, raise and lower at the guaranteed limits | T3-115 | 175 | 180 | 50 | 2 | 2 | -15.4279 | 197.737 | 225.635 | 67.9643 | 35.4211 | 80.5 | 47.8 | 46.9643 |
| \* 1 = proposal s.6; 2 = stopwatch means without observation 17; 3 = stopwatch means with it.   \*\* 1 = as weighed in; 2 = booked, no more than 12 in any 60 minutes; 3 = booked, with each van early or late by up to 20 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Waiting runs from weigh-in to driving on to the platform, first come first served, one van on the deck at a time, queue empty at opening each day (proposal P-3 neglects the drive from scale to dumper). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In scenarios 6, 7, 8 and 11 the wait is counted from the booked arrival. Time a hauler spends at home waiting for a slot is not waiting at the mill. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Queue**

| Every end-tip van in the export, run through TD-2 in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column B points to the row on Scale\_data. Columns S to AL are the wait in seconds for each scenario on sheet Cycle: wait = the previous van's arrival + its wait + its deck time - this van's arrival, not less than zero, and zero for the first van of the day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Control totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Product | Code | Vans here | Vans in Scale\_data |   |   |   |   |   |   |   |   |   |   |
|   |   | CHIP-PINE | 1 | 1817 | 1817 |   | Sum of gross, here and in Scale\_data |   |   | 234936380 | 234936380 | Vans over 80,000 lb |   | 0.7084 |   |
|   |   | BARK | 2 | 484 | 484 |   | Vans moved by booking, and share |   |   | 846 | 0.2944 | Heaviest, lb |   | 94860 |   |
|   |   | SAWDUST-GRN | 3 | 573 | 573 |   | Mean and longest move, min |   |   | 18.3933 | 88.3833 | Vans a year at this rate |   | 28740 |   |
|   |   | All |   | 2874 | 2874 | agrees | 95% of all vans move no more than, min |   |   | 31.2508 |   | Van needing most pressure: gross, tare, ticket |   | 94700 | 32820 |
| Booking rule (column J): a van may not arrive until 60 minutes after the 12th van before it. To test another cap, change the row offset of 12 in column J. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Scale\_data row | Date | Weigh-in, s after midnight | Product code | Gross, lb | Tare, lb | T3-100 psi at stage 3 start, load aboard | T3-115 psi at stage 3 start, load aboard | Booked arrival, s | Slip on booking, s | Slipped arrival (day x 86400 + s) | Same, in order | Van in that place | Deck time sc. 8, s | Van no. within its product |
| 418207 | 5 | 2025-10-06 | 18198 | 1 | 78840 | 32480 | 2121.98 | 1516.37 | 18198 | 1116 | 3968889714 | 3968888664 | 2 | 284.058 | 1 |
| 418208 | 6 | 2025-10-06 | 18540 | 1 | 80220 | 31440 | 2124.21 | 1517.88 | 18540 | -276 | 3968888664 | 3968889714 | 1 | 284.058 | 2 |
| 418209 | 7 | 2025-10-06 | 18989 | 1 | 80540 | 31720 | 2129.49 | 1521.65 | 18989 | 733 | 3968890122 | 3968889765 | 4 | 284.058 | 3 |
| 418210 | 8 | 2025-10-06 | 20024 | 1 | 81360 | 32220 | 2141.01 | 1529.87 | 20024 | -659 | 3968889765 | 3968890122 | 3 | 284.058 | 4 |
| 418211 | 9 | 2025-10-06 | 20366 | 2 | 88580 | 31940 | 2199.77 | 1571.59 | 20366 | 350 | 3968891116 | 3968891116 | 5 | 348.001 | 1 |
| 418213 | 11 | 2025-10-06 | 22274 | 1 | 83680 | 34740 | 2183.71 | 1560.39 | 22274 | -33 | 3968892641 | 3968892610 | 9 | 284.058 | 5 |
| 418214 | 12 | 2025-10-06 | 22745 | 2 | 84720 | 31940 | 2166.99 | 1548.31 | 22745 | 976 | 3968894121 | 3968892641 | 6 | 284.058 | 2 |
| 418215 | 13 | 2025-10-06 | 22845 | 3 | 81300 | 31720 | 2135.94 | 1526.23 | 22845 | -416 | 3968892829 | 3968892657 | 11 | 348.001 | 1 |
| 418217 | 15 | 2025-10-06 | 23009 | 1 | 80620 | 31780 | 2130.71 | 1522.52 | 23009 | -799 | 3968892610 | 3968892829 | 8 | 315.301 | 6 |
| 418218 | 16 | 2025-10-06 | 23122 | 1 | 79980 | 32100 | 2128.2 | 1520.76 | 23122 | 210 | 3968893732 | 3968893732 | 10 | 284.058 | 7 |
| 418219 | 17 | 2025-10-06 | 23439 | 2 | 79800 | 31360 | 2119.92 | 1514.82 | 23439 | -1182 | 3968892657 | 3968893903 | 13 | 284.058 | 3 |
| 418221 | 19 | 2025-10-06 | 23879 | 1 | 77180 | 31840 | 2102.05 | 1502.16 | 23879 | 836 | 3968895115 | 3968894121 | 7 | 348.001 | 8 |
| 418222 | 20 | 2025-10-06 | 24059 | 1 | 87900 | 31620 | 2191.08 | 1565.39 | 24059 | -556 | 3968893903 | 3968895115 | 12 | 284.058 | 9 |
| 418223 | 21 | 2025-10-06 | 24392 | 1 | 76440 | 31800 | 2095.4 | 1497.44 | 24392 | 453 | 3968895245 | 3968895169 | 16 | 284.058 | 10 |
| 418225 | 23 | 2025-10-06 | 24808 | 3 | 80340 | 32600 | 2135.82 | 1526.21 | 24808 | 70 | 3968895278 | 3968895245 | 14 | 284.058 | 2 |
| 418227 | 25 | 2025-10-06 | 25082 | 1 | 81200 | 32220 | 2139.65 | 1528.91 | 25082 | -313 | 3968895169 | 3968895278 | 15 | 315.301 | 11 |
| 418229 | 27 | 2025-10-06 | 25576 | 2 | 83740 | 31840 | 2157.76 | 1541.74 | 25576 | -696 | 3968895280 | 3968895280 | 17 | 348.001 | 4 |
| 418230 | 28 | 2025-10-06 | 25585 | 2 | 83840 | 32320 | 2162.99 | 1545.49 | 25874 | 313 | 3968896587 | 3968895666 | 19 | 284.058 | 5 |
| 418231 | 29 | 2025-10-06 | 25926 | 1 | 79380 | 32160 | 2123.65 | 1517.53 | 26345 | -1079 | 3968895666 | 3968896227 | 21 | 284.058 | 12 |
| 418233 | 31 | 2025-10-06 | 26420 | 2 | 82820 | 32000 | 2151.4 | 1537.24 | 26445 | 939 | 3968897784 | 3968896587 | 18 | 348.001 | 6 |
| 418236 | 34 | 2025-10-06 | 26663 | 1 | 84980 | 31760 | 2167.56 | 1548.69 | 26663 | -836 | 3968896227 | 3968897350 | 22 | 284.058 | 13 |
| 418237 | 35 | 2025-10-06 | 26777 | 1 | 83940 | 31340 | 2154.89 | 1539.67 | 26777 | 173 | 3968897350 | 3968897669 | 24 | 284.058 | 14 |
| 418238 | 36 | 2025-10-06 | 26993 | 1 | 80720 | 32060 | 2134.12 | 1524.96 | 27039 | 1182 | 3968898621 | 3968897784 | 20 | 348.001 | 15 |
| 418239 | 37 | 2025-10-06 | 27059 | 1 | 73480 | 31220 | 2064.97 | 1475.78 | 27479 | -210 | 3968897669 | 3968897799 | 26 | 348.001 | 16 |
| 418240 | 38 | 2025-10-06 | 27082 | 1 | 76920 | 31440 | 2096.19 | 1497.97 | 27659 | 799 | 3968898858 | 3968898106 | 28 | 284.058 | 17 |
| 418241 | 39 | 2025-10-06 | 27336 | 2 | 85440 | 32440 | 2177.67 | 1555.93 | 27992 | -593 | 3968897799 | 3968898621 | 23 | 284.058 | 7 |
| 418242 | 40 | 2025-10-06 | 27409 | 3 | 82880 | 31960 | 2151.55 | 1537.34 | 28408 | 416 | 3968899224 | 3968898858 | 25 | 284.058 | 3 |
| 418243 | 41 | 2025-10-06 | 27519 | 1 | 81820 | 30780 | 2131.78 | 1523.21 | 28682 | -976 | 3968898106 | 3968899224 | 27 | 315.301 | 18 |
| 418244 | 42 | 2025-10-06 | 27647 | 3 | 84680 | 32160 | 2168.66 | 1549.51 | 29176 | 33 | 3968899609 | 3968899609 | 29 | 315.301 | 4 |
| 418245 | 43 | 2025-10-06 | 27693 | 1 | 82440 | 32980 | 2157.12 | 1541.37 | 29474 | 1042 | 3968900916 | 3968899923 | 35 | 284.058 | 19 |
| 418246 | 44 | 2025-10-06 | 27697 | 1 | 78720 | 31900 | 2115.67 | 1511.85 | 29945 | -350 | 3968899995 | 3968899930 | 33 | 315.301 | 20 |
| 418247 | 45 | 2025-10-06 | 28185 | 3 | 80180 | 31080 | 2120.59 | 1515.28 | 30045 | 659 | 3968901104 | 3968899995 | 31 | 284.058 | 5 |
| 418248 | 46 | 2025-10-06 | 28257 | 3 | 82440 | 31540 | 2143.98 | 1531.93 | 30263 | -733 | 3968899930 | 3968900916 | 30 | 284.058 | 6 |
| 418249 | 47 | 2025-10-06 | 28303 | 1 | 80140 | 31360 | 2122.81 | 1516.87 | 30377 | 276 | 3968901053 | 3968901053 | 34 | 284.058 | 21 |
| 418250 | 48 | 2025-10-06 | 28384 | 1 | 77240 | 32060 | 2104.56 | 1503.97 | 30639 | -1116 | 3968899923 | 3968901104 | 32 | 315.301 | 22 |
| 418251 | 49 | 2025-10-06 | 28412 | 2 | 79080 | 33000 | 2128.77 | 1521.23 | 31079 | -107 | 3968901372 | 3968901119 | 38 | 284.058 | 8 |
| 418253 | 51 | 2025-10-06 | 28938 | 1 | 81900 | 31900 | 2142.68 | 1531.03 | 31259 | -490 | 3968901169 | 3968901169 | 37 | 284.058 | 23 |
| 418255 | 53 | 2025-10-06 | 30186 | 1 | 75520 | 31660 | 2086.31 | 1490.97 | 31592 | -873 | 3968901119 | 3968901372 | 36 | 348.001 | 24 |
| 418256 | 54 | 2025-10-06 | 30443 | 1 | 79000 | 31700 | 2116.23 | 1512.22 | 32008 | 136 | 3968902544 | 3968902544 | 39 | 284.058 | 25 |
| 418257 | 55 | 2025-10-06 | 31327 | 1 | 85880 | 32020 | 2177.57 | 1555.83 | 32282 | 1145 | 3968903827 | 3968902929 | 41 | 315.301 | 26 |
| 418258 | 56 | 2025-10-06 | 31806 | 3 | 80240 | 31480 | 2124.75 | 1518.26 | 32776 | -247 | 3968902929 | 3968903250 | 45 | 284.058 | 7 |
| 418259 | 57 | 2025-10-06 | 32031 | 2 | 86360 | 31400 | 2175.99 | 1554.66 | 33074 | 762 | 3968904236 | 3968903315 | 43 | 284.058 | 9 |
| 418260 | 58 | 2025-10-06 | 32305 | 1 | 86020 | 32920 | 2186.97 | 1562.57 | 33545 | -630 | 3968903315 | 3968903827 | 40 | 284.058 | 27 |
| 418261 | 59 | 2025-10-06 | 32471 | 1 | 80340 | 32100 | 2131.26 | 1522.93 | 33645 | 379 | 3968904424 | 3968903869 | 47 | 348.001 | 28 |
| 418262 | 60 | 2025-10-06 | 32757 | 1 | 81280 | 32960 | 2147.08 | 1534.24 | 33863 | -1013 | 3968903250 | 3968904106 | 49 | 284.058 | 29 |
| 418266 | 64 | 2025-10-06 | 34022 | 1 | 81620 | 31680 | 2138.29 | 1527.9 | 34022 | 622 | 3968905044 | 3968904236 | 42 | 348.001 | 30 |
| 418267 | 65 | 2025-10-06 | 34158 | 2 | 85980 | 33020 | 2187.55 | 1562.99 | 34239 | -770 | 3968903869 | 3968904424 | 44 | 284.058 | 10 |
| 418268 | 66 | 2025-10-06 | 34214 | 2 | 81560 | 31640 | 2137.42 | 1527.28 | 34679 | 239 | 3968905318 | 3968905044 | 46 | 284.058 | 11 |
| 418269 | 67 | 2025-10-06 | 34632 | 1 | 78240 | 31620 | 2109.04 | 1507.12 | 34859 | -1153 | 3968904106 | 3968905271 | 50 | 284.058 | 31 |
| 418272 | 70 | 2025-10-06 | 35398 | 1 | 80700 | 31060 | 2124.82 | 1518.29 | 35398 | -527 | 3968905271 | 3968905318 | 48 | 348.001 | 32 |

… (2,824 more rows and more columns in the original file)

**Sheet: Arrivals**

| End-tip vans by clock hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted from sheet Queue. Compare the busiest hours with what one deck can clear. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | 05:00 | 06:00 | 07:00 | 08:00 | 09:00 | 10:00 | 11:00 | 12:00 | 13:00 | 14:00 | 15:00 | 16:00 | 17:00 | Day total |
| 2025-10-06 | Mon | 5 | 11 | 20 | 7 | 7 | 10 | 5 | 7 | 6 | 14 | 9 | 8 | 2 | 111 |
| 2025-10-07 | Tue | 3 | 8 | 11 | 12 | 8 | 5 | 3 | 4 | 10 | 6 | 12 | 6 | 2 | 90 |
| 2025-10-08 | Wed | 3 | 9 | 9 | 4 | 10 | 4 | 6 | 8 | 12 | 13 | 6 | 5 | 0 | 89 |
| 2025-10-09 | Thu | 4 | 8 | 9 | 13 | 7 | 12 | 8 | 6 | 10 | 9 | 9 | 4 | 2 | 101 |
| 2025-10-10 | Fri | 4 | 10 | 11 | 10 | 7 | 8 | 5 | 10 | 12 | 11 | 7 | 7 | 2 | 104 |
| 2025-10-11 | Sat | 1 | 6 | 7 | 10 | 5 | 3 | 5 | 1 | 5 | 2 | 3 | 6 | 1 | 55 |
| 2025-10-13 | Mon | 2 | 14 | 8 | 12 | 9 | 9 | 9 | 10 | 11 | 6 | 4 | 3 | 3 | 100 |
| 2025-10-14 | Tue | 6 | 7 | 10 | 13 | 6 | 9 | 5 | 9 | 6 | 12 | 6 | 5 | 1 | 95 |
| 2025-10-15 | Wed | 5 | 9 | 10 | 16 | 3 | 11 | 6 | 10 | 9 | 8 | 7 | 3 | 1 | 98 |
| 2025-10-16 | Thu | 6 | 11 | 20 | 10 | 9 | 11 | 4 | 8 | 15 | 11 | 6 | 7 | 2 | 120 |
| 2025-10-17 | Fri | 6 | 9 | 12 | 12 | 8 | 3 | 5 | 5 | 4 | 7 | 8 | 5 | 2 | 86 |
| 2025-10-18 | Sat | 3 | 2 | 5 | 6 | 3 | 8 | 4 | 5 | 6 | 2 | 2 | 4 | 0 | 50 |
| 2025-10-20 | Mon | 9 | 8 | 9 | 11 | 12 | 8 | 9 | 5 | 13 | 16 | 4 | 4 | 0 | 108 |
| 2025-10-21 | Tue | 6 | 15 | 20 | 8 | 13 | 7 | 4 | 7 | 12 | 7 | 10 | 5 | 4 | 118 |
| 2025-10-22 | Wed | 1 | 10 | 12 | 11 | 8 | 8 | 3 | 9 | 10 | 12 | 8 | 3 | 2 | 97 |
| 2025-10-23 | Thu | 5 | 8 | 9 | 12 | 14 | 3 | 3 | 8 | 14 | 11 | 16 | 9 | 0 | 112 |
| 2025-10-24 | Fri | 5 | 19 | 19 | 13 | 11 | 7 | 6 | 9 | 8 | 18 | 10 | 4 | 3 | 132 |
| 2025-10-25 | Sat | 1 | 8 | 3 | 4 | 4 | 3 | 5 | 1 | 5 | 6 | 4 | 2 | 1 | 47 |
| 2025-10-27 | Mon | 6 | 10 | 9 | 16 | 6 | 8 | 10 | 9 | 9 | 15 | 3 | 9 | 1 | 111 |
| 2025-10-28 | Tue | 6 | 22 | 16 | 9 | 11 | 11 | 5 | 12 | 9 | 7 | 8 | 4 | 2 | 122 |
| 2025-10-29 | Wed | 6 | 16 | 9 | 10 | 4 | 10 | 14 | 3 | 12 | 17 | 12 | 2 | 3 | 118 |
| 2025-10-30 | Thu | 4 | 12 | 13 | 10 | 8 | 7 | 5 | 5 | 8 | 11 | 8 | 3 | 3 | 97 |
| 2025-10-31 | Fri | 5 | 13 | 20 | 8 | 5 | 8 | 8 | 4 | 15 | 15 | 7 | 5 | 0 | 113 |
| 2025-11-01 | Sat | 2 | 3 | 3 | 6 | 5 | 2 | 4 | 4 | 4 | 4 | 2 | 1 | 2 | 42 |
| 2025-11-03 | Mon | 5 | 14 | 14 | 5 | 7 | 9 | 11 | 5 | 4 | 7 | 6 | 1 | 2 | 90 |
| 2025-11-04 | Tue | 1 | 8 | 13 | 13 | 9 | 10 | 8 | 7 | 7 | 8 | 15 | 4 | 7 | 110 |
| 2025-11-05 | Wed | 5 | 8 | 13 | 7 | 5 | 8 | 9 | 10 | 11 | 12 | 5 | 4 | 2 | 99 |
| 2025-11-06 | Thu | 4 | 13 | 11 | 10 | 7 | 12 | 8 | 5 | 10 | 17 | 9 | 5 | 3 | 114 |
| 2025-11-07 | Fri | 5 | 11 | 14 | 10 | 7 | 6 | 1 | 7 | 10 | 8 | 9 | 5 | 2 | 95 |
| 2025-11-08 | Sat | 3 | 5 | 8 | 7 | 5 | 3 | 3 | 1 | 6 | 3 | 3 | 3 | 0 | 50 |
| Mean |   | 4.2333 | 10.2333 | 11.5667 | 9.8333 | 7.4333 | 7.4333 | 6.0333 | 6.4667 | 9.1 | 9.8333 | 7.2667 | 4.5333 | 1.8333 | 95.8 |
| Deck capacity of the offer, vans an hour |   |   |   |   |   |   | 11.5023 |   |   |   |   |   |   |   |   |
| Clock hours with more vans than that |   |   |   |   |   |   | 62 |   |   |   |   |   |   |   |   |
| out of |   |   |   |   |   |   | 390 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Power\_Heat**

| Motor load and oil heat |   |   |   |   |   |
|---|---|---|---|---|---|
| Heat worked from weights and heights. Everything the platform and the empty truck gain going up comes back as heat in the lowering valve. |   |   |   |   |   |
| A. Motor |   |   |   |   |   |
|   | As submitted: T3-100, PU-125 | T3-115, PU-125 | OFFER: T3-115, PU-150 |   | Method |
| Highest pump pressure, heaviest van, psi | 2334.78 | 1689.28 | 1689.28 |   | Pressure sheet + 75 psi |
| Pressure the pump can reach, psi | 2000 | 1689.28 | 1689.28 |   | T3-100 is stopped by its relief at 2,000 |
| Motor load at that pressure, HP | 174.359 | 147.27 | 198.249 |   | psi x gpm / 1714 / 0.87 |
| as a share of the nameplate | 1.3949 | 1.1782 | 1.3217 |   |   |
| Motor load when stalled at relief, HP | 174.359 | 165.641 | 222.978 |   |   |
| as a share of the nameplate | 1.3949 | 1.3251 | 1.4865 |   |   |
| Motor breakdown torque at the low voltage allowed for | 1.62 | 1.62 | 1.62 |   | 200% x voltage squared. Must be above the stalled load |
| Raise time to 63 deg, s | 77.507 | 104.139 | 77.3605 |   |   |
| Lower time from 63 deg, s | 55.9773 | 75.2116 | 75.2116 |   |   |
| Shortest cycle: fastest visit seen + raise + lower, s | 260.484 | 306.351 | 279.572 |   | Time\_study: fastest whole visit |
| Heating load on the motor (RMS), upper bound, HP | 95.3453 | 86.11 | 104.566 |   | Takes the peak load for the whole raise, back to back, all shift |
| Motor adequate? | PASS | PASS | PASS |   | RMS within nameplate and stall within breakdown |
| Usable oil needed, gal | 193.122 | 259.48 | 259.48 |   | 1.15 x volume raised |
| Usable oil in the unit, gal | 280 | 280 | 350 |   |   |
| Seconds in each raise above 1.15 service factor |   |   | 7.6365 |   | Lift sheet, heaviest van |
| B. Work in each dump, HP-s (weight x rise of its centre of gravity) |   |   |   |   |   |
|   | Rise to 63 deg, ft | Average van | Heaviest van |   | Method |
| Platform, 1998 weight | 31.7312 | 3576.98 | 3576.98 |   |   |
| Overlay | 33.4127 | 771.834 | 771.834 |   |   |
| Tractor and empty trailer | 37.4658 | 2180.95 | 2235.68 |   |   |
| Payload, taken as aboard to full tilt | 19.4161 | 1755.53 | 2184.49 |   | High side: chips leave earlier |
| C. Heat into the oil |   |   |   |   |   |
|   | As submitted, measured pace, average van | OFFER, measured pace, average van | OFFER, heaviest duty: heaviest van, fastest visit |   | Method |
| Cylinder oil work, raising, HP-s | 8814.14 | 8814.14 | 9328.7 |   | Load work / 0.94 |
| Line and valve loss, raising, HP-s | 440.894 | 592.39 | 592.39 |   | 75 psi x gal |
| Pump loss, raising, HP-s | 1382.94 | 1405.57 | 1482.46 |   |   |
| Lowering: throttled in the lowering valve, HP-s | 6137.98 | 6137.98 | 6189.42 |   | Missing from the proposal. Log check: Press\_log H20 |
| Cylinder friction, up and down, HP-s | 920.634 | 920.634 | 954.792 |   | Judgment: all counted as oil heat (high side) |
| Cycle time, back to back, s | 293.894 | 312.981 | 279.572 |   |   |
| Pump running unloaded between raises, HP-s | 1731.09 | 2120.59 | 1819.9 |   | Missing from the proposal |
| Heat in each cycle, HP-s | 10613.5 | 11177.2 | 11039 |   |   |
| Heat to reject, Btu/h | 91887.3 | 90865.4 | 100466 |   | Proposal s.5 has 16,900 |
| Cooler needed, Btu/h per deg F | 2297.18 | 2271.63 | 2511.66 |   | Divide by 140 - 100 |
| adding the AC-60's own 10 HP of motors as heat |   | 2907.73 | 3147.76 |   | High side: assumes all of it reaches the oil |
| same for the AC-40's 7.5 HP |   | 2748.71 | 2988.73 |   |   |
| D. Sump temperature each standard cooler would settle at, 100 deg F day |   |   |   |   |   |
| Cooler | As submitted duty | OFFER, measured pace | OFFER, heaviest duty | Heaviest duty + cooler motor heat | Holds 140 deg F in every case for the offer? |
| AC-10 | 253.145 | 251.442 | 267.444 | 273.805 | FAIL |
| AC-20 | 173.51 | 172.692 | 180.373 | 186.48 | FAIL |
| AC-30 | 148.362 | 147.824 | 152.877 | 159.573 | FAIL |
| AC-40 | 135.341 | 134.948 | 138.641 | 145.981 | FAIL at heaviest duty |
| AC-60 | 123.561 | 123.299 | 125.761 | 132.285 | PASS |
| E. As submitted at average traffic, not back to back |   |   |   |   |   |
| Vans an hour over the receiving day | 7.3692 |   |   |   | Arrivals sheet; 13 clock hours, 05:00 to 18:00 |
| Heat, Btu/h | 63389.1 |   |   |   |   |
| Sump temperature an AC-10 would settle at on a 100 deg F day | 205.649 |   |   |   |   |
| Hottest day on which an AC-10 would hold 140 deg F at that traffic | 34.3515 |   |   |   |   |
| F. Cold start |   |   |   |   |   |
| Hours for the PU-150, idling, to warm its oil from the lowest ambient to 60 deg F | 2.8926 |   |   |   | No heat loss counted, so real time is longer. TC-410 s.1: sump 60 to 140 deg F |
| G. Fastest working the AC-60 can absorb at 100 deg F, its own motor heat counted |   |   |   |   |   |
| Shortest cycle before the sump passes 140 deg F, s | 201.432 |   |   |   | Heaviest van every time. Solves heat per cycle = cooler rating x 40 deg F less 10 HP |
| Left for driving on, holding and driving off at that pace, s | 48.8602 |   |   |   | Fastest visit on the stopwatch took the time on Time\_study D43, so the crew cannot outrun the cooler |

… (3 more sheets in the original file: Seal\_life, Selection, Sensitivity)

## TD-2\_ES-214\_design\_review.docx

[Open the file](output/TD-2_ES-214_design_review.docx) · Word document, 183 KB

**To:** Theresa Hill **Through:** Gregory Ryan, Manager, Applications Engineering **Date:** 12 March 2026  
**Reviewed under ES-214:** Tallent & Rowe proposal TRE 25-118 Rev B, 20 February 2026 (Melissa Mills, P.E.)

[TABLE]

#### 1. Will the design as submitted do what Spring Creek needs?

**No.** It fits the pit and the electric supply, but it fails on lifting, waiting, oil temperature and seal life.

| **Requirement**                    | **Needed**                                                            | **As submitted**                                        | **Met?** |
|------------------------------------|-----------------------------------------------------------------------|---------------------------------------------------------|----------|
| **P-1, P-2 Lift every van to 63°** | Bark and sawdust vans need 2,059 to 2,260 psi in the cylinders at 40° | Relief valve and cylinder rating are both 2,000 psi     | **No**   |
| **P-3 Waiting**                    | 95% of vans within 30 min                                             | 95% within 36 min; 93% within 30, even if it could lift | **No**   |
| **P-4 Present pit, brackets**      | At least 2 in spare at each end; 200,000 lb on each bracket           | 9.8 in and 8.5 in spare; 157,000 lb at stall            | Yes      |
| **P-5 Electric supply**            | One motor up to 150 HP                                                | 125 HP, adequate for the duty                           | Yes      |
| **P-6 Oil at 100°F outdoors**      | 140°F or less                                                         | AC-10 settles near 206°F at average traffic             | **No**   |
| **P-8 No repack in 24 months**     | 90% of our cylinders past that life                                   | 68% past it, in cooler service than this                | **No**   |

**The lift.** Each cylinder is three tubes, one inside the other. The smallest takes over at 40 degrees and needs the most pressure, because the same load sits on less area. The proposal’s geometry is right, and its pressure table repeats to within 2 psi from its own inputs. Two of those inputs do not match TD-2 itself:

- **The load is still in the trailer at 40 degrees.** The proposal takes it as gone. The pressure log of 14 May 2025 shows bark aboard past 55 degrees and sawdust past 47. One packed bark van was still full at 62. Only pine chips leave early, and they are out by about 45 degrees.

- **The platform weighs about 74,700 lb, not 62,000 lb.** The data sheet gives the 1998 shop weight. In 2011 the deck was overlaid with 3/8 in plate and new curbs, which adds 12,705 lb. The log, read with the platform empty, gives 12,575 lb.

The first point decides it. Even with no overlay, the T3-100 could not lift a full legal truck with the 10% relief margin ES-214 requires. The log shows the same thing with almost no calculation. The old cylinders’ last tube is larger than the T3-100’s (44.2 against 38.5 sq in). The four bark and sawdust vans logged on it peaked at 1,811 to 1,855 psi, which is 2,078 to 2,129 psi on a T3-100. The relief cannot be raised, because 2,000 psi is the cylinder’s rating. “Legal truck” is not the worst case either: 71% of the vans weighed over 80,000 lb, and Spring Creek unloads whatever arrives. Pine chip vans would mostly get past 40 degrees, but with no margin. Figure 1 shows the whole lift.

**Waiting.** The proposal allows 105 seconds for the crew and driver. Thuy Price’s stopwatch gives 150 for chips and 195 for bark. The proposal also uses the average of 8 vans an hour, but trucks bunch: the busiest hour brought 22, and TD-2 as designed clears 12. With the proposal’s own handling times, the same traffic would indeed have met the 30 minutes.

**Oil temperature.** The proposal counts only the pump loss, with 25% added. It leaves out the largest source: the platform and empty truck come down by gravity, and their energy turns to heat in the lowering valve. That is 58% of the total. The log confirms it to within 1%. Working back to back, the oil takes in about 92,000 Btu/h, not 16,900. An AC-10 would hold 140°F at average traffic only on days below about 34°F.

(picture)

Figure 1. Cylinder pressure needed through the lift, load aboard to 63 degrees. The T3-100 stops at 40 degrees; the T3-115 does not.

**Seal life.** Seals wear by the cycle. TD-2 would make 28,740 a year, or 57,480 in 24 months. Of our cylinders kept at or below 140°F, about 68% last that long; we may guarantee only what 90% have passed. The proposal’s 36 months comes from our own sales brochure, which is not evidence of life. At TD-2’s rate that is 86,220 cycles, more than any cylinder in our records has reached without a repack.

Workbook sheets: Press_log and Pressure (lift), Arrivals and Cycle (waiting), Power_Heat (motor and oil), Seal_life.

#### 2. The closest standard combination we can stand behind

| **Item**         | **Offer**        | **Why this one**                                                                                                                                                                                                                 |
|------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Cylinders**    | 2 x T3-115-354-P | Peak of 1,614 psi in the cylinder and 1,689 at the pump. 6.8 in and 11.5 in of spare stroke.                                                                                                                                     |
| **Power unit**   | PU-150           | Raises in 77 s, lowers in 75 s. The motor peaks at 198 HP (132%) for a few seconds; its average heating load is no more than 105 HP. Stalled at relief it needs 149% of full-load torque, against 162% available at 90% voltage. |
| **Cooler**       | AC-60            | Holds 126°F at the heaviest duty on a 100°F day, or 132°F if all its own motor power ends up in the oil. Uses 10 of the 15 HP allowed.                                                                                           |
| **Relief valve** | 1,900 psi        | Must be at least 1,893 for a 100,000 lb truck and no more than 1,925, where a stalled cylinder reaches the 200,000 lb bracket limit. At 1,900 it puts 197,400 lb on the bracket.                                                 |

No other choice in TC-410 serves as well:

| **Other choice** | **Why not**                                                                                                                                                                   |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **T3-100**       | Needs 2,260 psi against a 2,000 psi rating, as shown above.                                                                                                                   |
| **T3-130**       | Does not fit. It is 159.5 in long closed, plus 2 in of spare stroke, and the pins are 157.8 in apart.                                                                         |
| **T4-115**       | Fits, but its small fourth tube needs 2,242 psi against a 2,000 psi rating.                                                                                                   |
| **PU-100**       | Too little oil: 205 gal usable against 259 needed.                                                                                                                            |
| **PU-125**       | Would work, but more slowly. 95% of vans wait within 69 minutes, and hauler charges run about \$138,000 a year higher than with the PU-150.                                   |
| **PU-200**       | Needs 200 HP, which the plant will not have before 2028. It would still give 36 minutes.                                                                                      |
| **AC-40**        | Holds 135°F at the crew’s measured pace, but reaches 139°F at the heaviest duty before its own motor heat is counted, and 146°F with it. We would not sign guarantee 3 on it. |

##### What Spring Creek gives up or does differently, and what it is worth

| **How TD-2 is run**                         | **95% of vans wait no more than** | **Vans within 30 min** | **Hauler charges a year** | **Same, if 1 visit in 29 is held up\*** |
|---------------------------------------------|-----------------------------------|------------------------|---------------------------|-----------------------------------------|
| **All vans to 63°**                         | 46 min                            | 88%                    | \$94,000                  | 55 min, \$148,000                       |
| **Pine chips stop at 50°**                  | 40 min                            | 91%                    | \$61,000                  | 46 min, \$95,000                        |
| **Chips at 50° and 12 vans an hour booked** | 14 min                            | 100%                   | none                      | 20 min, under \$100                     |

\* One of the 29 stopwatch visits blocked the deck for 431 s over lost paperwork. Ms. Price marked it “not typical”, so it is left out of the main figures and shown here. Charges are \$90 an hour past 30 minutes, for 50 weeks like the five in the export.

- **The 30 minutes is not available unaided.** Carl Wong asked what he can have: 46 minutes for 95% of vans as arrivals stand.

- **Stop pine chips at 50 degrees.** This is worth about \$33,000 a year. The crew did it before 2019 and Ms. Price has no objection. Bark and sawdust go to 63.

- **Book haulers at no more than 12 vans in any hour.** This is worth the remaining \$61,000 and brings the wait inside 30 minutes. It moves 29% of vans, by 18 minutes on average and 88 at most. It still holds if vans miss their slots by up to 20 minutes.

- **Plan a repack about every 16 months, not one in year 4.** That is two for each cylinder within four years, with a third due as the fourth year ends. Each takes two fitters two shifts for each cylinder, plus a crane, and TD-2 is the only end-tip dumper. A start in August or September 2026 would put the first one in December 2027 or January 2028, so it should be brought forward.

- **Turn away any truck over 100,000 lb,** the TD-2 nameplate. The heaviest in the export was 94,860 lb.

Workbook sheets: Selection (every cylinder, power unit and cooler against the limits), Cycle and Queue (waiting), Seal_life.

#### 3. The four guarantees

All four are refused for the equipment in the proposal. These answers are for the offer in section 2.

| **Asked for**                                        | **Answer**                  | **Words to sign**                                                                                                                                                                                                                                                                                                                                             |
|------------------------------------------------------|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Raises every van in the design traffic to 63°** | **Sign in different words** | “With two T3-115-354-P cylinders and one PU-150 power unit, relief valve set and sealed at 1,900 psi, TD-2 will raise to 63 degrees any end-tip van weighing no more than 100,000 lb gross, with its whole load aboard. This applies while the platform weighs no more than 75,000 lb, with the pins where the survey of 14 January 2026 found them.”         |
| **2. 95% of vans wait no more than 30 minutes**      | **Refuse**                  | The wait depends on when haulers arrive and how fast drivers clear the deck, and we control neither. We can guarantee the machine’s part: “With its oil between 60 and 140 deg F, TD-2 will raise from rest to 63 degrees in no more than 85 seconds and lower in no more than 83 seconds, measured at hand-over. Wiregrass does not guarantee waiting time.” |
| **3. Sump oil at or below 140°F at 100°F ambient**   | **Sign in different words** | “With the PU-150 and one AC-60 cooler, sump oil will stay at or below 140 deg F with air entering the cooler at up to 100 deg F, however fast the crew works. This applies while the cooler core is kept clean and its fan and pump run whenever the oil is above 110 deg F.”                                                                                 |
| **4. No seal repack in 24 months**                   | **Sign in different words** | “Neither T3-115 cylinder will need a seal repack in its first 39,000 cycles. One truck is one cycle, counted from scale tickets. This applies while sump oil is kept between 60 and 140 deg F and at ISO 4406 18/16/13 or cleaner.” At the export’s traffic that is about 16 months. Say so in the covering letter, not in the guarantee.                     |

**Why 39,000 cycles.** Of 24 cylinders kept at or below 140°F, 17 have reached 39,000 cycles and none needed a repack before then. The first came at 39,597. ES-214 would allow up to 44,112 cycles (18 months), but that limit rests on one early repack among 13 cylinders, and one more would break it. At 39,000 we could find one more and still be at 94%. Guarantee 3 matters here too: of our eight cylinders that ran above 140°F, six have been repacked, the first after about 12 months.

#### 4. What must be confirmed before an order is released

|        | **To confirm**                                                                                                                                                                              | **By whom**                         |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| **1**  | Nothing has been added to the platform since the May 2025 log, and the deck is kept clear of packed bark. The structure is still good for a 100,000 lb truck with the 2011 overlay on it.   | Melissa Mills                       |
| **2**  | Bracket opening, pin diameter and side clearance take the larger T3-115. The catalog needs a 4 in clevis; the data sheet gives no sizes. **Do this before the pit contractor is released.** | Melissa Mills                       |
| **3**  | The bracket certificate’s 200,000 lb applies to each bracket at every cylinder angle. We use 197,400 lb of it at stall.                                                                     | Melissa Mills                       |
| **4**  | The relief valve holds 1,895 to 1,920 psi at the full 175 gpm on a calibrated gauge, then is sealed. The setting is checked again at site.                                                  | Hector Robinson, with our test shop |
| **5**  | The PU-150 motor accepts 198 HP for a few seconds in each lift (about 8 s above its service factor) and 223 HP stalled, in continuous duty at 100°F.                                        | Gregory Ryan, with the motor maker  |
| **6**  | Feeder, starter and overload settings carry those peaks, and voltage at the dumper stays at 90% or better. 10 HP is free for the cooler.                                                    | Carl Wong                           |
| **7**  | The 24 cylinders counted as like service: those shown running are still on first seals and not leaking, and the sump temperatures are sound.                                                | Hector Robinson                     |
| **8**  | Pine chips are clear at 50° over a week of loads, including wet ones, checked against empty weights.                                                                                        | Thuy Price                          |
| **9**  | Whether haulers will book at 12 an hour. If not, Spring Creek accepts the 46 or 40 minute figure in writing.                                                                                | Carl Wong, Thuy Price               |
| **10** | October and November stand for the year, including winter bark. Trucks over 100,000 lb will be turned away.                                                                                 | Carl Wong                           |
| **11** | How the oil reaches 60°F before the first lift in winter. From 20°F the PU-150 needs about 3 hours idling, or a tank heater by others.                                                      | Carl Wong                           |
| **12** | Start date, so the first repack is set clear of January.                                                                                                                                    | Carl Wong, Hector Robinson          |
| **13** | What we owe if a guarantee is missed. This report does not set it.                                                                                                                          | Theresa Hill, Olga Simpson          |

#### 5. Numbers that rest on judgment, and how far they can move

| **Number**                                            | **Used**             | **The answer changes if**                                                                                                                                    |
|-------------------------------------------------------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Share of load aboard at 40° (refusing the T3-100)** | All of it            | Less than 6% were aboard in a legal truck. The log shows 95 to 100% for bark and sawdust.                                                                    |
| **Platform weight (offering the T3-115)**             | 74,700 lb            | It passes 78,000 lb with the heaviest van. Then the 10% relief margin is gone, though TD-2 still lifts.                                                      |
| **Relief setting**                                    | 1,900 psi            | It falls below 1,893 (margin at 100,000 lb) or goes above 1,925 (brackets). The window is narrow, hence item 4.                                              |
| **Crew and driver times**                             | Average of 28 visits | Every van were 31 s quicker: then 30 minutes is met without booking. If raise and lower only just met the 85 and 83 s guaranteed, the 46 minutes becomes 57. |
| **Chip stop**                                         | 50°                  | No change to any decision: stopping at 46° gives 38 minutes, at 55° gives 42.                                                                                |
| **Cooler**                                            | AC-60                | Dirt takes more than 19% of its rating at the heaviest duty.                                                                                                 |
| **Seal life**                                         | 39,000 cycles        | Item 7 finds two or more early repacks that are not on the list.                                                                                             |
