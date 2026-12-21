# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MR\_TF\_data\_sheet.pdf

[Open the file](inputs/MR_TF_data_sheet.pdf) · PDF, 4 KB

```
Maple River Coated Film, Ida Grove, Iowa   |   DS-TF rev H   |   September 2025
Page 1
TF Series carbon nanotube heater film
Roll-coated carbon nanotube network on 5 mil polyester, with tinned copper bus bars along two or more edges.
Voltage across the bus bars heats the whole coated area evenly. No wire, no traces. A cut or puncture loses only the
area around it.
Stock grades
Grade
Coating
Sheet resistance
(ohm/sq)
Color
Visible light
through film
850 nm through
film
TF-12
Multiwall CNT with carbon
black
12 +/-10%
Black
0
0
TF-50
Multiwall CNT
50 +/-10%
Black
0
0
TF-200
Multiwall CNT
200 +/-10%
Dark gray
Under 5%
Under 5%
TF-600C
Single-wall CNT
600 +/-10%
Clear, slight gray
84% (N), 81% (L)
83% (N), 80% (L)
Resistance falls less than 5% from 70 F to 150 F.
Constructions
Code
Build
Use
Smallest bend,
set once
Repeated flexing
N
Open coating
Dry, clean, enclosed
1/2 in radius
No
L
2 mil polyester laminated over coating,
sealed edge
Damp, washed, light chemical
1/2 in radius
Yes, 2 in radius
and up
B
Foil barrier both faces, sealed edge.
Opaque grades only
Continuous wet or ammonia
1-1/2 in radius
No
Limits
Item
Value
Voltage
30 V maximum, AC or DC. Not offered for line voltage
Current
8 A maximum per lead pair
Film temperature
185 F continuous
Stock lane widths, bus to bus
2, 3, 4, 6, 9, 12 and 18 in. Lanes can sit side by side and share the bus between them
Bus bar
3/8 in wide, 1.4 mil tinned copper
Coated web
24 in wide. Parts up to 60 in long
Approvals
UL recognized component, ordinary locations. Not evaluated for hazardous (classified)
locations. The finished product still needs its own evaluation
Most heat the film can carry, by mounting
Mounting
W per sq in
Bonded to metal with liquid on the other side
0.80
Bonded to metal plate or sheet, air on the other side
0.40
Bonded to or enclosed in plastic, rubber or foam
0.20
Clear window, air on both sides
0.20
The film does not regulate itself. Use a thermostat or cutoff wherever the part could be powered without its normal
load.
```

## MR\_TF\_layout\_guide.pdf

[Open the file](inputs/MR_TF_layout_guide.pdf) · PDF, 4 KB

```
Maple River Coated Film, Ida Grove, Iowa   |   AG-03 rev C   |   T. Ramos   |   May 2025
Page 1
TF Series layout guide
How we lay out parts here, so that two people sizing the same job get the same part.
1. Heat from a lane
W per sq in = V2 / (R x d2), where V is volts across the lane, R is ohm/sq and d is the lane width in inches, bus to bus.
Lane length does not change W per sq in, only total watts and amps.
Side-by-side lanes share buses and alternate polarity, so every lane sees full voltage. Only area between buses
heats.
2. Overall size of the cut part
Width = lanes x lane width + (lanes + 1) x 3/8 in + 1 in. That leaves 1/2 in clear margin outside each outer bus.
Length = heated length + 1 in, 1/2 in clear at each end.
Buses are charged at the full part length. All constructions use the same margins.
3. Heat loss, when nobody has measured it
Btu/h = area (sq ft) x temperature difference (F) / total R. Watts = Btu/h / 3.41. Add the R of every layer plus the air
film on each side that faces air. For a thick-walled box use the average of inside and outside area.
Layer
R, sq ft F h/Btu
Air film, indoors or still air
0.63
Air film, outdoors with 15 mph wind
0.17
Expanded polystyrene foam
4.0 per in
Closed-cell neoprene
3.5 per in
Polycarbonate or HDPE wall, up to 1/4 in
0.2
Sheet metal
0
Put in 25% more than the calculated loss. If the customer measured the watts, size to their number and check that a
part at the high end of the resistance tolerance still makes it.
Melting falling snow on an open outdoor surface takes about 50 W per sq ft or more.
4. Electrical
Stay at or under 8 A per lead pair. Over that, split the part into zones.
Load a power supply to no more than 80% of its rating.
Vehicle 12 V runs up to 14.4 V with the engine on. Watts go up with the square of voltage, so check heat and amps
there too.
5. Barn air
Ammonia gives electrons to the nanotubes and raises resistance, so watts drop at the same voltage. Open film
shows it most. Check the current exposure log before choosing N, L or B.
```

