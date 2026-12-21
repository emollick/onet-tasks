# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HD-350\_cylinder\_calculations.xlsx

[Open the file](output/HD-350_cylinder_calculations.xlsx) · Excel workbook, 79 KB

**Sheet: Summary**

| HD-350 cylinder review: calculation summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Backs up the review letter. Based on 350-HYD-03 Rev C, DB-350-01 Rev B, 350-GA-02 Rev C, PW-26 and SM-210 Rev F. |   |   |   |   |   |   |   |   |   |
| Item | Function | Qty | Build as drawn? | Change | Stowed (in) | PW model code | Checks failed, as drawn | Checks failed, as changed | First reseal, after season |
| HD-01 | Hopper lift | 2 | Yes, with a change | Cap port SAE-10 to SAE-12. Rod port stays SAE-10. | 63.5 | PW-400-250-4450-TT-12/10-E-NC-L | 1 | 0 | 4 |
| HD-02 | Hopper tilt | 2 | Yes, with a change | Move base pin F 1.75 in, to X 38.44, Y 16.49. Stowed 42.00 to 43.75 in. | 43.75 | PW-300-175-3000-TT-10-E-NC-L | 1 | 0 | 5 |
| HD-03 | Stabilizer leg | 2 | Yes, with a change | Rod 1.50 to 2.00 in. | 36 | PW-300-200-2400-TT-8-E-NC-L | 1 | 0 | 5 |
| HD-04 | Tongue swing | 1 | Yes | None | 32 | PW-350-200-2000-TT-10-E-NC-0 | 0 | 0 | 5 |
| HD-05 | Inlet chute fold | 1 | Yes, with a change | Set section flow at 6 gpm, not 12. Cylinder unchanged. | 33.5 | PW-200-125-2400-TT-8-E-NC-0 | 2 | 0 | 5 |
| HD-06 | Hopper lid | 2 | Yes | None | 50 | PW-200-113-3600-CC-8-E-NC-0 | 0 | 0 | 5 |
| HD-07 | Tongue jack | 1 | Yes | None | 25 | PW-250-150-1400-TT-8-E-NC-L | 0 | 0 | 5 |
| Shop hours |   |   | Hours per cart per season |   |   |   |   |   |   |
| Design case average |   |   | 19.0406 |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |   |
| Inputs |   |   | System, weights, pin coordinates, loads by position. Start here if loads move. |   |   |   |   |   |   |
| As drawn |   |   | Every catalog check on Rev C of the schedule. |   |   |   |   |   |   |
| As changed |   |   | The same checks with the changes made. Orange cells are the changes. |   |   |   |   |   |   |
| Lift and tip loads |   |   | HD-01 and HD-02 loads and column factor every 5 percent of stroke. |   |   |   |   |   |   |
| HD-02 pin move |   |   | Every base pin position from 0 to 3.00 in. |   |   |   |   |   |   |
| Options |   |   | Other rods, ports and flows tried, and why they were not used. |   |   |   |   |   |   |
| Service |   |   | Dump log totals, seal life, first reseal, shop hours. |   |   |   |   |   |   |
| Catalog |   |   | PW-26 and SM-210 values used. |   |   |   |   |   |   |
| Dump log |   |   | Log as received. |   |   |   |   |   |   |
| If weights or pin positions change, edit Inputs. If only the schedule loads change, edit the loads on As drawn and the table on Inputs. The Change column is typed text except HD-02. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Cream cells are inputs. Change them here and every sheet follows. Cylinder sizes are inputs on As drawn and As changed. |   |   |   |   |   |
| System | Value | Unit | Source |   |   |
| Main relief setting | 2750 | psi | DB-350-01 s2 |   |   |
| Pressure at cylinder ports, moving | 2500 | psi | DB-350-01 s2 |   |   |
| Selection factor on force | 0.9 |   | PW-26 s3 |   |   |
| Pump flow | 28 | gpm | DB-350-01 s2 |   |   |
| Fluid | HEES |   | DB-350-01 s2 |   |   |
| Fluid temperature, sustained | 185 | °F | DB-350-01 s2 |   |   |
| Cold start | 0 | °F | DB-350-01 s2 |   |   |
| Salt spray required, ASTM B117 | 240 | h | DB-350-01 s5 |   |   |
| Rod elastic modulus E | 29000000 | psi | PW-26 s4 |   |   |
| Rod yield Sy | 100000 | psi | PW-26 s4 |   |   |
| Minimum column safety factor | 3 |   | PW-26 s4 |   |   |
| Maximum rod speed | 20 | in/s | PW-26 s5 |   |   |
| Speed constant | 3.85 |   | PW-26 s5 |   |   |
| Cc, column slenderness limit | 75.6596 |   | PW-26 s4, calculated |   |   |
| Weights and limits | Value | Unit | Source |   |   |
| Product, 350 cu ft at 30 lb/cu ft | 10500 | lb | DB-350-01 s3 |   |   |
| Hopper with lids | 4100 | lb | DB-350-01 s3 |   |   |
| Carrier, tip cylinders, share of arms | 1900 | lb | DB-350-01 s3 |   |   |
| Load factor, shock and pin friction | 1.15 |   | DB-350-01 s3 |   |   |
| Stations sharing the load | 2 |   | DB-350-01 s3 |   |   |
| Minimum tip angle | 69 | deg | DB-350-01 s4 |   |   |
| Most HD-02 base pin may move | 3 | in | DB-350-01 s4 |   |   |
| Load on HD-01 linkage, per station | 9487.5 | lb | Calculated. Acts at pin D (parallel arms) |   |   |
| Load tipped by HD-02, per station | 8395 | lb | Calculated. Acts at hopper CG |   |   |
| Pin coordinates, stowed | X (in) | Y (in) | Source |   |   |
| A  arm pivot | 0 | 84 | 350-GA-02 Rev C |   |   |
| B  HD-01 base pin | 47.65 | 15.43 | 350-GA-02 Rev C |   |   |
| C  HD-01 rod pin | 35.45 | 77.75 | 350-GA-02 Rev C |   |   |
| D  arm / carrier pin | 82.72 | 69.41 | 350-GA-02 Rev C |   |   |
| E  hopper hinge | 8 | 44 | 350-GA-02 Rev C |   |   |
| F  HD-02 base pin, as drawn | 38.6 | 18.24 | 350-GA-02 Rev C |   |   |
| G  HD-02 rod pin | 42.44 | 60.06 | 350-GA-02 Rev C |   |   |
| CG  hopper and full load | 48 | 66 | 350-GA-02 Rev C |   |   |
| Loads by position (T. Nunez, 10/06/2026) | % stroke | Stroke out (in) | Pin to pin (in) | Axial load (lb) | Source |
| HD-01 | 0 | 0 | 63.5 | 23360 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-01 | 0.25 | 11.125 | 74.625 | 21920 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-01 | 0.5 | 22.25 | 85.75 | 20670 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-01 | 0.75 | 33.375 | 96.875 | 18320 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-01 | 1 | 44.5 | 108 | 12330 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-02 | 0 | 0 | 42 | 10230 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-02 | 0.25 | 7.5 | 49.5 | 9390 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-02 | 0.5 | 15 | 57 | 7720 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-02 | 0.75 | 22.5 | 64.5 | 4450 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |
| HD-02 | 1 | 30 | 72 | -3760 | 350-HYD-03 Rev C, Loads by Position. + push, - pull |

**Sheet: As drawn**

