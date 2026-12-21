# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PD4C\_schedule.xlsx

[Open the file](output/PD4C_schedule.xlsx) · Excel workbook, 40 KB

**Sheet: Schedule**

| PD-4 Rev C build: schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rushes one mask, NZ1, for \$780. Dates are 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Nothing rushed |   | The review lands on Wednesday, December 2. That is six working days past November 20. |   |   |   |   |   |   |   |   |   |
| The plan |   | Rush one mask, the nozzle plate, for \$780. That brings the review in to Thursday, November 19, one working day ahead of the date. The full week of contingency is still in it. |   |   |   |   |   |   |   |   |   |
| What's driving it |   | The SOI wafers for the chamber lot. They take 30 business days and land August 31. Then it's the deep silicon etcher (DRIE). We only get it Wednesday through Friday, and both lots have to be through it before its annual service starts September 23. Rushing the nozzle plate finishes the etch trials … |   |   |   |   |   |   |   |   |   |
| Slip risk 1 |   | The SOI wafers. One day late is fine. Two days late, the chamber lot misses the etcher before the service and the review goes to December 2. |   |   |   |   |   |   |   |   |   |
| Slip risk 2 |   | The nozzle etch trials. They have to work in two passes, by August 14. If they need a third, the review goes to December 2. |   |   |   |   |   |   |   |   |   |
| Fallback |   | If one of those happens, a Saturday on the etcher, September 19, puts us back on November 19. It costs \$1,450, which makes \$2,230 in total, inside the \$5,000. If both happen, we need September 12 as well, \$3,680 in total. |   |   |   |   |   |   |   |   |   |
| Days are working days except where marked cal. Order lines: start is the PO date, finish is receipt, and the parts can be used the next working day. "Waits on" gives line IDs. |   |   |   |   |   |   |   |   |   |   |   |
| Critical path = the chain of lines that sets the review date (shaded). Room = extra days that line can take, if nothing else slips, with the review still held by 20-Nov. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Step | Task | Owner | Tool | Waits on | Days | Start | Finish | Critical path | Room (days) | Comment |
| DESIGN AND ORDERS |   |   |   |   |   |   |   |   |   |   |   |
| 1 |   | NZ1 layout | E. Webb |   |   | 3 | 2026-07-20 | 2026-07-22 |   | 3 | Time is the Rev B actual. |
| 2 |   | NZ1 rule check and peer check | E. Webb |   | 1 | 1 | 2026-07-23 | 2026-07-23 |   | 3 | Rev B actual. |
| 3 |   | Order: NZ1 mask, RUSH | Sabine Photomask |   | 2 | 5 | 2026-07-24 | 2026-07-31 |   | 3 | PO Fri 24-Jul, marked rush. \$1,140 + \$780. Lands Fri 31-Jul. |
| 4 |   | PL1, CH1, ME1 layout | E. Webb |   | 2 | 6 | 2026-07-24 | 2026-07-31 |   | 4 | Rev B actual. |
| 5 |   | Full set rule check and peer review | E. Webb |   | 4 | 2 | 2026-08-03 | 2026-08-04 |   | 4 | Rev B actual. |
| 6 |   | Order: PL1, CH1, ME1 masks, standard | Sabine Photomask |   | 5 | 10 | 2026-08-05 | 2026-08-19 |   | 9 | PO Wed 5-Aug. 3 x \$1,140. First one needed is PL1, 28-Aug. |
| 7 |   | Order: SOI wafers, 15 pcs | Norlund Wafer |   |   | 30 | 2026-07-20 | 2026-08-31 | CRITICAL | 1 | PO Mon 20-Jul, quote NW-26-3381, \$6,180. Rev B's came 1 day late. |
| 8 |   | PZT plate drawing | T. Hussain |   |   | 2 | 2026-07-20 | 2026-07-21 |   | 10+ | Rev B actual. |
| 9 |   | Order: PZT plates, 60 pcs | Piezo vendor |   | 8 | 35 | 2026-07-22 | 2026-09-10 |   | 10+ | PO Wed 22-Jul with the drawing. Needed 6-Oct. |
| 10 |   | Manifold drawing | T. Hussain |   | 8 | 3 | 2026-07-22 | 2026-07-24 |   | 10+ | Rev B actual. |
| 11 |   | Order: PEEK manifolds, 60 pcs | Bossier Precision |   | 10 | 20 | 2026-07-27 | 2026-08-24 |   | 10+ | PO Mon 27-Jul with the drawing. Needed 15-Oct. |
| NOZZLE SHORT LOOP |   |   |   |   |   |   |   |   |   |   |   |
| 12 | SL-10 | Pass 1: litho NZ1 | Floyd's techs | Contact aligner | 3 | 1 | 2026-08-04 | 2026-08-04 |   | 2 | Aligner is production every Monday. |
| 13 | SL-20 | Pass 1: nozzle DRIE, one recipe per wafer | K. Schultz | DRIE | 12 | 1 | 2026-08-05 | 2026-08-05 |   | 2 | DRIE is production every Monday and Tuesday. |
| 14 | SL-30 | Pass 1: cleave, SEM, measure, pick next recipe | K. Schultz | SEM | 13 | 2 | 2026-08-06 | 2026-08-07 |   | 3 |   |
| 15 | SL-10 | Pass 2: litho NZ1 | Floyd's techs | Contact aligner | 14 | 1 | 2026-08-11 | 2026-08-11 |   | 2 |   |
| 16 | SL-20 | Pass 2: nozzle DRIE, one recipe per wafer | K. Schultz | DRIE | 15 | 1 | 2026-08-12 | 2026-08-12 |   | 2 |   |
| 17 | SL-30 | Pass 2: cleave, SEM, measure, FREEZE RECIPE | K. Schultz | SEM | 16 | 2 | 2026-08-13 | 2026-08-14 |   | 2 | Has to freeze here. Kevin is out 17 to 21-Aug. A third pass puts the review at 2-Dec. |
| NOZZLE LOT, PD4C-N1, 12 WAFERS |   |   |   |   |   |   |   |   |   |   |   |
| 18 | N-10 | RCA clean | Floyd's techs | Wet bench |   | 1 | 2026-08-03 | 2026-08-03 |   | 10+ | No mask, so it can run before the recipe is frozen. Traveler has to be at 1.0 first. |
| 19 | N-20 | Wet oxidation, 1.0 um | Floyd's techs | Furnace T2 | 18 | 1 | 2026-08-04 | 2026-08-04 |   | 8 | Ahead of the T2 tube pull, 10 to 14-Aug. Then waits in the dry box. |
| 20 | N-30 | Litho NZ1, front | Floyd's techs | Contact aligner | 19, 3, 17 | 1 | 2026-08-18 | 2026-08-18 |   | 5 | First product exposure, after the recipe is frozen on 14-Aug. |
| 21 | N-40 | Oxide etch, front | Floyd's techs | Oxide RIE | 20 | 1 | 2026-08-19 | 2026-08-19 |   | 4 | Ahead of the PD-3 lot on the RIE, 20 and 21-Aug. |
| 22 | N-50 | Nozzle DRIE, 50 um deep | K. Schultz | DRIE | 21 | 1 | 2026-08-26 | 2026-08-26 |   | 2 | Waits for Kevin, back 24-Aug, then the first open DRIE day. |
| 23 | N-60 | Resist strip / piranha, keep oxide | Floyd's techs | Wet bench | 22 | 1 | 2026-08-27 | 2026-08-27 |   | 3 |   |
| 24 | N-70 | Litho PL1, back side | Floyd's techs | Contact aligner | 23, 6 | 1 | 2026-08-28 | 2026-08-28 |   | 2 |   |
| 25 | N-80 | Oxide etch, back | Floyd's techs | Oxide RIE | 24 | 1 | 2026-08-31 | 2026-08-31 |   | 3 |   |
| 26 | N-90 | Plenum DRIE, 250 um deep | K. Schultz | DRIE | 25 | 3 | 2026-09-02 | 2026-09-04 |   | 2 | 2, 3 and 4-Sep. If it runs over, it takes days from C-50. |
| 27 | N-100 | Demount, strip, BOE all oxide, inspect | Floyd's techs | Wet bench | 26 | 1 | 2026-09-08 | 2026-09-08 |   | 8 | Then waits in the dry box for the chamber lot. |
| CHAMBER LOT, PD4C-C1, 12 SOI WAFERS |   |   |   |   |   |   |   |   |   |   |   |
| 28 | C-10 | Incoming inspect, RCA clean | Floyd's techs | Wet bench | 7 | 1 | 2026-09-01 | 2026-09-01 | CRITICAL | 1 |   |
| 29 | C-20 | Wet oxidation, 2.0 um | Floyd's techs | Furnace T2 | 28 | 1 | 2026-09-02 | 2026-09-02 | CRITICAL | 1 | T2 is production every Friday, so this can go Wed 2 or Thu 3-Sep, not Fri 4-Sep. |
| 30 | C-30 | Litho CH1, thick resist, handle side | Floyd's techs | Contact aligner | 29, 6 | 2 | 2026-09-03 | 2026-09-04 | CRITICAL | 2 | 396 min, 36 over a tool day, so it books as 2. Run as one long day, the SOI could be 3 days late instead of 1. |
| 31 | C-40 | Oxide etch | Floyd's techs | Oxide RIE | 30 | 1 | 2026-09-08 | 2026-09-08 | CRITICAL | 2 |   |
| 32 | C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | DRIE | 31 | 4 | 2026-09-09 | 2026-09-16 | CRITICAL | 2 | 9, 10, 11 and 16-Sep. Only 17 and 18-Sep are left before the DRIE service on 23-Sep. Next open day after that is 30-Sep. |
| 33 | C-60 | Strip, BOE oxide and BOX, inspect membranes | Floyd's techs | Wet bench | 32 | 1 | 2026-09-17 | 2026-09-17 | CRITICAL | 2 |   |
| BOND AND BACK END, PD4C-B1, 10 PAIRS |   |   |   |   |   |   |   |   |   |   |   |
| 34 | B-10 | Megasonic clean, align, fusion bond C1 to N1 | Floyd's techs | Wafer bonder | 27, 33 | 1 | 2026-09-18 | 2026-09-18 | CRITICAL | 2 |   |
| 35 | B-20 | Bond anneal, 1050 C, 4 h | Floyd's techs | Furnace T2 | 34 | 1 | 2026-09-21 | 2026-09-21 | CRITICAL | 2 | 1 working day after bonding. Limit is 2. |
| 36 | B-30 | IR void inspection, bond map | Floyd's techs | IR scope | 35 | 1 | 2026-09-22 | 2026-09-22 | CRITICAL | 2 |   |
| 37 | B-40 | Litho ME1, lift-off, membrane side | Floyd's techs | Contact aligner | 36, 6 | 1 | 2026-09-23 | 2026-09-23 | CRITICAL | 2 |   |
| 38 | B-50 | Sputter Cr/Au | Floyd's techs | Sputter | 37 | 1 | 2026-09-24 | 2026-09-24 | CRITICAL | 2 | Flow cell project has the sputter 1 and 2-Oct. |
| 39 | B-60 | Lift-off, clean, inspect | Floyd's techs | Wet bench | 38 | 1 | 2026-09-25 | 2026-09-25 | CRITICAL | 2 |   |
| 40 | B-70 | Dice bonded pairs | Floyd's techs | Dicing saw | 39 | 3 | 2026-09-29 | 2026-10-01 | CRITICAL | 1 | Saw is production every Monday, so it starts Tuesday. |
| 41 | B-80 | UV release, die inspection, sort | Floyd's techs | Inspection scope | 40 | 2 | 2026-10-02 | 2026-10-05 | CRITICAL | 2 |   |
| ASSEMBLY, 40 UNITS |   |   |   |   |   |   |   |   |   |   |   |
| 42 |   | PZT attach and cure | T. Hussain |   | 41, 9 | 3 | 2026-10-06 | 2026-10-08 | CRITICAL | 2 | Rev B actual. Cure is overnight, 3 trays. |
| 43 |   | Wire bond and flex attach | T. Hussain |   | 42 | 2 | 2026-10-09 | 2026-10-14 | CRITICAL | 2 | 9 and 14-Oct. Terrence is off site 12 and 13-Oct. Rev B actual. |