## MR\_TF\_price\_list\_2026.xlsx

[Open the file](inputs/MR_TF_price_list_2026.xlsx) · Excel workbook, 6 KB

**Sheet: Film 2026**

| Maple River Coated Film - TF Series price list |   |   |   |   |
|---|---|---|---|---|
| Effective 1/5/2026   PL-26-01   A. Tidwell   FOB Ida Grove |   |   |   |   |
| Film, \$ per sq ft of overall cut part |   |   |   |   |
| Grade | Construction | A: under 250 sq ft/yr | B: 250 to 2,499 sq ft/yr | C: 2,500 sq ft/yr and up |
| TF-12 | N | 5.6 | 4.3 | 3.5 |
| TF-12 | L | 6.9 | 5.3 | 4.35 |
| TF-12 | B | 9.2 | 7.1 | 5.8 |
| TF-50 | N | 4.6 | 3.5 | 2.85 |
| TF-50 | L | 5.9 | 4.5 | 3.65 |
| TF-50 | B | 8.2 | 6.3 | 5.1 |
| TF-200 | N | 4.3 | 3.25 | 2.65 |
| TF-200 | L | 5.6 | 4.25 | 3.45 |
| TF-200 | B | 7.9 | 6.05 | 4.9 |
| TF-600C | N | 14.5 | 11.9 | 9.8 |
| TF-600C | L | 16.8 | 13.75 | 11.4 |
| Break goes by sq ft per year of one part number on a blanket order. TF-600C is not made in B. |   |   |   |   |
| Finishing |   |   |   |   |
| Item | Unit | Price (\$) |   |   |
| Bus bar, tinned copper, 3/8 in | per ft of bus, each bus, full part length | 0.18 |   |   |
| Lead pair, 16 AWG x 12 in, crimped and potted | per piece | 1.35 |   |   |
| Cut, resistance check, label | per piece | 0.4 |   |   |
| Adhesive backing (opaque grades: acrylic PSA; TF-600C: optical PSA) | per sq ft of part | 0.55 |   |   |
| Steel rule die, production parts | one time, per part number | 285 |   |   |
| Samples |   |   |   |   |
| \$150.00 set-up per part number plus pieces at column A. Finishing as above, knife cut, no die. |   |   |   |   |
| Minimum 10 pieces per part number. |   |   |   |   |
| Lead time 3 weeks for TF-12, TF-50 and TF-200. 5 weeks for TF-600C. |   |   |   |   |

## TF\_exposure\_log.xlsx

[Open the file](inputs/TF_exposure_log.xlsx) · Excel workbook, 12 KB

**Sheet: Ammonia**

