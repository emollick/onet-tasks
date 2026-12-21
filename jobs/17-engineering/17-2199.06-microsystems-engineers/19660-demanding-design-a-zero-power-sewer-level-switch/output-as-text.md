# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SW-100\_RevB\_calculations.xlsx

[Open the file](output/SW-100_RevB_calculations.xlsx) · Excel workbook, 4.5 MB

**Sheet: Result**

| SW-100 Rev B calculation workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Goes with SW-100\_RevB\_design\_report.pdf. Change a yellow cell on Inputs and watch the "Now" column. |   |   |   |   |   |   |
| For the form |   |   |   |   |   |   |
|   | Item | Now | As issued |   |   | Note |
|   | Layer option | SOI25 | SOI25 |   |   | Lot L2611 |
|   | Cavity depth, um | 3.5 | 3.5 |   |   |   |
|   | Drawn diaphragm diameter, um | 3540 | 3540 |   |   |   |
|   | ideal for these inputs | 3543 | 3543 |   |   | Before rounding to the 10 um grid |
|   | largest that fits | 3850 | 3850 |   |   | Guide rules R1, R3, R4 |
|   | Contact metal | AuNi5 | AuNi5 |   |   | Must be declared. Gold is what Alder Point puts in if nothing is said |
|   | Vent | yes | yes |   |   | 150 um via, centre 350 um from the diaphragm centre, on the pad-shelf side |
| Musts, JFI-REQ-0417 issue B |   |   |   |   |   |   |
| Must | Measure | Now | As issued | Limit | Met | Note |
| M-1 | Alarm level error, every cause at its limit, mm | 14.2263 | 14.2263 | 15 | yes | After setting each unit in the slot |
| M-1 | root sum of squares, mm | 7.0353 | 7.0353 |   |   |   |
| M-1 | Slot setting for a nominal die, mm | -1.2816 | -1.2816 | 20 | yes | Slot is +/-20 |
| M-2 | Worst resistance after 15 mm more water, ohm | 2.5218 | 2.5218 | 10 | yes |   |
| M-3 | Worst fall before it reopens, mm | 18.7298 | 18.7298 | 40 | yes | After 60 kPa |
| M-3 | same with no help from the cavity floor, mm | 31.3729 | 31.3729 | 40 | yes | Upper bound |
| M-4 | Highest stress at 60 kPa, MPa | 116.503 | 116.503 | 300 | yes |   |
| M-4 | Pressure under 6 m of water, kPa | 57.6259 | 57.6259 | 60 | yes | Leak check covers it |
| M-5 | Average loop current, worst site, uA | 0.7465 | 0.7465 | 1 | yes |   |
| M-5 | Open line voltage, V | 2.7458 | 2.7458 | 2.52 | yes | Below this the node reads closed |
| M-5 | Node budget margin, uA | 0.3754 | 0.3754 | 0 | yes | Five years on 1.35 Ah |
| M-7 | Drawn diameter, um | 3540 | 3540 | 3850 | yes | One die in a 5.00 mm cell |
| M-6 | Not a calculation. Nothing is added to or drilled in the node box. See the report. |   |   |   |   |   |
| Run and pilot |   |   |   |   |   |   |
|   | Die inside the slot range | 0.9536 | 0.9536 |   |   | About 210 die come back, 60 are needed in September |
|   | Trip at the port face, 23 C, kPa | 3.6709 | 3.6709 |   |   | What the pressure pot should read on an average part |
|   | Level shift for 1 um of device layer, mm | 46.9063 | 46.9063 |   |   | Why the thickness must be the measured L2611 value |
|   | Level shift for 10 um of diameter, mm | -4.2817 | -4.2817 |   |   |   |
| Sheets |   |   |   |   |   |   |
|   | Inputs | Everything that can be changed |   |   |   |   |
|   | Switch | Trip pressure, die spread, contact force, sticking, stress |   |   |   |   |
|   | Level M-1 | Setting formula and the alarm level budget |   |   |   |   |
|   | Loop M-5 | Pull-up choice and the node budget |   |   |   |   |
|   | Options | All 21 layer and depth combinations at their best diameter |   |   |   |   |
|   | Vent | Tube bore, lag and damp |   |   |   |   |
|   | Site summary | What the logs say about Rev A, and Rev B replayed on the same water |   |   |   |   |
|   | Rev A bench | 48 measured parts against the model |   |   |   |   |
|   | TN-118, Metrology, HB-... | Source data. The site sheets carry 13,440 rows each, so a change takes a second or two |   |   |   |   |
|   | Yellow cell, blue text: input. Black: formula. Blue without fill: copied source data. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are the ones to change. Everything else in the workbook follows from them. |   |   |   |
| Item | Value | Unit | Where it comes from |
| What goes on the Alder Point form |   |   |   |
| Layer option | SOI25 |   | SOI10, SOI25 or SOI50 |
| Cavity depth, target | 3.5 | um | 2.0 to 5.0 in 0.5 steps |
| Drawn diaphragm diameter | 3540 | um | 10 um grid. Ideal value for the inputs below is on the Switch sheet |
| Contact metal | AuNi5 |   | Au, AuNi5 or Ru |
| Process, lot L2611 |   |   |   |
| Device layer if SOI10 | 10 | um | Design guide nominal. No lot data |
| Device layer if SOI25 | 25.4096 | um | L2611 mean of 54 FTIR readings. Nominal would be 25.0 |
| Device layer if SOI50 | 50 | um | Design guide nominal. No lot data |
| Device layer used | 25.4096 | um | Follows the option. Type over to try a thickness |
| Device layer, 1 sigma die to die | 0.1595 | um | L2611 for SOI25, guide tolerance / 3 for the others |
| Cavity depth, made minus target | 0.0408 | um | Mean of 90 step-height readings, all depths |
| Cavity depth, 1 sigma | 0.0447 | um | Same readings. Guide limit is 0.15 at 3 sigma |
| Cavity larger than drawn, per side | 4 | um | Design guide section 3, +/-1 um |
| Retained oxide thickness | 0.601 | um | L2611 monitor |
| Oxide stress | -304 | MPa | L2611 monitor, compressive |
| Top nitride thickness | 0.199 | um | L2611 monitor |
| Nitride stress | 226 | MPa | L2611 monitor, tensile |
| Film stress uncertainty, 1 sigma | 7.5 | MPa | Extract says about +/-15 MPa. Taken as 2 sigma, applied to the oxide |
| Contact stack, Au | 0.8 | um | 0.50 + 0.30, guide section 4 |
| Contact stack, AuNi5 | 0.85 | um | 0.53 + 0.32 |
| Contact stack, Ru on Au | 0.73 | um | 0.45 + 0.28 |
| Metal index | 2 |   | 1 Au, 2 AuNi5, 3 Ru |
| Contact stack used | 0.85 | um |   |
| Material constants |   |   |   |
| Silicon C11 | 165.7 | GPa | Standard single-crystal values |
| Silicon C12 | 63.9 | GPa |   |
| Silicon C44 | 79.6 | GPa |   |
| Plate modulus of (100) silicon, averaged round the circle | 155.408 | GPa | (3D11+2D12+4D66+3D22)/8, the exact result for a clamped circular (100) plate |
| Oxide, E/(1-v^2) | 72.0832 | GPa | E 70 GPa, v 0.17, textbook |
| Nitride, E/(1-v^2) | 263.964 | GPa | E 250 GPa, v 0.23, textbook |
| Model correction | 0.9948 |   | Measured / model for the 24 A2 parts. 1.000 means the model needed no correction |
| Installation |   |   |   |
| Alarm level wanted, above invert | 460 | mm | M-1 |
| Bracket pin above invert | 150 | mm | JFI-D-2208 sheet 1 |
| Pin to port face | 62 | mm | JFI-D-2208 sheet 1 |
| Port face to diaphragm | 22 | mm | JFI-D-2208 sheet 2 |
| Gel density | 970 | kg/m3 | JFI-D-2208 sheet 2 |
| Slot travel each way | 20 | mm | JFI-D-2208 sheet 1 |
| Gravity, Baltimore | 9.801 | m/s2 |   |
| Water temperature, low | 5 | C | M-1 |
| Water temperature, high | 28 | C | M-1 |
| Test room temperature | 23 | C | B. Baker, 22 to 24 C |
| Limits |   |   |   |
| Contact resistance limit | 10 | ohm | M-2 |
| Water rise allowed to reach it | 15 | mm | M-2 |
| Water fall allowed before reopening | 40 | mm | M-3 |
| Highest pressure on the diaphragm | 60 | kPa | Leak check on JFI-D-2208. Higher than 6 m of water (see Switch sheet) |
| Design stress limit | 300 | MPa | Design guide section 3 |
| Water temperature change during one event | 5 | C | Assumed. Only used in M-3 |
| Wake line |   |   |   |
| Supply | 3.6 | V | Budget rev 7 |
| Pull-up resistor | 1800000 | ohm | Rev A was 100,000 |
| Wake input leakage, max | 0.2 | uA | Budget rev 7 |
| Cable and gland insulation, min | 10 | Mohm | Budget rev 7, core to core after a year wet |
| Input high threshold, fraction of supply | 0.7 |   | Budget rev 7 |
| Rev A replay |   |   |   |

… (5 more rows in the original file)

**Sheet: Switch**

