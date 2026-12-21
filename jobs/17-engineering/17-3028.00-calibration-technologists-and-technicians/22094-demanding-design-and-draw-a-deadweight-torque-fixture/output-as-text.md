# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DXF/TF-2641.dxf

[Open the file](output/DXF/TF-2641.dxf) · CAD drawing (DXF), 23 KB

```
Drawing with 26 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## DXF/TF-2642.dxf

[Open the file](output/DXF/TF-2642.dxf) · CAD drawing (DXF), 17 KB

```
Drawing with 13 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## DXF/TF-2643.dxf

[Open the file](output/DXF/TF-2643.dxf) · CAD drawing (DXF), 17 KB

```
Drawing with 13 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## DXF/TF-2644.dxf

[Open the file](output/DXF/TF-2644.dxf) · CAD drawing (DXF), 15 KB

```
Drawing with 1 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## DXF/TF-2646.dxf

[Open the file](output/DXF/TF-2646.dxf) · CAD drawing (DXF), 15 KB

```
Drawing with 2 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## DXF/TF-2647.dxf

[Open the file](output/DXF/TF-2647.dxf) · CAD drawing (DXF), 16 KB

```
Drawing with 5 objects on the layers 0, Defpoints, OUTLINE
Text in the drawing:
```

## TF-2640\_design\_numbers.xlsx

[Open the file](output/TF-2640_design_numbers.xlsx) · Excel workbook, 46 KB

**Sheet: Summary**

| TF-2640 deadweight torque fixture: results |   |   |   |
|---|---|---|---|
| Every number on this sheet is pulled from the sheets behind it. Yellow cells with blue text are inputs. |   |   |   |
| Result | RFX-100 | RFX-500 | Note |
| Transducers covered | 4471, 4472, 4490, 4518 | 4602, 4603, 4655 | RFX-1000 serial 4710 is not. See sheet RFX-1000. |
| Arm on print at 68 °F, in | 24.0115 | 30.0144 | Longer than 24 and 30 to cancel Rockford gravity and air buoyancy |
| Weight at 100 %, lb | 50 | 200 | Own slotted weights only |
| Torque at 100 %, lbf·ft | 100 | 500 | Round at every MP-14 point |
| Datasheet load sum (limit 1.00) | 0.9428 | 0.853 | Fr, Fa and Mb together, beam and hangers included |
| Worst U (k = 2), 20 to 100 %, % of applied | 0.0002 | 0.0002 | MP-14 6.1 allows 0.050 % |
| Meets MP-14 6.1? | YES | YES | By calculation. Release still needs the CMM report (6.2) |
| Stand | Value |   | Note |
| Tipping factor, TF-1187 as it sits, 200 lb one side | 0.6052 |   | Below 1. It would go over |
| With outriggers: load inside the feet, side / front, in | 3.5 / 2.0 |   | Cannot tip under its weights |
| Worst foot load, lb | 231.952 |   | Feet are rated 800 |
| All stock and hardware on hand? | YES |   | Counts of 12/07/2026 |
| Sheets |   |   |   |
| Loading Table | The page to post at the fixture |   |   |
| Arms | Arm lengths and the gravity and buoyancy correction |   |   |
| Table Check | Posted torque against certificate weights |   |   |
| Transducer Loads | Radial, axial and bending load against the datasheet |   |   |
| Stand | Tipping, foot loads, floor |   |   |
| Uncertainty | Budget against MP-14 6.1 |   |   |
| RFX-1000 | Why not, and dates for serial 4710 |   |   |
| Strength | Beam, bearing and joint checks |   |   |
| Stock and Crib | Material and hardware against the count |   |   |
| Weights, Inputs, Assumptions | Certificate data, inputs with sources, what was assumed |   |   |

**Sheet: Loading Table**

| TF-2640 LOADING TABLE |   |   |   |   |   |
|---|---|---|---|---|---|
| Post at the fixture. Read the torque straight across. No corrections, no arithmetic. |   |   |   |   |   |
| RFX-100     use the 24 bores, beam bolted direct |   |   |   |   |   |
| Both hangers stay on. Maximum 50 lb. |   |   |   |   |   |
| Point | TORQUE, lbf·ft | On hanger, lb | Going UP: add to get here | Coming DOWN: take off to get here | Weights for this step |
| 0 | 0 | 0 | - | 5 | hanger empty |
| 0.1 | 10 | 5 | 5 | 5 | SW-14 |
| 0.2 | 20 | 10 | 5 | 10 | SW-15 |
| 0.4 | 40 | 20 | 10 | 10 | SW-10 |
| 0.6 | 60 | 30 | 10 | 10 | SW-11 |
| 0.8 | 80 | 40 | 10 | 10 | SW-12 |
| 1 | 100 | 50 | 10 | - | SW-13 |
| RFX-500     use the 30 bores, with adapter TF-2642 |   |   |   |   |   |
| Both hangers stay on. Maximum 200 lb. |   |   |   |   |   |
| Point | TORQUE, lbf·ft | On hanger, lb | Going UP: add to get here | Coming DOWN: take off to get here | Weights for this step |
| 0 | 0 | 0 | - | 20 | hanger empty |
| 0.1 | 50 | 20 | 20 | 20 | SW-01 |
| 0.2 | 100 | 40 | 20 | 20 + 20 | SW-02 |
| 0.4 | 200 | 80 | 20 + 20 | 20 + 20 | SW-03, 04 |
| 0.6 | 300 | 120 | 20 + 20 | 20 + 20 | SW-05, 06 |
| 0.8 | 400 | 160 | 20 + 20 | 20 + 10 + 10 | SW-07, 08 |
| 1 | 500 | 200 | 20 + 10 + 10 | - | SW-09, 10, 11 |
| RIGHT (east) hanger = clockwise, output positive.     LEFT (west) hanger = counterclockwise, output negative. |   |   |   |   |   |
| Preload to the 100 % line three times in the direction you are about to run, take everything off, zero. Run 3 x CW, then 3 x CCW. |   |   |   |   |   |
| Going up, only add. Coming down, only take off, last on first off. Wait 30 seconds after the load is still, then read. |   |   |   |   |   |
| Turn each weight so its slot faces opposite to the one below. Set weights down gently. |   |   |   |   |   |
| NOT FOR THE RFX-1000. Needs current certificate on the weights and the CMM report for TF-2641 and TF-2642. |   |   |   |   |   |

**Sheet: Arms**

| Arm lengths |   |   |   |
|---|---|---|---|
| The correction for gravity and buoyancy is in the metal, so a nominal weight gives the nominal torque. |   |   |   |
| Step | Value | Unit | How |
| Gravity at sea level, this latitude | 9.8037 | m/s² | GRS67/80 normal gravity formula |
| Gravity at the floor of the annex | 9.803 | m/s² | Free-air correction for elevation |
| Gravity ratio to standard | 0.9996 |   | 1 lb of mass here weighs this many lbf in vacuum |
| Air buoyancy factor | 0.9999 |   | For certified conventional mass, whatever the iron density |
| Force from 1 lb nominal | 0.9995 | lbf | This is why a 24.000 arm would read low |
| Shortfall if ignored | -0.0005 | of torque | MP-14 6.1 allows only 0.050 % for everything together |
| Growth of the beam, CMM temperature to nook | 1 |   | Arm is measured at 68 °F and used at about 71 °F |
| RFX-100 arm needed at 68 °F | 24.0115 | in | Nominal / force factor / growth |
| RFX-500 arm needed at 68 °F | 30.0144 | in |   |
| RFX-100 arm on TF-2641 | 24.0115 | in | Rounded to .0001 |
| RFX-500 arm on TF-2641 | 30.0144 | in |   |
| Print against needed, RFX-100 | 0 |   |   |
| Print against needed, RFX-500 | 0 |   |   |
| Torque per lb, RFX-100 arm at 71 °F | 2 | lbf·ft/lb | 2 lbf·ft per lb, round |
| Torque per lb, RFX-500 arm at 71 °F | 2.5 | lbf·ft/lb | 2.5 lbf·ft per lb, round |
| Why 24 and 30 |   |   |   |
| MP-14 5.3: weights can only be added going up, so each step has to be made from weights still in the cabinet. |   |   |   |
| RFX-100 at 24 in: 5, 10, 20, 30, 40, 50 lb. Uses 5, 5, 10, 10, 10, 10. All on hand. |   |   |   |
| RFX-500 at 30 in: 20, 40, 80, 120, 160, 200 lb. Uses nine 20s and two 10s. All on hand. |   |   |   |
| RFX-500 at 24 in needs 250 lb. We own 236.5 lb of slotted weight. |   |   |   |
| RFX-100 at 30 in needs 4, 8, 16, 24, 32, 40 lb. After 4 lb there is no way to add 4 more from what is left. |   |   |   |

**Sheet: Transducer Loads**

| What each transducer sees at 100 % load |   |   |   |
|---|---|---|---|
| Datasheet rule: Fr/Frmax + Fa/Famax + Mb/Mbmax shall not exceed 1.00, tooling weight included, Fr taken at mid-height. |   |   |   |
| Item | RFX-100 | RFX-500 | How |
| Weights at 100 %, lb | 50 | 200 | Loading table |
| Beam, bearings, two hangers, M8 screws, lb | 8.15 | 8.32 | Inputs |
| Adapter and M12 screws, lb | 0 | 6.05 | RFX-100 bolts direct, no adapter |
| Radial load Fr, lbf | 58.15 | 214.37 | All of it hangs on the live flange (0.05 % weight correction ignored, safe side) |
| Mid-height plane to load line, in | 1.3365 | 2.4165 | Half of H, adapter, then to the bearing center |
| Mid-height plane to adapter center, in | 0 | 1.915 |   |
| Bending moment Mb, lbf·in | 77.7175 | 514.991 | Load x distance from mid-height plane |
| Axial load Fa, lbf | 0 | 0 | Nothing pushes along the axis |
| Fr / Fr max | 0.7269 | 0.5955 |   |
| Fa / Fa max | 0 | 0 |   |
| Mb / Mb max | 0.2159 | 0.2575 |   |
| SUM, must be 1.00 or less | 0.9428 | 0.853 | RFX-100 is the tight one. It set the beam weight. |
| Verdict | OK | OK |   |
| Weight left before the limit, lb | 3.5308 | 36.8869 | Extra weight at the load line that would bring the sum to 1.00 |
| Torque at 100 %, lbf·ft | 100 | 500 | Both hangers on, so the tooling is balanced and only the weights make torque |
| What the same transducer would see with a heavier beam (RFX-100) |   |   |   |
| Beam | Beam weight, lb | Sum | Verdict |
| TF-2641 as drawn | 4.94 | 0.9428 | OK |
| Same bar with no windows or taper (.500 x 4.000 x 62) | 12.09 | 1.0587 | OVER THE LIMIT |
| 1.000 x 6.000 x 74 aluminum, RS-0112 | 43.29 | 1.6418 | OVER THE LIMIT |

**Sheet: Stand**

| Stand, tipping and feet |   |   |   |
|---|---|---|---|
| Nothing is anchored. The outriggers keep every load inside the feet. |   |   |   |
| 1. TF-1187 as it sits today, 200 lb at 30 in on one side |   |   |   |
| Item | Value | Unit | How |
| Half width of base | 11 | in | TF-1187, 22.00 wide |
| Overturning about the base edge | 3802.88 | lbf·in | Load x overhang |
| Holding moment | 2301.42 | lbf·in | Stand and everything on it x half width |
| Factor against tipping | 0.6052 |   | Below 1.0 it goes over |
| 2. With outriggers TF-2647 |   |   |   |
| Item | Value | Unit | How |
| Load line from centerline | 30.0144 | in |   |
| Feet from centerline | 33.5 | in | TF-2647 |
| Load inside the feet by | 3.4856 | in | Positive = cannot tip sideways at any load |
| Front feet ahead of working face | 7 | in | TF-1187 hole, 2.00 from front edge |
| Rear feet behind working face | 13 | in | 20.00 between holes |
| Load line ahead of working face, RFX-500 | 5.0015 | in | Plate, transducer, adapter, beam |
| Load inside the front feet by | 1.9985 | in | Positive = cannot tip forward |
| 3. Foot loads, full 200 lb on one side |   |   |   |
| Item | Weight, lb | x from CL, in | y ahead of working face, in |
| Stand | 176 | 0 | -1.93 |
| Front outrigger | 32.4 | 0 | 7 |
| Rear outrigger | 32.4 | 0 | -13 |
| Mounting plate | 6.25 | 0 | 0.48 |
| RFX-500 | 12.6 | 0 | 2.585 |
| Adapter and screws | 6.05 | 0 | 4.5 |
| Beam and hangers | 8.32 | 0 | 5.0015 |
| Weights | 200 | 30.0144 | 5.0015 |
| Total and center of gravity | 474.02 | 12.6638 | 1.2038 |
| Foot | Load, lb | Rating, lb | How |
| Front share of the load | 0.7102 |   | Lever rule front to back |
| Loaded-side share | 0.689 |   | Lever rule side to side |
| Front, loaded side | 231.952 | 800 | OK, foot stays loaded |
| Front, light side | 104.692 | 800 | OK, foot stays loaded |
| Rear, loaded side | 94.6533 | 800 | OK, foot stays loaded |
| Rear, light side | 42.7222 | 800 | OK, foot stays loaded |
| 4. Outrigger and floor |   |   |   |
| Item | Value | Unit | How |
| Bending in the front tube at the base bolt | 5682.82 | lbf·in | Foot load x 24.5 in |
| Section modulus, 2 x 2 x .250 | 0.9115 | in³ | Square corners |
| Bending stress | 6234.87 | psi | A500 Gr B yields at 46,000 |
| Tube deflection at the foot | 0.043 | in | Cantilever from the base bolt |
| Average floor load, footprint 70 x 22 in | 44.3239 | psf | FAC-0412 allows 150 |
| Pressure under the worst foot | 47.2528 | psi | 2.5 in pad on 5 in slab. No holes. |
| Stand center of gravity (1.93 in behind the face) is calculated from the TF-1187 plate sizes. |   |   |   |

**Sheet: Uncertainty**

| Uncertainty of the applied torque against MP-14 6.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rectangular limits are divided by √3. All lines are ppm of applied torque, 1 standard uncertainty. 500 ppm = 0.05 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Transducer |   | RFX-100 | RFX-100 | RFX-100 | RFX-100 | RFX-100 | RFX-100 | RFX-500 | RFX-500 | RFX-500 | RFX-500 | RFX-500 | RFX-500 |   |
| Point, % of capacity |   | 0.1 | 0.2 | 0.4 | 0.6 | 0.8 | 1 | 0.1 | 0.2 | 0.4 | 0.6 | 0.8 | 1 |   |
| Torque, lbf·in |   | 120 | 240 | 480 | 720 | 960 | 1200 | 600 | 1200 | 2400 | 3600 | 4800 | 6000 |   |
| Weights on hanger, lb | Limit | 5 | 10 | 20 | 30 | 40 | 50 | 20 | 40 | 80 | 120 | 160 | 200 | Basis |
| Tilt and droop (these two only ever lower the torque) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Level error when set, rad | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |   | 1 division of HW-1443, 5 arc min |
| Stand and tube twist at RFX-500 full load, rad | 0.0013 |   |   |   |   |   |   |   |   |   |   |   |   | Tube deflection over the span, scaled with torque |
| Pivot height off the axis, in | 0.005 |   |   |   |   |   |   |   |   |   |   |   |   | TF-2641 note 4 |
| Beam tilt, rad |   | 0.0022 | 0.003 | 0.0046 | 0.0061 | 0.0077 | 0.0092 | 0.0021 | 0.0028 | 0.0041 | 0.0055 | 0.0068 | 0.0082 | Level + transducer wind-up (datasheet stiffness) + stand |
| Pivot drop, in |   | 0.0077 | 0.0105 | 0.016 | 0.0215 | 0.027 | 0.0325 | 0.0194 | 0.0338 | 0.0626 | 0.0914 | 0.1202 | 0.149 | Height error + beam bending |
| Loss of torque, ppm |   | 3.2031 | 5.848 | 13.5233 | 24.3789 | 38.4149 | 55.6313 | 3.7663 | 7.6167 | 19.4481 | 36.7872 | 59.634 | 87.9883 | 1-cos, drop x tilt, and bending foreshortening |
| Standard uncertainties, ppm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm machining tolerance, in | 0.002 | 48.0895 | 48.0895 | 48.0895 | 48.0895 | 48.0895 | 48.0895 | 38.4716 | 38.4716 | 38.4716 | 38.4716 | 38.4716 | 38.4716 | Full print tolerance. The CMM report will be much better (U .0003) |
| Pilot fit, radial play per joint, in | 0.0008 | 18.0336 | 18.0336 | 18.0336 | 18.0336 | 18.0336 | 18.0336 | 20.4026 | 20.4026 | 20.4026 | 20.4026 | 20.4026 | 20.4026 | Worst bore and boss. RFX-500 has two joints, RFX-100 one |
| Pilot runout, in | 0.0003 | 6.0112 | 6.0112 | 6.0112 | 6.0112 | 6.0112 | 6.0112 | 10.7531 | 10.7531 | 10.7531 | 10.7531 | 10.7531 | 10.7531 | Half of TIR. RFX-500 adds adapter TF-2642, .001 position |
| Bearing runout and fit, in | 0.0005 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | Assumed for HW-1104 in its bore |
| Beam temperature, °F from 71 | 5.6 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | 42.3544 | Whole range the logger has seen since October |
| Weights, class F tolerance, ppm | 101.413 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | 58.5506 | Class limit, not the certificate, so any weight and any recert is covered |
| Local gravity, ppm | 40 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | 23.094 | Formula value, not a survey. Covers local anomaly |
| Air density and iron density, ppm | 5 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | 2.8868 | Change from 1.2 kg/m³, iron 7.2 against 8.0 |
| Bearing friction with load, in of arm | 0.0005 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 12.0224 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | 9.6179 | Coefficient .002 x .25 in radius, assumed for ball bearings in light oil |
| Bearing drag, no load, lbf·in (2 bearings) | 0.02 | 96.225 | 48.1125 | 24.0563 | 16.0375 | 12.0281 | 9.6225 | 19.245 | 9.6225 | 4.8113 | 3.2075 | 2.4056 | 1.9245 | Assumed. Rubber-seal bearings would be many times this |
| Tilt and droop, ppm | from row 15 | 1.8493 | 3.3764 | 7.8077 | 14.0752 | 22.1789 | 32.1188 | 2.1745 | 4.3975 | 11.2284 | 21.2391 | 34.4297 | 50.8001 | Not corrected for, so carried here in full |
| Combined, ppm |   | 134.125 | 105.133 | 96.7803 | 95.8231 | 96.7643 | 99.252 | 91.3006 | 89.8478 | 90.0551 | 91.7719 | 95.6655 | 102.689 |   |
| EXPANDED U (k = 2), % of applied |   | 0.0003 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 |   |
| MP-14 tolerance, % of applied |   | 0.004 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.004 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | ± .04 % of capacity at 10 %, ± .20 % of applied above |
| One quarter of tolerance |   | 0.001 | 0.0005 | 0.0005 | 0.0005 | 0.0005 | 0.0005 | 0.001 | 0.0005 | 0.0005 | 0.0005 | 0.0005 | 0.0005 |   |
| Tolerance / U |   | 14.9115 | 9.5118 | 10.3327 | 10.4359 | 10.3344 | 10.0754 | 21.9057 | 11.1299 | 11.1043 | 10.8966 | 10.4531 | 9.7381 |   |
| Meets 6.1? |   | YES | YES | YES | YES | YES | YES | YES | YES | YES | YES | YES | YES | 6.1 applies from 20 % up. 10 % shown for information |
| If the arms had been made 24.000 and 30.000: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixed error from gravity and buoyancy alone | -0.0005 | That alone is larger than the whole 0.050 % allowance. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: RFX-1000**

| Why the RFX-1000 is not on this fixture |   |   |   |
|---|---|---|---|
| Serial 4710, Stand 6 |   |   |   |
| Check | Value | Unit | How |
| Torque needed at 100 % | 12000 | lbf·in | MP-14 5.2 runs to 100 % of capacity |
| Slotted weights we own | 236.5 | lb | All 20 of them on one hanger |
| Arm needed with every weight on | 50.7662 | in |   |
| Longest arm that fits, both directions | 34 | in | Half of 78, less the 4 in weight radius and 1 in to swing |
| Weight needed at that arm | 353.124 | lb |   |
| Short by | 116.624 | lb |   |
| Best this fixture could do with every weight, 30 in arm | 591.25 | lbf·ft | Stand 6 is used to about 900 (L. Rose, 12/04/2026) |
| as % of capacity | 0.5913 |   |   |
| If we bought or borrowed weight: 400 lb at 30 in |   |   |   |
| Check | Value | Unit | How |
| Weights | 400 | lb | 1000 lbf·ft at 30 in |
| Beam, hangers, screws | 8.32 | lb | As drawn |
| Thinnest adapter the crib screws allow | 0.8 | in | Only M16 x 45 on hand (1.772) and 1.00 of thread. No M16 washers in the crib |
| Adapter weight | 9 | lb | Estimate, steel |
| Fr / Fr max | 0.6955 |   |   |
| Mb / Mb max | 0.3128 |   |   |
| Sum, must be 1.00 or less | 1.0083 |   | Over the datasheet limit, so more weight alone does not solve it |
| Stack height, twenty 20s | 33 | in | Hanger has 19 in of clear rod |
| The one route that works on paper: a second, single-sided 60 in beam |   |   |   |
| Check | Value | Unit | How |
| Weights at 60 in | 200 | lb | Same 200 lb stack, round steps 20, 40, 80, 120, 160, 200 |
| Beam, from RS-0112 (1.000 x 6.000 x 74), before lightening | 43.29 | lb | Only aluminum bar on the rack long enough |
| Fr / Fr max + Mb / Mb max, roughly | 0.6361 |   | Comfortable |
| Room needed from the centerline, loaded side | 65 | in | Both sides need 130. The nook is 78 to the convector |
| What stands in the way: the beam has to come off the live flange and swing 180° between CW and CCW. MP-14 4.2 says both directions in one mounting. |   |   |   |
| It also sticks out of the nook past column C-4 for one direction, needs its own counterweight and adapter, and is a second beam for the toolroom. |   |   |   |
| Not drawn. If wanted, it needs a ruling on MP-14 4.2 and an OK on the second beam. |   |   |   |
| Dates for serial 4710 |   |   |   |
| Item | Date |   | How |
| Due | 2027-01-29 |   | L. Rose, 12/04/2026 |
| Turnaround, weeks | 5 |   | Last two trips to Great Lakes Torque Lab |
| Latest ship date to be back by the due date | 2026-12-25 |   |   |
| Back if shipped Friday 12/18/2026 | 2027-01-22 |   | Two of the five weeks then fall in the shutdown |

**Sheet: Table Check**

| Check on the loading table |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Actual torque from the as-left certificate values and the print arms at 71 °F, against the round number posted. |   |   |   |   |   |   |   |
| RFX-100 |   |   |   |   |   |   |   |
| Point | Posted, lbf·ft | Nominal, lb | As-left stack, lb | Actual, lbf·ft | Actual - posted | % of applied | Only added going up? |
| 0.1 | 10 | 5 | 4.9999 | 9.9998 | -0.0002 | -0 | OK |
| 0.2 | 20 | 10 | 9.9999 | 19.9999 | -0.0001 | -0 | OK |
| 0.4 | 40 | 20 | 20.0002 | 40.0005 | 0.0005 | 0 | OK |
| 0.6 | 60 | 30 | 30.0001 | 60.0002 | 0.0002 | 0 | OK |
| 0.8 | 80 | 40 | 40.0002 | 80.0005 | 0.0005 | 0 | OK |
| 1 | 100 | 50 | 50 | 100 | -0 | -0 | OK |
| RFX-500 |   |   |   |   |   |   |   |
| Point | Posted, lbf·ft | Nominal, lb | As-left stack, lb | Actual, lbf·ft | Actual - posted | % of applied | Only added going up? |
| 0.1 | 50 | 20 | 20.0007 | 50.0019 | 0.0019 | 0 | OK |
| 0.2 | 100 | 40 | 39.9997 | 99.9995 | -0.0005 | -0 | OK |
| 0.4 | 200 | 80 | 79.999 | 199.998 | -0.0022 | -0 | OK |
| 0.6 | 300 | 120 | 120 | 300.001 | 0.0007 | 0 | OK |
| 0.8 | 400 | 160 | 160 | 400.001 | 0.0013 | 0 | OK |
| 1 | 500 | 200 | 200.001 | 500.003 | 0.0026 | 0 | OK |

**Sheet: Strength**

| Beam, bearings and joints |   |   |   |
|---|---|---|---|
| RFX-500 at 200 lb unless noted |   |   |   |
| Check | Value | Unit | How |
| Moment at the hub edge, x = 4.0 | 5202.88 | lbf·in |   |
| Chord stress there (window W1) | 5634.48 | psi | Top and bottom chords .54 x .50, 3.42 apart |
| Chord bending from shear, longest window W5 | 7304.53 | psi | Half the shear in each chord, clear length between corner radii |
| Peak stress, finite element | 10200 | psi | 2-D run on the profile, away from bolts and bearing bore (not live) |
| Factor on 6061-T6 yield, 40,000 psi | 3.9216 |   |   |
| Pivot drop at 200 lb | 0.144 | in | Finite element. Carried in the uncertainty |
| Bearing HW-1104 static rating | 530 | lbf | Crib list |
| Load on the bearing | 201.42 | lbf |   |
| Factor | 2.6313 |   |   |
| M8 clamp at 20 lbf·ft | 3809.52 | lbf | Nut factor 0.2 |
| Beam-to-adapter slip torque, 8 screws | 10968 | lbf·in | Friction 0.15, four on 70 mm BC, four at (3.30, .90) |
| Factor on 6000 lbf·in | 1.828 |   |   |
| RFX-100 live joint slip torque, 4 screws | 3149.61 | lbf·in | Beam direct on the flange |
| Factor on 1200 lbf·in | 2.6247 |   |   |
| Hanger rod tension, 1/2-13 in 6061 | 1419.45 | psi |   |
| Pin bending | 1950.49 | psi | Half the load in each cheek |

**Sheet: Stock and Crib**

| What the build takes from the rack and crib |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts of 12/07/2026 |   |   |   |   |   |   |
| Made part | Stock no. | Stock | Need, in | On rack, in | Left, in | Enough? |
| TF-2641 Beam | RS-0107 | .500 x 4.000 6061, 62 long, qty 2 | 62 | 124 | 62 | YES |
| TF-2642 Adapter | RS-0212 | .750 x 12.000 A36 plate | 8 | 30 | 22 | YES |
| TF-2643 Mounting plate | RS-0113 | 1.000 x 12.000 6061 plate | 6.25 | 26 | 19.75 | YES |
| TF-2644 Yoke, 2 | RS-0122 | 1.500 dia 6061 | 7.5 | 30 | 22.5 | YES |
| TF-2645 Rod, 2 | RS-0121 | .500 dia 6061 | 43.5 | 72 | 28.5 | YES |
| TF-2646 Plate, 2 | RS-0116 | .250 x 12.000 6061 plate | 5.5 | 24 | 18.5 | YES |
| TF-2647 Outrigger, 2 | RS-0221 | 2 x 2 x .250 A500 tube | 140.25 | 144 | 3.75 | YES |
| TF-2648 Pin, 2 | RS-0305 | .500 O-1 drill rod, 36 long, qty 2 | 4.25 | 72 | 67.75 | YES |
| Crib item | Number | Where used | Need | In crib | Left | Enough? |
| R8-ZZ bearing | HW-1104 | Beam, 4 bores | 4 | 6 | 2 | YES |
| Retaining ring 1.125 | HW-1132 | Beam | 4 | 14 | 10 | YES |
| Shim washer .500 | HW-1142 | 8 per yoke inside, 2 outside | 20 | 25 | 5 | YES |
| Clevis pin kit (cotters only) | HW-1201 | Pins | 4 | 20 | 16 | YES |
| SHCS M8 x 25 | HW-1303 | 4 fixed, 8 live | 12 | 40 | 28 | YES |
| Washer M8 | HW-1331 |   | 12 | 80 | 68 | YES |
| SHCS M12 x 30 | HW-1311 | 4 fixed, 4 live | 8 | 24 | 16 | YES |
| Washer M12 | HW-1332 |   | 8 | 60 | 52 | YES |
| SHCS 1/2-13 x 1.75 | HW-1403 | Plate to stand | 4 | 20 | 16 | YES |
| Washer 1/2 | HW-1411 |   | 4 | 50 | 46 | YES |
| HHCS 5/8-11 x 3.50 | HW-1405 | Outriggers | 4 | 12 | 8 | YES |
| Nut 5/8-11 | HW-1406 |   | 4 | 30 | 26 | YES |
| Washer 5/8 | HW-1407 |   | 8 | 40 | 32 | YES |
| Nut 1/2-13 | HW-1421 | 4 feet, 4 hangers | 8 | 60 | 52 | YES |
| Leveling foot | HW-1431 |   | 4 | 8 | 4 | YES |
| Cross-test vial | HW-1443 | Setup tool | 1 | 4 | 3 | YES |

**Sheet: Weights**

| Slotted weights, certificate 26-08817 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nominal values are used at the bench. As-left values are used here to check how far the stack is from round. |   |   |   |   |   |   |
| ID | Nominal, lb | As left dev., mg | Class F tol., ± mg | As left, lb | Deviation, ppm | Tolerance, ppm |
| SW-01 | 20 | 326 | 910 | 20.0007 | 35.9353 | 100.31 |
| SW-02 | 20 | -442 | 910 | 19.999 | -48.7222 | 100.31 |
| SW-03 | 20 | -439 | 910 | 19.999 | -48.3915 | 100.31 |
| SW-04 | 20 | 119 | 910 | 20.0003 | 13.1175 | 100.31 |
| SW-05 | 20 | 151 | 910 | 20.0003 | 16.6449 | 100.31 |
| SW-06 | 20 | 350 | 910 | 20.0008 | 38.5809 | 100.31 |
| SW-07 | 20 | 100 | 910 | 20.0002 | 11.0231 | 100.31 |
| SW-08 | 20 | -19 | 910 | 20 | -2.0944 | 100.31 |
| SW-09 | 20 | 168 | 910 | 20.0004 | 18.5188 | 100.31 |
| SW-10 | 10 | 131 | 450 | 10.0003 | 28.8806 | 99.208 |
| SW-11 | 10 | -75 | 450 | 9.9998 | -16.5347 | 99.208 |
| SW-12 | 10 | 77 | 450 | 10.0002 | 16.9756 | 99.208 |
| SW-13 | 10 | -127 | 450 | 9.9997 | -27.9987 | 99.208 |
| SW-14 | 5 | -38 | 230 | 4.9999 | -16.7551 | 101.413 |
| SW-15 | 5 | 13 | 230 | 5 | 5.732 | 101.413 |
| SW-16 | 2 | 25 | 91 | 2.0001 | 27.5578 | 100.31 |
| SW-17 | 2 | -21 | 91 | 2 | -23.1485 | 100.31 |
| SW-18 | 1 | 34 | 70 | 1.0001 | 74.9572 | 154.324 |
| SW-19 | 1 | 20 | 70 | 1 | 44.0925 | 154.324 |
| SW-20 | 0.5 | -16 | 45 | 0.5 | -70.5479 | 198.416 |
| Total | 236.5 |   |   | 236.501 |   |   |
| The four 50 lb grip-handle weights are left out: no slot, and they belong to the receiving scale (G. Jordan, 12/07/2026). |   |   |   |   |   |   |
| Certificate is due again August 2027. |   |   |   |   |   |   |
| Largest class tolerance among the weights used (20, 10 and 5 lb) |   |   |   |   |   | 101.413 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Change a yellow cell and everything downstream follows. |   |   |   |
| Input | Value | Unit | Source or assumption |
| Site latitude | 42.27 | deg | FAC-0412 title block |
| Finished floor elevation | 735 | ft | FAC-0412 title block |
| Standard gravity (defines 1 lbf) | 9.8066 | m/s² | Definition of pound-force |
| Reference air density for conventional mass | 1.2 | kg/m³ | Certificate 26-08817 |
| Reference weight density | 8000 | kg/m³ | Certificate 26-08817 |
| Expansion, 6061 aluminum | 0 | per °F | Handbook value for 6061 |
| CMM temperature (drawing dimensions apply here) | 68 | °F | Toolroom list, CMM |
| Design temperature in the nook | 71 | °F | Logger TH-07 mean, rounded |
| Lowest nook temperature logged | 65.4 | °F | Logger TH-07, 10/12 to 12/06/2026 |
| Highest nook temperature logged | 76.1 | °F | Logger TH-07, 10/12 to 12/06/2026 |
| RFX-100 nominal arm | 24 | in | Chosen so 50 lb = 100 lbf·ft |
| RFX-500 nominal arm | 30 | in | Chosen so 200 lb = 500 lbf·ft |
| RFX-100 arm on print | 24.0115 | in | TF-2641 |
| RFX-500 arm on print | 30.0144 | in | TF-2641 |
| Arm tolerance on print | 0.002 | ± in | TF-2641 |
| Beam TF-2641 | 4.94 | lb | Calculated from the profile; weigh when made |
| One empty hanger with pin, nuts, shims | 1.42 | lb | TF-2644, 2645, 2646, 2648 and hardware, calculated |
| Four bearings and rings | 0.2 | lb | HW-1104, HW-1132, estimated from size |
| Adapter TF-2642 | 5.59 | lb | Calculated |
| Four M8 x 25 screws with washers | 0.17 | lb | Calculated |
| Four M12 x 30 screws with washers | 0.46 | lb | Calculated |
| Mounting plate TF-2643 | 6.25 | lb | Calculated |
| One outrigger TF-2647 | 32.4 | lb | Calculated |
| Stand TF-1187 | 176 | lb | TF-1187 title block, scale weight |
| Load line behind beam front face | 0.2835 | in | TF-2641 bearing center: .500 - .060 - .1565 |
| Beam arm thickness | 0.5 | in | RS-0107 |
| Adapter thickness | 0.58 | in | TF-2642 |
| Mounting plate thickness | 0.96 | in | TF-2643 |
| Hub skim, rear face | 0.005 | in | TF-2641 |
| Foot distance from centerline | 33.5 | in | TF-2647 |
| Torque axis above floor | 32.5 | in | TF-2640 |
| Fixture centerline to C-4 line, and to convector | 39 | in | TF-2640 sheet 2. Nook 84 less 6 convector, halved |
| Pivot drop, 200 lb at the 30 in bore | 0.144 | in | 2-D finite element run on the TF-2641 profile (not live) |
| Pivot drop, 50 lb at the 24 in bore | 0.0275 | in | Same |
| Transducer data (Tamarack DS-RFX-11) |   |   |   |
| Item | RFX-100 | RFX-500 | RFX-1000 |
| Capacity, lbf·ft | 100 | 500 | 1000 |
| H, face to face, in | 2.25 | 3.25 | 4 |
| Torsional stiffness, lbf·in/rad | 160000 | 1100000 | 2600000 |
| Max radial load Fr, lbf | 80 | 360 | 600 |
| Max axial load Fa, lbf | 200 | 800 | 1500 |
| Max bending moment Mb, lbf·in | 360 | 2000 | 4000 |
| Transducer weight, lb | 3.9 | 12.6 | 20.5 |
| Pilot runout, in TIR | 0.0005 | 0.0005 | 0.0008 |

… (1 more sheets in the original file: Assumptions)

## TF-2640\_drawing\_set.pdf

[Open the file](output/TF-2640_drawing_set.pdf) · PDF, 160 KB

```
--- page 1 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
FIXTURE, DEADWEIGHT TORQUE
TF-2640
A
1:8
1 OF 3
METROLOGY  12/10/26
SEE PARTS LIST
270 LB + WEIGHTS
CONVECTOR
28 HIGH x 6 DEEP
EAST WALL
COLUMN C-4 FACE
30.0144  RFX-500
24.0115  RFX-100
30.0144  RFX-500
24.0115  RFX-100
32.50
37.50
39.0
39.0 TO CONVECTOR
70.00
5.0
5.6 CLEAR
WEST: CCW
EAST: CW
1
2
3
25
4
5
6
7
9
20
24
18
26
23
27
FRONT VIEW, LOOKING NORTH
RFX-500 SETUP. FULL 200 LB STACK SHOWN PHANTOM ON THE CW SIDE. RFX-100 HANGER POSITIONS PHANTOM.
PARTS LIST
ITEM
QTY
NUMBER
DESCRIPTION
MATERIAL
1
1
TF-2641
BEAM, TORQUE
6061-T651
2
1
TF-2642
ADAPTER, BEAM TO RFX-500
A36
3
1
TF-2643
PLATE, TRANSDUCER MOUNTING
6061-T651
4
2
TF-2644
YOKE, HANGER
6061-T6511
5
2
TF-2645
ROD, HANGER
6061-T6511
6
2
TF-2646
PLATE, HANGER
6061-T651
7
2
TF-2647
OUTRIGGER
A500 GR B
8
2
TF-2648
PIN, PIVOT
O-1 DRILL ROD
9
1
TF-1187
STAND, ANGLE PLATE (EXISTING)
A36
10
4
HW-1104
BALL BEARING R8-ZZ, LIGHT OIL
STEEL
11
4
HW-1132
RETAINING RING, 1.125 BORE
STEEL
12
20
HW-1142
SHIM WASHER .500 x .688 x .032
STEEL
13
4
HW-1201
COTTER ONLY, FROM CLEVIS PIN KIT
STEEL
14
12
HW-1303
SHCS M8 x 1.25 x 25 [.984]
CL 12.9
15
12
HW-1331
HARDENED WASHER M8 [.063 THK]
STEEL
16
8
HW-1311
SHCS M12 x 1.75 x 30 [1.181]
CL 12.9
17
8
HW-1332
HARDENED WASHER M12 [.098 THK]
STEEL
18
4
HW-1403
SHCS 1/2-13 x 1.75
ALLOY
19
4
HW-1411
HARDENED WASHER 1/2
STEEL
20
4
HW-1405
HHCS 5/8-11 x 3.50
GR 5
21
4
HW-1406
HEX NUT 5/8-11
STEEL
22
8
HW-1407
FLAT WASHER 5/8
STEEL
23
8
HW-1421
HEX NUT 1/2-13
STEEL
24
4
HW-1431
LEVELING FOOT 1/2-13 x 3.00
STEEL
25
1
HW-1443
CROSS-TEST LEVEL VIAL (TOOL)
-
26
REF
SW-01/-15
SLOTTED WEIGHTS, CLASS F
CAST IRON
27
REF
RFX
TRANSDUCER, RFX-100 OR RFX-500
-
NOTES
1. TRANSDUCERS: RFX-100 AND RFX-500 ONLY. NOT FOR THE RFX-1000.
    MAX 200 LB PER HANGER. MAX 50 LB WITH AN RFX-100 MOUNTED.