| Ammonia exposure, 50 ppm NH3, 75 F, 75% RH, 28 days |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| S. Robertson   10/6/2025 to 11/3/2025   4 x 4 in coupons, bus to bus 4 in, ohms at 72 F after 1 h in room air |   |   |   |   |   |   |   |   |   |
| Coupon | Film | Lot | Day 0 | Day 1 | Day 3 | Day 7 | Day 14 | Day 28 | Remarks |
| A031Na | TF-12-N | 25-1031 | 11.95 | 12.54 | 12.98 | 13.41 | 13.78 | 13.99 |   |
| A031Nb | TF-12-N | 25-1031 | 12.01 | 12.61 | 13.05 | 13.49 | 13.86 | 14.12 |   |
| A031Nc | TF-12-N | 25-1031 | 12.21 | 12.75 | 13.17 | 13.55 | 13.89 | 14.08 |   |
| A031La | TF-12-L | 25-1031 | 11.48 | 11.63 | 11.77 | 11.89 | 11.99 | 12.08 |   |
| A031Lb | TF-12-L | 25-1031 | 11.94 | 12.12 | 12.27 | 12.41 | 12.53 | 12.6 |   |
| A031Lc | TF-12-L | 25-1031 | 11.76 | 11.97 | 12.11 | 12.25 | 12.35 | 12.42 |   |
| A044Na | TF-50-N | 25-1044 | 49.05 | 52.35 | 54.86 | 57.38 | 59.41 | 60.78 |   |
| A044Nb | TF-50-N | 25-1044 | 51.56 | 54.9 | 57.66 | 60.13 | 62.38 | 63.61 |   |
| A044Nc | TF-50-N | 25-1044 | 48.08 | 51.71 | 54.46 | 57.12 | 59.47 | 60.97 |   |
| A044La | TF-50-L | 25-1044 | 51.16 | 52.06 | 52.78 | 53.48 | 54.19 | 54.47 |   |
| A044Lb | TF-50-L | 25-1044 | 50.27 | 51.21 | 52.07 | 52.72 | 53.43 |   | lead came off, day 28 void |
| A044Lc | TF-50-L | 25-1044 | 49.64 | 50.54 | 51.37 | 52.05 | 52.57 | 53.02 |   |
| A044Ba | TF-50-B | 25-1044 | 48.7 | 48.91 | 49 | 49.05 | 49.28 | 49.23 |   |
| A044Bb | TF-50-B | 25-1044 | 48.91 | 49.06 | 49.19 | 49.29 | 49.4 | 49.54 |   |
| A044Bc | TF-50-B | 25-1044 | 48.84 | 48.99 | 49.14 | 49.34 | 49.37 | 49.45 |   |
| A058Na | TF-200-N | 25-1058 | 206.6 | 224.3 | 238.8 | 252.1 | 263.3 | 270.3 |   |
| A058Nb | TF-200-N | 25-1058 | 204.3 | 224.7 | 241.3 | 256.6 | 269.7 | 277.6 |   |
| A058Nc | TF-200-N | 25-1058 | 192.9 | 209.3 | 221.6 | 234 | 244.1 | 250.8 |   |
| A058La | TF-200-L | 25-1058 | 201.7 | 206.1 | 210.1 | 213.1 | 216.2 | 218.2 |   |
| A058Lb | TF-200-L | 25-1058 | 206.3 | 211.2 | 215.6 | 218.9 | 222 | 224.1 |   |
| A058Lc | TF-200-L | 25-1058 | 199 | 203.1 | 206.7 | 210 | 212.5 | 214.4 |   |
| A058Ba | TF-200-B | 25-1058 | 207 | 208 | 208.7 | 209.3 | 209.6 | 209.9 |   |
| A058Bb | TF-200-B | 25-1058 | 191.3 | 192.2 | 193 | 193.1 | 194 | 194.2 |   |
| A058Bc | TF-200-B | 25-1058 | 204.1 | 205.2 | 205.3 | 206.1 | 206.7 | 207.1 |   |
| A102Na | TF-600C-N | 25-1102 | 612.8 | 686.6 | 744.3 | 798.2 | 845.9 | 875 |   |
| A102Nb | TF-600C-N | 25-1102 | 620 | 690.6 | 745.7 | 797.7 | 842.8 | 869.8 |   |
| A102Nc | TF-600C-N | 25-1102 | 604.5 | 674.6 | 731.3 | 785.2 | 830.5 | 858.1 |   |
| A102La | TF-600C-L | 25-1102 | 594 | 610.5 | 623.1 | 636.1 | 645.3 | 652.9 |   |
| A102Lb | TF-600C-L | 25-1102 | 574.6 | 590 | 601.7 | 614.1 | 623.6 | 629.9 |   |
| A102Lc | TF-600C-L | 25-1102 | 622.7 | 637.4 | 650.2 | 662.6 | 671.7 | 677.8 |   |
| N coupons had come back about half way after 7 days in clean air. Not logged. |   |   |   |   |   |   |   |   |   |
| TF-12-B not run, same barrier stack as TF-50-B. |   |   |   |   |   |   |   |   |   |

**Sheet: Hot wash**