| The switch: trip pressure, contact force, overload |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Column B is the design. Columns C to G repeat it with one input moved by one sigma, to get the die-to-die spread. |   |   |   |   |   |   |   |
| Step | Design | Thickness +1s | Depth +1s | Contacts +1s | Film stress +1s | Edge +1s | Note |
| Device layer, um | 25.4096 | 25.5691 | 25.4096 | 25.4096 | 25.4096 | 25.4096 |   |
| Cavity depth as made, um | 3.5408 | 3.5408 | 3.5855 | 3.5408 | 3.5408 | 3.5408 |   |
| Contact stack, um | 0.85 | 0.85 | 0.85 | 0.86 | 0.85 | 0.85 | Pair held to +/-0.03 um at 3 sigma |
| Diaphragm radius as made, um | 1774 | 1774 | 1774 | 1774 | 1774 | 1774.33 |   |
| Film force N, N/m | -137.73 | -137.73 | -137.73 | -137.73 | -133.222 | -137.73 | Negative is compressive |
| Open gap between metals, um | 2.6908 | 2.6908 | 2.7355 | 2.6808 | 2.6908 | 2.6908 | Guide minimum 1.0 |
| Neutral axis from cavity side, um | 13.3328 | 13.4126 | 13.3328 | 13.3328 | 13.3328 | 13.3328 |   |
| Stiffness D of silicon and films, N.m x1e-4 | 2.284 | 2.3263 | 2.284 | 2.284 | 2.284 | 2.284 |   |
| Film force / buckling force | 0.1293 | 0.1269 | 0.1293 | 0.1293 | 0.125 | 0.1293 | 1.0 would be buckled |
| Trip at 23 C across the diaphragm, Pa | 3461.77 | 3534.96 | 3520.05 | 3448.74 | 3478.48 | 3458.97 | 64 D g / a^4, with stretch and film-stress terms |
| Shift from design, mm of water | 0 | 7.4823 | 5.9574 | -1.3314 | 1.7084 | -0.2854 |   |
| Drawn diameter that needs no slot adjustment |   |   |   |   |   |   |   |
| Trip wanted at 23 C across the diaphragm, Pa | 3449.23 |   | Head over the port, less the gel column, plus the shift from mid water temperature to the test room |   |   |   |   |
| Ideal drawn diameter, um | 3543 |   | Round to the 10 um grid. Compare with the drawn value on Inputs |   |   |   |   |
| K | 39343303924822600 |   | Helper: trip = K/a^4 + K c/a^2 |   |   |   |   |
| c | -0 |   |   |   |   |   |   |
| Largest drawn diameter that fits the cell, um | 3850 |   | 5.00 cell, less saw street, two bond frames and the pad shelf |   |   |   |   |
| Die-to-die spread before setting |   |   |   |   |   |   |   |
| Spread of trip level, 1 sigma, mm | 9.9613 |   | Thickness, depth, contacts, film stress, edge, and scatter left in the Rev A fit |   |   |   |   |
| Die that fall inside the slot | 0.9536 |   | Those outside are rejected at test |   |   |   |   |
| Nodes outside +/-15 mm if all were fitted at one setting | 0.1353 |   | Die spread only, before bracket and temperature. Why W-2 goes |   |   |   |   |
| Temperature slope of trip, Pa/C | 2.9593 |   | Rev A RTV slope carried over as an in-plane force |   |   |   |   |
| M-2  Contact resistance |   |   |   |   |   |   |   |
| Force area pi a^2/4, mm2 | 2.4717 |   | Centre support of a clamped plate. Finite-element check gives 2 % more |   |   |   |   |
| Contact force after the extra rise, uN | 362.698 |   |   |   |   |   |   |
| Worst-set resistance at that force, ohm | 2.5218 |   | Log interpolation of TN-118, worst of 40 sets |   |   |   |   |
| Extra rise needed to reach the limit, mm | 7.5463 |   |   |   |   |   |   |
| M-3 and M-4  Overload, sticking and stress |   |   |   |   |   |   |   |
| Pressure on the diaphragm under 6 m of water, kPa | 57.6259 |   | The 60 kPa leak check is the higher of the two, so it is used below |   |   |   |   |
| Contact force if the floor did not help, mN | 139.746 |   | Upper bound |   |   |   |   |
| Contact force with the diaphragm resting on the floor, mN | 42.889 |   | 4 pi sqrt(D s p): plate lying on the floor, held up on the contact. Finite-element check within 2 % |   |   |   |   |
| Pull-off after that, mean, mN | 0.3264 |   | TN-118, selected metal |   |   |   |   |
| Pull-off after that, highest, mN | 0.4163 |   | TN-118, highest of 24 sets |   |   |   |   |
| Fall before reopening, typical, mm | 13.4977 |   |   |   |   |   |   |
| Fall before reopening, worst, mm | 18.7298 |   | Includes the water changing temperature during the event |   |   |   |   |
| Same, using the upper-bound force, mm | 31.3729 |   | If the floor gave no support at all |   |   |   |   |
| Stress at the diaphragm edge, upper bound, MPa | 115.999 |   | Clamped plate propped at the centre, no floor |   |   |   |   |
| Radius of diaphragm held off the floor, um | 674.586 |   |   |   |   |   |   |
| Stress at the contact, MPa | 116.503 |   | Contact set taken as 30 um radius. Ignores the relief from the pressure, so high |   |   |   |   |
| Highest stress, MPa | 116.503 |   |   |   |   |   |   |
| Finite-element check (solved outside the workbook, does not move with inputs): at 60 kPa contact force 43.6 mN, highest stress 77 MPa; Rev A part A2-07 at 50 kPa 37 mN. |   |   |   |   |   |   |   |

**Sheet: Level M-1**

| M-1  Alarm level |   |   |   |
|---|---|---|---|
| How the setting on each housing is worked out, and what is left over after it. |   |   |   |
| Nominal switch |   |   |   |
| Water density, mid range, kg/m3 | 998.128 |   | Mean of the values at the two temperature limits |
| Trip at 23 C across the diaphragm, kPa | 3.4618 |   | Switch sheet |
| Trip at 23 C read at the port face, kPa | 3.6709 |   | What the pressure pot reads, gauge zeroed at the port face, housing upright |
| Alarm level at mid-slot, mid water temperature, mm | 461.282 |   |   |
| Slot setting for a nominal part, mm | -1.2816 |   | Near zero means the slot is used evenly both ways |
| Setting number to laser on the housing |   |   |   |
| Setting = A - B x closing pressure (kPa).  A | 373.966 |   | Round to a whole millimetre. Plus is up the scale |
| B | 102.222 |   |   |
| Closing pressure for +20, kPa | 3.4627 |   | Reject below this |
| Closing pressure for -20, kPa | 3.854 |   | Reject above this |
| Try one: closing pressure read, kPa | 3.71 |   |   |
| Laser this number | -5 |   |   |
| What is left after setting, limits in mm |   |   |   |
| Cause | +/- mm | Share | Basis |
| Bracket pin height | 5 | 0.3515 | JFI-D-2208, 150 +/-5 |
| Pressure pot gauge | 3.0667 | 0.2156 | +/-0.03 kPa, B. Baker |
| Water 5 to 28 C, effect on the die | 3.7292 | 0.2621 | Highest of six RTV parts. Centred by the setting formula |
| Room 22 to 24 C at test | 0.3025 | 0.0213 |   |
| Setting rounded to a whole mm | 0.5 | 0.0351 |   |
| Lining up the 1 mm scale | 0.5 | 0.0351 | Half a division |
| Water density 5 to 28 C | 0.6946 | 0.0488 | Fresh-water values |
| Repeatability, including after a flood | 0.3067 | 0.0216 | A2-03 and A2-07 retested on 31 March within 0.003 kPa |
| Vent: air in the tube warmer or colder than the manhole | 0.1266 | 0.0089 | Vent sheet |
| All at their limits together, same direction | 14.2263 |   |   |
| Root sum of squares | 7.0353 |   |   |
| Limit | 15 |   |   |
| Not in the table: suction or ram pressure from water moving past the port. Nothing in the files measures it. For scale, in mm of water: |   |   |   |
| Water speed at the port, m/s | 0.3 | 0.5 | 1 |
| Velocity head v^2/2g, mm | 4.5914 | 12.7538 | 51.0152 |

**Sheet: Loop M-5**

| M-5  Wake line current and the node budget |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Chosen pull-up |   |   |   |   |   |   |
| Loop current, switch closed, uA | 2 |   |   |   |   |   |
| Line voltage, switch open, worst case, V | 2.7458 |   | Input leakage and cable insulation both at their limits |   |   |   |
| Input needs at least, V | 2.52 |   | Below this the node reads closed |   |   |   |
| Loop current, switch open, uA | 0.4746 |   | Rev 7 of the budget leaves this out |   |   |   |
| Closed fraction, worst site | 0.1783 |   | Site summary |   |   |   |
| Average loop current, uA | 0.7465 |   | Limit 1.0 |   |   |   |
| Insulation could fall to, Mohm | 6.3 |   | Before a wet cable reads as an alarm |   |   |   |
| Closed fraction could rise to | 0.3444 |   | Before the 1.0 uA limit |   |   |   |
| Other values |   |   |   |   |   |   |
| Pull-up, ohm | Closed, uA | Open, uA | Average, uA | Open line, V | M-5 met | Reads open |
| 100000 | 36 | 0.5545 | 6.8735 | 3.5446 | no | yes |
| 1000000 | 3.6 | 0.5091 | 1.0601 | 3.0909 | no | yes |
| 1200000 | 3 | 0.5 | 0.9457 | 3 | yes | yes |
| 1500000 | 2.4 | 0.487 | 0.828 | 2.8696 | yes | yes |
| 1800000 | 2 | 0.4746 | 0.7465 | 2.7458 | yes | yes |
| 2000000 | 1.8 | 0.4667 | 0.7044 | 2.6667 | yes | yes |
| 2200000 | 1.6364 | 0.459 | 0.6689 | 2.5902 | yes | yes |
| 2400000 | 1.5 | 0.4516 | 0.6385 | 2.5161 | yes | no |
| Node budget, rev 7 with the switch line corrected, uA |   |   |   |   |   |   |
| MCU sleep | 1.9 |   |   |   |   |   |
| RTC | 0.3 |   |   |   |   |   |
| Supervisor | 0.6 |   |   |   |   |   |
| Battery sense divider | 0.4 |   |   |   |   |   |
| Daily heartbeat, LTE-M | 16.6667 |   |   |   |   |   |
| Event messages, LTE-M (0.25 a day) | 8.3333 |   |   |   |   |   |
| Switch loop | 0.7465 |   |   |   |   |   |
| Reserve | 1.5 |   |   |   |   |   |
| Total | 30.4465 |   |   |   |   |   |
| Available: 1.35 Ah over 5 years | 30.8219 |   |   |   |   |   |
| Margin | 0.3754 |   |   |   |   |   |

**Sheet: Options**

