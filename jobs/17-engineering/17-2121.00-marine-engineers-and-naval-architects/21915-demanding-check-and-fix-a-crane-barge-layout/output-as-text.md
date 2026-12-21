# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRC\_Crane\_Cab\_Card.pdf

[Open the file](output/WRC_Crane_Cab_Card.pdf) · PDF, 6 KB

```
HC-110 CAB CARD
White Rock Creek stoplogs. Post in cab.
LOAD CELL READS
UPPER
MIDDLE
LOWER
Coming up in water, about
22,000
26,700
31,500
Hanging dry, about
25,400
30,500
36,000
MOST BEFORE SWINGING
26,500
31,500
37,000
STOP
28,000 33,000 37,500
SET DOWN, center
43½ ft
34½ ft
25½ ft
   far edge touches at
47 ft
38 ft
29 ft
Pounds, on your cab display. The block is already allowed for. Upper first, Middle, then Lower.
PICK AT THE SLOT
38 ft
never past 40 ft  (boom about 71°)
SWING LOADED
32 ft
never past 35 ft  (boom about 74°)
SWING EMPTY
55 ft
50 to 60 ft  (boom about 58°)
Radius is center pin to hoist line, with the raft tipped the way it is. Hold it with the boom.
STOP WORK IF
List hits 2½°, any direction, hook
loaded or empty. About 2° is the worst you
should see.
Cell hits the STOP number. Set it back.
Do not swing.
Radius goes past the limits at left.
Wind 20 mph steady. At 35, lay the boom
on the rest.
Waves 1 ft, or it is getting dark.
Water on any corner of the deck, or in any
tank.
Anyone under the load, or a diver in the
water while a section moves.
1. Boom over stern. Put the beam on. Never swing a
bare block.
2. Boom down to 55. Swing RIGHT over port to the
tower.
3. Over the slot, boom up to 38. Latch on.
4. Jacks break it loose, not the crane.
5. Bow drops about 1 ft and the line drifts out about 2
ft. Boom up. Keep the line plumb.
6. Hang it till it quits dripping and the cell holds
steady. Still too heavy to swing? Put it back. Wash
it out.
7. Clear of the tower, boom up to 32. Swing LEFT
over port, slow.
8. Over the stern, go to the set-down radius. Skin
plate faces you. Far edge down first, lay it toward
you.
9. Boom down to 55 before you swing back.
TOWER
W
W
W
W
VAN
K-RAIL
UPPER
MIDDLE
LOWER
LOADED: LEFT
EMPTY: RIGHT
NEVER swing over
starboard. Crew in van.
Stopped? Call Nadia Little,
559-555-0142
```

## WRC\_Raft\_Calculations.xlsx

[Open the file](output/WRC_Raft_Calculations.xlsx) · Excel workbook, 791 KB

**Sheet: Start here**

| White Rock Creek stoplog removal: raft stability and strength calculations |   |
|---|---|
| Raft of eight PC60-40 with HC-110 crawler crane. District Contract 2026-14. Backs up the stability and strength package PDF. |   |
| What it shows | Every stage from leaving the landing to heading home loaded, for the recommended arrangement (99 cases) and six others. Units are lb and ft. |
| How to trace a number | Start at Summary. It names the worst case. Find that case in Plan cases and follow the formulas back to Inputs. Each input names its source. |
| To try something | Change a cream cell in Inputs or Configs. Everything recalculates except Solver checks. |
| Summary | Worst list, joint load, crane load, mat pressure, freeboard and draft, against the limits. |
| Inputs | Weights, centers and limits, each with its source. Assumed values say ASSUMED. |
| Stoplogs | Section weights from the 2009 load cell plus 2011 steel, silt, breakaway, and the load cell limits. |
| Chart | HC-110 barge ratings as published. |
| Float check | November 9 freeboards, and the water they point to in 40-117. |
| Configs, Fixed weights | The arrangements compared and everything sitting on each. |
| Plan cases | Recommended arrangement, one row per case. |
| Option cases | Rev A, Rev A with K-rail, with two more 40s, with four 20s, and the crane moved without K-rail. |
| Deck, wind, lake | Timber and K-rail pressure, wind list, mooring load, lake level against the platform, tie-down force. |
| Cost | Our rates applied to each fix. |
| Solver checks | Tolerance, flooding and load-loss runs. Typed results from the Python listing. |
| Solver code | The Python that ran them. It is an independent check on the formulas. |
| Method | The raft is a box, so the waterplane stays a full rectangle while the bottom is wet and the deck is dry. Trim slope = (CG - center) / GM fore and aft. Heel slope likewise. The boom angle in each case is solved so the stated operating radius is the true one at the final list, as HC110-BR-04 Note 4 … |
| Signs | x from the bow. y + to port. Trim is negative bow down. Heel is + port down. Joint moment is + hogging. Swing angle 0 is over the bow, 90 over port, 180 over the stern. |
| Cross-check | The Python solver integrates pressure over a grid and lets corners lift or flood. On all 99 plan cases it matches these formulas within 0.01 deg of list, 1 kip-ft of joint moment and 1 psf of mat pressure. On the arrangements that lift a corner clear, the formulas are within 0.02 deg and 7 kip-ft. |
| Joint load | Full machine resultant on the forward side of the joint, load on the hook included, per TM-PC60 Section 3. |

**Sheet: Summary**

| Worst result at any stage |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Live from the case sheets. |   |   |   |   |   |   |   |   |   |
| Recommended arrangement (F) | Limit | Worst | At case | Stage | Result |   |   |   |   |
| Most list, deg | 2.5 | 2.0965 | S105 | First swing to bow, beam on hook | OK |   |   |   |   |
| Most hogging at joint, kip-ft | 720 | 347.024 | B0 | Picking up lifting beam over stern | OK |   |   |   |   |
| Most sagging at joint, kip-ft | -1000 | -373.838 | UT | Upper: touching down, far edge | OK |   |   |   |   |
| Share of joint rating | 1 | 0.482 | B0 | Picking up lifting beam over stern | OK |   |   |   |   |
| Share of rated load (9.99 = no rating) | 0.85 | 0.7404 | LP | Lower: pick at stop weight | OK |   |   |   |   |
| Peak mat pressure, psf | 1000 | 944.215 | LE | Lower: landed, hook light | OK |   |   |   |   |
| Lowest deck edge above water, ft | 0 | 1.5504 | L090 | Lower: swinging loaded | OK |   |   |   |   |
| Least draft, ft | 0 | 1.272 | S120 | First swing to bow, beam on hook | OK |   |   |   |   |
| Same, at the 40 ft posted limit and 2.5 deg | 0.85 | 0.8402 |   | Lower section at STOP, 2 ft long on radius | OK |   |   |   |   |
| Cases that pass / cases run |   | 99 | 99 |   |   |   |   |   |   |
| All arrangements | List, deg | Hog, kip-ft | Hog rating, kip-ft | Sag rating, kip-ft | Sag, kip-ft | Mats, psf \* | Deck edge, ft | Least draft, ft | Crane share \*\* |
| A  Rev A as drawn | 3.8795 | 682.381 | 720 | -1000 | -519.333 | 1141.99 | 0.1491 | -0.2086 | 9.99 |
| B  Rev A + 4 K-rail on stern | 3.4154 | 951.925 | 720 | -1000 | -201.512 | 1133.91 | 0.4317 | 0.3893 | 9.99 |
| C  Rev A + 8 K-rail on stern | 3.0144 | 1223.22 | 720 | -1000 | 118.473 | 1125.8 | 0.7154 | 0.9885 | 9.99 |
| D  Rev A + two PC60-40 (50 ft wide) | 2.8617 | 695.28 | 900 | -1250 | -466.205 | 1122.05 | 1.0565 | 0.1858 | 9.99 |
| E  Crane moved to 22 ft, no K-rail | 2.7506 | 74.09 | 720 | -1000 | -671.713 | 958.473 | 1.2027 | 0.5698 | 9.99 |
| F  RECOMMENDED: crane at 22 ft + 4 K-rail | 2.0965 | 347.024 | 720 | -1000 | -373.838 | 944.215 | 1.5504 | 1.272 | 0.7404 |
| G  Rev A + four PC60-20 on stern (100 x 40) | 2.9813 | 1192.91 | 720 | -1000 | -230.153 | 1125.69 | 0.6172 | -0.1413 | 9.99 |
| \*  Straight-line pressure formula. Where it gives more than about 960 psf with an empty hook, the light edge of the mats has lifted and the true peak is higher still. |   |   |   |   |   |   |   |   |   |
| \*\* 999% means the list was over 2.5 degrees at some stage with the hook in use, so the crane has no rating there at all. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Cream cells are typed values. Everything else in the workbook is a formula unless its heading says otherwise. |   |   |   |
| Item | Value | Unit | Source |
| Water and modules |   |   |   |
| Fresh water | 62.4 | lb/cu ft | Reservoir is fresh. The manual's Table 4 drafts are for salt water at 64 and are not used. |
| Module depth | 6 | ft | TM-PC60 Rev 6, Table 1 |
| PC60-40 weight | 33500 | lb | TM-PC60 Rev 6, Table 1 |
| PC60-40 VCG above baseline | 2.9 | ft | TM-PC60 Rev 6, Table 1 |
| PC60-20 weight | 18100 | lb | TM-PC60 Rev 6, Table 1 |
| Compartment floor, PC60-40 half: length | 19.4 | ft | TM-PC60 Rev 6, Section 1 |
| Compartment floor, PC60-40 half: width | 9.7 | ft | TM-PC60 Rev 6, Section 1 |
| Ratings |   |   |   |
| Hogging moment per 10 ft width | 180 | kip-ft | TM-PC60 Rev 6, Table 2 |
| Sagging moment per 10 ft width | 250 | kip-ft | TM-PC60 Rev 6, Table 2 |
| Joint shear per 10 ft width | 35 | kips | TM-PC60 Rev 6, Table 2 |
| Peak pressure under mats | 1000 | psf | TM-PC60 Rev 6, Table 3 |
| Uniform stowed cargo | 600 | psf | TM-PC60 Rev 6, Table 3 |
| Maximum list to operate or swing | 2.5 | deg | HC110-BR-04, Notes 2 and 3 (any direction, load or no load) |
| District limit on rated load | 0.85 | ratio | Spec 35 05 20, para 3.01 |
| Crane HC-110, 100 ft boom, 66,000 lb counterweight |   |   |   |
| Carbody, crawlers, track frames | 84000 | lb | HC110-BR-04, Section 1 |
| z above ground | 3 | ft | HC110-BR-04, Section 1 |
| Upperworks | 42500 | lb | HC110-BR-04, Section 1 |
| r | -3.5 | ft | HC110-BR-04, Section 1 |
| z above ground | 7.5 | ft | HC110-BR-04, Section 1 |
| Counterweight | 66000 | lb | HC110-BR-04, Section 1 |
| r | -14 | ft | HC110-BR-04, Section 1 |
| z above ground | 6 | ft | HC110-BR-04, Section 1 |
| Boom with pendants and reeving | 12400 | lb | HC110-BR-04, Section 1 |
| CG along boom from foot | 48 | ft | HC110-BR-04, Section 1 (48% of 100 ft) |
| Boom foot pin r | 3.5 | ft | HC110-BR-04, Section 1 |
| Boom foot pin z above ground | 6 | ft | HC110-BR-04, Section 1 |
| Boom length | 100 | ft | HC110-BR-04, Section 1 |
| Hook block with ball | 1150 | lb | HC110-BR-04, Section 1. Above the load cell, so it is added to every cell reading. |
| Six 4x20x12 in. fir mats | 21600 | lb | HC110-BR-04, Note 10 |
| Mat pad length, fore and aft | 24 | ft | HC110-BR-04, Note 10 |
| Mat pad width | 20 | ft | HC110-BR-04, Note 10 |
| Mat thickness | 1 | ft | HC110-BR-04, Note 10 |
| Lifting gear and stoplogs |   |   |   |
| Lifting beam | 2400 | lb | 2009 pull log, Setup |
| Slings and shackles | 500 | lb | 2009 pull log, Setup |
| Gear below the load cell | 2900 | lb | Formula |
| Upper section, clean and dry | 22450 | lb | Stoplogs sheet: 2009 weighed plus 2011 added steel |
| Middle section, clean and dry | 27550 | lb | Stoplogs sheet: 2009 weighed plus 2011 added steel |
| Lower section, clean and dry | 33100 | lb | Stoplogs sheet: 2009 weighed plus 2011 added steel |
| Stowed section CG above deck | 2.33 | ft | 1.0 ft cribbing + 1'-4" CG above skin plate (D-1142-24, Notes 3 and 4) |
| Upper: STOP reading while pulling | 28000 | lb on cell | Set here. See Stoplogs sheet. |
| Upper: most allowed before swinging | 26500 | lb on cell | Set here. See Stoplogs sheet. |
| Middle: STOP reading while pulling | 33000 | lb on cell | Set here. See Stoplogs sheet. |
| Middle: most allowed before swinging | 31500 | lb on cell | Set here. See Stoplogs sheet. |
| Lower: STOP reading while pulling | 37500 | lb on cell | Set here. See Stoplogs sheet. |
| Lower: most allowed before swinging | 37000 | lb on cell | Set here. See Stoplogs sheet. |
| Deck items |   |   |   |
| Winch, fwd port | 2350 | lb | Float log, Deck gear sheet (port is +, starboard is -) |
| from bow | 5 | ft | Float log, Deck gear sheet (port is +, starboard is -) |
| from centerline | 17 | ft | Float log, Deck gear sheet (port is +, starboard is -) |
| CG above deck | 1.5 | ft | Float log, Deck gear sheet (port is +, starboard is -) |
| Winch, fwd stbd | 2350 | lb | Float log, Deck gear sheet (port is +, starboard is -) |
| from bow | 5 | ft | Float log, Deck gear sheet (port is +, starboard is -) |
| from centerline | -17 | ft | Float log, Deck gear sheet (port is +, starboard is -) |