| Hot wash, 180 F water, 1,200 psi fan tip at 12 in, chlorinated alkaline detergent 1%, 60 s per cycle |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| S. Robertson   11/10/2025 to 12/5/2025   4 x 4 in coupons, ohms at 72 F, dried overnight |   |   |   |   |   |   |   |
| Coupon | Film | Lot | Start | 25 cycles | 50 cycles | 100 cycles | Remarks |
| H044Na | TF-50-N | 25-1044 | 51.83 | 57.91 | 64.08 | 72.12 | coating lifting at bus by 50 |
| H044Nb | TF-50-N | 25-1044 | 50.75 | 56.17 | 61.67 | 68.93 | coating lifting at bus by 50 |
| H044Nc | TF-50-N | 25-1044 | 51.71 | 57.48 | 63.2 | 70.85 | bare spot at 100 |
| H044La | TF-50-L | 25-1044 | 49.98 | 50.8 | 51.55 | 52.61 |   |
| H044Lb | TF-50-L | 25-1044 | 49 | 49.65 | 50.28 | 51.15 | edge whitening 1/16 in, no leak |
| H044Lc | TF-50-L | 25-1044 | 49.61 | 50.34 | 51.05 | 52.1 |   |
| H044Ba | TF-50-B | 25-1044 | 52.17 | 52.24 | 52.37 | 52.69 |   |
| H044Bb | TF-50-B | 25-1044 | 47.94 | 48.08 | 48.18 | 48.43 |   |
| H044Bc | TF-50-B | 25-1044 | 47.84 | 47.95 | 48.01 | 48.28 |   |
| H102La | TF-600C-L | 25-1102 | 585.8 | 595.8 | 607.6 | 621.6 |   |
| H102Lb | TF-600C-L | 25-1102 | 607 | 620 | 632.6 | 648.7 |   |
| H102Lc | TF-600C-L | 25-1102 | 583.8 | 594.7 | 605.9 | 622.1 | slight haze at one corner |
| Edge margins all 1/2 in. |   |   |   |   |   |   |   |

**Sheet: Damp heat**

| Damp heat, 85 C / 85% RH, not powered |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| S. Robertson   8/18/2025 to 9/29/2025   4 x 4 in coupons, ohms at 72 F |   |   |   |   |   |   |   |
| Coupon | Film | Lot | 0 h | 250 h | 500 h | 1000 h | Remarks |
| D031La | TF-12-L | 25-1031 | 12.23 | 12.4 | 12.49 | 12.59 |   |
| D031Lb | TF-12-L | 25-1031 | 12.02 | 12.22 | 12.3 | 12.41 |   |
| D031Lc | TF-12-L | 25-1031 | 12.44 | 12.63 | 12.71 | 12.78 |   |
| D044La | TF-50-L | 25-1044 | 49.79 | 50.95 | 51.42 | 52 |   |
| D044Lb | TF-50-L | 25-1044 | 51.71 | 52.95 | 53.47 | 54.09 |   |
| D044Lc | TF-50-L | 25-1044 | 48.67 | 49.81 | 50.33 | 50.89 |   |
| D044Ba | TF-50-B | 25-1044 | 48.71 | 48.99 | 49.1 | 49.14 |   |
| D044Bb | TF-50-B | 25-1044 | 51.31 | 51.57 | 51.66 | 51.68 |   |
| D044Bc | TF-50-B | 25-1044 | 48.12 | 48.32 | 48.45 | 48.5 |   |
| D058La | TF-200-L | 25-1058 | 191.5 | 196.3 | 199.3 | 201.5 |   |
| D058Lb | TF-200-L | 25-1058 | 197 | 202 | 204.6 | 207.5 |   |
| D058Lc | TF-200-L | 25-1058 | 204 | 209.6 | 212.5 | 214.9 |   |
| D102La | TF-600C-L | 25-1102 | 624.3 | 646.1 | 657.8 | 668.5 |   |
| D102Lb | TF-600C-L | 25-1102 | 612.4 | 636.9 | 649.8 | 661.6 |   |
| D102Lc | TF-600C-L | 25-1102 | 589.8 | 612.9 | 624.2 | 634.2 |   |

**Sheet: Flex**

| Repeated flex around 4 in dia. mandrel (2 in radius), flat to wrapped, 30 cycles/min |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| S. Robertson   1/12/2026 to 1/16/2026   4 x 4 in coupons, flexed across the lanes, ohms at 72 F |   |   |   |   |   |   |   |
| Coupon | Film | Lot | Start | 1,000 | 5,000 | 10,000 | Remarks |
| F031La | TF-12-L | 25-1031 | 12.38 | 12.51 | 12.67 | 12.75 |   |
| F031Lb | TF-12-L | 25-1031 | 12.04 | 12.16 | 12.27 | 12.39 |   |
| F031Lc | TF-12-L | 25-1031 | 12.02 | 12.14 | 12.27 | 12.35 |   |
| F044La | TF-50-L | 25-1044 | 50.86 | 51.17 | 51.51 | 51.81 |   |
| F044Lb | TF-50-L | 25-1044 | 51.91 | 52.23 | 52.55 | 52.84 |   |
| F044Lc | TF-50-L | 25-1044 | 51.42 | 51.79 | 52.18 | 52.43 |   |
| F044Ba | TF-50-B | 25-1044 | 50.53 | 50.9 | 51.48 | 51.66 | foil creased at 1,000, seal open at 5,000 |
| F044Bb | TF-50-B | 25-1044 | 48.62 | 49 | 49.36 | 49.61 | foil creased at 1,000 |
| F044Bc | TF-50-B | 25-1044 | 50.54 | 50.93 | 51.25 | 51.56 | foil creased at 1,000, seal open at 10,000 |
| F102La | TF-600C-L | 25-1102 | 586.5 | 591.2 | 596.3 | 599.5 |   |
| F102Lb | TF-600C-L | 25-1102 | 595.3 | 599.7 | 605.6 | 609.9 |   |
| F102Lc | TF-600C-L | 25-1102 | 607.5 | 613.3 | 618.7 | 622.8 |   |
| Bus bars all OK at 10,000 on L. B is not for parts that get flexed. |   |   |   |   |   |   |   |