| Every layer option and depth, each at its own best diameter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All live. Uses the metal, lot and installation on Inputs. SOI10 and SOI50 use nominal thickness and L2611 film stress. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Layer | Depth, um | Device layer, um | 1 sigma, um | Gap, um | D, N.m x1e-4 | K | c | Ideal drawn dia, um | Dia on grid, um | Fits 5 mm cell | Film / buckling | Spread 1 sigma, mm | Inside slot | Temp, Pa/C | M-1 sum, mm |
| SOI10 | 2 | 10 | 0.1667 | 1.1908 | 0.1553 | 1185881925306840 | -0 | 1392.28 | 1390 | yes | 0.2951 | 27.6931 | 0.5298 | 8.4351 | 21.6866 |
| SOI10 | 2.5 | 10 | 0.1667 | 1.6908 | 0.1553 | 1695583804446556 | -0 | 1497.69 | 1500 | yes | 0.3433 | 27.8038 | 0.5281 | 10.2934 | 24.2183 |
| SOI10 | 3 | 10 | 0.1667 | 2.1908 | 0.1553 | 2217526589059780 | -0 | 1579.68 | 1580 | yes | 0.3807 | 28.8148 | 0.5124 | 12.0274 | 26.5808 |
| SOI10 | 3.5 | 10 | 0.1667 | 2.6908 | 0.1553 | 2755330182848350 | -0 | 1648.04 | 1650 | yes | 0.415 | 30.2648 | 0.4913 | 13.5514 | 28.6571 |
| SOI10 | 4 | 10 | 0.1667 | 3.1908 | 0.1553 | 3312614489514085 | -0 | 1707.76 | 1710 | yes | 0.4456 | 31.8798 | 0.4696 | 14.9666 | 30.5853 |
| SOI10 | 4.5 | 10 | 0.1667 | 3.6908 | 0.1553 | 3892999412758830 | -0 | 1761.71 | 1760 | yes | 0.4719 | 33.4989 | 0.4495 | 16.3466 | 32.4653 |
| SOI10 | 5 | 10 | 0.1667 | 4.1908 | 0.1553 | 4500104856284416 | -0 | 1811.74 | 1810 | yes | 0.499 | 35.4084 | 0.4278 | 17.5542 | 34.1106 |
| SOI25 | 2 | 25.4096 | 0.1595 | 1.1908 | 2.284 | 17334796748614700 | -0 | 2919.86 | 2920 | yes | 0.088 | 15.287 | 0.8092 | 1.9229 | 12.8143 |
| SOI25 | 2.5 | 25.4096 | 0.1595 | 1.6908 | 2.284 | 24640342430365900 | -0 | 3174.37 | 3170 | yes | 0.1037 | 12.0041 | 0.9043 | 2.3177 | 13.3521 |
| SOI25 | 3 | 25.4096 | 0.1595 | 2.1908 | 2.284 | 31973763683546000 | -0 | 3375.29 | 3380 | yes | 0.1179 | 10.4754 | 0.9438 | 2.6423 | 13.7944 |
| SOI25 | 3.5 | 25.4096 | 0.1595 | 2.6908 | 2.284 | 39343303924822600 | -0 | 3543.02 | 3540 | yes | 0.1293 | 9.6682 | 0.9614 | 2.9593 | 14.2263 |
| SOI25 | 4 | 25.4096 | 0.1595 | 3.1908 | 2.284 | 46757206570863100 | -0 | 3688.01 | 3690 | yes | 0.1404 | 9.2269 | 0.9698 | 3.2303 | 14.5955 |
| SOI25 | 4.5 | 25.4096 | 0.1595 | 3.6908 | 2.284 | 54223715038335300 | -0 | 3816.43 | 3820 | yes | 0.1505 | 8.9782 | 0.9741 | 3.487 | 14.9452 |
| SOI25 | 5 | 25.4096 | 0.1595 | 4.1908 | 2.284 | 61751072743906600 | -0 | 3932.21 | 3930 | no | 0.1592 | 8.8367 | 0.9764 | 3.7413 | 15.2916 |
| SOI50 | 2 | 50 | 0.3333 | 1.1908 | 16.7965 | 1.27377102729462e+17 | -0 | 4885.8 | 4890 | no | 0.0335 | 15.2558 | 0.8101 | 0.6872 | 11.1307 |
| SOI50 | 2.5 | 50 | 0.3333 | 1.6908 | 16.7965 | 1.80912787888588e+17 | -0 | 5325.44 | 5330 | no | 0.0398 | 11.9014 | 0.9071 | 0.8215 | 11.3137 |
| SOI50 | 3 | 50 | 0.3333 | 2.1908 | 16.7965 | 2.34501414769256e+17 | -0 | 5674.58 | 5670 | no | 0.045 | 10.2815 | 0.9483 | 0.9408 | 11.4762 |
| SOI50 | 3.5 | 50 | 0.3333 | 2.6908 | 16.7965 | 2.88158639397421e+17 | -0 | 5967.25 | 5970 | no | 0.0499 | 9.3884 | 0.9669 | 1.0424 | 11.6147 |
| SOI50 | 4 | 50 | 0.3333 | 3.1908 | 16.7965 | 3.41900117799037e+17 | -0 | 6220.92 | 6220 | no | 0.0542 | 8.8516 | 0.9761 | 1.1389 | 11.7461 |
| SOI50 | 4.5 | 50 | 0.3333 | 3.6908 | 16.7965 | 3.95741506000057e+17 | -0 | 6445.87 | 6450 | no | 0.0582 | 8.5114 | 0.9812 | 1.2252 | 11.8637 |
| SOI50 | 5 | 50 | 0.3333 | 4.1908 | 16.7965 | 4.49698460026436e+17 | -0 | 6648.69 | 6650 | no | 0.0619 | 8.2856 | 0.9842 | 1.3088 | 11.9777 |
| "Inside slot" assumes the diameter is dead centre. The Switch sheet uses the real 10 um grid diameter and a full recalculation for the spread, so it can differ by a point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Vent**

| Vent line |   |   |   |
|---|---|---|---|
| Checks that a thin tube is enough, and that damp does not build up in the housing. |   |   |   |
| Item | Value | Unit | Basis |
| Tube bore | 2 | mm | Chosen |
| Tube length, longest site | 6 | m | HB-140, see table below |
| Housing air volume | 190 | cc | JFI-D-2208 |
| Vent cap flow | 100 | cc/min at 7 kPa | Assumed, small for a membrane vent plug. Check against the part bought |
| Time constant, tube | 0.5157 | s | Laminar flow into the housing volume |
| Time constant, vent cap | 7.8756 | s |   |
| Reference lag if air pressure moves 5 hPa in an hour | 1.1655 | Pa | 10 Pa is 1 mm of water |
| Reference lag if the cap is 99 % blocked | 10.9456 | mm of water | Why the cap must be looked at after a flood |
| Temperature difference, tube air to manhole air | 5 | C | Assumed |
| Error from that | 0.1266 | mm of water | Air column in the tube against the same height of manhole air |
| Air exchanged each day, share of volume | 0.03 |   | Daily swings of air pressure and water temperature. High for these sites |
| Water carried in by that, five years | 0.2809 | g | Saturated air at 28 C, 27 g/m3 |
| Water carried in by diffusion, five years | 0.0955 | g | Shortest tube, 3.5 m, dry at the housing end |
| Silica gel needed at 20 % uptake | 1.882 | g | Fit a 5 g bag in the housing. No service needed |
| Vent end, 100 mm below the rim |   |   |   |
| Site | Height above invert, m |   | Head on the cap with 6 m over the invert |
| HB-112 | 3.25 |   | 26.9023 |
| HB-127 | 4.6 |   | 13.6957 |
| HB-140 | 5.5 |   | 4.8913 |
| Specify the vent cap to hold back water at 60 kPa. Highest flood on record is 5.1 m at HB-140, 0.4 m below the vent there. |   |   |   |

**Sheet: Site summary**

| What the pilot logs say |   |   |   |   |
|---|---|---|---|---|
| 10 November 2025 to 29 March 2026, every 15 minutes, 13,440 readings a site. |   |   |   |   |
|   | HB-112 | HB-127 | HB-140 | Note |
| Time the water was at or over 460 mm | 0.0044 | 0.0335 | 0.1711 |   |
| Time Rev A said closed | 0.845 | 0.901 | 0.9626 |   |
| Days Rev A was closed with the water under 460 | 117.688 | 121.448 | 110.823 | Of 140 |
| Share of the time over 460 that Rev A was closed | 1 | 1 | 1 | It never missed a real one |
| Replay: readings where the Rev A model agrees with the log | 0.997 | 0.9991 | 0.998 | Sealed air, low trip and growing gold pull-off, one seal pressure for all three |
| False water from the sealed housing, highest, mm | 625.226 | 640.445 | 639.877 | Outside air pressure minus trapped air pressure |
| Rev B replay: closed fraction | 0.0045 | 0.0363 | 0.1783 | Alarm on Inputs, worst-case reopening |
| Rev B replay: closings | 1 | 11 | 23 | Busiest site stays under the 0.25 a day in the budget |
| Rev B replay: closings a day | 0.0071 | 0.0786 | 0.1643 |   |
| Highest closed fraction, used in Loop M-5 | 0.1783 |   |   |   |
| False water from the sealed housing, average, mm | 279.487 | 283.495 | 283.412 |   |
| Rev A replay: closed fraction | 0.8474 | 0.9019 | 0.9611 | Moves with the two Rev A switches on Inputs |
| pasted: sealed, contacts that never stick | 0.8269 | 0.875 | 0.9468 | Curing the sticking alone would have fixed almost nothing |
| pasted: vented, nothing else changed | 0.015 | 0.0737 | 0.3049 | The vent does most of the work. The rest is the low trip and the gold |
| 9999 readings use the ladder height. Lost echoes (-1) hold the last good level. |   |   |   |   |

**Sheet: Rev A bench**