2. NOTHING GOES IN THE ANNEX FLOOR. HEATING TUBES, 1-1/2 COVER.
3. THE STAND IS NOT TO BE LOADED WITHOUT THE OUTRIGGERS (ITEM 7).
    200 LB AT 30 IN TIPS IT OVER.
4. BOTH HANGERS STAY ON FOR EVERY RUN. THEY BALANCE EACH OTHER.
5. BEAM, WEIGHTS AND TRANSDUCER STAND 4 HOURS IN THE ANNEX FIRST.
6. ALL METAL AND HARDWARE IS FROM RACK AND CRIB, COUNT OF 12/07/2026.
7. NOT RELEASED FOR USE UNTIL THE CMM REPORT IS ACCEPTED (MP-14, 6.2).
8. SIDE VIEW AND POSITION IN NOOK: SHEET 2. DETAILS, SCREW TORQUES
    AND SETUP: SHEET 3.
CW AND CCW ARE AS SEEN FROM THE LIVE END (THE OPERATOR, FACING NORTH). LOAD ON THE EAST HANGER = CW = POSITIVE OUTPUT.
ALL WEIGHTS HANG INSIDE THE FEET (30.0 AGAINST 33.5), SO THE FIXTURE CANNOT TIP SIDEWAYS WITH ANY LOADING.
MASS ABOUT 270 LB = STAND 176, OUTRIGGERS 65, NEW PARTS AND HARDWARE ABOUT 29. TRANSDUCER NOT INCLUDED.

