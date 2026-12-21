# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## THR-C-2631\_RevA\_concept.dxf

[Open the file](output/THR-C-2631_RevA_concept.dxf) · CAD drawing (DXF), 283 KB

```
Drawing with 216 objects on the layers 0, Defpoints, THR-BORDER, THR-TITLE, THR-TEXT, THR-OBJECT, THR-TEXTILE, THR-HARDWARE, THR-CUSTOMER, THR-HIDDEN, THR-CENTER, THR-DIM, THR-TEXTILE-DEPLOYED, THR-HARDWARE-DEPLOYED, THR-CENTER-DEPLOYED, THR-FILL, THR-STOW-ROUTE, THR-MODEL-NOTE, THR-VIEWPORT, OUTLINE, HIDDEN, FITTING, BAY, THR-CUSTOMER-OUTER
Text in the drawing:
THR-C-2631 REV A, MODEL SPACE, FULL SIZE, INCHES. SHEETS 1 AND 2 ARE THE TWO LAYOUTS.
SIDE VIEW: X = FS, Y = WL. SAME ORIGIN AS ORA-5510 SHEET 1.
PLAN VIEW: X = FS, BL 0 AT Y = -34.00, AS ORA-5510 SHEET 1. LEFT SIDE DOWN.
STOWED PARTS: LAYERS THR-TEXTILE, THR-HARDWARE, THR-STOW-ROUTE.
DEPLOYED HARNESS: LAYERS ENDING -DEPLOYED.
CONFLUENCE: FS 45.43, WL 52.01, BL 0.00 (POINT ENTITY).
PACK: FS 57.25 TO 67.75, WL 8.50 TO 13.70, BL 4.50 L TO 4.50 R.
FRONT VIEW OF HARNESS: BL 0 AT X = 300, Y = WL
STEADY DESCENT, LOADING L3. CONFLUENCE AT X = 700, Y = 0
CANOPY LAID FLAT, FINISHED SIZE. CENTER AT X = 1200, Y = 0
```

## THR-C-2631\_RevA\_concept.pdf

[Open the file](output/THR-C-2631_RevA_concept.pdf) · PDF, 914 KB

2 drawn or scanned pages (914 KB).

## THR-S-2631\_RevA\_sizing.xlsx

[Open the file](output/THR-S-2631_RevA_sizing.xlsx) · Excel workbook, 245 KB

**Sheet: Summary**

| THR-S-2631 Rev A   Recovery system sizing, OR-12 Bittern |   |   |   |
|---|---|---|---|
| Job 2631. Concept. Method: THR-EDP-03 Rev F. Component data: THR issue 2026-10. Goes with drawing THR-C-2631 Rev A. |   |   |   |
| Chosen system |   |   |   |
| Canopy | Cross |   | Only type we build that meets every sizing requirement. See CanopyComparison |
| Arm length x arm width, ft | 30.5 x 9.15 | ft | F-11 cloth, international orange and white |
| Suspension lines | 24 x 27.04 | ft | SL-250 |
| Riser | 74 | in | WB-25, with AS-36 sleeve on the lower 36 in |
| Harness, forward / aft legs | 40.0 / 45.0 | in | WB-15, pin to confluence |
| Deployment | CGE-3 |   | Cold-gas ejector on the four floor inserts |
| Ground release | GR-15 |   | At the confluence, below the riser |
| Main results |   |   |   |
| Heaviest recovery weight | 126.4 | lb | Loading L3 |
| Rate of descent | 19.2792 | ft/s | Limit 20.0 at 5,000 ft |
| Opening load | 737.863 | lb | Limit 900. 85 KEAS at 10,000 ft governs |
| Height left at full inflation | 108.498 | ft | Limit 50, from 250 ft at 42 KEAS, sea level |
| System weight with growth | 7.9393 | lb | Limit 8.50 |
| Pack volume | 491.358 | in3 | Hand folded |
| Pack block | 10.50 x 9.00 x 5.20 | in | FS 57.25 to 67.75, centered on BL 0 |
| Pack bottom / top | 8.50 / 13.70 | WL | Lid inside face at WL 14.00 |
| Confluence | FS 45.43  WL 52.01 | in | BL 0 |
| Pitch in descent, CG as listed | 4.1 to 7.0 | deg | Limit 2 to 8 nose up |
| Pitch in descent, pack gone | 3.0 to 5.9 | deg | Cross-check with the pack weight out of the bay |
| Requirements met / open / failed | 18 / 1 / 0 | lines | R-13, release in 20 kt wind, is open. See Notes, item O-1 |
| Sheets |   |   |   |
| Requirements | Each customer requirement, value achieved, margin |   |   |
| Inputs | Every requirement, interface and practice value used, with its source |   |   |
| MassProps | ORA weights and CG, recomputed |   |   |
| Components | THR component data used |   |   |
| CanopyComparison | Five canopy types through the same sizing |   |   |
| Deployment | Ejector and ground release choice, wind release, current |   |   |
| LoadStrength | Opening load and part strengths |   |   |
| WeightPack | Parts weight, pack volume, bay fit |   |   |
| HeightLoss | Step integration, live |   |   |
| Harness | Confluence, pitch, leg angles, aft pull |   |   |
| Notes | Assumptions and open items |   |   |
| Color code: blue = entered value, black = formula, yellow = chosen by the designer, green = result carried to the drawing. |   |   |   |

**Sheet: Requirements**

| Customer requirements against the concept |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ORA-RS-0412 Rev B. Values are live from the other sheets. |   |   |   |   |   |   |
| No. | Requirement | Limit | Achieved | Margin | Status | Basis |
| R-01 | Upright in every loading | Upright | Upright | n/a | Meets | Confluence 38 in above the fittings and between the pairs in FS, all four legs in tension. Harness |
| R-02 | Rate of descent at 5,000 ft, heaviest, ft/s | 20 | 19.2792 | 0.7208 | Meets | Loading L3. LoadStrength |
| R-03 | Deploy 42 to 85 KEAS, sea level to 10,000 ft | Full range | Full range | n/a | Meets | Load and height loss checked at the corners; speeds between them in HeightLoss |
| R-04 | Full by 50 ft AGL from 250 ft: height left, ft | 50 | 108.498 | 58.4978 | Meets | Worst case 42 KEAS at sea level. HeightLoss |
| R-05 | Extraction without airflow | No airflow | Cold gas | n/a | Meets | CGE-3 pushes the pack out. Deployment |
| R-06 | Peak riser load, lb | 900 | 737.863 | 162.137 | Meets | 85 KEAS, 10,000 ft, heaviest. LoadStrength |
| R-07 | Average oscillation, +/- deg | 15 | 3 | 12 | Meets | TR-23-05, TR-25-01 (118 lb aircraft) |
| R-08 | Pitch, least nose up, deg | 2 | 3.0485 | 1.0485 | Meets | Lower of the two CG cases. ORA listed CG alone gives 4.1. Harness |
| R-08 | Pitch, most nose up, deg | 8 | 7.0219 | 0.9781 | Meets | Higher of the two CG cases. Harness |
| R-09 | Attach only at the four fittings | 4 fittings | 4 fittings | n/a | Meets | Ejector bolts to the ORA floor inserts (email item 3); parachute load goes only to the fittings |
| R-10 | Supplied weight with growth, lb | 8.5 | 7.9393 | 0.5607 | Meets | WeightPack. No allowance for a lead to the release; see Notes |
| R-11 | Clearance, walls and lid, in | 0.25 | 0.25 | 0 | Meets | At the limit on the side and aft walls by choice; 0.30 at the lid. WeightPack |
| R-12 | No energetic devices | None | None | n/a | Meets | Stored nitrogen; electromechanical release |
| R-13 | Release after touchdown in 20 kt wind: riser load, lb | 60 | 449.748 | -389.748 | OPEN | GR-15 opens only under 60 lb. A full canopy held in 20 kt pulls this much. Must be commanded at touchdown while the riser is slack, and shown by test. Notes, item O-1 |
| R-14 | Field repack, no powered press: hand-folded pack volume, in3 | 496.125 | 491.358 | 4.7671 | Meets | Volume at 22 lb/ft3, hand folded, against the block clear of J14. The bay itself would take 543. Ejector is hand refilled |
| R-15 | Temperature, cold end, F (rated to) | -20 | -30 | 10 | Meets | CGE-3 -30 to 130 F; GR-15 -40 to 140 F. Our data gives no range for textiles; Notes, item O-5 |
| R-15 | Temperature, hot end, F (rated to) | 110 | 130 | 20 | Meets | As above |
| R-16 | Current at J14, 28 V, A | 3 | 2.9 | 0.1 | Meets | Both devices at once; in use they act one at a time. A second command line is needed; Notes, item O-2 |
| R-17 | International orange and white | Both | Both | n/a | Meets | F-11 in both colors. One full arm orange, the crossing arm white; both seen from below |
| Margin is in the units of the requirement; positive is good. |   |   |   |   |   |   |
| THR practice checks (EDP-03) |   |   |   |   |   |   |
| S 8 | Largest leg angle from riser, deg | 35 | 32.3754 | 2.6246 | Meets | Harness |
| S 8 | Riser top past aftmost structure, in | 24 | 25.6863 | 1.6863 | Meets | Forward legs govern. Harness |
| S 6 | Pack weight on CGE-3, lb | 7 | 6.4355 | 0.5645 | Meets | WeightPack |
| S 5 | Ejector reaction on bay floor, lb | 600 | 440 | 160 | Meets | Deployment |