| Rev A bench results against the same model used for Rev B |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 parts from SW-100\_RevA\_bench\_results.xlsx. Film stress and thickness from lot L2537. Blue = source data. |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured / model |   |   |   |   |   |   |   |   | Group | Parts | Mean | 1 sigma |
| Film force L2537, N/m |   |   |   | -135.798 |   |   |   |   | A1, 2700 um | 24 | 0.9978 | 0.0043 |
| Mean hysteresis A1 / A2, kPa |   |   |   | 0.413 | 0.168 |   |   |   | A2, 3540 um | 24 | 0.9948 | 0.0049 |
| Trip the old method gives (E 169, v 0.28, no films), A2, kPa |   |   |   |   |   |   |   |   | 3.4253 | Design value on the bench sheet is 3.43 |   |   |
| Serial | Wafer | Drawn dia, um | Device layer, um | Cavity depth, um | Trip, kPa | Reset, kPa | Neutral axis, um | Stiffness D, N.m x1e-4 | Trip no film stress, kPa | Trip, model, kPa | Measured / model | Note |
| A1-01 | W02 | 2700 | 24.78 | 3.07 | 8.445 | 7.998 | 13.0195 | 2.1228 | 9.2134 | 8.4804 | 0.9958 |   |
| A1-02 | W02 | 2700 | 25.09 | 3.01 | 8.553 | 8.132 | 13.1746 | 2.2015 | 9.2994 | 8.5858 | 0.9962 |   |
| A1-03 | W02 | 2700 | 24.51 | 2.99 | 7.898 | 7.458 | 12.8845 | 2.0559 | 8.6066 | 7.8995 | 0.9998 |   |
| A1-04 | W03 | 2700 | 24.87 | 3 | 8.335 | 7.854 | 13.0645 | 2.1455 | 9.022 | 8.3117 | 1.0028 |   |
| A1-05 | W01 | 2700 | 24.8 | 3.08 | 8.539 | 8.153 | 13.0295 | 2.1278 | 9.2761 | 8.5399 | 0.9999 |   |
| A1-06 | W05 | 2700 | 24.93 | 3.03 | 8.469 | 8.056 | 13.0945 | 2.1606 | 9.2105 | 8.4905 | 0.9975 |   |
| A1-07 | W06 | 2700 | 24.88 | 3.04 | 8.526 | 8.146 | 13.0695 | 2.148 | 9.1981 | 8.4749 | 1.006 |   |
| A1-08 | W03 | 2700 | 24.81 | 3.02 | 8.232 | 7.912 | 13.0345 | 2.1303 | 9.0407 | 8.3239 | 0.989 |   |
| A1-09 | W02 | 2700 | 24.71 | 3.03 | 8.253 | 7.81 | 12.9845 | 2.1053 | 8.9753 | 8.2553 | 0.9997 |   |
| A1-10 | W05 | 2700 | 24.76 | 3.12 | 8.652 | 8.263 | 13.0095 | 2.1178 | 9.3959 | 8.6468 | 1.0006 |   |
| A1-11 | W06 | 2700 | 25.05 | 3.06 | 8.735 | 8.356 | 13.1546 | 2.1912 | 9.4672 | 8.7375 | 0.9997 |   |
| A1-12 | W04 | 2700 | 24.95 | 3.04 | 8.512 | 8.087 | 13.1045 | 2.1657 | 9.2739 | 8.5506 | 0.9955 |   |
| A1-13 | W04 | 2700 | 24.97 | 3.01 | 8.465 | 8.075 | 13.1146 | 2.1708 | 9.1701 | 8.4565 | 1.001 |   |
| A1-14 | W02 | 2700 | 24.84 | 3 | 8.266 | 7.875 | 13.0495 | 2.1379 | 8.9903 | 8.2799 | 0.9983 |   |
| A1-15 | W01 | 2700 | 25.05 | 2.98 | 8.403 | 7.971 | 13.1546 | 2.1912 | 9.1296 | 8.4257 | 0.9973 |   |
| A1-16 | W02 | 2700 | 24.63 | 3.07 | 8.356 | 7.956 | 12.9445 | 2.0854 | 9.0516 | 8.3186 | 1.0045 |   |
| A1-17 | W05 | 2700 | 24.61 | 2.98 | 7.914 | 7.548 | 12.9345 | 2.0805 | 8.6694 | 7.9655 | 0.9935 |   |
| A1-18 | W03 | 2700 | 24.95 | 3 | 8.342 | 7.927 | 13.1045 | 2.1657 | 9.107 | 8.3966 | 0.9935 |   |
| A1-19 | W05 | 2700 | 24.99 | 2.95 | 8.192 | 7.783 | 13.1246 | 2.1759 | 8.9402 | 8.246 | 0.9935 | chip on saw edge, leak OK |
| A1-20 | W06 | 2700 | 24.48 | 3.08 | 8.212 | 7.754 | 12.8695 | 2.0485 | 8.9312 | 8.195 | 1.0021 |   |
| A1-21 | W04 | 2700 | 24.67 | 3.11 | 8.468 | 8.02 | 12.9645 | 2.0954 | 9.2562 | 8.5103 | 0.995 |   |
| A1-22 | W01 | 2700 | 24.81 | 2.99 | 8.215 | 7.788 | 13.0345 | 2.1303 | 8.9176 | 8.2105 | 1.0006 |   |
| A1-23 | W05 | 2700 | 24.45 | 3.03 | 7.893 | 7.501 | 12.8545 | 2.0412 | 8.7026 | 7.9826 | 0.9888 |   |
| A1-24 | W05 | 2700 | 24.52 | 3.04 | 8.062 | 7.603 | 12.8895 | 2.0583 | 8.8151 | 8.0919 | 0.9963 |   |
| A2-01 | W04 | 3540 | 25.16 | 3.01 | 2.739 | 2.555 | 13.2096 | 2.2195 | 3.1816 | 2.7659 | 0.9903 |   |
| A2-02 | W05 | 3540 | 24.72 | 3.05 | 2.642 | 2.478 | 12.9895 | 2.1078 | 3.077 | 2.6538 | 0.9955 |   |
| A2-03 | W05 | 3540 | 24.66 | 2.98 | 2.527 | 2.343 | 12.9595 | 2.0929 | 2.9595 | 2.5495 | 0.9912 |   |
| A2-04 | W03 | 3540 | 25.2 | 2.98 | 2.721 | 2.537 | 13.2296 | 2.2299 | 3.1527 | 2.7426 | 0.9921 |   |
| A2-05 | W01 | 3540 | 24.8 | 3.05 | 2.66 | 2.456 | 13.0295 | 2.1278 | 3.1062 | 2.683 | 0.9914 |   |
| A2-06 | W04 | 3540 | 24.79 | 3 | 2.611 | 2.434 | 13.0245 | 2.1253 | 3.0331 | 2.6192 | 0.9969 |   |
| A2-07 | W02 | 3540 | 24.81 | 3.05 | 2.697 | 2.554 | 13.0345 | 2.1303 | 3.1098 | 2.6866 | 1.0039 |   |
| A2-08 | W05 | 3540 | 25.08 | 3.09 | 2.837 | 2.676 | 13.1696 | 2.1989 | 3.2672 | 2.8364 | 1.0002 |   |
| A2-09 | W04 | 3540 | 24.81 | 3.03 | 2.639 | 2.485 | 13.0345 | 2.1303 | 3.082 | 2.6625 | 0.9912 |   |
| A2-10 | W04 | 3540 | 25.01 | 3.05 | 2.753 | 2.572 | 13.1346 | 2.181 | 3.1836 | 2.7604 | 0.9973 |   |
| A2-11 | W01 | 3540 | 24.92 | 3.05 | 2.702 | 2.534 | 13.0895 | 2.1581 | 3.1503 | 2.727 | 0.9908 | cap weeping, repeated 14-Oct |
| A2-12 | W05 | 3540 | 25.01 | 3.09 | 2.773 | 2.583 | 13.1346 | 2.181 | 3.2406 | 2.8099 | 0.9869 |   |
| A2-13 | W02 | 3540 | 25.02 | 3.06 | 2.753 | 2.562 | 13.1396 | 2.1836 | 3.2016 | 2.7765 | 0.9915 |   |
| A2-14 | W03 | 3540 | 25.09 | 2.98 | 2.691 | 2.549 | 13.1746 | 2.2015 | 3.1127 | 2.7026 | 0.9957 |   |
| A2-15 | W05 | 3540 | 24.61 | 3.03 | 2.589 | 2.449 | 12.9345 | 2.0805 | 3.01 | 2.5906 | 0.9994 |   |
| A2-16 | W04 | 3540 | 24.56 | 3.12 | 2.671 | 2.507 | 12.9095 | 2.0681 | 3.114 | 2.6776 | 0.9975 |   |
| A2-17 | W03 | 3540 | 24.94 | 2.99 | 2.664 | 2.515 | 13.0995 | 2.1632 | 3.0728 | 2.6609 | 1.0012 |   |
| A2-18 | W05 | 3540 | 25.04 | 2.96 | 2.668 | 2.514 | 13.1496 | 2.1887 | 3.066 | 2.6597 | 1.0031 |   |
| A2-19 | W05 | 3540 | 24.76 | 3.03 | 2.646 | 2.494 | 13.0095 | 2.1178 | 3.0639 | 2.6444 | 1.0006 |   |
| A2-20 | W02 | 3540 | 24.87 | 3.13 | 2.793 | 2.629 | 13.0645 | 2.1455 | 3.2441 | 2.8059 | 0.9954 |   |
| A2-21 | W01 | 3540 | 25.01 | 3 | 2.675 | 2.477 | 13.1346 | 2.181 | 3.1123 | 2.6985 | 0.9913 |   |
| A2-22 | W03 | 3540 | 24.78 | 3.03 | 2.625 | 2.452 | 13.0195 | 2.1228 | 3.0711 | 2.6517 | 0.9899 |   |
| A2-23 | W01 | 3540 | 24.78 | 3.01 | 2.615 | 2.451 | 13.0195 | 2.1228 | 3.0434 | 2.6277 | 0.9952 |   |
| A2-24 | W02 | 3540 | 25.06 | 3.09 | 2.792 | 2.646 | 13.1596 | 2.1938 | 3.2596 | 2.8288 | 0.987 |   |
| Trip against temperature, kPa gauge, vented fixture |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Attach | 5 C | 14 C | 23 C | 30 C | Slope, Pa/C |   |   |   |   |   |   |
|   |   | 5 | 14 | 23 | 30 |   |   |   |   |   |   |   |
| A2-02 | RTV | 2.598 | 2.622 | 2.642 | 2.658 | 2.3842 |   | RTV mean, Pa/C |   |   | 2.4718 |   |
| A2-05 | RTV | 2.611 | 2.645 | 2.657 | 2.677 | 2.5028 |   | RTV highest / mean |   |   | 1.072 |   |

… (10 more rows in the original file)

**Sheet: TN-118**