--- page 2 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
FIXTURE, DEADWEIGHT TORQUE
TF-2640
A
1:5
2 OF 3
METROLOGY  12/10/26
SEE PARTS LIST
270 LB + WEIGHTS
32.50
37.50
3.50
1.50
5.00
24.00
7.00
13.00
FRONT
REAR
2
3
27
9
26
1
8
21
22
7
19
RIGHT SIDE VIEW, LOOKING WEST
SCALE 1:5   RFX-500 SETUP
C-4
CONVECTOR
NORTH WALL
EAST WALL
39.0
39.0
84 NOOK
14.0
22.0
OPERATOR
PLAN, POSITION IN NOOK
SCALE 1:12   PLAN FROM FAC-0412 REV C PLUS CONVECTOR (F. DEAN, 12/08/26)
CLEARANCES (INCHES)
WEIGHTS TO CONVECTOR
5.0
BEAM END TO C-4 LINE
8.1
OUTRIGGER END TO CONVECTOR
4.0
ROD END TO OUTRIGGER TOP
5.6
OUTRIGGER END TO C-4 LINE
4.0
ROD FREE ABOVE FULL 200 LB STACK
1.9
FRONT OF BASE TO NOOK LINE
22.0
BEAM END TO CONVECTOR
8.1
FEET SET SO THE OUTRIGGER UNDERSIDE IS 1.50 ABOVE THE FLOOR, ±.25 TO LEVEL.

