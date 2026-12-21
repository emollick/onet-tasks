# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EL-2611-01\_Calculations\_Rev0.xlsx

[Open the file](output/EL-2611-01_Calculations_Rev0.xlsx) · Excel workbook, 46 KB

**Sheet: Summary**

| EL-2611-01 Rev 0: calculation sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0.  Blue = input copied from the job folder. Black = formula. |   |   |   |   |   |   |
| Section | Requirement | Limit | Obtained | Unit | Result | Worked on sheet |
| 1 | Radial clearance, 4-1/2 in. pipe in 7 in. 23 lb/ft, minimum | 0.75 | 0.933 | in | PASS | Pipe, gravel, slot |
| 2 | Gravel median / d50, 5 to 6 | 5 to 6 | 5.7663 | x | PASS | Pipe, gravel, slot |
| 3 | Slot width at OD, maximum | 0.0162 | 0.016 | in | PASS | Pipe, gravel, slot |
| 3 | Slot length at ID, for this width | 1.5 | 1.5 | in | PASS | Pipe, gravel, slot |
| 3 | Plunge, saw maximum | 1 | 0.4189 | in | PASS | Pipe, gravel, slot |
| 3 | Undercut, included angle | 6 | 6 | deg | PASS | Stock (head tilt) |
| 4 | Open area, minimum | 0.03 | 0.0362 |   | PASS | Flow and pattern |
| 4 | Gas velocity, half the slots plugged, maximum | 1 | 0.9769 | ft/s | PASS | Flow and pattern |
| 4 | Metal between slots at ID, minimum | 0.15 | 0.1541 | in | PASS | Flow and pattern |
| 4 | Fewest slots per foot that passes and the saw can cut | fewest | 256 | per ft | PASS | Flow and pattern |
| 5 | Pin-end blank, minimum | 18 | 18 | in | PASS | Space-out |
| 5 | Coupling-end blank, minimum | 36 | 36.9679 | in | PASS | Space-out |
| 5 | Joints free to use, full joints, no pups | OK on tally | 4 | of 4 | PASS | Space-out |
| 6 | Tension factor, slotted pipe, minimum | 1.6 | 3.3999 |   | PASS | Strength and fins |
| 6 | Tension factor, connection, minimum | 1.6 | 3.8739 |   | PASS | Strength and fins |
| 6 | Collapse factor, minimum | 1.25 | 1.7709 |   | PASS | Strength and fins |
| 7 | Diameter over fins, drift less 1/8 in., maximum | 6.116 | 6.0625 | in | PASS | Strength and fins |
| 7 | Centralizer sets | 6 | 6 | sets | PASS | Strength and fins |
| Order | Top slot, not deeper than 5 ft above top perforation | 2747 | 2745.04 | ft KB | PASS | Space-out |
| Order | Bottom slot, not shallower than 5 ft below bottom perforation | 2803 | 2803.5 | ft KB | PASS | Space-out |
| Order | Upper slots reach bottom of Upper Kione | 2768 | 2771.98 | ft KB | PASS | Space-out |
| Order | Lower slots reach top of Lower Kione | 2778 | 2776.56 | ft KB | PASS | Space-out |
| Order | Blank, top slot to packer, minimum | 60 | 66.3107 | ft | PASS | Space-out |
| Order | Packer bottom connection, shallow limit | 2665 | 2678.73 | ft KB | PASS | Space-out |
| Order | Packer bottom connection, deep limit | 2685 | 2678.73 | ft KB | PASS | Space-out |
|   | All checks |   |   |   | ALL PASS |   |
| Design on one page |   |   |   |   |   |   |
|   | Gravel, U.S. mesh | 16/30 |   |   |   |   |
|   | Blade | B-16 |   |   |   |   |
|   | Slots per row / index plate | 64 |   |   |   |   |
|   | Row pitch, in. | 3 |   |   |   |   |
|   | Slot length at OD, in. | 2.2721 |   |   |   |   |
|   | Plunge, in. | 0.4189 |   |   |   |   |
|   | Slot width at ID, in. | 0.0422 |   |   |   |   |
|   | Rows, each slotted joint | 108 |   |   |   |   |
|   | Total made-up length, ft | 126.27 |   |   |   |   |
|   | Packer bottom connection, ft KB | 2678.73 |   |   |   |   |
| Assumptions |   |   |   |   |   |   |
| Net metal in tension is taken with every slot in a row at full depth through the wall, and the full packer pull is applied at the slotted joints. Both are on the safe side. |   |   |   |   |   |   |
| Only rows lying wholly opposite perforations are counted for velocity. Taking 36 ft x 256 slots gives the same 9,216. |   |   |   |   |   |   |
| Nominal pipe dimensions and nominal blade width throughout, as ES-01 sec. 1 and 3. |   |   |   |   |   |   |

**Sheet: Inputs**