| Checks, cylinders as drawn (350-HYD-03 Rev C) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cream cells are copied from your schedule. Seal and finish are not on the schedule, so they are not checked here. |   |   |   |   |   |   |   |   |
| Item | Rule or source | HD-01 | HD-02 | HD-03 | HD-04 | HD-05 | HD-06 | HD-07 |
| Function |   | Hopper lift | Hopper tilt | Stabilizer leg | Tongue swing | Inlet chute fold | Hopper lid | Tongue jack |
| Quantity per cart | Schedule | 2 | 2 | 2 | 1 | 1 | 2 | 1 |
| Bore (in) | Schedule | 4 | 3 | 3 | 3.5 | 2 | 2 | 2.5 |
| Rod (in) | Schedule | 2.5 | 1.75 | 1.5 | 2 | 1.25 | 1.125 | 1.5 |
| Stroke (in) | Schedule | 44.5 | 30 | 24 | 20 | 24 | 36 | 14 |
| Stowed length, pin to pin (in) | Schedule | 63.5 | 42 | 36 | 32 | 33.5 | 50 | 25 |
| Base mount, T or C | Schedule | T | T | T | T | T | C | T |
| Rod mount, T or C | Schedule | T | T | T | T | T | C | T |
| Pin (in) | Schedule | 1.5 | 1.25 | 1.25 | 1.5 | 1 | 1 | 1 |
| Cap port, SAE | Schedule | 10 | 10 | 8 | 10 | 8 | 8 | 8 |
| Rod port, SAE | Schedule | 10 | 10 | 8 | 10 | 8 | 8 | 8 |
| Section flow (gpm) | Schedule | 28 | 24 | 12 | 12 | 12 | 12 | 6 |
| Cylinders sharing the section | Schedule general note. Flow is the total to a pair | 2 | 2 | 2 | 1 | 1 | 2 | 1 |
| Max time to extend (s) | Schedule | 12 | 6 | 8 | 5 | 4 | 6 | 5 |
| Max push (lb) | Schedule | 23360 | 10230 | 9500 | 15000 | 1100 | 850 | 4500 |
| Max pull (lb) | Schedule | 0 | 3760 | 600 | 13000 | 900 | 600 | 300 |
| Can be stopped from outside | Schedule, DB-350-01 s3 | No | No | Yes | Yes | No | No | Yes |
| Load-holding valve, L or 0 | Schedule | L | L | L | 0 | 0 | 0 | L |
| Seal package | Set by fluid and temperature | not given | not given | not given | not given | not given | not given | not given |
| Rod finish | Set by 240 h spec and rod size | not given | not given | not given | not given | not given | not given | not given |
| Sizes |   |   |   |   |   |   |   |   |
| Rod is standard for the bore | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Stroke within maximum | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Relief within rated pressure | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Pin is the standard size | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Bore area x relief (lb) | Force on pins if stalled | 34557.5 | 19438.6 | 19438.6 | 26458.1 | 8639.38 | 8639.38 | 13499 |
| Pin joint rating covers it | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Force |   |   |   |   |   |   |   |   |
| Push area (sq in) | Bore area | 12.5664 | 7.0686 | 7.0686 | 9.6211 | 3.1416 | 3.1416 | 4.9087 |
| Pull area (sq in) | Bore less rod area | 7.6576 | 4.6633 | 5.3014 | 6.4795 | 1.9144 | 2.1476 | 3.1416 |
| Push available (lb) | Area x port pressure x 0.90, PW-26 s3 | 28274.3 | 15904.3 | 15904.3 | 21647.5 | 7068.58 | 7068.58 | 11044.7 |
| Push covers load |   | OK | OK | OK | OK | OK | OK | OK |
| Pull available (lb) | Area x port pressure x 0.90 | 17229.7 | 10492.4 | 11928.2 | 14579 | 4307.42 | 4832.04 | 7068.58 |
| Pull covers load |   | OK | OK | OK | OK | OK | OK | OK |
| Length |   |   |   |   |   |   |   |   |
| Extended length (in) | Stowed + stroke | 108 | 72 | 60 | 52 | 57.5 | 86 | 39 |
| Stop tube (in) | 1 in per 10 in or part above 60, PW-26 s4 | 5 | 2 | 0 | 0 | 0 | 3 | 0 |
| A + clevis ends (in) | PW-26 s2 | 12 | 10.25 | 10.25 | 11 | 8.5 | 10 | 9.25 |
| Load-holding valve, add (in) | PW-26 s2 | 1.5 | 1.5 | 1.5 | 0 | 0 | 0 | 1.5 |
| Shortest buildable stowed length (in) | Stroke + A + stop tube + options | 63 | 43.75 | 35.75 | 31 | 32.5 | 49 | 24.75 |
| Spare (in) | Stowed length less shortest | 0.5 | -1.75 | 0.25 | 1 | 1 | 1 | 0.25 |
| Fits stowed length |   | OK | FAIL | OK | OK | OK | OK | OK |
| Flow and speed |   |   |   |   |   |   |   |   |
| Flow to each cylinder (gpm) | Section flow / cylinders | 14 | 12 | 6 | 12 | 12 | 6 | 6 |
| Cap port flow when retracting (gpm) | Supply x push area / pull area, PW-26 s5 | 22.9744 | 18.1895 | 8 | 17.8182 | 19.6923 | 8.7771 | 9.375 |
| Cap port limit (gpm) | PW-26 s5 | 19 | 19 | 12 | 19 | 12 | 12 | 12 |
| Cap port |   | FAIL | OK | OK | OK | FAIL | OK | OK |
| Rod port limit (gpm) | PW-26 s5 | 19 | 19 | 12 | 19 | 12 | 12 | 12 |
| Rod port |   | OK | OK | OK | OK | OK | OK | OK |
| Both ports offered on this bore | PW-26 s5 | OK | OK | OK | OK | OK | OK | OK |
| Extend speed (in/s) | 3.85 x gpm / area | 4.2892 | 6.536 | 3.268 | 4.8019 | 14.7059 | 7.353 | 4.7059 |
| Retract speed (in/s) |   | 7.0387 | 9.9071 | 4.3573 | 7.1301 | 24.1328 | 10.7563 | 7.353 |
| Speed, 20 in/s maximum | PW-26 s5 | OK | OK | OK | OK | FAIL | OK | OK |
| Time to extend (s) |   | 10.3748 | 4.59 | 7.344 | 4.165 | 1.632 | 4.896 | 2.975 |
| Extend time |   | OK | OK | OK | OK | OK | OK | OK |
| Lowest section setting that meets time (gpm) | From extend time | 24.2079 | 18.36 | 11.016 | 9.996 | 4.896 | 9.792 | 3.57 |
| Highest section setting allowed (gpm) | From port, speed and pump limits | 23.1562 | 25.0694 | 18 | 12.7959 | 7.3125 | 16.4062 | 7.68 |

… (21 more rows in the original file)

**Sheet: As changed**