--- page 3 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
FIXTURE, DEADWEIGHT TORQUE
TF-2640
A
AS NOTED
3 OF 3
METROLOGY  12/10/26
SEE PARTS LIST
270 LB + WEIGHTS
1
10
11
12
8
13
4
5
23
FRONT
5 SHIMS FRONT
3 SHIMS REAR
DETAIL A, HANGER PIVOT (4 PLACES, 2 IN USE)
SCALE 1.5:1
9
3
16
17
27
2
16
1
14
15
.960
.580
DETAIL B, RFX-500 STACK
SCALE 1:2   FRONT AT LEFT. SCREWS ROTATED INTO VIEW.
3
27
14
15
14
1
15
DETAIL C, RFX-100 STACK
SCALE 1:2   FRONT AT LEFT. BEAM BOLTS DIRECT, NO ADAPTER. PLATE FLIPPED.
SCREWS AND TORQUES
JOINT
SCREW (ITEM)
WASHER
GRIP, NO WASHER
ENGAGEMENT
MIN REQUIRED
FULL THREAD
TORQUE, LBF·FT
PLATE TO RFX-100 FIXED FLANGE
M8 x 25 (14)
M8
.500
.421
.31
.50
20
BEAM TO RFX-100 LIVE FLANGE
M8 x 25 (14)
M8
.490
.431
.31
.50
20
PLATE TO RFX-500 FIXED FLANGE
M12 x 30 (16)
M12
.380
.703
.47
.75
70
ADAPTER TO RFX-500 LIVE FLANGE
M12 x 30 (16)
M12
.580
.503
.47
.75
70
BEAM TO ADAPTER, 8 PLACES
M8 x 25 (14)
M8
.490
.431
-
.46 MIN
20
PLATE TO STAND
1/2-13 x 1.75 (18)
1/2
.960
.625 (FULL)
-
.625 THRU
50
OUTRIGGER TO BASE
5/8-11 x 3.50 (20)
5/8, 2X
2.50
NUT (21)
-
-
60
FOOT JAM NUTS / HANGER JAM NUTS
1/2-13 NUT (23)
-
-
-
-
-
40 / 10
SETUP
1. BOLT OUTRIGGERS UNDER THE BASE. SET THE 4 FEET FOR 1.50 UNDER THE TUBES. PLACE PER SHEET 2. NO ANCHORS.
2. WITH THE VIAL (25), LEVEL THE BASE AND PLUMB THE WORKING FACE WITHIN 1 DIVISION (5 ARC MIN) USING THE FEET. LOCK JAM NUTS.
3. ON THE BENCH, BOLT THE TRANSDUCER FIXED FLANGE (SERIAL PLATE SIDE) TO ITS STAMPED SIDE OF THE PLATE (3), CONNECTOR UP.
4. BOLT THE PLATE TO THE STAND AT COLUMNS ±5, ROWS 31.5 AND 33.5 ABOVE THE FLOOR (11TH AND 12TH ROWS UP). SNUG.
5. RFX-500: ADAPTER (2) ON THE LIVE FLANGE FIRST, THEN THE BEAM. RFX-100: BEAM DIRECT. BEARING RINGS FACE THE OPERATOR.
6. HANG BOTH EMPTY HANGERS: 24 BORES FOR RFX-100, 30 BORES FOR RFX-500. COTTER BOTH ENDS OF BOTH PINS.
7. VIAL ON THE TOP HUB EDGE. LEVEL THE BEAM WITHIN 1 DIVISION, TORQUE ITEM 18, CHECK AGAIN, TAKE THE VIAL OFF.
8. HANGERS MUST SWING FREE WITH NO RUB ON THE BEAM. CABLE SLACK. THEN RUN PER MP-14 AND THE POSTED LOADING TABLE.
9. LOAD GENTLY. ALTERNATE WEIGHT SLOTS LEFT AND RIGHT. CROSS PATTERN, 3 PASSES, ON ALL FLANGE SCREWS.

