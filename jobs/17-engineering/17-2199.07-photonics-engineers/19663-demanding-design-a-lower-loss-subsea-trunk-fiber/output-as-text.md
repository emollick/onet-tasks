# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PGS-2287\_build\_and\_draw\_sheet.pdf

[Open the file](output/PGS-2287_build_and_draw_sheet.pdf) · PDF, 44 KB

```
PGS-2287 build and draw sheet, 13 November 2026
Page 1
PGS-2287 build and draw sheet
Ebony Khoury (glass), Randy Maldonado (tower 2). Copy to Leticia Vasquez, Plum Gut Subsea. 13 November 2026. From the PGS-2287
design release.
Make three preforms: one PR-2211 rod in one FT-28 tube each. Draw at 60 g. There is no fourth rod and no
fourth sound tube. Never put these rods in UT-66 or UT-70. That is what ruined T-07 and T-08.
Step
Do this
Number
Carry on only if
STOP 1
Before any glass
Get the signed release of PR-2211 from
Peter Tesfaye and the signed design
release from Hiroshi Hudson
3 rods, 3 tubes
Both signed, and line 3.5 accepted
by Plum Gut. Tag out the chipped
FT-28 tube
1 Measure
Rod index on the analyzer, at three
places. Bore of each tube, full length
Cladding −0.410 %
Tube bore 26.0 mm
Each rod within ±0.005 %. Bore
within ±0.1 mm
2 Stretch one rod
From 33.8 mm down to the tube bore less
0.7 mm. Trim to the tube
25.3 ± 0.1 mm OD
Core 5.99 mm
0.6 to 0.8 mm clearance on
diameter. About 1250 mm long, must
cover 1000 mm
3 Collapse
One overclad, no sleeve
63.7 mm OD
Overclad −0.285 ± 0.005 % on the
analyzer. Core centered to your
normal limit
STOP 2
First 5 km of
preform 1
Draw 5 km at 60 g, then stop the draw.
Run every test in the table below
60 g, ±8 g
320 m/min
All tests pass and Hiroshi Hudson
signs. Rods 2 and 3 stay uncut until
then
4 Draw preform 1
Set tension with the furnace. Start near
2155 °C. Hold 320 m/min
234 km drawn
206 km good
Tension 52 to 68 g through the
spool. Glass 125.0 ± 0.5 µm.
Coating 245 ± 10 µm
5 Proof test
All fiber
100 kpsi
No break in the length kept
6 Test spools
Loss at 1550 and 1625 nm and Ø38
former test on every spool
Table below
Within the table. Quarantine any
spool outside it
STOP 3
End of preform 1
Compare good km and test results with
this sheet
206 km good
Hiroshi Hudson signs. Then repeat
steps 2 to 6 for preforms 2 and 3
What to measure, and what passes
Test
Expect
Pass
If it fails
Core index in fiber (RNF)
−0.030 %
−0.039 to −0.021 %
Check the tension gauge
Core diameter
11.75 µm
11.63 to 11.86 µm
Check rod OD and preform OD
Mode field, 1550 nm
11.2 µm
11.0 to 11.4 µm
Stop
Cable cutoff, 22 m
1235 nm
1175 to 1295 nm
Stop
Uncabled loss, 1550 nm
0.163 dB/km
0.165 max
Stop. Keep spectral scan 1250 to
1650 nm
Uncabled loss, 1625 nm
0.206 dB/km
0.210 max
Stop. Light may be leaking
Water peak, 1383 nm
about 0.29 dB/km
0.35 max
Stop. Check drying before
collapse
7.5 m on a Ø38 former, single layer,
1625 nm (62 turns)
0.2 dB
1.0 dB max
Stop. This is ten housings, limit
0.10 dB each
"Stop" means no more draw and no tension change until Hiroshi Hudson has seen the numbers.
Cut plan, one length per spool, net km
Preform
Lengths
Total, km
1
4 × 20.0 (section 1) + 4 × 24.5 (section 4)
178
2
4 × 24.7 (section 3) + 3 × 26.2 (section 5 or spare)
177
3
4 × 25.4 (section 2) + 3 × 26.2 (section 5 or spare)
180
Four fibers plus two spares: 535 km net. Add up to 3 km of end allowance per length. D. Chavez to confirm what Line 3 needs before the
first cut.
```

## PGS-2287\_calculation\_workbook.xlsx

[Open the file](output/PGS-2287_calculation_workbook.xlsx) · Excel workbook, 367 KB

**Sheet: Guide**

| PGS-2287 trunk fiber: calculation workbook |   |
|---|---|
| Supports the design release for rod PR-2211 in tube FT-28 at 60 g. |   |
| How to read it |   |
| Blue figures are copied from your or our records. Brown figures are pasted from PGS-2287\_modes.py. Black figures are formulas and can be traced in Excel. |   |
| If you change the rod size, tension or a tolerance, rerun the script and paste its files over the brown figures. Changes to loss constants, route, splices or cabling flow through without it. |   |
| Following one number from the records to 20.6 dB |   |
| 1  Core index in the fiber: RNF scans, core mean against tension | Rec\_RNF |
| 2  Core and cladding size in the fiber: rod and tube dimensions, glass area conserved | Geometry |
| 3  Mode at 1550 nm (MFD, power fractions, bend terms): script, checked against six trials | Trial\_modes |
| 4  Same for the release | Design\_modes |
| 5  Uncabled loss: A0 and c fitted to the cutback data | Loss\_fit |
| 6  Cabling loss: power of MFD, same construction only | Rec\_Cabling |
| 7  Fiber length: route, slack, excess length in the tube | Rec\_Route |
| 8  Sum with joints, pigtail splices and housings | Installed\_loss |
| The decisions |   |
| Predictions against each line of the schedule | Results |
| Why 60 g | Sweep\_modes |
| What happens at the limits of manufacture | Limit\_modes |
| Why this rod and tube, and not the other 29 combinations | Screen |
| Why line 3.5 is the one to give up | Line\_3.5 |
| Why T-07 and T-08 were lossy, and why the hold on PR-2211 can be lifted | Hold\_PR-2211 |
| Figures on the build and draw sheet | Acceptance |
| Where the method departs from DP-014 Rev C |   |
| Section 2 takes the core index from the rod certificate. A pure-silica core drops about 0.0005 % per gram of tension; that was used instead. | Rec\_RNF |
| Section 2 leaves the overclad out because it matches the rod cladding. Here it does not. It is entered as its own layer and is the outer medium for cutoff and bending. | Trial\_modes |
| With those two changes the 0.935 cutoff ratio and the bend formula both hold on the silica-core trials. | Trial\_modes |

**Sheet: Results**

| Predicted performance against section 3 of PGS-2287-FRS Rev B |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every figure links to the sheet that makes it. |   |   |   |   |   |   |   |
| Line | Property | Limit |   | Nominal | At limits of manufacture | Held? | Sheet |
| 3.1 | Installed loss, 1550 nm, dB | max | 20.8 | 20.615 | 20.7844 | yes | Installed\_loss |
| 3.2 | Stowed loss per housing, 1625 nm, dB | max | 0.1 | 0.0214 | 0.0964 | yes | Design\_modes |
| 3.3 | 100 turns, R30, 1625 nm, dB | max | 0.1 | 0.0016 | 0.0205 | yes | Design\_modes |
| 3.4 | Cable cutoff, nm | max | 1480 | 1235.34 | 1294.53 | yes | Design\_modes |
| 3.5 | Effective area, 1550 nm, µm² | min | 125 | 103.37 | 100.657 | NO | Line\_3.5 |
|   | Line 3.5 is the one given up. We will hold 100 µm² minimum. See Line\_3.5. |   |   |   |   |   |   |
|   | By wavelength | 1510 nm | 1550 nm | 1625 nm |   |   |   |
|   | Uncabled loss, dB/km | 0.1671 | 0.1634 | 0.2057 |   |   |   |
|   | In cable, dB/km | 0.172 | 0.1687 | 0.2119 |   |   |   |
|   | End to end, dB (1510 and 1625 estimated) | 20.999 | 20.615 | 25.8652 |   |   |   |
|   | Mode field diameter, µm | 11.0365 | 11.1821 | 11.4627 |   |   |   |
|   | Effective area, µm² | 101.224 | 103.37 | 107.593 |   |   |   |
|   | Stow per housing, dB | 0.0015 | 0.004 | 0.0214 |   |   |   |
|   | 100 turns R30, dB | 0 | 0.0001 | 0.0016 |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |   |
|---|---|---|---|---|
| Blue = copied from a record or the schedule. Black = calculated or chosen here. Every other sheet points to column C. |   |   |   |   |
| Item | Symbol | Value | Unit | Source |
| SCHEDULE LIMITS |   |   |   |   |
| Line 3.1 installed loss, 1550 nm | max | 20.8 | dB | FRS Rev B, 3.1 |
| Line 3.2 stowed loss per housing, 1625 nm | max | 0.1 | dB | FRS Rev B, 3.2 |
| Line 3.3 macrobend 100 turns, R30, 1625 nm | max | 0.1 | dB | FRS Rev B, 3.3 |
| Line 3.4 cable cutoff | max | 1480 | nm | FRS Rev B, 3.4 |
| Line 3.5 effective area, 1550 nm | min | 125 | µm² | FRS Rev B, 3.5 |
| Pigtail mode field, 1550 nm | MFDp | 10.4 | µm | FRS Rev B, 1 |
| HOUSING HSG-40-112 |   |   |   |   |
| Former radius |   | 19 | mm | Drawing rev 2, item 2 (Ø38) |
| Length on former |   | 0.75 | m | Drawing note 3 |
| Tray radius, minimum |   | 32 | mm | Drawing, item 3 |
| Length in tray |   | 0.4 | m | Drawing note 4. All of it taken at the minimum radius |
| Coated fiber radius |   | 0.1225 | mm | 245 µm coating; fiber axis sits this far off the former |
| DP-014 CONSTANTS |   |   |   |   |
| Cable cutoff / theoretical cutoff |   | 0.935 |   | DP-014 s.3; confirmed on Trial\_modes |
| Rayleigh, germania |   | 0.44 | per % | DP-014 s.4 |
| Rayleigh, fluorine |   | 0.41 | per % | DP-014 s.4 |
| Infrared edge, multiplier |   | 781000000000 | dB/km | DP-014 s.4 |
| Infrared edge, exponent |   | 48.48 | µm | DP-014 s.4 |
| Bend radius factor for strain |   | 1.28 |   | DP-014 s.5 |
| dB per neper of power |   | 4.3429 |   | DP-014 s.5 |
| Splice, like fibers |   | 0.03 | dB | DP-014 s.6 |
| TOWER 2 CAPABILITY |   |   |   |   |
| Draw tension, hold | ± | 8 | g | Trials file, Tower capability |
| Core diameter, hold | ± | 0.01 | fraction | Trials file, Tower capability |
| Index along rod or tube | ± | 0.005 | % delta | Trials file, Tower capability |
| Tube length lost, cone and tail |   | 100 | mm | Trials file, Tower capability |
| Good fiber after start-up, breaks, proof |   | 0.88 | fraction | Trials file, Tower capability |
| FIBER |   |   |   |   |
| Glass diameter |   | 125 | µm | FRS 3.6 |
| Fiber excess length in cable |   | 0.4 | % | Cabling log: every gel-filled steel tube run |
| FITTED FROM RECORDS |   |   |   |   |
| Core delta per gram of draw tension, pure silica core |   | -0.0005 | % / g | Rec\_RNF |
| Rayleigh coefficient, undoped silica | A0 | 0.786 | dB/km µm⁴ | Loss\_fit |
| Draw loss c(T), squared term |   | 0 |   | Loss\_fit |
| Draw loss c(T), linear term |   | -0.0004 |   | Loss\_fit |
| Draw loss c(T), constant |   | 0.0184 |   | Loss\_fit |
| Draw loss c, germania core (T-05) |   | 0.0033 | dB/km | Loss\_fit |
| Cabling loss at 10.5 µm MFD | K | 0.0036 | dB/km | Rec\_Cabling |
| Cabling loss, power of MFD | p | 6.1822 |   | Rec\_Cabling |
| Fiber length, splice to splice | L | 120.783 | km | Rec\_Route |
| THE DESIGN |   |   |   |   |
| Draw tension | T | 60 | g | Chosen on Sweep\_modes |
| Stretched rod OD |   | 25.3 | mm | Chosen: 0.7 mm clearance in the 26 mm tube |
| Factory joints |   | 4 |   | FRS Rev B, 1 |

