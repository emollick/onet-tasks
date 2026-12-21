# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SD-2\_calculations.xlsx

[Open the file](output/SD-2_calculations.xlsx) · Excel workbook, 73 KB

**Sheet: Start here**

| SD-2 bag loading: calculations |   |   |   |
|---|---|---|---|
| The numbers in the recommendation, each with a live link to the cell that produces it. Blue = typed input. Green = pulled from another sheet. Black = calculated here. Yellow rows are results. The last eight tabs are the original job data, unchanged. |   |   |   |
| Part of the document | Number | Value | Where it is calculated |
| Results | CLI today | 2.6481 | Lifting index!M36 |
| Results | CLI after | 0.8712 | Lifting index!M43 |
| Results | FILI today | 2.8427 | Lifting index!L19 |
| Results | FILI after | 0.9621 | Lifting index!M31 |
| Results | CLI and FILI limit | 1 | Inputs!B7 |
| Results | Floor push, initial, old casters, highest (lb) | 60 | Pushing!B7 |
| Results | Floor push, initial, new casters, highest (lb) | 38 | Pushing!B9 |
| Results | Floor push, sustained, old casters, highest (lb) | 35 | Pushing!C7 |
| Results | Floor push, sustained, new casters, highest (lb) | 21 | Pushing!C9 |
| Results | Ramp push, old casters, highest (lb) | 74 | Pushing!D7 |
| Results | Ramp push, new casters, highest (lb) | 48 | Pushing!D9 |
| Results | Push limit, initial and ramp (lb) | 50 | Inputs!B11 |
| Results | Push limit, sustained (lb) | 25 | Inputs!B12 |
| Results | Trucks possible today | 56.25 | Throughput!D5 |
| Results | Trucks possible after | 59.2105 | Throughput!D8 |
| Results | Trucks required | 56 | Inputs!B15 |
| Results | Bags weighed | 60 | Bag limit!B10 |
| Results | Bags over 30 lb | 8 | Bag limit!B11 |
| Results | Over 30 lb from OR and ED at two hospitals | 8 | Bag limit!B21 |
| Results | OR and ED bags weighed at those two hospitals | 8 | Bag limit!C21 |
| Results | from Cypress Point | 5 | Bag limit!B23 |
| Results | from Atchafalaya General | 3 | Bag limit!B24 |
| Results | Average bag (lb) | 21.6 | Lifting index!B7 |
| Results | Heaviest bag (lb) | 38 | Lifting index!B8 |
| Results | Heaviest bag at FILI 1.0, with the unit (lb) | 31.1803 | Bag limit!B5 |
| Results | Lifts per minute | 3 | Lifting index!B10 |
| Results | Bag limit today (lb) | 40 | Inputs!B23 |
| Results | Bag limit recommended (lb) | 30 | Inputs!B24 |
| Results | Longest lifting block with rotation (min) | 120 | Duration and rotation!D20 |
| Take one away | Without the units: CLI | 1.2015 | Lifting index!C51 |
| Take one away | Without the units: FILI | 1.3608 | Lifting index!C52 |
| Take one away | Without rotation: CLI | 1.2383 | Lifting index!C53 |
| Take one away | Without the bag limit: FILI | 1.2187 | Lifting index!C54 |
| Take one away | Without casters: ramp push (lb) | 74 | Lifting index!C55 |
| Options | Square truck: CLI as tested | 1.6368 | Lifting index!M37 |
| Options | Square truck: FILI as tested | 1.7236 | Lifting index!L23 |
| Options | Square truck: CLI with rotation | 1.2015 | Lifting index!M41 |
| Options | Square truck: FILI at 30 lb | 1.3608 | Lifting index!M23 |
| Options | Square truck: trucks possible | 57.6923 | Throughput!D6 |
| Options | Square truck: cost | 6642 | Costs!E27 |
| Options | Spring inserts: CLI as tested | 1.8484 | Lifting index!M38 |
| Options | Spring inserts: FILI as tested | 1.8595 | Lifting index!L27 |
| Options | Spring inserts: CLI with rotation | 1.3183 | Lifting index!M42 |
| Options | Spring inserts: FILI at 30 lb | 1.468 | Lifting index!M27 |
| Options | Spring inserts: trucks possible, as 24-bag trucks | 53.1716 | Throughput!F7 |
| Options | Spring inserts: cost | 49978 | Costs!E28 |
| Options | Lift and tilt alone: CLI | 1.2383 | Lifting index!M39 |
| Options | Lift and tilt alone: FILI | 1.2187 | Lifting index!L31 |
| Options | Dumper: quoted cost | 86450 | Costs!E29 |
| Options | Dumper: over budget by | 38450 | Costs!E30 |
| Options | Dumper: clear height needed (in) | 136 | Layout!C49 |
| Options | Fire main above floor (in) | 122 | Layout!B16 |
| Options | Dumper: short at the main (in) | 14 | Layout!B50 |
| Options | Dumper: short at the branch lines (in) | 10 | Layout!B51 |
| Options | Dumper: length needed west of CV-1 (in) | 156 | Layout!C52 |
| Options | Space west of CV-1 (in) | 150 | Layout!B7 |
| Options | Dumper: running, earliest | 2027-03-29 | Dates!B38 |

… (94 more rows in the original file)

**Sheet: Lifting index**

