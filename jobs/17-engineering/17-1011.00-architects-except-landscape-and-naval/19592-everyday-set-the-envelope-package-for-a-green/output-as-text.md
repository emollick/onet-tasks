# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LPEC-HQ\_Envelope\_Calculations\_2026-10-20.xlsx

[Open the file](output/LPEC-HQ_Envelope_Calculations_2026-10-20.xlsx) · Excel workbook, 904 KB

**Sheet: Summary**

| 26-118 LPEC Headquarters: envelope package, results against OPR Section 4 Rev 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Change a code in the yellow cells and every sheet recalculates. Blue = input from a source document; black = formula. |   |   |   |   |   |
| Selected package |   |   |   |   |   |
| Component | Selected code | Item | SD code | SD item | Adder over SD (\$) |
| Exterior insulation, EW-1 and EW-2 | CI-6 | Polyiso board, foil-faced, 4.0 in. | CI-1 | Mineral wool board, 3.0 in. | 28228.2 |
| Stud cavity, EW-1 | CV-1 | R-21 mineral wool batt, 5-1/2 in. | CV-1 | R-21 mineral wool batt, 5-1/2 in. | 0 |
| Roof insulation | RF-5 | Graphite polystyrene (GPS), 7.0 in. | RF-1 | Polyiso, roof grade, 5.5 in. | 8736 |
| Slab edge insulation | SL-2 | EPS Type IX, R-20, vertical, 24 in. deep | SL-1 | XPS, R-20, vertical, 24 in. deep | 714 |
| Punched windows A, B, C | PW-F | Series 700 fiberglass, triple | PW-D | Series 400 aluminum, double | 35596 |
| Curtain wall and storefront | CW-T | CGS 250T, triple | CW-D | CGS 250, double | 11520 |
| Sunshade, window A | LS-36 | Larkline shelf, bracket 4 in. above glass, 23 units | none | Not in the SD estimate | 27048 |
| Sunshade, window B | LS-24 | Larkline shelf, bracket 4 in. above glass, 6 units | none | Not in the SD estimate | 5292 |
| Total |   |   |   |   | 117134 |
| Results against the OPR |   |   |   |   |   |
| Item | OPR | OPR requirement | Result | In detail | Check |
| UA below baseline | 4.2 | At least 25% below baseline, 1,574 Btu/h·°F or less | 0.2602 | UA 1,552 against baseline 2,098 | PASS |
| Cost over SD estimate | 4.5 | Up to \$125,000, sunshades included | 117134 | \$7,866 left in the allowance | PASS |
| Embodied carbon (kg CO2e, A1-A3) | 4.4 | Minimize, report against SD | 56225 | SD package 65,561, change -14.2% | PASS: lowest of 32 |
| Electricity saved (kWh/yr) | 4.2 | Report at COP 2.4 | 12162.3 | 99.6 million Btu/yr less conduction than baseline | Reported |
| Condensation, EW-1 sheathing (°F) | 4.2 | At least 44°F (ES-07 §4) | 48.206 | 4.2°F above the limit | PASS |
| Glazing SHGC and VT | 4.3 | By location, OPR table 4.3 | See Glazing | All types on all elevations | PASS |
| Sunshades, summer | 4.3 | Glass fully shaded at noon, Jun 21 to Aug 1 | See Shade | Spare shadow on Aug 1: A 1.3 in., B 3.5 in. | PASS |
| Sunshades, December 21 | 4.3 | No more than 20% of glass height at noon | See Shade | A 14.9%, B 12.8% | PASS |
| Excluded materials | 4.4 | No XPS, no closed-cell spray foam | None used | EPS Type IX, R-20, vertical, 24 in. deep | PASS |
| Air leakage | 4.2 | 0.15 cfm/sf at 75 Pa or less | By test | Tested before interior finishes close in the air barrier | By test |
| Workbook checks |   |   |   |   |   |
| Net areas and openings add up to the export |   |   | PASS: equals gross |   |   |
| UA by elevation equals UA by component |   |   | PASS: equals UA sheet |   |   |
| Selected row in Combinations gives the same UA, cost and carbon |   |   | PASS |   |   |

**Sheet: Comparison**