**Sheet: Installed\_loss**

| Installed loss at 1550 nm, item by item |   |   |   |   |   |
|---|---|---|---|---|---|
| Line 3.1: pigtail splice to pigtail splice, both splices and both housings, beginning of life. |   |   |   |   |   |
| Item | Quantity | Unit | Each, dB | Loss, dB | How |
| Fiber as drawn | 120.783 | km | 0.1634 | 19.7379 | Loss\_fit and Design\_modes |
| Added in cable | 120.783 | km | 0.0053 | 0.6435 | Rec\_Cabling power law at the 1550 nm MFD |
| Factory joints | 4 | splices | 0.03 | 0.12 | Same fiber both sides, DP-014 s.6 |
| Pigtail splices | 2 | splices | 0.0528 | 0.1056 | 0.03 dB plus mismatch to 10.4 µm |
| Stowed fiber, both housings | 2 | housings | 0.004 | 0.008 | 750 mm on Ø38 and 400 mm at R32 |
| Installed loss |   |   |   | 20.615 |   |
| Line 3.1 limit |   |   |   | 20.8 |   |
| Margin |   |   |   | 0.185 |   |
| At the limits of manufacture |   |   |   | 20.7844 | Worst of 32 cases, held over the whole route |
| Uncabled loss that would use up the margin, dB/km |   |   |   | 0.1649 | Acceptance figure on the build sheet |
| Fit uncertainty not in the limits |   |   |   |   |   |
| A0: half spread of T-01 to T-04 |   |   |   | 0.0223 | Sits on top of both the nominal and the limit figure |
| c: half the difference between two preforms drawn at 45 g (T-01, T-08) |   |   |   | 0.0564 |   |
| Cabling: largest misfit of the log |   |   |   | 0.0445 |   |
| Root sum of squares |   |   |   | 0.0752 |   |

**Sheet: Design\_modes**

| The release: predicted fiber performance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey headings: pasted from the script file of the same name. Dark headings: live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| wavelength\_um | LP11\_cutoff\_nm | eff\_delta | MFD | Aeff | G\_core | G\_clad | G\_over | A2 | gamma | beta | edge | X | Uncabled loss, dB/km | Cabling, dB/km | In cable, dB/km |
| 1.5035 | 1321.21 | -0.1571 | 11.0131 | 100.882 | 0.904 | 0.096 | 0 | 0.0012 | 0.305 | 6.0275 | 0 | 1.0161 | 0.1685 | 0.0048 | 0.1734 |
| 1.51 | 1321.21 | -0.1579 | 11.0365 | 101.224 | 0.903 | 0.097 | 0 | 0.0012 | 0.3027 | 6.0011 | 0 | 1.0163 | 0.1671 | 0.0049 | 0.172 |
| 1.5165 | 1321.21 | -0.1587 | 11.06 | 101.568 | 0.902 | 0.098 | 0 | 0.0012 | 0.3004 | 5.9751 | 0 | 1.0165 | 0.1658 | 0.005 | 0.1708 |
| 1.55 | 1321.21 | -0.1628 | 11.1821 | 103.37 | 0.8966 | 0.1034 | 0 | 0.0011 | 0.2891 | 5.8441 | 0 | 1.0174 | 0.1634 | 0.0053 | 0.1687 |
| 1.625 | 1321.21 | -0.172 | 11.4627 | 107.593 | 0.8841 | 0.1159 | 0 | 0.0009 | 0.265 | 5.5703 | 0 | 1.0195 | 0.2057 | 0.0062 | 0.2119 |
| Cabling is fitted at 1550 nm only. At 1510 and 1625 nm the same law is used with the mode field at that wavelength, so end to end loss there is an estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row 8 (1.55 µm) is the design wavelength. The glass values in, from Geometry: core and cladding diameter, core delta. The script prints the same three numbers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Geometry**

| Stretch, collapse and quantity |   |   |   |
|---|---|---|---|
| Glass area is conserved through stretch, collapse and draw. |   |   |   |
| Item | Value | Unit | From |
| Rod lot | PR-2211 |   |   |
| Rod core diameter, as received | 8 | mm |   |
| Rod OD, as received | 33.8 | mm |   |
| Rod length, as received | 700 | mm |   |
| Rods in stock | 3 |   |   |
| Tube lot | FT-28 |   |   |
| Tube ID | 26 | mm |   |
| Tube OD | 64 | mm |   |
| Tube length | 1000 | mm |   |
| Stretched rod OD | 25.3 | mm |   |
| Clearance on diameter | 0.7 | mm | Allowed 0.6 to 1.2 |
| Core diameter after stretch | 5.9882 | mm |   |
| Rod length after stretch | 1249.37 | mm | Must cover the 1000 mm tube |
| Collapsed preform OD | 63.7188 | mm | sqrt(rod² + tube OD² − tube ID²). Furnace limit 72 |
| Core diameter in fiber | 11.7472 | µm |   |
| Rod cladding diameter in fiber | 49.6321 | µm |   |
| Core delta in fiber | -0.0302 | % | Slope x tension |
| Usable preform length | 900 | mm |   |
| Fiber per preform, gross | 233.861 | km |   |
| Fiber per preform, good | 205.798 | km |   |
| Four fibers over the route | 483.13 | km |   |
| 10 % spare | 48.313 | km |   |
| Longest section | 26.1835 | km |   |
| Spare lengths needed | 2 |   | Each cut to the longest section so it can replace any |
| Spares | 52.3669 | km |   |
| Good fiber needed | 535.497 | km |   |
| Preforms needed | 3 |   |   |
| Good fiber from that many | 617.394 | km |   |
| Surplus, km | 81.8964 | km |   |
| Surplus, % | 15.2935 | % |   |
| Good fiber if one preform is lost | 411.596 | km |   |
| Draw time per preform at 320 m/min | 12.1803 | h |   |

**Sheet: Sweep\_modes**