| NIOSH lifting index, by option |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RWL = 51 x HM x VM x DM x AM x FM x CM. FIRWL is the same with FM = 1. FILI uses the heaviest bag. CLI uses the average bag and the multi-task procedure. Same 3 lifts/min in every option. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load and frequency |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |   |   |   |   |   |   |
| Average bag (lb) | 21.6 |   |   |   |   |   |   |   |   |   |   |   |   |
| Heaviest bag (lb) | 38 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lifts in 15 min, average of 6 samples | 45 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lifts per minute | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: bags per shift / working minutes | 2.9867 |   |   |   |   |   |   |   |   |   |   |   |   |
| Upper end of the average bag (95%) | 23.261 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Each layer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Layer | H (in) | V (in) | A (deg) | D (in) | HM | VM | DM | AM | FIRWL (lb) | FILI, heaviest bag | FILI, 30 lb limit | Avg bag / FIRWL |
| Today (C0) | Top | 16 | 34 | 45 | 8 | 0.625 | 0.97 | 1 | 0.856 | 23.8198 | 1.5953 | 1.2595 | 0.9068 |
| Today (C0) | Middle | 20 | 22 | 45 | 20 | 0.5 | 0.94 | 1 | 0.856 | 18.4665 | 2.0578 | 1.6246 | 1.1697 |
| Today (C0) | Bottom | 24 | 10 | 45 | 32 | 0.4167 | 0.85 | 0.9606 | 0.856 | 13.3674 | 2.8427 | 2.2443 | 1.6159 |
| Today: worst lift |   |   |   |   |   |   |   |   |   | 13.3674 | 2.8427 | 2.2443 |   |
| Square truck, gate down (T1) | Top | 13 | 34 | 0 | 8 | 0.7692 | 0.97 | 1 | 1 | 34.2485 | 1.1095 | 0.876 | 0.6307 |
| Square truck, gate down (T1) | Middle | 15 | 22 | 0 | 20 | 0.6667 | 0.94 | 1 | 1 | 28.764 | 1.3211 | 1.043 | 0.7509 |
| Square truck, gate down (T1) | Bottom | 17 | 10 | 0 | 32 | 0.5882 | 0.85 | 0.9606 | 1 | 22.0463 | 1.7236 | 1.3608 | 0.9798 |
| Square truck, gate down: worst lift |   |   |   |   |   |   |   |   |   | 22.0463 | 1.7236 | 1.3608 |   |
| Spring inserts (T2) | Top | 16 | 36 | 30 | 6 | 0.625 | 0.955 | 1 | 0.904 | 24.7665 | 1.5343 | 1.2113 | 0.8721 |
| Spring inserts (T2) | Middle | 18 | 32 | 30 | 10 | 0.5556 | 0.985 | 1 | 0.904 | 22.7062 | 1.6736 | 1.3212 | 0.9513 |
| Spring inserts (T2) | Bottom | 20 | 28 | 30 | 14 | 0.5 | 0.985 | 1 | 0.904 | 20.4356 | 1.8595 | 1.468 | 1.057 |
| Spring inserts: worst lift |   |   |   |   |   |   |   |   |   | 20.4356 | 1.8595 | 1.468 |   |
| Lift and tilt unit (T3) | Top | 13 | 34 | 0 | 8 | 0.7692 | 0.97 | 1 | 1 | 34.2485 | 1.1095 | 0.876 | 0.6307 |
| Lift and tilt unit (T3) | Middle | 14 | 33 | 0 | 9 | 0.7143 | 0.9775 | 1 | 1 | 32.048 | 1.1857 | 0.9361 | 0.674 |
| Lift and tilt unit (T3) | Bottom | 14.5 | 32 | 0 | 10 | 0.6897 | 0.985 | 1 | 1 | 31.1803 | 1.2187 | 0.9621 | 0.6927 |
| Lift and tilt unit: worst lift |   |   |   |   |   |   |   |   |   | 31.1803 | 1.2187 | 0.9621 |   |
| 2. Composite lifting index |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The layer with the highest index goes first. CLI = index 1 / FM(f1) + index 2 x (1/FM(f1+f2) - 1/FM(f1)) + index 3 x (1/FM(f1+f2+f3) - 1/FM(f1+f2)). Each layer is a third of the lifts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Duration | Index 1 | Index 2 | Index 3 | f1 | f1+f2 | All | FM 1 | FM 2 | FM 3 | STLI, worst layer | CLI |   |
| Today | Long | 1.6159 | 1.1697 | 0.9068 | 1 | 2 | 3 | 0.75 | 0.65 | 0.55 | 2.1545 | 2.6481 |   |
| Square truck, no rotation | Long | 0.9798 | 0.7509 | 0.6307 | 1 | 2 | 3 | 0.75 | 0.65 | 0.55 | 1.3063 | 1.6368 |   |
| Spring inserts, no rotation | Long | 1.057 | 0.9513 | 0.8721 | 1 | 2 | 3 | 0.75 | 0.65 | 0.55 | 1.4093 | 1.8484 |   |
| Lift and tilt, no rotation | Long | 0.6927 | 0.674 | 0.6307 | 1 | 2 | 3 | 0.75 | 0.65 | 0.55 | 0.9237 | 1.2383 |   |
| Today, with rotation | Moderate | 1.6159 | 1.1697 | 0.9068 | 1 | 2 | 3 | 0.88 | 0.84 | 0.79 | 1.8362 | 1.9678 |   |
| Square truck, with rotation | Moderate | 0.9798 | 0.7509 | 0.6307 | 1 | 2 | 3 | 0.88 | 0.84 | 0.79 | 1.1134 | 1.2015 |   |
| Spring inserts, with rotation | Moderate | 1.057 | 0.9513 | 0.8721 | 1 | 2 | 3 | 0.88 | 0.84 | 0.79 | 1.2011 | 1.3183 |   |
| Lift and tilt, with rotation (RECOMMENDED) | Moderate | 0.6927 | 0.674 | 0.6307 | 1 | 2 | 3 | 0.88 | 0.84 | 0.79 | 0.7872 | 0.8712 |   |
| Recommended, at the upper average bag | Moderate | 0.746 | 0.7258 | 0.6792 | 1 | 2 | 3 | 0.88 | 0.84 | 0.79 | 0.8477 | 0.9382 |   |
| CLI for the recommended job uses today's average bag. The 30 lb limit will lower the average a little. That is not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Why each part of the recommendation is needed: take one away |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If this is left out | Measure | Result | Limit | Meets? |   |   |   |   |   |   |   |   |   |
| Nothing left out | CLI | 0.8712 | 1 | Yes |   |   |   |   |   |   |   |   |   |
| Nothing left out | FILI | 0.9621 | 1 | Yes |   |   |   |   |   |   |   |   |   |
| Lift and tilt units | CLI | 1.2015 | 1 | No |   |   |   |   |   |   |   |   |   |
| Lift and tilt units | FILI | 1.3608 | 1 | No |   |   |   |   |   |   |   |   |   |
| Rotation | CLI | 1.2383 | 1 | No |   |   |   |   |   |   |   |   |   |
| 30 lb bag limit | FILI | 1.2187 | 1 | No |   |   |   |   |   |   |   |   |   |
| Casters on the old trucks | Ramp push, lb | 74 | 50 | No |   |   |   |   |   |   |   |   |   |
| 4. Interim, from October 26, with no equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Value | Limit | Meets? |   |   |   |   |   |   |   |   |   |   |
| CLI, square truck, no recovery counted | 1.6368 | 2 | Yes |   |   |   |   |   |   |   |   |   |   |
| CLI, square truck, with rotation | 1.2015 | 2 | Yes |   |   |   |   |   |   |   |   |   |   |
| FILI, heaviest bag | 1.7236 | 2 | Yes |   |   |   |   |   |   |   |   |   |   |
| FILI at the 40 lb limit in force today | 1.8144 | 2 | Yes |   |   |   |   |   |   |   |   |   |   |

**Sheet: Duration and rotation**