| Why this package won |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every row reads from Combinations or the option data, so it moves with the inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screening count |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combinations checked |   |   |   |   |   |   | 2880 |   |   |   |   |   |   |
| Allowed by OPR 4.4 (no XPS) |   |   |   |   |   |   | 2304 |   |   |   |   |   |   |
| Allowed, and at least 25% below baseline UA |   |   |   |   |   |   | 324 |   |   |   |   |   |   |
| and inside the allowance |   |   |   |   |   |   | 32 |   |   |   |   |   |   |
| and passing condensation (meets everything) |   |   |   |   |   |   | 32 |   |   |   |   |   |   |
| Lower carbon than the selected package, XPS excluded |   |   |   |   |   |   | 138 |   |   |   |   |   |   |
| of those, miss the 25% UA target |   |   |   |   |   |   | 135 |   |   |   |   |   |   |
| of those, meet UA but exceed the allowance |   |   |   |   |   |   | 3 |   |   |   |   |   |   |
| 1. Change one item at a time from the selected package |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Swap | CI | CV | RF | SL | PW | CW | UA | Below baseline | Cost over SD (\$) | Carbon (kg CO2e) | T sheathing (°F) | Reading | Swapped item |
| CI | CI-1 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1745.03 | 0.1684 | 88906 | 58287.8 | 42.0292 | Fails: UA | Mineral wool board, 3.0 in. |
| CI | CI-2 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1654.21 | 0.2117 | 101934 | 62739.2 | 44.6737 | Fails: UA | Mineral wool board, 4.0 in. |
| CI | CI-3 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1589.47 | 0.2426 | 115506 | 67190.6 | 46.8614 | Fails: UA | Mineral wool board, 5.0 in. |
| CI | CI-4 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1539.31 | 0.2665 | 130705 | 71641.9 | 48.7011 | Fails: cost | Mineral wool board, 6.0 in. |
| CI | CI-5 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1633.4 | 0.2216 | 99220.1 | 53402.2 | 45.3399 | Fails: UA | Polyiso board, foil-faced, 3.0 in. |
| CI | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | Polyiso board, foil-faced, 4.0 in. |
| CI | CI-7 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1693.02 | 0.1932 | 108991 | 51447.9 | 43.4798 | Fails: UA | Wood fiber board, 4.0 in. |
| CI | CI-8 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1573.74 | 0.25 | 136134 | 54705 | 47.4187 | Fails: cost | Wood fiber board, 6.0 in. |
| CV | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | R-21 mineral wool batt, 5-1/2 in. |
| CV | CI-6 | CV-2 | RF-5 | SL-2 | PW-F | CW-T | 1638.79 | 0.219 | 104931 | 54723.1 | 66.3122 | Fails: UA | Empty cavity |
| RF | CI-6 | CV-1 | RF-1 | SL-2 | PW-F | CW-T | 1576.14 | 0.2489 | 108398 | 59220.2 | 48.206 | Fails: UA | Polyiso, roof grade, 5.5 in. |
| RF | CI-6 | CV-1 | RF-2 | SL-2 | PW-F | CW-T | 1519.98 | 0.2757 | 120254 | 62465 | 48.206 | Passes, more carbon | Polyiso, roof grade, 6.5 in. |
| RF | CI-6 | CV-1 | RF-3 | SL-2 | PW-F | CW-T | 1477.55 | 0.2959 | 131486 | 65709.8 | 48.206 | Fails: cost | Polyiso, roof grade, 7.5 in. |
| RF | CI-6 | CV-1 | RF-4 | SL-2 | PW-F | CW-T | 1445.1 | 0.3113 | 144590 | 68954.6 | 48.206 | Fails: cost | Polyiso, roof grade, 8.5 in. |
| RF | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | Graphite polystyrene (GPS), 7.0 in. |
| RF | CI-6 | CV-1 | RF-6 | SL-2 | PW-F | CW-T | 1475.06 | 0.2971 | 137726 | 60468.2 | 48.206 | Fails: cost | Graphite polystyrene (GPS), 9.0 in. |
| SL | CI-6 | CV-1 | RF-5 | SL-1 | PW-F | CW-T | 1552.43 | 0.2602 | 116420 | 59699.8 | 48.206 | Fails: XPS not allowed | XPS, R-20, vertical, 24 in. deep |
| SL | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | EPS Type IX, R-20, vertical, 24 in. deep |
| SL | CI-6 | CV-1 | RF-5 | SL-3 | PW-F | CW-T | 1523.87 | 0.2738 | 121894 | 56796.2 | 48.206 | Passes, more carbon | EPS Type IX, R-15, vertical, 48 in. deep |
| SL | CI-6 | CV-1 | RF-5 | SL-4 | PW-F | CW-T | 1516.26 | 0.2774 | 124036 | 57319.8 | 48.206 | Passes, more carbon | EPS Type IX, R-20, vertical, 48 in. deep |
| SL | CI-6 | CV-1 | RF-5 | SL-5 | PW-F | CW-T | 1452.47 | 0.3078 | 155452 | 67506.2 | 48.206 | Fails: cost | EPS Type IX, R-15, full underslab and edge |
| PW | CI-6 | CV-1 | RF-5 | SL-2 | PW-D | CW-T | 1783.35 | 0.1502 | 81538.2 | 58813.8 | 48.206 | Fails: UA | Series 400 aluminum, double |
| PW | CI-6 | CV-1 | RF-5 | SL-2 | PW-T | CW-T | 1667.89 | 0.2052 | 105808 | 64153.2 | 48.206 | Fails: UA | Series 430 aluminum, triple |
| PW | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | Series 700 fiberglass, triple |
| CW | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-D | 1615.79 | 0.23 | 105614 | 54439.4 | 48.206 | Fails: UA | CGS 250, double |
| CW | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected | CGS 250T, triple |
| 2. Packages with less carbon that come closest |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | CI | CV | RF | SL | PW | CW | UA | Below baseline | Cost over SD (\$) | Carbon (kg CO2e) | T sheathing (°F) | Reading |   |
|   | CI-8 | CV-1 | RF-5 | SL-3 | PW-F | CW-T | 1545.18 | 0.2637 | 140894 | 55276.2 | 47.4187 | Fails: cost |   |
|   | CI-8 | CV-1 | RF-5 | SL-4 | PW-F | CW-T | 1537.56 | 0.2673 | 143036 | 55799.8 | 47.4187 | Fails: cost |   |
|   | CI-6 | CV-1 | RF-5 | SL-4 | PW-F | CW-D | 1579.62 | 0.2472 | 112516 | 55534.2 | 48.206 | Fails: UA |   |
|   | CI-6 | CV-1 | RF-5 | SL-3 | PW-F | CW-D | 1587.23 | 0.2436 | 110374 | 55010.6 | 48.206 | Fails: UA |   |
| 3. Every package that meets all requirements, lowest carbon first |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | CI | CV | RF | SL | PW | CW | UA | Below baseline | Cost over SD (\$) | Carbon (kg CO2e) | T sheathing (°F) | Reading |   |
| 1 | CI-6 | CV-1 | RF-5 | SL-2 | PW-F | CW-T | 1552.43 | 0.2602 | 117134 | 56225 | 48.206 | Selected |   |
| 2 | CI-6 | CV-1 | RF-5 | SL-3 | PW-F | CW-T | 1523.87 | 0.2738 | 121894 | 56796.2 | 48.206 | +571 kg, +\$4,760 |   |
| 3 | CI-6 | CV-1 | RF-5 | SL-4 | PW-F | CW-T | 1516.26 | 0.2774 | 124036 | 57319.8 | 48.206 | +1,095 kg, +\$6,902 |   |
| 4 | CI-5 | CV-1 | RF-6 | SL-2 | PW-F | CW-T | 1556.03 | 0.2585 | 119812 | 57645.4 | 45.3399 | +1,420 kg, +\$2,678 |   |
| 5 | CI-5 | CV-1 | RF-6 | SL-3 | PW-F | CW-T | 1527.47 | 0.2721 | 124572 | 58216.6 | 45.3399 | +1,992 kg, +\$7,438 |   |
| 6 | CI-6 | CV-1 | RF-1 | SL-3 | PW-F | CW-T | 1547.58 | 0.2625 | 113158 | 59791.4 | 48.206 | +3,566 kg, -\$3,976 |   |
| 7 | CI-5 | CV-1 | RF-2 | SL-3 | PW-F | CW-T | 1572.4 | 0.2507 | 107100 | 60213.4 | 45.3399 | +3,988 kg, -\$10,034 |   |
| 8 | CI-6 | CV-1 | RF-1 | SL-4 | PW-F | CW-T | 1539.97 | 0.2661 | 115300 | 60315 | 48.206 | +4,090 kg, -\$1,834 |   |
| 9 | CI-5 | CV-1 | RF-2 | SL-4 | PW-F | CW-T | 1564.78 | 0.2543 | 109242 | 60737 | 45.3399 | +4,512 kg, -\$7,892 |   |
| 10 | CI-6 | CV-1 | RF-2 | SL-3 | PW-F | CW-D | 1554.78 | 0.2591 | 113494 | 61250.6 | 48.206 | +5,026 kg, -\$3,640 |   |
| 11 | CI-6 | CV-1 | RF-2 | SL-4 | PW-F | CW-D | 1547.17 | 0.2627 | 115636 | 61774.2 | 48.206 | +5,549 kg, -\$1,498 |   |
| 12 | CI-6 | CV-2 | RF-2 | SL-4 | PW-F | CW-T | 1570.17 | 0.2518 | 114953 | 62057.9 | 66.3122 | +5,833 kg, -\$2,181 |   |
| 13 | CI-6 | CV-1 | RF-2 | SL-2 | PW-F | CW-T | 1519.98 | 0.2757 | 120254 | 62465 | 48.206 | +6,240 kg, +\$3,120 |   |

… (28 more rows in the original file)

**Sheet: Inputs**

| Inputs: OPR criteria, ES-07 values, site data |   |   |   |
|---|---|---|---|
| Every constant used elsewhere in the workbook is entered once, here or on Takeoff and Options. |   |   |   |
| OPR criteria |   |   |   |
| Item | Value | Unit | Source |
| UA reduction below baseline, minimum | 0.25 | of baseline UA | OPR 4.2 \[R2\] |
| Envelope upgrade allowance | 125000 | \$ over SD estimate | OPR 4.5 |
| Heat pump seasonal COP | 2.4 |   | OPR 4.2 |
| South punched windows: SHGC, minimum | 0.35 |   | OPR 4.3 |
| South punched windows: VT, minimum | 0.5 |   | OPR 4.3 |
| North punched windows: VT, minimum | 0.5 |   | OPR 4.3 |
| East and west glazing: SHGC, maximum | 0.27 |   | OPR 4.3 |
| South lobby curtain wall: SHGC, maximum | 0.27 |   | OPR 4.3 |
| Glass height shaded at solar noon Dec 21, maximum | 0.2 | of glass height | OPR 4.3 |
| Baseline factors, OPR Table 4-1 |   |   |   |
| Item | Value | Unit | Source |
| Roof, insulation above deck | 0.032 | Btu/h·sf·°F | OPR Table 4-1 |
| Exterior wall, steel-framed (EW-1) | 0.049 | Btu/h·sf·°F | OPR Table 4-1 |
| Exterior wall, mass (EW-2) | 0.08 | Btu/h·sf·°F | OPR Table 4-1 |
| Slab on grade, unheated (F) | 0.51 | Btu/h·ft·°F | OPR Table 4-1 |
| Fixed glazing, incl. curtain wall and storefront | 0.34 | Btu/h·sf·°F | OPR Table 4-1 |
| Operable windows | 0.42 | Btu/h·sf·°F | OPR Table 4-1 |
| Glazed entrance doors | 0.63 | Btu/h·sf·°F | OPR Table 4-1 |
| Opaque swinging doors | 0.37 | Btu/h·sf·°F | OPR Table 4-1 |
| Overhead sectional door | 0.31 | Btu/h·sf·°F | OPR Table 4-1 |
| ES-07 layer R-values and factors |   |   |   |
| Item | Value | Unit | Source |
| Continuous insulation on clip and rail, share of nominal R kept | 0.85 |   | ES-07 §1 (fiberglass clips) |
| Interior air film, wall | 0.68 | h·sf·°F/Btu | ES-07 Table 3 |
| Interior air film, ceiling, heat flow up | 0.61 | h·sf·°F/Btu | ES-07 Table 3 |
| Exterior air film, fully exposed (roof) | 0.17 | h·sf·°F/Btu | ES-07 Table 3 |
| Exterior side of vented rainscreen (cavity, cladding, film) | 0.68 | h·sf·°F/Btu | ES-07 Table 3 |
| Gypsum board or glass-mat sheathing, 5/8 in. | 0.56 | h·sf·°F/Btu | ES-07 Table 3 |
| Gypsum roof board, 1/2 in., each | 0.45 | h·sf·°F/Btu | ES-07 Table 3 |
| 8 in. CMU, partially grouted | 1.3 | h·sf·°F/Btu | ES-07 Table 3 |
| Site data and checks |   |   |   |
| Item | Value | Unit | Source |
| Latitude, Missoula | 46.87 | ° N | ES-07 §5 |
| Heating degree days, base 65°F | 7600 | °F·day | ES-07 §5 |
| Indoor temperature, winter (Ti) | 70 | °F | ES-07 §5 |
| Mean outdoor temperature, Dec to Feb (To) | 27 | °F | ES-07 §5 |
| Sheathing temperature, minimum | 44 | °F | ES-07 §4 |
| Solar declination, June 21 | 23.4 | ° | ES-07 §5 |
| Solar declination, August 1 | 18 | ° | ES-07 §5 |
| Solar declination, December 21 | -23.4 | ° | ES-07 §5 |
| Solar declination, equinox (for load inputs only) | 0 | ° | By definition |
| Btu per kWh | 3412 | Btu/kWh | ES-07 §6 |