| 1  Inputs and where each came from |   |   |   |   |
|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0.  Names in column D are used in the formulas on the later sheets. |   |   |   |   |
| Well |   |   |   |   |
| Item | Value | Unit | Name | Source |
| Casing ID | 6.366 | in | Csg\_ID | Well data sheet p.1, "Casing across the work" |
| Casing drift | 6.241 | in | Csg\_drift | Well data sheet p.1, "Casing across the work" |
| Maximum deviation | 2.25 | deg | Dev | Well data sheet p.1, "Maximum deviation", at 2,480 ft |
| Upper Kione top | 2752 | ft KB | UK\_top | Well data sheet p.1, "Intervals to be perforated" |
| Upper Kione bottom | 2768 | ft KB | UK\_bot | same |
| Lower Kione top | 2778 | ft KB | LK\_top | same |
| Lower Kione bottom | 2798 | ft KB | LK\_bot | same |
| Top of sump packer | 2806 | ft KB | Sump\_top | Well data sheet p.1, "Equipment supplied by Tisdale" |
| Latch box face above sump packer | 1 | ft | Box\_up | Well data sheet p.1, "Latch seal assembly" |
| Producing conditions and loads |   |   |   |   |
| Item | Value | Unit | Name | Source |
| Design gas rate | 3.6 | MMscf/d | Q\_design | Well data sheet p.1, "Producing conditions for design". Order: use this, not the 2011 test rate of 1.4 |
| Standard pressure | 14.73 | psia | P\_std | Well data sheet p.1, design gas rate row |
| Standard temperature | 60 | deg F | T\_std | same |
| Flowing bottomhole pressure at design rate | 800 | psia | P\_wf | Well data sheet p.1, "Producing conditions for design" |
| Bottomhole temperature | 105 | deg F | T\_bh | same |
| Z at flowing conditions | 0.9 | - | Z\_wf | same |
| Maximum pull on liner | 45000 | lb | Pull | Well data sheet p.1, "Loads on the liner" |
| Maximum differential, plugged liner | 1040 | psi | DP\_max | same |
| Fahrenheit to Rankine | 459.67 | deg | Rankine | Constant |
| Customer requirements |   |   |   |   |
| Item | Value | Unit | Name | Source |
| Slots above top perforation, minimum | 5 | ft | Over\_top | Customer order, 13 Apr 2026, bullet 3 |
| Slots below bottom perforation, minimum | 5 | ft | Over\_bot | Customer order, 13 Apr 2026, bullet 3 |
| Blank above top slot, minimum | 60 | ft | Blank\_min | Customer order, 13 Apr 2026, bullet 4 |
| Packer bottom connection, shallow limit | 2665 | ft KB | Pkr\_hi | Customer order, 13 Apr 2026, bullet 4 |
| Packer bottom connection, deep limit | 2685 | ft KB | Pkr\_lo | Customer order, 13 Apr 2026, bullet 4 |
| ES-01 limits |   |   |   |   |
| Item | Value | Unit | Name | Source |
| Radial clearance, minimum | 0.75 | in | Clr\_min | ES-01 Rev F, sec. 1 |
| Gravel median / d50, minimum | 5 | x | GS\_min | ES-01 Rev F, sec. 2 |
| Gravel median / d50, maximum | 6 | x | GS\_max | ES-01 Rev F, sec. 2 |
| Slot width / smallest grain, maximum | 0.7 | - | Slot\_frac | ES-01 Rev F, sec. 3 |
| Slot length at ID, widths to 0.030 in. | 1.5 | in | L\_short | ES-01 Rev F, sec. 3 |
| Slot length at ID, wider slots | 2 | in | L\_long | ES-01 Rev F, sec. 3 |
| Widest undercut slot | 0.03 | in | W\_key | ES-01 Rev F, sec. 3 |
| Undercut, included angle | 6 | deg | Key\_ang | ES-01 Rev F, sec. 3 |
| Open area, minimum | 0.03 | - | OA\_min | ES-01 Rev F, sec. 4 |
| Slot gas velocity, maximum | 1 | ft/s | V\_max | ES-01 Rev F, sec. 4 |
| Fraction of slots taken as plugged | 0.5 | - | Plugged | ES-01 Rev F, sec. 4 |
| Metal between slots at ID, minimum | 0.15 | in | Metal\_min | ES-01 Rev F, sec. 4 |
| Blank at pin end, minimum | 18 | in | Pin\_blank | ES-01 Rev F, sec. 5 |
| Blank at coupling end, minimum | 36 | in | Cpl\_blank | ES-01 Rev F, sec. 5 |
| Tension factor, minimum | 1.6 | - | SFT\_min | ES-01 Rev F, sec. 6 |
| Collapse factor, minimum | 1.25 | - | SFC\_min | ES-01 Rev F, sec. 6 |
| Fin length | 8 | in | Fin\_L | ES-01 Rev F, sec. 7 |
| Fin edge to nearest slot | 4 | in | Fin\_gap | ES-01 Rev F, sec. 7 |
| Fin diameter below casing drift | 0.125 | in | Fin\_less | ES-01 Rev F, sec. 7 |
| Round fin diameter down to | 0.0625 | in | Fin\_round | ES-01 Rev F, sec. 7 (1/16 in.) |
| Deviation limit for this fin spacing | 5 | deg | Dev\_lim | ES-01 Rev F, sec. 7 |
| Minimum yield, K-55 | 55000 | psi | Fy | Grade K-55 (API 5CT). Agrees with yard pipe body yield: 184,000 lb / 3.338 sq in |
| Pin length beyond made-up face | 3 | in | Pin\_add | Yard tally, 4-1/2 sheet, note under heading: add 3.0 in. for overall length |

**Sheet: Stock**

| 2  Yard stock and tooling, as counted 14 April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Yard\_stock\_and\_tooling\_2026-04-14.xlsx. Only OK joints may be used. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4-1/2 in. 11.6 lb/ft K-55 LTC, rack 3 ("4-1-2 tally") |   |   |   |   | Pipe specifications ("Pipe specs") |   |   |   |   |   |   |   |
| Joint | Heat | Made-up (ft) | Status | Remarks | OD (in) | Wt (lb/ft) | Grade | Wall (in) | ID (in) | Drift (in) | Coupling OD (in) | Collapse (psi) |
| 3-01 | H71824 | 31.46 | OK |   | 3.5 | 9.2 | J-55 | 0.254 | 2.992 | 2.867 | 4.5 | 7400 |
| 3-02 | H71824 | 31.52 | OK |   | 4.5 | 11.6 | K-55 | 0.25 | 4 | 3.875 | 5 | 4960 |
| 3-03 | H71824 | 29.12 | OK | short | 5 | 15 | K-55 | 0.296 | 4.408 | 4.283 | 5.563 | 5560 |
| 3-04 | H71824 | 31.38 | HOLD | pitting near pin, await UT | 5.5 | 17 | K-55 | 0.304 | 4.892 | 4.767 | 6.05 | 4910 |
| 3-05 | H71824 | 31.7 | OK |   |   |   |   |   |   |   |   |   |
| 3-06 | H71830 | 31.15 | OK |   | OD (in) | Body yield (lb) | Joint strength (lb) | Conn. |   |   |   |   |
| 3-07 | H71830 | 31.88 | RES | Job 2609 | 3.5 | 142000 | 142000 | EUE 8rd |   |   |   |   |
| 3-08 | H71830 | 31.64 | RES | Job 2609 | 4.5 | 184000 | 180000 | LTC 8rd |   |   |   |   |
| 3-09 | H71830 | 31.27 | OK |   | 5 | 241000 | 246000 | LTC 8rd |   |   |   |   |
| 3-10 | H71830 | 30.94 | OK | coupling replaced 2/26 | 5.5 | 273000 | 272000 | LTC 8rd |   |   |   |   |
| 3-11 | H71830 | 31.59 | OK |   |   |   |   |   |   |   |   |   |
| 3-12 | H70966 | 31.05 | HOLD | no mill cert |   |   |   |   |   |   |   |   |
| 3-13 | H70966 | 31.33 | HOLD | no mill cert | Blades ("Slotting saw") |   |   |   |   |   |   |   |
| 3-14 | H71830 | 31.41 | OK |   | Blade | Cut width (in) | Blade dia. (in) | On hand | Remarks |   |   |   |
|   |   |   |   |   | B-12 | 0.012 | 3.5 | 3 | slow, breaks in K-55, 3-1/2 pipe and smaller only |   |   |   |
|   |   |   |   |   | B-16 | 0.016 | 3.5 | 22 |   |   |   |   |
| Pup joints, same pipe and thread. None used. |   |   |   |   | B-18 | 0.018 | 3.5 | 9 |   |   |   |   |
| Pup | Heat | Made-up (ft) | Status | Remarks | B-20 | 0.02 | 3.5 | 31 |   |   |   |   |
| P-1 | H71830 | 4.05 | OK |   | B-25 | 0.025 | 3.5 | 18 |   |   |   |   |
| P-2 | H71830 | 6.1 | OK |   | B-30 | 0.03 | 3.5 | 14 |   |   |   |   |
| P-3 | H71830 | 8.04 | OK |   | B-40 | 0.04 | 3.5 | 6 |   |   |   |   |
| P-4 | H71824 | 10.02 | OK |   | B-60 | 0.06 | 4 | 8 |   |   |   |   |
|   |   |   |   |   | Index plates: 40, 44, 48, 52, 56, 60, 64, 68, 72, 80, 84, 96, 120, 128. Feed stops: 3, 4, 6 in. Head tilt: 0 or 3 deg each way. Plunge 1.000 in. maximum with 3-1/2 in. blades. |   |   |   |   |   |   |   |
|   |   |   |   |   | 1 | in. maximum plunge (Plunge\_max) |   |   |   |   |   |   |
|   |   |   |   |   | 3 | deg head tilt each way (Tilt) |   |   |   |   |   |   |