… (9 more rows in the original file)

**Sheet: Gantt**

| PD-4 Rev C build, 20-Jul to 20-Nov-2026.  Design verification review: Thu 19-Nov (has to be held by Fri 20-Nov) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   | Critical path |   |   |   |   |   |   |   |
| Step | Task | Owner | Start | Finish | 20-Jul |   |   |   |   | 27-Jul |   |   |   |   | 3-Aug |
|   |   |   |   |   | M | T | W | T | F | M | T | W | T | F | M |
| DESIGN AND ORDERS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | NZ1 layout | E. Webb | 20-Jul | 22-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | NZ1 rule check and peer check | E. Webb | 23-Jul | 23-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | Order: NZ1 mask, RUSH | Sabine Photomask | 24-Jul | 31-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | PL1, CH1, ME1 layout | E. Webb | 24-Jul | 31-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | Full set rule check and peer review | E. Webb | 3-Aug | 4-Aug |   |   |   |   |   |   |   |   |   |   |   |
|   | Order: PL1, CH1, ME1 masks, standard | Sabine Photomask | 5-Aug | 19-Aug |   |   |   |   |   |   |   |   |   |   |   |
|   | Order: SOI wafers, 15 pcs | Norlund Wafer | 20-Jul | 31-Aug |   |   |   |   |   |   |   |   |   |   |   |
|   | PZT plate drawing | T. Hussain | 20-Jul | 21-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | Order: PZT plates, 60 pcs | Piezo vendor | 22-Jul | 10-Sep |   |   |   |   |   |   |   |   |   |   |   |
|   | Manifold drawing | T. Hussain | 22-Jul | 24-Jul |   |   |   |   |   |   |   |   |   |   |   |
|   | Order: PEEK manifolds, 60 pcs | Bossier Precision | 27-Jul | 24-Aug |   |   |   |   |   |   |   |   |   |   |   |
| NOZZLE SHORT LOOP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SL-10 | Pass 1: litho NZ1 | Floyd's techs | 4-Aug | 4-Aug |   |   |   |   |   |   |   |   |   |   |   |
| SL-20 | Pass 1: nozzle DRIE, one recipe per wafer | K. Schultz | 5-Aug | 5-Aug |   |   |   |   |   |   |   |   |   |   |   |
| SL-30 | Pass 1: cleave, SEM, measure, pick next recipe | K. Schultz | 6-Aug | 7-Aug |   |   |   |   |   |   |   |   |   |   |   |
| SL-10 | Pass 2: litho NZ1 | Floyd's techs | 11-Aug | 11-Aug |   |   |   |   |   |   |   |   |   |   |   |
| SL-20 | Pass 2: nozzle DRIE, one recipe per wafer | K. Schultz | 12-Aug | 12-Aug |   |   |   |   |   |   |   |   |   |   |   |
| SL-30 | Pass 2: cleave, SEM, measure, FREEZE RECIPE | K. Schultz | 13-Aug | 14-Aug |   |   |   |   |   |   |   |   |   |   |   |
| NOZZLE LOT, PD4C-N1, 12 WAFERS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N-10 | RCA clean | Floyd's techs | 3-Aug | 3-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-20 | Wet oxidation, 1.0 um | Floyd's techs | 4-Aug | 4-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-30 | Litho NZ1, front | Floyd's techs | 18-Aug | 18-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-40 | Oxide etch, front | Floyd's techs | 19-Aug | 19-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-50 | Nozzle DRIE, 50 um deep | K. Schultz | 26-Aug | 26-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-60 | Resist strip / piranha, keep oxide | Floyd's techs | 27-Aug | 27-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-70 | Litho PL1, back side | Floyd's techs | 28-Aug | 28-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-80 | Oxide etch, back | Floyd's techs | 31-Aug | 31-Aug |   |   |   |   |   |   |   |   |   |   |   |
| N-90 | Plenum DRIE, 250 um deep | K. Schultz | 2-Sep | 4-Sep |   |   |   |   |   |   |   |   |   |   |   |
| N-100 | Demount, strip, BOE all oxide, inspect | Floyd's techs | 8-Sep | 8-Sep |   |   |   |   |   |   |   |   |   |   |   |
| CHAMBER LOT, PD4C-C1, 12 SOI WAFERS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C-10 | Incoming inspect, RCA clean | Floyd's techs | 1-Sep | 1-Sep |   |   |   |   |   |   |   |   |   |   |   |
| C-20 | Wet oxidation, 2.0 um | Floyd's techs | 2-Sep | 2-Sep |   |   |   |   |   |   |   |   |   |   |   |
| C-30 | Litho CH1, thick resist, handle side | Floyd's techs | 3-Sep | 4-Sep |   |   |   |   |   |   |   |   |   |   |   |
| C-40 | Oxide etch | Floyd's techs | 8-Sep | 8-Sep |   |   |   |   |   |   |   |   |   |   |   |
| C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | 9-Sep | 16-Sep |   |   |   |   |   |   |   |   |   |   |   |
| C-60 | Strip, BOE oxide and BOX, inspect membranes | Floyd's techs | 17-Sep | 17-Sep |   |   |   |   |   |   |   |   |   |   |   |
| BOND AND BACK END, PD4C-B1, 10 PAIRS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B-10 | Megasonic clean, align, fusion bond C1 to N1 | Floyd's techs | 18-Sep | 18-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-20 | Bond anneal, 1050 C, 4 h | Floyd's techs | 21-Sep | 21-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-30 | IR void inspection, bond map | Floyd's techs | 22-Sep | 22-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-40 | Litho ME1, lift-off, membrane side | Floyd's techs | 23-Sep | 23-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-50 | Sputter Cr/Au | Floyd's techs | 24-Sep | 24-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-60 | Lift-off, clean, inspect | Floyd's techs | 25-Sep | 25-Sep |   |   |   |   |   |   |   |   |   |   |   |
| B-70 | Dice bonded pairs | Floyd's techs | 29-Sep | 1-Oct |   |   |   |   |   |   |   |   |   |   |   |
| B-80 | UV release, die inspection, sort | Floyd's techs | 2-Oct | 5-Oct |   |   |   |   |   |   |   |   |   |   |   |
| ASSEMBLY, 40 UNITS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | PZT attach and cure | T. Hussain | 6-Oct | 8-Oct |   |   |   |   |   |   |   |   |   |   |   |
|   | Wire bond and flex attach | T. Hussain | 9-Oct | 14-Oct |   |   |   |   |   |   |   |   |   |   |   |
|   | Manifold bond and leak check | T. Hussain | 15-Oct | 19-Oct |   |   |   |   |   |   |   |   |   |   |   |
| TEST AND REVIEW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Electrical: capacitance, resonance, all 40 | J. Grant | 20-Oct | 20-Oct |   |   |   |   |   |   |   |   |   |   |   |
|   | Drop volume and velocity, all 40 | J. Grant | 21-Oct | 26-Oct |   |   |   |   |   |   |   |   |   |   |   |
|   | Endurance batch 1, 8 units, 1E9 cycles at 2 kHz | J. Grant | 27-Oct | 2-Nov |   |   |   |   |   |   |   |   |   |   |   |
|   | Endurance batch 2, 8 units | J. Grant | 2-Nov | 9-Nov |   |   |   |   |   |   |   |   |   |   |   |
|   | Test report | J. Grant | 10-Nov | 11-Nov |   |   |   |   |   |   |   |   |   |   |   |