… (25 more rows in the original file)

**Sheet: Stoplogs**

| What the stoplogs weigh and what the load cell should read |   |   |   |   |
|---|---|---|---|---|
|   | Upper | Middle | Lower | Source or note |
| 1968 drawing weight, bare steel | 19800 | 24600 | 29900 | D-1142-24. For comparison only. |
| 2009 load cell, hung 10 min, steady and dry | 23600 | 28500 | 33900 | 2009 pull log, last reading each section |
| Beam, slings and shackles on the 2009 cell | 2900 | 2900 | 2900 | 2009 pull log: cell zeroed on bare shackle, gear logged as 2,900 lb |
| 2009 section weight | 20700 | 25600 | 31000 | Weighed |
| Heavier than the drawing by | 0.0455 | 0.0407 | 0.0368 | Mill tolerance, weld, coating, old scale |
| 2011 doubler, shoes and seals | 1750 | 1950 | 2100 | D-2011-07. Computed, never weighed. |
| Drains: confirmed clear August 2011, found plugged October 2026 |   |   |   | D-2011-07 item E against Dive Report 26-118 |
| Section weight today, clean and dry | 22450 | 27550 | 33100 | Used everywhere in this workbook |
| Expected steady cell reading, clean and drained | 25350 | 30450 | 36000 | Section + beam + slings |
| 2009 extra when bottom edge cleared water | 1500 | 1500 | 1500 | 2009 pull log. Water running out of clear drains. |
| Expected peak as it leaves the water | 26850 | 31950 | 37500 |   |
| 2009 average while moving under water | 20633.3 | 24950 | 29666.7 | 2009 pull log, mean of readings at 5 to 44 ft hook travel |
| Expected today while moving under water, about | 22160.5 | 26651.7 | 31499.2 | Added steel weighed in water |
| STOP reading while pulling | 28000 | 33000 | 37500 | Analysed as a full hook load in the Plan sheet |
| Most allowed before swinging | 26500 | 31500 | 37000 | Analysed at every swing angle in the Plan sheet |
| Hook load at STOP, with block | 29150 | 34150 | 38650 |   |
| District limit at 40 ft, list up to 2.5 deg | 39100 | 39100 | 39100 | 85% of 46,000 lb |
| STOP is inside the District limit | Yes | Yes | Yes |   |
| IF THE SILT IS LEFT IN |   |   |   |   |
| Silt depth, top girder, in. | 4 | 6 | 12 | Dive Report 26-118 |
| Silt depth, bottom girder, in. | 3 | 5 | 11 | Dive Report 26-118 |
| Pocket plan area, sq ft | 37.5 | 37.5 | 37.5 | D-1142-24: 15'-0" clear by 2'-6" clear |
| Silt density, lb/cu ft | 110 | 110 | 110 | ASSUMED for dense gray silt, saturated. Not tested. |
| Silt weight, lb | 2406.25 | 3781.25 | 7906.25 |   |
| Water held above the silt to the 12 in. lip, lb | 3315 | 2535 | 195 | Drains plugged |
| Hook load if not washed | 32221.2 | 37916.2 | 45251.2 |   |
| Share of rated load at 40 ft, list up to 2.5 deg | 0.7005 | 0.8243 | 0.9837 | Limit is 85% |
| Hook load if silt is out but drains stay plugged | 31180 | 36280 | 41830 | Both pockets full of water to the lip |
| Share of rated load at 40 ft | 0.6778 | 0.7887 | 0.9093 | Limit is 85% |
| IF THE CRANE IS USED TO BREAK THEM LOOSE |   |   |   |   |
| 2009 breakaway reading | 31400 | 38900 | 46800 | 2009 pull log. Lower section needed jacks even then. |
| Hook load with 2011 steel and block | 34300 | 42000 | 50050 | No allowance for 17 more years in the slot |
| Share of rated load at 40 ft | 0.7457 | 0.913 | 1.088 | Limit is 85% |

**Sheet: Float check**

| What the November 9 freeboards say |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Level side to side with 15,800 lb of gear on the starboard side means something heavy is hiding on the port side. |   |   |   |   |   |   |   |
| Station | From bow, ft | From CL, ft | Measured freeboard, in | Draft, ft | Fitted draft, ft | Predicted freeboard, dry hull, in | Measured minus predicted, in |
| Bow port | 0 | 20 | 56.75 | 1.2708 | 1.2708 | 57.7762 | -1.0262 |
| Bow starboard | 0 | -20 | 57 | 1.25 | 1.25 | 53.5233 | 3.4767 |
| Midships port | 40 | 20 | 53.25 | 1.5625 | 1.5625 | 56.5062 | -3.2562 |
| Midships starboard | 40 | -20 | 53.5 | 1.5417 | 1.5417 | 52.2534 | 1.2466 |
| Stern port | 80 | 20 | 49.75 | 1.8542 | 1.8542 | 55.2363 | -5.4863 |
| Stern starboard | 80 | -20 | 50 | 1.8333 | 1.8333 | 50.9834 | -0.9834 |
| From the readings |   |   |   |   |   |   |   |
| Mean draft, ft | 1.5521 |   |   |   |   |   |   |
| Slope fore and aft, ft/ft | 0.0073 | + is down by the stern |   |   |   |   |   |
| Slope across, ft/ft | 0.0005 | + is down to port |   |   |   |   |   |
| Displacement, lb | 309920 |   |   |   |   |   |   |
| What should be there |   |   |   |   |   |   |   |
| Eight modules, lb | 268000 |   |   |   |   |   |   |
| Deck gear, lb | 25200 |   |   |   |   |   |   |
| Total, lb | 293200 |   |   |   |   |   |   |
| CG from bow, ft | 40.954 |   |   |   |   |   |   |
| CG from centerline, ft | -0.781 |   |   |   |   |   |   |
| CG above baseline, ft | 3.3874 |   |   |   |   |   |   |
| Unexplained |   |   |   |   |   |   |   |
| Extra weight aboard, lb | 16720 |   |   |   |   |   |   |
| its position from bow, ft | 69.362 | Center of aft compartment of 40-117 is 70 ft |   |   |   |   |   |
| its position from centerline, ft | 14.5003 | Center of aft compartment of 40-117 is 15 ft to port |   |   |   |   |   |
| Dry-hull prediction, gear only |   |   |   |   |   |   |   |
| Mean draft, ft | 1.4683 |   |   |   |   |   |   |
| Slope fore and aft | 0.0026 |   |   |   |   |   |   |
| Slope across | -0.0089 |   |   |   |   |   |   |
| Depth of water in that compartment, in. | 17.0868 | Expect this on the sounding stick, give or take 4 in. |   |   |   |   |   |
| Weight of 1/4 in. of freeboard everywhere, lb | 4160 | Reading precision, for scale |   |   |   |   |   |
| 1.5% on all modules, lb | 4020 | Cannot explain it, and has no reason to sit in one corner |   |   |   |   |   |

**Sheet: Configs**

| Arrangements compared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a cream cell here and every case below follows. Sums come from the Fixed weights sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Arrangement | Raft length | Raft width | Crane center from bow | Upper x | Upper y | Middle x | Middle y | Lower x | Lower y | Pick radius | Loaded swing radius | Empty swing radius | Shift of gear across | Fixed weight, lb |
| A | Rev A as drawn | 80 | 40 | 15 | 40 | 0 | 49 | 0 | 58 | 0 | 31 | 31 | 31 | 0 | 304340 |
| B | Rev A + 4 K-rail on stern | 80 | 40 | 15 | 40 | 0 | 49 | 0 | 58 | 0 | 31 | 31 | 31 | 0 | 336340 |
| C | Rev A + 8 K-rail on stern | 80 | 40 | 15 | 40 | 0 | 49 | 0 | 58 | 0 | 31 | 31 | 31 | 0 | 368340 |
| D | Rev A + two PC60-40 (50 ft wide) | 80 | 50 | 15 | 40 | 0 | 49 | 0 | 58 | 0 | 31 | 31 | 31 | -5 | 371340 |
| E | Crane moved to 22 ft, no K-rail | 80 | 40 | 22 | 65.5 | 2 | 56.5 | 2 | 47.5 | 2 | 38 | 32 | 55 | 0 | 304340 |
| F | RECOMMENDED: crane at 22 ft + 4 K-rail | 80 | 40 | 22 | 65.5 | 2 | 56.5 | 2 | 47.5 | 2 | 38 | 32 | 55 | 0 | 336340 |
| G | Rev A + four PC60-20 on stern (100 x 40) | 100 | 40 | 15 | 40 | 0 | 49 | 0 | 58 | 0 | 31 | 31 | 31 | 0 | 376740 |
| Slot is 16 ft ahead of the bow. Transverse joint checked is at 40 ft from the bow. In arrangements E and F the three landing spots move with the crane. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 100 ft raft (G) has a second joint at 80 ft. It is less loaded than the one at 40 ft and was checked in the solver only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fixed weights**