**Sheet: Gradation**

| 3  Sieve analysis and gradation curves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weights from Sieve\_report\_26-0417-S.xlsx (Capitol report 26-0417-S). Percentages are on recovered weight (ES-01 sec. 2), not on weight before sieving. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight retained, g |   |   |   |   |   |   |   |   |   | Cumulative percent retained, on recovered weight |   |   |   |   |   |
| U.S. sieve | Opening (in) | Micron | SW-1 | SW-2 | SW-3 | SW-4 | SW-5 | SW-6 | SW-7 | SW-1 | SW-2 | SW-3 | SW-4 | SW-5 | SW-6 |
| Depth, ft KB |   |   | 2753.5 | 2759 | 2765.5 | 2772.5 | 2780 | 2787 | 2795.5 | 2753.5 | 2759 | 2765.5 | 2772.5 | 2780 | 2787 |
| No. 30 | 0.0234 | 600 | 0.03 | 0.01 | 0.08 | 0 | 0.01 | 0.01 | 0.05 | 0.06 | 0.02 | 0.1607 | 0 | 0.0199 | 0.02 |
| No. 40 | 0.0165 | 425 | 0.54 | 0.28 | 0.96 | 0.02 | 0.27 | 0.16 | 0.61 | 1.1393 | 0.5807 | 2.0892 | 0.0411 | 0.5581 | 0.3402 |
| No. 50 | 0.0117 | 300 | 4.2 | 2.82 | 5.4 | 0.09 | 2.69 | 1.76 | 3.96 | 9.5343 | 6.2275 | 12.9369 | 0.2263 | 5.9199 | 3.8623 |
| No. 60 | 0.0098 | 250 | 5.63 | 4.52 | 6.33 | 0.13 | 4.27 | 3.06 | 4.95 | 20.7875 | 15.2783 | 25.6529 | 0.4937 | 14.4309 | 9.986 |
| No. 70 | 0.0083 | 212 | 7.47 | 6.68 | 7.56 | 0.22 | 6.15 | 4.95 | 6.46 | 35.7186 | 28.6544 | 40.8397 | 0.9463 | 26.6893 | 19.8919 |
| No. 80 | 0.007 | 180 | 8.65 | 8.28 | 8.08 | 0.35 | 7.98 | 7.23 | 7.51 | 53.0082 | 45.2343 | 57.0711 | 1.6663 | 42.5952 | 34.3606 |
| No. 100 | 0.0059 | 150 | 8.86 | 9.38 | 8.34 | 0.67 | 9.3 | 9.37 | 8.28 | 70.7176 | 64.0168 | 73.8248 | 3.0446 | 61.1322 | 53.1119 |
| No. 120 | 0.0049 | 125 | 6.63 | 7.66 | 5.98 | 1.11 | 7.72 | 8.6 | 6.84 | 83.9696 | 79.3552 | 85.8377 | 5.3281 | 76.5198 | 70.3222 |
| No. 140 | 0.0041 | 106 | 3.59 | 4.28 | 3.19 | 1.47 | 4.84 | 6.09 | 4.09 | 91.1453 | 87.9255 | 92.2459 | 8.3522 | 86.167 | 82.5095 |
| No. 170 | 0.0035 | 90 | 1.82 | 2.27 | 1.63 | 2.06 | 2.62 | 3.73 | 2.43 | 94.7831 | 92.471 | 95.5203 | 12.59 | 91.3893 | 89.974 |
| No. 200 | 0.0029 | 75 | 0.85 | 1.13 | 0.81 | 2.96 | 1.4 | 2.21 | 1.37 | 96.4821 | 94.7337 | 97.1474 | 18.6793 | 94.1798 | 94.3966 |
| No. 230 | 0.0025 | 63 | 0.38 | 0.49 | 0.37 | 3.5 | 0.6 | 1 | 0.67 | 97.2417 | 95.7149 | 97.8907 | 25.8794 | 95.3757 | 96.3978 |
| No. 270 | 0.0021 | 53 | 0.25 | 0.33 | 0.26 | 4.17 | 0.36 | 0.51 | 0.45 | 97.7414 | 96.3757 | 98.413 | 34.4579 | 96.0933 | 97.4185 |
| No. 325 | 0.0017 | 45 | 0.23 | 0.28 | 0.22 | 4.37 | 0.29 | 0.32 | 0.35 | 98.2011 | 96.9363 | 98.855 | 43.4479 | 96.6713 | 98.0588 |
| Pan |   |   | 0.9 | 1.53 | 0.57 | 27.49 | 1.67 | 0.97 | 1.83 | 100 | 100 | 100 | 100 | 100 | 100 |
| Recovered (g) |   |   | 50.03 | 49.94 | 49.78 | 48.61 | 50.17 | 49.97 | 49.85 |   |   |   |   |   |   |
| Before sieving |   |   | 50.12 | 50.04 | 49.87 | 48.66 | 50.21 | 50.08 | 49.93 |   |   |   |   |   |   |
| Loss, % |   |   | 0.1796 | 0.1998 | 0.1805 | 0.1028 | 0.0797 | 0.2196 | 0.1602 |   |   |   |   |   |   |
| d50, read at 50 percent on the curve, straight line between sieves on log of opening |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row above 50% |   |   | 5 | 6 | 5 | 14 | 6 | 6 | 6 |   |   |   |   |   |   |
| Coarser sieve (in) |   |   | 0.0083 | 0.007 | 0.0083 | finer | 0.007 | 0.007 | 0.007 |   |   |   |   |   |   |
| Finer sieve (in) |   |   | 0.007 | 0.0059 | 0.007 | than 325 | 0.0059 | 0.0059 | 0.0059 |   |   |   |   |   |   |
| Cum % at coarser |   |   | 35.7186 | 45.2343 | 40.8397 | - | 42.5952 | 34.3606 | 47.2217 |   |   |   |   |   |   |
| Cum % at finer |   |   | 53.0082 | 64.0168 | 57.0711 | - | 61.1322 | 53.1119 | 63.8315 |   |   |   |   |   |   |
| d50 (in) |   |   | 0.0072 | 0.0067 | 0.0075 | &lt;0.0017 | 0.0065 | 0.0061 | 0.0068 |   |   |   |   |   |   |
| In perforations? |   |   | yes | yes | yes | no | yes | yes | yes |   |   |   |   |   |   |
| d50 counted (in) |   |   | 0.0072 | 0.0067 | 0.0075 | not used | 0.0065 | 0.0061 | 0.0068 |   |   |   |   |   |   |
| Design d50 (in), finest in the perforated intervals |   |   |   |   | 0.0061 |   |   |   |   | 50 percent line, for the chart |   |   |   |   |   |
| From sample |   |   |   |   | SW-6 |   |   |   |   | 0.1 | 50 |   |   |   |   |
| SW-4 (2,772.5 ft) is siltstone from the shale between the sands. It is not in an interval to be perforated, so ES-01 sec. 2 leaves it out. It is plotted for the record. |   |   |   |   |   |   |   |   |   | 0.001 | 50 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 0.0061 | 50 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | SW-6 d50 = 0.00607 in. |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 0.0059 | 46 |   |   |   |   |