| How long each person lifts, and the rotation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The duration category comes from the actual work pattern (EHS-014 sec. 2 item 4). Light work counts as recovery. |   |   |   |   |   |   |   |
| Today: the same two loaders all shift |   |   |   |   |   |   |   |
| Work block | Start | End | Lifting (min) | Recovery after (min) | Recovery / work | 0.3 reached? | Note |
| Block 1 | 06:00 | 08:00 | 120 | 15 | 0.125 | No | 15 min break |
| Block 2 | 08:15 | 10:00 | 105 | 30 | 0.2857 | No | 30 min lunch. Just under 0.3 |
| Block 3 | 10:30 | 12:15 | 105 | 15 | 0.1429 | No | 15 min break |
| Block 4 | 12:30 | 14:30 | 120 | End of shift |   |   |   |
| Total working time |   |   | 450 |   |   |   | Never reaches 0.3, so work adds up through the shift |
| Duration category today |   |   | Long |   |   |   |   |
| With rotation: change over at every break |   |   |   |   |   |   |   |
| Crew and block | Start | End | Lifting (min) | Recovery after (min) | Recovery / work | 0.3 reached? | Recovery is |
| First pair, block 1 | 06:00 | 08:00 | 120 | 150 | 1.25 | Yes | Wash or scale in block 2, plus breaks |
| First pair, block 3 | 10:30 | 12:15 | 105 | 135 | 1.2857 | Yes | Break, then wash or scale in block 4 |
| Second pair, block 2 | 08:15 | 10:00 | 105 | 150 | 1.4286 | Yes | Lunch, wash or scale in block 3, break |
| Second pair, block 4 | 12:30 | 14:30 | 120 | End of shift |   |   |   |
| Longest lifting block |   |   | 120 |   |   |   | Moderate allows up to 120 min |
| Lifting per person, first pair |   |   | 225 |   |   |   | min per shift |
| Lifting per person, second pair |   |   | 225 |   |   |   | min per shift |
| Duration category with rotation |   |   | Moderate |   |   |   |   |
| Wash (4 lb wand, empty trucks) and scale (nothing over 5 lb) meet the EHS-014 definition of light work. Someone who pushes a loaded truck between lifting blocks has not had recovery. |   |   |   |   |   |   |   |
| Who pairs with whom, from the Dock crew sheet. No new sign-offs are needed |   |   |   |   |   |   |   |
| Days | Pair on wash |   | Pair on scale |   | People on shift | Sign-offs held? | Note |
| Mon | 2231 | 2340 | 2207 | 2318 | 4 | Yes | 1984 is off |
| Tue, Wed, Thu | 2231 | 1984 | 2207 | 2318 | 4 | Yes |   |
| Fri | 2231 | 1984 | 2207 | 2340 | 4 | Yes | 2318 is off |
| Sat | 2296 | 1984 | 2318 | 2340 | 4 | Yes | 2207 and 2231 are off |
| In each pair the first number lifts 06:00 to 08:00 and 10:30 to 12:15. The second lifts 08:15 to 10:00 and 12:30 to 14:30. |   |   |   |   |   |   |   |

**Sheet: Bag limit**

| Bag weight limit |   |   |
|---|---|---|
| The lift and tilt unit alone does not bring the heaviest bags under FILI 1.0. This is the weight that does. |   |   |
| Item | Value | Note |
| Heaviest bag one person can lift at FILI 1.0, lift and tilt unit (lb) | 31.1803 | Lowest FIRWL of the three layers |
| Recommended limit (lb) | 30 | Round number with a small margin |
| FILI at the recommended limit | 0.9621 |   |
| FILI at the 40 lb limit in the member agreement | 1.2829 | Why the agreement has to change |
| Average bag at which CLI reaches 1.0 (lb) | 24.7934 | Room over today's average |
| Bags weighed | 60 |   |
| Bags over the recommended limit | 8 |   |
| Share of bags over the limit | 0.1333 |   |
| Bags over the limit, per position per shift, if nothing changes | 179.2 | Too many to lift in pairs |
| Who sends them |   |   |
| Hospital and unit | Over the limit | Bags weighed |
| Cypress Point Hospital, OR | 3 | 3 |
| Cypress Point Hospital, ED | 2 | 2 |
| Atchafalaya General, OR | 1 | 1 |
| Atchafalaya General, ED | 2 | 2 |
| These four | 8 | 8 |
| All other hospitals and units | 0 | 52 |
| Cypress Point, bags over the limit | 5 |   |
| Atchafalaya General, bags over the limit | 3 |   |

**Sheet: Pushing**

| Push force, loaded truck |   |   |   |
|---|---|---|---|
| EHS-014 sec. 3. Lowest and highest truck from the Push forces sheet. T-014 to T-061 have old casters, T-078 to T-104 have new. |   |   |   |
| Measure (lb) | Floor, initial | Floor, sustained | LT-2200 ramp, peak |
| Limit | 50 | 25 | 50 |
| Old casters, lowest of 5 | 53 | 31 | 67 |
| Old casters, highest of 5 | 60 | 35 | 74 |
| New casters, lowest of 5 | 34 | 19 | 44 |
| New casters, highest of 5 | 38 | 21 | 48 |
| Old casters meet the limit? | No | No | No |
| New casters meet the limit? | Yes | Yes | Yes |
| Trucks to change, from the Truck register |   |   |   |
| Item | Count |   |   |
| Trucks on the register | 116 |   |   |
| Retired, do not order for these | 6 |   |   |
| Active | 110 |   |   |
| Active on old 5 in rubber casters: CASTER SETS TO ORDER | 72 |   |   |
| Active with the gate wired shut: GATE KITS TO ORDER | 9 |   |   |
| of those, also on old casters | 8 |   |   |
| Gate kits go to: T-005, T-014, T-022, T-029, T-037, T-046, T-063, T-071 and T-102. Caster sets go to every active truck from T-001 to T-076, plus T-115 and T-116. Skip the retired trucks T-003, T-011, T-019, T-040, T-058 and T-066. |   |   |   |
| Interim: two people on every truck with old casters |   |   |   |
| Item | Value |   |   |
| Each person's share of the highest initial push (lb) | 30 |   |   |
| Each person's share of the highest sustained push (lb) | 17.5 |   |   |
| Trucks per shift that need a second person, both positions | 73.3091 |   |   |
| Time for wash and scale together, estimate (min per shift) | 32.5818 |   |   |
| The second person comes from wash or scale, because the loaders have little spare time. Until the casters are on, wash and scale therefore do not count as recovery, and the interim CLI is read without rotation. |   |   |   |

**Sheet: Throughput**

| Trucks per shift |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Working minutes divided by the timed cycle. The requirement is 56 trucks, which is 1,344 bags, at each position. |   |   |   |   |   |   |   |
| Option | Min per truck | Bags per truck | Trucks possible | Bags possible | Same as 24-bag trucks | Meets? | Note |
| Today | 8 | 24 | 56.25 | 1350 | 56.25 | Yes |   |
| Square truck, gate down | 7.8 | 24 | 57.6923 | 1384.62 | 57.6923 | Yes |   |
| Spring inserts | 6.7 | 19 | 67.1642 | 1276.12 | 53.1716 | No | Inserts take up room, 19 bags fit |
| Lift and tilt unit | 7.6 | 24 | 59.2105 | 1421.05 | 59.2105 | Yes | Includes ramp and both lift steps |
| Dumper, one unit for both positions | 3.5 | 24 | 64.2857 | 1542.86 | 64.2857 | Yes | Quoted cycle, halved to compare per position. Not trialed |
| Numbers used in the recommendation |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |
| Bags per position per shift | 1344 |   |   |   |   |   |   |
| Trucks of 19 bags needed with inserts | 70.7368 |   |   |   |   |   |   |
| Spare time at 56 trucks, lift and tilt (min) | 24.4 |   |   |   |   |   |   |
| If the 30 lb limit changes the bag count |   |   |   |   |   |   |   |
| Case | Trucks needed |   |   |   |   | Fits? |   |
| Weight over 30 lb goes into average bags | 57.3611 |   |   |   |   | Yes |   |
| Every heavy bag becomes two bags | 63.4667 |   |   |   |   | No |   |