--- page 4 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
BEAM, TORQUE
TF-2641
A
1:5
1 OF 2
METROLOGY  12/10/26
6061-T651, RS-0107
4.9 LB
24.0115 ±.002
C
30.0144 ±.002
C
24.0115 ±.002
C
30.0144 ±.002
C
(61.89)
4.00
4.00
2X R.93 TANGENT
TO TAPER
B
4X BEARING BORE
SEE SECTION A-A
C
A
A
B
B
FRONT VIEW (LIVE / OPERATOR SIDE)
.060 ±.005
(.500)
Ø1.1250 +.0005/-.0000
FROM FRONT FACE
BEARING HW-1104 SEATS
ON .060 SHOULDER
Ø.002
A
Ø1.000 THRU
RING GROOVE
Ø1.197 ±.004
x .056 +.004/-.000
FOR HW-1132
.068 ±.003
FRONT
SECTION A-A
SCALE 2:1   TYP 4 BORES
.490 ±.005
3.96
1.980 ±.005
Ø1.5000 +.0005/-.0000 THRU
C
Ø.001
A
A
.001
REAR HUB FACE, 8.00 LONG
FRONT
.005
B-C
TOP HUB EDGE,
LEVELING SURFACE
SECTION B-B
SCALE 1:1
NOTES
1. MATERIAL: 6061-T651 FLAT BAR .500 x 4.000, RS-0107, ONE BAR 62 LONG.
    TWO ON THE RACK. KEEP THE SECOND UNTIL THE CMM REPORT IS IN.