… (more columns in the original file)

**Sheet: Gradation curves**

(empty)

(1 chart on this sheet)

**Sheet: Pipe, gravel, slot**

| 4  Pipe size, gravel and slot (ES-01 sec. 1 to 3) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0. |   |   |   |   |   |   |
| Section 1: pipe size. Largest stock pipe with the clearance |   |   |   |   |   |   |
| Pipe OD (in), from Stock | Radial clr. (in) | Limit | Formula | Result |   |   |
| 3.5 | 1.433 | 0.75 | (casing ID - pipe OD) / 2. Couplings not counted. | PASS |   |   |
| 4.5 | 0.933 | 0.75 | (casing ID - pipe OD) / 2. Couplings not counted. | PASS |   |   |
| 5 | 0.683 | 0.75 | (casing ID - pipe OD) / 2. Couplings not counted. | FAIL |   |   |
| 5.5 | 0.433 | 0.75 | (casing ID - pipe OD) / 2. Couplings not counted. | FAIL |   |   |
| Pipe chosen, OD | 4.5 | in | Largest that passes (order: biggest pipe the standard allows) |   |   |   |
| ID | 4 | in | Stock, pipe specifications |   |   |   |
| Wall | 0.25 | in | Stock, pipe specifications |   |   |   |
| Drift | 3.875 | in | Stock, pipe specifications |   |   |   |
| Weight | 11.6 | lb/ft | Stock, pipe specifications |   |   |   |
| API collapse, uncut pipe | 4960 | psi | Stock, pipe specifications |   |   |   |
| Joint strength | 180000 | lb | Stock, pipe specifications |   |   |   |
| Section 2: gravel. Median 5 to 6 times d50 of the finest sample in the perforated intervals |   |   |   |   |   |   |
| Design d50 | 0.0061 | in | Gradation, finest of six in-interval samples |   |   |   |
| Sample | SW-6 |   | Gradation |   |   |   |
| Gravel median, lowest allowed | 0.0303 | in | 5 x d50 |   |   |   |
| Gravel median, highest allowed | 0.0364 | in | 6 x d50 |   |   |   |
| Gravel, U.S. mesh | Largest (in) | Smallest (in) | Source | Median (in) | Median/d50 | Result |
| 12/20 | 0.0661 | 0.0331 | ES-01 sec. 2 table | 0.0496 | 8.1716 | FAIL |
| 16/30 | 0.0469 | 0.0232 | ES-01 sec. 2 table | 0.035 | 5.7663 | PASS |
| 20/40 | 0.0331 | 0.0165 | ES-01 sec. 2 table | 0.0248 | 4.0858 | FAIL |
| 30/50 | 0.0234 | 0.0117 | ES-01 sec. 2 table | 0.0176 | 2.8996 | FAIL |
| 40/60 | 0.0165 | 0.0098 | ES-01 sec. 2 table | 0.0132 | 2.1747 | FAIL |
| Gravel chosen | 16/30 | mesh | The only size that passes |   |   |   |
| Median / d50 | 5.7663 | x | Table above |   |   |   |
| Smallest grain | 0.0232 | in | Table above |   |   |   |
| Section 3: slot |   |   |   |   |   |   |
| Widest slot allowed | 0.0162 | in | 70 percent of smallest grain |   |   |   |
| Slot width at OD | 0.016 | in | Widest stock blade (cut width) not over the limit. Tolerance +0.001/-0.002 |   |   |   |
| Blade | B-16 |   | Stock, blades |   |   |   |
| Blade diameter | 3.5 | in | Stock, blades |   |   |   |
| Slot width / smallest grain | 0.6897 | - | Limit 70% |   |   |   |
| Slot length at ID | 1.5 | in | 1-1/2 in. to 0.030 in. wide; 2 in. wider |   |   |   |
| Blade bottom below pipe ID | 0.1689 | in | R - SQRT(R^2 - (L/2)^2): the blade must reach this far past the ID to open 1.500 in. there |   |   |   |
| Plunge from OD | 0.4189 | in | Wall + reach past ID. Tilt of 3 deg changes this by under 0.001 in. |   |   |   |
| Slot length at OD | 2.2721 | in | Chord of the blade at the OD surface |   |   |   |
| Slot width at ID | 0.0422 | in | Undercut: OD width + 2 x wall x tan 3 deg |   |   |   |

**Sheet: Flow and pattern**