**Sheet: Costs**

| Costs |   |   |   |   |   |
|---|---|---|---|---|---|
| Quoted prices include tax. Maintenance and dock hours are regular hours and not charged to the project (M. Stewart, site notes). |   |   |   |   |   |
| Recommended |   |   |   |   |   |
| Item | Quantity | Unit price | Cost | Basis |   |
| LT-2200 lift and tilt unit, with ramp | 2 | 14850 | 29700 | One per position |   |
| NEMA 4X pendant and foot switch | 2 | 410 | 820 | Wet location |   |
| Skirt, four sides | 2 | 640 | 1280 | EHS-014 sec. 5 |   |
| Freight, units | 1 | 1150 | 1150 |   |   |
| Set, anchor, commission and instruct | 1 | 2900 | 2900 | Weekend rate |   |
| Gulf Crescent quote total |   |   | 35850 | Matches GCM-26-1187, \$35,850 |   |
| Electrical hookup | 2 | 950 | 1900 | Owner's cost, not in the quote |   |
| Caster sets | 72 | 84 | 6048 | Active trucks on old casters |   |
| Gate hinge and latch kits | 9 | 46 | 414 | Active trucks, gate wired shut |   |
| Freight, casters and gate kits, one order | 1 | 180 | 180 | Ship together |   |
| Delta order total |   |   | 6642 | One order |   |
| TOTAL, recommended |   |   | 44392 |   |   |
| Budget |   |   | 48000 |   |   |
| Left in the budget |   |   | 3608 | Not committed. Held for what the field check turns up |   |
| Payment with the Gulf Crescent order, 50% |   |   | 17925 | GCM-26-1187 terms 5 |   |
| Controls and skirts together |   |   | 2100 | Shown as one line in the document |   |
| Unit freight and installation together |   |   | 4050 | Shown as one line in the document |   |
| Options turned down |   |   |   |   |   |
| Option | Trucks | Equipment | Casters, gate kits and freight | Total | Basis |
| Square truck, gate down, no equipment | 110 | 0 | 6642 | 6642 | Same caster and gate order |
| Spring inserts, every active truck | 110 | 43750 | 6228 | 49978 | Casters still needed. Gates cannot open, so no kits |
| Dumper, quoted | 1 | 86450 | 0 | 86450 | Matches TPL-2026-318, \$86,450. Does not include moving the fire main |
| Dumper over budget by |   |   |   | 38450 |   |

**Sheet: Layout**

| Layout |   |   |   |
|---|---|---|---|
| East-west is measured from the west (tail) end of CV-1. North-south is measured from the outside face of the CV-1 guard. The two positions mirror each other. |   |   |   |
| Dimension | Inches | Feet-inches | Source |
| Guard face to the north or south wall | 136 | 11'-4" | M-104-02, 11'-4" clear |
| Flat infeed, length | 168 | 14'-0" | M-104-02, 14'-0" |
| Tail end of CV-1 to the west wall | 150 | 12'-6" | M-104-02, 12'-6" |
| Floor drain center, east of tail | 150 | 12'-6" | M-104-02, 12'-6" |
| Floor drain center, from wall | 78 | 6'-6" | M-104-02, 6'-6" |
| Floor drain diameter | 12 | 1'-0" | M-104-02 |
| Disconnect DS-4 or DS-5, near edge, east of tail | 82 | 6'-10" | M-104-02, 6'-10" |
| Unit length, east-west | 62 | 5'-2" | GCM-26-1187, overall footprint |
| Unit depth, north-south | 44 | 3'-8" | GCM-26-1187, overall footprint |
| Ramp length | 30 | 2'-6" | GCM-26-1187 |
| Highest point, raised and tilted | 80 | 6'-8" | GCM-26-1187 |
| Fire main, underside above floor | 122 | 10'-2" | M-104-02, 10'-2" |
| Branch lines, above floor | 126 | 10'-6" | M-104-02, 10'-6" |
| Slab thickness | 6 | 0'-6" | M-104-02 note 2 |
| Anchor embedment | 3.5 | 3-1/2" | GCM-26-1187 |
| Set-out |   |   |   |
| Dimension | Inches | Feet-inches | How it was set |
| Guard face to the gate face of the truck | 36 | 3'-0" | EHS-014 sec. 5 (36 in, plus or minus 2) and the Sept 22 trial |
| West end of ramp, east of tail | 36 | 3'-0" | Chosen. Leaves the truck a straight run at the ramp and clears the drain |
| West edge of unit, east of tail | 66 | 5'-6" |   |
| East edge of unit, east of tail | 128 | 10'-8" |   |
| Center of truck on the unit, east of tail | 97 | 8'-1" | Truck centered on the unit |
| Back edge of unit, from guard face | 80 | 6'-8" | Gate face flush with the front edge of the unit. Confirm on the certified drawing |
| Checks |   |   |   |
| Check | Result (in) | Needed (in) | Meets? |
| Walkway behind the unit | 56 | 44 | Yes |
| Clear depth in front of the disconnect | 56 | 36 | Yes |
| Unit edge to the near edge of the floor drain | 16 | 0 | Yes |
| Flat infeed past the east edge of the unit | 40 | 0 | Yes |
| Highest point of unit to the fire main | 42 | 0 | Yes |
| Slab under the anchors | 2.5 | 0 | Yes |
| Lift travel of the unit, against the 22 in used | 24 | 22 | Yes |
| Platform length for a 48 in truck | 50 | 48 | Yes |
| Interim: where the truck parks, from October 26 |   |   |   |
| Dimension | Inches | Feet-inches | Note |
| West end of truck, east of tail | 73 | 6'-1" | Same center as the new unit |
| East end of truck, east of tail | 121 | 10'-1" |   |
| Gate face, from guard face | 36 | 3'-0" | Same as the Sept 15 trial |
| Why the dumper does not fit |   |   |   |
| Check | Result (in) | Needed (in) | Meets? |
| Height under the fire main, against the dumper's clear height | 122 | 136 | No |
| Short by, at the main | 14 |   |   |
| Short by, at the branch lines | 10 |   |   |
| West of CV-1: space against belt extension (72) plus shorter cage side (84) | 150 | 156 | No |
| Settings at each lift step, from the September 22 trial |   |   |   |
| Bags | Lift (in) | Tilt (deg) | Gate |
| 1 to 8 | 0 | 0 | Upper leaf down |
| 9 to 16 | 11 | 10 | Both leaves down |
| 17 to 24 | 22 | 20 | Both leaves down |
| Power |   |   |   |
| Item | Value | Unit | Source |
| Conduit route, lowest height above floor | 108 | in | Chosen: 9'-0". Above the unit (80) and below the branch lines (126) |
| Unit current | 3.4 | A | GCM-26-1187 |
| Disconnect rating | 30 | A | M-104-02 note 4 |