2. ARMS ARE NOT 24 AND 30 ON PURPOSE. THE EXTRA LENGTH CORRECTS FOR
    ROCKFORD GRAVITY AND AIR BUOYANCY SO ROUND WEIGHTS GIVE ROUND
    TORQUE. DO NOT ROUND THEM OFF.
3. MEASURE ARMS FROM DATUM B WITH THE BEAM AT 68 °F. ALLOW FOR
    EXPANSION (+.0008 ON THE 30 ARM FOR EACH 2 °F ABOVE 68).
4. CENTERS OF THE 4 BEARING BORES WITHIN .005 OF THE LINE B-C.
5. SUGGESTED SETUP: BORE B AND BOTH RIGHT BORES IN ONE CLAMPING
    (30 IN TRAVEL). SHIFT THE BAR, RE-INDICATE B AND THE 24 BORE,
    BORE THE TWO LEFT BORES.
6. TRY BEARING AND RING IN THE FIRST BORE BEFORE CUTTING THE OTHERS.
    BEARING IS A SLIP FIT. DO NOT PRESS ON THE SHIELDS.
7. HUB SKIM: .005 EACH SIDE, ±4.00 FROM B. ARMS STAY AT STOCK .500.
8. WINDOWS, SCALLOPS AND M8 HOLES: SHEET 2. PROFILE: TF-2641.DXF, THRU SIZES ONLY.
9. HEXAGON C = REPORT ON CMM (ARMS ONE SIDE AT A TIME).