**Sheet: Inputs**

| Inputs and their sources |   |   |   |
|---|---|---|---|
| Blue = entered value. Black = formula. Every other sheet reads from here by name. |   |   |   |
| Item | Value | Unit | Source |
| Customer requirements |   |   |   |
| Rate of descent, not more than | 20 | ft/s | ORA-RS-0412 Rev B, R-02 |
| Density altitude for R-02 | 5000 | ft | ORA-RS-0412 Rev B, R-02 |
| Lowest deployment speed | 42 | KEAS | ORA-RS-0412 Rev B, R-03 |
| Highest deployment speed | 85 | KEAS | ORA-RS-0412 Rev B, R-03 |
| Deployment altitude, bottom | 0 | ft | ORA-RS-0412 Rev B, R-03 (sea level) |
| Deployment altitude, top | 10000 | ft | ORA-RS-0412 Rev B, R-03 |
| Height at command | 250 | ft AGL | ORA-RS-0412 Rev B, R-04 |
| Height by which canopy is full | 50 | ft AGL | ORA-RS-0412 Rev B, R-04 |
| Peak riser load, limit | 900 | lb | ORA-RS-0412 Rev B, R-06 (Rev B; was 1,050 lb) |
| Average oscillation, +/- | 15 | deg | ORA-RS-0412 Rev B, R-07 |
| Pitch attitude, least nose up | 2 | deg | ORA-RS-0412 Rev B, R-08 |
| Pitch attitude, most nose up | 8 | deg | ORA-RS-0412 Rev B, R-08 |
| Supplier weight with growth, not more than | 8.5 | lb | ORA-RS-0412 Rev B, R-10 |
| Pack clearance to walls and lid | 0.25 | in | ORA-RS-0412 Rev B, R-11 |
| Surface wind for canopy release | 20 | kt | ORA-RS-0412 Rev B, R-13 |
| Storage and operating temperature, low | -20 | F | ORA-RS-0412 Rev B, R-15 |
| Storage and operating temperature, high | 110 | F | ORA-RS-0412 Rev B, R-15 |
| Current at J14, 28 V | 3 | A | ORA-RS-0412 Rev B, R-16 |
| Aircraft interface |   |   |   |
| Recovery bay, forward wall | 56 | FS | ORA-5510 Rev B sheet 2 |
| Recovery bay, aft wall | 68 | FS | ORA-5510 Rev B sheet 2 |
| Bay inside width, centered on BL 0 | 9.5 | in | ORA-5510 Rev B sheet 2 |
| Bay floor | 6.5 | WL | ORA-5510 Rev B sheet 2 |
| Inside of lid | 14 | WL | ORA-5510 Rev B sheet 2 |
| Connector J14, aft edge in plan | 56.95 | FS | ORA-5510 Rev B sheet 2, taken from the DXF: center FS 56.60, BL 2.85 R, 0.70 dia |
| Floor reaction allowed, total, straight down | 600 | lb | A. Li email 2026-12-08, item 3 |
| Forward fittings | 34 | FS | ORA-5510 Rev B sheet 1 |
| Aft fittings | 69 | FS | ORA-5510 Rev B sheet 1 |
| Fitting pin centers | 14 | WL | ORA-5510 Rev B sheet 1, note 2 |
| Fitting pin centers, left and right | 5 | BL | ORA-5510 Rev B sheet 1, note 2 |
| Aftmost structure | 122 | FS | ORA-5510 Rev B sheet 1, note 7 |
| Harness channel depth | 0.4 | in | ORA-5510 Rev B sheet 1 (channel 0.75 x 0.40) |
| THR practice |   |   |   |
| Canopy sizing factor | 1.05 | - | THR-EDP-03 Rev F, section 2 |
| Gravity | 32.174 | ft/s2 | THR-EDP-03 Rev F, section 4 |
| Knots to ft/s | 1.6878 | - | THR-EDP-03 Rev F, section 4 |
| Design factor, suspension line | 1.9298 | - | THR-EDP-03 Rev F, section 5 (1.93) |
| Design factor, riser | 2.0776 | - | THR-EDP-03 Rev F, section 5 (2.08) |
| Design factor, harness leg | 2.2853 | - | THR-EDP-03 Rev F, section 5 (2.29) |
| Factor on release and links | 1.5 | - | THR-EDP-03 Rev F, section 5 |
| Growth, textiles | 0.08 | - | THR-EDP-03 Rev F, section 6 |
| Growth, hardware | 0.03 | - | THR-EDP-03 Rev F, section 6 |
| Pack density, folded by hand | 22 | lb/ft3 | THR-EDP-03 Rev F, section 6; hand folding because R-14 rules out a press |
| Volume for ground release and links | 15 | in3 | THR-EDP-03 Rev F, section 6 |
| Largest leg angle from riser | 35 | deg | THR-EDP-03 Rev F, section 8 |
| Riser top past aftmost structure, at least | 24 | in | THR-EDP-03 Rev F, section 8 |
| Standard atmosphere, THR-EDP-03 Rev F, section 2 |   |   |   |
| Density at 0 ft | 0.0024 | slug/ft3 | THR-EDP-03 Rev F, section 2 |
| Density at 2,500 ft | 0.0022 | slug/ft3 | THR-EDP-03 Rev F, section 2 |
| Density at 5,000 ft | 0.002 | slug/ft3 | THR-EDP-03 Rev F, section 2 |
| Density at 7,500 ft | 0.0019 | slug/ft3 | THR-EDP-03 Rev F, section 2 |
| Density at 10,000 ft | 0.0018 | slug/ft3 | THR-EDP-03 Rev F, section 2 |

**Sheet: MassProps**