**Sheet: Dates**

| Dates |   |   |   |
|---|---|---|---|
| Worked forward from capital review and back from the deadline. |   |   |   |
| Step | Date | Day | How |
| Capital review | 2026-10-29 | Thu | Given |
| Both orders placed | 2026-10-30 | Fri | Day after review |
| Lift units on site, latest | 2027-01-01 | Fri | 9 weeks |
| Installation, Saturday after 14:30 and Sunday | 2027-01-09 | Sat | Dock is down |
| Start-up | 2027-01-11 | Mon | Monday 06:00 |
| Deadline | 2027-01-29 | Fri | Given |
| Days between start-up and the deadline | 18 |   |   |
| Last day to order and still make the last weekend | 2026-11-20 | Fri | Delivery the Friday before |
| Casters and gate kits on site | 2026-11-13 | Fri | 2 weeks |
| First day of refit | 2026-11-16 | Mon | Next working day |
| Working days to refit | 6 |   | Plus the one kit-only truck, T-102, on the last day |
| Refit finished | 2026-11-23 | Mon | Monday to Friday |
| Notice to hospitals sent | 2026-10-30 | Fri | Same day as the orders |
| Earliest the bag limit can take effect | 2026-11-29 | Sun | 30 days |
| New bag limit in force | 2026-12-01 | Tue |   |
| Interim measures start | 2026-10-26 | Mon |   |
| Interim limits run out | 2027-02-23 | Tue | 120 days |
| Re-measure finished by | 2027-02-10 | Wed | 30 days |
| Other action dates, chosen |   |   |   |
| Step | Date | Day | Why |
| Gulf Crescent answers in writing | 2026-11-13 | Fri | Two weeks after the order, before the units ship |
| First weekly list of heavy bags to hospitals | 2026-12-04 | Fri | First Friday under the new limit |
| Conduit, hookup and lockout procedure ready; 60-bag check done | 2027-01-08 | Fri | Friday before installation |
| EHS check before first use | 2027-01-10 | Sun | Sunday, after anchoring |
| First spare installation weekend | 2027-01-16 | Sat | Saturday |
| Gulf Crescent price holds to | 2026-11-30 | Mon | GCM-26-1187 |
| Delta price holds to | 2026-12-01 | Tue | DCC-5526 |
| Options turned down |   |   |   |
| Step | Date | Day | How |
| Spring inserts on site | 2026-12-04 | Fri | 5 weeks |
| Dumper delivered, earliest | 2027-03-19 | Fri | 20 weeks, if drawings were approved the day it was ordered |
| Dumper running, earliest | 2027-03-29 | Mon | Five working days of installation the following week, then Monday |
| Dumper delivered, latest | 2027-04-02 | Fri | 22 weeks |
| Dumper late by, at the earliest (days) | 59 |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every number typed by hand is here in blue, with its source. Trial measurements stay in the original data sheets at the back of this file. Change a blue cell and everything follows. |   |   |   |
| Limits |   |   |   |
| Item | Value | Unit | Source or reason |
| CLI limit, changed job | 1 |   | EHS-014 sec. 2 |
| FILI limit, changed job, every lift | 1 |   | EHS-014 sec. 2 |
| CLI and FILI interim limit | 2 |   | EHS-014 sec. 2 |
| Interim limit, longest use | 120 | days | EHS-014 sec. 2 |
| Push limit, initial or ramp peak | 50 | lb | EHS-014 sec. 3 |
| Push limit, sustained | 25 | lb | EHS-014 sec. 3 |
| Budget | 48000 | \$ | D. Ford, Oct 19 |
| Deadline to be running | 2027-01-29 |   | D. Ford, Oct 19 |
| Trucks per position per shift | 56 |   | Job sheet |
| Bags per full truck | 24 |   | Job sheet |
| Lifting |   |   |   |
| Item | Value | Unit | Source or reason |
| Load constant | 51 | lb | NIOSH 94-110 |
| Coupling multiplier, poor | 0.9 |   | NIOSH 94-110 Table 7. EHS-014 sec. 2 item 5: soft bag, no handles. 0.90 both above and below V = 30 in |
| Hand height at the end of the lift | 42 | in | Job sheet: hands clear the guard at about 42 in. Dropped, not placed, so no separate calculation at the destination |
| Bag limit today | 40 | lb | Member agreement sec. 6.2 |
| Bag limit recommended | 30 | lb | Judgment: highest round number under the calculated ceiling on the Bag limit sheet |
| Prices |   |   |   |
| Item | Value | Unit | Source or reason |
| LT-2200 lift and tilt unit | 14850 | \$ each | GCM-26-1187 item 1 |
| NEMA 4X pendant and foot switch | 410 | \$ each | GCM-26-1187 item 2. Needed: EHS-014 sec. 5, wet location |
| Skirt, four sides | 640 | \$ each | GCM-26-1187 item 3. Needed: EHS-014 sec. 5 |
| Freight, both units | 1150 | \$ | GCM-26-1187 item 4 |
| Set, anchor, commission, instruct, weekend rate | 2900 | \$ | GCM-26-1187 item 5 |
| Electrical hookup | 950 | \$ per unit | M. Stewart, site notes. Not in the quote |
| Caster set of 4 | 84 | \$ per truck | DCC-5526 item B |
| Gate hinge and latch kit | 46 | \$ per truck | DCC-5526 item C |
| Freight, casters and gate kits | 180 | \$ per order | DCC-5526 terms 1. B and C ship together |
| SP-30 spring insert | 385 | \$ per truck | DCC-5526 item A |
| Freight, spring inserts | 1400 | \$ | DCC-5526 terms 1 |
| Dumper | 61900 | \$ | TPL-2026-318 item 1 |
| Dumper hopper and belt extension | 11350 | \$ | TPL-2026-318 item 2 |
| Dumper freight | 3400 | \$ | TPL-2026-318 item 3 |
| Dumper installation | 9800 | \$ | TPL-2026-318 item 4 |
| Dates and lead times |   |   |   |
| Item | Value | Unit | Source or reason |
| Capital review | 2026-10-29 |   | D. Ford, Oct 19 |
| Orders placed | 2026-10-30 |   | Assumed: the day after capital review |
| Lift units lead time, longest | 9 | weeks | GCM-26-1187 terms 1 (8 to 9 weeks) |
| Casters and gate kits lead time | 2 | weeks | DCC-5526 terms 2 |
| Spring insert lead time | 5 | weeks | DCC-5526 terms 2 |
| Dumper lead time, shortest | 20 | weeks | TPL-2026-318 terms 1, from approved drawings |
| Dumper lead time, longest | 22 | weeks | TPL-2026-318 terms 1 |
| Trucks Maintenance can refit per day | 12 | trucks | M. Stewart, site notes |
| Notice to hospitals | 30 | days | G. Washington, site notes |
| Re-measure after start-up, within | 30 | days | EHS-014 sec. 6 |
| Interim measures start | 2026-10-26 |   | First shift after this recommendation is due |
| Installation weekend (Saturday) | 2027-01-09 |   | Chosen: first full weekend with a week of float after the latest delivery. Dock is down Sat 14:30 to Mon 06:00 |
| Last usable installation weekend (Saturday) | 2027-01-23 |   | Last weekend before the deadline |
| New bag limit in force | 2026-12-01 |   | Chosen: first of the month after the notice runs out |
| Assumption for the interim pushing check |   |   |   |
| Item | Value | Unit | Source or reason |
| Walking speed while assisting a push | 3 | ft/s | Judgment. Used only for the time it takes a second person to help |
| Run, staging to position | 40 | ft | Push forces sheet |