**Sheet: Takeoff**

| Takeoff: areas from model export of 10/12/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wall and opening rows are the export. Net areas at right are formulas. Counts match A-201 and A-202. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Openings by instance |   |   |   |   |   |   |   |   |   |   | Gross wall area |   |   |   |   |
| ID | Type | Description | Level | Elevation | Host wall | Width (ft) | Height (ft) | Sill (ft) | Area (sf) | Glazed door within (sf) | Elevation | Level | Wall type | Length (ft) | Height (ft) |
| S101 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | South | L1 | EW-1 | 160 | 14 |
| S102 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | North | L1 | EW-1 | 136 | 14 |
| S103 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | North | L1 | EW-2 | 24 | 14 |
| S104 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | East | L1 | EW-1 | 78 | 14 |
| S105 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | West | L1 | EW-1 | 48 | 14 |
| S106 | B | Punched window, fixed, high sill | L1 | South | EW-1 | 6 | 3 | 6 | 18 | 0 | West | L1 | EW-2 | 30 | 14 |
| S107 | D1 | Hollow metal door, insulated | L1 | South | EW-1 | 3 | 7 | 0 | 21 | 0 | South | L2 | EW-1 | 160 | 14 |
| S108 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | North | L2 | EW-1 | 136 | 14 |
| S109 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | North | L2 | EW-2 | 24 | 14 |
| S110 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | East | L2 | EW-1 | 78 | 14 |
| S111 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | West | L2 | EW-1 | 48 | 14 |
| S112 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | West | L2 | EW-2 | 30 | 14 |
| S113 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Total |   |   |   |   |
| S114 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Export total |   |   |   |   |
| S115 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| S116 | A | Punched window, fixed | L1 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Net areas by elevation (sf) |   |   |   |   |
| S201 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Component | South | North | East | West |
| S202 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | EW-1 net | 3085 | 3066 | 1972 | 1264 |
| S203 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | EW-2 net | 0 | 651 | 0 | 819 |
| S204 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Window A | 690 | 600 | 0 | 0 |
| S205 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Window B | 108 | 0 | 0 | 0 |
| S206 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Window C | 0 | 0 | 140 | 80 |
| S207 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | CW-1 less ED-1 | 528 | 0 | 0 | 0 |
| S208 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | SF-1 less ED-2 | 0 | 0 | 48 | 0 |
| S209 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | ED-1, ED-2 | 48 | 0 | 24 | 0 |
| S210 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | D1, D2 doors | 21 | 63 | 0 | 21 |
| S211 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | OH-1 | 0 | 100 | 0 | 0 |
| S212 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Sum | 4480 | 4480 | 2184 | 2184 |
| S213 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 | Check | PASS: equals gross |   |   |   |
| S214 | A | Punched window, fixed | L2 | South | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| S117 | CW-1 | Curtain wall, lobby | L1-L2 | South | EW-1 | 24 | 24 | 0 | 576 | 48 | Window counts |   |   |   |   |
| N101 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Type | South | North | East | West |
| N102 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | A | 23 | 20 | 0 | 0 |
| N103 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | B | 6 | 0 | 0 | 0 |
| N104 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | C | 0 | 0 | 7 | 4 |
| N105 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N106 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Roof and slab |   |   |   |   |
| N107 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Roof | 12480 | sf |   |   |
| N108 | A | Punched window, fixed | L1 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Slab area | 12480 | sf |   |   |
| N109 | D2 | Hollow metal pair, insulated | L1 | North | EW-1 | 6 | 7 | 0 | 42 | 0 | Slab perimeter | 476 | lf |   |   |
| N110 | OH-1 | Overhead sectional door, insulated | L1 | North | EW-1 | 10 | 10 | 0 | 100 | 0 |   |   |   |   |   |
| N111 | D1 | Hollow metal door, insulated | L1 | North | EW-2 | 3 | 7 | 0 | 21 | 0 | Quantities used for UA and pricing |   |   |   |   |
| N201 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Punched windows, fixed (A, B) |   |   |   |   |
| N202 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | Punched windows, awning (C) |   |   |   |   |
| N203 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | CW-1 and SF-1, less doors |   |   |   |   |
| N204 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 | EW-1 plus EW-2, net |   |   |   |   |
| N205 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N206 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N207 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N208 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N209 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N210 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N211 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| N212 | A | Punched window, fixed | L2 | North | EW-1 | 6 | 5 | 3 | 30 | 0 |   |   |   |   |   |
| E101 | C | Punched window, awning | L1 | East | EW-1 | 4 | 5 | 3 | 20 | 0 |   |   |   |   |   |
| E102 | C | Punched window, awning | L1 | East | EW-1 | 4 | 5 | 3 | 20 | 0 |   |   |   |   |   |

… (13 more rows and more columns in the original file)

**Sheet: Options**

| Options: PR-03 pricing and carbon with thermal properties |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Adder and carbon from PR-03 (10/14/2026). R per inch, stud cavity R and F-factors from ES-07. Glazing U from product data (10/13/2026). |   |   |   |   |   |   |   |   |
| 1. Exterior insulation on clip and rail, EW-1 and EW-2 (same on both, minutes 4.5) |   |   |   |   |   |   |   |   |
| Code | Item | Thickness (in.) | R per inch | Nominal R | Effective R | Adder (\$/sf) | Carbon (kg/sf) | EW-2 U |
| CI-1 | Mineral wool board | 3 | 4.2 | 12.6 | 10.71 | 0 | 1.23 | 0.0748 |
| CI-2 | Mineral wool board | 4 | 4.2 | 16.8 | 14.28 | 1.2 | 1.64 | 0.059 |
| CI-3 | Mineral wool board | 5 | 4.2 | 21 | 17.85 | 2.45 | 2.05 | 0.0488 |
| CI-4 | Mineral wool board | 6 | 4.2 | 25.2 | 21.42 | 3.85 | 2.46 | 0.0415 |
| CI-5 | Polyiso board, foil-faced | 3 | 6 | 18 | 15.3 | 0.95 | 0.78 | 0.0557 |
| CI-6 | Polyiso board, foil-faced | 4 | 6 | 24 | 20.4 | 2.6 | 1.04 | 0.0434 |
| CI-7 | Wood fiber board | 4 | 3.7 | 14.8 | 12.58 | 1.85 | 0.6 | 0.0656 |
| CI-8 | Wood fiber board | 6 | 3.7 | 22.2 | 18.87 | 4.35 | 0.9 | 0.0464 |
| 2. Stud cavity, EW-1 only, studs at 16 in. o.c. |   |   |   |   |   |   |   |   |
| Code | Item |   |   | Clear-section R (condensation) | Effective R (with studs) | Adder (\$/sf) | Carbon (kg/sf) |   |
| CV-1 | R-21 mineral wool batt, 5-1/2 in. |   |   | 21 | 7.4 | 0 | 0.16 |   |
| CV-2 | Empty cavity |   |   | 0.79 | 0.79 | -1.3 | 0 |   |
| 3. Roof insulation |   |   |   |   |   |   |   |   |
| Code | Item | Thickness (in.) | R per inch | Insulation R | Assembly R | Adder (\$/sf) | Carbon (kg/sf) | Roof U |
| RF-1 | Polyiso, roof grade | 5.5 | 5.6 | 30.8 | 32.48 | 0 | 1.43 | 0.0308 |
| RF-2 | Polyiso, roof grade | 6.5 | 5.6 | 36.4 | 38.08 | 0.95 | 1.69 | 0.0263 |
| RF-3 | Polyiso, roof grade | 7.5 | 5.6 | 42 | 43.68 | 1.85 | 1.95 | 0.0229 |
| RF-4 | Polyiso, roof grade | 8.5 | 5.6 | 47.6 | 49.28 | 2.9 | 2.21 | 0.0203 |
| RF-5 | Graphite polystyrene (GPS) | 7 | 4.7 | 32.9 | 34.58 | 0.7 | 1.19 | 0.0289 |
| RF-6 | Graphite polystyrene (GPS) | 9 | 4.7 | 42.3 | 43.98 | 2.35 | 1.53 | 0.0227 |
| 4. Slab insulation |   |   |   |   |   |   |   |   |
| Code | Item | Thickness (in.) |   |   | F-factor | Adder (\$/lf) | Carbon (kg/lf) | Allowed by OPR 4.4? |
| SL-1 | XPS, R-20, vertical, 24 in. deep | 4 |   |   | 0.51 | 0 | 9.6 | No |
| SL-2 | EPS Type IX, R-20, vertical, 24 in. deep | 4.75 |   |   | 0.51 | 1.5 | 2.3 | Yes |
| SL-3 | EPS Type IX, R-15, vertical, 48 in. deep | 3.5 |   |   | 0.45 | 11.5 | 3.5 | Yes |
| SL-4 | EPS Type IX, R-20, vertical, 48 in. deep | 4.75 |   |   | 0.434 | 16 | 4.6 | Yes |
| SL-5 | EPS Type IX, R-15, full underslab and edge | 3.5 |   |   | 0.3 | 82 | 26 | Yes |
| 5. Punched windows, types A, B, C (one line for the building, minutes 4.8) |   |   |   |   |   |   |   |   |
| Code | Item |   |   | U, awning | U, fixed | Adder (\$/sf) | Carbon (kg/sf) |   |
| PW-D | Series 400 aluminum, double |   |   | 0.39 | 0.33 | 0 | 12.5 |   |
| PW-T | Series 430 aluminum, triple |   |   | 0.31 | 0.26 | 15 | 15.8 |   |
| PW-F | Series 700 fiberglass, triple |   |   | 0.23 | 0.19 | 22 | 10.9 |   |
| 6. Curtain wall and storefront, CW-1 and SF-1 (one framing system) |   |   |   |   |   |   |   |   |
| Code | Item |   |   |   | U | Adder (\$/sf) | Carbon (kg/sf) |   |
| CW-D | CGS 250, double |   |   |   | 0.36 | 0 | 14 |   |
| CW-T | CGS 250T, triple |   |   |   | 0.25 | 20 | 17.1 |   |
| 7. Sunshades, south punched windows (not in SD estimate; carbon not tracked, PR-03) |   |   |   |   |   |   |   |   |
| Code | Item | Projection D (in.) |   |   |   | Adder (\$/lf) |   |   |
| LS-18 | Aluminum sunshade shelf | 18 |   |   |   | 110 |   |   |
| LS-24 | Aluminum sunshade shelf | 24 |   |   |   | 126 |   |   |
| LS-30 | Aluminum sunshade shelf | 30 |   |   |   | 147 |   |   |
| LS-36 | Aluminum sunshade shelf | 36 |   |   |   | 168 |   |   |
| LS-42 | Aluminum sunshade shelf | 42 |   |   |   | 196 |   |   |