| Aircraft weights and CG |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from ORA-5510-MP Rev B, sheets Items and Loadings. Totals recomputed here. |   |   |   |   |   |   |
| Item | Description | Weight, lb | FS, in | WL, in | Moment FS | Moment WL |
| E01 | Fuselage pod structure | 14.2 | 43 | 7 | 610.6 | 99.4 |
| E02 | Wing and carry-through | 19.6 | 51.5 | 11.2 | 1009.4 | 219.52 |
| E03 | Tail booms and ruddervators | 8.7 | 94 | 11.5 | 817.8 | 100.05 |
| E04 | Engine, propeller, muffler, mount | 13.9 | 73.5 | 8 | 1021.65 | 111.2 |
| E05 | Fuel system, dry | 2.3 | 47 | 7 | 108.1 | 16.1 |
| E06 | Avionics bay and datalink | 6.8 | 24 | 7 | 163.2 | 47.6 |
| E07 | Batteries | 5.6 | 14 | 5 | 78.4 | 28 |
| E08 | Wiring and connectors | 3.9 | 40 | 7 | 156 | 27.3 |
| E09 | Servos and linkages | 2.6 | 66 | 12 | 171.6 | 31.2 |
| E10 | Landing skid and launch fittings | 3.1 | 48 | 0.5 | 148.8 | 1.55 |
| E11 | Recovery system allowance | 8.5 | 62 | 10 | 527 | 85 |
|   | Empty weight | 89.2 | 53.9524 | 8.5978 | 4812.55 | 766.92 |
| P01 | Mapping camera payload | 10.2 | 17 | 5 | 173.4 | 51 |
| P02 | EO/IR turret and relay payload (turret retracted) | 14.9 | 17.5 | 4.5 | 260.75 | 67.05 |
| P03 | Training ballast plate | 8 | 17 | 5 | 136 | 40 |
| F01 | Fuel, full, 3.7 gal | 22.3 | 48 | 7 | 1070.4 | 156.1 |
| F02 | Fuel, reserve, 0.5 gal | 3 | 48 | 5 | 144 | 15 |
| Loading | Description | Weight, lb | CG FS, in | CG WL, in |   |   |
| L1 | Mapping, launch | 121.7 | 49.7646 | 8.0035 |   |   |
| L2 | Mapping, end of flight | 102.4 | 50.0972 | 8.134 |   |   |
| L3 | EO/IR relay, launch | 126.4 | 48.6052 | 7.8328 |   |   |
| L4 | EO/IR relay, end of flight | 107.1 | 48.7143 | 7.9269 |   |   |
| L5 | Training, launch | 119.5 | 50.3678 | 8.0587 |   |   |
| L6 | Training, end of flight | 100.2 | 50.8239 | 8.2028 |   |   |
|   | Heaviest recovery weight | 126.4 |   |   |   |   |
|   | Lightest recovery weight | 100.2 |   |   |   |   |
| The weights include the 8.5 lb, FS 62, WL 10 recovery allowance (item E11). The system as designed is lighter, so sizing on these totals is slightly conservative. |   |   |   |   |   |   |
| The CG symbol printed on ORA-5510 sheet 1 (FS 49.5, WL 8.2) is illustrative. That drawing refers to ORA-5510-MP, which is what is used here. |   |   |   |   |   |   |

**Sheet: Components**

| Component data used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from THR\_component\_data\_2026-10.xlsx. Copied values only; nothing added. Stock quantities left out. |   |   |   |   |   |   |   |   |   |   |   |
| Canopies (coefficients referred to S0) |   |   |   |   |   |   |   |   |   |   |   |
| Type | Test basis | CD0 | Cx | n | Osc +/- deg | Ls / D0 | Dp / D0 | hp / D0 | Constr. factor | Largest built, ft | Remarks |
| Flat circular | TR-19-04, TR-22-07 | 0.76 | 1.7 | 8 | 25 | 1 | 0.67 | 0.28 | 1.15 | 28 |   |
| Conical, 25 deg | TR-21-02 | 0.82 | 1.8 | 8 | 20 | 1 | 0.7 | 0.28 | 1.16 | 24 |   |
| Ext. skirt, 10% flat | TR-20-11, H (Cx) | 0.8 | 1.4 | 10 | 12 | 1 | 0.66 | 0.29 | 1.18 | 26 |   |
| Ringslot | TR-18-03, H (n) | 0.6 | 1.05 | 14 | 8 | 1 | 0.67 | 0.28 | 1.3 | 30 |   |
| Cross | TR-23-05, TR-25-01 | 0.7 | 1.2 | 11.7 | 3 | 1.1 | 0.7 | 0.26 | 1.2 | 28 | W = 0.30 L |
| Cloth |   |   |   |   |   |   |   |   |   |   |   |
| THR PN | Cloth | oz/yd2 | Use limit, psf | Grab, lb/in | Colors |   |   |   |   |   |   |
| F-07 | Nylon ripstop, 20 denier, silicone | 0.7 | 0.75 | 22 | White, gray |   |   |   |   |   |   |
| F-11 | Nylon ripstop, 30 denier, low porosity | 1.1 | 4 | 42 | Orange, white, black |   |   |   |   |   |   |
| F-16 | Nylon ripstop, 40 denier | 1.6 | 7.5 | 60 | Orange, OD |   |   |   |   |   |   |
| F-22 | Nylon, 70 denier twill | 2.2 | 14 | 90 | OD |   |   |   |   |   |   |
| Suspension line |   |   |   |   |   |   |   |   |   |   |   |
| THR PN | Material | Strength, lb | lb / 100 ft | Remarks |   |   |   |   |   |   |   |
| SL-250 | HMPE braid | 250 | 0.075 |   | Selection runs down the first three rows. SL-150 is barred at this canopy size by its remark. |   |   |   |   |   |   |
| SL-400 | HMPE braid | 400 | 0.11 |   |   |   |   |   |   |   |   |
| SL-600 | HMPE braid | 600 | 0.17 |   |   |   |   |   |   |   |   |
| SL-150 | HMPE braid | 150 | 0.045 | D0 under 12 ft only |   |   |   |   |   |   |   |
| SL-550N | Nylon, Type III | 550 | 0.45 | Heavier |   |   |   |   |   |   |   |
| Webbing (aramid) |   |   |   |   |   |   |   |   |   |   |   |
| THR PN | Width | Strength, lb | lb / 100 ft | Fits channel |   |   |   |   |   |   |   |
| WB-15 | 9/16 in | 1500 | 1.3 | Yes, flat |   |   |   |   |   |   |   |
| WB-25 | 3/4 in | 2500 | 2.2 | Yes, flat |   |   |   |   |   |   |   |
| WB-40 | 1 in | 4000 | 3.4 | No |   |   |   |   |   |   |   |
| WB-60 | 1-3/4 in | 6000 | 5.3 | No |   |   |   |   |   |   |   |
| Hardware |   |   |   |   |   |   |   |   |   |   |   |
| THR PN | Description | Weight, lb | Rating | Unit | Remarks |   |   |   |   |   |   |
| GR-15 | Ground release, electromechanical, 2.8 x 1.6 x 1.3 | 0.3 | 1500 | lb limit | Under 60 lb to open |   |   |   |   |   |   |
| GR-35 | Ground release, electromechanical, 3.6 x 2.1 x 1.6 | 0.62 | 3500 | lb limit | As GR-15 |   |   |   |   |   |   |
| CL-6 | Soft link, for 6 lines | 0.015 | 1400 | lb |   |   |   |   |   |   |   |
| CL-P | Harness end sleeve and pin, 5/16 | 0.04 | 2000 | lb | One per fitting |   |   |   |   |   |   |
| DB-S | Deployment bag, small (textile) | 0.22 | 350 | in3 |   |   |   |   |   |   |   |
| DB-M | Deployment bag, medium (textile) | 0.3 | 650 | in3 |   |   |   |   |   |   |   |
| AS-36 | Abrasion sleeve, 36 in (textile) | 0.05 |   |   | Lower riser, pusher |   |   |   |   |   |   |
| CGE-2 | Cold-gas pack ejector, 8.5 x 8.0 x 1.7 | 1.05 | 4 | lb pack | Reaction 310 lb |   |   |   |   |   |   |
| CGE-3 | Cold-gas pack ejector, 9.0 x 8.5 x 2.0 | 1.3 | 7 | lb pack | Reaction 440 lb |   |   |   |   |   |   |
| CGE-4 | Cold-gas pack ejector, 10.5 x 9.0 x 2.6 | 2.15 | 11 | lb pack | Reaction 690 lb |   |   |   |   |   |   |