| Contact data, TN-118 rev 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from APM\_TN-118\_contact\_options.xlsx. Blue = source data. "unstable" is carried as 1,000,000 ohm below. |   |   |   |   |   |   |   |   |   |   |   |
| Resistance of contact set, ohm |   |   |   |   |   |   |   |   |   |   |   |
| Force, uN | Au med | Au worst | AuNi5 med | AuNi5 worst | Ru med | Ru worst | Force, uN | Worst, selected metal | Force at 10 ohm, uN |   |   |
| 20 | 2.9 | 38 | unstable | unstable | unstable | unstable | 20 | 1000000 | 0 |   |   |
| 50 | 1.1 | 4.6 | 31 | unstable | unstable | unstable | 50 | 1000000 | 0 |   |   |
| 100 | 0.62 | 1.5 | 7.4 | 64 | unstable | unstable | 100 | 64 | 0 |   |   |
| 150 | 0.48 | 0.9 | 3.1 | 17 | 210 | unstable | 150 | 17 | 182.468 |   |   |
| 200 | 0.41 | 0.7 | 1.9 | 7.8 | 88 | unstable | 200 | 7.8 | 0 |   |   |
| 300 | 0.33 | 0.55 | 1.2 | 3.3 | 31 | 420 | 300 | 3.3 | 0 |   |   |
| 500 | 0.27 | 0.41 | 0.8 | 1.6 | 9.5 | 58 | 500 | 1.6 | 0 |   |   |
| 700 | 0.23 | 0.36 | 0.63 | 1.1 | 4.6 | 9.4 | 700 | 1.1 | 0 |   |   |
| 1000 | 0.2 | 0.31 | 0.52 | 0.9 | 3 | 5.7 | 1000 | 0.9 | 0 |   |   |
| 2000 | 0.16 | 0.24 | 0.39 | 0.6 | 1.7 | 2.8 | 2000 | 0.6 | 0 |   |   |
| 10000 | 0.09 | 0.13 | 0.2 | 0.29 | 0.7 | 1.1 | 10000 | 0.29 |   |   |   |
|   |   |   |   |   |   |   | Force for the limit, worst set |   | 182.468 |   |   |
| Pull-off after one loading, mN |   |   |   |   |   |   |   |   |   |   |   |
| Peak, mN | Au mean | Au max | AuNi5 mean | AuNi5 max | Ru mean | Ru max | Peak, mN | Mean, selected | Max, selected | ln peak | ln Au mean |
| 0.3 | 0.095 | 0.12 | 0.034 | 0.043 | 0.0073 | 0.0093 | 0.3 | 0.034 | 0.043 | -1.204 | -2.3539 |
| 1 | 0.2 | 0.26 | 0.059 | 0.074 | 0.012 | 0.015 | 1 | 0.059 | 0.074 | 0 | -1.6094 |
| 3 | 0.38 | 0.49 | 0.098 | 0.12 | 0.019 | 0.024 | 3 | 0.098 | 0.12 | 1.0986 | -0.9676 |
| 10 | 0.77 | 1 | 0.17 | 0.21 | 0.032 | 0.04 | 10 | 0.17 | 0.21 | 2.3026 | -0.2614 |
| 30 | 1.6 | 2 | 0.27 | 0.35 | 0.05 | 0.064 | 30 | 0.27 | 0.35 | 3.4012 | 0.47 |
| 60 | 2.2 | 3 | 0.39 | 0.49 | 0.068 | 0.086 | 60 | 0.39 | 0.49 | 4.0943 | 0.7885 |
| 100 | 3.1 | 4.1 | 0.47 | 0.62 | 0.082 | 0.11 | 100 | 0.47 | 0.62 | 4.6052 | 1.1314 |
| 200 | 5 | 6.1 | 0.68 | 0.85 | 0.11 | 0.14 | 200 | 0.68 | 0.85 | 5.2983 | 1.6094 |
| Power-law fit, gold mean: pull-off = c x peak^n (mN). Used for the Rev A site replay. |   |   |   |   |   |   |   |   |   |   |   |
| n | 0.6031 |   |   |   |   |   |   |   |   |   |   |
| c | 0.1967 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Metrology**

| Alder Point metrology used here |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from APM\_metrology\_extract\_2026-04-09.xlsx. Blue = source data. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device layer thickness, um |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Wafer | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | Mean | Lot statistics |   |
| L2537 | W01 | 24.74 | 25.05 | 24.93 | 24.77 | 25.14 | 24.57 | 24.87 | 25.04 | 24.96 | 24.8967 | L2537 mean, um | 24.8598 |
| L2537 | W02 | 24.73 | 24.49 | 24.96 | 24.75 | 24.72 | 24.65 | 24.79 | 24.92 | 24.74 | 24.75 | L2602 mean, um | 25.12 |
| L2537 | W03 | 25.04 | 24.75 | 24.55 | 25.07 | 25.15 | 24.97 | 24.95 | 25.1 | 24.92 | 24.9444 | L2608 mean, um | 24.7096 |
| L2537 | W04 | 24.89 | 24.59 | 24.64 | 24.91 | 24.9 | 24.95 | 24.53 | 25.04 | 25 | 24.8278 | L2611 mean, um | 25.4096 |
| L2537 | W05 | 24.93 | 24.9 | 24.74 | 24.95 | 25.13 | 24.87 | 24.78 | 24.99 | 24.8 | 24.8989 | L2611 standard deviation over all sites, um | 0.1595 |
| L2537 | W06 | 24.82 | 24.84 | 24.82 | 24.86 | 24.85 | 24.81 | 24.9 | 24.97 | 24.7 | 24.8411 |   |   |
| L2602 | W01 | 25.17 | 25.18 | 25.58 | 25.21 | 25.28 | 25.29 | 25.35 | 25.22 | 25.3 | 25.2867 |   |   |
| L2602 | W02 | 25.09 | 25.01 | 25.1 | 25.3 | 25.33 | 25.13 | 25.36 | 25.27 | 25.12 | 25.19 |   |   |
| L2602 | W03 | 24.84 | 24.94 | 24.94 | 25.21 | 25.15 | 24.84 | 25.03 | 24.93 | 25.25 | 25.0144 |   |   |
| L2602 | W04 | 24.81 | 25.04 | 25.11 | 25.12 | 25.02 | 25.08 | 25.1 | 25.24 | 25.26 | 25.0867 |   |   |
| L2602 | W05 | 25.06 | 25.25 | 25.23 | 24.94 | 24.94 | 25.25 | 24.94 | 25.1 | 25.33 | 25.1156 |   |   |
| L2602 | W06 | 25.16 | 25.18 | 24.61 | 24.85 | 24.97 | 25.2 | 24.99 | 24.86 | 25.42 | 25.0267 |   |   |
| L2608 | W01 | 24.78 | 24.82 | 24.73 | 24.64 | 24.82 | 24.74 | 24.6 | 24.55 | 24.56 | 24.6933 |   |   |
| L2608 | W02 | 24.57 | 24.65 | 24.84 | 24.61 | 24.73 | 24.47 | 24.49 | 24.72 | 24.78 | 24.6511 |   |   |
| L2608 | W03 | 24.89 | 24.8 | 24.68 | 24.93 | 24.91 | 24.87 | 24.81 | 24.78 | 24.87 | 24.8378 |   |   |
| L2608 | W04 | 24.46 | 24.5 | 24.81 | 24.5 | 24.38 | 24.65 | 24.61 | 24.54 | 24.69 | 24.5711 |   |   |
| L2608 | W05 | 24.66 | 24.72 | 25.04 | 24.9 | 24.76 | 24.6 | 24.68 | 24.81 | 24.68 | 24.7611 |   |   |
| L2608 | W06 | 24.84 | 24.7 | 24.78 | 24.51 | 24.61 | 24.97 | 24.5 | 24.9 | 24.88 | 24.7433 |   |   |
| L2611 | W01 | 25.52 | 25.28 | 25.79 | 25.37 | 25.41 | 25.72 | 25.61 | 25.58 | 25.5 | 25.5311 |   |   |
| L2611 | W02 | 25.28 | 25.55 | 25.21 | 25.31 | 25.38 | 25.16 | 25.33 | 25.4 | 25.32 | 25.3267 |   |   |
| L2611 | W03 | 25.3 | 25.45 | 25.15 | 25.38 | 25.45 | 25.4 | 25.66 | 25.11 | 25.25 | 25.35 |   |   |
| L2611 | W04 | 25.4 | 25.38 | 25.47 | 25.48 | 25.46 | 25.39 | 25.42 | 25.74 | 25.3 | 25.4489 |   |   |
| L2611 | W05 | 25.43 | 25.3 | 25.4 | 25.58 | 25.5 | 25.51 | 25.79 | 25.54 | 25.11 | 25.4622 |   |   |
| L2611 | W06 | 25.23 | 25.44 | 25.49 | 25.45 | 25.37 | 25.24 | 25.26 | 25.33 | 25.24 | 25.3389 |   |   |
| Cavity etch depth, um |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Wafer | Target | N | E | S | W | C | Mean error |   |   |   | Depth error, all 90 readings |   |
| L2537 | W01 | 3 | 3.04 | 3.03 | 2.98 | 3.09 | 3.08 | 0.044 |   |   |   | Mean (made minus target), um | 0.0408 |
| L2537 | W02 | 3 | 3.05 | 3.11 | 3.01 | 3.04 | 2.99 | 0.04 |   |   |   | Standard deviation, um | 0.0447 |
| L2537 | W03 | 3 | 2.97 | 3.01 | 3.14 | 3.08 | 2.98 | 0.036 |   |   |   |   |   |
| L2537 | W04 | 3 | 3.02 | 3 | 3.06 | 3.04 | 3.03 | 0.03 |   |   |   |   |   |
| L2537 | W05 | 3 | 3.09 | 2.95 | 3.06 | 3.02 | 3.04 | 0.032 |   |   |   |   |   |
| L2537 | W06 | 3 | 3.07 | 3.07 | 3.08 | 3.03 | 2.99 | 0.048 |   |   |   |   |   |
| L2602 | W01 | 2 | 2.13 | 2.07 | 1.99 | 2.07 | 2.06 | 0.064 |   |   |   |   |   |
| L2602 | W02 | 2 | 2.03 | 2.07 | 2.06 | 2.07 | 2.04 | 0.054 |   |   |   |   |   |
| L2602 | W03 | 4 | 4.07 | 4.02 | 4.05 | 4.04 | 4.04 | 0.044 |   |   |   |   |   |
| L2602 | W04 | 4 | 4.05 | 4.06 | 4.04 | 4 | 3.98 | 0.026 |   |   |   |   |   |
| L2602 | W05 | 5 | 4.96 | 5.03 | 5.02 | 5.02 | 5.05 | 0.016 |   |   |   |   |   |
| L2602 | W06 | 5 | 5.11 | 5.09 | 5.1 | 5.1 | 5.07 | 0.094 |   |   |   |   |   |
| L2608 | W01 | 3 | 3.1 | 3.01 | 3.03 | 3.04 | 2.98 | 0.032 |   |   |   |   |   |
| L2608 | W02 | 3 | 3.07 | 3.05 | 2.99 | 2.98 | 3.13 | 0.044 |   |   |   |   |   |
| L2608 | W03 | 3.5 | 3.51 | 3.46 | 3.52 | 3.55 | 3.49 | 0.006 |   |   |   |   |   |
| L2608 | W04 | 3.5 | 3.51 | 3.54 | 3.48 | 3.53 | 3.55 | 0.022 |   |   |   |   |   |
| L2608 | W05 | 4.5 | 4.52 | 4.63 | 4.49 | 4.62 | 4.64 | 0.08 |   |   |   |   |   |
| L2608 | W06 | 4.5 | 4.52 | 4.51 | 4.5 | 4.48 | 4.6 | 0.022 |   |   |   |   |   |
| Film monitors |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Oxide, um | Oxide, MPa | Nitride, um | Nitride, MPa | N, N/m |   |   |   |   |   |   |   |   |
| L2537 | 0.602 | -299 | 0.2 | 221 | -135.798 |   |   |   |   |   |   |   |   |
| L2602 | 0.597 | -311 | 0.203 | 206 | -143.849 |   |   |   |   |   |   |   |   |
| L2608 | 0.604 | -292 | 0.198 | 231 | -130.63 |   |   |   |   |   |   |   |   |
| L2611 | 0.601 | -304 | 0.199 | 226 | -137.73 |   |   |   |   |   |   |   |   |
| N is the net in-plane film force. Negative is compressive: it softens the diaphragm. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: HB-112**