**Sheet: U-factors**

| U-factors: assemblies listed outside to inside |   |   |   |   |
|---|---|---|---|---|
| Series R-values per ES-07 §1, U carried to four decimals. Assemblies follow the codes selected on Summary. |   |   |   |   |
| EW-1: steel-framed wall |   |   |   |   |
| Layer, outside to inside | Thickness (in.) | Nominal R | R used | Basis |
| Fiber-cement panel, vertical rails and 1 in. vented cavity, exterior film | 1 (cavity) |   | 0.68 | ES-07 Table 3, replaces all three |
| Polyiso board, foil-faced on fiberglass clip and rail | 4 | 24 | 20.4 | Nominal R x 85%, ES-07 §1 |
| Air and water barrier, fluid-applied, vapor-permeable |   |   | 0 | ES-07 Table 3 |
| Glass-mat sheathing | 0.625 |   | 0.56 | ES-07 Table 3 |
| 6 in. steel studs at 16 in. o.c. | 6 |   | 0 | In the cavity value |
| R-21 mineral wool batt, 5-1/2 in. | in stud | 21 | 7.4 | ES-07 Table 2, effective with studs |
| Gypsum board, latex paint, no poly | 0.625 |   | 0.56 | ES-07 Table 3 |
| Interior air film |   |   | 0.68 | ES-07 Table 3 |
| Total R |   |   | 30.28 |   |
| U = 1/R (Btu/h·sf·°F) |   |   | 0.033 | Applies to 9,387 sf net |
| EW-2: 8 in. CMU core wall |   |   |   |   |
| Layer, outside to inside | Thickness (in.) | Nominal R | R used | Basis |
| Fiber-cement panel, vertical rails and 1 in. vented cavity, exterior film | 1 (cavity) |   | 0.68 | ES-07 Table 3, replaces all three |
| Polyiso board, foil-faced on fiberglass clip and rail | 4 | 24 | 20.4 | Nominal R x 85%, ES-07 §1 |
| Air and water barrier, fluid-applied, vapor-permeable |   |   | 0 | ES-07 Table 3 |
| 8 in. CMU, partially grouted, painted inside, no furring | 8 nominal |   | 1.3 | ES-07 Table 3 |
| Interior air film |   |   | 0.68 | ES-07 Table 3 |
| Total R |   |   | 23.06 |   |
| U = 1/R (Btu/h·sf·°F) |   |   | 0.0434 | Applies to 1,470 sf net |
| Roof: adhered, insulation above deck |   |   |   |   |
| Layer, outside to inside | Thickness (in.) | Nominal R | R used | Basis |
| Exterior air film |   |   | 0.17 | ES-07 Table 3 |
| TPO membrane, adhered |   |   | 0 | ES-07 Table 3 |
| Gypsum cover board | 0.5 |   | 0.45 | ES-07 Table 3 |
| Graphite polystyrene (GPS), two layers, adhered | 7 | 32.9 | 32.9 | No reduction, ES-07 §1 |
| Vapor retarder |   |   | 0 | ES-07 Table 3 |
| Gypsum base board | 0.5 |   | 0.45 | ES-07 Table 3 |
| Steel roof deck | 1.5 |   | 0 | ES-07 Table 3 |
| Interior air film, ceiling |   |   | 0.61 | ES-07 Table 3 |
| Total R |   |   | 34.58 |   |
| U = 1/R (Btu/h·sf·°F) |   |   | 0.0289 | Applies to 12,480 sf net |
| Slab edge |   |   |   |   |
| Insulation | Thickness (in.) | F-factor |   | Basis |
| EPS Type IX, R-20, vertical, 24 in. deep | 4.75 | 0.51 |   | ES-07 §3, Btu/h·ft·°F |
| EW-1 U-factor for every insulation and cavity pairing |   |   |   |   |
| Exterior insulation | Code | CV-1 | CV-2 |   |
| Mineral wool board, 3 in. | CI-1 | 0.0486 | 0.0715 |   |
| Mineral wool board, 4 in. | CI-2 | 0.0414 | 0.057 |   |
| Mineral wool board, 5 in. | CI-3 | 0.0361 | 0.0473 |   |
| Mineral wool board, 6 in. | CI-4 | 0.0319 | 0.0405 |   |
| Polyiso board, foil-faced, 3 in. | CI-5 | 0.0397 | 0.0539 |   |
| Polyiso board, foil-faced, 4 in. | CI-6 | 0.033 | 0.0422 |   |
| Wood fiber board, 4 in. | CI-7 | 0.0445 | 0.0631 |   |
| Wood fiber board, 6 in. | CI-8 | 0.0348 | 0.0452 |   |

**Sheet: UA**

| UA by component: baseline, schematic design and proposed |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| UA = U x net area, or F x perimeter. Baseline uses the same areas at OPR Table 4-1 factors. |   |   |   |   |   |   |   |   |   |   |
| Component | Quantity | Unit | Baseline U or F | Baseline UA | SD U or F | SD UA | Proposed U or F | Proposed UA | UA saved | Change |
| Roof | 12480 | sf | 0.032 | 399.36 | 0.0308 | 384.384 | 0.0289 | 360.672 | 38.688 | -0.0969 |
| EW-1, steel-framed wall | 9387 | sf | 0.049 | 459.963 | 0.0486 | 456.208 | 0.033 | 309.771 | 150.192 | -0.3265 |
| EW-2, CMU wall | 1470 | sf | 0.08 | 117.6 | 0.0748 | 109.956 | 0.0434 | 63.798 | 53.802 | -0.4575 |
| Slab edge | 476 | lf | 0.51 | 242.76 | 0.51 | 242.76 | 0.51 | 242.76 | 0 | 0 |
| Punched windows, fixed (A, B) | 1398 | sf | 0.34 | 475.32 | 0.33 | 461.34 | 0.19 | 265.62 | 209.7 | -0.4412 |
| Punched windows, awning (C) | 220 | sf | 0.42 | 92.4 | 0.39 | 85.8 | 0.23 | 50.6 | 41.8 | -0.4524 |
| CW-1 and SF-1, less doors | 576 | sf | 0.34 | 195.84 | 0.36 | 207.36 | 0.25 | 144 | 51.84 | -0.2647 |
| Entrance doors ED-1, ED-2 | 72 | sf | 0.63 | 45.36 | 0.63 | 45.36 | 0.63 | 45.36 | 0 | 0 |
| Hollow metal doors D1, D2 | 105 | sf | 0.37 | 38.85 | 0.37 | 38.85 | 0.37 | 38.85 | 0 | 0 |
| Overhead door OH-1 | 100 | sf | 0.31 | 31 | 0.31 | 31 | 0.31 | 31 | 0 | 0 |
| Total UA (Btu/h·°F) |   |   |   | 2098.45 |   | 2063.02 |   | 1552.43 | 546.022 | -0.2602 |
| Highest UA allowed |   |   |   | 1573.84 |   |   |   |   |   |   |
| Margin below the limit |   |   |   | 21.4088 |   |   |   |   |   |   |
| Reduction below baseline |   |   |   | 0.2602 |   |   |   |   |   |   |
| Annual conduction, ES-07 §6 |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   | Baseline |   | SD |   | Proposed | Saved against baseline |   |
| Heat loss (million Btu/yr) = UA x 24 x HDD / 1,000,000 |   |   |   | 382.758 |   | 376.295 |   | 283.163 | 99.5944 |   |
| Heat (kWh/yr) = Btu / 3,412 |   |   |   | 112180 |   | 110286 |   | 82990.4 | 29189.5 |   |
| Electricity at seasonal COP (kWh/yr) |   |   |   | 46741.6 |   | 45952.3 |   | 34579.4 | 12162.3 |   |
| Conduction only. Air leakage, ventilation and solar gain are in the mechanical load model (ES-07 §6). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost and carbon**