**Sheet: CanopyComparison**

| All canopy types we build, sized to the same requirement |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EDP-03 sections 2 to 7. Every type gets the lightest stock parts that carry its own opening load. |   |   |   |   |   |   |
| Quantity | Flat circular | Conical, 25 deg | Ext. skirt, 10% flat | Ringslot | Cross | Method |
| Size |   |   |   |   |   |   |
| CD0 | 0.76 | 0.82 | 0.8 | 0.6 | 0.7 | Component data |
| CD0S0 required, ft2 | 324.023 | 324.023 | 324.023 | 324.023 | 324.023 | EDP-03 section 2, heaviest loading |
| S0 required, ft2 | 426.347 | 395.151 | 405.029 | 540.039 | 462.891 |   |
| D0, or arm length L for the cross, ft | 23.5 | 22.5 | 23 | 26.5 | 30.5 | Rounded up to the next 0.5 ft |
| S0, ft2 | 433.736 | 397.608 | 415.476 | 551.546 | 474.428 |   |
| Nominal diameter D0, ft | 23.5 | 22.5 | 23 | 26.5 | 24.5776 |   |
| Largest built, D0 ft | 28 | 24 | 26 | 30 | 28 |   |
| CD0S0, ft2 | 329.639 | 326.038 | 332.38 | 330.928 | 332.099 |   |
| Rate of descent at 5,000 ft, ft/s | 19.351 | 19.4576 | 19.2711 | 19.3133 | 19.2792 | Rounded canopy, without the 1.05 |
| Average oscillation, +/- deg | 25 | 20 | 12 | 8 | 3 |   |
| Opening load at 85 KEAS |   |   |   |   |   |   |
| Fill constant n | 8 | 8 | 10 | 14 | 11.7 |   |
| Cx | 1.7 | 1.8 | 1.4 | 1.05 | 1.2 |   |
| q at line stretch, psf | 24.4613 | 24.4613 | 24.4613 | 24.4613 | 24.4613 | Same q at every altitude (KEAS) |
| A, sea level | 0.0533 | 0.0563 | 0.0432 | 0.0269 | 0.0346 | EDP-03 section 4 |
| tau, sea level | 0.4309 | 0.4388 | 0.4018 | 0.3431 | 0.3731 |   |
| X1, sea level | 0.0825 | 0.0856 | 0.0717 | 0.0523 | 0.0619 |   |
| Opening load, sea level, lb | 1131.21 | 1228.47 | 816.659 | 444.669 | 602.984 |   |
| A, 10,000 ft | 0.0722 | 0.0762 | 0.0585 | 0.0364 | 0.0469 | EDP-03 section 4 |
| tau, 10,000 ft | 0.4767 | 0.4854 | 0.4445 | 0.3795 | 0.4127 |   |
| X1, 10,000 ft | 0.101 | 0.1047 | 0.0878 | 0.064 | 0.0757 |   |
| Opening load, 10,000 ft, lb | 1384.24 | 1503.27 | 999.333 | 544.135 | 737.863 |   |
| Opening load carried forward, lb | 1384.24 | 1503.27 | 999.333 | 544.135 | 737.863 | Larger of the two; 10,000 ft governs |
| Parts needed to carry that load |   |   |   |   |   |   |
| Cloth load, psf (F-11 use limit 4.0) | 3.1914 | 3.7808 | 2.4053 | 0.9866 | 1.5553 | F-11 for all: only cloth in both orange and white. F-07 is not stocked in orange |
| Suspension lines | 24 | 24 | 24 | 28 | 24 | Component data, line count rule |
| Line length, ft | 23.5 | 22.5 | 23 | 26.5 | 27.0354 |   |
| Line strength needed, lb | 118.132 | 129.038 | 85.1243 | 39.8029 | 62.5836 |   |
| Line selected | SL-250 | SL-250 | SL-250 | SL-250 | SL-250 |   |
| Riser strength needed, lb | 2875.85 | 3123.13 | 2076.18 | 1130.47 | 1532.96 |   |
| Riser selected | WB-40 | WB-40 | WB-25 | WB-15 | WB-25 |   |
| Harness leg strength needed, lb | 1872.84 | 2033.87 | 1352.07 | 736.197 | 998.304 | Same harness geometry for every type |
| Harness leg selected | WB-25 | WB-25 | WB-15 | WB-15 | WB-15 |   |
| Ground release selected | GR-35 | GR-35 | GR-15 | GR-15 | GR-15 |   |
| Weight and pack volume |   |   |   |   |   |   |
| Canopy, lb | 3.8103 | 3.5232 | 3.7451 | 5.4772 | 4.3489 |   |
| Lines, lb | 0.459 | 0.441 | 0.45 | 0.5985 | 0.5226 |   |
| Riser, lb | 0.2437 | 0.2437 | 0.1577 | 0.0932 | 0.1577 |   |
| Harness legs, lb | 0.3997 | 0.3997 | 0.2362 | 0.2362 | 0.2362 |   |
| Sleeve and bag, lb | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | DB-S to 350 in3, DB-M to 650 in3 |
| Textiles with growth, lb | 5.6836 | 5.3542 | 5.334 | 7.2954 | 6.0646 | 8 % growth |
| Pack on the ejector, lb | 6.384 | 6.0546 | 5.7048 | 7.6765 | 6.4354 | Textiles, release and links, with growth. Links taken as lines / 6 |
| Ejector of sufficient capacity | CGE-3 | CGE-3 | CGE-3 | CGE-4 | CGE-3 | CGE-4 pushes 690 lb on a 600 lb floor, so it cannot be used |
| System weight with growth, lb | 7.8878 | 7.5584 | 7.2086 | 10.0558 | 7.9392 | 3 % growth on hardware |
| Pack volume, hand folded, in3 | 461.42 | 435.547 | 433.961 | 588.02 | 491.348 | 22 lb/ft3, with growth, plus 15 in3 |
| Space above ejector inside clearances, in3 | 543.375 | 543.375 | 543.375 | 481.275 | 543.375 |   |
| Height loss at 42 KEAS |   |   |   |   |   |   |
| Sea level, ft | 86.3737 | 82.3888 | 108.921 | 191.115 | 141.502 |   |
| 10,000 ft, ft | 76.818 | 73.1871 | 97.3957 | 173.442 | 127.397 |   |
| Verdict |   |   |   |   |   |   |
| Size within largest built | ok | ok | ok | ok | ok |   |
| R-02 rate of descent | ok | ok | ok | ok | ok |   |
| R-04 full by 50 ft from 250 ft | ok | ok | ok | ok | ok |   |
| R-06 opening load, 900 lb | FAILS | FAILS | FAILS | ok | ok |   |
| R-07 oscillation, 15 deg | FAILS | FAILS | ok | ok | ok |   |
| R-10 weight, 8.5 lb | ok | ok | ok | FAILS | ok |   |

… (4 more rows in the original file)

**Sheet: Deployment**