| HB-112, Rev A A2-03, 15-minute log with replay |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev A trip at 23 C, kPa |   |   | 2.527 | Force area, mm2 |   | 2.4717 | Slope, kPa/C | 0.0025 |   |
| F to J are formulas. G: sealed housing, pressure across the Rev A diaphragm. H: highest G so far. I: Rev A with gold sticking that grows with H. J: Rev B at the alarm level on Inputs, worst reopening. |   |   |   |   |   |   |   |   |   |
| Time, EST | Level raw, mm | Water, C | Air, hPa | Switch logged | Level used, mm | Across Rev A, kPa | Peak so far, kPa | Rev A replay | Rev B |
| 2025-11-10 | 179 | 18.3 | 1019.2 | 0 | 179 | 2.2198 | 3.7905 | 0 | 0 |
| 2025-11-10 00:15 | 177 | 18.2 | 1019.3 | 0 | 177 | 2.2447 | 3.7905 | 0 | 0 |
| 2025-11-10 00:30 | 181 | 18.1 | 1019.4 | 0 | 181 | 2.3283 | 3.7905 | 0 | 0 |
| 2025-11-10 00:45 | 174 | 18 | 1019.2 | 0 | 174 | 2.2742 | 3.7905 | 0 | 0 |
| 2025-11-10 01:00 | 172 | 18 | 1019.2 | 0 | 172 | 2.2547 | 3.7905 | 0 | 0 |
| 2025-11-10 01:15 | 170 | 18.1 | 1019.4 | 0 | 170 | 2.2207 | 3.7905 | 0 | 0 |
| 2025-11-10 01:30 | 170 | 18 | 1019.5 | 0 | 170 | 2.2651 | 3.7905 | 0 | 0 |
| 2025-11-10 01:45 | 169 | 18.1 | 1019.6 | 0 | 169 | 2.2309 | 3.7905 | 0 | 0 |
| 2025-11-10 02:00 | 164 | 18.1 | 1019.3 | 0 | 164 | 2.152 | 3.7905 | 0 | 0 |
| 2025-11-10 02:15 | 163 | 18.1 | 1019.5 | 0 | 163 | 2.1622 | 3.7905 | 0 | 0 |
| 2025-11-10 02:30 | 154 | 18.2 | 1019.6 | 0 | 154 | 2.0497 | 3.7905 | 0 | 0 |
| 2025-11-10 02:45 | 156 | 18.2 | 1019.7 | 0 | 156 | 2.0793 | 3.7905 | 0 | 0 |
| 2025-11-10 03:00 | 160 | 18.1 | 1019.7 | 0 | 160 | 2.1528 | 3.7905 | 0 | 0 |
| 2025-11-10 03:15 | 153 | 18 | 1019.8 | 0 | 153 | 2.1288 | 3.7905 | 0 | 0 |
| 2025-11-10 03:30 | 152 | 18.1 | 1019.7 | 0 | 152 | 2.0746 | 3.7905 | 0 | 0 |
| 2025-11-10 03:45 | 162 | 18 | 1019.4 | 0 | 162 | 2.1768 | 3.7905 | 0 | 0 |
| 2025-11-10 04:00 | 160 | 18 | 1019.9 | 0 | 160 | 2.2073 | 3.7905 | 0 | 0 |
| 2025-11-10 04:15 | 168 | 18 | 1019.8 | 0 | 168 | 2.2755 | 3.7905 | 0 | 0 |
| 2025-11-10 04:30 | 165 | 18.1 | 1019.9 | 0 | 165 | 2.2217 | 3.7905 | 0 | 0 |
| 2025-11-10 04:45 | 177 | 18 | 1019.7 | 0 | 177 | 2.3536 | 3.7905 | 0 | 0 |
| 2025-11-10 05:00 | 173 | 18.1 | 1019.9 | 0 | 173 | 2.3 | 3.7905 | 0 | 0 |
| 2025-11-10 05:15 | 179 | 17.9 | 1019.8 | 0 | 179 | 2.4176 | 3.7905 | 0 | 0 |
| 2025-11-10 05:30 | 188 | 18.1 | 1019.8 | 0 | 188 | 2.4367 | 3.7905 | 0 | 0 |
| 2025-11-10 05:45 | 191 | 18 | 1020.1 | 0 | 191 | 2.5305 | 3.7905 | 1 | 0 |
| 2025-11-10 06:00 | 200 | 18 | 1019.9 | 1 | 200 | 2.5986 | 3.7905 | 1 | 0 |
| 2025-11-10 06:15 | 207 | 17.9 | 1019.6 | 1 | 207 | 2.6715 | 3.7905 | 1 | 0 |
| 2025-11-10 06:30 | 212 | 18 | 1019.7 | 1 | 212 | 2.696 | 3.7905 | 1 | 0 |
| 2025-11-10 06:45 | 216 | 18.1 | 1019.8 | 1 | 216 | 2.7106 | 3.7905 | 1 | 0 |
| 2025-11-10 07:00 | 223 | 18.1 | 1019.5 | 1 | 223 | 2.7491 | 3.7905 | 1 | 0 |
| 2025-11-10 07:15 | 229 | 18 | 1019.8 | 1 | 229 | 2.8723 | 3.7905 | 1 | 0 |
| 2025-11-10 07:30 | 234 | 18 | 1019.5 | 1 | 234 | 2.8912 | 3.7905 | 1 | 0 |
| 2025-11-10 07:45 | 241 | 17.9 | 1019.1 | 1 | 241 | 2.9541 | 3.7905 | 1 | 0 |
| 2025-11-10 08:00 | 232 | 17.9 | 1019.4 | 1 | 232 | 2.8961 | 3.7905 | 1 | 0 |
| 2025-11-10 08:15 | 242 | 17.7 | 1019.1 | 1 | 242 | 3.0328 | 3.7905 | 1 | 0 |
| 2025-11-10 08:30 | 245 | 17.8 | 1019.2 | 1 | 245 | 3.0377 | 3.7905 | 1 | 0 |
| 2025-11-10 08:45 | 241 | 17.7 | 1019 | 1 | 241 | 3.013 | 3.7905 | 1 | 0 |
| 2025-11-10 09:00 | 242 | 17.9 | 1019.1 | 1 | 242 | 2.9639 | 3.7905 | 1 | 0 |
| 2025-11-10 09:15 | 237 | 17.9 | 1019 | 1 | 237 | 2.905 | 3.7905 | 1 | 0 |
| 2025-11-10 09:30 | 238 | 17.9 | 1019 | 1 | 238 | 2.9147 | 3.7905 | 1 | 0 |
| 2025-11-10 09:45 | 228 | 17.8 | 1018.8 | 1 | 228 | 2.8314 | 3.7905 | 1 | 0 |
| 2025-11-10 10:00 | 236 | 17.7 | 1018.7 | 1 | 236 | 2.9341 | 3.7905 | 1 | 0 |
| 2025-11-10 10:15 | 222 | 17.6 | 1018.7 | 1 | 222 | 2.8316 | 3.7905 | 1 | 0 |
| 2025-11-10 10:30 | 218 | 17.7 | 1018.6 | 1 | 218 | 2.748 | 3.7905 | 1 | 0 |
| 2025-11-10 10:45 | 210 | 17.8 | 1018.7 | 1 | 210 | 2.6453 | 3.7905 | 1 | 0 |
| 2025-11-10 11:00 | 214 | 17.8 | 1018.6 | 1 | 214 | 2.6744 | 3.7905 | 1 | 0 |
| 2025-11-10 11:15 | 211 | 17.7 | 1018.6 | 1 | 211 | 2.6795 | 3.7905 | 1 | 0 |
| 2025-11-10 11:30 | 213 | 17.5 | 1018.4 | 1 | 213 | 2.748 | 3.7905 | 1 | 0 |
| 2025-11-10 11:45 | 212 | 17.8 | 1018.5 | 1 | 212 | 2.6448 | 3.7905 | 1 | 0 |
| 2025-11-10 12:00 | 217 | 17.8 | 1018.3 | 1 | 217 | 2.6738 | 3.7905 | 1 | 0 |
| 2025-11-10 12:15 | 211 | 17.7 | 1018.3 | 1 | 211 | 2.6495 | 3.7905 | 1 | 0 |
| 2025-11-10 12:30 | 212 | 17.8 | 1018.3 | 1 | 212 | 2.6248 | 3.7905 | 1 | 0 |
| 2025-11-10 12:45 | 212 | 17.9 | 1018.1 | 1 | 212 | 2.5704 | 3.7905 | 1 | 0 |
| 2025-11-10 13:00 | 206 | 18 | 1018.2 | 1 | 206 | 2.4873 | 3.7905 | 1 | 0 |
| 2025-11-10 13:15 | 205 | 18 | 1018.4 | 1 | 205 | 2.4975 | 3.7905 | 1 | 0 |
| 2025-11-10 13:30 | 207 | 18.1 | 1018.1 | 1 | 207 | 2.4526 | 3.7905 | 1 | 0 |
| 2025-11-10 13:45 | 206 | 18.2 | 1018.1 | 0 | 206 | 2.4084 | 3.7905 | 1 | 0 |

… (13,384 more rows in the original file)

… (2 more sheets in the original file: HB-127, HB-140)

## SW-100\_RevB\_design\_report.pdf

[Open the file](output/SW-100_RevB_design_report.pdf) · PDF, 2.4 MB