| Cost and embodied carbon: schematic design and proposed |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PR-03 adders over the SD estimate and A1-A3 carbon, at net takeoff quantities. Sunshade carbon is not tracked, per PR-03. |   |   |   |   |   |   |   |   |   |   |   |
| Component | Quantity | Unit | SD code | Selected code | Adder (\$/unit) | Cost over SD (\$) | SD carbon (kg/unit) | Selected carbon (kg/unit) | SD carbon (kg CO2e) | Selected carbon (kg CO2e) | Change (kg CO2e) |
| Exterior insulation, EW-1 and EW-2 | 10857 | sf | CI-1 | CI-6 | 2.6 | 28228.2 | 1.23 | 1.04 | 13354.1 | 11291.3 | -2062.83 |
| Stud cavity, EW-1 | 9387 | sf | CV-1 | CV-1 | 0 | 0 | 0.16 | 0.16 | 1501.92 | 1501.92 | 0 |
| Roof insulation | 12480 | sf | RF-1 | RF-5 | 0.7 | 8736 | 1.43 | 1.19 | 17846.4 | 14851.2 | -2995.2 |
| Slab edge insulation | 476 | lf | SL-1 | SL-2 | 1.5 | 714 | 9.6 | 2.3 | 4569.6 | 1094.8 | -3474.8 |
| Punched windows A, B, C | 1618 | sf | PW-D | PW-F | 22 | 35596 | 12.5 | 10.9 | 20225 | 17636.2 | -2588.8 |
| CW-1 and SF-1, less doors | 576 | sf | CW-D | CW-T | 20 | 11520 | 14 | 17.1 | 8064 | 9849.6 | 1785.6 |
| Sunshades, window type A | 161 | lf | none | LS-36 | 168 | 27048 |   |   |   |   |   |
| Sunshades, window type B | 42 | lf | none | LS-24 | 126 | 5292 |   |   |   |   |   |
| Total |   |   |   |   |   | 117134 |   |   | 65561 | 56225 | -9336.03 |
| Allowance |   |   |   |   |   | 125000 |   |   |   |   |   |
| Left in the allowance |   |   |   |   |   | 7865.8 |   |   |   |   |   |
| Carbon change against SD |   |   |   |   |   |   |   |   |   |   | -0.1424 |
| SD carbon includes the XPS slab edge (SL-1) the schematic estimate carried. SL-1 is shown only as the SD reference; OPR Rev 2 rules it out. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Condensation**

| Condensation check, EW-1 clear section between studs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ES-07 §4: T = Ti - (Ti - To) x R inboard / total R, at the inside face of the exterior sheathing. Nominal batt R; 85% of nominal continuous insulation. |   |   |   |   |   |   |   |   |
| Exterior insulation | CI code | Cavity code | CI R at 85% | R inboard of sheathing | Total R | T at sheathing (°F) | 44°F or higher? | Margin (°F) |
| Mineral wool board, 3 in. | CI-1 | CV-1 | 10.71 | 22.24 | 34.19 | 42.0292 | FAIL | -1.9708 |
| Mineral wool board, 4 in. | CI-2 | CV-1 | 14.28 | 22.24 | 37.76 | 44.6737 | PASS | 0.6737 |
| Mineral wool board, 5 in. | CI-3 | CV-1 | 17.85 | 22.24 | 41.33 | 46.8614 | PASS | 2.8614 |
| Mineral wool board, 6 in. | CI-4 | CV-1 | 21.42 | 22.24 | 44.9 | 48.7011 | PASS | 4.7011 |
| Polyiso board, foil-faced, 3 in. | CI-5 | CV-1 | 15.3 | 22.24 | 38.78 | 45.3399 | PASS | 1.3399 |
| Polyiso board, foil-faced, 4 in. | CI-6 | CV-1 | 20.4 | 22.24 | 43.88 | 48.206 | PASS | 4.206 |
| Wood fiber board, 4 in. | CI-7 | CV-1 | 12.58 | 22.24 | 36.06 | 43.4798 | FAIL | -0.5202 |
| Wood fiber board, 6 in. | CI-8 | CV-1 | 18.87 | 22.24 | 42.35 | 47.4187 | PASS | 3.4187 |
| Mineral wool board, 3 in. | CI-1 | CV-2 | 10.71 | 2.03 | 13.98 | 63.7561 | PASS | 19.7561 |
| Mineral wool board, 4 in. | CI-2 | CV-2 | 14.28 | 2.03 | 17.55 | 65.0262 | PASS | 21.0262 |
| Mineral wool board, 5 in. | CI-3 | CV-2 | 17.85 | 2.03 | 21.12 | 65.867 | PASS | 21.867 |
| Mineral wool board, 6 in. | CI-4 | CV-2 | 21.42 | 2.03 | 24.69 | 66.4646 | PASS | 22.4646 |
| Polyiso board, foil-faced, 3 in. | CI-5 | CV-2 | 15.3 | 2.03 | 18.57 | 65.2994 | PASS | 21.2994 |
| Polyiso board, foil-faced, 4 in. | CI-6 | CV-2 | 20.4 | 2.03 | 23.67 | 66.3122 | PASS | 22.3122 |
| Wood fiber board, 4 in. | CI-7 | CV-2 | 12.58 | 2.03 | 15.85 | 64.4927 | PASS | 20.4927 |
| Wood fiber board, 6 in. | CI-8 | CV-2 | 18.87 | 2.03 | 22.14 | 66.0574 | PASS | 22.0574 |
| Selected wall, T at sheathing (°F) |   |   |   |   |   | 48.206 |   |   |
| Same, at outside face of sheathing (°F) |   |   |   |   |   | 47.6572 |   |   |
| The outside face is shown because foil-faced board is a vapor retarder there. It also stays above 44°F. With batts in the studs, 3 in. mineral wool (SD wall) and 4 in. wood fiber fail. |   |   |   |   |   |   |   |   |

**Sheet: Glazing**