| 5  Gas velocity, open area and slot pattern (ES-01 sec. 4) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0. |   |   |   |   |   |   |   |   |
| Gas at flowing bottomhole conditions |   |   |   |   |   |   |   |   |
| Gas volume factor | 0.018 | cf/scf | (Psc / Pwf) x (Tbh / Tsc) x Z, absolute units |   |   |   |   |   |
| Gas rate in place | 0.7503 | cu ft/s | Q x Bg / 86,400 s |   |   |   |   |   |
| Slot area needed, clean slots | 108.037 | sq in | q / 1.0 ft/s x 144 |   |   |   |   |   |
| Slot area needed, half plugged | 216.075 | sq in | divided by (1 - 50%) |   |   |   |   |   |
| Perforated footage | 36 | ft | 16 + 20 |   |   |   |   |   |
| Area of one slot | 0.024 | sq in | OD width x ID length (ES-01 sec. 4) |   |   |   |   |   |
| Slots needed opposite perforations | 9003.11 | slots |   |   |   |   |   |   |
| Slots per foot needed for velocity | 250.086 | per ft | Governs |   |   |   |   |   |
| Slots per foot needed for open area | 212.058 | per ft | 3.0% x pi x OD x 12 / slot area |   |   |   |   |   |
| Every index plate on every feed stop. The fewest slots per foot that passes all four tests is used |   |   |   |   |   |   |   |   |
| Row pitch (in), feed stops | Slots per row | Slots per ft | Open area | Velocity (ft/s) | Metal at ID (in) | Steel between rows at OD (in) | Result | Fails on |
| 3 | 40 | 160 | 0.0226 | 1.563 | 0.272 | 0.7279 | FAIL | open area, velocity |
| 3 | 44 | 176 | 0.0249 | 1.4209 | 0.2434 | 0.7279 | FAIL | open area, velocity |
| 3 | 48 | 192 | 0.0272 | 1.3025 | 0.2196 | 0.7279 | FAIL | open area, velocity |
| 3 | 52 | 208 | 0.0294 | 1.2023 | 0.1995 | 0.7279 | FAIL | open area, velocity |
| 3 | 56 | 224 | 0.0317 | 1.1165 | 0.1822 | 0.7279 | FAIL | velocity |
| 3 | 60 | 240 | 0.034 | 1.042 | 0.1672 | 0.7279 | FAIL | velocity |
| 3 | 64 | 256 | 0.0362 | 0.9769 | 0.1541 | 0.7279 | PASS |   |
| 3 | 68 | 272 | 0.0385 | 0.9194 | 0.1426 | 0.7279 | FAIL | metal at ID |
| 3 | 72 | 288 | 0.0407 | 0.8684 | 0.1323 | 0.7279 | FAIL | metal at ID |
| 3 | 80 | 320 | 0.0453 | 0.7815 | 0.1149 | 0.7279 | FAIL | metal at ID |
| 3 | 84 | 336 | 0.0475 | 0.7443 | 0.1074 | 0.7279 | FAIL | metal at ID |
| 3 | 96 | 384 | 0.0543 | 0.6513 | 0.0887 | 0.7279 | FAIL | metal at ID |
| 3 | 120 | 480 | 0.0679 | 0.521 | 0.0625 | 0.7279 | FAIL | metal at ID |
| 3 | 128 | 512 | 0.0724 | 0.4884 | 0.056 | 0.7279 | FAIL | metal at ID |
| 4 | 40 | 120 | 0.017 | 2.0841 | 0.272 | 1.7279 | FAIL | open area, velocity |
| 4 | 44 | 132 | 0.0187 | 1.8946 | 0.2434 | 1.7279 | FAIL | open area, velocity |
| 4 | 48 | 144 | 0.0204 | 1.7367 | 0.2196 | 1.7279 | FAIL | open area, velocity |
| 4 | 52 | 156 | 0.0221 | 1.6031 | 0.1995 | 1.7279 | FAIL | open area, velocity |
| 4 | 56 | 168 | 0.0238 | 1.4886 | 0.1822 | 1.7279 | FAIL | open area, velocity |
| 4 | 60 | 180 | 0.0255 | 1.3894 | 0.1672 | 1.7279 | FAIL | open area, velocity |
| 4 | 64 | 192 | 0.0272 | 1.3025 | 0.1541 | 1.7279 | FAIL | open area, velocity |
| 4 | 68 | 204 | 0.0289 | 1.2259 | 0.1426 | 1.7279 | FAIL | open area, velocity, metal at ID |
| 4 | 72 | 216 | 0.0306 | 1.1578 | 0.1323 | 1.7279 | FAIL | velocity, metal at ID |
| 4 | 80 | 240 | 0.034 | 1.042 | 0.1149 | 1.7279 | FAIL | velocity, metal at ID |
| 4 | 84 | 252 | 0.0357 | 0.9924 | 0.1074 | 1.7279 | FAIL | metal at ID |
| 4 | 96 | 288 | 0.0407 | 0.8684 | 0.0887 | 1.7279 | FAIL | metal at ID |
| 4 | 120 | 360 | 0.0509 | 0.6947 | 0.0625 | 1.7279 | FAIL | metal at ID |
| 4 | 128 | 384 | 0.0543 | 0.6513 | 0.056 | 1.7279 | FAIL | metal at ID |
| 6 | 40 | 80 | 0.0113 | 3.1261 | 0.272 | 3.7279 | FAIL | open area, velocity |
| 6 | 44 | 88 | 0.0124 | 2.8419 | 0.2434 | 3.7279 | FAIL | open area, velocity |
| 6 | 48 | 96 | 0.0136 | 2.6051 | 0.2196 | 3.7279 | FAIL | open area, velocity |
| 6 | 52 | 104 | 0.0147 | 2.4047 | 0.1995 | 3.7279 | FAIL | open area, velocity |
| 6 | 56 | 112 | 0.0158 | 2.2329 | 0.1822 | 3.7279 | FAIL | open area, velocity |
| 6 | 60 | 120 | 0.017 | 2.0841 | 0.1672 | 3.7279 | FAIL | open area, velocity |
| 6 | 64 | 128 | 0.0181 | 1.9538 | 0.1541 | 3.7279 | FAIL | open area, velocity |
| 6 | 68 | 136 | 0.0192 | 1.8389 | 0.1426 | 3.7279 | FAIL | open area, velocity, metal at ID |
| 6 | 72 | 144 | 0.0204 | 1.7367 | 0.1323 | 3.7279 | FAIL | open area, velocity, metal at ID |
| 6 | 80 | 160 | 0.0226 | 1.563 | 0.1149 | 3.7279 | FAIL | open area, velocity, metal at ID |
| 6 | 84 | 168 | 0.0238 | 1.4886 | 0.1074 | 3.7279 | FAIL | open area, velocity, metal at ID |
| 6 | 96 | 192 | 0.0272 | 1.3025 | 0.0887 | 3.7279 | FAIL | open area, velocity, metal at ID |
| 6 | 120 | 240 | 0.034 | 1.042 | 0.0625 | 3.7279 | FAIL | velocity, metal at ID |
| 6 | 128 | 256 | 0.0362 | 0.9769 | 0.056 | 3.7279 | FAIL | metal at ID |
| Fewest slots per foot that passes | 256 | per ft | From the table above |   |   |   |   |   |
| Table row | 7 |   | Position of that pattern |   |   |   |   |   |
| Row pitch | 3 | in | Feed stop |   |   |   |   |   |
| Slots per row | 64 |   | Index plate |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Space-out**