## TriRivers\_heat\_spots.xlsx

[Open the file](inputs/TriRivers_heat_spots.xlsx) · Excel workbook, 9 KB

**Sheet: Heat spots**

| Tri-Rivers Livestock Equipment - places we heat or wish we did |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B. Olson / T. Park   3/11/2026   Sizes marked SK are on sketch set TR-SK-118 |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Product | Where the heat would go | Surface | Room for a heater (in) | What it has to do | What we use now | Power at the spot | What it gets exposed to | Units / yr | Paying now, heater parts (\$/unit) | Most we would spend, heater + any supply (\$/unit) | Notes |
| 1 | CM-14 farrowing creep mat, 1 x 4 ft | Pocket between top and bottom shells | HDPE, 3/16 top shell, shells welded shut after heater goes in | 11 x 47 (SK-1) | 55 to 65 W nominal, same as today. +/-10% piece to piece is OK. Pigs lie on it at 95-100 F | Resistance wire on fiberglass mesh, 120 V, 60 W | 120 VAC in the room. Nothing lower yet | Manure, urine, barn ammonia all year, 180 F pressure wash every turn | 6500 | 31 | 42 | Sold by the farrowing room, 12 to 24 mats side by side, hardly ever one at a time. Wire breaks are our #1 warranty item (212 claims in 2025). Would like to get off 120 V in the crate. |
| 2 | WF-2 two-ball waterer | Under the drinking pan | 304 stainless pan, 16 ga, water on the other side | 15 x 20 (SK-2) | Hold 40 F water with -20 F outside. Cold room last January: takes 145 W | Immersion element + thermostat, 120 V, 250 W | 120 VAC in the base | Outdoors, condensation under the pan, splash | 2400 | 22.5 | 35 | Stray voltage complaints come up a couple times a winter. |
| 3 | SC-60 semen and vaccine case | Behind the aluminum liner, front and back walls (2 pieces) | 0.040 aluminum liner, foam behind | 12 x 18 each wall (SK-3) | Hold 63 F inside (61 to 66) riding in a pickup box at -10 F | Nothing. Gel packs, good for about 2 hours | 12 V vehicle outlet, 10 A fuse | Clean and dry inside. Wiped with disinfectant | 650 | 0 | 55 | Deluxe case already has a digital thermostat board with a 10 A relay. Semen is ruined if it gets warm. |
| 4 | VW-3 pig weighing camera | Inside face of the housing window | Clear polycarbonate | 5 x 6.25 pane, 3 x 5 has to stay clear (SK-4) | Keep the window 10 F above room air so it does not fog. 70% light through film and pane together, at visible and at 850 nm. Pane alone is 90% | Nothing. People wipe it | 24 VDC, 5 W to spare | Sealed housing but barn air gets in through the cable gland. Outside is hosed | 1800 | 0 | 12 | Camera lights with 850 nm LEDs at night. Fogging is the most common service call on this one. |
| 5 | LR-12 cattle loading ramp | Under the floor | 3/16 steel tread plate, underside open | 36 x 144 | Keep ice and snow from building up in a storm, about 10 F and windy | Nothing. Sand and salt | 120 VAC at some yards, otherwise the truck battery | Outdoors, hooves, road salt, manure | 140 | 0 | 350 | Dealers ask for this every fall. |
| 6 | BT-4 brooder heater trailer | Wrapped on the second-stage LP regulator | Painted cast zinc body, about 3 in round | Roughly 2 x 9 wrap | Keep the regulator from icing. Guessing 10 W | Nothing | 12 VDC on the trailer | Outdoors. Regulator vent points down about 2 in from where the film would sit | 300 | 0 | 30 |   |
| 7 | CB-3 calf bottle, 3 qt | Inside a zip-on neoprene sleeve | Sleeve is 1/4 closed-cell neoprene. Bottle is HDPE | 11 high x 15.5 around (SK-5) | Milk replacer mixed at 102 F should not drop more than 5 F in 45 min. Alley at 20 F, out of the wind | Nothing | 12 V, 5 Ah battery pack, same as our backpack sprayer | Zipped on and off twice a day. Sleeve goes through the hot wash, 160-180 F with chlorinated detergent | 1200 | 0 | 25 | Full bottle is about 6.4 lb of milk. |
| 8 | VC-200 ventilation controller | On the aluminum back plate, below the boards | 0.090 aluminum plate, inside polycarbonate box | 8 x 12 clear strip (SK-6) | Keep inside of box 15 F above the room in winter so boards do not sweat. Boards themselves give off 4 W | Finned PTC enclosure heater, 24 V | 24 VDC, 1.5 A to spare | Inside a gasketed box, but ammonia creeps in through the conduit | 3600 | 21 | 21 | PTC heater also blocks the bottom conduit knockouts. Installers hate it. |