**Sheet: NIOSH tables**

| NIOSH frequency multipliers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Table 5 of NIOSH 94-110. Short = 1 h or less. Moderate = over 1 h, up to 2 h, then recovery of at least 0.3 times the work time. Long = up to 8 h. |   |   |   |   |   |   |
| Lifts per min | Short, V&lt;30 | Short, V&gt;=30 | Moderate, V&lt;30 | Moderate, V&gt;=30 | Long, V&lt;30 | Long, V&gt;=30 |
| 0 | 1 | 1 | 0.95 | 0.95 | 0.85 | 0.85 |
| 0.2 | 1 | 1 | 0.95 | 0.95 | 0.85 | 0.85 |
| 0.5 | 0.97 | 0.97 | 0.92 | 0.92 | 0.81 | 0.81 |
| 1 | 0.94 | 0.94 | 0.88 | 0.88 | 0.75 | 0.75 |
| 2 | 0.91 | 0.91 | 0.84 | 0.84 | 0.65 | 0.65 |
| 3 | 0.88 | 0.88 | 0.79 | 0.79 | 0.55 | 0.55 |
| 4 | 0.84 | 0.84 | 0.72 | 0.72 | 0.45 | 0.45 |
| 5 | 0.8 | 0.8 | 0.6 | 0.6 | 0.35 | 0.35 |
| 6 | 0.75 | 0.75 | 0.5 | 0.5 | 0.27 | 0.27 |
| 7 | 0.7 | 0.7 | 0.42 | 0.42 | 0.22 | 0.22 |
| 8 | 0.6 | 0.6 | 0.35 | 0.35 | 0.18 | 0.18 |
| 9 | 0.52 | 0.52 | 0.3 | 0.3 | 0 | 0.15 |
| 10 | 0.45 | 0.45 | 0.26 | 0.26 | 0 | 0.13 |
| 11 | 0.41 | 0.41 | 0 | 0.23 | 0 | 0 |
| 12 | 0.37 | 0.37 | 0 | 0.21 | 0 | 0 |
| 13 | 0 | 0.34 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0.31 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0.28 | 0 | 0 | 0 | 0 |
| The V&lt;30 and V&gt;=30 columns are the same up to 8 lifts/min. This job runs at 3, so the calculation reads the V&gt;=30 column for every layer. Between rows it interpolates. |   |   |   |   |   |   |

**Sheet: Job**

| SD-2 Soil dock bag loading, positions A and B |   |   |
|---|---|---|
| Lafayette plant. Collected by N. Choi, Sept 2026 |   |   |
| Item | Value | Note |
| Task | Loader takes tied soil bags out of a poly truck by hand and drops them over the belt guard onto CV-1 | Both positions do the same job |
| Positions per shift | 2 | A = north side of CV-1, B = south side |
| Dock shift | 06:00 to 14:30, Mon to Sat | One shift |
| Breaks | 08:00 to 08:15, 10:00 to 10:30 (lunch), 12:15 to 12:30 | Working time 450 min |
| Work blocks | 06:00-08:00, 08:15-10:00, 10:30-12:15, 12:30-14:30 | 120, 105, 105, 120 min |
| Trucks required per position per shift | 56 | 112 for the dock |
| Bags per full truck | 24 | Stacked in 3 layers of 8 |
| Bags per position per shift | 1344 | 56 x 24 |
| Belt height / top of side guard (in) | 34 / 42 | Guard is fixed. Hands clear it at about 42 in |
| Release at belt | Dropped over the guard | Not placed, no control at the destination |
| Bag | Tied poly-woven laundry bag, no handles | Soft, sags, gripped by the neck and underneath |
| One-hand or two-hand | Two hands, one person |   |
| Gloves / gown | Both, required on soil side | Measurements taken with gown on |
| Dock temperature during visits | 82 to 89 F | Heat program HP-07 covers the dock separately |
| Washdown | Floor and equipment hosed at end of shift |   |
| Lift frequency from video, 15-minute samples |   |   |
| Sample | Bags lifted in 15 min | Position / date |
| 06:20 | 44 | A, 09/08/2026 |
| 09:00 | 47 | A, 09/08/2026 |
| 13:10 | 45 | A, 09/08/2026 |
| 06:45 | 43 | B, 09/09/2026 |
| 11:00 | 46 | B, 09/09/2026 |
| 13:40 | 45 | B, 09/09/2026 |

… (7 more sheets in the original file: Lift measurements, Measurement means, Bag weights, Truck cycle, Push forces, Truck register, Dock crew)

## SD-2\_recommendation.docx

[Open the file](output/SD-2_recommendation.docx) · Word document, 321 KB

For Donna Ford, VP Operations. Capital review, Thursday, October 29, 2026. Dated October 23, 2026. The “Start here” tab of SD-2_calculations.xlsx lists the numbers used here and the cell each comes from.

#### Recommendation

**Approve \$44,392 for a lift and tilt unit (Gulf Crescent LT‑2200) at each position, new casters on 72 trucks and gate kits on 9.** It starts Monday, January 11, 18 days before your deadline, with the same 56 trucks per position and the same four people.

**The purchase alone does not meet EHS‑014. Two rules have to change with it:** the four people on the dock trade places at every break, and the soil bag limit drops from 40 lb to 30 lb. With everything in place, the job meets EHS‑014 for lifting and for pushing.

**Table 1. Today and after.** Lifting is the NIOSH index. Over 1.0 is over the limit.