--- page 5 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
BEAM, TORQUE
TF-2641
A
1:2.5
2 OF 2
METROLOGY  12/10/26
6061-T651, RS-0107
4.9 LB
W1
W2
W3
W4
W5
W6
4.00
CORNERS R.375, ALL WINDOWS
X1
X2
Y1
Y2
FRONT VIEW, RIGHT HALF
LEFT HALF IS THE MIRROR IMAGE ABOUT B
6.600
(3.480)
1.800
4X R.55 SCALLOP ON
125.0 mm [4.921] BC
4X Ø.354 THRU, EQ SP AT 45°
ON 70.0 mm [2.756] BC
Ø.010
A
B
4X Ø.354 THRU
Ø.010
A
B
C
HUB DETAIL, FRONT
SCALE 1:1
WINDOWS, FROM B AND THE CENTERLINE (±.02)
WINDOW
X1
X2
Y1 (±)
Y2 (±)
W1
4.45
7.35
1.42
1.30
W2
7.75
10.75
1.29
1.17
W3
11.15
14.25
1.15
1.03
W4
14.65
17.85
1.01
0.88
W5
18.25
22.55
0.87
0.69
W6
25.45
28.65
0.57
0.45
NOTES
1. WINDOWS ARE THRU AND SYMMETRIC ABOUT THE CENTERLINE: CORNERS
    AT (X1, ±Y1) AND (X2, ±Y2) BEFORE THE R.375.
2. WINDOWS TAKE WEIGHT OUT. THE RFX-100 HAS ONLY 5 % LOAD MARGIN,
    SO DO NOT LEAVE ANY WINDOW OUT.
3. TAPER: STRAIGHT FROM (4.00, 1.980) TO TANGENT WITH R.93 ON THE
    30.0144 BORE. SAME TOP AND BOTTOM.
4. SCALLOPS CLEAR THE M12 SCREW HEADS OF ADAPTER TF-2642.
5. WEIGH THE FINISHED BEAM. 5.2 LB MAX WITHOUT BEARINGS.

--- page 6 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
ADAPTER, BEAM TO RFX-500
TF-2642
A
1:1
1 OF 1
METROLOGY  12/10/26
A36, RS-0212
5.6 LB
7.60
6.600
4.90
1.800
4X .75 x 45°
4X Ø.531 THRU, EQ SP AT 45°
ON 125.0 mm [4.921] BC
Ø.010
A
B
4X M8 x 1.25-6H [.315] THRU, EQ SP
AT 45° ON 70.0 mm [2.756] BC
4X M8 x 1.25-6H [.315]
THRU (8 TOTAL)
Ø.010
A
B
FRONT VIEW (BEAM SIDE)
.580 ±.003
.100 ±.005
.120 ±.005
Ø1.4995 +.0000
         -.0005
C
B
Ø.001
A
Ø2.5000 +.0005/-.0000
C
Ø.001
A
B
A
.001
.001
A
.001
SECTION ON CENTERLINE
BEAM SIDE AT LEFT
NOTES
1. MATERIAL: A36 PLATE .750 x 12.000, RS-0212. FACE BOTH SIDES.
2. BOSS (B) PILOTS IN THE BEAM. Ø2.5000 BORE PILOTS ON THE RFX-500 LIVE FLANGE.
    THEIR RUNOUT TO EACH OTHER IS ARM ERROR. INDICATE TO ±.0003 WHEN YOU FLIP THE PART.
3. .580 THICKNESS SETS THREAD ENGAGEMENT OF BOTH SCREW SIZES. DO NOT CHANGE IT.
4. DEBURR ALL THREADS. NOTHING PROUD OF EITHER FACE. CHAMFER BOSS EDGE .015 x 45°.
5. STEEL STAMP "RFX-500" ON THE BEAM SIDE, RIGHT END. OIL, DO NOT PAINT.
6. PROFILE AND HOLES: TF-2642.DXF (THRU FEATURES ONLY, M8 AT TAP DRILL SIZE).

--- page 7 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
PLATE, TRANSDUCER MOUNTING
TF-2643
A
1:2
1 OF 1
METROLOGY  12/10/26
6061-T651, RS-0113
6.2 LB
6.00
12.00
10.000
6.00
2.000
4X Ø.531 THRU, EQ SP
AT 45° ON 125.0 mm
[4.921] BC
4X Ø.625 THRU
(LEVELING CLEARANCE)
RFX-500
SIDE "500" (RFX-500 FIXED FLANGE BOLTS HERE)
4X C'BORE Ø1.00 x .580 ±.005 DEEP
(LEAVES .380 UNDER THE M12 WASHER)
4X Ø.354 THRU, EQ SP AT 45°
ON 70.0 mm [2.756] BC
RFX-100
SIDE "100" (RFX-100 FIXED FLANGE BOLTS HERE)
.960 ±.005
(FACES SKIMMED)
RECESS Ø1.53 x .12 DEEP
RECESS Ø2.53 x .12 DEEP
4X C'BORE Ø.69 x .460 ±.005 DEEP FOR M8
HEAD AND WASHER (LEAVES .500)
A
.002
.003
A
.002
SIDE "500"
SIDE "100"
SECTION ALONG A 45° HOLE LINE
SCALE 1:1
NOTES
1. MATERIAL: 6061-T651 PLATE 1.000 x 12.000, RS-0113. 12.00 IS STOCK WIDTH.
2. ONE PLATE DOES BOTH SIZES. FLIP IT: HEADS SINK INTO THE SIDE AGAINST THE STAND.
3. C'BORE DEPTHS SET SCREW ENGAGEMENT IN THE TRANSDUCER. HOLD THEM FROM THE FAR FACE.
4. THE TWO RECESSES ONLY CLEAR THE .10 PILOT BOSSES. THEY DO NOT LOCATE ANYTHING.
5. ALL HOLE PATTERNS CENTERED ON THE PLATE WITHIN .010. STAMP "500" AND "100" AS SHOWN.
6. BREAK EDGES. NOTHING PROUD OF EITHER FACE. PROFILE: TF-2643.DXF, THRU SIZES ONLY.

--- page 8 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
YOKE, HANGER
TF-2644
A
2:1
1 OF 1
METROLOGY  12/10/26
6061-T6511, RS-0122
0.35 LB EACH
.585 ±.005
1.300
(Ø1.500 STOCK)
.700
1.75
3.50
1/2-13 UNC-2B THRU
INTO SLOT
FRONT VIEW (LOOKING ALONG THE BEAM)
Ø.500 +.002/-.000
THRU BOTH CHEEKS
Ø.010
A
B
Ø.003
B
2X FLAT, 2.45 LONG
RIGHT SIDE VIEW
A
B
TOP VIEW
NOTES
1. MAKE 2. MATERIAL: 6061-T6511 ROUND 1.500 DIA, RS-0122.
2. DATUM A = STOCK OD. DATUM B = SLOT WALL.
3. SLOT TAKES THE BEAM, THE BEARING (HW-1104) AND 8 SHIM
    WASHERS (HW-1142). CHECK WITH A LOOSE STACK: BEARING
    PLUS 8 SHIMS MUST DROP IN WITH .005-.025 SHAKE.