| 6  Space-out and joint list (ES-01 sec. 5) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0.  Depths in ft KB. Change a blue joint number and everything follows. |   |   |   |   |   |   |   |   |
| Joint list, bottom to top |   |   |   |   |   |   |   |   |
| Item | Joint 1 (bottom) | Joint 2 | Joint 3 | Joint 4 (top) | Total / result | How |   |   |
| Tally joint number (chosen) | 3-02 | 3-11 | 3-05 | 3-01 |   | Sheet 1 joint list. See the candidate table below |   |   |
| Type (chosen) | Slotted | Slotted | Blank | Blank |   | Slotted across the sands, blank above |   |   |
| Heat, from tally | H71824 | H71830 | H71824 | H71824 |   | Stock lookup |   |   |
| Status, from tally | OK | OK | OK | OK | PASS | All four must be OK (not HOLD or RES) |   |   |
| Made-up length, from tally (ft) | 31.52 | 31.59 | 31.7 | 31.46 | 126.27 | Stock lookup |   |   |
| Bottom face (ft KB) | 2805 | 2773.48 | 2741.89 | 2710.19 |   | Joint 1: sump packer top - 1.00 ft = latch box face. Others: top face of joint below |   |   |
| Top face (ft KB) | 2773.48 | 2741.89 | 2710.19 | 2678.73 |   | Bottom face - made-up length |   |   |
| Rows of slots | 108 | 108 | - | - |   | Whole rows that fit: (length x 12 - 18 - 36 - OD slot length) / pitch, rounded down, + 1 |   |   |
| Slotted length (in) | 323.272 | 323.272 | - | - |   | (rows - 1) x pitch + OD slot length |   |   |
| Slotted length (ft) | 26.9393 | 26.9393 | - | - |   | inches / 12 |   |   |
| Slots in joint | 6912 | 6912 | - | - | 13824 | rows x slots per row |   |   |
| Coupling-end blank (in) | 36.9679 | 37.8079 | - | - |   | Length - 18 - slotted length. 36 in. minimum |   |   |
| Bottom slot (ft KB) | 2803.5 | 2771.98 | - | - |   | Bottom face - 18 in. |   |   |
| Top slot (ft KB) | 2776.56 | 2745.04 | - | - |   | Bottom slot - slotted length |   |   |
| First row wholly opposite perforations | 23 | 17 | - | - |   | Rows counted from pin end |   |   |
| Last row wholly opposite perforations | 102 | 80 | - | - |   | OD slot length must be wholly inside the perforated interval |   |   |
| Slots opposite perforations | 5120 | 4096 | - | - | 9216 | ES-01 sec. 4 counts only these |   |   |
| Space-out checks |   |   |   |   |   |   |   |   |
| Requirement | Limit | Obtained | Margin | Result | Allowance on sump packer depth |   |   |   |
| Top slot at or above (ft KB): top perf - 5 ft | 2747 | 2745.04 | 1.9593 | PASS | Packer may be shallower by (ft) |   |   | 0.5 |
| Bottom slot at or below (ft KB): bottom perf + 5 ft | 2803 | 2803.5 | 0.5 | PASS | Packer may be deeper by (ft) |   |   | 1.4393 |
| Slots reach bottom of Upper Kione (ft KB) | 2768 | 2771.98 | 3.98 | PASS | If the packer is set off 2,806.00 ft the whole liner moves with it. Within this range every order requirement above still holds. Sheet 1, note 6. |   |   |   |
| Slots reach top of Lower Kione (ft KB) | 2778 | 2776.56 | 1.4393 | PASS |   |   |   |   |
| Blank, top slot to packer (ft), minimum | 60 | 66.3107 | 6.3107 | PASS |   |   |   |   |
| Packer connection not above (ft KB) | 2665 | 2678.73 | 13.73 | PASS |   |   |   |   |
| Packer connection not below (ft KB) | 2685 | 2678.73 | 6.27 | PASS |   |   |   |   |
| Pin-end blank (in), minimum | 18 | 18 | 0 | PASS |   |   |   |   |
| Coupling-end blank (in), minimum | 36 | 36.9679 | 0.9679 | PASS |   |   |   |   |
| Uncut length across the shale (ft) | 0 | 4.5807 | 4.5807 | PASS |   |   |   |   |
| Candidates: 4-1/2 in. full joints |   |   |   |   |   |   |   |   |
| Joint | Made-up (ft) | Status | Rows if slotted | Coupling blank (in) | Top slot if run first (ft KB) | Reaches 2,778 if first? | Used as | Comment |
| 3-01 | 31.46 | OK | 108 | 36.2479 | 2776.56 | yes | Blank | Only 0.25 in. spare at coupling end if slotted, so run blank |
| 3-02 | 31.52 | OK | 108 | 36.9679 | 2776.56 | yes | Slotted | Lower slotted joint. 64 + 80 rows fall wholly opposite perforations |
| 3-03 | 29.12 | OK | 98 | 38.1679 | 2779.06 | no | - | Short: run first, its top slot would be below the top of the Lower Kione |
| 3-04 | 31.38 | HOLD | 107 | 38.2879 | 2776.81 | yes | - | HOLD |
| 3-05 | 31.7 | OK | 109 | 36.1279 | 2776.31 | yes | Blank | Only 0.13 in. spare at coupling end if slotted, so run blank |
| 3-06 | 31.15 | OK | 106 | 38.5279 | 2777.06 | yes | - | Free. Not needed |
| 3-07 | 31.88 | RES | 109 | 38.2879 | 2776.31 | yes | - | Reserved |
| 3-08 | 31.64 | RES | 108 | 38.4079 | 2776.56 | yes | - | Reserved |
| 3-09 | 31.27 | OK | 107 | 36.9679 | 2776.81 | yes | - | Free. Not needed |
| 3-10 | 30.94 | OK | 106 | 36.0079 | 2777.06 | yes | - | Coupling replaced 2/26. Not needed |
| 3-11 | 31.59 | OK | 108 | 37.8079 | 2776.56 | yes | Slotted | Upper slotted joint. Same 108 rows as 3-02; 1.8 in. to spare at the coupling end |
| 3-12 | 31.05 | HOLD | 106 | 37.3279 | 2777.06 | yes | - | HOLD |
| 3-13 | 31.33 | HOLD | 107 | 37.6879 | 2776.81 | yes | - | HOLD |
| 3-14 | 31.41 | OK | 107 | 38.6479 | 2776.81 | yes | - | Free. Not needed |
| Number of full joints |   |   |   |   |   |   |   |   |
| Shortest liner allowed (ft): box face to 2,685 | 120 |   |   |   |   |   |   |   |
| Longest liner allowed (ft): box face to 2,665 | 140 |   |   |   |   |   |   |   |
| Longest OK joint x 3 (ft) | 95.1 | Three joints cannot reach the window. |   |   |   |   |   |   |
| Shortest OK joint x 5 (ft) | 145.6 | Five joints overshoot it. Four joints land in it, so no pups are needed. |   |   |   |   |   |   |
| Shop dimensions on sheet 2, from the made-up face on the pin |   |   |   |   |   |   |   |   |
| Item | Joint 1 | Joint 2 | Joint 3 | Joint 4 | Unit |   |   |   |
| Overall length | 31.77 | 31.84 | 31.95 | 31.71 | ft |   |   |   |
| Row 1 blade center | 19.136 | 19.136 | - | - | in |   |   |   |
| Last row blade center | 340.136 | 340.136 | - | - | in |   |   |   |
| End of pin to start of row 1 | 21 | 21 | - | - | in |   |   |   |