| Everything on the raft except the crane, hook load and stoplogs, by arrangement |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Key | Item | Weight, lb | x from bow, ft | y from CL, ft | z above baseline, ft | W x | W y | W z | Weight fwd of joint | Moment about joint at 40 ft |
| A | PC60-40, fwd row 1 from stbd | 33500 | 20 | -15 | 2.9 | 670000 | -502500 | 97150 | 33500 | 670000 |
| A | PC60-40, fwd row 2 from stbd | 33500 | 20 | -5 | 2.9 | 670000 | -167500 | 97150 | 33500 | 670000 |
| A | PC60-40, fwd row 3 from stbd | 33500 | 20 | 5 | 2.9 | 670000 | 167500 | 97150 | 33500 | 670000 |
| A | PC60-40, fwd row 4 from stbd | 33500 | 20 | 15 | 2.9 | 670000 | 502500 | 97150 | 33500 | 670000 |
| A | PC60-40, aft row 1 from stbd | 33500 | 60 | -15 | 2.9 | 2010000 | -502500 | 97150 | 0 | 0 |
| A | PC60-40, aft row 2 from stbd | 33500 | 60 | -5 | 2.9 | 2010000 | -167500 | 97150 | 0 | 0 |
| A | PC60-40, aft row 3 from stbd | 33500 | 60 | 5 | 2.9 | 2010000 | 167500 | 97150 | 0 | 0 |
| A | PC60-40, aft row 4 from stbd | 33500 | 60 | 15 | 2.9 | 2010000 | 502500 | 97150 | 0 | 0 |
| A | Winch fwd port | 2350 | 5 | 17 | 7.5 | 11750 | 39950 | 17625 | 2350 | 82250 |
| A | Winch fwd stbd | 2350 | 5 | -17 | 7.5 | 11750 | -39950 | 17625 | 2350 | 82250 |
| A | Winch aft port | 2350 | 76 | 17 | 7.5 | 178600 | 39950 | 17625 | 0 | 0 |
| A | Winch aft stbd | 2350 | 76 | -17 | 7.5 | 178600 | -39950 | 17625 | 0 | 0 |
| A | Dive control van | 10600 | 63 | -14 | 9.8 | 667800 | -148400 | 103880 | 0 | 0 |
| A | Compressor and generator | 5200 | 46 | -15.5 | 8 | 239200 | -80600 | 41600 | 0 | 0 |
| A | Allowance | 2500 | 36 | -12 | 8 | 90000 | -30000 | 20000 | 2500 | 10000 |
| A | Cribbing for Upper | 2880 | 40 | 0 | 6.5 | 115200 | 0 | 18720 | 0 | 0 |
| A | Cribbing for Middle | 2880 | 49 | 0 | 6.5 | 141120 | 0 | 18720 | 0 | 0 |
| A | Cribbing for Lower | 2880 | 58 | 0 | 6.5 | 167040 | 0 | 18720 | 0 | 0 |
| B | PC60-40, fwd row 1 from stbd | 33500 | 20 | -15 | 2.9 | 670000 | -502500 | 97150 | 33500 | 670000 |
| B | PC60-40, fwd row 2 from stbd | 33500 | 20 | -5 | 2.9 | 670000 | -167500 | 97150 | 33500 | 670000 |
| B | PC60-40, fwd row 3 from stbd | 33500 | 20 | 5 | 2.9 | 670000 | 167500 | 97150 | 33500 | 670000 |
| B | PC60-40, fwd row 4 from stbd | 33500 | 20 | 15 | 2.9 | 670000 | 502500 | 97150 | 33500 | 670000 |
| B | PC60-40, aft row 1 from stbd | 33500 | 60 | -15 | 2.9 | 2010000 | -502500 | 97150 | 0 | 0 |
| B | PC60-40, aft row 2 from stbd | 33500 | 60 | -5 | 2.9 | 2010000 | -167500 | 97150 | 0 | 0 |
| B | PC60-40, aft row 3 from stbd | 33500 | 60 | 5 | 2.9 | 2010000 | 167500 | 97150 | 0 | 0 |
| B | PC60-40, aft row 4 from stbd | 33500 | 60 | 15 | 2.9 | 2010000 | 502500 | 97150 | 0 | 0 |
| B | Winch fwd port | 2350 | 5 | 17 | 7.5 | 11750 | 39950 | 17625 | 2350 | 82250 |
| B | Winch fwd stbd | 2350 | 5 | -17 | 7.5 | 11750 | -39950 | 17625 | 2350 | 82250 |
| B | Winch aft port | 2350 | 76 | 17 | 7.5 | 178600 | 39950 | 17625 | 0 | 0 |
| B | Winch aft stbd | 2350 | 76 | -17 | 7.5 | 178600 | -39950 | 17625 | 0 | 0 |
| B | Dive control van | 10600 | 63 | -14 | 9.8 | 667800 | -148400 | 103880 | 0 | 0 |
| B | Compressor and generator | 5200 | 46 | -15.5 | 8 | 239200 | -80600 | 41600 | 0 | 0 |
| B | Allowance | 2500 | 36 | -12 | 8 | 90000 | -30000 | 20000 | 2500 | 10000 |
| B | Cribbing for Upper | 2880 | 40 | 0 | 6.5 | 115200 | 0 | 18720 | 0 | 0 |
| B | Cribbing for Middle | 2880 | 49 | 0 | 6.5 | 141120 | 0 | 18720 | 0 | 0 |
| B | Cribbing for Lower | 2880 | 58 | 0 | 6.5 | 167040 | 0 | 18720 | 0 | 0 |
| B | K-rail, 4 pieces in a stern row | 32000 | 76 | 0 | 7.3 | 2432000 | 0 | 233600 | 0 | 0 |
| C | PC60-40, fwd row 1 from stbd | 33500 | 20 | -15 | 2.9 | 670000 | -502500 | 97150 | 33500 | 670000 |
| C | PC60-40, fwd row 2 from stbd | 33500 | 20 | -5 | 2.9 | 670000 | -167500 | 97150 | 33500 | 670000 |
| C | PC60-40, fwd row 3 from stbd | 33500 | 20 | 5 | 2.9 | 670000 | 167500 | 97150 | 33500 | 670000 |
| C | PC60-40, fwd row 4 from stbd | 33500 | 20 | 15 | 2.9 | 670000 | 502500 | 97150 | 33500 | 670000 |
| C | PC60-40, aft row 1 from stbd | 33500 | 60 | -15 | 2.9 | 2010000 | -502500 | 97150 | 0 | 0 |
| C | PC60-40, aft row 2 from stbd | 33500 | 60 | -5 | 2.9 | 2010000 | -167500 | 97150 | 0 | 0 |
| C | PC60-40, aft row 3 from stbd | 33500 | 60 | 5 | 2.9 | 2010000 | 167500 | 97150 | 0 | 0 |
| C | PC60-40, aft row 4 from stbd | 33500 | 60 | 15 | 2.9 | 2010000 | 502500 | 97150 | 0 | 0 |
| C | Winch fwd port | 2350 | 5 | 17 | 7.5 | 11750 | 39950 | 17625 | 2350 | 82250 |
| C | Winch fwd stbd | 2350 | 5 | -17 | 7.5 | 11750 | -39950 | 17625 | 2350 | 82250 |
| C | Winch aft port | 2350 | 76 | 17 | 7.5 | 178600 | 39950 | 17625 | 0 | 0 |
| C | Winch aft stbd | 2350 | 76 | -17 | 7.5 | 178600 | -39950 | 17625 | 0 | 0 |
| C | Dive control van | 10600 | 63 | -14 | 9.8 | 667800 | -148400 | 103880 | 0 | 0 |
| C | Compressor and generator | 5200 | 46 | -15.5 | 8 | 239200 | -80600 | 41600 | 0 | 0 |
| C | Allowance | 2500 | 36 | -12 | 8 | 90000 | -30000 | 20000 | 2500 | 10000 |
| C | Cribbing for Upper | 2880 | 40 | 0 | 6.5 | 115200 | 0 | 18720 | 0 | 0 |
| C | Cribbing for Middle | 2880 | 49 | 0 | 6.5 | 141120 | 0 | 18720 | 0 | 0 |
| C | Cribbing for Lower | 2880 | 58 | 0 | 6.5 | 167040 | 0 | 18720 | 0 | 0 |
| C | K-rail, 8 pieces in a stern row | 64000 | 76 | 0 | 7.3 | 4864000 | 0 | 467200 | 0 | 0 |
| D | PC60-40, fwd row 1 from stbd | 33500 | 20 | -20 | 2.9 | 670000 | -670000 | 97150 | 33500 | 670000 |
| D | PC60-40, fwd row 2 from stbd | 33500 | 20 | -10 | 2.9 | 670000 | -335000 | 97150 | 33500 | 670000 |

… (80 more rows in the original file)

**Sheet: Plan cases**

| Recommended arrangement: every stage, landing to landing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns N to BK hold the working (weights, moments and six passes at the boom angle that gives the stated radius at the final list). Click the + above column BL to open them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Key | Stage | Swing angle phi, deg | Set by R (radius) or A (boom angle) | Radius, ft, or boom angle, deg | Load cell, lb | Block (1/0) | Upper aboard | Middle aboard | Lower aboard | Beam on deck | Hook load, lb | Weight less crane, lb | Mx | My |
| T1 | F | Tow out, boom low over stern | 180 | A | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 339240 | 15139610 | -107920 |
| B20 | F | Raising boom over stern, 20 deg | 180 | A | 20 | 0 | 1 | 0 | 0 | 0 | 1 | 1150 | 339240 | 15139610 | -107920 |
| B40 | F | Raising boom over stern, 40 deg | 180 | A | 40 | 0 | 1 | 0 | 0 | 0 | 1 | 1150 | 339240 | 15139610 | -107920 |
| B0 | F | Picking up lifting beam over stern | 180 | R | 25.5783 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S000 | F | First swing to bow, beam on hook | 0 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S015 | F | First swing to bow, beam on hook | 15 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S030 | F | First swing to bow, beam on hook | 30 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S045 | F | First swing to bow, beam on hook | 45 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S060 | F | First swing to bow, beam on hook | 60 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S075 | F | First swing to bow, beam on hook | 75 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S090 | F | First swing to bow, beam on hook | 90 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S105 | F | First swing to bow, beam on hook | 105 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S120 | F | First swing to bow, beam on hook | 120 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S135 | F | First swing to bow, beam on hook | 135 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S150 | F | First swing to bow, beam on hook | 150 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S165 | F | First swing to bow, beam on hook | 165 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| S180 | F | First swing to bow, beam on hook | 180 | R | 55 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| U0 | F | Upper: beam over slot | 0 | R | 38 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 336340 | 15001860 | -113720 |
| UP | F | Upper: pick at stop weight | 0 | R | 38 | 28000 | 1 | 0 | 0 | 0 | 0 | 29150 | 336340 | 15001860 | -113720 |
| U000 | F | Upper: swinging loaded | 0 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U015 | F | Upper: swinging loaded | 15 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U030 | F | Upper: swinging loaded | 30 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U045 | F | Upper: swinging loaded | 45 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U060 | F | Upper: swinging loaded | 60 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U075 | F | Upper: swinging loaded | 75 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U090 | F | Upper: swinging loaded | 90 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U105 | F | Upper: swinging loaded | 105 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U120 | F | Upper: swinging loaded | 120 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U135 | F | Upper: swinging loaded | 135 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U150 | F | Upper: swinging loaded | 150 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U165 | F | Upper: swinging loaded | 165 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| U180 | F | Upper: swinging loaded | 180 | R | 32 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| UT | F | Upper: touching down, far edge | 177.368 | R | 47.296 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| UD | F | Upper: over landing spot | 177.368 | R | 43.546 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 336340 | 15001860 | -113720 |
| UE | F | Upper: landed, hook light | 177.368 | R | 43.546 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur000 | F | Upper: swinging back empty | 0 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur015 | F | Upper: swinging back empty | 15 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur030 | F | Upper: swinging back empty | 30 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur045 | F | Upper: swinging back empty | 45 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur060 | F | Upper: swinging back empty | 60 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur075 | F | Upper: swinging back empty | 75 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur090 | F | Upper: swinging back empty | 90 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur105 | F | Upper: swinging back empty | 105 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur120 | F | Upper: swinging back empty | 120 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur135 | F | Upper: swinging back empty | 135 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur150 | F | Upper: swinging back empty | 150 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur165 | F | Upper: swinging back empty | 165 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| Ur180 | F | Upper: swinging back empty | 180 | R | 55 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| M0 | F | Middle: beam over slot | 0 | R | 38 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 358790 | 16472335 | -68820 |
| MP | F | Middle: pick at stop weight | 0 | R | 38 | 33000 | 1 | 1 | 0 | 0 | 0 | 34150 | 358790 | 16472335 | -68820 |
| M000 | F | Middle: swinging loaded | 0 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M015 | F | Middle: swinging loaded | 15 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M030 | F | Middle: swinging loaded | 30 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M045 | F | Middle: swinging loaded | 45 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M060 | F | Middle: swinging loaded | 60 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M075 | F | Middle: swinging loaded | 75 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |
| M090 | F | Middle: swinging loaded | 90 | R | 32 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 358790 | 16472335 | -68820 |