4. PIN TF-2648 MUST PUSH THROUGH BOTH CHEEKS BY HAND.
5. SQUARE SLOT BOTTOM, R.06 MAX IN CORNERS.
6. SLOT PROFILE: TF-2644.DXF.

--- page 9 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
ROD, HANGER
TF-2645
A
1:2
1 OF 1
METROLOGY  12/10/26
6061-T6511, RS-0121
0.40 LB EACH
21.50
1.60 MIN FULL THREAD
1.10 MIN FULL THREAD
1/2-13 UNC-2A, TOP END (YOKE)
1/2-13 UNC-2A, BOTTOM END (PLATE)
Ø.500 STOCK
FRONT VIEW
NOTES
1. MAKE 2. MATERIAL: 6061-T6511 ROUND .500 DIA, RS-0121.
2. TURN THE STOCK OD ONLY IF A 5 LB WEIGHT (SLOT .56) DOES NOT SLIDE OVER IT FREELY.
3. STRAIGHT WITHIN .03 OVER THE LENGTH.
4. CHAMFER ENDS .06 x 45°. DEBURR THREADS, THE SLOTTED WEIGHTS RUB PAST THEM.
5. BLEND THREAD RUNOUT SO THE WEIGHTS DO NOT CATCH.

--- page 10 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
PLATE, HANGER
TF-2646
A
1:1
1 OF 1
METROLOGY  12/10/26
6061-T651, RS-0116
0.47 LB EACH
Ø5.00
1/2-13 UNC-2B THRU
Ø.020
A
B
A = TOP FACE, B = Ø5.00
TOP VIEW
(.250 STOCK)
A
.015
SIDE VIEW
NOTES
1. MAKE 2. MATERIAL: 6061-T651 PLATE .250 x 12.000, RS-0116.
2. ROUND OR SAWN AND SANDED OD IS FINE. WEIGHTS SIT ON IT, NOTHING LOCATES ON IT.
3. BREAK THE TOP EDGE .03. THREAD SQUARE TO THE FACE WITHIN .5°.
4. PROFILE: TF-2646.DXF, CENTER HOLE AT TAP DRILL SIZE.

--- page 11 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
OUTRIGGER
TF-2647
A
1:5
1 OF 1
METROLOGY  12/10/26
A500 GR B, RS-0221
32.4 LB EACH
9.00
9.00
33.50
33.50
70.00
2X Ø.563 THRU TOP WALL ONLY
2X Ø.69 THRU BOTH WALLS
TOP VIEW
2X 1/2-13 UNC-2B THRU BOTTOM WALL ONLY, FOR FOOT HW-1431
FRONT VIEW
(2.00)
(2.00)
(.250 WALL)
END VIEW
SCALE 1:1
NOTES
1. MAKE 2 FROM ONE 144 IN LENGTH OF 2 x 2 x .250 TUBE, RS-0221. TWO AT 70.00 LEAVES 4 LESS KERFS.
2. HOLES ON THE CENTERLINE OF THE TUBE WITHIN .03. LOCATIONS ±.03 FROM THE MIDDLE.
3. BOTTOM THREADS SQUARE WITHIN 1°. THE FOOT STUD PASSES UP THROUGH THE TOP-WALL HOLE.
4. SAWN ENDS ARE FINE. DEBURR ENDS INSIDE AND OUT AND CAP OR TAPE THEM.
5. PAINT GRAY TO MATCH THE STAND. KEEP PAINT OFF THE TOP WALL FOR ±12 FROM THE MIDDLE.
6. SAWN PROFILE AND HOLES (TOP WALL): TF-2647.DXF.

--- page 12 of 12 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
DRAWING NO.
REV
SCALE
SIZE
B
SHEET
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
CHECKED
MATL
MASS
PIN, PIVOT
TF-2648
A
4:1
1 OF 1
METROLOGY  12/10/26
O-1 DRILL ROD, RS-0305
0.10 LB EACH
1.90
1.560
.17
Ø.4990 ±.0005
2X Ø.141 THRU
FOR 1/8 COTTER
FRONT VIEW
NOTES
1. MAKE 2. MATERIAL: O-1 DRILL ROD .500 DIA, RS-0305. NO HEAT TREAT.
2. POLISH OD IN THE LATHE TO SIZE. MUST SLIDE THROUGH BEARING HW-1104 BY HAND.
3. CHAMFER ENDS .03 x 45°. BOTH COTTER HOLES IN THE SAME PLANE WITHIN 10°.
4. DEBURR COTTER HOLES SO THEY DO NOT SCORE THE BEARING BORE.
5. COTTERS COME FROM THE CLEVIS PIN KITS, HW-1201.
```

## TF-2640\_memo.docx

[Open the file](output/TF-2640_memo.docx) · Word document, 38 KB

**MEMO**

**To:** Stephen Wilson, Metrology Manager

**From:** Calibration Technician, Metrology

**Date:** Thursday, December 10, 2026

**Re:** TF-2640 deadweight torque fixture: the 100s and 500s are in, the 1000 is not

The fixture is designed and drawn for the four RFX-100s and three RFX-500s, both directions, to MP-14. **It cannot do Liam’s RFX-1000. Please send 4710 out by Friday, December 18.** At the usual five weeks it is back about January 22, a week before it is due, and two of those weeks fall in the shutdown.

##### Why not the 1000

1000 lbf·ft with all 236.5 lb of our slotted weights needs a 51 in arm each way. The new convector leaves 78 in of nook, which allows 34. With every slotted weight on, this fixture stops at 590 lbf·ft, and Stand 6 runs to about 900. Buying weights, or borrowing the receiving 50s, does not fix it: 400 lb at 30 in puts the 1000 just over its datasheet load limit.

##### What I decided

- **One beam, two hanger positions:** 24 in for the 100s, 30 in for the 500s. The windows in it are not for looks. A plain bar would overload the 100s; with this one they are at 94 % of the datasheet limit.

- **Round weights, round torque, no chart.** Weights pull 0.052 % light in Rockford (gravity and air), more than MP-14 6.1 allows for everything. I put the correction in the metal: the arms are 24.0115 and 30.0144.

- **Outriggers under TF-1187.** As it sits, 200 lb at 30 in tips it over. With 70 in outriggers every load hangs inside the feet. Nothing goes in the floor.

- **Uncertainty is 0.021 % at worst, against 0.050 % allowed,** over the whole temperature range the logger has seen.

- **All material and hardware is on Kyle’s list.** Nothing to buy and no outside work.

##### What has to happen

| **Who**          | **What**                                                                                                                                                                | **When**       |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **You**          | Ship 4710. Dec 25 is the last date that still makes January 29.                                                                                                         | Fri 12/18      |
| **You**          | Name a checker for the prints and have them signed. CHECKED is blank, and DRAWN needs initials.                                                                         | Before 12/18   |
| **You**          | Book the CMM for TF-2641 and TF-2642, then release the fixture (MP-14 6.2). No calibrations before that.                                                                | After shutdown |
| **Kyle, Marvin** | Do not round the arm lengths. Keep the second RS-0107 bar until the CMM report is in. Tell us if it looks like more than your 40 hours; I have not estimated it.        | By 12/18       |
| **Liam**         | Stand 6 is without its transducer about five weeks. Your 100s and 500s can be done here in February and March once the fixture is released.                             | Now            |
| **Frank**        | Stand goes 39 in off column C-4, feet only. Keep the convector steady during runs if you can: the nook now swings about 7 °F a day, up from 2. The fixture can take it. | January        |

##### Your call

Every RFX-100 and RFX-500 size has a spare; the 1000 does not. A spare 1000 would end Stand 6’s downtime for good. The other route is a second, one-sided 60 in beam using the same 200 lb. It works on paper, but it sticks out of the nook and has to be swung around between CW and CCW, so you would have to rule on MP-14 4.2 and Kyle would have a second beam. I have not drawn it.