| **Measure**                                                          | **Limit** | **Today**                             | **After** |
|----------------------------------------------------------------------|-----------|---------------------------------------|-----------|
| Composite lifting index (CLI): average bag, all layers, hours worked | 1.0       | 2.65                                  | 0.87      |
| Single worst lift (FILI): heaviest bag, bottom layer                 | 1.0       | 2.84                                  | 0.96      |
| Push to start a loaded truck, hardest measured                       | 50 lb     | 60 lb                                 | 38 lb     |
| Push to keep it rolling, hardest measured                            | 25 lb     | 35 lb                                 | 21 lb     |
| Push up the unit’s ramp, hardest measured                            | 50 lb     | No ramp. Old casters would need 74 lb | 48 lb     |
| Trucks each position can clear per shift                             | 56 needed | 56.3                                  | 59.2      |

The “after” figures come from Noah’s September 22 trial of the same unit. FILI uses a 38 lb bag today, the heaviest of 60 weighed, and a 30 lb bag after.

**Table 2. Every part is needed.** Leave one out and the job fails.

| **Leave out**            | **What happens**                                                                     | **Result**          | **Limit** |
|--------------------------|--------------------------------------------------------------------------------------|---------------------|-----------|
| Lift and tilt units      | Bottom bags are still picked up 10 in off the floor                                  | CLI 1.20, FILI 1.36 | 1.0       |
| Trading places at breaks | Each loader lifts all shift without enough recovery                                  | CLI 1.24            | 1.0       |
| 30 lb bag limit          | The heaviest bags are too heavy even at the best height. One person can lift 31.2 lb | FILI 1.22           | 1.0       |
| Casters                  | Old wheels are too hard to push up the ramp                                          | 74 lb               | 50 lb     |
| Gate kits                | 9 of 110 active trucks have the gate wired shut, so bags come over the side          | Loaded as today     |           |

#### What I need from you on October 29

1.  Approve \$44,392. A deposit of \$17,925 goes with the Gulf Crescent order on October 30.

2.  Approve the 30-day notice to the hospitals for a 30 lb limit (member agreement, section 6.2). Glenda sends it October 30.

3.  Back the rotation at breaks as a permanent part of the job. EHS‑014 accepts rotation when it closes what the equipment leaves, not on its own.

#### Cost

| **Item**                                                 | **Quantity** | **Unit price**      | **Cost**     |
|----------------------------------------------------------|--------------|---------------------|--------------|
| LT‑2200 lift and tilt unit with ramp                     | 2            | \$14,850            | \$29,700     |
| Wet-location controls (NEMA 4X), and skirt on four sides | 2 of each    | \$410 and \$640     | \$2,100      |
| Freight, and weekend setting, anchoring and instruction  | 1            | \$1,150 and \$2,900 | \$4,050      |
| Electrical hookup at DS‑4 and DS‑5 (not in the quote)    | 2            | \$950               | \$1,900      |
| Caster sets                                              | 72           | \$84                | \$6,048      |
| Gate hinge and latch kits                                | 9            | \$46                | \$414        |
| Freight, casters and kits in one order                   | 1            | \$180               | \$180        |
| **Total**                                                |              |                     | **\$44,392** |
| Left in the \$48,000, uncommitted                        |              |                     | \$3,608      |

#### Why not the dumper, and the other options

**Table 3. Options compared.** Same bags and pace for all. The last two index columns give each option the same rotation and 30 lb limit.

| **Option**                                    | **CLI, as tested** | **FILI, as tested** | **CLI, with rotation** | **FILI, 30 lb limit** | **Trucks per shift** | **Cost**                | **Can run**     | **Meets limits?**                    |
|-----------------------------------------------|--------------------|---------------------|------------------------|-----------------------|----------------------|-------------------------|-----------------|--------------------------------------|
| Today                                         | 2.65               | 2.84                | 1.97                   | 2.24                  | 56.3                 | \$0                     | Now             | No                                   |
| **Lift and tilt units**                       | **1.24**           | **1.22**            | **0.87**               | **0.96**              | **59.2**             | **\$44,392**            | **Jan 11**      | **Yes**                              |
| Truck square to belt, gate down, no equipment | 1.64               | 1.72                | 1.20                   | 1.36                  | 57.7                 | \$6,642                 | Nov 23          | No                                   |
| Spring insert in every truck                  | 1.85               | 1.86                | 1.32                   | 1.47                  | 53.2                 | \$49,978                | Dec             | No                                   |
| Dumper                                        | 0                  | 0                   | 0                      | 0                     | 64.3                 | \$86,450 plus pipe work | Mar 29 or later | Lifting yes, but cannot be installed |

All costs except the dumper’s include the casters the pushing limit requires. Spring insert trucks hold 19 bags, so they are counted here as 24-bag trucks.

**The dumper** is the only option that removes the lift, and EHS‑014 section 4 says to do that first if it can be done. Here it cannot:

- **It does not fit under the fire main.** It needs 136 in of clear height. The main is at 122 in and the branch lines at 126 in, so it is 14 in and 10 in short. Drawing M-104-02 says the lines stay where they are this fiscal year.

- **It costs \$86,450,** which is \$38,450 over the limit before any pipe work or casters.

- **It is late.** Delivery takes 20 to 22 weeks from approved drawings, then five working days to install. March 29 is the earliest, and the belt is down for two of those days.

- **It is too long for the space as quoted.** The cage and belt extension need 156 in end to end. There are 150 in west of CV‑1, where full trucks are staged. It was also never trialed.

**Spring inserts** raise the bags but block the gate, so loaders still reach over the side. CLI stays at 1.32 even with rotation. Each truck holds 19 bags instead of 24, so a position clears 53 trucks’ worth, not 56. The cost is \$49,978, over the limit.

**Parking square with the gate down** costs nothing beyond the casters and kits and is better than today. It stops short because the bottom eight bags are still 10 in off the floor. I recommend it as the interim method only.

#### What the loaders do from Monday, October 26, until start-up

This takes CLI to 1.64 at once, 1.20 once the casters are on, and FILI to 1.72. All are under the interim limit of 2.0, which runs out February 23.

1.  **Park square, gate to the belt.** Gate face 36 in off the belt guard, truck centered 8 ft 1 in from the tail end of CV‑1. Noah marks both spots on the floor this weekend.

2.  **Drop the gate before the first bag.** Stand in the gap, lift through the gate, step, turn and drop the bag on the belt. Nothing comes over the 36 in side.

3.  **For the bottom eight, pull the bag to the gate edge before lifting it.** Work a stuck bag loose on the truck floor first.

4.  **Two people on every loaded truck with old 5 in casters, until November 23.** The second is the wash or scale person, not the other loader. That is about 73 trucks a shift for the dock, and it halves the push on each person.

5.  **Nine trucks have the gate wired shut** (listed on page 3). If one arrives full, both loaders lift the bottom eight together. Once empty, it goes to Maintenance until its kit is on. That takes up to nine of the 110 active trucks out of use until mid-November.