… (8 more rows and more columns in the original file)

**Sheet: Tool days**

| PD-4 Rev C: tool days to book |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Whole days, 2026. All open on the cleanroom calendar issued 10-Jul. SEM, IR scope and inspection scope need no booking and are not listed. |   |   |   |   |   |   |   |   |   |
| Tool | Date | Lot | Step | Operation | Run by | Tool day | Critical path | Tool | Days to book |
| Wet bench | 2026-08-03 | PD4C-N1 | N-10 | RCA clean | Floyd's techs | 1 of 1 |   | Wet bench | 6 |
| Wet bench | 2026-08-27 | PD4C-N1 | N-60 | Resist strip / piranha, keep oxide | Floyd's techs | 1 of 1 |   | Furnace T2 | 3 |
| Wet bench | 2026-09-01 | PD4C-C1 | C-10 | Incoming inspect, RCA clean | Floyd's techs | 1 of 1 | CRITICAL | Contact aligner | 7 |
| Wet bench | 2026-09-08 | PD4C-N1 | N-100 | Demount, strip, BOE all oxide, inspect | Floyd's techs | 1 of 1 |   | Oxide RIE | 3 |
| Wet bench | 2026-09-17 | PD4C-C1 | C-60 | Strip, BOE oxide and BOX, inspect membranes | Floyd's techs | 1 of 1 | CRITICAL | DRIE | 10 |
| Wet bench | 2026-09-25 | PD4C-B1 | B-60 | Lift-off, clean, inspect | Floyd's techs | 1 of 1 | CRITICAL | Wafer bonder | 1 |
| Furnace T2 | 2026-08-04 | PD4C-N1 | N-20 | Wet oxidation, 1.0 um | Floyd's techs | 1 of 1 |   | Sputter | 1 |
| Furnace T2 | 2026-09-02 | PD4C-C1 | C-20 | Wet oxidation, 2.0 um | Floyd's techs | 1 of 1 | CRITICAL | Dicing saw | 3 |
| Furnace T2 | 2026-09-21 | PD4C-B1 | B-20 | Bond anneal, 1050 C, 4 h | Floyd's techs | 1 of 1 | CRITICAL | Total | 34 |
| Contact aligner | 2026-08-04 | PD4C-SL1 | SL-10 | Pass 1: litho NZ1 | Floyd's techs | 1 of 1 |   |   |   |
| Contact aligner | 2026-08-11 | PD4C-SL2 | SL-10 | Pass 2: litho NZ1 | Floyd's techs | 1 of 1 |   |   |   |
| Contact aligner | 2026-08-18 | PD4C-N1 | N-30 | Litho NZ1, front | Floyd's techs | 1 of 1 |   |   |   |
| Contact aligner | 2026-08-28 | PD4C-N1 | N-70 | Litho PL1, back side | Floyd's techs | 1 of 1 |   |   |   |
| Contact aligner | 2026-09-03 | PD4C-C1 | C-30 | Litho CH1, thick resist, handle side | Floyd's techs | 1 of 2 | CRITICAL |   |   |
| Contact aligner | 2026-09-04 | PD4C-C1 | C-30 | Litho CH1, thick resist, handle side | Floyd's techs | 2 of 2 | CRITICAL |   |   |
| Contact aligner | 2026-09-23 | PD4C-B1 | B-40 | Litho ME1, lift-off, membrane side | Floyd's techs | 1 of 1 | CRITICAL |   |   |
| Oxide RIE | 2026-08-19 | PD4C-N1 | N-40 | Oxide etch, front | Floyd's techs | 1 of 1 |   |   |   |
| Oxide RIE | 2026-08-31 | PD4C-N1 | N-80 | Oxide etch, back | Floyd's techs | 1 of 1 |   |   |   |
| Oxide RIE | 2026-09-08 | PD4C-C1 | C-40 | Oxide etch | Floyd's techs | 1 of 1 | CRITICAL |   |   |
| DRIE | 2026-08-05 | PD4C-SL1 | SL-20 | Pass 1: nozzle DRIE, one recipe per wafer | K. Schultz | 1 of 1 |   |   |   |
| DRIE | 2026-08-12 | PD4C-SL2 | SL-20 | Pass 2: nozzle DRIE, one recipe per wafer | K. Schultz | 1 of 1 |   |   |   |
| DRIE | 2026-08-26 | PD4C-N1 | N-50 | Nozzle DRIE, 50 um deep | K. Schultz | 1 of 1 |   |   |   |
| DRIE | 2026-09-02 | PD4C-N1 | N-90 | Plenum DRIE, 250 um deep | K. Schultz | 1 of 3 |   |   |   |
| DRIE | 2026-09-03 | PD4C-N1 | N-90 | Plenum DRIE, 250 um deep | K. Schultz | 2 of 3 |   |   |   |
| DRIE | 2026-09-04 | PD4C-N1 | N-90 | Plenum DRIE, 250 um deep | K. Schultz | 3 of 3 |   |   |   |
| DRIE | 2026-09-09 | PD4C-C1 | C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | 1 of 4 | CRITICAL |   |   |
| DRIE | 2026-09-10 | PD4C-C1 | C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | 2 of 4 | CRITICAL |   |   |
| DRIE | 2026-09-11 | PD4C-C1 | C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | 3 of 4 | CRITICAL |   |   |
| DRIE | 2026-09-16 | PD4C-C1 | C-50 | Chamber DRIE, 380 um, stop on BOX | K. Schultz | 4 of 4 | CRITICAL |   |   |
| Wafer bonder | 2026-09-18 | PD4C-B1 | B-10 | Megasonic clean, align, fusion bond C1 to N1 | Floyd's techs | 1 of 1 | CRITICAL |   |   |
| Sputter | 2026-09-24 | PD4C-B1 | B-50 | Sputter Cr/Au | Floyd's techs | 1 of 1 | CRITICAL |   |   |
| Dicing saw | 2026-09-29 | PD4C-B1 | B-70 | Dice bonded pairs | Floyd's techs | 1 of 3 | CRITICAL |   |   |
| Dicing saw | 2026-09-30 | PD4C-B1 | B-70 | Dice bonded pairs | Floyd's techs | 2 of 3 | CRITICAL |   |   |
| Dicing saw | 2026-10-01 | PD4C-B1 | B-70 | Dice bonded pairs | Floyd's techs | 3 of 3 | CRITICAL |   |   |
| Not booked, for Floyd and Roy to decide: can the DRIE be held for us on Thu 17-Sep and Fri 18-Sep? They are the only open days left before the 23-Sep service if the chamber lot runs over. |   |   |   |   |   |   |   |   |   |