```
--- page 1 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
1
SW-100 Rev B level switch: design
For Joan Delgado, Jones Falls Instrument. Entries for Alder Point run 26-2, form due Friday 24 April 2026.
For the Alder Point form
Layer option
SOI25
Stay on lot L2611. The diameter below is worked out for that lot’s
measured thickness.
Cavity depth
3.5 µm
Drawn diaphragm diameter
3540 µm (3.54 mm)
One circle, centred 2.50 mm across and 2.70 mm up from the
pad-shelf corner of the cell.
Contact metal
AuNi5 (gold-nickel)
Has to be declared. Olga will enter gold if she hears nothing.
Vent
Yes
One 150 µm via, centred 2.50 mm across and 2.35 mm up.
What else has to change, outside the chip
1. A thin vent tube from the cap of the housing up to just under the manhole cover. It does not go into the node box.
2. A setting number on every housing. We measure where each switch closes and laser the number on it. The crew
sets the slot to that number.
3. One resistor on the node board, the wake-line pull-up, from 100 kΩ to 1.8 MΩ.
4. The leak check is done with the port open, after the closing pressure has been read, in the same pressure cycle.
What went wrong with Rev A
The switch compares the push of the water with the air sealed inside its housing. We sealed that air in a warm room in
October. The sewer then cooled it, so its pressure fell, and the weather moved the air pressure outside up and down. The
switch took the difference for water. On average it felt 280 mm of water that was not there, and at worst 640 mm. That is
why it called on dry, fine days, and why all three stayed on from mid-February: by then they could usually close with no
water at the switch at all.
Two smaller faults added to it. The chip closed 67 to 92 mm early because its design calculation left out the stress in its
own coatings and took the silicon to be stiffer than it is. And Russell is right that the contacts stick. Each flood pressed the
gold harder together, and at HB-140 the switch ended up needing the water to fall 76 mm before it let go. But with
contacts that never stuck, the three switches would still have said “full” 83 to 95 % of the winter, against the 85 to 96 %
they did.
Why Rev B will be different
The tube keeps the air inside the housing at the same pressure as the air in the manhole, so weather and cold no longer
count as water. The chip is sized from 48 measured Rev A parts, and each switch is then set by its own measured
number. Every node should alarm at 460 mm, within 15 mm. The worst case we calculate is 14 mm. The new contact
metal lets go within 19 mm of fall, even after 6 m of water. Run against last winter’s water levels, Rev B would have called
once at HB-112, 11 times at HB-127 and 23 times at HB-140, each time with the water at 460 mm.
What to put in the crew instructions for September
•
Set the bracket pin with the stick, as now. Then set the slot to the number on the housing. Plus is up.
•
Run the vent tube up the ladder with no dips or loops. Fix its cap 100 mm below the rim, mouth down, outside the node
box.
•
After any flood that reaches the vent cap, look at the cap. Change it if it is greased or torn.
Not proven yet: we have no measurement of what fast water running past the switch does to it, and it could use up the
margin. We ask to keep the ultrasonic heads at the pilot sites until Rev B has been through its first few storms, instead of
taking them out in June.
97.9
kPa
Manhole air 101.8 kPa
Rev A, a day with water at 11 °C
Sealed air has shrunk. The switch feels
400 mm of water that is not there.
real water
101.8
kPa
vent tube, open to the manhole air
Manhole air 101.8 kPa
Rev B
Same air inside and out. Only the real
water pushes on the switch.
real water

--- page 2 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
2
1. What happened to Rev A
The site logs settle this without opening a switch. They give water level, water temperature and air pressure every 15
minutes, and the bench results give the pressure at which each installed part closes. That is enough to calculate what
the switch should have said at every reading.
Figure 1. HB-112, switch A2-03. The red line is the water level at which the switch closed, calculated from its bench trip pressure, the
water temperature and the air pressure. The switch reads “full” whenever the water is above the red line.
One number had to be fitted: the air pressure in the housing when the cap went on. A single value, 102.0 kPa at 23 °C,
fits all three sites, which is what it should do, since all three were capped on 29 October. With it the calculation agrees
with the logged switch state on 99.7, 99.9 and 99.8 % of the 13,440 readings at HB-112, HB-127 and HB-140.
Cause
Size, mm of water
What it did
Sealed housing. Trapped air cools
and the weather changes
Average 280. Highest 625 to 640, on
21 March. Negative, down to −74, on a
few mild, low-pressure days in
November
Almost all of the false alarms. At 11 °C the trapped
air is 4.1 kPa below its capping pressure. That alone
is more than the 2.5 to 2.8 kPa the switch needs to
close
Trip pressure low. Designed for 3.43
kPa, made 2.53 to 2.77
67 to 92 early
Would have put the alarm at about 370 to 390 mm
even with a perfect vent
Gold contacts sticking
15 when new, 76 at HB-140 after the
January flood
Holds the switch closed after the water falls. Does
not make it close
Russell’s own notes fit. On 25 November at HB-112 the pipe was under half full, at 207 mm. The water was 18 °C and
the air pressure high at 1018.8 hPa, so the switch felt 163 mm of extra water and closed. Swapping the bracket at
HB-127 could not have helped. The calls came on dry days because dry days are high-pressure days.
Two replays show how much each fault matters. The share of the winter with the switch closed was:
HB-112
HB-127
HB-140
Water really at or over 460 mm
0.4 %
3.3 %
17.1 %
Rev A, logged
84.5 %
90.1 %
96.3 %
Rev A, if the contacts had never stuck
82.7 %
87.5 %
94.7 %
Rev A, if the housing had been vented and nothing else changed
1.5 %
7.4 %
30.5 %
Rev B on the same water, slowest reopening
0.5 %
3.6 %
17.8 %
Rev A never missed a real surcharge, but only because it was closed nearly all the time. Until Rev B goes in, a closed
signal from these three nodes tells you nothing.
01 Dec
01 Jan
01 Feb
01 Mar
0
200
400
600
mm above invert
Red bar: switch said full, water under 460
460 mm, where it should close
switch port, 88 mm
level at which Rev A
actually closed
water level
below the port: closes with no water at all

--- page 3 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
3
Figure 2. (a) The calculation used for Rev B, against every Rev A part on the bench. (b) How far the water must fall before the switch lets
go, against the hardest the contacts have been pressed. Lines are TN-118 means, bands run up to the highest set. Openings in the site
logs climb the gold line as the winter’s floods got deeper.
Why the trip pressure was low. The 3.43 kPa on the bench sheet is what a textbook plate formula gives with a
stiffness that is too high for this silicon and no coatings. The oxide on the cavity side is under compression and the
nitride only partly balances it. The net push of 136 N/m takes about 13 % off the trip pressure. With correct silicon
stiffness, both films and each part’s measured thickness and depth, the calculation matches all 48 parts: measured over
calculated is 0.998 for the 2.70 mm parts and 0.995 for the 3.54 mm parts, with 0.5 % scatter. Nothing was adjusted to
get that. Rev B carries the 0.995 as a correction.
Why sticking grew. Pull-off force rises with the highest force the contact has ever seen. Under 5 m of water the
contacts of A2-07 were pressed with about 37 mN. TN-118 then predicts 1.8 mN of pull-off for gold, and Bernice’s retest
(closed 2.70, opened 1.95 kPa) works out at 1.85 mN. One result does not fit: A2-03 let go after 22 mm on the retest,
where its last opening in the log took 32 to 37 mm. The contact may recover some way when left open. It changes
nothing in the design.
2. How Rev B was designed
2.1 The reference: vent it, with a separate tube
The air pressure alone moved by 4.4 kPa over the winter, which is 450 mm of water. Over the required 5 to 28 °C the
trapped air would add another 8 kPa. No chip can tell that apart from water, so a sealed housing cannot meet M-1.
Leaving out the via does not help: the chip would then measure against vacuum and see the full swing of the weather.
The vent has to be at manhole air pressure, stay above floods and leave the node box alone. Ending it in the node box,
which a vented cable would do, fails twice. The box is gasketed, and stayed dry under water on 12 January, so it is
another sealed volume. And it would mean a new opening in a certified enclosure. So the tube is separate and ends 100
mm below the rim. At HB-140 that is 5.50 m, above the 5.1 m grease line and the 4.65 m node box.
A 2 mm bore follows air pressure changes within about ten seconds. The cap holds a membrane that passes air and
stops water. With 6 m over the invert the deepest cap, at HB-112, is under 27 kPa, so 60 kPa is specified. Damp drawn
in over five years comes to less than 0.4 g, and a 5 g silica bag sealed in the housing takes it up without service.
2.2 The contact metal: AuNi5
Metal
Worst resistance with 15 mm
more water (limit 10 Ω)
Worst fall before it reopens,
after 60 kPa (limit 40 mm)
Result
Gold
0.5 Ω
102 mm
Fails M-3
AuNi5
2.5 Ω
19 mm
Meets both
Ruthenium on gold
200 Ω
5 mm
Fails M-2. Also needs a purged
package, which a vented
housing is not
2
4
6
8
10
Trip calculated, kPa
2
3
4
5
6
7
8
9
Trip measured, kPa
(a) Trip pressure, 48 Rev A parts
A1, 2.70 mm
A2, 3.54 mm
2025 design value
0.3
1
3
10
30
100
Highest contact force so far, mN
2
5
10
20
50
100
200
Fall before reopening, mm of water
40 mm limit (M-3)
Rev B at
60 kPa
gold
AuNi5
(b) Sticking grows with the worst flood so far
bench, new parts (mean of 24)
A2-07 after the 5.1 m flood
A2-03 retest, 31 March
site logs, each opening

--- page 4 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
4
Gold has the lowest resistance in TN-118 and that is why most people take it. Here the contact is pressed with 363 µN
once the water is 15 mm past closing, which is plenty for AuNi5. The gold penalty is on the way down. AuNi5 resistance
was measured by Alder Point at 40 °C and 90 % humidity as well as dry, so the vented housing is covered for damp. It is
not covered for hydrogen sulphide (section 6).
2.3 Layer option and depth
Option
Best
diameter,
mm
Fits? (max
3.85)
Die to die,
1σ, mm
Die within
slot range
M-1 worst
case, mm
Worst R, Ω
Worst
reopen, mm
SOI10, 3.5 µm
1.65
yes
30.3
49 %
28.7
1,650
49
SOI25, 2.0 µm
2.92
yes
15.3
81 %
12.8
5.0
26
SOI25, 2.5 µm
3.17
yes
12.0
90 %
13.4
3.5
23
SOI25, 3.0 µm
3.38
yes
10.5
94 %
13.8
2.9
20
SOI25, 3.5 µm
3.54
yes
9.7
96 %
14.2
2.5
19
SOI25, 4.0 µm
3.69
yes
9.2
97 %
14.6
2.2
17
SOI25, 4.5 µm
3.82
yes
9.0
97 %
14.9
2.0
17
SOI25, 5.0 µm
3.93
no
8.8
98 %
15.3
1.9
16
SOI50, 3.5 µm
5.97
no
9.4
97 %
11.6
0.9
10
All 21 combinations are live on the Options sheet. Each is shown at the diameter nearest to 460 mm, and the slot figure assumes it lands
exactly there. At the real 3540 µm it is 95 %. SOI10 and SOI50 use nominal thickness.
SOI50 needs a diaphragm of 4.9 mm or more and does not fit the cell. SOI10 fits, but its small soft diaphragm is ruled by
film stress, drifts too much with temperature and cannot press AuNi5 hard enough. SOI25 works from 2.0 to 4.5 µm. A
shallow cavity makes the parts vary more, so more fall outside the slot. A deep one drifts more with temperature, which
eats into M-1. At 3.5 µm, 95 % of parts are usable and 0.8 mm of margin is left on M-1 with every error at its limit
together. The diameter is then the same 3.54 mm as the Rev A pilot parts, so a diaphragm of this size has already been
through die attach and a winter in the sewer.
2.4 Drawn diameter
The target is the water over the port at 460 mm, less the gel column: 3.45 kPa across the diaphragm at 23 °C. Using
L2611 as measured (25.41 µm mean, not 25.0), cavities that come out 0.04 µm deeper than asked, 4 µm of over-etch on
each side and the L2611 film monitors, the exact answer is 3,543 µm. On the 10 µm grid that is 3540 µm, 1.3 mm of
water from dead centre. Designing to nominal thickness would have been 18 mm out and lost 40 % of the parts off the
end of the slot. One micrometre of silicon is worth 47 mm of water. If Alder Point moves us off L2611, the diameter
has to be worked out again before the mask is made.
2.5 A setting number on each housing
Die from one lot will differ by 10 mm of water at one sigma. Fitted at one setting, about one node in seven would be
outside ±15 mm from that alone, before bracket and temperature are counted. The slot already has ±20 mm of travel
and a 1 mm scale, and Bernice already has every unit on the pressure pot, so the fix is to read and label:
Setting = 374.0 − 102.2 × closing pressure in kPa, rounded to a whole millimetre, plus is up.
The pressure is gauge, at the level of the port face, with the housing upright and the vent tube open to the room. An
average part closes at 3.67 kPa and is set at −1. A reading of 3.50 gives +16, and 3.80 gives −14. Below 3.46 or above
3.85 kPa the part is off the slot and is rejected. The formula also moves the setting from a 23 °C room to the middle of
the water range, so temperature error is split evenly.
2.6 Pull-up resistor: 1.8 MΩ
HB-140 was really over 460 mm for 17 % of the winter, against the 1 % guessed in budget rev 7. With 100 kΩ the loop
would average 6.9 µA. A larger resistor cuts that, but leakage then pulls the open line down: above about 2.4 MΩ a
damp cable at its 10 MΩ limit would read as an alarm. At 1.8 MΩ the loop averages 0.75 µA, the open line sits at 2.75 V
against the 2.52 V the input needs, and insulation can fall to 6.3 MΩ before it matters. Use a 1 % part.

--- page 5 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
5
3. The switch as built and installed
Figure 3. Installed elevation and housing section, dimensions in mm.
A  Installed, elevation
mm above invert. To scale up to 500, broken above.
Pipe invert, 0
normal flow, 160 to 320
Pipe crown, 457 (18 in)
ALARM 460 ±15
reopens at 441 to 446
(limit 420, dotted)
R3 node
box
Cover and rim
100
Vent cap: mouth down,
membrane holds 60 kPa.
NEW
Vent tube, 2 mm bore.
Always rising, no loops.
Does not enter the node
box. NEW
2-core cable,
unchanged
SW-100
housing
150 ±5
bracket pin
(stick T-114)
62
88 + setting
110 + setting
310
Slot ±20. Set to the
number lasered on the
housing. CHANGED
B  Housing, section
From JFI-D-2208 rev C. New parts in gold.
Only figured dimensions are controlled.
2-core cable,
gland, unchanged
Vent tube, bonded
fitting in cap. NEW
Cap, O-ring
and bond
Interior at manhole
air pressure,
190 cc
Silica
gel, 5 g.
NEW
Ceramic header,
1.0 hole
SW-100B die,
diaphragm down,
RTV all round
Port, silicone gel,
0.97 g/cc, flush
22 ±0.3
Port face = zero for the pressure pot gauge
port
Notes for the drawing change (JFI-D-2208 rev D)
1. Set the bracket pin at 150 with stick T-114, as now.
2. Set the slot to the number on the housing. + is up.
3. Run the vent tube up to 100 below the rim, inside the
    manhole, tied to the ladder. No dips, no loops.
4. Vent cap mouth down. Not in the node box.
5. After any flood that reaches the vent, check the cap
    and change it if it is greased or torn.
6. Tube length 3.5, 5.0 and 6.0 m for the three pilot sites.
Site
Rim
Vent cap
Node box underside
HB-112
3.35
3.25
2.80
HB-127
4.70
4.60
4.10
HB-140
5.60
5.50
4.65
m above invert. Flood mark at HB-140: 5.1

--- page 6 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
6
Figure 4. Die section and cell layout. Layer thicknesses are nominal, silicon is the L2611 mean. The guide gives no handle wafer
thickness. The diaphragm sits 0.20 mm off the chip centre so that the via falls well inside the 1.0 mm header hole (0.275 mm to spare) and
RTV is less likely to reach it.
4. Against the musts in JFI-REQ-0417 issue B
Must
Limit
Rev B, worst case
Basis
M-1 Alarm level
460 ±15 mm
±14.2 mm with every cause at its limit in the same
direction. ±7.0 mm as root sum of squares. Moving
water not included
Table below
M-2 Contact set
≤ 10 Ω within 15
mm
2.5 Ω at 15 mm. Reaches 10 Ω after 7.5 mm
TN-118, worst of 40 sets
M-3 Reopens
< 40 mm of fall
19 mm, typically 14. If the cavity floor gave no
support at all, 31
TN-118, highest of 24 sets, after 60
kPa. About 60 closings a year at the
busiest site, against 14 million to
failure
M-4 6 m of water
No damage, no
shift
57.6 kPa on the diaphragm, tested to 60. Stress
117 MPa at most against 300 allowed
Diaphragm rests on the cavity floor.
A2-07 saw 5 m and still closes at 2.70
kPa (2.697 when new)
M-5 Loop current
≤ 1.0 µA
0.75 µA at HB-140, 0.53 at HB-127, 0.48 at
HB-112. Node budget closes with 0.38 µA to spare
over five years
Logged levels, 1.8 MΩ, leakage and
insulation at their limits
M-6 Certificate
Not reopened
Nothing enters or is added to the node box. Same
cable and gland. Loop current when closed falls
from 36 to 2 µA
The certificate is not in the folder.
Andrea to confirm (section 6)
M-7 One die per cell
5.00 mm cell
3.54 mm against 3.85 that fits. Bond frame 0.43
mm or more against 0.35. One mask
Guide rules R1 to R6
C  Die as mounted, section through contact and via
Diaphragm down. Width in mm to scale, thickness not to scale.
gel, then water
ceramic header
RTV, 0.15 nom.
handle wafer
vent via ø0.150
oxide 0.60 µm
silicon 25.4 µm
(SOI25, L2611)
nitride 0.20 µm
cavity
3.5 µm
open gap 2.65 µm
lower AuNi5 0.53 µm
with bumps
upper AuNi5 0.32 µm
0.350 via to contact
Trip 3.46 kPa across the diaphragm at 23 °C, 3.67 kPa read at the port face.
The contact is three 20 µm bumps on two lower pads, bridged by one floating upper pad.
header hole 1.0
diaphragm ø3.540 drawn (3.548 etched)
chip 4.80
D  Cell, plan
mm, to scale
via ø0.150
contact
header
hole
ø3.540 drawn
2.70
2.35
pad shelf 0.25
Bond frame: 0.43 top, 0.63 sides,
0.58 to the shelf. Rule R3: 0.35.
cell 5.00
2.50

--- page 7 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
7
What is left in the alarm level after each unit is set
± mm
Basis
Bracket pin height
5.0
JFI-D-2208, 150 ±5. Not touched by the setting
number
Pressure pot gauge
3.1
±0.03 kPa on the pressure pot
Water 5 to 28 °C, effect on the die
3.7
Rev A RTV parts, scaled. Split evenly by the setting
formula
Room 22 to 24 °C at test
0.3
Setting rounded to a whole mm
0.5
Lining up the 1 mm scale
0.5
Half a division
Water density 5 to 28 °C
0.7
Repeatability, including after a flood
0.3
A2-03 and A2-07 retested within 0.003 kPa
Vent: air in the tube warmer or colder than the manhole
0.1
5 °C difference between tube and manhole
All at their limits together
14.2
Limit 15
Root sum of squares
7.0
The fluorosilicone RTV stays. The epoxy parts drift six times as much, about 15.7 Pa/°C, which would use up the whole
M-1 limit on its own.
5. The wants
Want
Why
W-1 Two-core cable, sealed
housing
Given up in part
The cable, gland and bonded cap stay. The housing is no longer sealed: it
breathes through the vent tube. Sealed, the error is hundreds of millimetres
whatever the chip
W-2 Same setting for every
switch
Given up
13.5 % of parts would be outside ±15 mm before anything else is counted.
The crew reads one number off the housing and uses one wrench
W-3 Keep gold contacts
Given up
After a flood gold can need 102 mm of fall to let go. The limit is 40
W-4 Keep housing body and
bracket
Kept
Only the cap is drilled for the vent fitting. Drawing goes to rev D
W-5 One added test step at most
Kept
One pressure cycle on the pot Bernice already uses, and one number to
laser
Production test, one pressure cycle per unit
1. Housing upright in the pot, port open, vent tube brought out to the room, gauge zeroed at the port face.
2. Ramp up slowly and write down the closing pressure. This has to be the first loading.
3. Go on to 60 kPa and hold five minutes. This is the leak check. It also presses the contacts harder than 6 m of water
will, so what comes next is the end-of-life figure.
4. Ramp down slowly and write down the opening pressure. Reject the unit if it is more than 0.30 kPa below closing.
Expect 0.13 to 0.19.
5. Laser the setting number.

--- page 8 of 8 ---
SW-100 Rev B design report, April 2026. Figures from SW-100_RevB_calculations.xlsx
8
6. Calls made, and what is still open
Where the files did not settle something, this is what was decided.
Subject
Call
Who, and by when
Moving water
Water running past the port can pull or push on it. At 0.5 m/s the full effect
would be 13 mm, at 1 m/s 51 mm, and some fraction of that reaches the
port. No file measures it, so it is outside the ±14.2 mm. Compare Rev B
with the ultrasonic heads in the first storms
Joan and Harold: keep the heads
past June
Certificate
Assumed that a larger pull-up and an air tube outside the box are inside
the certified design
Andrea: check the control drawing
before boards are ordered
Hydrogen
sulphide
TN-118 has no test of AuNi5 in sewer gas, and the vent lets a little in. If it
proves a problem, a limp sealed bag in place of the membrane cap would
keep the gas out
Ask Olga now. Look at contact
resistance on pilot units after the
first winter
Leak check
Drawing JFI-D-2208 calls for 60 kPa, yet the Rev A parts opened in
November like parts that had never seen it. Assumed the port was
blanked. For Rev B it must be open
Bernice: confirm
First dozen units
Ramp twice, to show the trip does not move after 60 kPa, and run once at
5 °C. A day in the cold chamber, once only. Expect about 0.05 kPa lower at
5 °C
Doug and Bernice, before the 60
are built
Vent cap and
fitting
No part is chosen. Needs: holds 60 kPa of water, passes at least 100
cc/min of air at 7 kPa, and mounts mouth down
Doug: with drawing rev D
Capping pressure
The 102.0 kPa (1020 hPa) on 29 October is fitted, not measured
Doug: look up the airport record. It is
a quick check on section 1
Later orders
Run 26-2 gives about 200 usable die. After the September 60 that leaves
about 140 toward 400 a year. The same mask only suits silicon close to
25.4 µm
Judy: ask for lots averaging 25.2 to
25.6 µm, or plan a new diameter
```