6.  **Trade places at every break,** by this table. The first number lifts 06:00 to 08:00 and 10:30 to 12:15. The second lifts 08:15 to 10:00 and 12:30 to 14:30. Nobody lifts more than 120 minutes at a stretch, or 225 in a shift.

|                            | **Monday** | **Tuesday to Thursday** | **Friday** | **Saturday** |
|----------------------------|------------|-------------------------|------------|--------------|
| Trade with truck wash      | 2231, 2340 | 2231, 1984              | 2231, 1984 | 2296, 1984   |
| Trade with scale and tally | 2207, 2318 | 2207, 2318              | 2207, 2340 | 2318, 2340   |

Everyone in the table already holds the sign-offs, and it uses only people on shift that day. The rotation continues after start-up.

#### Where the equipment goes

(picture: Dimensioned plan of the soil dock. Each lift unit sits 36 inches off the CV-1 guard, with its ramp on the west end starting 36 inches east of the tail end of CV-1, and the walkway behind it 56 inches clear.)

**Sketch 1.** Plan, drawn to scale from M-104-02 Rev C and the Gulf Crescent quote. East-west dimensions start at the tail end of CV‑1. A and B mirror each other.

- **Set-out.** Hold 36 in (34 to 38 in) from the guard to the gate face of a truck clamped on the unit. The sketch assumes the gate face is flush with the front of the unit, which the quote does not say. If it sits back, move the unit toward the belt by that amount. The walkway only gets wider. Dry-fit a truck before drilling.

- **Order one of each hand.** Facing the belt guard from the truck, the ramp is on the right at A and on the left at B.

- **Anchors.** Four 1/2 in wedge anchors per unit, 3-1/2 in deep in the 6 in slab. Gulf Crescent supplies the hole pattern and sets them.

- **Power.** A from DS‑4, B from DS‑5. Run conduit overhead at 9 ft 0 in or higher and below the branch lines, not across the walkway and not hung from fire pipe. The units draw 3.4 A, so the electrician sizes the fuses to the nameplate. I assumed the \$950 per unit covers an overhead run.

- **Settings.** Preset 1: 11 in lift, with 10° tilt. Preset 2: 22 in lift, with 20° tilt. The quote lists presets for height only, so mark 10° and 20° on the unit. Page 4 gives the sequence.

- **Order quantities.** Caster sets: 72, for every active truck T‑001 to T‑076 plus T‑115 and T‑116. Gate kits: 9, for T‑005, T‑014, T‑022, T‑029, T‑037, T‑046, T‑063, T‑071 and T‑102. Nothing for the six retired trucks.

#### How each truck is run from January 11

| **Bags**  | **Gate**         | **Lift**         | **Tilt** | **Loader does**                                                                            |
|-----------|------------------|------------------|----------|--------------------------------------------------------------------------------------------|
| Truck on  | Shut             | 0 in             | 0°       | Push on from the west, gate toward the belt. Against the stops, clamp on, caster brakes on |
| 1 to 8    | Upper leaf down  | 0 in             | 0°       | Unload the top layer                                                                       |
| 9 to 16   | Both leaves down | 11 in (preset 1) | 10°      | Stand clear, hold the control until it stops, then unload                                  |
| 17 to 24  | Both leaves down | 22 in (preset 2) | 20°      | Same                                                                                       |
| Truck off | Shut             | 0 in             | 0°       | Lower fully, clamp and brakes off, back down the ramp to the west                          |

These are the settings from the September 22 trial. **A bag over 30 lb is lifted by both loaders together.** Suspect OR and ED bags from Cypress Point and Atchafalaya General first, and use the floor scale if in doubt. The scale person writes down the hospital and unit from the tag.

#### Who does what, and when

| **Action**                                                                                                                                                                         | **Name**                           | **By**                               |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|--------------------------------------|
| Mark the two parking spots. Show all six crew the interim method before their first shift on it                                                                                    | Noah Choi                          | Mon Oct 26, 06:00                    |
| Start the rotation. Hold the nine wired-shut trucks as they empty                                                                                                                  | Scott Hayes                        | Mon Oct 26                           |
| Approve \$44,392, the 30 lb limit and the rotation                                                                                                                                 | Donna Ford                         | Thu Oct 29                           |
| Place both orders. Have Gulf Crescent confirm in writing: one unit of each hand, gate face position, hole pattern, and that the main control box is NEMA 4X as well as the pendant | Noah Choi                          | Order Fri Oct 30. Answers Fri Nov 13 |
| Send hospitals the 30-day notice. Limit in force Tuesday, December 1                                                                                                               | Glenda Washington                  | Fri Oct 30                           |
| Fit 72 caster sets and 9 gate kits, 12 trucks a day. Old-caster trucks with wired gates go first                                                                                   | Marvin Stewart                     | Mon Nov 16 to Mon Nov 23             |
| Send each hospital its list of bags over 30 lb, every Friday                                                                                                                       | Glenda Washington                  | From Fri Dec 4                       |
| Run conduit and hook up. Write the lockout procedure                                                                                                                               | Marvin Stewart                     | Fri Jan 8                            |
| Weigh 60 bags at random. Report how many are over 30 lb                                                                                                                            | Noah Choi                          | Fri Jan 8                            |
| Set, anchor, commission. Dock is down Saturday 14:30 to Monday 06:00. Spare weekends: Jan 16 and Jan 23                                                                            | Marvin Stewart, with Gulf Crescent | Sat Jan 9 and Sun Jan 10             |
| Check skirt, controls, 36 in zone, 44 in walkway and lockout before first use                                                                                                      | Katherine Franklin                 | Sun Jan 10                           |
| Start up. Instruct each person before their first turn on the unit                                                                                                                 | Scott Hayes, Noah Choi             | Mon Jan 11, 06:00                    |
| Repeat all the September measurements. Close the job, or revise this recommendation                                                                                                | Noah Choi, then Katherine Franklin | Wed Feb 10                           |

The last day to order and still make January 29 is November 20, at the full nine-week lead time. The Gulf Crescent price holds to November 30 and the Delta price to December 1.

#### What could go wrong

- **The hospitals do not hold to 30 lb.** This is the weakest part. All 8 bags over 30 lb came from the OR and ED at Cypress Point (5) and Atchafalaya General (3). If nothing changes there, about 179 bags per position per shift are over, too many to lift in pairs. FILI would be 1.22: good enough to start under the interim limit, not to close the job. Glenda should call those two hospitals when the notice goes out.

- **Hospitals split heavy bags in two.** That would take 63.5 trucks’ worth of bags per position, and the units can clear 59.2. The notice should ask for less in each wet bag, with the rest going into bags that have room (57.4 trucks).

- **The ramp push is close to the limit:** 48 lb against 50 lb, from five trucks. Keep the ramp hosed clean and re-measure by February 10.

- **The trial was one day at position A.** If the average bag runs at the high end of the sample, CLI is 0.94, still under 1.0.