**Sheet: Backup**

| PD-4 Rev C: how the plan was picked |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Ways to buy time |   |   |   |   |   |   |   |   |   |   |   |
| # | Option | Cost | Review date | By 20-Nov? |   |   |   |   |   |   |   |
| 0 | Nothing rushed | 0 | 2026-12-02 | No |   |   |   |   |   |   |   |
| 1 | Rush NZ1 mask only  (the plan) | 780 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 2 | Rush PL1, CH1 and ME1 masks | 2340 | 2026-12-02 | No |   |   |   |   |   |   |   |
| 3 | Saturday on the DRIE, 12-Sep | 1450 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 4 | Saturday on the DRIE, 19-Sep | 1450 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 5 | Second endurance rig from QA | 2400 | 2026-11-24 | No |   |   |   |   |   |   |   |
| 6 | SOI from distributor stock | 3900 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 7 | Plan plus Saturday 19-Sep  (the way back) | 2230 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 8 | Plan plus both Saturdays | 3680 | 2026-11-19 | Yes |   |   |   |   |   |   |   |
| 9 | Plan plus second endurance rig  (earliest date under \$5,000) | 3180 | 2026-11-12 | Yes |   |   |   |   |   |   |   |
| 2. What a slip does to the plan |   |   |   |   |   |   |   |   |   |   |   |
| # | What happens |   | Review | With Sat 19-Sep |   |   |   |   |   |   |   |
| 1 | SOI wafers 1 day late, landing 1-Sep |   | 2026-11-19 | 2026-11-19 |   |   |   |   |   |   |   |
| 2 | SOI wafers 2 days late, landing 2-Sep |   | 2026-12-02 | 2026-11-19 |   |   |   |   |   |   |   |
| 3 | SOI wafers 4 days late, landing 4-Sep |   | 2026-12-02 | 2026-11-19 |   |   |   |   |   |   |   |
| 4 | SOI wafers 5 days late, landing 8-Sep |   | 2026-12-02 | 2026-12-02 |   |   |   |   |   |   |   |
| 5 | Short loop needs a third pass |   | 2026-12-02 | 2026-11-19 |   |   |   |   |   |   |   |
| 6 | Third pass, and SOI wafers 2 days late |   | 2026-12-02 | 2026-12-02 |   |   |   |   |   |   |   |
| 7 | Chamber DRIE (C-50) needs 2 more days |   | 2026-11-19 | 2026-11-19 |   |   |   |   |   |   |   |
| 8 | Chamber DRIE (C-50) needs 3 more days |   | 2026-12-02 | 2026-11-19 |   |   |   |   |   |   |   |
| 9 | Assembly or drop test takes 2 more days |   | 2026-11-20 | 2026-11-20 |   |   |   |   |   |   |   |
| 10 | Assembly or drop test takes 3 more days |   | 2026-11-23 | 2026-11-23 |   |   |   |   |   |   |   |
| Shaded = misses 20-Nov. The review dates keep the full contingency week. In the 2-Dec cases, spending the whole week would still only get the review to Mon 23-Nov. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Assumptions |   |   |   |   |   |   |   |   |   |   |   |
| •  Traveler times round up to whole tool days: (setup + loads x min per load) / 360 min. Furnace runs book one day and come out the next morning. |   |   |   |   |   |   |   |   |   |   |   |
| •  Anything that is not a cleanroom step or a purchase uses Rev B actual days, without the days Rev B spent waiting. |   |   |   |   |   |   |   |   |   |   |   |
| •  Endurance: 1E9 cycles at 2 kHz is 5.8 days, so parts come off on the sixth morning, or the next morning Julia is in. |   |   |   |   |   |   |   |   |   |   |   |
| •  Nozzle lot clean and oxidation (N-10, N-20) go early, on 3 and 4-Aug, because only the exposure has to wait for the recipe. This needs the traveler at 1.0 by Fri 31-Jul. They can go later if it isn't. |   |   |   |   |   |   |   |   |   |   |   |
| •  People's days off split a job. The job picks up again when they are back. |   |   |   |   |   |   |   |   |   |   |   |
| •  No PO falls on 30 or 31-Jul, when Marcus is out. The manifold drawing would have to run 3 days over to land there. |   |   |   |   |   |   |   |   |   |   |   |
| •  Dates are typed in, as on the Rev B schedule. If something moves, the lines after it have to be checked against Floyd's calendar again. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Job times, and dates with nothing rushed next to the plan |   |   |   |   |   |   |   |   |   |   |   |
| ID | Task | Step and lot | Setup (min) | Loads | Min per load | Job (min) | Days | Nothing rushed: start | Nothing rushed: finish | Plan: start | Plan: finish |
| 1 | NZ1 layout |   |   |   |   |   | 3 | 2026-07-20 | 2026-07-22 | 2026-07-20 | 2026-07-22 |
| 2 | NZ1 rule check and peer check |   |   |   |   |   | 1 | 2026-07-23 | 2026-07-23 | 2026-07-23 | 2026-07-23 |
| 3 | Order: NZ1 mask |   |   |   |   |   | 10 / 5 rush | 2026-07-24 | 2026-08-07 | 2026-07-24 | 2026-07-31 |
| 4 | PL1, CH1, ME1 layout |   |   |   |   |   | 6 | 2026-07-24 | 2026-07-31 | 2026-07-24 | 2026-07-31 |
| 5 | Full set rule check and peer review |   |   |   |   |   | 2 | 2026-08-03 | 2026-08-04 | 2026-08-03 | 2026-08-04 |
| 6 | Order: PL1, CH1, ME1 masks, standard |   |   |   |   |   | 10 | 2026-08-05 | 2026-08-19 | 2026-08-05 | 2026-08-19 |
| 7 | Order: SOI wafers, 15 pcs |   |   |   |   |   | 30 | 2026-07-20 | 2026-08-31 | 2026-07-20 | 2026-08-31 |
| 8 | PZT plate drawing |   |   |   |   |   | 2 | 2026-07-20 | 2026-07-21 | 2026-07-20 | 2026-07-21 |
| 9 | Order: PZT plates, 60 pcs |   |   |   |   |   | 35 | 2026-07-22 | 2026-09-10 | 2026-07-22 | 2026-09-10 |
| 10 | Manifold drawing |   |   |   |   |   | 3 | 2026-07-22 | 2026-07-24 | 2026-07-22 | 2026-07-24 |
| 11 | Order: PEEK manifolds, 60 pcs |   |   |   |   |   | 20 | 2026-07-27 | 2026-08-24 | 2026-07-27 | 2026-08-24 |
| 12 | Pass 1: litho NZ1 | SL-10, PD4C-SL1 | 60 | 4 | 20 | 140 | 1 | 2026-08-11 | 2026-08-11 | 2026-08-04 | 2026-08-04 |
| 13 | Pass 1: nozzle DRIE, one recipe per wafer | SL-20, PD4C-SL1 | 60 | 4 | 50 | 260 | 1 | 2026-08-12 | 2026-08-12 | 2026-08-05 | 2026-08-05 |
| 14 | Pass 1: cleave, SEM, measure, pick next recipe | SL-30, PD4C-SL1 |   |   |   |   | 2 | 2026-08-13 | 2026-08-14 | 2026-08-06 | 2026-08-07 |
| 15 | Pass 2: litho NZ1 | SL-10, PD4C-SL2 | 60 | 4 | 20 | 140 | 1 | 2026-08-18 | 2026-08-18 | 2026-08-11 | 2026-08-11 |
| 16 | Pass 2: nozzle DRIE, one recipe per wafer | SL-20, PD4C-SL2 | 60 | 4 | 50 | 260 | 1 | 2026-08-26 | 2026-08-26 | 2026-08-12 | 2026-08-12 |
| 17 | Pass 2: cleave, SEM, measure, FREEZE RECIPE | SL-30, PD4C-SL2 |   |   |   |   | 2 | 2026-08-27 | 2026-08-28 | 2026-08-13 | 2026-08-14 |
| 18 | RCA clean | N-10, PD4C-N1 | 30 | 1 | 90 | 120 | 1 | 2026-08-03 | 2026-08-03 | 2026-08-03 | 2026-08-03 |
| 19 | Wet oxidation, 1.0 um | N-20, PD4C-N1 |   |   |   | run | 1 | 2026-08-04 | 2026-08-04 | 2026-08-04 | 2026-08-04 |
| 20 | Litho NZ1, front | N-30, PD4C-N1 | 60 | 12 | 20 | 300 | 1 | 2026-09-01 | 2026-09-01 | 2026-08-18 | 2026-08-18 |
| 21 | Oxide etch, front | N-40, PD4C-N1 | 30 | 12 | 12 | 174 | 1 | 2026-09-02 | 2026-09-02 | 2026-08-19 | 2026-08-19 |
| 22 | Nozzle DRIE, 50 um deep | N-50, PD4C-N1 | 60 | 12 | 22 | 324 | 1 | 2026-09-03 | 2026-09-03 | 2026-08-26 | 2026-08-26 |
| 23 | Resist strip / piranha, keep oxide | N-60, PD4C-N1 | 30 | 1 | 110 | 140 | 1 | 2026-09-04 | 2026-09-04 | 2026-08-27 | 2026-08-27 |
| 24 | Litho PL1, back side | N-70, PD4C-N1 | 60 | 12 | 24 | 348 | 1 | 2026-09-08 | 2026-09-08 | 2026-08-28 | 2026-08-28 |

… (27 more rows in the original file)