| Deployment device and ground release selection |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| R-05, R-12, R-15, R-16, email of 2026-12-08 item 3, EDP-03 sections 5 and 6. |   |   |   |   |   |   |   |   |   |
| THR PN | Description | Pack rating, lb | Pack weight, lb | Reaction, lb | Current, A | Temp low, F | Temp high, F | Result | Reason |
| SPC-24 | Spring pilot chute, servo latch | 8 | 6.4354 | n/a | 1 | -40 | 140 | Rejected | Needs 35 KEAS or more over the bay. R-05: extraction may not rely on airflow. |
| CGE-2 | Cold-gas pack ejector | 4 | 6.4354 | 310 | 1.8 | -30 | 130 | Rejected | Pack is heavier than its 4.0 lb rating. |
| CGE-3 | Cold-gas pack ejector | 7 | 6.4354 | 440 | 1.8 | -30 | 130 | SELECTED | Carries the pack; 440 lb total, 110 lb per insert (600 lb total allowed, inserts rated 300 lb each). Bolts to the 7.50 x 7.00 inserts. |
| CGE-4 | Cold-gas pack ejector | 11 | 6.4354 | 690 | 2.4 | -30 | 130 | Rejected | Reaction of 690 lb is over the 600 lb the floor will take. Also heavier than needed. |
| PM-3 | Pyrotechnic mortar, 3 in | 5 | 6.4354 | not given | 4 | -65 | 165 | Rejected | Energetic device, barred by R-12; 4.0 A is over the 3 A at J14 and the pack is over its rating. |
| Ground release |   |   |   |   |   |   |   |   |   |
| THR PN | Description | Rated limit, lb | 1.5 x Fx, lb | Weight, lb | Current, A | Temp low, F | Temp high, F | Result | Reason |
| GR-15 | Electromechanical | 1500 | 1106.79 | 0.3 | 1.1 | -40 | 140 | SELECTED | Lightest that carries 1.5 x opening load. |
| GR-35 | Electromechanical | 3500 | 1106.79 | 0.62 | 1.6 | -40 | 140 | Not needed | Twice the weight; same 60 lb opening limit as GR-15. |
| GR-15P | Pyrotechnic | 1500 | 1106.79 | 0.22 | 3.5 | -65 | 165 | Rejected | Energetic device, barred by R-12; 3.5 A is over the 3 A at J14. |
| R-13: releasing in wind (open item, see Notes) |   |   |   |   |   |   |   |   |   |
|   | Riser load at which GR-15 will open | 60 | lb | Component data: needs under 60 lb to open |   |   |   |   |   |
|   | Canopy drag held in 20 kt wind | 449.748 | lb | Canopy full, aircraft held fast, sea level |   |   |   |   |   |
|   | Wind that gives 60 lb, same case | 7.305 | kt |   |   |   |   |   |   |
|   | Lightest recovery weight | 100.2 | lb | Riser load stays above 60 lb in flight, so the release cannot open while the aircraft hangs on it |   |   |   |   |   |
| R-16: current at J14 |   |   |   |   |   |   |   |   |   |
|   | Ejector | 1.8 | A | At command |   |   |   |   |   |
|   | Ground release | 1.1 | A | After touchdown |   |   |   |   |   |
|   | Both together | 2.9 | A | They do not act together; shown as the worst case |   |   |   |   |   |

**Sheet: LoadStrength**

| Chosen system: opening load and strength |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cross canopy, L 30.5 ft. EDP-03 sections 2, 4 and 5. |   |   |   |   |   |   |
| Item | Value | Unit | Formula or source |   |   |   |
| Canopy |   |   |   |   |   |   |
| Heaviest recovery weight | 126.4 | lb | Loading L3, EO/IR relay at launch |   |   |   |
| CD0S0 required | 324.023 | ft2 | 1.05 x 2W / (rho V^2) at 5,000 ft |   |   |   |
| Arm length L | 30.5 | ft | Rounded up to the next 0.5 ft |   |   |   |
| Arm width | 9.15 | ft | 0.30 L |   |   |   |
| S0 | 474.428 | ft2 | 0.51 L^2 |   |   |   |
| D0 | 24.5776 | ft | Largest cross built: 28 ft |   |   |   |
| CD0S0 | 332.099 | ft2 | CD0 0.70 |   |   |   |
| Rate of descent at 5,000 ft, heaviest | 19.2792 | ft/s | Without the 1.05 |   |   |   |
| Rate of descent at 5,000 ft, lightest | 17.1652 | ft/s | Loading L6, for information |   |   |   |
| Suspension line length Ls | 27.0417 | ft | 1.1 D0, taken up to the next 0.5 in |   |   |   |
| Inflated diameter Dp | 17.2043 | ft | 0.70 D0 |   |   |   |
| Inflated height hp | 6.3902 | ft | 0.26 D0 |   |   |   |
| Opening load, 85 KEAS (Pflanz form, EDP-03 section 4) |   |   |   |   |   |   |
| q at line stretch | 24.4613 | psf |   |   |   |   |
| A, sea level | 0.0346 | - | 2W / (rho g CD0S0 n D0) |   |   |   |
| tau, sea level | 0.3731 | - |   |   |   |   |
| X1, sea level | 0.0619 | - |   |   |   |   |
| Opening load, sea level | 602.984 | lb | q CD0S0 Cx X1 |   |   |   |
| A, 10,000 ft | 0.0469 | - | 2W / (rho g CD0S0 n D0) |   |   |   |
| tau, 10,000 ft | 0.4127 | - |   |   |   |   |
| X1, 10,000 ft | 0.0757 | - |   |   |   |   |
| Opening load, 10,000 ft | 737.863 | lb | q CD0S0 Cx X1 |   |   |   |
| Opening load, governing | 737.863 | lb | 10,000 ft governs: thinner air slows the aircraft less during fill |   |   |   |
| Margin to the 900 lb limit | 162.137 | lb | R-06 |   |   |   |
| Check against CanopyComparison | agrees |   | Same calculation done twice |   |   |   |
| Strength, EDP-03 section 5 |   |   |   |   |   |   |
| Part | Limit load, lb | Required, lb | Part selected, and why | Rated, lb | Margin | Ok? |
| Suspension line (24) | 32.4288 | 62.5819 | SL-250. SL-150 is strong enough but limited to D0 under 12 ft | 250 | 2.9948 | ok |
| Riser (1) | 737.863 | 1532.96 | WB-25, 3/4 in. WB-15 (1,500 lb) falls just short | 2500 | 0.6308 | ok |
| Harness leg (4), two carrying | 436.834 | 998.304 | WB-15, 9/16 in. Lies flat in the 0.40 in channel | 1500 | 0.5025 | ok |
| Ground release (1) | 737.863 | 1106.79 | GR-15 | 1500 | 0.3553 | ok |
| Line link (4) | 184.466 | 276.699 | CL-6, one per arm end | 1400 | 4.0597 | ok |
| Harness end pin (4) | 436.834 | 655.251 | CL-P, 5/16 pin, matches the ORA clevis | 2000 | 2.0523 | ok |
| Cloth, psf | 1.5553 | 1.5553 | F-11, 1.1 oz ripstop. Orange and white both in stock | 4 | 1.5719 | ok |
| Margin = rated / required - 1. Required already contains the design factor. Cloth is checked against its use limit with no further factor, as EDP-03 directs. |   |   |   |   |   |   |

**Sheet: WeightPack**