| Checks, cylinders as changed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Orange cells are the changes. Other cylinder data is read from As drawn. Type over any cell to try a size. |   |   |   |   |   |   |   |   |
| Item | Rule or source | HD-01 | HD-02 | HD-03 | HD-04 | HD-05 | HD-06 | HD-07 |
| Function |   | Hopper lift | Hopper tilt | Stabilizer leg | Tongue swing | Inlet chute fold | Hopper lid | Tongue jack |
| Quantity per cart | Schedule | 2 | 2 | 2 | 1 | 1 | 2 | 1 |
| Bore (in) | Schedule | 4 | 3 | 3 | 3.5 | 2 | 2 | 2.5 |
| Rod (in) | Schedule | 2.5 | 1.75 | 2 | 2 | 1.25 | 1.125 | 1.5 |
| Stroke (in) | Schedule | 44.5 | 30 | 24 | 20 | 24 | 36 | 14 |
| Stowed length, pin to pin (in) | Schedule | 63.5 | 43.75 | 36 | 32 | 33.5 | 50 | 25 |
| Base mount, T or C | Schedule | T | T | T | T | T | C | T |
| Rod mount, T or C | Schedule | T | T | T | T | T | C | T |
| Pin (in) | Schedule | 1.5 | 1.25 | 1.25 | 1.5 | 1 | 1 | 1 |
| Cap port, SAE | Schedule | 12 | 10 | 8 | 10 | 8 | 8 | 8 |
| Rod port, SAE | Schedule | 10 | 10 | 8 | 10 | 8 | 8 | 8 |
| Section flow (gpm) | Schedule | 28 | 24 | 12 | 12 | 6 | 12 | 6 |
| Cylinders sharing the section | Schedule general note. Flow is the total to a pair | 2 | 2 | 2 | 1 | 1 | 2 | 1 |
| Max time to extend (s) | Schedule | 12 | 6 | 8 | 5 | 4 | 6 | 5 |
| Max push (lb) | Schedule. HD-01, HD-02 also from Lift and tip loads | 23365.6 | 10230 | 9500 | 15000 | 1100 | 850 | 4500 |
| Max pull (lb) | Schedule. HD-02 from the moved pin geometry | 0 | 4487.58 | 600 | 13000 | 900 | 600 | 300 |
| Can be stopped from outside | Schedule, DB-350-01 s3 | No | No | Yes | Yes | No | No | Yes |
| Load-holding valve, L or 0 | Schedule | L | L | L | 0 | 0 | 0 | L |
| Seal package | Set by fluid and temperature | E | E | E | E | E | E | E |
| Rod finish | Set by 240 h spec and rod size | NC | NC | NC | NC | NC | NC | NC |
| Sizes |   |   |   |   |   |   |   |   |
| Rod is standard for the bore | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Stroke within maximum | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Relief within rated pressure | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Pin is the standard size | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Bore area x relief (lb) | Force on pins if stalled | 34557.5 | 19438.6 | 19438.6 | 26458.1 | 8639.38 | 8639.38 | 13499 |
| Pin joint rating covers it | PW-26 s1 | OK | OK | OK | OK | OK | OK | OK |
| Force |   |   |   |   |   |   |   |   |
| Push area (sq in) | Bore area | 12.5664 | 7.0686 | 7.0686 | 9.6211 | 3.1416 | 3.1416 | 4.9087 |
| Pull area (sq in) | Bore less rod area | 7.6576 | 4.6633 | 3.927 | 6.4795 | 1.9144 | 2.1476 | 3.1416 |
| Push available (lb) | Area x port pressure x 0.90, PW-26 s3 | 28274.3 | 15904.3 | 15904.3 | 21647.5 | 7068.58 | 7068.58 | 11044.7 |
| Push covers load |   | OK | OK | OK | OK | OK | OK | OK |
| Pull available (lb) | Area x port pressure x 0.90 | 17229.7 | 10492.4 | 8835.73 | 14579 | 4307.42 | 4832.04 | 7068.58 |
| Pull covers load |   | OK | OK | OK | OK | OK | OK | OK |
| Length |   |   |   |   |   |   |   |   |
| Extended length (in) | Stowed + stroke | 108 | 73.75 | 60 | 52 | 57.5 | 86 | 39 |
| Stop tube (in) | 1 in per 10 in or part above 60, PW-26 s4 | 5 | 2 | 0 | 0 | 0 | 3 | 0 |
| A + clevis ends (in) | PW-26 s2 | 12 | 10.25 | 10.25 | 11 | 8.5 | 10 | 9.25 |
| Load-holding valve, add (in) | PW-26 s2 | 1.5 | 1.5 | 1.5 | 0 | 0 | 0 | 1.5 |
| Shortest buildable stowed length (in) | Stroke + A + stop tube + options | 63 | 43.75 | 35.75 | 31 | 32.5 | 49 | 24.75 |
| Spare (in) | Stowed length less shortest | 0.5 | 0 | 0.25 | 1 | 1 | 1 | 0.25 |
| Fits stowed length |   | OK | OK | OK | OK | OK | OK | OK |
| Flow and speed |   |   |   |   |   |   |   |   |
| Flow to each cylinder (gpm) | Section flow / cylinders | 14 | 12 | 6 | 12 | 6 | 6 | 6 |
| Cap port flow when retracting (gpm) | Supply x push area / pull area, PW-26 s5 | 22.9744 | 18.1895 | 10.8 | 17.8182 | 9.8462 | 8.7771 | 9.375 |
| Cap port limit (gpm) | PW-26 s5 | 27 | 19 | 12 | 19 | 12 | 12 | 12 |
| Cap port |   | OK | OK | OK | OK | OK | OK | OK |
| Rod port limit (gpm) | PW-26 s5 | 19 | 19 | 12 | 19 | 12 | 12 | 12 |
| Rod port |   | OK | OK | OK | OK | OK | OK | OK |
| Both ports offered on this bore | PW-26 s5 | OK | OK | OK | OK | OK | OK | OK |
| Extend speed (in/s) | 3.85 x gpm / area | 4.2892 | 6.536 | 3.268 | 4.8019 | 7.353 | 7.353 | 4.7059 |
| Retract speed (in/s) |   | 7.0387 | 9.9071 | 5.8824 | 7.1301 | 12.0664 | 10.7563 | 7.353 |
| Speed, 20 in/s maximum | PW-26 s5 | OK | OK | OK | OK | OK | OK | OK |
| Time to extend (s) |   | 10.3748 | 4.59 | 7.344 | 4.165 | 3.264 | 4.896 | 2.975 |
| Extend time |   | OK | OK | OK | OK | OK | OK | OK |
| Lowest section setting that meets time (gpm) | From extend time | 24.2079 | 18.36 | 11.016 | 9.996 | 4.896 | 9.792 | 3.57 |
| Highest section setting allowed (gpm) | From port, speed and pump limits | 28 | 25.0694 | 13.3333 | 12.7959 | 7.3125 | 16.4062 | 7.68 |

… (21 more rows in the original file)

**Sheet: Lift and tip loads**