**Sheet: Strength and fins**

| 7  Strength and centralizers (ES-01 sec. 6 and 7) |   |   |   |   |
|---|---|---|---|---|
| Job 2611, Tisdale Gas Partners, Wilbur Slough 4-21. Drawing EL-2611-01 Rev 0. |   |   |   |   |
| Section 6: tension |   |   |   |   |
| Item | Value | Unit | How obtained | Result |
| Weight of liner in air | 1464.73 | lb | Total made-up length x 11.6 lb/ft. Fins add about 16 lb, not material |   |
| Load | 46464.7 | lb | Maximum pull + weight in air |   |
| Pipe body area | 3.3379 | sq in |   |   |
| Metal removed per slot | 0.0073 | sq in | Wall x mean of OD and ID widths (undercut slot) |   |
| Net metal at a row | 2.8723 | sq in | Body area - 64 slots |   |
| Strength at a row | 157977 | lb | Net metal x 55,000 psi |   |
| Tension factor, slotted pipe | 3.3999 |   | Strength / load. 1.60 minimum | PASS |
| Tension factor, connection | 3.8739 |   | LTC joint strength / load. 1.60 minimum | PASS |
| Section 6: collapse |   |   |   |   |
| Mean slot length | 1.886 | in | Mean of OD and ID lengths |   |
| Credit for uncut rings | 0.3713 |   | 1 - mean slot length / row pitch |   |
| Slotted collapse | 1841.76 | psi | API collapse 4,960 psi x credit |   |
| Collapse factor | 1.7709 |   | On 1,040 psi plugged differential. 1.25 minimum | PASS |
| Section 7: centralizers |   |   |   |   |
| Diameter over fins | 6.0625 | in | Casing drift - 1/8 in., rounded down to 1/16 in. = 6-1/16 in. | PASS |
| Fin height | 0.7812 | in | (Diameter over fins - pipe OD) / 2 |   |
| Deviation | 2.25 | deg | Under 5 deg, so one set per blank end of slotted joints and one per blank joint | PASS |
| Sets | 6 | sets | 2 x slotted joints + 1 x blank joints |   |
| Pin-end clearance, made-up face to fins | 6 | in | 18 - 4 - 8 | PASS |
| Centralizer set, bottom to top | Center (ft KB) | Unit | How obtained |   |
| 1  Joint 1, pin end | 2804.17 | ft KB | Bottom slot + 4 in. + half fin |   |
| 2  Joint 1, coupling end | 2775.89 | ft KB | Top slot - 4 in. - half fin |   |
| 3  Joint 2, pin end | 2772.65 | ft KB | as set 1 |   |
| 4  Joint 2, coupling end | 2744.37 | ft KB | as set 2 |   |
| 5  Joint 3, mid-length | 2726.04 | ft KB | Mean of joint faces |   |
| 6  Joint 4, mid-length | 2694.46 | ft KB | Mean of joint faces |   |
| Fins on the pipe, from pin made-up face | Near edge (in) | Unit | Far edge (in) |   |
| Both slotted joints, pin end | 6 | in | 14 |   |
| Joint 1, coupling end | 345.272 | in | 353.272 |   |
| Joint 2, coupling end | 345.272 | in | 353.272 |   |
| Joint 3, mid-length | 186.2 | in | 194.2 |   |
| Joint 4, mid-length | 184.76 | in | 192.76 |   |
| Weld: 1/4 in. fillet both sides, carried over from EL-2538-01. ES-01 does not give a weld size. |   |   |   |   |

## EL-2611-01\_Rev0.pdf

[Open the file](output/EL-2611-01_Rev0.pdf) · PDF, 65 KB