| Glazing by location: whole-product values against OPR 4.3 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Product values from the glazing data sheet of October 13, 2026. H = high solar gain low-e, L = low solar gain low-e. |   |   |   |   |   |   |   |   |   |
| Product values |   |   |   |   |   |   |   |   |   |
| Product | Code | Operation | Glass | U | SHGC | VT | Key |   |   |
| Series 400 aluminum, double | PW-D | Fixed | H | 0.33 | 0.4 | 0.57 | PW-D-Fixed-H |   |   |
| Series 400 aluminum, double | PW-D | Fixed | L | 0.33 | 0.24 | 0.47 | PW-D-Fixed-L |   |   |
| Series 400 aluminum, double | PW-D | Awning | H | 0.39 | 0.34 | 0.49 | PW-D-Awning-H |   |   |
| Series 400 aluminum, double | PW-D | Awning | L | 0.39 | 0.21 | 0.4 | PW-D-Awning-L |   |   |
| Series 430 aluminum, triple | PW-T | Fixed | H | 0.26 | 0.36 | 0.51 | PW-T-Fixed-H |   |   |
| Series 430 aluminum, triple | PW-T | Fixed | L | 0.26 | 0.22 | 0.43 | PW-T-Fixed-L |   |   |
| Series 430 aluminum, triple | PW-T | Awning | H | 0.31 | 0.31 | 0.44 | PW-T-Awning-H |   |   |
| Series 430 aluminum, triple | PW-T | Awning | L | 0.31 | 0.19 | 0.37 | PW-T-Awning-L |   |   |
| Series 700 fiberglass, triple | PW-F | Fixed | H | 0.19 | 0.39 | 0.53 | PW-F-Fixed-H |   |   |
| Series 700 fiberglass, triple | PW-F | Fixed | L | 0.19 | 0.23 | 0.44 | PW-F-Fixed-L |   |   |
| Series 700 fiberglass, triple | PW-F | Awning | H | 0.23 | 0.33 | 0.45 | PW-F-Awning-H |   |   |
| Series 700 fiberglass, triple | PW-F | Awning | L | 0.23 | 0.2 | 0.38 | PW-F-Awning-L |   |   |
| CGS 250, double | CW-D | Framing | H | 0.36 | 0.39 | 0.58 | CW-D-Framing-H |   |   |
| CGS 250, double | CW-D | Framing | L | 0.36 | 0.25 | 0.5 | CW-D-Framing-L |   |   |
| CGS 250T, triple | CW-T | Framing | H | 0.25 | 0.36 | 0.52 | CW-T-Framing-H |   |   |
| CGS 250T, triple | CW-T | Framing | L | 0.25 | 0.23 | 0.46 | CW-T-Framing-L |   |   |
| Selected glass by location |   |   |   |   |   |   |   |   |   |
| Location | Type | Code | Glass | U | SHGC | VT | OPR requirement | Area (sf) | Result |
| South punched | A | PW-F | H | 0.19 | 0.39 | 0.53 | SHGC ≥ 0.35, VT ≥ 0.50 | 690 | PASS |
| South punched | B | PW-F | H | 0.19 | 0.39 | 0.53 | SHGC ≥ 0.35, VT ≥ 0.50 | 108 | PASS |
| North punched | A | PW-F | H | 0.19 | 0.39 | 0.53 | VT ≥ 0.50 | 600 | PASS |
| East punched | C | PW-F | L | 0.23 | 0.2 | 0.38 | SHGC ≤ 0.27 | 140 | PASS |
| West punched | C | PW-F | L | 0.23 | 0.2 | 0.38 | SHGC ≤ 0.27 | 80 | PASS |
| South lobby curtain wall | CW-1 | CW-T | L | 0.25 | 0.23 | 0.46 | SHGC ≤ 0.27 | 528 | PASS |
| East staff entry storefront | SF-1 | CW-T | L | 0.25 | 0.23 | 0.46 | SHGC ≤ 0.27 | 48 | PASS |
| South entrance pair, in CW-1 | ED-1 | OPR base | L | 0.63 | 0.25 | n/r | SHGC ≤ 0.27 | 48 | PASS |
| East staff door, in SF-1 | ED-2 | OPR base | L | 0.63 | 0.25 | n/r | SHGC ≤ 0.27 | 24 | PASS |
| n/r: VT is not given for entrance doors in the data sheet, and the OPR sets none. |   |   |   |   |   |   |   |   |   |
| Size limits from the data sheet |   |   |   |   |   |   |   |   |   |
| Unit | Size | Limit | Result |   |   |   |   |   |   |
| Largest fixed unit, type A (sf) | 30 | 60 | PASS |   |   |   |   |   |   |
| Awning unit, type C (sf) | 20 | 24 | PASS |   |   |   |   |   |   |
| CW-1 vertical (ft), one intermediate anchor | 24 | 26 | PASS |   |   |   |   |   |   |

**Sheet: Shade**

| Sunshade check at solar noon, south punched windows |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Wall faces true south (minutes 4.1), so the profile angle at solar noon equals solar altitude = 90° - latitude + declination. |   |   |   |   |   |   |   |   |   |   |
| Sun angles at solar noon |   |   |   |   |   |   |   |   |   |   |
| Date | Declination (°) | Altitude (°) | Tangent |   |   |   |   |   |   |   |
| June 21 | 23.4 | 66.53 | 2.3031 |   |   |   |   |   |   |   |
| August 1 | 18 | 61.13 | 1.8137 |   |   |   |   |   |   |   |
| December 21 | -23.4 | 19.73 | 0.3586 |   |   |   |   |   |   |   |
| Equinox | 0 | 43.13 | 0.9368 |   |   |   |   |   |   |   |
| Selected shades |   |   |   |   |   |   |   |   |   |   |
| Window type | Model | Bracket G (in.) | Glass height H (in.) | Count | Window width (in.) | Order length (ft) | Total length (lf) | Cost (\$) |   |   |
| A | LS-36 | 4 | 60 | 23 | 72 | 7 | 161 | 27048 |   |   |
| B | LS-24 | 4 | 36 | 6 | 72 | 7 | 42 | 5292 |   |   |
| Total |   |   |   | 29 |   |   | 203 | 32340 |   |   |
| H is taken as the full nominal window height, which is conservative in summer. True glass is shorter by the frame. The last table checks that December still passes with shorter glass. |   |   |   |   |   |   |   |   |   |   |
| Every model and bracket position |   |   |   |   |   |   |   |   |   |   |
| Window type | Model | D (in.) | G (in.) | Shadow below shelf, Aug 1 (in.) | Needed, G + H (in.) | Aug 1 fully shaded? | Jun 21 fully shaded? | Dec 21 glass shaded | Dec 21 20% or less? | Cost per window (\$) |
| A | LS-18 | 18 | 4 | 32.6473 | 64 | FAIL | FAIL | 0.0409 | PASS | 770 |
| A | LS-24 | 24 | 4 | 43.5298 | 64 | FAIL | FAIL | 0.0768 | PASS | 882 |
| A | LS-30 | 30 | 4 | 54.4122 | 64 | FAIL | PASS | 0.1127 | PASS | 1029 |
| A | LS-36 | 36 | 4 | 65.2947 | 64 | PASS | PASS | 0.1485 | PASS | 1176 |
| A | LS-42 | 42 | 4 | 76.1771 | 64 | PASS | PASS | 0.1844 | PASS | 1372 |
| A | LS-18 | 18 | 8 | 32.6473 | 68 | FAIL | FAIL | 0 | PASS | 770 |
| A | LS-24 | 24 | 8 | 43.5298 | 68 | FAIL | FAIL | 0.0101 | PASS | 882 |
| A | LS-30 | 30 | 8 | 54.4122 | 68 | FAIL | PASS | 0.046 | PASS | 1029 |
| A | LS-36 | 36 | 8 | 65.2947 | 68 | FAIL | PASS | 0.0819 | PASS | 1176 |
| A | LS-42 | 42 | 8 | 76.1771 | 68 | PASS | PASS | 0.1177 | PASS | 1372 |
| B | LS-18 | 18 | 4 | 32.6473 | 40 | FAIL | PASS | 0.0682 | PASS | 770 |
| B | LS-24 | 24 | 4 | 43.5298 | 40 | PASS | PASS | 0.128 | PASS | 882 |
| B | LS-30 | 30 | 4 | 54.4122 | 40 | PASS | PASS | 0.1878 | PASS | 1029 |
| B | LS-36 | 36 | 4 | 65.2947 | 40 | PASS | PASS | 0.2475 | FAIL | 1176 |
| B | LS-42 | 42 | 4 | 76.1771 | 40 | PASS | PASS | 0.3073 | FAIL | 1372 |
| B | LS-18 | 18 | 8 | 32.6473 | 44 | FAIL | FAIL | 0 | PASS | 770 |
| B | LS-24 | 24 | 8 | 43.5298 | 44 | FAIL | PASS | 0.0169 | PASS | 882 |
| B | LS-30 | 30 | 8 | 54.4122 | 44 | PASS | PASS | 0.0766 | PASS | 1029 |
| B | LS-36 | 36 | 8 | 65.2947 | 44 | PASS | PASS | 0.1364 | PASS | 1176 |
| B | LS-42 | 42 | 8 | 76.1771 | 44 | PASS | PASS | 0.1962 | PASS | 1372 |
| Highlighted rows are selected: the lowest-cost shelf that passes all three dates for each window type. |   |   |   |   |   |   |   |   |   |   |
| Result for the selected shades |   |   |   |   |   |   |   |   |   |   |
| Window type | D (in.) | Aug 1 spare shadow (in.) | Jun 21 | Aug 1 | Equinox, glass shaded | Dec 21, glass shaded | Result |   |   |   |
| A | 36 | 1.2947 | 1 | 1 | 0.4954 | 0.1485 | PASS |   |   |   |
| B | 24 | 3.5298 | 1 | 1 | 0.5134 | 0.128 | PASS |   |   |   |
| Fit on the elevation (window positions scaled from A-201) |   |   |   |   |   |   |   |   |   |   |
| Check | Available | Needed | Result |   |   |   |   |   |   |   |
| Clear between adjacent shades (in.): 8 ft window spacing less shelf length | 12 | 6 | PASS |   |   |   |   |   |   |   |
| S108, S109 and S207 sit 1 ft from CW-1; a shelf 6 in. past the window leaves 6 in. to the curtain wall. S214 is 1 ft from the east corner and clears it by 6 in. |   |   |   |   |   |   |   |   |   |   |
| Canopy over the edge of window S207 (scaled from A-201, for information) |   |   |   |   |   |   |   |   |   |   |
| Canopy underside above Level 1 (ft) | 24.5 |   |   |   |   |   |   |   |   |   |
| Head of S207 above Level 1 (ft) | 22 |   |   |   |   |   |   |   |   |   |
| Canopy depth (ft) | 10 |   |   |   |   |   |   |   |   |   |
| Width of S207 under canopy (ft) | 1 |   |   |   |   |   |   |   |   |   |
| Dec 21 canopy shadow below window head (in.) | 13.0371 |   |   |   |   |   |   |   |   |   |
| Dec 21 shelf shadow below top of glass (in.) | 8.9111 |   |   |   |   |   |   |   |   |   |
| S207 glass area shaded, shelf and canopy together | 0.16 |   |   |   |   |   |   |   |   |   |
| The shelf alone meets the OPR. The canopy adds a 1 ft wide strip at one window, where about 22% of the glass height is shaded. |   |   |   |   |   |   |   |   |   |   |
| December 21 with shorter glass (frame deducted) |   |   |   |   |   |   |   |   |   |   |
| Glass shorter than nominal by (in.) | A: shaded | A | B: shaded | B |   |   |   |   |   |   |
| 0 | 0.1485 | PASS | 0.128 | PASS |   |   |   |   |   |   |
| 3 | 0.1563 | PASS | 0.1396 | PASS |   |   |   |   |   |   |
| 6 | 0.165 | PASS | 0.1536 | PASS |   |   |   |   |   |   |
| 8 | 0.1714 | PASS | 0.1646 | PASS |   |   |   |   |   |   |