| Chosen system: weight, pack volume and bay fit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EDP-03 section 6; ORA-5510 Rev B sheet 2. |   |   |   |   |   |   |   |
| Item | Part | Quantity | Unit | Unit weight | Weight, lb | With growth, lb | Class |
| 1 | Cross canopy, F-11 cloth, L 30.5 ft | 52.7142 | yd2 | 0.0825 | 4.3489 | 4.6968 | Textile |
| 2 | Suspension lines, SL-250, 24 at Ls + 2 ft | 697 | ft | 0.0008 | 0.5228 | 0.5646 | Textile |
| 3 | Riser, WB-25, 74 in + 12 in for ends | 7.1667 | ft | 0.022 | 0.1577 | 0.1703 | Textile |
| 4 | Harness, forward legs (2), WB-15, 40.0 in + 12 in each | 8.6667 | ft | 0.013 | 0.1127 | 0.1217 | Textile |
| 5 | Harness, aft legs (2), WB-15, 45.0 in + 12 in each | 9.5 | ft | 0.013 | 0.1235 | 0.1334 | Textile |
| 6 | Abrasion sleeve, AS-36 | 1 | ea | 0.05 | 0.05 | 0.054 | Textile |
| 7 | Deployment bag, DB-M | 1 | ea | 0.3 | 0.3 | 0.324 | Textile |
| 8 | Cold-gas pack ejector, CGE-3 | 1 | ea | 1.3 | 1.3 | 1.339 | Hardware |
| 9 | Ground release, GR-15 | 1 | ea | 0.3 | 0.3 | 0.309 | Hardware |
| 10 | Soft link, CL-6 | 4 | ea | 0.015 | 0.06 | 0.0618 | Hardware |
| 11 | Harness end sleeve and pin, CL-P | 4 | ea | 0.04 | 0.16 | 0.1648 | Hardware |
|   | Textiles |   |   |   | 5.6155 | 6.0647 |   |
|   | Hardware |   |   |   | 1.82 | 1.8746 |   |
|   | System weight |   |   |   | 7.4355 | 7.9393 |   |
|   | Pack on the ejector: textiles, release and links |   |   |   |   | 6.4355 |   |
|   | CGE-3 capacity |   |   |   |   | 7 |   |
|   | Check against CanopyComparison |   |   |   |   | agrees |   |
| Pack volume and bay fit |   |   |   |   |   |   |   |
|   | Textiles with growth at 22 lb/ft3 | 476.358 | in3 | Whole harness counted in the pack |   |   |   |
|   | Pack volume needed | 491.358 | in3 | Plus 15 in3 for release and links |   |   |   |
|   | Ejector height | 2 | in | CGE-3: 9.0 x 8.5 x 2.0 |   |   |   |
|   | Pack, forward face | 57.25 | FS | Chosen: clear of J14 in plan |   |   |   |
|   | Pack, aft face | 67.75 | FS | Chosen |   |   |   |
|   | Pack width, centered on BL 0 | 9 | in | Chosen |   |   |   |
|   | Pack bottom | 8.5 | WL | On the ejector plate |   |   |   |
|   | Pack height | 5.2 | in | Volume needed over plan area, up to the next 0.05 in |   |   |   |
|   | Pack top | 13.7 | WL |   |   |   |   |
|   | Pack block volume | 491.4 | in3 |   |   |   |   |
|   | Clearance, forward wall | 1.25 | in | At least 0.25 |   |   |   |
|   | Clearance, aft wall | 0.25 | in | At least 0.25 |   |   |   |
|   | Clearance, each side wall | 0.25 | in | At least 0.25 |   |   |   |
|   | Clearance, lid | 0.3 | in | At least 0.25 |   |   |   |
|   | Clearance, J14 in plan | 0.3 | in | ORA-5510 gives no height for J14, so the pack stays clear of it in plan |   |   |   |
|   | Least clearance, walls and lid | 0.25 | in | R-11 |   |   |   |
|   | Largest pack the bay would take | 543.375 | in3 | Ignoring J14 |   |   |   |
|   | Largest pack clear of J14, this plan | 496.125 | in3 | Pack at full height; little spare |   |   |   |
|   | Pack density at this block | 21.9981 | lb/ft3 | Hand folding gives 22 (R-14, no press) |   |   |   |
|   | Pack center aft of ejector center | 0.5 | in | Small off-center push; confirm in ejection test |   |   |   |

**Sheet: HeightLoss**