**Sheet: Supplies we buy**

| Power supplies already in our system, our cost |   |   |   |   |   |
|---|---|---|---|---|---|
| Our part no. | Output | Rated W | Cost each (\$) | Last bought | Notes |
| E-4410 | 24 VDC, IP67 | 60 | 19.8 | 01/2026 |   |
| E-4412 | 24 VDC, IP67 | 100 | 26.5 | 01/2026 | Class 2 |
| E-4415 | 24 VDC, IP67 | 240 | 54 | 11/2025 |   |
| E-4419 | 24 VDC, IP67 | 480 | 118 | 06/2025 | Used on the 8-fan panel only |
| E-4431 | 12 VDC, IP67 | 60 | 20.15 | 09/2025 |   |

## TriRivers\_sketches\_TR-SK-118.pdf

[Open the file](inputs/TriRivers_sketches_TR-SK-118.pdf) · PDF, 47 KB

```
--- page 1 of 3 ---
48
12
47 pocket
11 pocket
Pocket 0.10 deep, flat
Cord exit
this corner
SK-1   CM-14 creep mat, plan with top shell off
20 flat
15 flat
16 ga 304 SS
water on far side
Pan flange, foam cover
snaps on here
SK-2   WF-2 drinking pan, from below
Tri-Rivers Livestock Equipment, Orange City, Iowa
Sketch set TR-SK-118   Heater spaces   Drawn: T. Park 3/10/2026   Inches. Not to scale between views.
Sheet 1 of 3
Dashed line = room for heater. Nothing else may cross it.

--- page 2 of 3 ---
21 outside
15 outside
18 inside
12 inside
Inside is 12 front to back
Outside is 15 front to back
1-1/2 EPS foam
all six sides
SK-3   SC-60 case, section through length
18
12
Heater bonds to back
of 0.040 AL liner
SK-3   Front wall, liner off (back same)
6-1/4 pane
5 pane
5 clear view
3 clear
Film may cover the whole
pane. Buses and leads must
stay out of the dotted view.
SK-4   VW-3 window pane, from inside housing
Tri-Rivers Livestock Equipment, Orange City, Iowa
Sketch set TR-SK-118   Heater spaces   Drawn: T. Park 3/10/2026   Inches. Not to scale between views.
Sheet 2 of 3
Dashed line = room for heater. Nothing else may cross it.

--- page 3 of 3 ---
5 dia
11
3 qt
1/4 neoprene
sleeve
SK-5   CB-3 bottle and sleeve
15-1/2 around
11
Zipper both
ends
Heater under a thin nylon liner.
Bottom and cap of sleeve are 1/4 neoprene too.
SK-5   Sleeve laid flat, bottle side
Boards, 4 W
Clear strip
12 wide x 8 high
14
16
Aluminum back plate
Box: 16 high x 14 wide x 8 deep, outside.
Polycarbonate, 1/8 wall, gasketed door.
SK-6   VC-200 controller, door open
Tri-Rivers Livestock Equipment, Orange City, Iowa
Sketch set TR-SK-118   Heater spaces   Drawn: T. Park 3/10/2026   Inches. Not to scale between views.
Sheet 3 of 3
Dashed line = room for heater. Nothing else may cross it.
```