| Choice of draw tension |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey headings: pasted from the script file of the same name. Dark headings: live formulas. "stow limit" and "loss limit" are the worst corners for lines 3.2 and 3.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary table and charts start at row 100. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| set\_tension\_g | case | tension\_g | LP11\_cutoff\_nm | eff\_delta\_1550 | MFD\_1550 | Aeff\_1550 | G\_core\_1550 | G\_clad\_1550 | G\_over\_1550 | A2\_1550 | gamma\_1550 | beta\_1550 | edge\_1550 | eff\_delta\_1625 | MFD\_1625 |
| 40 | nominal | 40 | 1350.81 | -0.1538 | 11.1093 | 102.293 | 0.8998 | 0.1002 | 0 | 0.0014 | 0.2996 | 5.8446 | 0 | -0.163 | 11.3837 |
| 40 | stow limit | 48 | 1296.47 | -0.1632 | 11.1564 | 102.585 | 0.8927 | 0.1073 | 0 | 0.001 | 0.2826 | 5.844 | 0 | -0.1724 | 11.4418 |
| 40 | loss limit | 32 | 1346.51 | -0.1523 | 11.208 | 104.164 | 0.9005 | 0.0995 | 0 | 0.0012 | 0.2955 | 5.8447 | 0 | -0.1614 | 11.4841 |
| 42 | nominal | 42 | 1347.88 | -0.1547 | 11.1164 | 102.398 | 0.8995 | 0.1005 | 0 | 0.0014 | 0.2985 | 5.8445 | 0 | -0.1639 | 11.3914 |
| 42 | stow limit | 50 | 1293.49 | -0.1641 | 11.1641 | 102.698 | 0.8923 | 0.1077 | 0 | 0.0009 | 0.2815 | 5.844 | 0 | -0.1733 | 11.4502 |
| 42 | loss limit | 34 | 1343.51 | -0.1532 | 11.2152 | 104.273 | 0.9002 | 0.0998 | 0 | 0.0012 | 0.2945 | 5.8446 | 0 | -0.1623 | 11.492 |
| 44 | nominal | 44 | 1344.93 | -0.1556 | 11.1236 | 102.503 | 0.8992 | 0.1008 | 0 | 0.0013 | 0.2975 | 5.8445 | 0 | -0.1648 | 11.3992 |
| 44 | stow limit | 52 | 1290.5 | -0.165 | 11.1718 | 102.813 | 0.892 | 0.108 | 0 | 0.0009 | 0.2804 | 5.8439 | 0 | -0.1742 | 11.4586 |
| 44 | loss limit | 36 | 1340.51 | -0.1541 | 11.2226 | 104.382 | 0.8998 | 0.1002 | 0 | 0.0012 | 0.2934 | 5.8446 | 0 | -0.1632 | 11.4999 |
| 46 | nominal | 46 | 1341.99 | -0.1565 | 11.1307 | 102.609 | 0.8989 | 0.1011 | 0 | 0.0013 | 0.2965 | 5.8444 | 0 | -0.1657 | 11.407 |
| 46 | stow limit | 54 | 1287.51 | -0.1659 | 11.1796 | 102.928 | 0.8916 | 0.1084 | 0 | 0.0009 | 0.2793 | 5.8439 | 0 | -0.1751 | 11.467 |
| 46 | loss limit | 38 | 1337.51 | -0.155 | 11.2299 | 104.491 | 0.8995 | 0.1005 | 0 | 0.0012 | 0.2924 | 5.8445 | 0 | -0.1641 | 11.5079 |
| 48 | nominal | 48 | 1339.04 | -0.1574 | 11.138 | 102.716 | 0.8986 | 0.1014 | 0 | 0.0013 | 0.2954 | 5.8444 | 0 | -0.1666 | 11.4148 |
| 48 | stow limit | 56 | 1284.51 | -0.1668 | 11.1874 | 103.044 | 0.8913 | 0.1087 | 0 | 0.0009 | 0.2782 | 5.8438 | 0 | -0.176 | 11.4755 |
| 48 | loss limit | 40 | 1334.49 | -0.1559 | 11.2373 | 104.601 | 0.8992 | 0.1008 | 0 | 0.0011 | 0.2913 | 5.8445 | 0 | -0.165 | 11.5159 |
| 50 | nominal | 50 | 1336.08 | -0.1583 | 11.1452 | 102.824 | 0.8983 | 0.1017 | 0 | 0.0012 | 0.2944 | 5.8443 | 0 | -0.1675 | 11.4227 |
| 50 | stow limit | 58 | 1281.51 | -0.1677 | 11.1952 | 103.16 | 0.8909 | 0.1091 | 0 | 0.0009 | 0.2771 | 5.8438 | 0 | -0.1769 | 11.484 |
| 50 | loss limit | 42 | 1331.48 | -0.1568 | 11.2447 | 104.712 | 0.8989 | 0.1011 | 0 | 0.0011 | 0.2902 | 5.8444 | 0 | -0.1659 | 11.524 |
| 52 | nominal | 52 | 1333.12 | -0.1592 | 11.1525 | 102.932 | 0.8979 | 0.1021 | 0 | 0.0012 | 0.2933 | 5.8443 | 0 | -0.1684 | 11.4307 |
| 52 | stow limit | 60 | 1278.5 | -0.1686 | 11.2031 | 103.278 | 0.8906 | 0.1094 | 0 | 0.0008 | 0.276 | 5.8437 | 0 | -0.1778 | 11.4926 |
| 52 | loss limit | 44 | 1328.45 | -0.1577 | 11.2522 | 104.823 | 0.8986 | 0.1014 | 0 | 0.0011 | 0.2892 | 5.8444 | 0 | -0.1668 | 11.5321 |
| 54 | nominal | 54 | 1330.15 | -0.1601 | 11.1599 | 103.04 | 0.8976 | 0.1024 | 0 | 0.0012 | 0.2922 | 5.8442 | 0 | -0.1693 | 11.4386 |
| 54 | stow limit | 62 | 1275.49 | -0.1695 | 11.211 | 103.396 | 0.8902 | 0.1098 | 0 | 0.0008 | 0.2748 | 5.8437 | 0 | -0.1786 | 11.5012 |
| 54 | loss limit | 46 | 1325.42 | -0.1586 | 11.2597 | 104.935 | 0.8982 | 0.1018 | 0 | 0.001 | 0.2881 | 5.8443 | 0 | -0.1677 | 11.5402 |
| 56 | nominal | 56 | 1327.18 | -0.161 | 11.1672 | 103.149 | 0.8973 | 0.1027 | 0 | 0.0012 | 0.2912 | 5.8442 | 0 | -0.1702 | 11.4466 |
| 56 | stow limit | 64 | 1272.47 | -0.1704 | 11.219 | 103.514 | 0.8899 | 0.1101 | 0 | 0.0008 | 0.2737 | 5.8436 | 0 | -0.1795 | 11.5098 |
| 56 | loss limit | 48 | 1322.39 | -0.1595 | 11.2672 | 105.048 | 0.8979 | 0.1021 | 0 | 0.001 | 0.287 | 5.8443 | 0 | -0.1685 | 11.5484 |
| 58 | nominal | 58 | 1324.2 | -0.1619 | 11.1746 | 103.259 | 0.897 | 0.103 | 0 | 0.0011 | 0.2901 | 5.8441 | 0 | -0.1711 | 11.4547 |
| 58 | stow limit | 66 | 1269.45 | -0.1713 | 11.227 | 103.633 | 0.8895 | 0.1105 | 0 | 0.0008 | 0.2726 | 5.8436 | 0 | -0.1804 | 11.5185 |
| 58 | loss limit | 50 | 1319.35 | -0.1604 | 11.2748 | 105.161 | 0.8976 | 0.1024 | 0 | 0.001 | 0.286 | 5.8442 | 0 | -0.1694 | 11.5566 |
| 60 | nominal | 60 | 1321.21 | -0.1628 | 11.1821 | 103.37 | 0.8966 | 0.1034 | 0 | 0.0011 | 0.2891 | 5.8441 | 0 | -0.172 | 11.4627 |
| 60 | stow limit | 68 | 1266.42 | -0.1722 | 11.235 | 103.753 | 0.8891 | 0.1109 | 0 | 0.0007 | 0.2715 | 5.8435 | 0 | -0.1813 | 11.5273 |
| 60 | loss limit | 52 | 1316.31 | -0.1613 | 11.2824 | 105.275 | 0.8972 | 0.1028 | 0 | 0.001 | 0.2849 | 5.8441 | 0 | -0.1703 | 11.5649 |
| 62 | nominal | 62 | 1318.23 | -0.1637 | 11.1895 | 103.481 | 0.8963 | 0.1037 | 0 | 0.0011 | 0.288 | 5.844 | 0 | -0.1729 | 11.4709 |
| 62 | stow limit | 70 | 1263.38 | -0.1731 | 11.2431 | 103.874 | 0.8888 | 0.1112 | 0 | 0.0007 | 0.2703 | 5.8435 | 0 | -0.1822 | 11.5361 |
| 62 | loss limit | 54 | 1313.26 | -0.1622 | 11.29 | 105.389 | 0.8969 | 0.1031 | 0 | 0.0009 | 0.2838 | 5.8441 | 0 | -0.1712 | 11.5732 |
| 64 | nominal | 64 | 1315.23 | -0.1646 | 11.1971 | 103.592 | 0.896 | 0.104 | 0 | 0.001 | 0.2869 | 5.844 | 0 | -0.1738 | 11.479 |
| 64 | stow limit | 72 | 1260.34 | -0.174 | 11.2512 | 103.996 | 0.8884 | 0.1116 | 0 | 0.0007 | 0.2692 | 5.8434 | 0 | -0.183 | 11.5449 |
| 64 | loss limit | 56 | 1310.2 | -0.1631 | 11.2977 | 105.505 | 0.8966 | 0.1034 | 0 | 0.0009 | 0.2827 | 5.844 | 0 | -0.1721 | 11.5815 |
| 66 | nominal | 66 | 1312.23 | -0.1655 | 11.2046 | 103.704 | 0.8956 | 0.1044 | 0 | 0.001 | 0.2858 | 5.8439 | 0 | -0.1746 | 11.4872 |
| 66 | stow limit | 74 | 1257.29 | -0.1749 | 11.2594 | 104.118 | 0.888 | 0.112 | 0 | 0.0007 | 0.2681 | 5.8434 | 0 | -0.1839 | 11.5538 |
| 66 | loss limit | 58 | 1307.14 | -0.164 | 11.3054 | 105.621 | 0.8962 | 0.1038 | 0 | 0.0009 | 0.2816 | 5.844 | 0 | -0.173 | 11.5899 |
| 68 | nominal | 68 | 1309.23 | -0.1664 | 11.2122 | 103.817 | 0.8953 | 0.1047 | 0 | 0.001 | 0.2848 | 5.8439 | 0 | -0.1755 | 11.4955 |
| 68 | stow limit | 76 | 1254.24 | -0.1758 | 11.2676 | 104.24 | 0.8877 | 0.1123 | 0 | 0.0007 | 0.2669 | 5.8433 | 0 | -0.1848 | 11.5627 |
| 68 | loss limit | 60 | 1304.07 | -0.1649 | 11.3132 | 105.737 | 0.8959 | 0.1041 | 0 | 0.0009 | 0.2805 | 5.8439 | 0 | -0.1739 | 11.5984 |
| 70 | nominal | 70 | 1306.22 | -0.1673 | 11.2198 | 103.931 | 0.895 | 0.105 | 0 | 0.001 | 0.2837 | 5.8438 | 0 | -0.1764 | 11.5038 |
| 70 | stow limit | 78 | 1251.18 | -0.1767 | 11.2758 | 104.364 | 0.8873 | 0.1127 | 0 | 0.0006 | 0.2658 | 5.8433 | 0 | -0.1857 | 11.5717 |
| 70 | loss limit | 62 | 1301 | -0.1658 | 11.321 | 105.854 | 0.8956 | 0.1044 | 0 | 0.0008 | 0.2794 | 5.8439 | 0 | -0.1748 | 11.6068 |
| 72 | nominal | 72 | 1303.2 | -0.1682 | 11.2275 | 104.045 | 0.8946 | 0.1054 | 0 | 0.0009 | 0.2826 | 5.8437 | 0 | -0.1773 | 11.5121 |
| 72 | stow limit | 80 | 1248.12 | -0.1776 | 11.2841 | 104.489 | 0.8869 | 0.1131 | 0 | 0.0006 | 0.2646 | 5.8432 | 0 | -0.1866 | 11.5807 |
| 72 | loss limit | 64 | 1297.92 | -0.1667 | 11.3288 | 105.972 | 0.8952 | 0.1048 | 0 | 0.0008 | 0.2783 | 5.8438 | 0 | -0.1757 | 11.6154 |
| 74 | nominal | 74 | 1300.18 | -0.1691 | 11.2352 | 104.16 | 0.8943 | 0.1057 | 0 | 0.0009 | 0.2815 | 5.8437 | 0 | -0.1782 | 11.5205 |
| 74 | stow limit | 82 | 1245.05 | -0.1785 | 11.2924 | 104.614 | 0.8865 | 0.1135 | 0 | 0.0006 | 0.2635 | 5.8431 | 0 | -0.1874 | 11.5898 |
| 74 | loss limit | 66 | 1294.84 | -0.1676 | 11.3367 | 106.091 | 0.8949 | 0.1051 | 0 | 0.0008 | 0.2772 | 5.8438 | 0 | -0.1766 | 11.6239 |
| 76 | nominal | 76 | 1297.15 | -0.17 | 11.2429 | 104.276 | 0.8939 | 0.1061 | 0 | 0.0009 | 0.2804 | 5.8436 | 0 | -0.1791 | 11.5289 |
| 76 | stow limit | 84 | 1241.97 | -0.1794 | 11.3008 | 104.74 | 0.8862 | 0.1138 | 0 | 0.0006 | 0.2623 | 5.8431 | 0 | -0.1883 | 11.5989 |