… (42 more rows and more columns in the original file)

**Sheet: Option cases**

| The other arrangements, same checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrangements A to D and G keep your Rev A crane spot, landing order and 31 ft swing. Same columns as Plan cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Key | Stage | Swing angle phi, deg | Set by R (radius) or A (boom angle) | Radius, ft, or boom angle, deg | Load cell, lb | Block (1/0) | Upper aboard | Middle aboard | Lower aboard | Beam on deck | Hook load, lb | Weight less crane, lb | Mx | My |
| T1 | A | Tow out, boom low over stern | 180 | A | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 307240 | 12689260 | -259000 |
| U0 | A | Upper: beam over slot | 0 | R | 31 | 2900 | 1 | 0 | 0 | 0 | 0 | 4050 | 304340 | 12521060 | -259000 |
| UP | A | Upper: pick at stop weight | 0 | R | 31 | 28000 | 1 | 0 | 0 | 0 | 0 | 29150 | 304340 | 12521060 | -259000 |
| U000 | A | Upper: swinging loaded | 0 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U030 | A | Upper: swinging loaded | 30 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U060 | A | Upper: swinging loaded | 60 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U090 | A | Upper: swinging loaded | 90 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U120 | A | Upper: swinging loaded | 120 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U150 | A | Upper: swinging loaded | 150 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| U180 | A | Upper: swinging loaded | 180 | R | 31 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| UT | A | Upper: touching down, far edge | 180 | R | 28.75 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| UD | A | Upper: over landing spot | 180 | R | 25 | 26500 | 1 | 0 | 0 | 0 | 0 | 27650 | 304340 | 12521060 | -259000 |
| UE | A | Upper: landed, hook light | 180 | R | 25 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur000 | A | Upper: swinging back empty | 0 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur030 | A | Upper: swinging back empty | 30 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur060 | A | Upper: swinging back empty | 60 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur090 | A | Upper: swinging back empty | 90 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur120 | A | Upper: swinging back empty | 120 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur150 | A | Upper: swinging back empty | 150 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| Ur180 | A | Upper: swinging back empty | 180 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| M0 | A | Middle: beam over slot | 0 | R | 31 | 2900 | 1 | 1 | 0 | 0 | 0 | 4050 | 326790 | 13419060 | -259000 |
| MP | A | Middle: pick at stop weight | 0 | R | 31 | 33000 | 1 | 1 | 0 | 0 | 0 | 34150 | 326790 | 13419060 | -259000 |
| M000 | A | Middle: swinging loaded | 0 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M030 | A | Middle: swinging loaded | 30 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M060 | A | Middle: swinging loaded | 60 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M090 | A | Middle: swinging loaded | 90 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M120 | A | Middle: swinging loaded | 120 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M150 | A | Middle: swinging loaded | 150 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| M180 | A | Middle: swinging loaded | 180 | R | 31 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| MT | A | Middle: touching down, far edge | 180 | R | 37.75 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| MD | A | Middle: over landing spot | 180 | R | 34 | 31500 | 1 | 1 | 0 | 0 | 0 | 32650 | 326790 | 13419060 | -259000 |
| ME | A | Middle: landed, hook light | 180 | R | 34 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr000 | A | Middle: swinging back empty | 0 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr030 | A | Middle: swinging back empty | 30 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr060 | A | Middle: swinging back empty | 60 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr090 | A | Middle: swinging back empty | 90 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr120 | A | Middle: swinging back empty | 120 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr150 | A | Middle: swinging back empty | 150 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| Mr180 | A | Middle: swinging back empty | 180 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| L0 | A | Lower: beam over slot | 0 | R | 31 | 2900 | 1 | 1 | 1 | 0 | 0 | 4050 | 354340 | 14769010 | -259000 |
| LP | A | Lower: pick at stop weight | 0 | R | 31 | 37500 | 1 | 1 | 1 | 0 | 0 | 38650 | 354340 | 14769010 | -259000 |
| L000 | A | Lower: swinging loaded | 0 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L030 | A | Lower: swinging loaded | 30 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L060 | A | Lower: swinging loaded | 60 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L090 | A | Lower: swinging loaded | 90 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L120 | A | Lower: swinging loaded | 120 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L150 | A | Lower: swinging loaded | 150 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| L180 | A | Lower: swinging loaded | 180 | R | 31 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| LT | A | Lower: touching down, far edge | 180 | R | 46.75 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| LD | A | Lower: over landing spot | 180 | R | 43 | 37000 | 1 | 1 | 1 | 0 | 0 | 38150 | 354340 | 14769010 | -259000 |
| LE | A | Lower: landed, hook light | 180 | R | 43 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr000 | A | Lower: swinging back empty | 0 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr030 | A | Lower: swinging back empty | 30 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr060 | A | Lower: swinging back empty | 60 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr090 | A | Lower: swinging back empty | 90 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr120 | A | Lower: swinging back empty | 120 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |
| Lr150 | A | Lower: swinging back empty | 150 | R | 31 | 2900 | 1 | 1 | 1 | 1 | 0 | 4050 | 387440 | 16688810 | -259000 |

… (301 more rows and more columns in the original file)

**Sheet: Chart**

| HC-110 barge ratings, lb |   |   |   |   |
|---|---|---|---|---|
| HC110-BR-04 Section 3. 100 ft boom, 66,000 lb counterweight, crawlers extended, 360 degrees. Use next longer radius and next higher list column. |   |   |   |   |
| Radius, ft | List to 1.0 | List to 1.5 | List to 2.0 | List to 2.5 |
| 22 | 110000 | 105000 | 100000 | 94000 |
| 24 | 108900 | 104000 | 99000 | 93100 |
| 26 | 96600 | 92200 | 87800 | 82500 |
| 28 | 86700 | 82800 | 78800 | 74100 |
| 30 | 78700 | 75100 | 71500 | 67200 |
| 32 | 72000 | 68700 | 65500 | 61500 |
| 34 | 66400 | 63400 | 60400 | 56700 |
| 36 | 61600 | 58800 | 56000 | 52600 |
| 38 | 57400 | 54800 | 52200 | 49100 |
| 40 | 53800 | 51300 | 48900 | 46000 |
| 42 | 50600 | 48300 | 46000 | 43200 |
| 44 | 47700 | 45600 | 43400 | 40800 |
| 46 | 45200 | 43100 | 41100 | 38600 |
| 48 | 42900 | 41000 | 39000 | 36700 |
| 50 | 40900 | 39000 | 37100 | 34900 |
| 52 | 39000 | 37200 | 35400 | 33300 |
| 54 | 37300 | 35600 | 33900 | 31800 |
| 56 | 35700 | 34100 | 32500 | 30500 |
| 58 | 34300 | 32700 | 31100 | 29300 |
| 60 | 32900 | 31400 | 29900 | 28100 |

**Sheet: Deck, wind, lake**

| Smaller checks |   |   |   |   |
|---|---|---|---|---|
| DECK LOADS |   |   |   |   |
| Timber contact under the Lower section, psf | 562.188 | 600 | OK | Four 12x12 timbers 16 ft long. Two timbers would be 1,079 psf and would not pass. |
| K-rail on its 20 ft x 2 ft base, psf | 200 | 600 | OK | 2 ft base assumed |
| Most weight on the mats, kips (seam check not needed under 300) | 265.15 | 300 | OK | TM-PC60 Section 3.1 |
| WIND AT THE WORKING LIMIT |   |   |   |   |
| Wind, mph | 20 |   |   | Spec 3.03 and HC110-BR-04 Note 9 |
| Pressure, psf | 1.024 |   |   |   |
| Shape factor | 1.3 |   |   | ASSUMED |
| Boom, 180 sq ft at 61 ft above baseline, kip-ft about the waterline | 13.8977 |   |   | HC110-BR-04 Section 2 areas |
| Upperworks and crawlers, 210 sq ft at 12 ft | 2.516 |   |   |   |
| Hanging section, 16 x 7.5 ft, pulling at the boom tip | 17.0926 |   |   |   |
| Van and hull side, 570 sq ft at 7 ft | 3.0351 |   |   |   |
| Extra list, deg | 0.1297 |   |   | Small. Covered by the gap to 2.5 degrees. |
| MOORING LOAD, BEAM-ON, BOOM DOWN |   |   |   |   |
| Wind, mph | 35 | 50 | 70 |   |
| Raft, lb | 1320 | 2690 | 5280 | TM-PC60 Table 5, machine not included |
| Crane and van, 550 sq ft, lb | 2242.24 | 4576 | 8968.96 | 210 + 180 + 160 sq ft |
| Total, lb | 3562.24 | 7266 | 14249 | Against 20,000 lb per D-ring (TM-PC60 Table 3) |
| LAKE LEVEL |   |   |   |   |
| Level on October 28, ft | 2511.8 |   |   | Dive Report 26-118 |
| Falling, ft per day | 0.1 |   |   | Dive Report 26-118 |
| Level on December 1 | 2508.4 |   |   |   |
| Level on December 4 | 2508.1 |   |   |   |
| Platform soffit | 2509 |   |   | D-1142-21 |
| Lowest bow deck edge while picking, ft above water | 1.5504 |   |   |   |
| Bow deck edge above platform soffit, December 1, ft | 0.9504 |   |   | All the height the fenders have to bear on |
| Bow deck edge above platform soffit, December 4, ft | 0.6504 |   |   |   |
| HOLDING THE CRANE ON THE RAFT |   |   |   |   |
| Slide force at 2.5 deg list, lb | 9879.79 |   |   |   |
| Tow bumps and wind allowance, 5% of weight, lb | 11325 |   |   | ASSUMED |
| Tie-down needed each way, lb | 22000 |   |   | No credit for friction |
| JOINT LOAD UNDER TOW IF THE BOOM LIES ON A STERN STAND |   |   |   |   |
| Boom weight moved to the aft side of the joint, kip-ft | 414.584 |   |   | The manual counts the boom on the crane side. A stand under the boom carries it aft of the joint instead. |
| Tow out, kip-ft hogging | 607.539 | 720 | OK |   |
| Tow home, kip-ft hogging | 430 | 720 | OK |   |
| Tow out with all eight K-rail on the stern | 871.539 | 720 | FAILS | Each extra piece adds about 66 kip-ft under tow. Reason to stop at four. |

**Sheet: Cost**

| What each fix costs from our yard |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rates from PC60 Fleet Status and Rates, November 10, 2026. 28-day minimum. |   |   |   |   |   |   |
| Fix | Modules | Rate each | Trucks, round trip | Crew visits | Total, USD | Can it be here by December 1? |
| Two PC60-40 | 2 | 1650 | 1 | 1 | 9500 | No. First two free are 40-127 and 40-130, December 9. Logs are due out December 4. |
| Four PC60-20 | 4 | 1080 | 1 | 1 | 10520 | Yes, four are in the yard (204, 211, 212, 216). It does not fix the list. |
| Move the crane and set four K-rail | 0 | 0 | 0 | 0 | 0 | Yes. You own the K-rail. |
| Backup only: two PC60-20 in place of 40-117 | 2 | 1080 | 1 | 1 | 8360 | Yes, if ordered by November 23. |
| Truck, round trip | 2400 |   |   |   |   |   |
| Assembly crew visit | 3800 |   |   |   |   |   |
| Air test rig with technician, one day | 820 |   |   |   |   |   |