| Height loss from command to full inflation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EDP-03 section 7. Point mass, level flight at command, no lift, no aircraft drag. Live step integration below the results table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | KEAS | Altitude, ft | TAS at cmd, ft/s | Fill time, s | Time full, s | Height lost, ft | Height left, ft | Speed full, ft/s | LS speed, ft/s | LS height, ft | Limit, ft | Ok? |   |   |   |
| Cross | 42 | 0 | 70.8876 | 4.0565 | 4.6565 | 141.502 | 108.498 | 19.3753 | 73.4691 | 5.7913 | 200 | ok |   |   |   |
| Cross | 42 | 10000 | 82.4751 | 3.4866 | 4.0866 | 127.397 | 122.603 | 23.1821 | 84.7042 | 5.7913 | 200 | ok |   |   |   |
| Cross | 85 | 0 | 143.463 | 2.0044 | 2.6044 | 55.7794 | 194.221 | 20.5635 | 144.756 | 5.7913 | 200 | ok |   |   |   |
| Cross | 85 | 10000 | 166.914 | 1.7228 | 2.3228 | 49.0067 | 200.993 | 25.9268 | 168.026 | 5.7913 | 200 | ok |   |   |   |
| Flat circular | 42 | 0 | 70.8876 | 2.6521 | 3.2521 | 86.3737 | 163.626 | 20.3006 | 73.4691 | 5.7913 | 200 | ok |   |   |   |
| Flat circular | 42 | 10000 | 82.4751 | 2.2795 | 2.8795 | 76.818 | 173.182 | 24.5934 | 84.7042 | 5.7913 | 200 | ok |   |   |   |
| Conical, 25 deg | 42 | 0 | 70.8876 | 2.5392 | 3.1392 | 82.3888 | 167.611 | 20.5362 | 73.4691 | 5.7913 | 200 | ok |   |   |   |
| Conical, 25 deg | 42 | 10000 | 82.4751 | 2.1825 | 2.7825 | 73.1871 | 176.813 | 24.9447 | 84.7042 | 5.7913 | 200 | ok |   |   |   |
| Ext. skirt, 10% flat | 42 | 0 | 70.8876 | 3.2446 | 3.8446 | 108.921 | 141.079 | 19.7692 | 73.4691 | 5.7913 | 200 | ok |   |   |   |
| Ext. skirt, 10% flat | 42 | 10000 | 82.4751 | 2.7887 | 3.3887 | 97.3957 | 152.604 | 23.764 | 84.7042 | 5.7913 | 200 | ok |   |   |   |
| Ringslot | 42 | 0 | 70.8876 | 5.2336 | 5.8336 | 191.115 | 58.8853 | 19.0401 | 73.4691 | 5.7913 | 200 | ok |   |   |   |
| Ringslot | 42 | 10000 | 82.4751 | 4.4983 | 5.0983 | 173.442 | 76.5583 | 22.675 | 84.7042 | 5.7913 | 200 | ok |   |   |   |
|   |   |   |   |   | Largest loss, cross, ft | 141.502 |   |   |   |   |   |   |   |   |   |
| LS = line stretch, 0.6 s after command (CGE-3). Free fall to line stretch; then CD0S0 grows as (t / tf)^2 until full. Level-flight speed is held to line stretch, per EDP-03. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scheme: steps of 0.05 s to line stretch, then 120 equal steps to the end of fill (0.044 s or less). Drag taken at mid-step. Yellow row = line stretch, green row = full inflation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cross canopy: height lost at other speeds and altitudes, ft. Pasted results, not live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Independent check by fourth-order Runge-Kutta with 4,000 fill steps. Agrees with the live sheet within 0.3 ft. Loss falls as speed rises, so 42 KEAS at sea level governs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Altitude, ft | 42 KEAS | 48 KEAS | 55 KEAS | 65 KEAS | 75 KEAS | 85 KEAS |   |   |   |   |   |   |   |   |   |
| 0 | 141.8 | 119.5 | 100.1 | 80.2 | 66.2 | 56 |   |   |   |   |   |   |   |   |   |
| 2500 | 138.4 | 116.5 | 97.4 | 77.9 | 64.2 | 54.3 |   |   |   |   |   |   |   |   |   |
| 5000 | 134.9 | 113.3 | 94.6 | 75.5 | 62.2 | 52.5 |   |   |   |   |   |   |   |   |   |
| 7500 | 131.3 | 110.1 | 91.7 | 73.1 | 60.2 | 50.8 |   |   |   |   |   |   |   |   |   |
| 10000 | 127.7 | 106.9 | 88.9 | 70.7 | 58.2 | 49.2 |   |   |   |   |   |   |   |   |   |
| 0, lightest 100.2 lb | 131.9 | 111.4 | 93.6 | 75.2 | 62.3 | 52.8 |   |   |   |   |   |   |   |   |   |
| Step tables. Cross canopy in columns A to AD; the other types, for the comparison, to the right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cross, 42 KEAS, 0 ft |   |   |   |   |   |   |   | Cross, 42 KEAS, 10,000 ft |   |   |   |   |   | Cross, 85 KEAS, 0 ft |   |
| v0, ft/s | 70.8876 |   |   |   |   |   |   | v0, ft/s | 82.4751 |   |   |   |   | v0, ft/s | 143.463 |
| fill time, s | 4.0565 |   |   |   |   |   |   | fill time, s | 3.4866 |   |   |   |   | fill time, s | 2.0044 |
| CD0S0, ft2 | 332.099 |   |   |   |   |   |   | CD0S0, ft2 | 332.099 |   |   |   |   | CD0S0, ft2 | 332.099 |
| rho | 0.0024 |   |   |   |   |   |   | rho | 0.0018 |   |   |   |   | rho | 0.0024 |
| mass, slug | 3.9286 |   |   |   |   |   |   | mass, slug | 3.9286 |   |   |   |   | mass, slug | 3.9286 |
| fill step, s | 0.0338 |   |   |   |   |   |   | fill step, s | 0.0291 |   |   |   |   | fill step, s | 0.0167 |
| t, s | CDS, ft2 | vx, ft/s | vz, ft/s | speed | height lost |   |   | t, s | CDS, ft2 | vx, ft/s | vz, ft/s | speed | height lost | t, s | CDS, ft2 |
| 0 | 0 | 70.8876 | 0 | 70.8876 | 0 |   |   | 0 | 0 | 82.4751 | 0 | 82.4751 | 0 | 0 | 0 |
| 0.05 | 0 | 70.8876 | 1.6087 | 70.9059 | 0.0402 |   |   | 0.05 | 0 | 82.4751 | 1.6087 | 82.4907 | 0.0402 | 0.05 | 0 |
| 0.1 | 0 | 70.8876 | 3.2174 | 70.9606 | 0.1609 |   |   | 0.1 | 0 | 82.4751 | 3.2174 | 82.5378 | 0.1609 | 0.1 | 0 |
| 0.15 | 0 | 70.8876 | 4.8261 | 71.0517 | 0.362 |   |   | 0.15 | 0 | 82.4751 | 4.8261 | 82.6161 | 0.362 | 0.15 | 0 |
| 0.2 | 0 | 70.8876 | 6.4348 | 71.1791 | 0.6435 |   |   | 0.2 | 0 | 82.4751 | 6.4348 | 82.7257 | 0.6435 | 0.2 | 0 |
| 0.25 | 0 | 70.8876 | 8.0435 | 71.3425 | 1.0054 |   |   | 0.25 | 0 | 82.4751 | 8.0435 | 82.8664 | 1.0054 | 0.25 | 0 |
| 0.3 | 0 | 70.8876 | 9.6522 | 71.5417 | 1.4478 |   |   | 0.3 | 0 | 82.4751 | 9.6522 | 83.0379 | 1.4478 | 0.3 | 0 |
| 0.35 | 0 | 70.8876 | 11.2609 | 71.7765 | 1.9707 |   |   | 0.35 | 0 | 82.4751 | 11.2609 | 83.2403 | 1.9707 | 0.35 | 0 |
| 0.4 | 0 | 70.8876 | 12.8696 | 72.0464 | 2.5739 |   |   | 0.4 | 0 | 82.4751 | 12.8696 | 83.4731 | 2.5739 | 0.4 | 0 |
| 0.45 | 0 | 70.8876 | 14.4783 | 72.351 | 3.2576 |   |   | 0.45 | 0 | 82.4751 | 14.4783 | 83.7362 | 3.2576 | 0.45 | 0 |
| 0.5 | 0 | 70.8876 | 16.087 | 72.6901 | 4.0217 |   |   | 0.5 | 0 | 82.4751 | 16.087 | 84.0293 | 4.0217 | 0.5 | 0 |
| 0.55 | 0 | 70.8876 | 17.6957 | 73.0629 | 4.8663 |   |   | 0.55 | 0 | 82.4751 | 17.6957 | 84.3521 | 4.8663 | 0.55 | 0 |
| 0.6 | 0 | 70.8876 | 19.3044 | 73.4691 | 5.7913 |   |   | 0.6 | 0 | 82.4751 | 19.3044 | 84.7042 | 5.7913 | 0.6 | 0 |
| 0.6338 | 0.0231 | 70.8873 | 20.3919 | 73.762 | 6.4623 |   |   | 0.6291 | 0.0231 | 82.4748 | 20.2392 | 84.9218 | 6.3658 | 0.6167 | 0.0231 |
| 0.6676 | 0.0922 | 70.8845 | 21.4787 | 74.0672 | 7.17 |   |   | 0.6581 | 0.0922 | 82.4724 | 21.1734 | 85.147 | 6.9674 | 0.6334 | 0.0922 |
| 0.7014 | 0.2076 | 70.8768 | 22.5639 | 74.3818 | 7.9144 |   |   | 0.6872 | 0.2076 | 82.4659 | 22.1064 | 85.3775 | 7.5962 | 0.6501 | 0.2076 |
| 0.7352 | 0.369 | 70.8616 | 23.6464 | 74.7028 | 8.6955 |   |   | 0.7162 | 0.369 | 82.4529 | 23.0376 | 85.6109 | 8.252 | 0.6668 | 0.369 |
| 0.769 | 0.5766 | 70.8363 | 24.7252 | 75.0274 | 9.5131 |   |   | 0.7453 | 0.5766 | 82.4315 | 23.9662 | 85.8449 | 8.9348 | 0.6835 | 0.5766 |
| 0.8028 | 0.8302 | 70.7984 | 25.799 | 75.3525 | 10.367 |   |   | 0.7743 | 0.8302 | 82.3995 | 24.8914 | 86.077 | 9.6446 | 0.7002 | 0.8302 |
| 0.8366 | 1.1301 | 70.7453 | 26.8665 | 75.675 | 11.2572 |   |   | 0.8034 | 1.1301 | 82.3546 | 25.8121 | 86.305 | 10.3812 | 0.7169 | 1.1301 |
| 0.8704 | 1.476 | 70.6743 | 27.9261 | 75.9916 | 12.1833 |   |   | 0.8324 | 1.476 | 82.2948 | 26.7275 | 86.5263 | 11.1445 | 0.7336 | 1.476 |
| 0.9042 | 1.8681 | 70.5829 | 28.9762 | 76.2992 | 13.1451 |   |   | 0.8615 | 1.8681 | 82.2178 | 27.6365 | 86.7384 | 11.9343 | 0.7503 | 1.8681 |
| 0.938 | 2.3062 | 70.4685 | 30.0151 | 76.5944 | 14.1422 |   |   | 0.8906 | 2.3062 | 82.1216 | 28.5378 | 86.9388 | 12.7503 | 0.767 | 2.3062 |
| 0.9718 | 2.7906 | 70.3284 | 31.0409 | 76.874 | 15.1742 |   |   | 0.9196 | 2.7906 | 82.0039 | 29.4304 | 87.1251 | 13.5925 | 0.7837 | 2.7906 |

… (109 more rows and more columns in the original file)

**Sheet: Harness**