… (69 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Limit\_modes**

| Limits of manufacture: 32 combinations of the tower and glass limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey headings: pasted from the script file of the same name. Dark headings: live formulas. Tension ±8 g, core diameter ±1 %, core, cladding and overclad index ±0.005 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tension\_g | core\_size | core\_index | clad\_index | over\_index | LP11\_cutoff\_nm | eff\_delta\_1550 | MFD\_1550 | Aeff\_1550 | G\_core\_1550 | G\_clad\_1550 | G\_over\_1550 | A2\_1550 | gamma\_1550 | beta\_1550 | edge\_1550 |
| 52 | -1 | -1 | -1 | -1 | 1319.89 | -0.1661 | 11.0971 | 101.707 | 0.8953 | 0.1047 | 0 | 0.0012 | 0.2911 | 5.8439 | 0 |
| 52 | -1 | -1 | -1 | 1 | 1282.82 | -0.1661 | 11.0971 | 101.707 | 0.8953 | 0.1047 | 0 | 0.0007 | 0.2791 | 5.8439 | 0 |
| 52 | -1 | -1 | 1 | -1 | 1328.32 | -0.165 | 11.1718 | 102.813 | 0.892 | 0.108 | 0 | 0.0017 | 0.2923 | 5.8439 | 0 |
| 52 | -1 | -1 | 1 | 1 | 1290.5 | -0.165 | 11.1718 | 102.813 | 0.892 | 0.108 | 0 | 0.0009 | 0.2804 | 5.8439 | 0 |
| 52 | -1 | 1 | -1 | -1 | 1348.83 | -0.1571 | 11.0255 | 100.657 | 0.8985 | 0.1015 | 0 | 0.0015 | 0.3014 | 5.8444 | 0 |
| 52 | -1 | 1 | -1 | 1 | 1312.13 | -0.1571 | 11.0255 | 100.657 | 0.8985 | 0.1015 | 0 | 0.0008 | 0.2899 | 5.8444 | 0 |
| 52 | -1 | 1 | 1 | -1 | 1357.4 | -0.1561 | 11.0968 | 101.703 | 0.8953 | 0.1047 | 0 | 0.0021 | 0.3026 | 5.8445 | 0 |
| 52 | -1 | 1 | 1 | 1 | 1319.95 | -0.1561 | 11.0968 | 101.703 | 0.8953 | 0.1047 | 0 | 0.0012 | 0.2911 | 5.8445 | 0 |
| 52 | 1 | -1 | -1 | -1 | 1346.27 | -0.1623 | 11.2087 | 104.175 | 0.9004 | 0.0996 | 0 | 0.0012 | 0.2955 | 5.8441 | 0 |
| 52 | 1 | -1 | -1 | 1 | 1308.47 | -0.1623 | 11.2087 | 104.175 | 0.9004 | 0.0996 | 0 | 0.0007 | 0.2837 | 5.8441 | 0 |
| 52 | 1 | -1 | 1 | -1 | 1354.87 | -0.1613 | 11.2824 | 105.275 | 0.8972 | 0.1028 | 0 | 0.0017 | 0.2966 | 5.8441 | 0 |
| 52 | 1 | -1 | 1 | 1 | 1316.31 | -0.1613 | 11.2824 | 105.275 | 0.8972 | 0.1028 | 0 | 0.001 | 0.2849 | 5.8441 | 0 |
| 52 | 1 | 1 | -1 | -1 | 1375.79 | -0.1533 | 11.1381 | 103.129 | 0.9035 | 0.0965 | 0 | 0.0016 | 0.3057 | 5.8446 | 0 |
| 52 | 1 | 1 | -1 | 1 | 1338.37 | -0.1533 | 11.1381 | 103.129 | 0.9035 | 0.0965 | 0 | 0.0009 | 0.2943 | 5.8446 | 0 |
| 52 | 1 | 1 | 1 | -1 | 1384.52 | -0.1523 | 11.2084 | 104.171 | 0.9005 | 0.0995 | 0 | 0.0022 | 0.3068 | 5.8447 | 0 |
| 52 | 1 | 1 | 1 | 1 | 1346.34 | -0.1523 | 11.2084 | 104.171 | 0.9005 | 0.0995 | 0 | 0.0012 | 0.2955 | 5.8447 | 0 |
| 68 | -1 | -1 | -1 | -1 | 1296.23 | -0.1733 | 11.1572 | 102.595 | 0.8926 | 0.1074 | 0 | 0.001 | 0.2825 | 5.8434 | 0 |
| 68 | -1 | -1 | -1 | 1 | 1258.85 | -0.1733 | 11.1572 | 102.595 | 0.8926 | 0.1074 | 0 | 0.0005 | 0.2701 | 5.8434 | 0 |
| 68 | -1 | -1 | 1 | -1 | 1304.56 | -0.1722 | 11.235 | 103.753 | 0.8891 | 0.1109 | 0 | 0.0014 | 0.2838 | 5.8435 | 0 |
| 68 | -1 | -1 | 1 | 1 | 1266.42 | -0.1722 | 11.235 | 103.753 | 0.8891 | 0.1109 | 0 | 0.0007 | 0.2715 | 5.8435 | 0 |
| 68 | -1 | 1 | -1 | -1 | 1325.58 | -0.1643 | 11.0828 | 101.497 | 0.896 | 0.104 | 0 | 0.0012 | 0.2931 | 5.844 | 0 |
| 68 | -1 | 1 | -1 | 1 | 1288.59 | -0.1643 | 11.0828 | 101.497 | 0.896 | 0.104 | 0 | 0.0007 | 0.2812 | 5.844 | 0 |
| 68 | -1 | 1 | 1 | -1 | 1334.04 | -0.1633 | 11.1569 | 102.591 | 0.8926 | 0.1074 | 0 | 0.0017 | 0.2943 | 5.844 | 0 |
| 68 | -1 | 1 | 1 | 1 | 1296.3 | -0.1633 | 11.1569 | 102.591 | 0.8926 | 0.1074 | 0 | 0.001 | 0.2825 | 5.844 | 0 |
| 68 | 1 | -1 | -1 | -1 | 1322.15 | -0.1696 | 11.2679 | 105.058 | 0.8979 | 0.1021 | 0 | 0.001 | 0.2869 | 5.8437 | 0 |
| 68 | 1 | -1 | -1 | 1 | 1284.03 | -0.1696 | 11.2679 | 105.058 | 0.8979 | 0.1021 | 0 | 0.0005 | 0.2748 | 5.8437 | 0 |
| 68 | 1 | -1 | 1 | -1 | 1330.64 | -0.1685 | 11.3446 | 106.21 | 0.8945 | 0.1055 | 0 | 0.0014 | 0.2882 | 5.8437 | 0 |
| 68 | 1 | -1 | 1 | 1 | 1291.75 | -0.1685 | 11.3446 | 106.21 | 0.8945 | 0.1055 | 0 | 0.0008 | 0.2761 | 5.8437 | 0 |
| 68 | 1 | 1 | -1 | -1 | 1352.08 | -0.1606 | 11.1946 | 103.966 | 0.901 | 0.099 | 0 | 0.0013 | 0.2975 | 5.8442 | 0 |
| 68 | 1 | 1 | -1 | 1 | 1314.35 | -0.1606 | 11.1946 | 103.966 | 0.901 | 0.099 | 0 | 0.0007 | 0.2858 | 5.8442 | 0 |
| 68 | 1 | 1 | 1 | -1 | 1360.71 | -0.1596 | 11.2676 | 105.054 | 0.8979 | 0.1021 | 0 | 0.0018 | 0.2986 | 5.8443 | 0 |
| 68 | 1 | 1 | 1 | 1 | 1322.22 | -0.1596 | 11.2676 | 105.054 | 0.8979 | 0.1021 | 0 | 0.001 | 0.287 | 5.8443 | 0 |
| MIN |   |   |   |   |   |   | 11.0255 | 100.657 |   |   |   |   |   |   |   |
| MAX |   |   |   |   |   |   | 11.3446 | 106.21 |   |   |   |   |   |   |   |
| Stow at the worst case if the bend formula is as far out as it was in the worst trial, dB |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stow at the worst case with the full 25 % of DP-014 s.5 against us, dB |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Screen**

| Glass combinations: all 30, one line each |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each figure is the best that combination reaches at any tension from 48 to 152 g (nominal), so a line failed here fails at every tension. |   |   |   |   |   |   |   |   |   |   |   |
| Rod lot | Tube lot | Core in fiber, µm | Leakage at 1550, least, dB/km | Installed 1550, least, dB | Stow 1625, least, dB | 100 turns R30, least, dB | Cable cutoff, least, nm | Aeff, greatest, µm² | Tensions that meet 3.1 to 3.4 (of 14) | Result | Reason |
| PR-2196 | FT-24 | 8.2079 | 0 | 21.6716 | 0 | 0 | 2578.78 | 80.4596 | 0 | Dropped | Undoped rod cladding inside a fluorine tube guides its own modes. Multimode. |
| PR-2196 | FT-28 | 8.4667 | 0 | 21.7242 | 0 | 0 | 2872.77 | 81.6538 | 0 | Dropped | Undoped rod cladding inside a fluorine tube guides its own modes. Multimode. |
| PR-2196 | FT-30 | 5.7548 | 0 | 21.1889 | 0 | 0 | 2026.77 | 86.7271 | 0 | Dropped | Undoped rod cladding inside a fluorine tube guides its own modes. Multimode. |
| PR-2196 | UT-66 | 8.2079 | 0 | 21.7094 | 0.1415 | 0.0032 | 1197.41 | 80.4609 | 0 | Dropped | NL-125. Germania core scatters more. Too lossy. |
| PR-2196 | UT-70 | 9.4244 | 0 | 21.9192 | 0.0025 | 0 | 1372.83 | 87.5058 | 0 | Dropped | Bends well, but germania core is too lossy. |
| PR-2204 | FT-24 | 11.456 | 0 | 22.0159 | 1.5487 | 1.2788 | 950.837 | 119.695 | 0 | Dropped | Overclad index too close to the mode. Over 3.1 and 3.2 at every tension. |
| PR-2204 | FT-28 | 11.8172 | 0 | 20.9773 | 0.0348 | 0.0008 | 1177.18 | 123.154 | 0 | Dropped | Over 3.1 at every tension, and over 3.2 where the loss is least. |
| PR-2204 | FT-30 | 8.0322 | 0 | 49.3038 | 47.0329 | 71.2688 | 851.895 | 101.7 | 0 | Dropped | Thick tube leaves a small core. Bend loss far over 3.2. |
| PR-2204 | UT-66 | 11.456 | 113.291 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2204 | UT-70 | 13.1539 | 5.2919 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2211 | FT-24 | 11.3883 | 0 | 20.898 | 0.3738 | 0.5738 | 906.229 | 105.592 | 0 | Dropped | Overclad index too close to the mode. Over 3.1 and 3.2 at every tension. |
| PR-2211 | FT-28 | 11.7472 | 0 | 20.5207 | 0.0119 | 0.0006 | 1101.19 | 109.226 | 6 | RELEASED | Holds 3.1 to 3.4 at nominal and at limits. Gives up 3.5. |
| PR-2211 | FT-30 | 7.9846 | 0 | 48.2379 | 42.2188 | 193.375 | 789.364 | 81.4213 | 0 | Dropped | Thick tube leaves a small core. Bend loss far over 3.2. |
| PR-2211 | UT-66 | 11.3883 | 15.9738 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2211 | UT-70 | 13.0761 | 0.548 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2217 | FT-24 | 12.389 | 0 | 22.3945 | 1.233 | 0.2962 | 1068.56 | 140.597 | 0 | Dropped | Overclad index too close to the mode. Over 3.1 and 3.2 at every tension. |
| PR-2217 | FT-28 | 12.7795 | 0 | 21.678 | 0.0152 | 0.0001 | 1366.58 | 144.626 | 0 | Dropped | Holds 3.5, loses 3.1 at every tension, and cannot hold 3.2 and 3.4 at one tension. |
| PR-2217 | FT-30 | 8.6863 | 0 | 25.7263 | 8.7299 | 2.2834 | 1027.2 | 119.365 | 0 | Dropped | Thick tube leaves a small core. Bend loss far over 3.2. |
| PR-2217 | UT-66 | 12.389 | 294.153 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2217 | UT-70 | 14.2251 | 17.6889 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2219 | FT-24 | 16.5803 | 0 | 23.2529 | 0.0126 | 0.0002 | 1360.97 | 181.052 | 0 | Dropped | Core too large. Cabling and splice loss lose 3.1; cutoff over 3.4 below about 101 g. |
| PR-2219 | FT-28 | 17.103 | 0 | 23.6753 | 0.0001 | 0 | 1677.34 | 188.999 | 0 | Dropped | Core too large. Multimode, and loses 3.1. |
| PR-2219 | FT-30 | 11.6249 | 0 | 20.8408 | 0.0223 | 0.0002 | 1213.33 | 118.962 | 0 | Dropped | Close to 3.1 until the water tail measured on T-06 is added (row below table). |
| PR-2219 | UT-66 | 16.5803 | 56.1465 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2219 | UT-70 | 19.0376 | 3.6994 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2226 | FT-24 | 8.5477 | 0 | 28.5852 | 2.8571 | 40.5826 | 777.405 | 87.0358 | 0 | Dropped | Core too small in this tube. Weakly guided or not guided, bend loss far over 3.2. |
| PR-2226 | FT-28 | 8.8172 | 0 | 23.8672 | 5.2377 | 8.3558 | 861.558 | 96.0373 | 0 | Dropped | Core too small in this tube. Weakly guided or not guided, bend loss far over 3.2. |
| PR-2226 | FT-30 | 5.9931 | - | - | - | - | - | - | 0 | Dropped | Core too small in this tube. Weakly guided or not guided, bend loss far over 3.2. |
| PR-2226 | UT-66 | 8.5477 | 299.882 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
| PR-2226 | UT-70 | 9.8145 | 10.7716 | - | - | - | - | - | 0 | Dropped | Undoped tube sits above the mode index. Light leaks out, as in T-07 and T-08. |
|   |   |   |   | 22.828 | Installed loss, dB, for PR-2219 in FT-30 with the water tail measured on T-06 added |   |   |   |   |   |   |
| Lots PR-2188 and FT-26, used on T-01 to T-04, are consumed and were not considered. FS-41 sleeves are used up. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Line\_3.5**

| Line 3.5: what 125 µm² buys and what it costs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Nonlinear phase φ = γ P Leff, γ = 2π n2 / (λ Aeff). n2 = 2.2e-20 m²/W is a textbook value, not a Yellow Mill record. |   |   |   |   |   |   |   |
| Case | Carriers | Launch per carrier, dBm | Total power, mW | Aeff, µm² | γ, 1/(W km) | Leff, km | Phase, rad |
| Rev A plan, 125 µm² | 8 | 13 | 159.621 | 125 | 0.7134 | 25.5011 | 2.9041 |
| Rev B plan, 125 µm² | 1 | 4 | 2.5119 | 125 | 0.7134 | 25.5011 | 0.0457 |
| Rev B plan, this fiber | 1 | 4 | 2.5119 | 103.37 | 0.8627 | 25.5011 | 0.0553 |
| Rev A phase / this fiber on the Rev B plan |   |   |   |   |   |   | 52.55 |
| n2, m²/W | 0 |   |   |   |   |   |   |
| Least loss of any fiber that holds 125 µm² |   |   |   |   |   |   |   |
| MFD at about 125 µm² (PR-2217 in FT-24, 48 g), µm | 12.4866 |   |   |   |   |   |   |
| Lowest uncabled loss in the screen (silica core), dB/km | 0.1608 |   |   |   |   |   |   |
| Cabling at that MFD, dB/km | 0.0105 |   |   |   |   |   |   |
| Pigtail splice at that MFD, dB | 0.1744 |   |   |   |   |   |   |
| Installed, no bend loss at all, dB | 21.1597 |   |   |   |   |   |   |
| So 125 µm² and 20.8 dB do not go together in this cable, with stock glass or with new glass of the same kind. |   |   |   |   |   |   |   |
| Released combination (PR-2211 in FT-28) against the one that holds 3.5 (PR-2217 in FT-28) |   |   |   |   |   |   |   |
| Least installed loss of PR-2217 in FT-28, dB | 21.678 |   |   |   |   |   |   |
| Over line 3.1 by, dB | 0.878 |   |   |   |   |   |   |
| Received power at 1550 nm, this fiber, dBm | -16.615 |   |   |   |   |   |   |

**Sheet: Hold\_PR-2211**

| Why T-07 and T-08 were lossy: leakage into the undoped tube |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The mode sits below the index of the undoped overclad (UT-66), so light tunnels out through the fluorine cladding. Normal glass loss comes from T-01 to T-04. Nothing was fitted to T-07 or T-08. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| λ, nm | T-07 measured | T-07 normal glass | T-07 leakage calculated | T-07 total calculated | T-07 measured − calculated | T-08 measured | T-08 normal glass | T-08 leakage calculated | T-08 total calculated | T-08 measured − calculated | Summary |   |   |   |   |
| 1250 | 0.3287 | 0.3293 | 0.0002 | 0.3295 | -0.0008 | 0.3309 | 0.3324 | 0.0001 | 0.3325 | -0.0016 | λ, nm | T-07 measured | T-07 calculated | T-08 measured | T-08 calculated |
| 1255 | 0.324 | 0.3242 | 0.0003 | 0.3245 | -0.0005 | 0.3276 | 0.3273 | 0.0001 | 0.3273 | 0.0003 | 1310 | 0.2749 | 0.2752 | 0.2775 | 0.2775 |
| 1260 | 0.32 | 0.3192 | 0.0003 | 0.3195 | 0.0005 | 0.3201 | 0.3222 | 0.0001 | 0.3223 | -0.0022 | 1510 | 0.2733 | 0.2746 | 0.214 | 0.2142 |
| 1265 | 0.3153 | 0.3142 | 0.0003 | 0.3146 | 0.0007 | 0.3176 | 0.3173 | 0.0001 | 0.3174 | 0.0002 | 1550 | 0.3939 | 0.3964 | 0.2652 | 0.2647 |
| 1270 | 0.3103 | 0.3094 | 0.0004 | 0.3098 | 0.0005 | 0.3132 | 0.3125 | 0.0001 | 0.3126 | 0.0006 | 1600 | 0.7545 | 0.7598 | 0.433 | 0.4357 |
| 1275 | 0.306 | 0.3047 | 0.0005 | 0.3051 | 0.0009 | 0.3096 | 0.3078 | 0.0002 | 0.3079 | 0.0017 | 1625 | 1.0903 | 1.099 | 0.6004 | 0.6031 |
| 1280 | 0.3017 | 0.3 | 0.0005 | 0.3006 | 0.0011 | 0.3032 | 0.3031 | 0.0002 | 0.3033 | -0.0001 |   |   |   |   |   |
| 1285 | 0.2965 | 0.2955 | 0.0006 | 0.2961 | 0.0004 | 0.2983 | 0.2986 | 0.0002 | 0.2988 | -0.0005 | In FT-28 the overclad is at −0.285 % and the mode at (%): |   |   |   |   |
| 1290 | 0.2915 | 0.291 | 0.0007 | 0.2917 | -0.0002 | 0.2933 | 0.2941 | 0.0002 | 0.2944 | -0.0011 | -0.1628 | The mode is above the overclad, so it is guided and this loss does not exist. |   |   |   |
| 1295 | 0.2871 | 0.2867 | 0.0008 | 0.2874 | -0.0003 | 0.2908 | 0.2897 | 0.0003 | 0.29 | 0.0008 |   |   |   |   |   |
| 1300 | 0.2831 | 0.2824 | 0.0009 | 0.2833 | -0.0002 | 0.2862 | 0.2855 | 0.0003 | 0.2858 | 0.0004 |   |   |   |   |   |
| 1305 | 0.2785 | 0.2782 | 0.001 | 0.2792 | -0.0007 | 0.2805 | 0.2812 | 0.0004 | 0.2816 | -0.0011 |   |   |   |   |   |
| 1310 | 0.2749 | 0.274 | 0.0012 | 0.2752 | -0.0003 | 0.2775 | 0.2771 | 0.0004 | 0.2775 | -0 |   |   |   |   |   |
| 1315 | 0.2722 | 0.27 | 0.0013 | 0.2713 | 0.0009 | 0.2746 | 0.2731 | 0.0005 | 0.2735 | 0.0011 |   |   |   |   |   |
| 1320 | 0.2669 | 0.266 | 0.0015 | 0.2675 | -0.0006 | 0.2688 | 0.2691 | 0.0005 | 0.2696 | -0.0008 |   |   |   |   |   |
| 1325 | 0.2661 | 0.2621 | 0.0017 | 0.2638 | 0.0023 | 0.2664 | 0.2652 | 0.0006 | 0.2658 | 0.0006 |   |   |   |   |   |
| 1330 | 0.2605 | 0.2583 | 0.0019 | 0.2602 | 0.0003 | 0.262 | 0.2614 | 0.0007 | 0.2621 | -0.0001 |   |   |   |   |   |
| 1335 | 0.2574 | 0.2545 | 0.0022 | 0.2567 | 0.0007 | 0.2596 | 0.2576 | 0.0008 | 0.2584 | 0.0012 |   |   |   |   |   |
| 1340 | 0.2553 | 0.2509 | 0.0025 | 0.2534 | 0.0019 | 0.2562 | 0.254 | 0.0009 | 0.2549 | 0.0013 |   |   |   |   |   |
| 1345 | 0.2512 | 0.2473 | 0.0028 | 0.2501 | 0.0011 | 0.2532 | 0.2504 | 0.001 | 0.2514 | 0.0018 |   |   |   |   |   |
| 1350 | 0.2486 | 0.2437 | 0.0032 | 0.2469 | 0.0017 | 0.2506 | 0.2468 | 0.0012 | 0.248 | 0.0026 |   |   |   |   |   |
| 1355 | 0.2462 | 0.2403 | 0.0036 | 0.2439 | 0.0023 | 0.249 | 0.2434 | 0.0013 | 0.2447 | 0.0043 |   |   |   |   |   |
| 1360 | 0.2449 | 0.2369 | 0.0041 | 0.2409 | 0.004 | 0.246 | 0.24 | 0.0015 | 0.2415 | 0.0045 |   |   |   |   |   |
| 1365 | 0.2458 | 0.2335 | 0.0046 | 0.2381 | 0.0077 | 0.2467 | 0.2366 | 0.0017 | 0.2384 | 0.0083 |   |   |   |   |   |
| 1370 | 0.2478 | 0.2303 | 0.0052 | 0.2354 | 0.0124 | 0.2484 | 0.2334 | 0.0019 | 0.2353 | 0.0131 |   |   |   |   |   |
| 1375 | 0.258 | 0.2271 | 0.0058 | 0.2329 | 0.0251 | 0.2554 | 0.2302 | 0.0022 | 0.2324 | 0.023 |   |   |   |   |   |
| 1380 | 0.2793 | 0.2239 | 0.0066 | 0.2305 | 0.0488 | 0.2772 | 0.227 | 0.0025 | 0.2295 | 0.0477 |   |   |   |   |   |
| 1385 | 0.289 | 0.2208 | 0.0074 | 0.2282 | 0.0608 | 0.286 | 0.224 | 0.0028 | 0.2268 | 0.0592 |   |   |   |   |   |
| 1390 | 0.2741 | 0.2178 | 0.0083 | 0.2261 | 0.048 | 0.2712 | 0.221 | 0.0032 | 0.2241 | 0.0471 |   |   |   |   |   |
| 1395 | 0.2595 | 0.2149 | 0.0093 | 0.2242 | 0.0353 | 0.2541 | 0.218 | 0.0036 | 0.2216 | 0.0325 |   |   |   |   |   |
| 1400 | 0.2462 | 0.212 | 0.0104 | 0.2224 | 0.0238 | 0.2446 | 0.2151 | 0.004 | 0.2191 | 0.0255 |   |   |   |   |   |
| 1405 | 0.2401 | 0.2092 | 0.0117 | 0.2209 | 0.0192 | 0.2368 | 0.2123 | 0.0045 | 0.2168 | 0.02 |   |   |   |   |   |
| 1410 | 0.2351 | 0.2064 | 0.0131 | 0.2195 | 0.0156 | 0.2312 | 0.2095 | 0.0051 | 0.2146 | 0.0166 |   |   |   |   |   |
| 1415 | 0.2312 | 0.2037 | 0.0147 | 0.2184 | 0.0128 | 0.2242 | 0.2069 | 0.0057 | 0.2125 | 0.0117 |   |   |   |   |   |
| 1420 | 0.2275 | 0.2011 | 0.0164 | 0.2175 | 0.01 | 0.2211 | 0.2042 | 0.0064 | 0.2106 | 0.0105 |   |   |   |   |   |
| 1425 | 0.2243 | 0.1985 | 0.0183 | 0.2168 | 0.0075 | 0.2171 | 0.2017 | 0.0071 | 0.2088 | 0.0083 |   |   |   |   |   |
| 1430 | 0.2229 | 0.196 | 0.0205 | 0.2165 | 0.0064 | 0.2134 | 0.1991 | 0.008 | 0.2072 | 0.0062 |   |   |   |   |   |
| 1435 | 0.2204 | 0.1936 | 0.0228 | 0.2164 | 0.004 | 0.2098 | 0.1967 | 0.009 | 0.2057 | 0.0041 |   |   |   |   |   |
| 1440 | 0.2204 | 0.1912 | 0.0254 | 0.2166 | 0.0038 | 0.2075 | 0.1943 | 0.01 | 0.2044 | 0.0031 |   |   |   |   |   |
| 1445 | 0.2209 | 0.1889 | 0.0283 | 0.2172 | 0.0037 | 0.2052 | 0.192 | 0.0112 | 0.2032 | 0.002 |   |   |   |   |   |
| 1450 | 0.2216 | 0.1867 | 0.0316 | 0.2182 | 0.0034 | 0.2053 | 0.1898 | 0.0125 | 0.2023 | 0.003 |   |   |   |   |   |
| 1455 | 0.2211 | 0.1845 | 0.0351 | 0.2196 | 0.0015 | 0.2041 | 0.1876 | 0.014 | 0.2016 | 0.0025 |   |   |   |   |   |
| 1460 | 0.2238 | 0.1824 | 0.039 | 0.2214 | 0.0024 | 0.201 | 0.1856 | 0.0156 | 0.2011 | -0.0001 |   |   |   |   |   |
| 1465 | 0.2242 | 0.1804 | 0.0433 | 0.2237 | 0.0005 | 0.2022 | 0.1835 | 0.0174 | 0.2009 | 0.0013 |   |   |   |   |   |
| 1470 | 0.2253 | 0.1785 | 0.0481 | 0.2266 | -0.0013 | 0.2012 | 0.1816 | 0.0193 | 0.201 | 0.0002 |   |   |   |   |   |
| 1475 | 0.2302 | 0.1766 | 0.0534 | 0.23 | 0.0002 | 0.2028 | 0.1798 | 0.0215 | 0.2013 | 0.0015 |   |   |   |   |   |
| 1480 | 0.2343 | 0.1748 | 0.0592 | 0.234 | 0.0003 | 0.2032 | 0.178 | 0.0239 | 0.2019 | 0.0013 |   |   |   |   |   |
| 1485 | 0.2392 | 0.1732 | 0.0655 | 0.2387 | 0.0005 | 0.2039 | 0.1763 | 0.0266 | 0.2029 | 0.001 |   |   |   |   |   |
| 1490 | 0.243 | 0.1716 | 0.0726 | 0.2442 | -0.0012 | 0.2038 | 0.1748 | 0.0296 | 0.2043 | -0.0005 |   |   |   |   |   |
| 1495 | 0.2496 | 0.1701 | 0.0803 | 0.2504 | -0.0008 | 0.2072 | 0.1733 | 0.0328 | 0.2061 | 0.0011 |   |   |   |   |   |
| 1500 | 0.2584 | 0.1688 | 0.0887 | 0.2575 | 0.0009 | 0.2081 | 0.1719 | 0.0364 | 0.2083 | -0.0002 |   |   |   |   |   |
| 1505 | 0.2678 | 0.1675 | 0.098 | 0.2655 | 0.0023 | 0.2108 | 0.1707 | 0.0403 | 0.211 | -0.0002 |   |   |   |   |   |
| 1510 | 0.2733 | 0.1664 | 0.1082 | 0.2746 | -0.0013 | 0.214 | 0.1695 | 0.0447 | 0.2142 | -0.0002 |   |   |   |   |   |
| 1515 | 0.2839 | 0.1654 | 0.1194 | 0.2848 | -0.0009 | 0.2184 | 0.1685 | 0.0494 | 0.218 | 0.0004 |   |   |   |   |   |
| 1520 | 0.2951 | 0.1645 | 0.1317 | 0.2962 | -0.0011 | 0.222 | 0.1677 | 0.0547 | 0.2223 | -0.0003 |   |   |   |   |   |
| 1525 | 0.3085 | 0.1638 | 0.1451 | 0.3089 | -0.0004 | 0.2269 | 0.1669 | 0.0604 | 0.2274 | -0.0005 |   |   |   |   |   |
| 1530 | 0.3206 | 0.1632 | 0.1598 | 0.323 | -0.0024 | 0.2326 | 0.1664 | 0.0668 | 0.2331 | -0.0005 |   |   |   |   |   |

… (24 more rows in the original file)

(2 charts on this sheet)

**Sheet: Acceptance**

| Figures used on the build and draw sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ranges are the least and greatest of the 32 cases on Limit\_modes. |   |   |   |   |   |   |
| Measurement | Nominal | Least | Greatest | Unit | ln(tension) | Furnace, C |
| Core diameter in fiber | 11.7472 | 11.6298 | 11.8647 | µm | 3.8067 | 2195 |
| Core delta in fiber (RNF) | -0.0302 | -0.0392 | -0.0211 | % | 4.382 | 2120 |
| MFD 1550 nm | 11.1821 | 11.0255 | 11.3446 | µm | 4.7449 | 2065 |
| Aeff 1550 nm | 103.37 | 100.657 | 106.21 | µm² | 5.0106 | 2025 |
| Cable cutoff | 1235.34 | 1177.02 | 1294.53 | nm | 4.4427 | 2110 |
| Stow per housing, 1625 nm | 0.0214 | 0.0041 | 0.0964 | dB | 4.4427 | 2110 |
| 100 turns R30, 1625 nm | 0.0016 | 0.0001 | 0.0205 | dB | 3.8067 | 2190 |
| 7.5 m on Ø38, 1625 nm (ten housings) | 0.2136 | 0.0407 | 0.9639 | dB |   |   |
| Uncabled loss 1550 nm | 0.1634 | 0.1626 | 0.1645 | dB/km |   |   |
| Uncabled loss 1625 nm | 0.2057 | 0.2049 | 0.2068 | dB/km |   |   |
| Uncabled loss that uses up line 3.1, 1550 nm |   |   | 0.1649 | dB/km |   |   |
| Furnace at 320 m/min for the design tension | 2155.24 |   |   | C |   |   |
| Furnace figure is a starting point from the seven silica-core draws at 320 m/min. Tension is what is set. |   |   |   |   |   |   |

… (9 more sheets in the original file: Trial\_modes, Loss\_fit, Screen\_modes, Rec\_Route, Rec\_RNF, Rec\_Cabling, Rec\_Trials, Rec\_Rods, Rec\_Tubes)

## PGS-2287\_design\_release.pdf

[Open the file](output/PGS-2287_design_release.pdf) · PDF, 403 KB

```
--- page 1 of 6 ---
PGS-2287 design release, 13 November 2026
Page 1
PGS-2287 trunk fiber: design release
Yellow Mill Cable & Fiber, Bridgeport, CT. For Plum Gut Subsea LLC, purchase order PGS-PO-11640. 13 November 2026.
Answers PGS-2287-FRS Rev B, route list rev 3 and drawing HSG-40-112 rev 2.
Core rod PR-2211 in overclad tube FT-28, drawn at 60 g. It is a pure-silica-core fiber and all of the glass is on the
floor. Predicted installed loss at 1550 nm is 20.6 dB against your 20.8 dB, and 20.78 dB with every tower and glass
tolerance at its worst. Each housing costs 0.02 dB at 1625 nm and no more than 0.096 dB at the same limits, so the
shore OTDR sees through both.
Line
Property
Your limit
Predicted
At limits
Held?
3.1
Installed loss, 1550 nm
20.8 dB max
20.61 dB
20.78 dB
Yes
3.2
Stowed loss per housing, 1625 nm
0.10 dB max
0.021 dB
0.096 dB
Yes
3.3
100 turns at 30 mm radius, 1625 nm
0.10 dB max
0.002 dB
0.021 dB
Yes
3.4
Cable cutoff
1480 nm max
1235 nm
1295 nm
Yes
3.5
Effective area, 1550 nm
125 µm² min
103 µm²
100.7 µm²
No. We will hold
100 µm² min
The line we cannot hold
Line 3.5, effective area. We will hold 100 µm² minimum instead of 125. The 125 figure came in with Rev A, when
the plan was eight carriers at +13 dBm. Rev B has one carrier at +4 dBm. The nonlinear phase in this fiber is 0.06
rad, about one fiftieth of what Rev A allowed for. Holding 125 µm² would cost at least 0.9 dB over line 3.1 with the
glass in stock. Details are on page 4.
Needed before glass is pulled on Monday 16 November
Who
What
By
Peter Tesfaye
Lift the QA hold on rod lot PR-2211. The evidence he asked for is on page 6: the loss
in T-07 and T-08 was light leaking into the undoped tube, not contamination.
Without this there is no design. No other glass in stock holds both 3.1 and 3.2.
Fri 13 Nov
Leticia Vasquez
Accept line 3.5 at 100 µm² minimum, in writing.
Fri 13 Nov
Josiah Hill
Do not send the three PR-2211 rods back. All three are needed and there is no
fourth.
Now
Ebony Khoury
After the hold is lifted, move the three rods out of the cage. Reserve the three
full-length FT-28 tubes and tag the chipped one out.
Mon 16 Nov, before
stretching
The risk to know about
The order needs 535 km and three preforms should give 617 km of good fiber. There are exactly three rods and
three sound tubes. If one preform is lost, the other two give about 412 km, which is three fibers over the route but
not four. We therefore build and prove one preform before touching the second rod.
Release signature
Name
Signature
Date
Design
Hiroshi Hudson, Fiber Design
Rod lot PR-2211 released
Peter Tesfaye
Line 3.5 at 100 µm² accepted
Leticia Vasquez, Plum Gut Subsea

--- page 2 of 6 ---
PGS-2287 design release, 13 November 2026
Page 2
1 Index profile of the finished fiber
The ± on core Δ combines ±8 g of tension and ±0.005 % of glass. The other Δ values are supplier or analyzer values with the tower
sheet limits. Coating is the standard dual acrylate, Ø245 µm, outside the glass shown. The lines rising at Ø125 mark its inner edge.
Layer
Glass
Δ, %
Diameter in fiber
Share of light, 1550 nm
Core
Pure silica
−0.030
11.75 µm
89.7 %
Rod cladding
F-silica, PR-2211
−0.410
49.6 µm
10.3 %
Overclad
F-silica, FT-28
−0.285
125.0 µm
below 0.001 %
2 Glass and draw
Step
Value
Core rod
PR-2211, as received: core 8.0 mm, OD 33.8 mm, length 700 mm. Three rods, one per preform
Stretch
To 25.3 ± 0.1 mm OD, 0.7 mm under the tube bore. Core becomes 5.99 mm and length about 1250 mm
Overclad tube
FT-28, 26 × 64 mm, 1000 mm long. Three tubes, one overclad each, no sleeve
Collapse
To 63.7 mm OD (furnace limit 72 mm)
Draw
60 g, held ±8 g, at 320 m/min. Glass 125.0 ± 0.5 µm
Yield
234 km drawn and 206 km good per preform, at 88 %
Why the core is not at its certificate value. A pure-silica core carries the draw tension and its index drops as it
freezes. The index scans of all seven silica-core trials fall on one line, −0.00050 % per gram. At 60 g that is
−0.030 %.

--- page 3 of 6 ---
PGS-2287 design release, 13 November 2026
Page 3
3 Predicted performance against section 3 of the schedule
Line
Property
Limit
1510 nm
1550 nm
1625 nm
At limits
Held?
3.1
Installed loss, dB
20.8 max at
1550
21.0 est.
20.61
25.9 est.
20.78
Yes
3.2
Stowed loss per housing, dB
0.10 max at
1625
0.001
0.004
0.021
0.096
Yes
3.3
100 turns at 30 mm radius, dB
0.10 max at
1625
<0.001
<0.001
0.002
0.021
Yes
3.4
Cable cutoff, nm
1480 max
1235
1295
Yes
3.5
Effective area, µm²
125 min at
1550
101
103
108
100.7
No
Uncabled loss, dB/km
0.167
0.163
0.206
0.165
Loss in cable, dB/km
0.172
0.169
0.212
Mode field diameter, µm
11.04
11.18
11.46
"At limits" applies at the wavelength in the limit column, or 1550 nm for the last rows. It is the worst of 32 cases: tension ±8 g, core size
±1 %, and the index of each of the three glasses ±0.005 %. For line 3.1 that worst case is held over the whole 121 km. Cutoff is one
number for the fiber and sits about 270 nm below the bottom of your supervisory band (1503.5 nm). "est.": our cabling records are at
1550 nm only, so end to end loss at 1510 and 1625 nm is an estimate.
Line
Property
What we will deliver
3.6
Glass diameter
125.0 ± 0.5 µm
3.7
Coating
245 µm dual acrylate, the standard coating used on every trial
3.8
Proof test
100 kpsi over the full length
3.9
Quantity
Four fibers of 120.8 km in five sections each, plus two spare lengths of 26.2 km, the longest
section. 535 km in all
4 Installed loss at 1550 nm, item by item
Item
Quantity
Each
Loss, dB
Where it comes from
Fiber as drawn
120.8 km
0.1634 dB/km
19.738
Fit to T-01 to T-04 cutback, at 60 g
Added in cable
120.8 km
0.0053 dB/km
0.643
Cabling log: nine runs, steel tube, double armor
Factory joints
4
0.03 dB
0.120
DP-014
Pigtail splices
2
0.053 dB
0.106
0.03 dB plus mismatch, 11.2 to 10.4 µm
Stowed fiber
2 housings
0.004 dB
0.008
750 mm on Ø38, 400 mm at R32
Installed loss
20.615
Limit 20.8 dB. Margin 0.19 dB
Fiber length. The route is 117.33 km. Slack, taken segment by segment, makes 120.30 km of cable. The fiber runs
0.4 % longer than the cable in this tube, which makes 120.78 km.
How sure this is. The loss and cabling fits carry about ±0.08 dB, on top of either figure. The margin of 0.19 dB
covers that at nominal. It would not cover it if every tolerance were also at its limit along the whole route at once.
Each spool is measured before it is cabled, and any spool over 0.165 dB/km at 1550 nm is held back.

--- page 4 of 6 ---
PGS-2287 design release, 13 November 2026
Page 4
5 Why 60 g
Two of your lines pull the tension in opposite directions. Less tension leaves a higher core index and less bend loss
in the housings. More tension, up to about 85 g, gives lower loss along the route. At the limits of manufacture 60 g
holds both. Two grams lower misses 3.1 and two grams higher misses 3.2.
We have silica-core trials at 45 and 80 g but not at 60 g, so the first 5 km is a test draw. The bend formula has read
up to 18 % low on the trials. If that happened on fiber at every limit, a housing could reach 0.11 dB. For that reason
every spool is wound on a Ø38 former and measured at 1625 nm, and no spool over the line is shipped.
6 Why effective area is the right line to give up
Optical plan
Carriers
Launch each
Aeff, µm²
Nonlinear phase, rad
Rev A, 14 September
8
+13 dBm
125
2.90
Rev B, 30 October
1
+4 dBm
125
0.046
Rev B with this fiber
1
+4 dBm
103
0.055
What a large area buys. It keeps nonlinear distortion down when there is a lot of power in the fiber. Rev B cut the
total launch power by a factor of 64, revised lines 3.2 and 3.4 to suit, and left 3.5 where it was. At 0.06 rad there is
no penalty worth buying out.
What it costs. Cabling loss rises as about the sixth power of mode field diameter, and the splice to your 10.4 µm
pigtail gets worse. A 125 µm² fiber has a mode field of about 12.5 µm. With our best silica-core loss and no bend
loss at all it comes to 21.2 dB installed. New glass of the same kind would not fix that.
The best we could do with stock. PR-2217 in FT-28 gives about 130 µm² but 21.7 dB at its best tension. It also
cannot hold 3.2 and 3.4 at the same tension: the housing needs less than about 81 g and the cutoff needs more
than about 85 g.
What you would lose later. If you go back to many carriers at high power on this cable, this fiber will reach its
nonlinear limit before a 125 µm² fiber would.

--- page 5 of 6 ---
PGS-2287 design release, 13 November 2026
Page 5
7 Glass combinations considered and dropped
We ran every core rod in stock in every tube in stock: 30 combinations at 14 tensions from 48 to 152 g. Each figure
below is the best that combination reaches at any tension, so a line failed here is failed at every tension. The full
table is in the workbook, sheet Screen.
Rod
Tube
Installed, dB
(max 20.8)
Stow, dB (max
0.10)
Why it was dropped
PR-2211
FT-28
20.52
0.012
Released. At 60 g it holds 3.1 to 3.4
PR-2204
FT-28
20.98
0.035
Released glass and four rods, but over 3.1 at every
tension. Where its loss is least it is over 3.2 as well
PR-2219
FT-30
22.8
0.022
This is trial T-06. Without water it would come to 20.84 dB,
already over. The rod cladding is thin, so water at the
rod-to-tube joint sits close to the light. T-06 shows a 2.6
dB/km water peak with a tail that adds 0.016 dB/km at
1550 nm
PR-2217
FT-28
21.68
0.015
Holds 3.5, loses 3.1 to cabling and splices. Cannot hold
3.2 and 3.4 at one tension
PR-2211
FT-24
20.90
0.37
FT-24 index is too close to the mode. Bend loss on the
Ø38 former
PR-2204,
PR-2217
FT-24
22.0 to 22.4
1.2 to 1.5
Same reason, worse
PR-2219
FT-24, FT-28
23.3 to 23.7
0.000 to 0.013
Core of 17 µm. Cabling and splice loss lose 3.1. Cutoff is
over 3.4 at every tension in FT-28 and below about 101 g
in FT-24
PR-2204,
PR-2211,
PR-2217
FT-30
over 25
9 to 47
The thick tube leaves a core of about 8 µm. Light is held
too weakly to bend
PR-2226
FT-24, FT-28,
FT-30
over 23
over 2.8
Small core in a thick rod, 6 to 9 µm in fiber. In FT-30 it
does not guide at all
All five
silica-core rods
UT-66, UT-70
leaks
leaks
Undoped tube sits above the mode index and light leaks
out along the whole length: 0.5 to 300 dB/km at 1550 nm.
Same fault as T-07 and T-08
PR-2196
UT-66
21.71
0.141
This is NL-125. Germania in the core scatters more. Too
lossy
PR-2196
UT-70
21.92
0.002
Bends well, same loss problem
PR-2196
FT-24, FT-28,
FT-30
21.2 to 21.7
below 0.001
Undoped rod cladding inside a fluorine tube carries light of
its own. Multimode past 2000 nm, and over 3.1
Not in stock, so not considered: PR-2188 and FT-26 (used on T-01 to T-04) and the FS-41 sleeves. Etching or grinding glass to other
sizes is not available, and each preform takes one overclad only.

--- page 6 of 6 ---
PGS-2287 design release, 13 November 2026
Page 6
8 Why the hold on PR-2211 can be lifted (for Peter Tesfaye)
T-07 and T-08 were overclad with UT-66, which is undoped silica. Its index is 0.16 to 0.20 % above the mode.
The fluorine cladding in between is a barrier, not a wall, and light tunnels through it into the tube glass. FT-28 is
doped and sits 0.12 % below the mode, so in this release there is nothing to leak into.
dB/km
T-07 measured
T-07 calculated
T-08 measured
T-08 calculated
1310 nm
0.275
0.275
0.278
0.278
1550 nm
0.394
0.396
0.265
0.265
1600 nm
0.754
0.760
0.433
0.436
1625 nm
1.090
1.099
0.600
0.603
It fits every observation. Loss climbs with wavelength because the mode spreads. It is worse at 85 g than at 45 g
because tension lowers the core index. Rewinding changed nothing because the leak is along the whole fiber. The
normal-glass part of the loss, taken from lot PR-2188, matches both trials at short wavelengths, where metals such
as iron and copper would add loss too. Fe, Cr and Cu are under 1 ppb on the certificate.
What would prove this wrong. If the first 5 km in FT-28 reads above 0.210 dB/km at 1625 nm, we stop with two
rods uncut.
9 Where this departs from DP-014 Rev C
DP-014 was written for germania-core, silica-clad fiber. Two of its steps do not suit this glass, and S. Spencer
should take them into the next revision.
• Core index. DP-014 takes the rod certificate value. We used the value in the drawn fiber, from the index scans.
• Outer medium. DP-014 takes the rod cladding and leaves the overclad out. We entered the overclad as its own
layer. Done the old way, T-01 cutoff comes out near 1820 nm against 1227 measured, and its bend loss about
100,000 times too low.
With both changes the calculation agrees with the six guided trials: mode field within 1 %, cutoff within 0.4 %, bend
loss within 18 %. The 0.935 cutoff ratio holds.
10 Not covered
• Life of the stowed fiber. A Ø38 former puts about 34 kpsi on the glass, a third of the proof level. That comes from
the housing and is the same for any 125 µm fiber. No lifetime calculation has been done.
• OTDR range. One way at 1625 nm is about 26 dB. Check that the shore instrument reaches that with your pulse
width.
• Cabling ends. Section lengths are net. The 82 km surplus covers cutting allowance and extra breaks.
```

## PGS-2287\_modes.py

[Open the file](output/PGS-2287_modes.py) · Python code, 13 KB

```
#!/usr/bin/env python3
"""
PGS-2287 trunk fiber: mode solver behind PGS-2287_calculation_workbook.xlsx

Usage:   python3 PGS-2287_modes.py <folder with the job records> <folder for results>
Needs:   numpy, scipy, pandas, openpyxl

Method (DP-014 Rev C, with the two changes noted as A and B below)
  - Scalar LP wave equation in a circular step-layered profile. The field in each layer is an
    exact pair of Bessel functions; psi and dpsi/dr are matched at each boundary.
  - Index n_i = n_s (1 + delta_i/100), n_s from Malitson's Sellmeier fit for fused silica.
  - A. The core delta of a pure-silica-core fiber is the value in the DRAWN fiber,
       slope x tension, not the rod certificate. Slope is fitted here from the RNF scans.
  - B. The outer medium is the overclad tube, entered as its own layer, not the rod cladding.
  - Where the overclad index is above the mode index (trials T-07, T-08) there is no guided mode.
    The complex propagation constant is found with an outgoing Hankel wave in the overclad and
    the imaginary part gives the leakage loss.

Each results file (.csv) is pasted unchanged into the workbook sheet of the same name.
Lengths in micrometers unless stated. Delta in percent of undoped silica.
"""
import itertools
import os
import sys

import numpy as np
import openpyxl
import pandas as pd
from scipy.optimize import brentq
from scipy.special import hankel1, iv, jv, kv, yv

# ---------------------------------------------------------------- design point (the release)
ROD, TUBE = "PR-2211", "FT-28"
ROD_OD = 25.3          # stretched rod OD, mm (clearance 0.7 mm in the 26 mm tube)
TENSION = 60           # draw tension, g
CLEAR = 0.7            # rod-to-tube clearance used for every combination in the screen, mm
FIBER_OD = 125.0
TOL_T, TOL_D, TOL_DELTA = 8.0, 0.01, 0.005   # tower capability: g, fraction, % delta
CUT_RATIO = 0.935      # DP-014 section 3


# ---------------------------------------------------------------- optics
def n_silica(lam):
    b = (0.6961663, 0.4079426, 0.8974794)
    c = (0.0684043, 0.1162414, 9.896161)
    return np.sqrt(1 + sum(bi * lam**2 / (lam**2 - ci**2) for bi, ci in zip(b, c)))


def pair(m, q2, r):
    """Two independent radial solutions and their derivatives at r."""
    if q2 > 0:
        q = np.sqrt(q2); x = q * r
        return (jv(m, x), q * (jv(m - 1, x) - m / x * jv(m, x)),
                yv(m, x), q * (yv(m - 1, x) - m / x * yv(m, x)))
    q = np.sqrt(-q2); x = q * r
    return (iv(m, x), q * (iv(m + 1, x) + m / x * iv(m, x)),
            kv(m, x), q * (-kv(m - 1, x) - m / x * kv(m, x)))


def coefficients(de, lam, a, deltas, m=0):
    """Layer coefficients for a trial effective delta de. a = boundary radii, inner to outer."""
    k = 2 * np.pi / lam; ns = n_silica(lam)
    q2 = [k * k * ns * ns * ((1 + d / 100)**2 - (1 + de / 100)**2) for d in deltas]
    c = [(1.0, 0.0)]
    for i, r in enumerate(a):
        u, up, v, vp = pair(m, q2[i], r)
        p = c[-1][0] * u + c[-1][1] * v
        dp = c[-1][0] * up + c[-1][1] * vp
        u, up, v, vp = pair(m, q2[i + 1], r)
        w = u * vp - up * v
        c.append(((p * vp - dp * v) / w, (u * dp - up * p) / w))
    return c, q2


def solve(lam, a, deltas, m=0, n=400):
    """Effective delta of the first guided mode of order m, or None."""
    f = lambda de: coefficients(de, lam, a, deltas, m)[0][-1][0]   # growing part outside = 0
    xs = np.linspace(max(deltas) - 1e-7, deltas[-1] + 1e-7, n)
    y0 = f(xs[0])
    for i in range(1, n):
        y = f(xs[i])
        if y * y0 < 0:
            return brentq(f, xs[i], xs[i - 1], xtol=1e-13)
        y0 = y
    return None


def lp11_cutoff(a, deltas, lo=0.5, hi=3.5):
    """Theoretical LP11 cutoff: longest wavelength at which LP11 reaches the OUTER index, um."""
    g = lambda lam: coefficients(deltas[-1] + 1e-7, lam, a, deltas, 1)[0][-1][0]
    ls = np.linspace(hi, lo, 301); y0 = g(ls[0])
    for i in range(1, len(ls)):
        y = g(ls[i])
        if y * y0 < 0:
            return brentq(g, ls[i], ls[i - 1])
        y0 = y
    return None


def mode(lam, a, deltas, rmax=62.5, n=12501):
    """LP01 properties. Returns None if LP01 is not guided."""
    de = solve(lam, a, deltas)
    if de is None:
        return None
    c, q2 = coefficients(de, lam, a, deltas)
    r = np.linspace(1e-6, rmax, n); psi = np.zeros(n); dpsi = np.zeros(n)
    idx = np.searchsorted(a, r)
    for i in range(len(deltas)):
        s = idx == i
        u, up, v, vp = pair(0, q2[i], r[s])
        c1, c2 = c[i]
        if i == len(deltas) - 1:
            c1 = 0.0
        psi[s] = c1 * u + (c2 * v if c2 else 0)
        dpsi[s] = c1 * up + (c2 * vp if c2 else 0)
    integ = lambda y: np.trapezoid(y, r)
    i2, i4, idp = integ(psi**2 * r), integ(psi**4 * r), integ(dpsi**2 * r)
    gam = [integ(np.where(idx == i, psi**2 * r, 0)) / i2 for i in range(len(deltas))]
    k = 2 * np.pi / lam
    return dict(eff_delta=de, MFD=2 * np.sqrt(2 * i2 / idp), Aeff=2 * np.pi * i2**2 / i4,
                G_core=gam[0], G_clad=gam[1], G_over=gam[2] if len(gam) > 2 else 0.0,
                A2=c[-1][1]**2 / (2 * np.pi * i2), gamma=np.sqrt(-q2[-1]),
                beta=k * n_silica(lam) * (1 + de / 100),
                edge=float(np.interp(a[-1], r, psi)**2 / psi[0]**2))


def leakage(lam, a, deltas):
    """Loss of LP01 into an overclad whose index is above the mode, dB/km."""
    k = 2 * np.pi / lam; ns = n_silica(lam)
    b0 = k * ns * (1 + solve(lam, a[:-1], deltas[:-1]) / 100) + 0j

    def residual(b):
        q2 = [k * k * ns * ns * (1 + d / 100)**2 - b * b for d in deltas]
        q = np.sqrt(q2[0]); p, dp = jv(0, q * a[0]), -q * jv(1, q * a[0])
        w = np.sqrt(-q2[1])
        s = lambda r: (iv(0, w * r), w * iv(1, w * r), kv(0, w * r), -w * kv(1, w * r))
        u, up, v, vp = s(a[0]); wr = u * vp - up * v
        c1, c2 = (p * vp - dp * v) / wr, (u * dp - up * p) / wr
        u, up, v, vp = s(a[1]); p, dp = c1 * u + c2 * v, c1 * up + c2 * vp
        q = np.sqrt(q2[2]); h0, h1 = hankel1(0, q * a[1]), hankel1(1, q * a[1])
        return p * (-q * h1) / h0 - dp

    b1 = b0 * (1 + 1e-9); f0, f1 = residual(b0), residual(b1)
    for _ in range(60):
        if f1 == f0:
            break
        b2 = b1 - f1 * (b1 - b0) / (f1 - f0)
        b0, f0, b1 = b1, f1, b2; f1 = residual(b1)
        if abs(b1 - b0) < 1e-17 * abs(b1):
            break
    return 2 * abs(b1.imag) * 4.342945 * 1e9


def collapse(rod_od, core0, od0, tube_id, tube_od):
    """Preform OD (mm), core and rod-cladding diameter in a 125 um fiber. Glass area conserved."""
    pre = np.sqrt(rod_od**2 + tube_od**2 - tube_id**2)
    return pre, FIBER_OD * core0 * rod_od / od0 / pre, FIBER_OD * rod_od / pre


# ---------------------------------------------------------------- records
def read_records(folder):
    f = lambda s: os.path.join(folder, s)
    rods, tubes = {}, {}
    wb = openpyxl.load_workbook(f("glass_stock_2026-11-06.xlsx"), data_only=True)
    for r in wb["Core rods"].iter_rows(min_row=5, values_only=True):
        if r[0]: rods[r[0]] = dict(core=r[2], clad=r[3], core_d=r[4], od=r[5], qty=r[7])
    for r in wb["Overclad tubes"].iter_rows(min_row=5, values_only=True):
        if r[0]: tubes[r[0]] = dict(delta=r[2], id=r[3], od=r[4], qty=r[6])
    trials = {}
    wb = openpyxl.load_workbook(f("tower2_trials_2026.xlsx"), data_only=True)
    for r in wb["Trial log"].iter_rows(min_row=5, values_only=True):
        if r[0]: trials[r[0]] = dict(rod=r[2], tube=r[4], T=r[5], core=r[9], clad=r[10])
    rnf = pd.read_csv(f("trial_RNF_profiles.csv"), comment="#")
    spec = pd.read_csv(f("trial_spectral_loss.csv"), comment="#")
    return rods, tubes, trials, rnf, spec


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    out = lambda rows, name: pd.DataFrame(rows).to_csv(os.path.join(dst, name + ".csv"), index=False)
    rods, tubes, trials, rnf, spec = read_records(src)

    # 1. Core delta per gram of draw tension, pure-silica cores, line through zero
    psc = [t for t in trials if rods[trials[t]["rod"]]["core"] == 0]
    T = np.array([trials[t]["T"] for t in psc], float)
    d = np.array([rnf.loc[rnf.radius_um <= 4.0, t].mean() for t in psc])
    slope = float((T * d).sum() / (T * T).sum())
    print(f"core delta slope = {slope:.6f} % per g")
    core_delta = lambda rod, ten: rods[rod]["core"] or slope * ten

    def trial_profile(t):
        q = trials[t]; rod = rods[q["rod"]]; do = tubes[q["tube"]]["delta"]
        core = slope * q["T"] if rod["core"] == 0 else rod["core"]
        if q["clad"] is None:                       # germania core, silica all the way out
            return [q["core"] / 2], [core, 0.0]
        return [q["core"] / 2, q["clad"] / 2], [core, rod["clad"], do]

    # 2. Trials: modes, cutoff and bend terms, for comparison with what was measured
    rows = []
    for t in trials:
        a, D = trial_profile(t)
        if D[-1] > D[-2] + 0.2: continue              # T-07, T-08: leaky, handled in 4
        co = lp11_cutoff(a, D)
        for lam in (1.55, 1.625):
            rows.append(dict(trial=t, wavelength_um=lam, core_delta=D[0], LP11_cutoff_nm=co * 1e3,
                             **mode(lam, a, D)))
    out(rows, "Trial_modes")

    # 3. Rayleigh weight X = sum of Gamma_i (1 + 0.44 dGe + 0.41 |dF|) at every measured wavelength
    lam_all = spec.wavelength_nm.values / 1e3
    tab = {"wavelength_nm": spec.wavelength_nm.values}
    for t in trials:
        a, D = trial_profile(t)
        if D[-1] > D[-2] + 0.2: a, D = a[:1], D[:2]
        w = [1 + 0.44 * x if x > 0.1 else 1 - 0.41 * x for x in D]; w[0] = w[0] if D[0] > 0.1 else 1.0
        # draw-induced strain is not fluorine, so a pure-silica core keeps weight 1
        col = []
        for l in lam_all:
            m = mode(l, a, D, n=4001)
            col.append(sum(g * wi for g, wi in zip((m["G_core"], m["G_clad"], m["G_over"]), w)))
        tab[t] = col
    out(tab, "Rayleigh_weight")

    # 4. Leakage of T-07 and T-08 into the undoped overclad
    tab = {"wavelength_nm": spec.wavelength_nm.values}
    for t in ("T-07", "T-08"):
        a, D = trial_profile(t)
        tab[t] = [leakage(l, a, D) for l in lam_all]
    out(tab, "Leakage")

    # 5. Every rod on hand in every tube on hand, 48 to 152 g
    rows = []
    for rod, tube in itertools.product(rods, tubes):
        if not rods[rod]["qty"] or not tubes[tube]["qty"]: continue
        R, U = rods[rod], tubes[tube]
        ro = U["id"] - CLEAR
        pre, dc, dr = collapse(ro, R["core_d"], R["od"], U["id"], U["od"])
        for ten in range(48, 153, 8):
            a = [dc / 2, dr / 2]; D = [core_delta(rod, ten), R["clad"], U["delta"]]
            row = dict(rod=rod, tube=tube, tension_g=ten)
            if abs(D[1] - D[2]) < 1e-9: a, D = a[:1], D[:2]
            if D[-1] > D[0]:                        # overclad above the core: always leaky
                row.update(state="leaky", leak_1550=leakage(1.55, a, D))
            else:
                m1, m2 = mode(1.55, a, D), mode(1.625, a, D)
                if m1 is None or m2 is None:
                    row.update(state="not guided")
                else:
                    co = lp11_cutoff(a, D)
                    row.update(state="guided", leak_1550=0.0, LP11_cutoff_nm=co * 1e3 if co else 3500,
                               **{k + "_1550": v for k, v in m1.items()},
                               **{k + "_1625": v for k, v in m2.items()})
            rows.append(row)
    out(rows, "Screen_modes")

    # 6. The release: wavelengths, tension sweep, limits of manufacture
    R, U = rods[ROD], tubes[TUBE]
    pre, dc, dr = collapse(ROD_OD, R["core_d"], R["od"], U["id"], U["od"])
    print(f"preform {pre:.3f} mm, core {dc:.3f} um, rod cladding {dr:.3f} um, core delta {slope*TENSION:.4f} %")

    def case(ten, s=(0, 0, 0, 0)):                  # s = core size, core, cladding, overclad signs
        f = 1 + TOL_D * s[0]
        return ([dc / 2 * f, dr / 2 * f],
                [slope * ten + TOL_DELTA * s[1], R["clad"] + TOL_DELTA * s[2], U["delta"] + TOL_DELTA * s[3]])

    a, D = case(TENSION); co = lp11_cutoff(a, D) * 1e3
    out([dict(wavelength_um=l, LP11_cutoff_nm=co, **mode(l, a, D))
         for l in (1.5035, 1.510, 1.5165, 1.550, 1.625)], "Design_modes")

    def both(a, D):
        m1, m2 = mode(1.55, a, D), mode(1.625, a, D)
        return dict(LP11_cutoff_nm=lp11_cutoff(a, D) * 1e3,
                    **{k + "_1550": v for k, v in m1.items()}, **{k + "_1625": v for k, v in m2.items()})

    rows = []
    for ten in range(40, 101, 2):
        for tag, s, dt in (("nominal", (0, 0, 0, 0), 0), ("stow limit", (-1, -1, 1, 1), TOL_T),
                           ("loss limit", (1, -1, 1, 1), -TOL_T)):
            rows.append(dict(set_tension_g=ten, case=tag, tension_g=ten + dt, **both(*case(ten + dt, s))))
    out(rows, "Sweep_modes")

    rows = []
    for s in itertools.product((-1, 1), repeat=5):
        ten = TENSION + TOL_T * s[0]
        rows.append(dict(tension_g=ten, core_size=s[1], core_index=s[2], clad_index=s[3],
                         over_index=s[4], **both(*case(ten, s[1:]))))
    out(rows, "Limit_modes")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
```