… (2 more sheets in the original file: Solver checks, Solver code)

## WRC\_Raft\_Stability\_Package.pdf

[Open the file](output/WRC_Raft_Stability_Package.pdf) · PDF, 312 KB

```
--- page 1 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 1
White Rock Creek Stoplog Removal
Raft stability and strength package
District Contract 2026-14, Spec 35 05 20. Eight PC60-40 modules with an HC-110 crawler crane. Poso Creek Modular Marine, Engineering,
for Greenhorn Diving and Marine. November 19, 2026.
The answer
The layout on WRC-LP-01 Rev A does not work. Move the crane 7 ft aft and set four pieces of
K-rail across the stern, and it does. No more barges are needed and December 1 still holds,
as long as the water in module 40-117 is pumped out and the leak is fixed and tested first.
What is wrong with Rev A
The crane stands too close to the bow. It pushes the bow down 3.2° before the raft leaves the landing, and the crane maker
allows no lifting or swinging past 2.5°. Picking the Lower section takes it to 3.6°. The worst is 3.9°, with the hook empty and
the boom out to port, because the counterweight then tips the raft the other way. At that point one corner of the bottom is out
of the water and the crane mats press harder on our deck than we allow.
What was compared
Arrangement
Most list
(limit 2.5°)
Joint load
(share of
rating)
Does it work?
Rev A as drawn
3.9°
95%
No. Too much list from the start.
Rev A with four K-rail on the stern
3.4°
132%
No. Still too much list, and it overloads the pinned joint at
mid-length.
Rev A with all eight K-rail on the stern
3.0°
170%
No. Same two problems. The joint is worse.
Rev A with two more 40-footers, 50 ft
wide
2.9°
77%
No. Still over on list. None are free until December 9, and the
stoplogs are due out December 4.
Crane at 22 ft, no K-rail
2.8°
67%
No. Close, but over on list.
Crane at 22 ft, four K-rail on the stern
2.1°
48%
Yes. Passes every check at every stage.
What has to change
1. Crane. Center pin 22 ft from the bow, not 15. Mats run from 10 ft to 34 ft and stay ahead of the joint at 40 ft.
2. K-rail. Four 8,000 lb pieces side by side across the stern. Four, not eight.
3. Landing order on deck. Upper farthest aft, then Middle, then Lower closest to the crane. This is the reverse of Rev A.
4. Swing radius. Loaded, boom up to 32 ft and swing over port. Empty, boom down to 55 ft and come back over port.
Holding the pick radius all the way around overloads the deck under the mats.
5. Silt. Wash out both girder pockets and clear the drains on each section before it is lifted. Unwashed, the Lower weighs
about 8,100 lb more and is over the District limit.
6. Breaking loose. Use hydraulic jacks on the tower pads. The crane does not break a section loose.
7. Module 40-117. The November 9 freeboards show about 16,700 lb of water in its aft tank. Pump, repair and air test it
before the crane walks on.

--- page 2 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 2
Before the raft leaves the landing
Lines 1 to 5 go in order. Dates work back from Monday, November 30, when the crane arrives.
Do this
It passes when
Who, by when
1
Sound all 16 tanks through the 2 in. plugs. Pump
the aft tank of 40-117.
Every tank is dry. Expect about 17 in. in 40-117 aft, give
or take 4.
Greenhorn, Nov 20
2
Find the leak in 40-117, repair it, and air test that
tank at 2 psi.
It holds 2 psi. This module came to the job with a patched
weep at the knuckle weld and no test after the patch.
Poso Creek, Nov 25
3
Read freeboards again with only the November 9
gear aboard.
All six readings match column A below within 1 in.
Greenhorn, Nov 25
4
With the raft grounded, set the mats, walk the
crane on, and set the K-rail and cribbing. Chain
the crawlers down.
Layout matches the deck plan on page 3. Tie-downs good
for 22,000 lb fore, aft and each side. K-rail chocked and
chained.
Greenhorn, Nov 30
5
Boom down over the stern. Float off.
At least 4.5 ft of water at the bow. All six freeboards match
column B within 1.5 in. If not, find out why before towing.
Greenhorn, Nov 30
6
Fit a list and trim indicator in the cab. Read the
load cell from the seat.
Both read from the seat. Indicator reads zero on a level
machine.
Greenhorn, Nov 30
7
Put jacks, lifting links and pump on site.
Jacks fit the tower pads. No pad carries more than 30
tons.
Greenhorn, Nov 30
Freeboards to expect, deck edge to water
Station
Read Nov 9
A. Gear only, tanks dry
B. Ready to tow out
C. Heading home loaded
Bow, port
4'-8 3/4"
4'-9 3/4"
2'-1 1/2"
2'-0 1/2"
Bow, starboard
4'-9"
4'-5 1/2"
1'-11 1/4"
2'-1 3/4"
Midships, port
4'-5 1/4"
4'-8 1/2"
3'-3"
2'-8 1/2"
Midships, starboard
4'-5 1/2"
4'-4 1/4"
3'-1"
2'-9 1/2"
Stern, port
4'-1 3/4"
4'-7 1/4"
4'-4 3/4"
3'-4 1/4"
Stern, starboard
4'-2"
4'-3"
4'-2 1/2"
3'-5 1/2"
One inch of freeboard all around is 16,600 lb.
If 40-117 will not hold air
The backup is to swap it for two PC60-20 modules, end to end in the same spot. Four are in the Bakersfield yard now. That
puts one extra joint in the port row at 60 ft. The raft carries up to 732 kip-ft sagging there, or 183 per module width against a
rating of 250. It has to be ordered by Monday, November 23, so the crew can do it before the crane arrives. Do not put the
crane on the raft with the module untested.
Sign-off
Spec 1.04 asks for a preparer qualified in both land crane capacity and floating stability. The preparer and checker sign here.
Prepared by
Qualified in crane capacity and flotation
Date
Checked by
Date

--- page 3 of 14 ---
INTAKE
TOWER
TRASHRACK
PLATFORM
40-104
40-117
40-111
40-122
40-115
40-120
40-106
40-109
W
W
W
W
DIVE CONTROL VAN
occupied
COMP / GEN
4 K-RAIL, 8,000 lb EACH
UPPER
MIDDLE
LOWER
DECK PLAN: ARRANGEMENT TO USE
Scale 1 in. = 10 ft on 11 x 17. Feet from the bow and from the raft centerline. Replaces the layout on WRC-LP-01 Rev A.
LOADED: 32 ft, swing LEFT over port
EMPTY: 55 ft, swing RIGHT back over port
BOW
PORT
STERN
Tail swing 15.5 ft
HC-110
mats 24 x 20 ft
AFT TANK OF 40-117:
pump, fix, air test first
boom at pick, 38 ft
16'-0" slot to bow
10'-0"
24'-0" mats
6'-0"
7'-6"
9'-0"
9'-0"
6'-0"
8'-0"
22'-0" to crane center
40'-0" to transverse joint. Mats stay ahead of it.
40'-0"
40'-0"
0
10
20
30
40 ft
Changes from Rev A
1. Crane center is 22 ft from the bow. It was 15 ft. Mats run
from 10 ft to 34 ft.
2. Four pieces of 20 ft K-rail lie side by side across the stern,
71.5 to 79.5 ft from the bow, from 6 ft starboard to 14 ft port.
Chock and chain them. Do not add more without a new
check.
3. Landing order is reversed. The Upper goes farthest aft
and the Lower lands nearest the crane.
4. Landing spots sit 2 ft to port of centerline. That leaves 4 ft
between the sections and the van.
5. Loaded swing is at 32 ft. Empty swing is at 55 ft.
Notes
6. Van, generator, winches and modules stay where they
are.
7. Cribbing under each section is four 12x12 timbers, 16 ft
long, running port to starboard.
8. Skin plate faces the crane on the hook and goes down on
the cribbing. The far edge touches first.
9. Chain the crawlers to the raft fore, aft and both sides,
good for 22,000 lb each way.
10. Nothing swings over the starboard side. The van is
occupied.
11. Boom rests low over the stern under tow. The lifting
beam rides at the Lower landing spot going out, and on top
of the Lower section coming home.
12. Hold the raft 3 ft off the platform face with tall fenders
and four mooring lines.
13. W = mooring winch. Dotted circle is the tail swing.
POSO CREEK MODULAR MARINE
White Rock Creek stoplog removal, Contract 2026-14
RAFT DECK ARRANGEMENT AND SWING
DATE
11-19-26
SHEET
1 of 1
PREPARED BY
CHECKED BY
Raft stability and strength package, page 3

--- page 4 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 4
Lift plan
Upper, then Middle, then Lower, in one trip. The cab card carries the same numbers. Load cell readings are everything
below the hook block. The block adds 1,150 lb and is included in every check.
Upper
Middle
Lower
Section, clean and dry, lb
22,450
27,550
33,100
Load cell: hanging clean and drained, lb
25,350
30,450
36,000
Load cell: most before swinging, lb
26,500
31,500
37,000
Load cell: STOP while pulling, lb
28,000
33,000
37,500
Pick at the slot: radius
38 ft, not past 40
38 ft, not past 40
38 ft, not past 40
List at the pick
1.9°
1.7°
1.6°
Hook load at STOP / rated load at 38 ft and
that list
29,150 / 52,200 = 56%
34,150 / 52,200 = 65%
38,650 / 52,200 = 74%
Hook load at STOP / rated load at 40 ft and
2.5°
29,150 / 46,000 = 63%
34,150 / 46,000 = 74%
38,650 / 46,000 = 84%
Loaded swing over port: radius
32 ft, not past 35
32 ft, not past 35
32 ft, not past 35
Set-down spot, center from bow
65.5 ft
56.5 ft
47.5 ft
Set-down radius to center / far edge
43.5 / 47.3 ft
34.6 / 38.3 ft
25.6 / 29.3 ft
Share of rated load at far edge
67%
64%
51%
Empty swing back over port: radius
55 ft, 50 to 60
55 ft, 50 to 60
Not needed
The District limit is 85% of rated load. STOP readings keep the Lower at 84% even with the radius 2 ft long and the list at the crane's 2.5° limit.
Each section, in order
1. Pull the tower deck grating. The District balances the water with the bypass. Divers wash both girder pockets and rod the
drains, about 40 minutes. The Middle and Lower can only be reached after the section above is out. Divers leave the
water.
2. First time only: boom up over the stern, hook on the lifting beam, boom down to 55 ft, swing to the tower over port. A bare
block is never swung. It is too light to balance the counterweight and the mats would go over 1,000 psf.
3. Over the slot, boom up to 38 ft. Latch the beam. Jack the section loose off the tower pads. Keep jacking until it moves
freely.
4. Take the load slowly. The bow drops about 8 in. for the Upper and 11 in. for the Lower, and the boom tip leans out about
1.4 to 2.0 ft. Boom up as it comes on, to keep the line plumb and the radius at 38 ft.
5. Raise until it is clear of the water and let it drain. In 2009 that took 10 minutes. If the cell will not settle below the "before
swinging" number, there is still silt or water in it. Put it back and wash it again.
6. Raise clear of the tower deck at El. 2531.0. Boom up to 32 ft. Swing over port, slowly. Nobody is under the path.
7. Line up over the stern, then boom to the set-down radius. The skin plate faces the crane. Set the far edge on the cribbing
first and lay the section down toward the crane, skin plate down.
8. Unlatch. Boom down to 55 ft before swinging back. After the Lower there is no swing back. Stow the beam, lower the
boom to the rest, and tow home.
Small picks such as jacks and grating: keep the lifting beam on, keep the cell under 10,000 lb, and swing at 50 to 60 ft. That
range was checked and is easier on the raft than the empty hook. Radii beyond 60 ft are used only to raise and stow the
boom.

--- page 5 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 5
Weights and where they came from
Item
Weight, lb
Center from bow,
ft
From
centerline, ft
Above
baseline, ft
Source
Eight PC60-40 modules
268,000
40.0
0
2.9
TM-PC60 Rev 6, Table 1
Four mooring winches
9,400
5 and 76
17 P and S
7.5
Float log, vendor sheet
Dive control van, stocked
10,600
63.0
14.0 S
9.8
Float log, truck scale
Compressor and generator
5,200
46.0
15.5 S
8.0
Float log, truck scale
HC-110, no hook block
204,900
22.0
0
varies
HC110-BR-04, Section 1
Six crane mats
21,600
22.0
0
6.5
HC110-BR-04, Note 10
Four K-rail
32,000
75.5
4.0 P
7.3
Nov 5 notes. Height assumed.
Cribbing, 2,880 lb per
section
8,640
47.5 to 65.5
2.0 P
6.5
Assumed: 12 timbers, 12x12x16
ft
Boom rest, jacks, rigging,
crew
2,500
36.0
12.0 S
8.0
Assumed, put where it hurts
most
Lifting beam and slings
2,900
on hook or 47.5
2009 pull log
Hook block
1,150
on hook
HC110-BR-04, Section 1
Upper / Middle / Lower
22,450 / 27,550 /
33,100
65.5 / 56.5 / 47.5
2.0 P
8.33
2009 load cell plus 2011 steel
P is port, S is starboard. A load on the hook acts at the boom tip, about 107 ft above baseline, not where the load hangs. That is how it is
treated throughout.
The water in 40-117
On November 9 the raft floated level side to side. It should not have. The van and generator put 15,800 lb on the starboard
side, and that should hold the starboard deck edge about 4 in. lower than port. The readings also give a displacement of
309,920 lb against 293,200 lb of modules and gear.
The difference is 16,720 lb, centered 69.4 ft from the bow and 14.5 ft to port. The aft tank of 40-117 is centered at 70 ft and
15 ft to port. Spread over that tank floor it is 17 in. of water. Our fleet record shows this module came back from its last job in
August with a weep at the knuckle weld in the aft compartment, got an epoxy patch, and was released October 21 without
the air test that our manual requires after any repair below deck. Its last test, September 17, 2024, is also past the 24-month
interval. The other seven modules are in date through December 4.
A quarter inch on every reading is about 4,000 lb, so the amount could be anywhere from 12,000 to 21,000 lb. The location is
not in doubt. The analysis here takes the tank as pumped, dry and tight.
Stoplog weights
Pounds
Upper
Middle
Lower
1968 drawing, bare steel
19,800
24,600
29,900
2009 load cell, hung 10 minutes, less 2,900 lb of beam and slings
20,700
25,600
31,000
Doubler plates, shoes and seals added in 2011
1,750
1,950
2,100
Weight used, clean and dry
22,450
27,550
33,100
Silt in both pockets at 110 lb/cu ft (assumed), plus water held above it by
plugged drains
5,700
6,300
8,100
Hook load if lifted unwashed, with beam, slings and block
32,200
37,900
45,300
Share of the 46,000 lb rating at 40 ft and 2.5°. Limit is 85%.
70%
82%
98%
2009 breakaway pull, plus 2011 steel and block
34,300
42,000
50,050
Share of the same rating
75%
91%
109%
The drawing weights are about 4% light against the 2009 load cell, before the 2011 steel. The pockets are 15 ft by 2.5 ft with a 12 in. lip. Silt
with plugged drains did not show in 2009 because the drains were running. The Upper and Middle would pass the crane limit unwashed, but
every stability figure here is for clean sections, so all three get washed. The sample jar can be weighed to check the 110.

--- page 6 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 6
Results, landing to landing
The raft was checked at 99 points: tow out, raising the boom, the first empty swing, each pick, every 15° of each loaded and
empty swing, each set-down, and the tow home. Hook loads in the picks are at the STOP readings and in the swings at the
most allowed before swinging, not the lighter expected weights. Every point passes.
Check
Limit
Worst
Where it happens
Limit comes from
List, any direction
2.5°
2.10°
First swing to the bow, beam on hook, just past
port beam
HC110-BR-04 Note 3
Hook load, share of rating
85%
74%
Picking the Lower at STOP, 38 ft. It is 84% at the
40 ft, 2.5° corner.
Spec 3.01
Joint at 40 ft, hogging
720 kip-ft
347
Boom high over the stern, picking up the beam
TM-PC60 Table 2, 4 widths
Joint at 40 ft, sagging
1,000 kip-ft
374
Upper touching down at its far edge
TM-PC60 Table 2
Joint shear
140 kips
52
Same
TM-PC60 Table 2
Peak pressure under mats
1,000 psf
944
Lower just landed, hook light at 25.5 ft
TM-PC60 Table 3
Deck edge stays out of the
water
0 ft
1.55 ft
Port bow corner, Lower over port
29 CFR 1926.1437(m)
Bottom stays in the water
0 ft
1.27 ft
Port stern corner, first swing to the bow
29 CFR 1926.1437(m)
Stage
Trim by bow /
heel
List,
deg
Deck
edge, ft
Least
draft, ft
GM
across,
ft
Joint, kip-ft (+ hog)
Mats,
psf
Crane
share
Tow out
1.6° / 0.3° S
1.65
1.94
1.60
41
193
721
Raise boom, pick up
beam
1.9° / 0.3° S
1.90
1.75
1.42
40
151 to 347
922
5%
First empty swing to bow
1.5° / 1.4° S
2.10
1.59
1.27
40
-266 to 211
918
13%
Upper: pick
1.9° / 0.3° S
1.88
1.63
1.56
34
-348 to -15
824
56%
Upper: swing
1.7° / 0.3° S
1.77
1.70
1.62
34
-348 to -88
824
42%
Upper: set down
1.5° / 0.2° S
1.49
1.94
1.84
34
-374 to 337
839
67%
Empty swing back
1.2° / 1.3° S
1.80
1.74
1.64
38
-191 to 285
914
12%
Middle: pick
1.7° / 0.2° S
1.70
1.65
1.85
31
-273 to 135
825
65%
Middle: swing
1.5° / 0.2° S
1.53
1.78
1.96
31
-273 to 13
825
50%
Middle: set down
1.3° / 0.1° S
1.27
1.98
2.16
31
-259 to 340
889
64%
Empty swing back
1.0° / 1.2° S
1.55
1.82
2.00
36
-229 to 246
909
12%
Lower: pick
1.6° / 0.0° S
1.58
1.62
2.14
29
-310 to 164
909
74%
Lower: swing
1.3° / 0.9° P
1.54
1.55
2.07
29
-310 to 39
875
58%
Lower: set down
1.2° / 0.0° S
1.18
1.91
2.42
29
-225 to 180
944
51%
Lower boom
0.9° / 0.1° P
0.91
2.07
2.58
35
-25
675
Tow home, loaded
0.9° / 0.1° P
0.94
2.05
2.55
35
15
711
Worst value in each stage. Trim and heel are at the point of most list. S is down to starboard, P down to port. Every case is listed at the back.

--- page 7 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 7
Figure 1. List as the boom swings. The empty hook is the hard case, because the counterweight is then the heavy side. Booming down to 55 ft
helps balance it.
The joint, the K-rail and the mats
The K-rail cure has a cost. Weight on the stern levels the raft, but with the crane at the other end it bends the raft over its
middle, and the pins at 40 ft carry that. With the crane at 15 ft the joint is already at 95% of its hogging rating under tow. The
first piece of K-rail puts it over, and even eight pieces do not bring the list under 2.5°. No number of K-rail fixes Rev A.
Moving the crane is what makes it work. At 22 ft the crane's weight is closer to the joint and to the middle of the raft. With
no K-rail at all the hogging nearly disappears and the list drops by more than a quarter. That leaves room for the K-rail to do
its job.
Figure 2. Worst list and worst hogging against the number of K-rail pieces. The ring marks the arrangement to use.
Why four. Two pieces give 2.43°, which passes with almost nothing left for tolerance. Four give 2.10°. The count stops there
because of the tow. The manual takes the boom's weight on the crane side of the joint. If the boom is laid on a stand over the
stern, its weight moves to the other side and the joint goes to 608 kip-ft with four pieces, which is inside 720. With eight it
goes to about 872, which is not.
Why 22 ft. The slot is 16 ft off the bow, so every foot aft adds a foot of radius. At 22 ft the pick is at 38 ft and Raul has 2 ft to
spare before the 40 ft row, where the Lower at STOP is 84% of rating at 2.5°. At 24 ft there would be none.
Why the Lower lands closest. Set down farthest aft, its touch-down radius is 47 ft. That puts 1,118 psf under the mats and
takes the hook load to 89% of rating. Both fail.
Why not hold one radius around. With the Lower held at 38 ft the mats reach 1,093 psf as the boom passes the corner of
the pad. With the empty hook held at 38 ft they reach 1,061 psf the other way. At 32 ft loaded and 55 ft empty the peak is
944.

--- page 8 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 8
Other strength checks
Check
Result
Limit
Note
Cribbing contact under the Lower
562 psf
600 psf
Needs four timbers. Two would give 1,079.
K-rail on deck
200 psf
600 psf
On a 2 ft base
Total on the mats
265 kips
300 kips
No seam check needed. Mats cover two full module
widths.
Mats to raft edge
10 ft
2 ft
TM-PC60 Section 3.2
Mats to the joint
6 ft
No crossing
TM-PC60 Section 3.2
Tail swing to the Lower section
6.25 ft clear
Lower spans 43.75 to 51.25 ft
If things are a little off
Each line changes one thing in the arrangement to use. The limits are 2.5° and 1,000 psf.
Change
Worst list
Mats, psf
Lowest deck
edge, ft
Least draft,
ft
Crane share
As planned
2.10°
944
1.55
1.27
74%
Modules 1.5% heavy forward, 1.5% light aft
2.13°
945
1.52
1.24
74%
Modules 1.5% heavy to starboard, light to port
2.16°
947
1.56
1.24
74%
K-rail 10% light
2.16°
946
1.53
1.20
74%
Crane 2% heavy
2.15°
964
1.51
1.25
74%
Forward modules heavy, K-rail light and crane heavy
together
2.25°
966
1.46
1.15
74%
Pick radius 40 ft instead of 38
2.10°
956
1.55
1.27
79%
Loaded swing at 35 ft instead of 32
2.10°
984
1.43
1.27
74%
Empty swing at 50 ft instead of 55
2.18°
960
1.55
1.23
74%
Wind at the 20 mph working limit adds about 0.1° at most. On top of the worst line above that is still under 2.5°.
If the load is lost
If a section dropped off mid-swing, the raft would roll back toward the counterweight and settle at up to 2.7°. Counting a full
rebound with no damping, the lowest deck corner stays 0.8 ft out of the water and the bottom stays wet. The raft does not go
over. The crane would be past its 2.5° limit, so everything stops.
If a tank floods
This is the weak spot, and it is why the tank soundings matter. With the crane aboard, one forward corner tank flooded to
lake level would tip the raft to about 5° and put that corner of the deck about a foot under. The aft tank of 40-117 is less
harmful. Flooded with the Lower over port it gives 3.3° and the deck stays dry, but the crane is past its limit. Sound every
tank at the start of each shift and before the Lower is picked. Any water in any tank stops the lift until it is pumped and
explained.
Mooring, wind and lake level
Beam wind, mph
35
50
70
Raft, TM-PC60 Table 5, lb
1,320
2,690
5,280
Crane and van added, lb
2,242
4,576
8,969
Total, against 20,000 lb per D-ring, lb
3,562
7,266
14,249
The manual's wind table leaves out the machine, so it is added here. The four lines have to hold the bow to its 3 ft standoff
within 1 ft, because the pick radius depends on it.
Watch the platform. The lake was at 2511.8 ft on October 28 and falling 0.1 ft a day. That makes it about 2508.4 on
December 1, which is below the platform soffit at 2509.0. When the bow dips on a pick, its deck edge is only about 1.0 ft
above the soffit on December 1 and 0.7 ft on December 4. Fenders have to be tall enough to bear on the platform face and
keep the bow from working under it. Read the gauge on the morning of the lift. Below 2508.0, call before mooring.

--- page 9 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 9
Under tow
Tow at 4 knots or less, boom low over the stern, nothing on the hook, waves under 1 ft. Going out the raft is 1.6° down by the
bow with 1.9 ft of deck edge at its lowest. Coming home it is 0.9° and 2.1 ft. The boom tip reaches about 45 ft past the stern.
Method, and one case worked by hand
The raft is a box. As long as the whole bottom is wet and the whole deck is dry, the waterplane is the full 80 x 40 ft rectangle,
and trim and heel follow from where the center of gravity sits and the metacentric height (GM) in each direction. Both
conditions hold in every case for the arrangement to use. Water is fresh, 62.4 lb/cu ft. The draft table in our manual is for salt
water and was not used.
List is trim and heel combined, because the crane rating counts tilt in any direction. Operating radius is taken with the raft
tipped. The boom tip is about 100 ft up, so 1° of tilt moves the hook about 1.7 ft. Each case solves for the boom angle that
gives the stated radius at the final list. Rated load is read at the next longer radius and next higher list column, with no
interpolation. Joint moment takes the full crane, with the load on its hook, on the forward side of the joint. Mat pressure
treats the mats as one rigid 24 x 20 ft pad, with the crane's own tilt included.
Picking the Lower at its STOP reading, case LP
Step
Working
Result
Total weight
Raft, gear, K-rail, crane, mats, Upper, Middle, plus 37,500 + 1,150 on the
hook
651,490 lb
Mean draft
651,490 / (62.4 x 80 x 40)
3.263 ft
Center of gravity from bow
Crane and mats at 22 ft, hook and counterweight moments forward of that
35.827 ft
Center of gravity above
baseline
Hook load at the boom tip
13.92 ft
GM fore and aft
80² / (12 x 3.263) + 3.263/2 - 13.92
151.2 ft
GM across
40² / (12 x 3.263) + 3.263/2 - 13.92
28.6 ft
Trim slope
(40 - 35.827) / 151.2 = 0.02760
1.58° by the bow
Heel
Nearly balanced: gear to starboard, K-rail and stoplogs to port
0.04°
List
Square root of the sum of squares
1.58°
Rated load
38 ft row, list over 1.5 to 2.0° column
52,200 lb
Share of rating
38,650 / 52,200
74%
Bow deck edge
6 - 3.263 - 40 x 0.02760 - 20 x 0.00074
1.62 ft
Joint moment at 40 ft
Weights forward of the joint, 8,148 kip-ft, less buoyancy, 7,985
+164 kip-ft, hogging
Mat pressure
265,150 / 480 x (1 + 6 x 2.57/24 + 6 x 0.02/20)
909 psf
The workbook does this with live formulas for every case. A separate program, listed in the workbook, integrates water
pressure over the hull on a grid and lets corners lift or flood. On all the cases here the two agree within 0.01° of list, 1 kip-ft of
joint moment and 1 psf of mat pressure. The flooding and load-loss results come from that program.
Mat pressure in the arrangements that fail. Where the mats would lift along one edge, the straight-line formula gives a
pressure that is too low. That does not happen in the arrangement to use. Rev A and the others fail even with the lower
number.

--- page 10 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 10
Against the spec and the crane standard
Requirement
Where it is met
Spec 1.03(a) stability and strength analysis
Pages 4 to 9, and the calculation workbook
Spec 1.03(b) deck arrangement to scale
Page 3
Spec 1.03(c) crane load chart for barge service
HC110-BR-04 extract, attached at the back
Spec 1.03(d) lift plan with weights, radii and sequence
Page 4
Spec 1.03(e) operating limits for the cab
Cab card, sent with this package
Spec 1.03 ten calendar days before first lift
Submit November 20 for December 1. That is 11 days.
Spec 1.04 source of each weight
Page 5
Spec 2.01 locked at every station, inside maker's ratings
Assembly log shows all pins set at 250 ft-lb. Recheck torque after the first
load, TM-PC60 Section 6.
Spec 2.02 load indicator on the hook
Cab-reading cell, 100,000 lb range, between block and beam
Spec 2.04 no more than 120 gallons of fuel
Greenhorn to confirm for the generator, compressor and crane tank
together
Spec 3.01 no more than 85% of rating
74% at plan, 84% at the posted limits
Spec 3.03 wind 20 mph, waves 1 ft, no night lifts
On the cab card
Spec 3.04 nothing over occupied structures
Both swings go over port. The van is on starboard, 4 ft clear of the landing
spots.
Spec 3.05 and 3.06 water balanced, tower loaded only at
jacking pads
Lift plan steps 1 and 3
Spec 3.07 12 in. cribbing
Four 12x12 timbers per section
29 CFR 1926.1437(m), land crane on a barge: list within the
crane maker's limit, deck above water, whole bottom
submerged
Page 6. Met in every case, loaded and unloaded. Not met by Rev A.
1926.1437(m), crane secured to the barge
Tie-downs, page 2 line 4
1926.1437(e), list and trim indicator at the operator's station
Page 2 line 6
1926.1437(h), inspections, including for water in the hull
Soundings each shift
1926.1437(j), working with a diver
Divers out of the water whenever a section moves
The regulation itself was not in the job file. Check the paragraph references against the current edition before signing. The 2 ft freeboard table
in 1926.1437(n) is for cranes built for permanent marine mounting. We read (m) as the one that applies to this crane. The lowest freeboard
here is 1.55 ft, so the District should know that is how we read it.
What was assumed
1. 40-117 is pumped, repaired and tight, and the other 15 tanks are dry. There are no soundings in the job file.
2. The 2011 added steel is as computed on D-2011-07. The sections were never weighed after that work. The load cell will
show it on the Upper first.
3. Silt is 110 lb/cu ft. It only affects how bad an unwashed section would be.
4. Nearly all the silt and water comes out with the jet and rod. If it does not, the "before swinging" reading catches it.
5. K-rail is 8,000 lb a piece on a 2 ft base. Weigh one if there is any doubt.
6. Cribbing is four 12x12 timbers a section. Boom rest, jacks, rigging and crew are 2,500 lb in total.
7. The raft floats free at the tower, bow 3 ft off the platform, centered on the slot.
8. The crane walks on and off with the raft evenly grounded. That step is not analyzed here. The crane does not travel while
afloat.
9. Greenhorn or the District supplies the jacks and lifting links. They were not on any equipment list in the job file.
10. There is enough hoist line on the drum to reach the Lower section. Its top is about 80 ft below the lake. Tulare Basin
Crane to confirm with the parts of line rigged.
11. D-rings or pads exist where the crane tie-downs need them. Two or more share each direction, at 20,000 lb each.

--- page 11 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 11
Every case
Arrangement to use. Angle 0 is over the bow, 90 over port, 180 over the stern. Trim is down by the bow. Heel + is down to port. Joint + is
hogging. Letters match the workbook.
Case
Stage
Angle
Rad., ft
Hook
load, lb
Trim
Heel
List
Deck
edge,
ft
Draft,
ft
Joint,
kip-ft
Shear,
kips
Mats,
psf
Rated, lb
Share
T1
Tow out, boom low over stern
180
103.0
0
1.63
-0.26
1.65
1.94
1.60
+193
28
721
stowing
B20
Raising boom over stern, 20 deg
180
96.3
1,150
1.60
-0.27
1.63
1.95
1.63
+151
30
687
stowing
B40
Raising boom over stern, 40 deg
180
78.0
1,150
1.68
-0.27
1.70
1.90
1.58
+207
27
756
stowing
B0
Picking up lifting beam over stern
180
25.6
4,050
1.88
-0.29
1.90
1.75
1.42
+347
23
922
87,800
5%
S000
First swing to bow, beam on hook
0
55.0
4,050
1.16
-0.29
1.20
2.25
1.93
-266
48
735
34,100
12%
S015
First swing to bow, beam on hook
15
55.0
4,050
1.18
-0.63
1.33
2.12
1.80
-256
47
815
34,100
12%
S030
First swing to bow, beam on hook
30
55.0
4,050
1.21
-0.93
1.53
1.99
1.67
-228
46
868
32,500
12%
S045
First swing to bow, beam on hook
45
55.0
4,050
1.26
-1.19
1.73
1.87
1.55
-187
45
889
32,500
12%
S060
First swing to bow, beam on hook
60
55.0
4,050
1.32
-1.37
1.90
1.76
1.44
-134
42
881
32,500
12%
S075
First swing to bow, beam on hook
75
55.0
4,050
1.38
-1.47
2.02
1.68
1.36
-76
40
845
30,500
13%
S090
First swing to bow, beam on hook
90
55.0
4,050
1.45
-1.49
2.08
1.62
1.30
-16
38
841
30,500
13%
S105
First swing to bow, beam on hook
105
55.0
4,050
1.52
-1.44
2.10
1.59
1.27
+42
35
892
30,500
13%
S120
First swing to bow, beam on hook
120
55.0
4,050
1.59
-1.32
2.06
1.59
1.27
+97
33
918
30,500
13%
S135
First swing to bow, beam on hook
135
55.0
4,050
1.64
-1.13
1.99
1.62
1.30
+143
31
918
32,500
12%
S150
First swing to bow, beam on hook
150
55.0
4,050
1.68
-0.88
1.90
1.68
1.36
+179
30
892
32,500
12%
S165
First swing to bow, beam on hook
165
55.0
4,050
1.71
-0.60
1.81
1.76
1.44
+203
29
841
32,500
12%
S180
First swing to bow, beam on hook
180
55.0
4,050
1.72
-0.29
1.74
1.86
1.54
+211
28
766
32,500
12%
U0
Upper: beam over slot
0
38.0
4,050
1.07
-0.29
1.11
2.31
1.99
-348
51
824
54,800
7%
UP
Upper: pick at stop weight
0
38.0
29,150
1.85
-0.33
1.88
1.63
1.56
-15
36
719
52,200
56%
U000
Upper: swinging loaded
0
32.0
27,650
1.69
-0.33
1.72
1.75
1.66
-125
41
579
65,500
42%
U015
Upper: swinging loaded
15
32.0
27,650
1.70
-0.38
1.74
1.73
1.64
-120
41
598
65,500
42%
U030
Upper: swinging loaded
30
32.0
27,650
1.71
-0.40
1.76
1.71
1.62
-111
40
616
65,500
42%
U045
Upper: swinging loaded
45
32.0
27,650
1.72
-0.39
1.77
1.70
1.62
-100
40
625
65,500
42%
U060
Upper: swinging loaded
60
32.0
27,650
1.73
-0.35
1.77
1.71
1.63
-92
40
623
65,500
42%
U075
Upper: swinging loaded
75
32.0
27,650
1.74
-0.29
1.76
1.73
1.64
-88
40
611
65,500
42%
U090
Upper: swinging loaded
90
32.0
27,650
1.74
-0.22
1.75
1.76
1.67
-89
40
616
65,500
42%
U105
Upper: swinging loaded
105
32.0
27,650
1.73
-0.16
1.73
1.78
1.70
-96
40
623
65,500
42%
U120
Upper: swinging loaded
120
32.0
27,650
1.71
-0.12
1.72
1.81
1.72
-108
40
619
65,500
42%
U135
Upper: swinging loaded
135
32.0
27,650
1.69
-0.12
1.70
1.82
1.73
-122
41
602
65,500
42%
U150
Upper: swinging loaded
150
32.0
27,650
1.68
-0.16
1.69
1.82
1.73
-136
42
576
65,500
42%
U165
Upper: swinging loaded
165
32.0
27,650
1.67
-0.23
1.68
1.80
1.71
-145
42
546
65,500
42%
U180
Upper: swinging loaded
180
32.0
27,650
1.66
-0.33
1.70
1.77
1.68
-147
42
552
65,500
42%
UT
Upper: touching down, far edge
177
47.3
27,650
1.38
-0.24
1.40
2.00
1.91
-374
52
801
41,000
67%
UD
Upper: over landing spot
177
43.5
27,650
1.45
-0.26
1.47
1.94
1.86
-318
50
730
45,600
61%
UE
Upper: landed, hook light
177
43.5
4,050
1.47
-0.24
1.49
1.94
1.84
+337
26
839
45,600
9%
Ur000
Upper: swinging back empty
0
55.0
4,050
0.85
-0.18
0.87
2.40
2.30
-191
48
735
35,700
11%
Ur015
Upper: swinging back empty
15
55.0
4,050
0.86
-0.51
1.00
2.27
2.17
-182
47
815
34,100
12%
Ur030
Upper: swinging back empty
30
55.0
4,050
0.89
-0.82
1.21
2.14
2.04
-155
46
868
34,100
12%
Ur045
Upper: swinging back empty
45
55.0
4,050
0.94
-1.07
1.43
2.02
1.92
-114
44
891
34,100
12%
Ur060
Upper: swinging back empty
60
55.0
4,050
1.00
-1.26
1.61
1.91
1.82
-62
42
884
32,500
12%
Ur075
Upper: swinging back empty
75
55.0
4,050
1.07
-1.36
1.73
1.83
1.73
-5
40
848
32,500
12%
Ur090
Upper: swinging back empty
90
55.0
4,050
1.14
-1.39
1.80
1.77
1.67
+55
37
833
32,500
12%
Ur105
Upper: swinging back empty
105
55.0
4,050
1.20
-1.34
1.80
1.74
1.64
+114
35
885
32,500
12%
Ur120
Upper: swinging back empty
120
55.0
4,050
1.27
-1.22
1.76
1.74
1.64
+169
33
913
32,500
12%
Ur135
Upper: swinging back empty
135
55.0
4,050
1.32
-1.03
1.68
1.77
1.67
+216
31
914
32,500
12%
Ur150
Upper: swinging back empty
150
55.0
4,050
1.37
-0.78
1.57
1.82
1.73
+253
29
888
32,500
12%
Ur165
Upper: swinging back empty
165
55.0
4,050
1.39
-0.49
1.48
1.90
1.81
+276
29
836
34,100
12%
Ur180
Upper: swinging back empty
180
55.0
4,050
1.40
-0.18
1.41
2.01
1.91
+285
28
760
34,100
12%
M0
Middle: beam over slot
0
38.0
4,050
0.75
-0.18
0.77
2.46
2.36
-273
51
825
57,400
7%
MP
Middle: pick at stop weight
0
38.0
34,150
1.69
-0.21
1.70
1.65
1.85
+135
33
821
52,200
65%
M000
Middle: swinging loaded
0
32.0
32,650
1.52
-0.20
1.53
1.78
1.96
+12
39
665
65,500
50%
M015
Middle: swinging loaded
15
32.0
32,650
1.52
-0.14
1.52
1.80
1.99
+13
38
662
65,500
50%
M030
Middle: swinging loaded
30
32.0
32,650
1.52
-0.06
1.52
1.82
2.01
+13
38
682
65,500
50%
M045
Middle: swinging loaded
45
32.0
32,650
1.51
+0.03
1.51
1.84
2.03
+10
39
702
65,500
50%
M060
Middle: swinging loaded
60
32.0
32,650
1.51
+0.12
1.51
1.81
2.00
+4
39
719
65,500
50%
M075
Middle: swinging loaded
75
32.0
32,650
1.49
+0.21
1.51
1.79
1.98
-8
39
729
65,500
50%
M090
Middle: swinging loaded
90
32.0
32,650
1.47
+0.29
1.50
1.78
1.97
-26
40
729
68,700
48%
M105
Middle: swinging loaded
105
32.0
32,650
1.44
+0.34
1.48
1.78
1.97
-48
41
715
68,700
48%

--- page 12 of 14 ---
White Rock Creek stoplog removal. Raft stability and strength package. November 19, 2026.
Page 12
Case
Stage
Angle
Rad., ft
Hook
load, lb
Trim
Heel
List
Deck
edge,
ft
Draft,
ft
Joint,
kip-ft
Shear,
kips
Mats,
psf
Rated, lb
Share
M120
Middle: swinging loaded
120
32.0
32,650
1.41
+0.34
1.45
1.80
1.99
-75
42
685
68,700
48%
M135
Middle: swinging loaded
135
32.0
32,650
1.37
+0.29
1.40
1.85
2.03
-103
44
684
68,700
48%
M150
Middle: swinging loaded
150
32.0
32,650
1.34
+0.18
1.35
1.91
2.10
-129
45
684
68,700
48%
M165
Middle: swinging loaded
165
32.0
32,650
1.32
+0.00
1.32
1.98
2.17
-147
45
659
68,700
48%
M180
Middle: swinging loaded
180
32.0
32,650
1.31
-0.20
1.33
1.92
2.11
-152
46
633
68,700
48%
MT
Middle: touching down, far edge
177
38.3
32,650
1.17
-0.12
1.18
2.04
2.23
-259
50
762
51,300
64%
MD
Middle: over landing spot
177
34.6
32,650
1.26
-0.14
1.26
1.98
2.17
-196
48
679
58,800
56%
ME
Middle: landed, hook light
177
34.6
4,050
1.27
-0.14
1.27
1.98
2.16
+340
19
889
58,800
7%
Mr000
Middle: swinging back empty
0
55.0
4,050
0.60
-0.04
0.60
2.48
2.66
-229
42
735
35,700
11%
Mr015
Middle: swinging back empty
15
55.0
4,050
0.61
-0.37
0.71
2.36
2.54
-220
42
815
35,700
11%
Mr030
Middle: swinging back empty
30
55.0
4,050
0.64
-0.68
0.93
2.23
2.41
-194
41
868
35,700
11%
Mr045
Middle: swinging back empty
45
55.0
4,050
0.69
-0.94
1.16
2.10
2.28
-153
39
892
34,100
12%
Mr060
Middle: swinging back empty
60
55.0
4,050
0.75
-1.12
1.35
2.00
2.18
-102
37
885
34,100
12%
Mr075
Middle: swinging back empty
75
55.0
4,050
0.81
-1.23
1.48
1.91
2.09
-45
35
851
34,100
12%
Mr090
Middle: swinging back empty
90
55.0
4,050
0.88
-1.27
1.54
1.85
2.03
+15
33
827
32,500
12%
Mr105
Middle: swinging back empty
105
55.0
4,050
0.95
-1.22
1.55
1.82
2.00
+74
30
880
32,500
12%
Mr120
Middle: swinging back empty
120
55.0
4,050
1.02
-1.09
1.49
1.82
2.00
+130
28
908
34,100
12%
Mr135
Middle: swinging back empty
135
55.0
4,050
1.07
-0.90
1.40
1.85
2.03
+177
26
909
34,100
12%
Mr150
Middle: swinging back empty
150
55.0
4,050
1.12
-0.65
1.29
1.91
2.08
+214
24
883
34,100
12%
Mr165
Middle: swinging back empty
165
55.0
4,050
1.14
-0.35
1.20
1.99
2.17
+238
23
831
34,100
12%
Mr180
Middle: swinging back empty
180
55.0
4,050
1.15
-0.04
1.15
2.09
2.27
+246
23
754
34,100
12%
L0
Lower: beam over slot
0
38.0
4,050
0.50
-0.04
0.50
2.55
2.73
-310
46
825
57,400
7%
LP
Lower: pick at stop weight
0
38.0
38,650
1.58
-0.04
1.58
1.62
2.14
+164
25
909
52,200
74%
L000
Lower: swinging loaded
0
32.0
38,150
1.42
-0.04
1.42
1.73
2.26
+39
31
759
68,700
56%
L015
Lower: swinging loaded
15
32.0
38,150
1.41
+0.16
1.42
1.70
2.22
+36
31
802
68,700
56%
L030
Lower: swinging loaded
30
32.0
38,150
1.40
+0.35
1.44
1.64
2.16
+25
32
839
68,700
56%
L045
Lower: swinging loaded
45
32.0
38,150
1.38
+0.51
1.47
1.60
2.12
+8
32
864
68,700
56%
L060
Lower: swinging loaded
60
32.0
38,150
1.35
+0.66
1.50
1.57
2.09
-15
33
875
65,500
58%
L075
Lower: swinging loaded
75
32.0
38,150
1.31
+0.78
1.53
1.55
2.07
-42
35
873
65,500
58%
L090
Lower: swinging loaded
90
32.0
38,150
1.27
+0.86
1.54
1.55
2.07
-75
36
856
65,500
58%
L105
Lower: swinging loaded
105
32.0
38,150
1.23
+0.90
1.52
1.57
2.09
-113
38
821
65,500
58%
L120
Lower: swinging loaded
120
32.0
38,150
1.17
+0.88
1.47
1.61
2.13
-155
40
824
68,700
56%
L135
Lower: swinging loaded
135
32.0
38,150
1.12
+0.78
1.36
1.69
2.21
-198
41
850
68,700
56%
L150
Lower: swinging loaded
150
32.0
38,150
1.07
+0.59
1.22
1.79
2.31
-238
43
846
68,700
56%
L165
Lower: swinging loaded
165
32.0
38,150
1.03
+0.30
1.07
1.92
2.44
-267
44
804
68,700
56%
L180
Lower: swinging loaded
180
32.0
38,150
1.02
-0.04
1.02
2.02
2.54
-277
45
731
68,700
56%
LT
Lower: touching down, far edge
176
29.3
38,150
1.08
+0.04
1.08
1.97
2.49
-225
43
683
75,100
51%
LD
Lower: over landing spot
176
25.6
38,150
1.17
-0.00
1.17
1.92
2.44
-154
39
586
92,200
41%
LE
Lower: landed, hook light
176
25.6
4,050
1.18
-0.02
1.18
1.91
2.42
+180
6
944
92,200
4%
B21
Lowering boom over stern, 20
deg
180
96.8
1,150
0.90
+0.15
0.91
2.07
2.58
-25
13
675
stowing
T2
Tow home, three sections aboard
180
103.2
0
0.93
+0.15
0.94
2.05
2.55
+15
11
711
stowing

--- page 13 of 14 ---
HC110-BR-04 extract
Sheet 1
HARLOW HC-110 CRAWLER CRANE
Extract for barge-mounted service: 100 ft main boom, 66,000 lb counterweight
Publication HC110-BR-04. Machine S/N 110-0387, owned by Tulare Basin Crane Rental. Extract prepared for Greenhorn Diving and
Marine, October 2026 (Y. Romero).
1. Weights and centers
r is the distance of the center of gravity from the center of rotation, positive toward the boom. z is the height above the
ground (underside of crawlers).
Component
Weight, lb
r, ft
z, ft
Carbody, crawlers and track frames
84,000
0.0
3.0
Upperworks: machinery, gantry, cab, hoist lines on drums
42,500
-3.5
7.5
Counterweight
66,000
-14.0
6.0
100 ft boom No. 22 with pendants and reeving
12,400
at 48% of length from boom
foot
on boom axis
Total working weight, no hook block
204,900
Boom foot pin: r = +3.5 ft, z = 6.0 ft. Boom length 100.0 ft from foot pin to head sheave. Treat the hoist line as hanging from
the end of the boom axis.
45-ton hook block with ball: 1,150 lb (not included above).
2. Dimensions
Item
Dimension
Crawler length overall
21'-0"
Width over crawlers, extended
18'-0"
Shoe width
3'-0"
Tail swing radius
15'-6"
Clearance, ground to underside of counterweight
2'-10"

… (the rest is in the original file)
```