**Sheet: Load inputs**

| Load inputs by elevation, selected package |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For heat pump sizing (minutes 4.11). Net areas, whole-assembly U and whole-product SHGC. SHGC is for the unit alone, without the sunshade. |   |   |   |   |   |   |   |
| Elevation | Component | Quantity | Unit | U or F | SHGC | UA (Btu/h·°F) | Area x SHGC (sf) |
| South | EW-1 steel-framed wall | 3085 | sf | 0.033 |   | 101.805 |   |
| South | Window A, fixed | 690 | sf | 0.19 | 0.39 | 131.1 | 269.1 |
| South | Window B, fixed | 108 | sf | 0.19 | 0.39 | 20.52 | 42.12 |
| South | CW-1 curtain wall, less doors | 528 | sf | 0.25 | 0.23 | 132 | 121.44 |
| South | Glazed entrance doors | 48 | sf | 0.63 | 0.25 | 30.24 | 12 |
| South | Hollow metal doors | 21 | sf | 0.37 |   | 7.77 |   |
| South | Subtotal | 4480 |   |   |   | 423.435 | 444.66 |
| North | EW-1 steel-framed wall | 3066 | sf | 0.033 |   | 101.178 |   |
| North | EW-2 CMU wall | 651 | sf | 0.0434 |   | 28.2534 |   |
| North | Window A, fixed | 600 | sf | 0.19 | 0.39 | 114 | 234 |
| North | Hollow metal doors | 63 | sf | 0.37 |   | 23.31 |   |
| North | Overhead door OH-1 | 100 | sf | 0.31 |   | 31 |   |
| North | Subtotal | 4480 |   |   |   | 297.741 | 234 |
| East | EW-1 steel-framed wall | 1972 | sf | 0.033 |   | 65.076 |   |
| East | Window C, awning | 140 | sf | 0.23 | 0.2 | 32.2 | 28 |
| East | SF-1 storefront, less door | 48 | sf | 0.25 | 0.23 | 12 | 11.04 |
| East | Glazed entrance doors | 24 | sf | 0.63 | 0.25 | 15.12 | 6 |
| East | Subtotal | 2184 |   |   |   | 124.396 | 45.04 |
| West | EW-1 steel-framed wall | 1264 | sf | 0.033 |   | 41.712 |   |
| West | EW-2 CMU wall | 819 | sf | 0.0434 |   | 35.5446 |   |
| West | Window C, awning | 80 | sf | 0.23 | 0.2 | 18.4 | 16 |
| West | Hollow metal doors | 21 | sf | 0.37 |   | 7.77 |   |
| West | Subtotal | 2184 |   |   |   | 103.427 | 16 |
| All | Roof | 12480 | sf | 0.0289 |   | 360.672 |   |
| All | Slab edge | 476 | lf | 0.51 |   | 242.76 |   |
| Total |   |   |   |   |   | 1552.43 | 739.7 |
| Check | PASS: equals UA sheet |   |   |   |   |   |   |
| Share of south punched glass in shade at solar noon |   |   |   |   |   |   |   |
| Window | Shade | Jun 21 | Aug 1 | Equinox | Dec 21 |   |   |
| A | LS-36, bracket 4 in. above glass | 1 | 1 | 0.4954 | 0.1485 |   |   |
| B | LS-24, bracket 4 in. above glass | 1 | 1 | 0.5134 | 0.128 |   |   |
| 27°F (ES-07 §5) is the December to February mean used for the condensation check. It is not a heating design temperature. |   |   |   |   |   |   |   |
| Air leakage for the load model: 0.15 cfm per sf of enclosure at 75 Pa is the tested maximum (OPR 4.2). |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Combinations, Notes)

## LPEC-HQ\_Envelope\_Schedule\_2026-10-20.pdf

[Open the file](output/LPEC-HQ_Envelope_Schedule_2026-10-20.pdf) · PDF, 57 KB