| Harness, confluence and pitch attitude |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EDP-03 section 8; R-08, R-09. All positions in ORA FS, WL, BL, inches. |   |   |   |   |   |   |   |
| Chosen dimensions |   |   |   |   |   |   |   |
| Forward leg, pin to confluence | 40 | in | Chosen. To the nearest 0.5 in (EDP-03 section 8) |   |   |   |   |
| Aft leg, pin to confluence | 45 | in | Chosen. To the nearest 0.5 in |   |   |   |   |
| Riser, ground release to line links | 74 | in | Chosen. See aft-pull check below |   |   |   |   |
| Confluence that these leg lengths give |   |   |   |   |   |   |   |
| Forward leg, length projected on BL 0 plane | 39.6863 | in | Both legs of a pair are the same length, so the confluence lies on BL 0 |   |   |   |   |
| Aft leg, length projected on BL 0 plane | 44.7214 | in |   |   |   |   |   |
| Confluence FS | 45.4286 | in | Intersection of the two leg arcs |   |   |   |   |
| Confluence WL | 52.0051 | in |   |   |   |   |   |
| Confluence BL | 0 | in | By symmetry |   |   |   |   |
| Pitch attitude in steady descent, each loading |   |   |   |   |   |   |   |
| Pitch = atan((CG FS - confluence FS) / (confluence WL - CG WL)), nose up positive. The CG hangs directly below the confluence. |   |   |   |   |   |   |   |
| Case A uses the CG as ORA lists it (EDP-03 section 8). Case B is a cross-check: the canopy, lines, riser, harness, release and bag have left the bay, so their weight is taken off the aircraft at the listed allowance position. |   |   |   |   |   |   |   |
| Loading | A: CG FS | A: CG WL | A: pitch, deg | B: CG FS | B: CG WL | B: pitch, deg | Both within R-08 band? |
| L1  Mapping, launch | 49.7646 | 8.0035 | 5.6279 | 49.0183 | 7.8489 | 4.6477 | Yes |
| L2  Mapping, end of flight | 50.0972 | 8.134 | 6.0743 | 49.2243 | 7.9577 | 4.9252 | Yes |
| L3  EO/IR relay, launch | 48.6052 | 7.8328 | 4.1133 | 47.8204 | 7.6744 | 3.0883 | Yes |
| L4  EO/IR relay, end of flight | 48.7143 | 7.9269 | 4.2631 | 47.7858 | 7.7444 | 3.0485 | Yes |
| L5  Training, launch | 50.3678 | 8.0587 | 6.4127 | 49.6444 | 7.9046 | 5.4607 | Yes |
| L6  Training, end of flight | 50.8239 | 8.2028 | 7.0219 | 49.9849 | 8.0276 | 5.9151 | Yes |
| Least nose up |   |   | 4.1133 |   |   | 3.0485 |   |
| Most nose up |   |   | 7.0219 |   |   | 5.9151 |   |
| Case B: supplier weight left in aircraft | 1.5038 | lb | Ejector and four end pins, with growth |   |   |   |   |
| Case B: its FS | 62 | in | Ejector center |   |   |   |   |
| Case B: its WL | 7.5 | in | Ejector mid-height |   |   |   |   |
| Angle between each leg and the riser |   |   |   |   |   |   |   |
| Riser line taken along | Pitch, deg | Forward leg, deg | Aft leg, deg | Larger | Limit, deg | Within limit? |   |
| Aircraft vertical (WL normal) | 0 | 18.1715 | 32.3754 | 32.3754 | 35 | Yes |   |
| Least nose up, case A | 4.1133 | 21.9997 | 28.3631 | 28.3631 | 35 | Yes |   |
| Most nose up, case A | 7.0219 | 24.7597 | 25.5434 | 25.5434 | 35 | Yes |   |
| Least nose up, case B | 3.0485 | 20.9987 | 29.3993 | 29.3993 | 35 | Yes |   |
| Most nose up, case B | 5.9151 | 23.7054 | 26.6143 | 26.6143 | 35 | Yes |   |
| Angle used for strength (largest) | 32.3754 |   |   |   |   |   |   |
| Aft pull: does the top of the riser clear the tail? |   |   |   |   |   |   |   |
| All four legs meet at one point. Pulled straight aft at WL 14, the forward legs come tight first, so they set how far back the confluence can go. |   |   |   |   |   |   |   |
| Riser top must reach | 146 | FS | 24 in past FS 122.00 |   |   |   |   |
| Confluence FS, held by forward legs | 73.6863 | FS | Governs |   |   |   |   |
| Confluence FS, aft legs only | 113.721 | FS | As if the forward legs were not there (a looser reading of EDP-03 section 8) |   |   |   |   |
| Riser needed, forward legs governing | 72.3137 | in | Release body (2.8 in) not counted |   |   |   |   |
| Riser needed, aft legs only | 32.2786 | in |   |   |   |   |   |
| Riser top reaches | 147.686 | FS |   |   |   |   |   |
| Past aftmost structure | 25.6863 | in | At least 24 |   |   |   |   |
| Abrasion sleeve covers | 73.6863 | FS | AS-36 on the lower 36 in of riser; passes the propeller plane at FS 80 |   |   |   |   |
| to | 109.686 | FS |   |   |   |   |   |
| Leg angles in side view |   |   |   |   |   |   |   |
| Forward leg angle from WL plane, side view | 73.2634 | deg | For the drawing |   |   |   |   |
| Aft leg angle from WL plane, side view | 58.1921 | deg |   |   |   |   |   |

**Sheet: Notes**

| Assumptions and open items |   |   |
|---|---|---|
| Open items need an answer before detail design. |   |   |
| No. | Subject | Note |
| OPEN ITEMS |   |   |
| O-1 | Release in wind (R-13) | GR-15 and GR-35 open only with less than 60 lb in the riser. With the canopy full and the aircraft held fast, the riser carries 60 lb in about 7 kt of wind and about 450 lb in 20 kt. The release will therefore work only if it is commanded at touchdown, while the riser is slack. The only other … |
| O-2 | Second command at J14 | ORA-5510 sheet 2, note 3, lists one 28 V command, power and ground. The ejector and the ground release need separate commands. ORA to confirm a second command line. |
| O-3 | Lead to the ground release | The release sits at the confluence, about 4 ft from J14 after deployment, so a lead must run up one harness leg. The component data includes pigtails but gives no lead length. No weight is carried for a longer lead; the R-10 margin must cover it. |
| O-4 | Height of J14 and its mating plug | ORA-5510 shows J14 in plan only. The pack is kept 0.30 in clear of it in plan. If J14 and its plug stay below WL 8.50 the pack could be made longer, centered and lower. |
| O-5 | Temperature range of textiles | The component data gives no range for cloth, line or webbing. R-15 is shown here for the ejector and release only. |
| O-6 | Harness channel as drawn | ORA-5510 calls the channel 0.75 x 0.40, but draws it 1.0 wide on sheet 1 and 0.5 wide on sheet 2. The drawing shows the written size, centered on BL 5.00. WB-15 webbing is 9/16 wide and fits either way once the width is at least 0.75. |
| ASSUMPTIONS |   |   |
| A-1 | Recovery weight | ORA-5510-MP totals are used as listed, with the 8.5 lb allowance in them. |
| A-2 | CG in descent | Pitch is held in band both with the CG as listed and with the pack gone from the bay. The second case lowers every pitch by about 1 deg. All of the harness is counted as gone. |
| A-3 | Riser length | EDP-03 section 8 speaks of the harness pulled aft from the aft fittings. With one confluence the forward legs come tight first, at FS 73.7. The riser is sized to that: 74 in, where the aft legs alone would ask for about 33 in. The longer riser costs 0.08 lb with growth. |
| A-4 | Pack volume | Growth is included in the textile weight used for volume, so the outline given to ORA should not grow. |
| A-5 | Cross canopy lines | Six lines per arm end, evenly spaced, with the outer two at the arm corners. Center square is single cloth, which is what S0 = 0.51 L^2 counts. |
| A-6 | Links on other types | CL-6 count for round canopies in the comparison is taken as lines / 6. It does not affect any verdict. |
| A-7 | Emergency recovery | R-04 applies to level flight and is checked there. Height loss from a stall, spin or dive is not stated here. |
| A-8 | Cross test basis | Largest aircraft flown on the cross to date is 118 lb (TR-25-01). The OR-12 is 126.4 lb, 7 % heavier, with a canopy inside the 28 ft built size. |