```
--- page 1 of 2 ---
ELKHORN LINER & SCREEN
Sacramento, California
TITLE
DRAWING NO.
CUSTOMER
WELL
DRAWN
CHECKED
APPROVED
DATE
SCALE
SHOP JOB
SHEET
REV
Slotted liner, 4-1/2 in., general arrangement
EL-2611-01
Tisdale Gas Partners
Wilbur Slough 4-21
16 Apr 2026
None
2611
1 of 2
0
1  LINER IN WELL, LATCHED AND HUNG (not to scale)
7 in. 23 lb/ft J-55 casing, 6.366 in. ID, 6.241 in. drift
Gravel pack packer, by Tisdale
Sump packer and latch
seal assembly, by Tisdale
3-02
SLOTTED
3-11
SLOTTED
3-05
BLANK
3-01
BLANK
Upper Kione perforations
2,752.00 to
2,768.00 ft KB
Lower Kione perforations
2,778.00 to
2,798.00 ft KB
66.31 ft blank,
top slot to packer
(60 ft min.)
6.96 ft of slots
above perfs (5 ft min.)
4.58 ft uncut
across shale
5.50 ft of slots
below perfs (5 ft min.)
DEPTH, ft KB
2,678.73
Gravel pack packer bottom connection / top of liner
2,694.46
Centralizer 6
2,710.19
Joint face, 3-01 / 3-05
2,726.04
Centralizer 5
2,741.89
Joint face, 3-05 / 3-11
2,744.37
Centralizer 4
2,745.04
Top slot, joint 3-11
2,752.00
Top of Upper Kione perforations
2,768.00
Bottom of Upper Kione perforations
2,771.98
Bottom slot, joint 3-11
2,772.65
Centralizer 3
2,773.48
Joint face, 3-11 / 3-02
2,775.89
Centralizer 2
2,776.56
Top slot, joint 3-02
2,778.00
Top of Lower Kione perforations
2,798.00
Bottom of Lower Kione perforations
2,803.50
Bottom slot, joint 3-02
2,804.17
Centralizer 1
2,805.00
Bottom of liner / top face of latch seal assembly box
2,806.00
Top of sump packer
2  JOINT LIST, bottom to top (run in this order)
No.
Tally joint
Heat
Type
Made-up ft
Bottom face
Top face
Bottom slot
Top slot
1
3-02
H71824
Slotted
31.52
2,805.00
2,773.48
2,803.50
2,776.56
2
3-11
H71830
Slotted
31.59
2,773.48
2,741.89
2,771.98
2,745.04
3
3-05
H71824
Blank
31.70
2,741.89
2,710.19
-
-
4
3-01
H71824
Blank
31.46
2,710.19
2,678.73
-
-
Total made-up 126.27 ft.  4-1/2 in. 11.6 lb/ft K-55 LTC, rack 3.  Depths in ft KB.  No pups, no crossovers.
3  CENTRALIZERS, 6 sets, 6-1/16 in. over fins
Set
Joint
Position on joint
Center, ft KB
1
3-02
Pin end, 4 in. below bottom slot
2,804.17
2
3-02
Coupling end, 4 in. above top slot
2,775.89
3
3-11
Pin end, 4 in. below bottom slot
2,772.65
4
3-11
Coupling end, 4 in. above top slot
2,744.37
5
3-05
Mid-length
2,726.04
6
3-01
Mid-length
2,694.46
NOTES
1. Depths are ft KB. Drawing not to scale; joint and slot depths are calculated from the tally.
2. GRAVEL: 16/30 U.S. mesh, median 0.0350 in. Slots are 0.016 in. wide at OD, cut for this gravel.
3. Connections 4-1/2 in. LTC 8rd, pin down. Run 3-02 first. Match each stenciled joint number
    to the joint list before it goes in the hole. Keep this order.
4. Joint faces are made-up faces: top face of the coupling below meets the pin above.
5. Liner latches into the sump packer and hangs from the gravel pack packer. Sump packer, latch
    seal assembly, gravel pack packer, washpipe and gravel by Tisdale.
6. All depths are with the latch landed and the top of the sump packer at 2,806.00 ft. If it is set
    elsewhere, every liner depth moves by the same amount. Slots still meet the order with the
    packer up to 0.50 ft shallower or 1.44 ft deeper. Outside that, call Elkhorn before running.
7. Packer bottom connection must fall between 2,665 and 2,685 ft KB. It is at 2,678.73.
8. Maximum pull on liner at the gravel pack packer 45,000 lb. Maximum differential, outside to
    inside, 1,040 psi. Do not rotate.
9. Liner ID 4.000 in., drift 3.875 in. Coupling OD 5.000 in. Weight in air 1,465 lb.
10. Customer PO 4-21-118. Designed to ES-01 Rev F, no deviations. Slotted joint: see sheet 2.

--- page 2 of 2 ---
ELKHORN LINER & SCREEN
Sacramento, California
TITLE
DRAWING NO.
CUSTOMER
WELL
DRAWN
CHECKED
APPROVED
DATE
SCALE
SHOP JOB
SHEET
REV
Slotted joint, 4-1/2 in., details
EL-2611-01
Tisdale Gas Partners
Wilbur Slough 4-21
16 Apr 2026
As noted
2611
2 of 2
0
1  SLOTTED JOINT, 3-02 and 3-11 (pin end at left, not to scale)
3.00
6.00
8.00
4.00
4.00
8.00
see table (N)
Inches. Fin sets both ends, 4 at 90 deg.
No fins over slots.
18.00 blank, pin end
SLOTTED LENGTH 26.94 ft (323.27 in.), 108 rows, both joints
blank, coupling end, see table (K); 36 min.
19.136 to blade center, row 1
107 spaces at 3.000 = 321.000 between blade centers, row 1 to row 108
MADE-UP LENGTH, see table (B)
made-up
face
coupling
CUT TABLE
Joint
3-02
3-11
A
Heat
H71824
H71830
B
Made-up length, ft
31.52
31.59
C
Overall length, ft
31.77
31.84
D
Rows
108
108
E
Slots per row
64
64
F
Slots in joint
6,912
6,912
G
Slotted length, ft
26.94
26.94
H
Pin end blank, in.
18.00
18.00
J
Last row blade center from pin face, in.
340.136
340.136
K
Coupling end blank, in.
36.97
37.81
L
Pin end fins, from pin face, in.
6.00 to 14.00
6.00 to 14.00
M
Coupling end fins, from pin face, in.
345.27 to 353.27
345.27 to 353.27
N
Coupling face to near end of fins, in.
24.97
25.81
P
Feeler gauge rows, from pin end
10, 20 ... 100
10, 20 ... 100
Pin face = made-up face on pin. 256 slots per ft, 3.62 percent open area.
2  SLOT PATTERN, OD SURFACE LAID OUT FLAT
(along pipe 1:2, across pipe 4:1)
0.2209
at OD
5.625 deg
0.1104
2.8125 deg
(half space)
3.000 row pitch
2.272 slot at OD
row 1
row 2 (offset)
row 3
PIN END
3  SECTION ALONG SLOT (1:1)
2.272 at OD
1.500 at ID
0.419
plunge
0.250 wall
3-1/2 in. dia. blade B-16, path shown in phantom
OD
ID
4  SECTION ACROSS SLOTS (8:1)
0.016 +0.001/-0.002 at OD
0.2209 spacing at OD (arc)
0.042 ref. at ID
0.154 metal at ID (0.150 min.)
6 deg included,
two passes at 3 deg,
narrow side at OD
0.250 wall
5  CENTRALIZER SECTION (1:2)
Casing ID 6.366
(chain-dotted)
Fin 3/8 x 8 plate,
0.781 high, 4 at 90 deg
1/4 fillet, both sides
Pipe 4.500 OD,
0.250 wall
6-1/16 (6.0625) over fins,
maximum. Must pass a
6.241 drift casing.
BLANK JOINTS 3-05 AND 3-01: one fin set each, no slots
Joint
Heat
Made-up ft
Fins, from pin made-up face, in.
Center, ft
3-05
H71824
31.70
186.20 to 194.20
15.85
3-01
H71824
31.46
184.76 to 192.76
15.73
Same fins and welds as view 5. Stencil 2611, joint number and PIN DOWN arrow
12 in. below the coupling, as note 11.
Slots are cut for 16/30 U.S. mesh gravel. Unless noted, dimensions are inches.
NOTES
1. Material: 4-1/2 in. 11.6 lb/ft K-55 casing, LTC 8rd, rack 3. Slot joints
    3-02 and 3-11 only. Use full joints; do not cut or re-thread.
2. Saw: blade B-16, index plate 64, stagger half a division,
    feed stop 3 in., head tilt 3 deg each way, two passes per slot.
3. Set saw from OD length 2.272 and plunge 0.419 (from OD).
4. Start at pin end. Made-up face is 3.00 from end of pin, so row 1
    begins 21.00 from end of pin. Remainder to coupling end.
5. Never less than 18 blank at pin end or 36 at coupling end,
    made-up face to nearest end of slot at OD.
6. Slot width tolerance +0.001/-0.002 at OD.
7. Deburr ID and OD. No wire edge left in slots.
8. Drift full length, 3.875 in., after slotting and fin welding.
9. Feeler gauge one slot in every tenth row (10 per joint), record.
10. Protect threads during cutting.
11. Stencil 2611, joint number and PIN DOWN arrow 12 in. below
    the coupling.
12. ES-01 Rev F applies. No deviations.
```