```
--- page 1 of 4 ---
GARNET RANGE DESIGN-BUILD, INC.
Lolo Peak Electric Cooperative Headquarters, Missoula
Project 26-118   Envelope schedule   October 20, 2026   Design development, not for construction
Page 1 of 4
Envelope package for design development
We recommend one envelope package. It brings heat loss through the enclosure to 26.0% below the OPR
baseline and uses $117,134 of the $125,000 allowance. Of all the packages that meet every Section 4
requirement, it has the lowest embodied carbon.
Results against OPR Section 4, Rev 2
OPR asks for
This package
Envelope UA
heat loss rate, Btu/h·°F
At least 25% below the baseline of 2,098,
so 1,574 or less
1,552
26.0% below baseline
Meets
Cost
over the schematic estimate
$125,000 or less, sunshades included
$117,134
$7,866 left
Meets
Embodied carbon
insulation and glazing, A1–A3
Minimize, and report against the schematic
design package
56,225 kg CO₂e
9,336 kg (14.2%) less than schematic,
65,561
Meets
Electricity saved
against the baseline
Report at heat pump COP 2.4
12,162 kWh per year
99.6 million Btu/yr less conduction
Reported
Condensation, framed walls
Wall sheathing at 44°F or warmer
48.2°F
Meets
South sunshades
Glass fully shaded at noon June 21 to
August 1; 20% or less on December 21
Fully shaded; 15% (A) and 13% (B) on
December 21
Meets
Glazing solar gain and daylight
SHGC and VT limits by elevation
All types and elevations
Meets
Materials
No XPS, no closed-cell spray foam
None used
Meets
Air leakage
0.15 cfm/sf or less at 75 Pa
Test before interior finishes close in the
air barrier
By test
What is in the package, and change from schematic design
Component
Selected
Schematic design
Added cost
Carbon, kg
Wall insulation, all walls
4 in. foil-faced polyiso
3 in. mineral wool
$28,228
−2,063
Stud cavity, EW-1
R-21 mineral wool batts
Same
$0
0
Roof insulation
7 in. graphite polystyrene (GPS)
5-1/2 in. polyiso
$8,736
−2,995
Slab edge
4-3/4 in. EPS, R-20, 24 in. deep
XPS, now excluded
$714
−3,475
Punched windows
Fiberglass frames, triple glazed
Aluminum, double glazed
$35,596
−2,589
Curtain wall and storefront
Triple glazed
Double glazed
$11,520
+1,786
South sunshades, 29
36 in. deep (A), 24 in. deep (B)
None
$32,340
Not tracked
Total
$117,134
−9,336
Where the heat loss goes down (UA, Btu/h·°F)
Roof
399
361
Walls
578
374
Slab edge
243
243
Punched windows
568
316
Curtain wall, storefront
196
144
Doors
115
115
Baseline, 2,098 total
This package, 1,552 total
Owner approval to proceed to detail drawings
Date

--- page 2 of 4 ---
GARNET RANGE DESIGN-BUILD, INC.
Lolo Peak Electric Cooperative Headquarters, Missoula
Project 26-118   Envelope schedule   October 20, 2026   Design development, not for construction
Page 2 of 4
Opaque assemblies, listed outside to inside
R in h·sf·°F/Btu, U in Btu/h·sf·°F. Method is ES-07. Areas are net of openings.
Roof
Layer
Thickness
Nominal R
R used
Exterior air film
0.17
TPO membrane, adhered
0
Gypsum cover board
1/2 in.
0.45
Graphite polystyrene (GPS), two layers, joints staggered, adhered
7 in.
32.9
32.90
Vapor retarder
0
Gypsum base board
1/2 in.
0.45
Steel roof deck on glulam frame
1-1/2 in.
0
Interior air film, ceiling
0.61
Total R
34.58
Area 12,480 sf. One thickness throughout; slope is in the structure
U-0.0289
EW-1, steel-framed wall
Layer
Thickness
Nominal R
R used
Fiber-cement panel on vertical rails, exterior air film
By cladding spec
Vented cavity
1 in.
0.68 *
Polyiso board, foil-faced, on fiberglass clip and rail
4 in.
24.0
20.40
Air and water barrier, fluid-applied, vapor-permeable
0
Glass-mat sheathing
5/8 in.
0.56
6 in. steel studs at 16 in. o.c. with R-21 mineral wool batt
5-1/2 in. batt
21.0
7.40
Gypsum board, latex paint, no poly
5/8 in.
0.56
Interior air film
0.68
Total R
30.28
Area 9,387 sf
U-0.0330
EW-2, CMU stair and electrical core
Layer
Thickness
Nominal R
R used
Fiber-cement panel on vertical rails, exterior air film
By cladding spec
Vented cavity
1 in.
0.68 *
Polyiso board, foil-faced, on fiberglass clip and rail
4 in.
24.0
20.40
Air and water barrier, fluid-applied, vapor-permeable
0
CMU, partially grouted, painted inside, no furring
8 in.
1.30
Interior air film
0.68
Total R
23.06
Area 1,470 sf
U-0.0434
Slab edge
Layer
Thickness
Nominal R
Backfill; protective finish where exposed above grade
To be detailed
EPS Type IX, vertical, from top of slab down 24 in.
4-3/4 in.
20.0
Concrete slab on grade, unheated, at foundation edge
5 in.
Perimeter 476 lf, full perimeter at grade
F-0.51 Btu/h·ft·°F
* One value for the cladding, vented cavity and exterior film. Wall insulation counts at 85% of nominal R for the fiberglass clips; batts count at
the effective value with steel studs. EW-1 sheathing reaches 48.2°F in the condensation check, against 44°F required.

--- page 3 of 4 ---
GARNET RANGE DESIGN-BUILD, INC.
Lolo Peak Electric Cooperative Headquarters, Missoula
Project 26-118   Envelope schedule   October 20, 2026   Design development, not for construction
Page 3 of 4
Glazing, doors and sunshades
Glazing by type and elevation
Type
Elevation
Qty
Size, W x H
Product
Glass
U
SHGC
VT
Area, sf
OPR 4.3
A, fixed
South
23
6'-0" x 5'-0"
PW-F
H
0.19
0.39
0.53
690
SHGC ≥ 0.35, VT ≥ 0.50
B, fixed
South
6
6'-0" x 3'-0"
PW-F
H
0.19
0.39
0.53
108
SHGC ≥ 0.35, VT ≥ 0.50
A, fixed
North
20
6'-0" x 5'-0"
PW-F
H
0.19
0.39
0.53
600
VT ≥ 0.50
C, awning
East
7
4'-0" x 5'-0"
PW-F
L
0.23
0.20
0.38
140
SHGC ≤ 0.27
C, awning
West
4
4'-0" x 5'-0"
PW-F
L
0.23
0.20
0.38
80
SHGC ≤ 0.27
CW-1
South
1
24'-0" x 24'-0"
CW-T
L
0.25
0.23
0.46
528
SHGC ≤ 0.27
SF-1
East
1
8'-0" x 9'-0"
CW-T
L
0.25
0.23
0.46
48
SHGC ≤ 0.27
ED-1, pair
South
1
6'-0" x 8'-0"
In CW-1
L
0.63
0.25
–
48
SHGC ≤ 0.27
ED-2
East
1
3'-0" x 8'-0"
In SF-1
L
0.63
0.25
–
24
SHGC ≤ 0.27
PW-F: Northfork Series 700 fiberglass, triple. CW-T: Cascade CGS 250T, triple, one framing system for CW-1 and SF-1. H: high solar gain
low-e. L: low solar gain low-e. Values are whole-product NFRC ratings with argon and warm-edge spacers. CW-1 and SF-1 areas exclude
their entrance doors. VT is not listed for the doors.
Opaque doors, at OPR baseline values
Type
Location
Size, W x H
U
Area, sf
D1, hollow metal, insulated (3)
South; north and west in EW-2
3'-0" x 7'-0"
0.37
63
D2, hollow metal pair, insulated
North, meter shop
6'-0" x 7'-0"
0.37
42
OH-1, overhead sectional, insulated
North, meter shop
10'-0" x 10'-0"
0.31
100
South sunshades: Larkline LS horizontal shelf, clear anodized aluminum
Window type A
Window type B
Model and depth from face of glass
LS-36, 36 in.
LS-24, 24 in.
Bracket position, above top of glass
4 in.
4 in.
Shelf height above floor, glass at window head
8'-4"
9'-4"
Order length
7'-0", 6 in. past each side
7'-0", 6 in. past each side
Quantity
23 (9 on Level 1, 14 on Level 2)
6 (all on Level 1, meter shop)
Noon shade on glass, June 21 and August 1
100% and 100%
100% and 100%
Spare shadow below glass, August 1
1.3 in.
3.5 in.
Noon shade on glass, December 21 (20% maximum)
14.9%
12.8%
Mounting. Bolt brackets through to blocking at the window head, on thermal isolation pads, 48 in. apart at most. Hold the 4 in. bracket
position: at 8 in. neither shelf fully shades its glass on August 1. Shelves in a row clear each other by 12 in.; 6 in. is the minimum. CW-1 sits
under the canopy and takes no shades.
Noon sun geometry, to scale. Not a construction detail.
Window A
Shelf 36 in. deep, 4 in. above glass
Glass 60 in. high
August 1 noon sun, 61.1°:
shadow ends 1.3 in. below glass
December 21 noon sun, 19.7°:
top 8.9 in. of glass shaded
Window B
Shelf 24 in. deep, 4 in. above glass
Glass 36 in. high
August 1 noon sun, 61.1°:
shadow ends 3.5 in. below glass
December 21 noon sun, 19.7°:
top 4.6 in. of glass shaded

--- page 4 of 4 ---
GARNET RANGE DESIGN-BUILD, INC.
Lolo Peak Electric Cooperative Headquarters, Missoula
Project 26-118   Envelope schedule   October 20, 2026   Design development, not for construction
Page 4 of 4
Load inputs by elevation
For heat pump sizing. Net areas, whole-assembly U-factors and whole-product SHGC. The last row equals the package UA on page 1.
Elevation
Component
Area or length
U or F
SHGC
UA, Btu/h·°F
South
EW-1 steel-framed wall
3,085 sf
0.0330
101.8
South
Window A, fixed
690 sf
0.19
0.39
131.1
South
Window B, fixed
108 sf
0.19
0.39
20.5
South
CW-1 curtain wall, less doors
528 sf
0.25
0.23
132.0
South
Glazed entrance doors
48 sf
0.63
0.25
30.2
South
Hollow metal doors
21 sf
0.37
7.8
South total
4,480 sf
423.4
North
EW-1 steel-framed wall
3,066 sf
0.0330
101.2
North
EW-2 CMU wall
651 sf
0.0434
28.3
North
Window A, fixed
600 sf
0.19
0.39
114.0
North
Hollow metal doors
63 sf
0.37
23.3
North
Overhead door OH-1
100 sf
0.31
31.0
North total
4,480 sf
297.7
East
EW-1 steel-framed wall
1,972 sf
0.0330
65.1
East
Window C, awning
140 sf
0.23
0.20
32.2
East
SF-1 storefront, less door
48 sf
0.25
0.23
12.0
East
Glazed entrance doors
24 sf
0.63
0.25
15.1
East total
2,184 sf
124.4
West
EW-1 steel-framed wall
1,264 sf
0.0330
41.7
West
EW-2 CMU wall
819 sf
0.0434
35.5
West
Window C, awning
80 sf
0.23
0.20
18.4
West
Hollow metal doors
21 sf
0.37
7.8
West total
2,184 sf
103.4
Roof
12,480 sf
0.0289
360.7
Slab edge
476 lf
0.51
242.8
Envelope total
1,552.4
Shade on south punched glass at solar noon
Window
Shelf
June 21
August 1
Equinox
December 21
A, 690 sf
LS-36
100%
100%
50%
15%
B, 108 sf
LS-24
100%
100%
51%
13%
Notes for the load model
• SHGC values do not include the sunshades. Model the shelves as exterior shading at the sizes on page 3, or use the noon shares
above as a check.
• Indoor winter temperature is 70°F (OPR 4.1). The outdoor design temperature for sizing is not set here. The 27°F in ES-07 is the
December to February mean for the condensation check, not a heating design temperature.
• Use EW-1 at U-0.0330. The condensation check uses a different, between-studs R-value.
• Air leakage and ventilation are not in the UA. The OPR limit is 0.15 cfm per sf of enclosure at 75 Pa, by test.
• The 12,162 kWh saved is conduction only: UA difference of 546 x 24 x 7,600 degree days, divided by 3,412 and by COP 2.4.
```