| Lift and tip loads through the stroke, with column check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Statics from your pin coordinates and weights, checked against the 10/06 run. + push, - pull. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HD-01 lift (stowed length and pins do not change) |   |   |   |   |   |   | HD-02 tilt, base pin F as drawn |   |   |   |   |   |   | HD-02 tilt, base pin F moved |   |
| % stroke | Pin to pin (in) | Angle (deg) | Load, statics (lb) | Load, schedule (lb) | Diff | Safety factor | % stroke | Pin to pin (in) | Angle (deg) | Load, statics (lb) | Load, schedule (lb) | Diff | Safety factor | % stroke | Pin to pin (in) |
| 0 | 63.5 | -0.005 | 23365.6 | 23360 | 0.0002 | 5.8251 | 0 | 42 | 0.0071 | 10229 | 10230 | -0.0001 | 7.3021 | 0 | 43.75 |
| 0.05 | 65.725 | 3.7383 | 22971.1 |   |   | 5.5308 | 0.05 | 43.5 | 2.6448 | 10109.6 |   |   | 6.8882 | 0.05 | 45.25 |
| 0.1 | 67.95 | 7.3984 | 22653.4 |   |   | 5.2471 | 0.1 | 45 | 5.3237 | 9967.96 |   |   | 6.5281 | 0.1 | 46.75 |
| 0.15 | 70.175 | 11.0012 | 22384.7 |   |   | 4.9786 | 0.15 | 46.5 | 8.0473 | 9802.14 |   |   | 6.2172 | 0.15 | 48.25 |
| 0.2 | 72.4 | 14.5674 | 22145.7 |   |   | 4.7278 | 0.2 | 48 | 10.8197 | 9609.97 |   |   | 5.9513 | 0.2 | 49.75 |
| 0.25 | 74.625 | 18.1142 | 21921.6 | 21920 | 0.0001 | 4.4956 | 0.25 | 49.5 | 13.6453 | 9388.91 | 9390 | -0.0001 | 5.7272 | 0.25 | 51.25 |
| 0.3 | 76.85 | 21.6565 | 21701 |   |   | 4.2821 | 0.3 | 51 | 16.5291 | 9135.94 |   |   | 5.5453 | 0.3 | 52.75 |
| 0.35 | 79.075 | 25.2077 | 21474 |   |   | 4.0873 | 0.35 | 52.5 | 19.4768 | 8847.48 |   |   | 5.4036 | 0.35 | 54.25 |
| 0.4 | 81.3 | 28.7802 | 21231.9 |   |   | 3.9107 | 0.4 | 54 | 22.4951 | 8519.23 |   |   | 5.3043 | 0.4 | 55.75 |
| 0.45 | 83.525 | 32.3866 | 20966.3 |   |   | 3.7521 | 0.45 | 55.5 | 25.5915 | 8145.97 |   |   | 5.2516 | 0.45 | 57.25 |
| 0.5 | 85.75 | 36.039 | 20668.7 | 20670 | -0.0001 | 3.6109 | 0.5 | 57 | 28.775 | 7721.26 | 7720 | 0.0002 | 5.2527 | 0.5 | 58.75 |
| 0.55 | 87.975 | 39.7506 | 20329.9 |   |   | 3.488 | 0.55 | 58.5 | 32.0559 | 7237.07 |   |   | 5.3204 | 0.55 | 60.25 |
| 0.6 | 90.2 | 43.5355 | 19939.6 |   |   | 3.383 | 0.6 | 60 | 35.4468 | 6683.2 |   |   | 5.4769 | 0.6 | 61.75 |
| 0.65 | 92.425 | 47.4094 | 19485.6 |   |   | 3.2971 | 0.65 | 61.5 | 38.9629 | 6046.45 |   |   | 5.7619 | 0.65 | 63.25 |
| 0.7 | 94.65 | 51.3902 | 18952.9 |   |   | 3.2323 | 0.7 | 63 | 42.6231 | 5309.33 |   |   | 6.2532 | 0.7 | 64.75 |
| 0.75 | 96.875 | 55.4994 | 18322.5 | 18320 | 0.0001 | 3.1917 | 0.75 | 64.5 | 46.4507 | 4448.04 | 4450 | -0.0004 | 7.1177 | 0.75 | 66.25 |
| 0.8 | 99.1 | 59.7629 | 17569.2 |   |   | 3.1807 | 0.8 | 66 | 50.4763 | 3429.12 |   |   | 8.8216 | 0.8 | 67.75 |
| 0.85 | 101.325 | 64.2131 | 16658.3 |   |   | 3.209 | 0.85 | 67.5 | 54.7401 | 2203.6 |   |   | 13.1244 | 0.85 | 69.25 |
| 0.9 | 103.55 | 68.8924 | 15539.7 |   |   | 3.2937 | 0.9 | 69 | 59.2972 | 696.018 |   |   | 39.765 | 0.9 | 70.75 |
| 0.95 | 105.775 | 73.8576 | 14137.8 |   |   | 3.4696 | 0.95 | 70.5 | 64.2276 | -1217.87 |   |   | pull | 0.95 | 72.25 |
| 1 | 108 | 79.1896 | 12330.2 | 12330 | 0 | 3.816 | 1 | 72 | 69.6534 | -3762.19 | -3760 | 0.0006 | pull | 1 | 73.75 |
| Highest push, lowest factor |   |   | 23365.6 |   |   | 3.1807 | Highest push, lowest factor |   |   | 10229 |   |   | 5.2516 | Highest push, lowest factor |   |
| Highest pull |   |   | 0 |   |   |   | Highest pull |   |   | -3762.19 |   |   |   | Highest pull |   |
| Geometry constants (in unless noted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pivot to base pin |   |   | 83.5007 |   |   |   | Pivot to base pin |   |   | 39.9992 |   |   |   | Pivot to base pin |   |
| Pivot to rod pin |   |   | 35.9967 |   |   |   | Pivot to rod pin |   |   | 38.0005 |   |   |   | Pivot to rod pin |   |
| Stowed length from coordinates |   |   | 63.5029 |   |   |   | Stowed length from coordinates |   |   | 41.9959 |   |   |   | Stowed length from coordinates |   |
| Pivot to load point |   |   | 83.9968 |   |   |   | Pivot to load point |   |   | 45.6508 |   |   |   | Pivot to load point |   |
| Load point angle, stowed (rad) |   |   | -0.1746 |   |   |   | Load point angle, stowed (rad) |   |   | 0.5028 |   |   |   | Load point angle, stowed (rad) |   |
| Included angle, stowed (rad) |   |   | 0.789 |   |   |   | Included angle, stowed (rad) |   |   | 1.1361 |   |   |   | Included angle, stowed (rad) |   |
| Where both a statics load and a schedule load exist at a position, the larger one is used. The orange cell is the lowest factor. In the pull range the rod cannot buckle. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HD-02 moved: no schedule loads exist yet for this pin position. T. Nunez to confirm with the geometry run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: HD-02 pin move**

| HD-02 base pin F: how far to move it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pin F moves away from G along the stowed centerline. The chosen stowed length comes from As changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pin F | X (in) | Y (in) | F to G (in) | Move (in) | Within 3.00 in |   |   |   |   |   |   |   |   |   |   |
| As drawn | 38.6 | 18.24 | 41.9959 | 0 | - |   |   |   |   |   |   |   |   |   |   |
| As changed, exact | 38.4396 | 16.4933 | 43.75 | 1.7541 | OK |   |   |   |   |   |   |   |   |   |   |
| As changed, for the drawing | 38.44 | 16.49 | 43.7532 | 1.7573 | OK |   |   |   |   |   |   |   |   |   |   |
| Stowed length (in) | Move (in) | Stop tube (in) | Shortest buildable (in) | Spare (in) | Fits | Tip angle (deg) | Tip 69° or more | Load at full tip (lb) | Factor near mid stroke | Extended (in) | E to F (in) | Incl. angle, extended (rad) | Incl. angle, stowed (rad) | Incl. angle, 14 in out (rad) | Load at 14 in out (lb) |
| 42 | 0 | 2 | 43.75 | -1.75 | FAIL | 69.6404 | OK | -3755.69 | 5.2447 | 72 | 40.0015 | 2.3516 | 1.1362 | 1.601 | 8011.7 |
| 42.25 | 0.25 | 2 | 43.75 | -1.5 | FAIL | 69.7961 | OK | -3853.96 | 5.1943 | 72.25 | 40.1449 | 2.3594 | 1.1413 | 1.6063 | 8017.62 |
| 42.5 | 0.5 | 2 | 43.75 | -1.25 | FAIL | 69.9528 | OK | -3954.22 | 5.1447 | 72.5 | 40.2894 | 2.3672 | 1.1463 | 1.6116 | 8023.51 |
| 42.75 | 0.75 | 2 | 43.75 | -1 | FAIL | 70.1104 | OK | -4056.52 | 5.0957 | 72.75 | 40.4348 | 2.375 | 1.1514 | 1.6169 | 8029.37 |
| 43 | 1 | 2 | 43.75 | -0.75 | FAIL | 70.2689 | OK | -4160.93 | 5.0475 | 73 | 40.5813 | 2.3828 | 1.1564 | 1.6221 | 8035.2 |
| 43.25 | 1.25 | 2 | 43.75 | -0.5 | FAIL | 70.4284 | OK | -4267.53 | 4.9999 | 73.25 | 40.7288 | 2.3906 | 1.1613 | 1.6273 | 8041.01 |
| 43.5 | 1.5 | 2 | 43.75 | -0.25 | FAIL | 70.5889 | OK | -4376.39 | 4.9529 | 73.5 | 40.8772 | 2.3983 | 1.1663 | 1.6324 | 8046.79 |
| 43.75 | 1.75 | 2 | 43.75 | 0 | OK | 70.7505 | OK | -4487.58 | 4.9066 | 73.75 | 41.0267 | 2.406 | 1.1712 | 1.6375 | 8052.55 |
| 44 | 2 | 2 | 43.75 | 0.25 | OK | 70.9132 | OK | -4601.19 | 4.861 | 74 | 41.1771 | 2.4137 | 1.176 | 1.6426 | 8058.27 |
| 44.25 | 2.25 | 2 | 43.75 | 0.5 | OK | 71.0769 | OK | -4717.31 | 4.8159 | 74.25 | 41.3285 | 2.4214 | 1.1808 | 1.6476 | 8063.97 |
| 44.5 | 2.5 | 2 | 43.75 | 0.75 | OK | 71.2418 | OK | -4836.02 | 4.7715 | 74.5 | 41.4809 | 2.429 | 1.1856 | 1.6526 | 8069.65 |
| 44.75 | 2.75 | 2 | 43.75 | 1 | OK | 71.4078 | OK | -4957.43 | 4.7277 | 74.75 | 41.6342 | 2.4367 | 1.1904 | 1.6575 | 8075.3 |
| 45 | 3 | 2 | 43.75 | 1.25 | OK | 71.575 | OK | -5081.62 | 4.6844 | 75 | 41.7884 | 2.4443 | 1.1951 | 1.6625 | 8080.92 |
| Orange is the chosen length. 1.75 in is the smallest move that fits. It also keeps the pull at full tip and the loss of frame clearance as small as possible. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns M to Q are working values. The factor is taken 14 in out, where it is lowest (see Lift and tip loads). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hinge E to G (in) | 38.0005 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Other sizes tried |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Why each change is what it is. Live, and uses the same limits as the check sheets. |   |   |   |   |   |   |   |
| HD-01: keep SAE-10 and turn the flow down, or open the cap port |   |   |   |   |   |   |   |
| Cap port, SAE | Section flow (gpm) | Cap flow, retract (gpm) | Port limit (gpm) | Port | Extend time (s) | Time | Both |
| 10 | 28 | 22.9744 | 19 | FAIL | 10.3748 | OK | FAIL |
| 10 | 23.1562 | 19 | 19 | OK | 12.545 | FAIL | FAIL |
| 10 | 24.5 | 20.1026 | 19 | FAIL | 11.857 | OK | FAIL |
| 12 | 28 | 22.9744 | 27 | OK | 10.3748 | OK | OK |
| HD-02: shortest buildable length with options dropped, against 42.00 in as drawn |   |   |   |   |   |   |   |
| Case | Stroke (in) | A (in) | Stop tube (in) | Valve L (in) | Shortest (in) | Available (in) | Fits |
| As drawn | 30 | 10.25 | 2 | 1.5 | 43.75 | 42 | FAIL |
| Without load-holding valve | 30 | 10.25 | 2 | 0 | 42.25 | 42 | FAIL |
| Rev A stroke of 28.00 in | 28 | 10.25 | 1 | 1.5 | 40.75 | 42 | OK |
| HD-03: rod sizes, stalled at relief, full extension |   |   |   |   |   |   |   |
| Rod (in) | Stall load (lb) | Length (in) | Critical load (lb) | Safety factor | Column | Pull available (lb) | Pull |
| 1.5 | 19438.6 | 60 | 19757.4 | 1.0164 | FAIL | 11928.2 | OK |
| 1.75 | 19438.6 | 60 | 36603.1 | 1.883 | FAIL | 10492.4 | OK |
| 2 | 19438.6 | 60 | 62443.2 | 3.2123 | OK | 8835.73 | OK |
| HD-04: rod sizes, stalled at relief, full extension |   |   |   |   |   |   |   |
| Rod (in) | Stall load (lb) | Length (in) | Critical load (lb) | Safety factor | Column | Pull available (lb) | Pull |
| 1.75 | 26458.1 | 52 | 48731.9 | 1.8419 | FAIL | 16235.7 | OK |
| 2 | 26458.1 | 52 | 83134.4 | 3.1421 | OK | 14579 | OK |
| 2.5 | 26458.1 | 52 | 202965 | 7.6712 | OK | 10602.9 | FAIL |
| HD-07: rod sizes, stalled at relief, full extension |   |   |   |   |   |   |   |
| Rod (in) | Stall load (lb) | Length (in) | Critical load (lb) | Safety factor | Column | Pull available (lb) | Pull |
| 1.25 | 13499 | 39 | 22551.7 | 1.6706 | FAIL | 8283.5 | OK |
| 1.5 | 13499 | 39 | 46763.1 | 3.4642 | OK | 7068.58 | OK |
| HD-05: section flow |   |   |   |   |   |   |   |
| Section flow (gpm) | Cap flow, retract (gpm) | Port limit (gpm) | Port | Retract speed (in/s) | Speed | Extend time (s) | Time |
| 12 | 19.6923 | 12 | FAIL | 24.1328 | FAIL | 1.632 | OK |
| 8 | 13.1282 | 12 | FAIL | 16.0885 | OK | 2.448 | OK |
| 7 | 11.4872 | 12 | OK | 14.0775 | OK | 2.7977 | OK |
| 6 | 9.8462 | 12 | OK | 12.0664 | OK | 3.264 | OK |
| 5 | 8.2051 | 12 | OK | 10.0553 | OK | 3.9168 | OK |
| 4.5 | 7.3846 | 12 | OK | 9.0498 | OK | 4.352 | FAIL |
| Highest relief setting before a stalled rod drops below 3.0 |   |   |   |   |   |   |   |
| Cylinder | Relief limit (psi) |   |   |   |   |   |   |
| HD-03 | 2944.64 |   |   |   |   |   |   |
| HD-04 | 2880.27 |   |   |   |   |   |   |
| HD-07 | 3000 |   |   |   |   |   |   |
| HD-05 and HD-06: if something did block the rod at full extension with relief behind it |   |   |   |   |   |   |   |
| Cylinder | Stall load (lb) | Critical load (lb) | Safety factor |   |   |   |   |
| HD-05 | 8639.38 | 10374.6 | 1.2009 |   |   |   |   |
| HD-06 | 8639.38 | 3042.85 | 0.3522 |   |   |   |   |
| These two rods rely on your statement that they cannot be stopped from outside. |   |   |   |   |   |   |   |

**Sheet: Service**

| Seal life, first reseal and shop hours |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SM-210 Rev F sections 3 and 4. Design case is the busiest HD-250 in the log. |   |   |   |   |   |   |   |   |   |   |
| Cart | Dumps | Hours | Working days | Busiest |   |   |   |   |   |   |
| HD250-0117 | 1326 | 589.9 | 76 |   |   |   |   |   |   |   |
| HD250-0121 | 1017 | 501.5 | 68 |   |   |   |   |   |   |   |
| HD250-0126 | 2013 | 788.7 | 89 | design case |   |   |   |   |   |   |
| HD250-0133 | 718 | 366.9 | 51 |   |   |   |   |   |   |   |
| HD250-0140 | 1468 | 633.9 | 78 |   |   |   |   |   |   |   |
| Design case used | 2013 | 788.7 | 89 | type over to test |   |   |   |   |   |   |
| Seal life | Value | Unit | Source |   |   |   |   |   |   |   |
| Base life | 175000 | ft | SM-210 s4 |   |   |   |   |   |   |   |
| Service class factor, severe | 0.5 |   | SM-210 s2, s4. Orchard, own dust |   |   |   |   |   |   |   |
| Temperature factor | 0.8 |   | At the Inputs temperature |   |   |   |   |   |   |   |
| Seal life in this cart | 70000 | ft |   |   |   |   |   |   |   |   |
| Calendar limit | 5 | years | SM-210 s4 |   |   |   |   |   |   |   |
| Fluid must stay at ISO 18/16/13 or cleaner. The base life assumes it. |   |   |   |   |   |   |   |   |   |   |
| First reseal | HD-01 | HD-02 | HD-03 | HD-04 | HD-05 | HD-06 | HD-07 |   |   |   |
| Function | Hopper lift | Hopper tilt | Stabilizer leg | Tongue swing | Inlet chute fold | Hopper lid | Tongue jack |   |   |   |
| Quantity | 2 | 2 | 2 | 1 | 1 | 2 | 1 |   |   |   |
| Stroke (in) | 44.5 | 30 | 24 | 20 | 24 | 36 | 14 |   |   |   |
| Cycles per season | 2013 | 2013 | 2013 | 2013 | 2013 | 2013 | 89 |   |   |   |
| Rod travel per season (ft) | 14929.8 | 10065 | 8052 | 6710 | 8052 | 12078 | 207.667 |   |   |   |
| Seasons to travel limit | 4.6886 | 6.9548 | 8.6935 | 10.4322 | 8.6935 | 5.7957 | 337.079 |   |   |   |
| First reseal, after season | 4 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |   |
| Set by | travel | 5 years | 5 years | 5 years | 5 years | 5 years | 5 years |   |   |   |
| Dumps to travel limit | 9438.2 | 14000 | 17500 | 21000 | 17500 | 11666.7 | n/a |   |   |   |
| Dumps per season that bring it under 5 | 1887.64 | 2800 | 3500 | 4200 | 3500 | 2333.33 | n/a |   |   |   |
| Reseal, shop h per cylinder | 3 | 2 | 2 | 2.5 | 1.5 | 1.5 | 1.75 |   |   |   |
| Reseal, shop h per cart | 6 | 4 | 4 | 2.5 | 1.5 | 3 | 1.75 |   |   |   |
| Reseal, h per season, average | 1.5 | 0.8 | 0.8 | 0.5 | 0.3 | 0.6 | 0.35 |   |   |   |
| Seal kit | PWK-400-E | PWK-300-E | PWK-300-E | PWK-350-E | PWK-200-E | PWK-200-E | PWK-250-E |   |   |   |
| Shop hours per season, design case | Interval | Times per season | Cylinders | h each | h per season | Source |   |   |   |   |
| Tightness check, pins, hose ends, gland | 125 | 6.3096 | 11 | 0.1 | 6.9406 | SM-210 s3 no. 3, severe |   |   |   |   |
| Drift test, load-holding cylinders | season | 1 | 7 | 0.25 | 1.75 | SM-210 s3 no. 4, severe |   |   |   |   |
| Rod wiper | season | 1 | 11 | 0.5 | 5.5 | SM-210 s3 no. 5, severe |   |   |   |   |
| Reseal, averaged over the interval |   |   |   |   | 4.85 | SM-210 s4 |   |   |   |   |
| Plan per cart per season |   |   |   |   | 19.0406 |   |   |   |   |   |
| Skip the separate wiper in a reseal season? 1 = yes | 0 | Left at 0. SM-210 does not say the seal kit includes a wiper. |   |   |   |   |   |   |   |   |
| Not included: travel, blocking up, getting at pins, operator greasing and daily checks. |   |   |   |   |   |   |   |   |   |   |
| Season by season | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Routine shop work (h) | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 | 14.1906 |
| Reseals due (h) | 0 | 0 | 0 | 6 | 16.75 | 0 | 0 | 6 | 0 | 16.75 |
| Total (h) | 14.1906 | 14.1906 | 14.1906 | 20.1906 | 30.9406 | 14.1906 | 14.1906 | 20.1906 | 14.1906 | 30.9406 |
| Reseals are counted in the off season that follows the season shown. |   |   |   |   |   |   |   |   |   |   |
| If the HD-350 replaced each cart | HD250-0117 | HD250-0121 | HD250-0126 | HD250-0133 | HD250-0140 |   |   |   |   |   |
| Seasons to HD-01 travel limit | 7.1178 | 9.2804 | 4.6886 | 13.1451 | 6.4293 |   |   |   |   |   |
| HD-01 first reseal, after season | 5 | 5 | 4 | 5 | 5 |   |   |   |   |   |
| HD-06 first reseal, after season | 5 | 5 | 5 | 5 | 5 |   |   |   |   |   |
| Other cylinders, after season | 5 | 5 | 5 | 5 | 5 |   |   |   |   |   |
| Shop hours per season, average | 16.9911 | 16.2132 | 19.0406 | 15.0287 | 17.3783 |   |   |   |   |   |
| If the fluid runs hotter or cooler | Life factor | Seal life (ft) | HD-01 seasons | HD-01 reseal after | HD-06 seasons | HD-06 reseal after | HD-02 seasons |   |   |   |
| 161 to 180 °F | 0.9 | 78750 | 5.2747 | 5 | 6.5201 | 5 | 7.8241 |   |   |   |
| 181 to 200 °F (design case) | 0.8 | 70000 | 4.6886 | 4 | 5.7957 | 5 | 6.9548 |   |   |   |
| 201 to 225 °F | 0.6 | 52500 | 3.5165 | 3 | 4.3467 | 4 | 5.2161 |   |   |   |

**Sheet: Catalog**

| Catalog and service manual data |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From PW-26 (03/2026) and SM-210 Rev F. Transcribed, not calculated. |   |   |   |   |   |   |   |   |   |   |
| Bore (in) | Max stroke (in) | Rated psi | Std pin (in) | Pin joint rating (lb) | A, cross tube both ends (in) | Each clevis, add (in) | Option L, add (in) | Port 8 | Port 10 | Port 12 |
| 2 | 48 | 3000 | 1 | 16000 | 8.5 | 0.75 | n/a | STD | - | - |
| 2.5 | 60 | 3000 | 1 | 16000 | 9.25 | 0.75 | 1.5 | STD | OPT | - |
| 3 | 72 | 3000 | 1.25 | 25000 | 10.25 | 0.75 | 1.5 | STD | OPT | - |
| 3.5 | 72 | 3000 | 1.5 | 36000 | 11 | 0.75 | 1.5 | OPT | STD | OPT |
| 4 | 84 | 3000 | 1.5 | 36000 | 12 | 0.75 | 1.5 | - | STD | OPT |
| 5 | 96 | 3000 | 2 | 64000 | 13.75 | 0.75 | 1.5 | - | OPT | STD |
| Standard bore/rod | Rod (in) |   | SAE port | Max flow (gpm) |   | Seal package | HEES allowed | Min °F | Max °F |   |
| 2 | 1.125 |   | 8 | 12 |   | S | No | -20 | 200 |   |
| 2 | 1.25 |   | 10 | 19 |   | E | Yes | -20 | 225 |   |
| 2.5 | 1.25 |   | 12 | 27 |   | V | Yes | 5 | 350 |   |
| 2.5 | 1.5 |   |   |   |   |   |   |   |   |   |
| 3 | 1.5 |   | Temp above (°F) | Life factor |   | Rod finish | Salt spray (h) | Min rod (in) | Max rod (in) |   |
| 3 | 1.75 |   | -100 | 1 |   | HC | 96 | 0 | 99 |   |
| 3 | 2 |   | 160 | 0.9 |   | BN | 200 | 1.5 | 99 |   |
| 3.5 | 1.75 |   | 180 | 0.8 |   | NC | 480 | 1 | 2.5 |   |
| 3.5 | 2 |   | 200 | 0.6 |   |   |   |   |   |   |
| 3.5 | 2.5 |   | Factor applies above the temperature shown. SM-210 s4: to 160 = 1.0, 161 to 180 = 0.9, 181 to 200 = 0.8, 201 to 225 = 0.6 |   |   |   |   |   |   |   |
| 4 | 2 |   |   |   |   |   |   |   |   |   |
| 4 | 2.5 |   |   |   |   |   |   |   |   |   |
| 5 | 2.5 |   |   |   |   |   |   |   |   |   |
| 5 | 3 |   |   |   |   |   |   |   |   |   |
| Reseal, bore (in) | Shop h/cylinder | Seal kit |   |   |   |   |   |   |   |   |
| 2 | 1.5 | PWK-200 |   |   |   |   |   |   |   |   |
| 2.5 | 1.75 | PWK-250 |   |   |   |   |   |   |   |   |
| 3 | 2 | PWK-300 |   |   |   |   |   |   |   |   |
| 3.5 | 2.5 | PWK-350 |   |   |   |   |   |   |   |   |
| 4 | 3 | PWK-400 |   |   |   |   |   |   |   |   |
| 5 | 4 | PWK-500 |   |   |   |   |   |   |   |   |

**Sheet: Dump log**

| HD-250 dump log, 2025-26 season |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| As received, with hours per day added in column H. |   |   |   |   |   |   |   |
| Date | Cart SN | Grower | Meter start | Meter end | Dumps | Notes | Hours |
| 2025-10-27 | HD250-0126 | Mesquite Bend Pecans | 1975.4 | 1985.2 | 29 |   | 9.8 |
| 2025-10-28 | HD250-0126 | Mesquite Bend Pecans | 1985.2 | 1994.8 | 23 |   | 9.6 |
| 2025-10-29 | HD250-0126 | Mesquite Bend Pecans | 1994.8 | 2004.4 | 27 |   | 9.6 |
| 2025-10-30 | HD250-0126 | Mesquite Bend Pecans | 2004.4 | 2013.5 | 24 |   | 9.1 |
| 2025-10-31 | HD250-0126 | Mesquite Bend Pecans | 2013.5 | 2023.1 | 27 |   | 9.6 |
| 2025-11-01 | HD250-0126 | Mesquite Bend Pecans | 2023.1 | 2031 | 17 |   | 7.9 |
| 2025-11-03 | HD250-0117 | Dona Ana Pecan Farms | 1412.3 | 1420.5 | 22 |   | 8.2 |
| 2025-11-03 | HD250-0126 | Mesquite Bend Pecans | 2031 | 2041.1 | 24 |   | 10.1 |
| 2025-11-04 | HD250-0117 | Dona Ana Pecan Farms | 1420.5 | 1428.4 | 16 |   | 7.9 |
| 2025-11-04 | HD250-0126 | Mesquite Bend Pecans | 2041.1 | 2049.5 | 21 |   | 8.4 |
| 2025-11-05 | HD250-0117 | Dona Ana Pecan Farms | 1428.4 | 1434.8 | 15 |   | 6.4 |
| 2025-11-05 | HD250-0126 | Mesquite Bend Pecans | 2049.5 | 2058.4 | 25 |   | 8.9 |
| 2025-11-05 | HD250-0140 | Sulphur Draw Pecan Co. | 212.7 | 221 | 21 |   | 8.3 |
| 2025-11-06 | HD250-0117 | Dona Ana Pecan Farms | 1434.8 | 1442.7 | 19 |   | 7.9 |
| 2025-11-06 | HD250-0126 | Mesquite Bend Pecans | 2058.4 | 2068.1 | 29 |   | 9.7 |
| 2025-11-06 | HD250-0140 | Sulphur Draw Pecan Co. | 221 | 229.9 | 22 |   | 8.9 |
| 2025-11-07 | HD250-0117 | Dona Ana Pecan Farms | 1442.7 | 1449.9 | 16 |   | 7.2 |
| 2025-11-07 | HD250-0126 | Mesquite Bend Pecans | 2068.1 | 2077.1 | 23 |   | 9 |
| 2025-11-07 | HD250-0140 | Sulphur Draw Pecan Co. | 229.9 | 238.9 | 24 |   | 9 |
| 2025-11-08 | HD250-0117 | Dona Ana Pecan Farms | 1449.9 | 1457.5 | 17 |   | 7.6 |
| 2025-11-08 | HD250-0126 | Mesquite Bend Pecans | 2077.1 | 2086.4 | 23 |   | 9.3 |
| 2025-11-08 | HD250-0140 | Sulphur Draw Pecan Co. | 238.9 | 246.3 | 16 |   | 7.4 |
| 2025-11-10 | HD250-0117 | Dona Ana Pecan Farms | 1457.5 | 1466.3 | 19 |   | 8.8 |
| 2025-11-10 | HD250-0121 | Stahl Road Orchards | 1088.6 | 1096.5 | 16 |   | 7.9 |
| 2025-11-10 | HD250-0126 | Mesquite Bend Pecans | 2086.4 | 2096.5 | 26 |   | 10.1 |
| 2025-11-10 | HD250-0140 | Sulphur Draw Pecan Co. | 246.3 | 255 | 22 |   | 8.7 |
| 2025-11-11 | HD250-0117 | Dona Ana Pecan Farms | 1466.3 | 1474.6 | 18 |   | 8.3 |
| 2025-11-11 | HD250-0121 | Stahl Road Orchards | 1096.5 | 1103 | 14 |   | 6.5 |
| 2025-11-11 | HD250-0126 | Mesquite Bend Pecans | 2096.5 | 2105.6 | 28 |   | 9.1 |
| 2025-11-11 | HD250-0140 | Sulphur Draw Pecan Co. | 255 | 264 | 21 |   | 9 |
| 2025-11-12 | HD250-0117 | Dona Ana Pecan Farms | 1474.6 | 1482.9 | 23 |   | 8.3 |
| 2025-11-12 | HD250-0121 | Stahl Road Orchards | 1103 | 1110.1 | 18 |   | 7.1 |
| 2025-11-12 | HD250-0126 | Mesquite Bend Pecans | 2105.6 | 2115 | 28 |   | 9.4 |
| 2025-11-12 | HD250-0140 | Sulphur Draw Pecan Co. | 264 | 272.4 | 18 |   | 8.4 |
| 2025-11-13 | HD250-0117 | Dona Ana Pecan Farms | 1482.9 | 1490.5 | 16 |   | 7.6 |
| 2025-11-13 | HD250-0121 | Stahl Road Orchards | 1110.1 | 1118.2 | 18 |   | 8.1 |
| 2025-11-13 | HD250-0126 | Mesquite Bend Pecans | 2115 | 2123.7 | 25 |   | 8.7 |
| 2025-11-13 | HD250-0140 | Sulphur Draw Pecan Co. | 272.4 | 280.6 | 19 |   | 8.2 |
| 2025-11-14 | HD250-0140 | Sulphur Draw Pecan Co. | 280.6 | 288.1 | 21 |   | 7.5 |
| 2025-11-17 | HD250-0117 | Dona Ana Pecan Farms | 1490.5 | 1498.1 | 15 |   | 7.6 |
| 2025-11-17 | HD250-0121 | Stahl Road Orchards | 1118.2 | 1126 | 18 |   | 7.8 |
| 2025-11-17 | HD250-0126 | Mesquite Bend Pecans | 2123.7 | 2132.3 | 21 |   | 8.6 |
| 2025-11-17 | HD250-0133 | Arrey Valley Farms | 640.2 | 648 | 15 |   | 7.8 |
| 2025-11-17 | HD250-0140 | Sulphur Draw Pecan Co. | 288.1 | 297.7 | 25 |   | 9.6 |
| 2025-11-18 | HD250-0117 | Dona Ana Pecan Farms | 1498.1 | 1505.7 | 17 |   | 7.6 |
| 2025-11-18 | HD250-0121 | Stahl Road Orchards | 1126 | 1133.2 | 17 |   | 7.2 |
| 2025-11-18 | HD250-0126 | Mesquite Bend Pecans | 2132.3 | 2141.6 | 26 |   | 9.3 |
| 2025-11-18 | HD250-0133 | Arrey Valley Farms | 648 | 655.2 | 15 |   | 7.2 |
| 2025-11-18 | HD250-0140 | Sulphur Draw Pecan Co. | 297.7 | 306 | 24 |   | 8.3 |
| 2025-11-19 | HD250-0117 | Dona Ana Pecan Farms | 1505.7 | 1514.9 | 21 |   | 9.2 |
| 2025-11-19 | HD250-0121 | Stahl Road Orchards | 1133.2 | 1140.6 | 18 |   | 7.4 |
| 2025-11-19 | HD250-0126 | Mesquite Bend Pecans | 2141.6 | 2150.6 | 26 |   | 9 |
| 2025-11-19 | HD250-0133 | Arrey Valley Farms | 655.2 | 661.9 | 13 |   | 6.7 |
| 2025-11-19 | HD250-0140 | Sulphur Draw Pecan Co. | 306 | 314.4 | 20 |   | 8.4 |
| 2025-11-20 | HD250-0117 | Dona Ana Pecan Farms | 1514.9 | 1523.5 | 18 |   | 8.6 |
| 2025-11-20 | HD250-0121 | Stahl Road Orchards | 1140.6 | 1148.8 | 17 |   | 8.2 |
| 2025-11-20 | HD250-0126 | Mesquite Bend Pecans | 2150.6 | 2160.2 | 23 |   | 9.6 |

… (305 more rows in the original file)

## HD-350\_cylinder\_review\_letter.docx

[Open the file](output/HD-350_cylinder_review_letter.docx) · Word document, 43 KB

**PICACHO CYLINDER & HYDRAULICS, INC.**

West Mesa Industrial Park, Las Cruces, New Mexico

October 16, 2026

Keisha Anderson, Product Engineering Manager  
Mimbres Orchard Equipment Co., Deming, NM  
Cc: Amy Bryant

**HD-350 high dump cart: cylinder review of schedule 350-HYD-03 Rev C**

Keisha,

We can build all seven as standard Series PW, with no specials. Three are fine as drawn and four need a change. One change affects Monday: **please hold the carrier plate until you move the HD-02 base pin.** HD-02 cannot be built at 42.00 in. The frame, lift arms, bores, relief setting and pump all stay as they are.

On service, five seasons does not hold for the lift cylinders. HD-01 is due after four. The rest can stay at five. Plan 19 dealer shop hours per cart per season.

**Table 1. Changes to mark up**

| **Item**        | **Qty** | **Build as drawn?** | **Change**                                                                                                   | **Stowed (in)** | **PW model code**               |
|-----------------|---------|---------------------|--------------------------------------------------------------------------------------------------------------|-----------------|---------------------------------|
| **HD-01 lift**  | 2       | Yes, with a change  | Cap port SAE-10 to **SAE-12**. Rod port stays SAE-10.                                                        | 63.50           | PW-400-250-4450-TT-12/10-E-NC-L |
| **HD-02 tilt**  | 2       | Yes, with a change  | Move base pin F 1.75 in, to **X 38.44, Y 16.49**. Stowed length 42.00 to **43.75**, extended 72.00 to 73.75. | 43.75           | PW-300-175-3000-TT-10-E-NC-L    |
| **HD-03 leg**   | 2       | Yes, with a change  | Rod 1.50 to **2.00 in**.                                                                                     | 36.00           | PW-300-200-2400-TT-8-E-NC-L     |
| **HD-04 swing** | 1       | Yes                 | None                                                                                                         | 32.00           | PW-350-200-2000-TT-10-E-NC-0    |
| **HD-05 chute** | 1       | Yes, with a change  | Section flow 12 to **6 gpm**. Cylinder stays as drawn.                                                       | 33.50           | PW-200-125-2400-TT-8-E-NC-0     |
| **HD-06 lid**   | 2       | Yes                 | None                                                                                                         | 50.00           | PW-200-113-3600-CC-8-E-NC-0     |
| **HD-07 jack**  | 1       | Yes                 | None                                                                                                         | 25.00           | PW-250-150-1400-TT-8-E-NC-L     |

The model code does not carry stowed length, so put both on the order. Stop tubes are included in the lengths above: 5 in on HD-01, 2 in on HD-02, 3 in on HD-06.

#### 1. Seals and rod finish, all seven cylinders

**Seal package E.** Your fluid is an HEES ester. Our standard package S breaks down in it. Package V is not for cold starts below 5 °F, and yours is 0 °F. E is good for HEES from -20 to 225 °F.

**Rod finish NC,** duplex nickel and chrome. It is rated 480 hours salt spray against your 240. Hard chrome is rated 96 and black nitride 200, so neither passes. NC stops at a 2.50 in rod, which is what HD-01 uses. Neither choice changes any length.

#### 2. The four changes

##### HD-02 hopper tilt: move the base pin

The shortest we can build is 43.75 in: 30.00 stroke, 10.25 ends, 2.00 stop tube and 1.50 load-holding valve. It stopped fitting when the stroke went from 28 to 30 in at Rev B. Leaving off the valve would not fix it (42.25 in).

Moving pin F 1.75 in is the smallest move that works. Effects on the machine:

- Tip angle goes from 69.6 to 70.8 degrees, so you keep your 69.

- Pull at full tip goes from 3,760 to 4,490 lb. The cylinder has 10,490 available. Maximum push stays at 10,230 lb.

- The pin drops 1.75 in and moves 0.16 in toward the mast. Check the bottom of the carrier plate and the cylinder base against the frame deck when stowed, and the hopper against the trailer at the extra 1.1 degrees.

- At 43.75 in there is no spare length. If you want some, any move up to your 3.00 in limit also passes. At 3.00 in the tip is 71.6 degrees and the pull 5,080 lb.

I worked these from your pin coordinates. The same method matches all ten of Tunde’s 10/06 loads within 10 lb. He should still confirm the new pin position with his own run before the plate is cut.

##### HD-01 hopper lift: larger cap port

When the arms come down, each cap port passes 23.0 gpm. SAE-10 is limited to 19 and SAE-12 to 27. Turning the flow down does not work: at the 23.1 gpm an SAE-10 could take, the lift needs 12.5 seconds against your 12. Change the cap-end hose and fittings to size 12 (1 1/16-12). Pins, lengths and arms do not change, and the cylinder fits with 0.50 in to spare.

##### HD-03 stabilizer leg: larger rod

With the leg bottomed and the operator on the lever, the rod sees full relief pressure, 19,440 lb, at 60 in. We require a column safety factor of 3.0. The 1.50 rod gives 1.02, so it is on the point of buckling. A 1.75 rod gives 1.88 and a 2.00 rod gives 3.21. Length, pins and ports do not change. Pull drops to 8,840 lb, and you need 600.

##### HD-05 inlet chute: lower section flow

At 12 gpm the cap port passes 19.7 gpm on retract against a limit of 12, and the rod runs at 24 in/s against a limit of 20. SAE-8 is the only port we offer on a 2.00 bore, so the flow has to come down. At 6 gpm the chute extends in 3.3 seconds against your 4. Anything from 4.9 to 7.3 gpm passes.

#### 3. Results with the changes made

**Table 2. Checks after the changes**

| **Item**  | **Push, load / available (lb)** | **Pull, load / available (lb)** | **Column factor, 3.0 min** | **Shortest / stowed (in)** | **Cap port flow / limit (gpm)** | **Extend time / max (s)** | **Section flow allowed (gpm)** |
|-----------|---------------------------------|---------------------------------|----------------------------|----------------------------|---------------------------------|---------------------------|--------------------------------|
| **HD-01** | 23,360 / 28,270                 | none                            | 3.18                       | 63.00 / 63.50              | 23.0 / 27                       | 10.4 / 12                 | 24.3 to 28                     |
| **HD-02** | 10,230 / 15,900                 | 4,490 / 10,490                  | 4.91                       | 43.75 / 43.75              | 18.2 / 19                       | 4.6 / 6                   | 18.4 to 25.0                   |
| **HD-03** | 9,500 / 15,900                  | 600 / 8,840                     | 3.21 stalled               | 35.75 / 36.00              | 10.8 / 12                       | 7.3 / 8                   | 11.1 to 13.3                   |
| **HD-04** | 15,000 / 21,650                 | 13,000 / 14,580                 | 3.14 stalled               | 31.00 / 32.00              | 17.8 / 19                       | 4.2 / 5                   | 10.0 to 12.7                   |
| **HD-05** | 1,100 / 7,070                   | 900 / 4,310                     | 9.43                       | 32.50 / 33.50              | 9.8 / 12                        | 3.3 / 4                   | 4.9 to 7.3                     |
| **HD-06** | 850 / 7,070                     | 600 / 4,830                     | 3.58                       | 49.00 / 50.00              | 8.8 / 12                        | 4.9 / 6                   | 9.8 to 16.4                    |
| **HD-07** | 4,500 / 11,040                  | 300 / 7,070                     | 3.46 stalled               | 24.75 / 25.00              | 9.4 / 12                        | 3.0 / 5                   | 3.6 to 7.6                     |

Available force is 90 percent of theoretical at 2,500 psi. The lowest HD-01 factor falls near 80 percent of stroke, between two of the schedule points. It leaves room for about 6 percent more load on the arms, so send me any weight increase. HD-04 has to keep its 2.00 rod: a 1.75 rod buckles too easily and a 2.50 rod cannot make the 13,000 lb pull. To protect that rod, do not raise the relief above 2,880 psi without coming back to me.

We will set the load-holding valves from these loads: HD-01 23,360 lb, HD-02 10,230, HD-03 9,500 and HD-07 4,500.

#### 4. Please settle these before release

1.  **Valve sections.** The design basis has a six-section valve, but the schedule now has seven functions. Which two share?

2.  **HD-03 flow split.** I assumed the two legs share one section at 6 gpm each. Nothing ties the legs together, so if one moves first it takes all 12 gpm and its cap port passes 21.6 against a limit of 12. A flow divider would fix that. If each leg has its own section, set it at 6 gpm.

3.  **HD-02 near full tip.** The load reverses at about 91 percent of stroke and pulls the rod out. Our load-holding valve is on the cap side and does not hold that direction. If the rod-end hose failed there, the hopper would drop through its last 10 degrees onto the cylinder stop. We do not offer a rod-side valve, so please look at one in your circuit. It must not let rod-end pressure pass 3,000 psi.

4.  **Return flow.** Lowering the arms sends 46 gpm back through the valve and return filter, and lowering the hopper 36. Check both are rated for it. I assumed the flow limiters control supply to the cylinder and not the return.

5.  **Brackets and stops.** At relief the cylinders push harder than the schedule loads: 19,440 lb on each HD-03, 26,460 on HD-04 (17,820 pulling) and 13,500 on HD-07. Your brackets and drawbar stops need to take that.

6.  **HD-05 and HD-06 must never be blocked.** I used your “No” for outside stops. The HD-06 rod buckles at about 3,040 lb and the cylinder can push 8,640 at relief. If the lid can jam on a branch or an overfilled hopper, tell me before you release it.

#### 5. Service, for Delia

The design case is cart HD250-0126: 2,013 dumps, 789 hours and 89 working days. Orchard dust is severe service (factor 0.5) and 185 °F fluid takes another 0.8. That cuts seal life from 175,000 to 70,000 ft of rod travel. Our manual also caps it at 5 years in service.

**Table 3. First reseal**

| **Item**  | **Rod travel per season (ft)** | **Seasons to 70,000 ft** | **First reseal, off season after** | **Set by** | **Seal kit, package E** | **Shop hours per cart** |
|-----------|--------------------------------|--------------------------|------------------------------------|------------|-------------------------|-------------------------|
| **HD-01** | 14,930                         | 4.7                      | **Season 4**                       | Rod travel | PWK-400                 | 6.0                     |
| **HD-02** | 10,065                         | 7.0                      | Season 5                           | 5 years    | PWK-300                 | 4.0                     |
| **HD-03** | 8,052                          | 8.7                      | Season 5                           | 5 years    | PWK-300                 | 4.0                     |
| **HD-04** | 6,710                          | 10.4                     | Season 5                           | 5 years    | PWK-350                 | 2.5                     |
| **HD-05** | 8,052                          | 8.7                      | Season 5                           | 5 years    | PWK-200                 | 1.5                     |
| **HD-06** | 12,078                         | 5.8                      | Season 5                           | 5 years    | PWK-200                 | 3.0                     |
| **HD-07** | 208                            | over 100                 | Season 5                           | 5 years    | PWK-250                 | 1.75                    |

For the first two carts, starting with the 2027 harvest, that means HD-01 in the 2031 off season and the rest in the 2032 off season, before the fifth anniversary of delivery.

Dumps are a better trigger than seasons for the manual. I suggest: **“Reseal HD-01 before 9,400 dumps or 5 years, whichever comes first. Reseal all other cylinders before 5 years.”** HD-01 makes five seasons on any cart under about 1,880 dumps a season, and the other four carts in your log do. HD-06 would be next to fall short, above 2,330 dumps a season.

**Table 4. Dealer shop hours per cart per season**

| **Work**                                          | **Basis**                                                    | **Hours** |
|---------------------------------------------------|--------------------------------------------------------------|-----------|
| Tightness check: pin retainers, hose ends, glands | Every 125 h, 6.3 a season, 11 cylinders at 6 min             | 6.9       |
| Drift test                                        | Every season, 7 cylinders with load-holding valves at 15 min | 1.8       |
| Rod wipers                                        | Every season, 11 cylinders at 30 min                         | 5.5       |
| Reseals                                           | 22.75 h in all, averaged over each interval                  | 4.9       |
| **Plan per season**                               |                                                              | **19.0**  |

The load is uneven: about 14 hours in a normal season, 20 in season 4 and 31 in season 5. These are our manual times with both pins in reach. Travel, blocking up the hopper and reaching the pins are extra.

Stock package E kits only. An S kit will fit the same gland but fails in this fluid. If fluid runs above 200 °F, the first reseal drops to three seasons on HD-01 and four on HD-06.

This letter is the engineering review. Send me the marked-up schedule and Tunde’s confirmed pin position and I will start the approval drawings. The calculations are in HD-350_cylinder_calculations.xlsx.

Regards,

Patrick Reynolds  
Picacho Cylinder & Hydraulics, Inc.
