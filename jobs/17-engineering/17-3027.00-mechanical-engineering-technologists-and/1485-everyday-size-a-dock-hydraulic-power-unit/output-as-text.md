# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-014\_F-07\_equipment\_capacity\_data\_sheet.docx

[Open the file](output/26-014_F-07_equipment_capacity_data_sheet.docx) · Word document, 41 KB

**Brunot Fluid Power LLC**

**F-07 Equipment Capacity Data Sheet for Engineering Approval**

| **Job no.**     | 26-014 (work order 26-014-03)                                     | **Customer**              | Glenwood Bend Terminal Co.          |
|-----------------|-------------------------------------------------------------------|---------------------------|-------------------------------------|
| **System**      | Dock HPU, serving two barge haul winches, boom luff and feed gate | **Data sheet rev / date** | Rev 0 / 2/12/2026                   |
| **Prepared by** | Kyle Drummond                                                     | **Calculation file**      | 26-014_HPU_sizing_calculations.xlsx |

**1. Design basis**

| **Item**                                     | **Value**                                                                                                   | **Source**                                               |
|----------------------------------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Haul line pull and speeds                    | 14,000 lb at 35 ft/min shift haul and 10 ft/min creep haul, rope layers 1 to 3                              | GBT-26-003 Rev 0, sec. 2                                 |
| Boom load and travel time                    | 24,880 lb max per cylinder, two cylinders, 48 in stroke in 40 s up or down                                  | P. Rojas boom cylinder loads 2/6/2026; GBT-26-003 sec. 2 |
| Gate load and times                          | 12,000 lb to close, 7,500 lb to open, 6 s each way. Power failure: one close in 4 s at 12,000 lb, pump dead | GBT-26-003 sec. 2; F. Kelly email 2/4/2026, item 5       |
| Air temperature at HPU / max oil temperature | 95°F air / 140°F oil                                                                                        | F. Kelly email, item 3; ES-04 6.3                        |
| Electrical supply and motor limit            | 480 V, 3 ph, 60 Hz. 60 hp at 460 V is the most the spare MCC bucket takes                                   | GBT-26-003 sec. 4; F. Kelly email, item 4                |
| Fluid                                        | ISO VG 46 mineral anti-wear                                                                                 | GBT-26-003 sec. 4                                        |

**2. Operating modes**

| **Mode**                | **Functions moving**     | **Flow (gpm)** | **Pump outlet (psi)** | **Shaft hp** | **Continuous or short-time** |
|-------------------------|--------------------------|----------------|-----------------------|--------------|------------------------------|
| 1\. Tow make-up         | Haul at 35 ft/min        | 20.4           | 2,382                 | 32.5         | Continuous, up to an hour    |
| 2\. Shift               | Haul at 35 ft/min + boom | 32.6           | 2,382                 | 52.1         | Short-time, one 40 s stroke  |
| 3\. Loading             | Creep haul + boom + gate | 27.9           | 2,319                 | 43.3         | Short-time                   |
| 4\. Loading, creep only | Creep haul at 10 ft/min  | 5.8            | 2,319                 | 9.1          | Continuous                   |

**3. Equipment capacities**

[TABLE]

**4. Settings**

| **Pump compensator (psi)** | **Main relief (psi)** | **Pump volume stop (gpm)** | **Accumulator precharge (psig)** |
|----------------------------|-----------------------|----------------------------|----------------------------------|
| 2,600                      | 2,850                 | 35.9                       | 1,080                            |

**5. Lines**

| **Line**                    | **Flow (gpm)**               | **Size**              | **Velocity (ft/s)**       | **Loss out and back (psi)** |
|-----------------------------|------------------------------|-----------------------|---------------------------|-----------------------------|
| Suction                     | 35.9                         | 2 in hose             | 3.7                       | Not in Table 2              |
| Pressure main               | 35.9                         | 1-1/2 in tube         | 10.4                      | 2.2 (one way)               |
| Return main                 | 35.9                         | 2 in tube             | 5.8                       | 0.5 (one way)               |
| WH-1 and WH-2 working lines | 20.4                         | 1-1/4 in tube, both   | 8.6                       | WH-1 88, WH-2 44            |
| Boom working lines          | 12.2 bore side, 7.8 rod side | 1 in tube, both lines | 8.2                       | 70                          |
| Gate working lines          | 14.7 emergency, 9.8 normal   | 1 in tube, both lines | 9.8 emergency, 6.5 normal | 77 emergency, 52 normal     |

**6. Notes for the approving engineer**

[TABLE]

**7. Engineering approval (engineer completes)**

| **Approved / approved as noted / returned** |     | **PE signature** |     |
|---------------------------------------------|-----|------------------|-----|
| **Comments**                                |     | **Date**         |     |

## 26-014\_HPU\_sizing\_calculations.xlsx

[Open the file](output/26-014_HPU_sizing_calculations.xlsx) · Excel workbook, 64 KB

**Sheet: Summary**

| HPU sizing: results and checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |
| Black = formula. Everything here is carried from the sheets behind it. Margin = rated / required - 1. "OK, close" = passes with less than 10% margin. |   |   |   |   |   |   |
| Picks |   |   |   |   |   |   |
| Item | Required | Picked | Rated | Margin | Governed by | Check |
| Boom luff cylinder bore (2) | 14.55 sq in each | MC-5-3-48 | 19.64 sq in, 1,334 psi at load | 0.3495 | 1,800 psi max at the highest load in the stroke. ES-04 2.1 | OK |
| Boom luff cylinder rod | SF 3.5, 2.97 in rod | 3 in rod | SF 3.62 | 0.0344 | Buckling at full extension, pin to pin. ES-04 2.2 | OK, close |
| Winch motor, pressure | 1,993 psi | Existing, 17.9 cu in/rev | 2,250 psi continuous | 0.1288 | 14,000 lb on third layer | OK |
| Winch motor, speed | 247 rpm | Existing | 390 rpm continuous | 0.5778 | 35 ft/min on first layer | OK |
| Pump | 35.9 gpm, 4.98 cu in/rev | VP-85LS | 37.4 gpm, 5.19 cu in/rev | 0.0419 | Mode 2, shift haul + boom, x 1.10. ES-04 4.2 | OK, close |
| Electric motor, short-time | 52.1 hp | EM-50 | 50 hp nameplate, 55 hp short-time | 0.0558 | Mode 2, one 40 s boom stroke. ES-04 5.2 | OK, close |
| Electric motor, continuous | 32.5 hp | EM-50 | 50 hp nameplate | 0.5364 | Mode 1, tow make-up. ES-04 5.2 | OK |
| Reservoir | 107.6 gal | RT-120 | 120 gal working | 0.1149 | 3 min of design flow. ES-04 6.1 | OK |
| Oil cooler | 0.319 hp/°F | AC-40 | 0.402 hp/°F at 20.4 gpm | 0.2584 | Mode 1 heat, 95°F air, 140°F oil, 15% fouling. ES-04 6.3 | OK |
| Return filter | 71.8 gpm | RF-90 | 90 gpm, 10 micron | 0.2543 | 2 x design flow. ES-04 6.2 | OK |
| Gate accumulator | 5.57 gal gas volume | BA-10 | 9.2 gal gas volume | 0.6506 | 4 s close against 12,000 lb, pump dead. ES-04 8 | OK |
| Settings |   |   |   |   |   |   |
| Setting | Value |   | Basis |   |   |   |
| Pump compensator | 2600 |   | Highest outlet + 200, up to next 50 |   |   |   |
| Main relief | 2850 |   | Compensator + 250, limit 3,000 |   |   |   |
| Pump volume stop | 35.9 |   | Design flow, set at test |   |   |   |
| Accumulator precharge | 1080 |   | 0.9 x P1 |   |   |   |
| Operating modes |   |   |   |   |   |   |
| Mode | Functions moving | Flow (gpm) | Pump outlet (psi) | Shaft hp | Duty |   |
| 1. Tow make-up | Haul at 35 ft/min | 20.3762 | 2381.68 | 32.5445 | Continuous. Up to an hour |   |
| 2. Shift | Haul at 35 ft/min + boom | 32.6162 | 2381.68 | 52.094 | Short-time. One 40 s boom stroke |   |
| 3. Loading | Creep haul + boom + gate | 27.8538 | 2318.66 | 43.3102 | Short-time. One boom stroke, 6 s gate |   |
| 4. Loading, creep only | Creep haul at 10 ft/min | 5.8218 | 2318.66 | 9.0524 | Continuous |   |
| Lines |   |   |   |   |   |   |
| Line | Flow (gpm) | Size | Velocity (ft/s) | Loss (psi) | Basis |   |
| Suction | 35.8778 | 2 in hose | 3.664 |   | 4 ft/s limit |   |
| Pressure main | 35.8778 | 1-1/2 in | 10.3844 | 2.1661 | 15 ft/s limit. 1-1/4 in just misses. Loss one way |   |
| Return main | 35.8778 | 2 in | 5.7682 | 0.524 | 10 ft/s limit. 1-1/2 in just misses. Loss one way |   |
| WH-1 working lines | 20.3762 | 1-1/4 in | 8.6316 | 88.3309 | 200 psi limit. 1 in loses too much at 170 ft |   |
| WH-2 working lines | 20.3762 | 1-1/4 in | 8.6316 | 44.1654 | Same tube as WH-1 |   |
| Boom working lines | 12.24 | 1 in | 8.1763 | 69.9859 | 200 psi limit. 3/4 in does not pass |   |
| Gate working lines, normal | 9.792 | 1 in | 6.541 | 51.6257 |   |   |
| Gate working lines, emergency | 14.688 | 1 in | 9.8116 | 77.498 | Emergency flow sets the size |   |
| Assumptions |   |   |   |   |   |   |
| Creep haul is at the full 14,000 lb pull. GBT-26-003 gives one pull for both speeds. |   |   |   |   |   |   |
| Mode 3 is short-time because the boom moves one stroke at most and the gate moves 6 s (F. Kelly item 2). |   |   |   |   |   |   |
| The accumulator is mounted at the HPU and is recharged with nothing else moving, so no charging flow is added to the modes. |   |   |   |   |   |   |
| Boom tubing is one size, both lines. Loss is taken to the tee. Line losses are at 110°F oil, per Table 2. Cold start is not checked. |   |   |   |   |   |   |
| Winch motor displacement, pressure and speed ratings come from the 2023 rebuild invoice, not the plate. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs from the customer, the survey and the boom load sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | Remarks | Source |
| Blue on cream = typed in from the source named on that line. Black = formula. Green = carried from another sheet. Change a blue cell and everything follows, picks included. |   |   |   |   |   |
| Customer requirement |   |   |   |   |   |
| N1 | Haul line pull | 14000 | lb | Full pull at any layer, either winch | GBT-26-003 Rev 0, sec. 2 |
| N2 | Shift haul speed, minimum | 35 | ft/min | Met together with full pull | GBT-26-003 Rev 0, sec. 2 |
| N3 | Creep haul speed while loading | 10 | ft/min |   | GBT-26-003 Rev 0, sec. 2 |
| N4 | Working travel | 380 | ft |   | GBT-26-003 Rev 0, sec. 2 |
| N5 | Rope layers in use | 3 |   | First through third | GBT-26-003 Rev 0, sec. 2; M. Rice survey 1/29/2026, Winches row 10 |
| N6 | Boom time, full travel | 40 | s | -8 to +38 deg, same time down | GBT-26-003 Rev 0, sec. 2 |
| N7 | Gate load, closing | 12000 | lb | Cylinder extends to close | GBT-26-003 Rev 0, sec. 2 |
| N8 | Gate load, opening | 7500 | lb | Cylinder retracts to open | GBT-26-003 Rev 0, sec. 2 |
| N9 | Gate time, open or close | 6 | s |   | GBT-26-003 Rev 0, sec. 2 |
| N10 | Gate time, power failure close | 4 | s | 12,000 lb from stored pressure, pump dead | GBT-26-003 Rev 0, sec. 2; still wanted, F. Kelly email 2/4/2026 item 5 |
| N11 | Air at HPU, summer | 95 | °F |   | F. Kelly email 2/4/2026 item 3 |
| N12 | Largest motor the spare MCC bucket takes | 60 | hp | 460 V. Larger needs a new section | F. Kelly email 2/4/2026 item 4 (G. Garcia) |
| Existing winches, WH-1 and WH-2 alike |   |   |   |   |   |
| N13 | Drum barrel diameter | 16 | in | Taped, agrees with plate | M. Rice survey 1/29/2026, Winches tab |
| N14 | Drum face between flanges | 26 | in | Used for the rope capacity check only | M. Rice survey 1/29/2026, Winches tab |
| N15 | Rope diameter | 0.875 | in | 7/8 in 6x26 IWRC EIPS. Calipers .88 to .89 | M. Rice survey 1/29/2026, Winches tab |
| N16 | Gearbox ratio | 31.2 | : 1 | Plate. Triple reduction helical | M. Rice survey 1/29/2026, Winches tab |
| N17 | Gear reductions | 3 |   | Triple reduction | M. Rice survey 1/29/2026, Winches tab |
| N18 | Hydraulic motor displacement | 17.9 | cu in/rev | 2023 rebuild invoice. WH-1 plate is painted over | M. Rice survey 1/29/2026, Winches tab, row 15 |
| N19 | Hydraulic motor max pressure, continuous | 2250 | psi | Rebuild invoice sheet | M. Rice survey 1/29/2026, Winches tab |
| N20 | Hydraulic motor max speed, continuous | 390 | rpm | Rebuild invoice sheet | M. Rice survey 1/29/2026, Winches tab |
| Cylinders |   |   |   |   |   |
| N21 | Gate cylinder bore (stays) | 4 | in |   | M. Rice survey 1/29/2026, Boom and gate tab |
| N22 | Gate cylinder rod | 2 | in |   | M. Rice survey 1/29/2026, Boom and gate tab |
| N23 | Gate cylinder stroke | 18 | in |   | M. Rice survey 1/29/2026, Boom and gate tab |
| N24 | Boom cylinders | 2 |   | Share the load equally | Boom cylinder loads, P. Rojas 2/6/2026, note 1 |
| N25 | Boom cylinder stroke | 48 | in |   | Boom cylinder loads, note 3 |
| N26 | Boom pin to pin, retracted | 64.4 | in |   | Boom cylinder loads, note 3 |
| Line runs, one way, straight wheel readings with no fittings allowance |   |   |   |   |   |
| N27 | WH-1 upstream winch | 170 | ft | Two expansion loops included | M. Rice survey 1/29/2026, Line runs tab |
| N28 | WH-2 downstream winch | 85 | ft |   | M. Rice survey 1/29/2026, Line runs tab |
| N29 | Boom cylinders, to the tee | 110 | ft | Hose tails included | M. Rice survey 1/29/2026, Line runs tab |
| N30 | Gate cylinder | 95 | ft |   | M. Rice survey 1/29/2026, Line runs tab |
| N31 | Pressure main | 6 | ft |   | M. Rice survey 1/29/2026, Line runs tab |
| N32 | Return main | 8 | ft |   | M. Rice survey 1/29/2026, Line runs tab |
| Boom loads, per cylinder (P. Rojas 2/6/2026, used as given) |   |   |   |   |   |
| Line | Boom angle (deg) | Load (lb) |   | Pin to pin (in) |   |
| N33 | -8 | 24510 | lb | 64.4 | Boom cylinder loads, table |
| N34 | -5 | 24590 | lb | 67.7 | Boom cylinder loads, table |
| N35 | 0 | 24720 | lb | 73.2 | Boom cylinder loads, table |
| N36 | 5 | 24830 | lb | 78.7 | Boom cylinder loads, table |
| N37 | 10 | 24880 | lb | 84.2 | Boom cylinder loads, table |
| N38 | 15 | 24860 | lb | 89.5 | Boom cylinder loads, table |
| N39 | 20 | 24740 | lb | 94.7 | Boom cylinder loads, table |
| N40 | 25 | 24520 | lb | 99.9 | Boom cylinder loads, table |
| N41 | 30 | 24170 | lb | 104.8 | Boom cylinder loads, table |
| N42 | 35 | 23680 | lb | 109.6 | Boom cylinder loads, table |
| N43 | 38 | 23310 | lb | 112.4 | Boom cylinder loads, table |

**Sheet: ES-04**

| ES-04 Rev F rules and constants used |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | Remarks | Source |
| Table 1 efficiencies |   |   |   |   |   |
| R1 | Pump, volumetric | 0.94 |   |   | ES-04 Table 1 |
| R2 | Pump, overall | 0.87 |   |   | ES-04 Table 1 |
| R3 | Hydraulic motor, volumetric | 0.94 |   |   | ES-04 Table 1 |
| R4 | Hydraulic motor, mechanical | 0.9 |   |   | ES-04 Table 1 |
| R5 | Gearing, each reduction | 0.97 |   |   | ES-04 Table 1 |
| R6 | Drum bearings | 0.98 |   |   | ES-04 Table 1 |
| R7 | Cylinder, force | 0.95 |   | Leakage taken as zero | ES-04 Table 1 |
| R8 | Electric motor speed at load | 1770 | rpm | 4 pole | ES-04 Table 1 |
| Limits and allowances |   |   |   |   |   |
| R9 | Cylinder load pressure, max | 1800 | psi | At the highest load | ES-04 2.1 |
| R10 | Steel modulus E | 29000000 | psi |   | ES-04 2.2 |
| R11 | Rod buckling safety factor, min | 3.5 |   | Euler, pinned both ends | ES-04 2.2 |
| R12 | Filter, valve and cooler allowance | 300 | psi |   | ES-04 3.1 |
| R13 | Compensator above highest outlet | 200 | psi | Then round up to the next 50 | ES-04 3.3 |
| R14 | Relief above compensator | 250 | psi |   | ES-04 3.3 |
| R15 | Relief, max | 3000 | psi |   | ES-04 3.3 |
| R16 | Design flow factor | 1.1 |   |   | ES-04 4.2 |
| R17 | Short-time motor load factor | 1.1 |   | Under 5 minutes at a stretch | ES-04 5.2 |
| R18 | Reservoir minutes of design flow | 3 | min |   | ES-04 6.1 |
| R19 | Return filter factor | 2 |   | x design flow, 10 micron | ES-04 6.2 |
| R20 | Cooler fouling factor | 1.15 |   |   | ES-04 6.3 |
| R21 | Tank oil temperature, max | 140 | °F |   | ES-04 6.3 |
| R22 | Velocity limit, suction | 4 | ft/s |   | ES-04 7.1 |
| R23 | Velocity limit, pressure and working | 15 | ft/s |   | ES-04 7.1 |
| R24 | Velocity limit, return main | 10 | ft/s |   | ES-04 7.1 |
| R25 | Working line loss, max, out and back | 200 | psi |   | ES-04 7.2 |
| R26 | Fittings factor on length | 1.25 |   |   | ES-04 7.2 |
| R27 | Accumulator oil factor | 1.25 |   |   | ES-04 8.1 |
| R28 | Accumulator highest pressure P2 | 1900 | psig | Low-charge alarm setting | ES-04 8.2 |
| R29 | Dump valve allowance | 100 | psi |   | ES-04 8.3 |
| R30 | Precharge factor on P1 | 0.9 |   |   | ES-04 8.4 |
| R31 | Adiabatic exponent n | 1.4 |   |   | ES-04 8.4 |
| Unit constants |   |   |   |   |   |
| R32 | Cubic inches per gallon | 231 | cu in |   | Definition |
| R33 | Hydraulic hp constant | 1714 |   | hp = gpm x psi / 1,714 | 33,000 x 12 / 231 |
| R34 | Atmospheric pressure | 14.7 | psi | Gauge to absolute | Standard |

**Sheet: ES-04 Table 2**

| ES-04 Rev F Table 2, as issued |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 2: psi per 100 ft of straight tube, ISO VG 46 at 110°F (ES-04 7.2) |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Tube OD (in)  /  flow (gpm) | 5 | 7.5 | 10 | 12.5 | 15 | 17.5 | 20 | 25 | 30 | 35 | 40 |
| R35 | 1/2 | 181.7 | 272.5 | 363.4 | 783.8 | 1078 | 1412 | 1784 | 2636 | 3627 | 4751 | 6001 |
| R36 | 3/4 | 40.8 | 61.2 | 81.6 | 102 | 122.4 | 239.6 | 302.7 | 447.3 | 615.5 | 806.1 | 1018 |
| R37 | 1 | 12.7 | 19 | 25.4 | 31.7 | 38.1 | 44.4 | 50.8 | 111.8 | 153.8 | 201.4 | 254.4 |
| R38 | 1-1/4 | 5.1 | 7.7 | 10.2 | 12.8 | 15.3 | 17.9 | 20.4 | 25.5 | 52.1 | 68.3 | 86.3 |
| R39 | 1-1/2 | 2.4 | 3.6 | 4.8 | 6 | 7.1 | 8.3 | 9.5 | 11.9 | 14.3 | 27.6 | 34.9 |
| R40 | 2 | 0.7 | 1.1 | 1.5 | 1.8 | 2.2 | 2.6 | 2.9 | 3.7 | 4.4 | 5.1 | 5.9 |

**Sheet: ES-04A**

| ES-04A standard components, rev 1/5/2026 (copied in for the picks) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |
| Copied from ES-04A\_standard\_components.xlsx with nothing changed, except that cylinder rod sizes are split into columns so formulas can read them. |   |   |   |   |   |   |
| Pumps |   |   |   |   |   |   |
| Cat. no. | Displacement (cc/rev) | Displacement (cu in/rev) | Max pressure continuous (psi) | Max speed (rpm) | Mount |   |
| VP-45LS | 45 | 2.75 | 4000 | 2600 | SAE B |   |
| VP-63LS | 63 | 3.84 | 4000 | 2600 | SAE C |   |
| VP-71LS | 71 | 4.33 | 4000 | 2500 | SAE C |   |
| VP-85LS | 85 | 5.19 | 4000 | 2400 | SAE C |   |
| VP-100LS | 100 | 6.1 | 4000 | 2300 | SAE C |   |
| VP-140LS | 140 | 8.54 | 4000 | 2100 | SAE D |   |
| Electric motors, TEFC, 460 V 3 ph 60 Hz, C-face |   |   |   |   |   |   |
| Cat. no. | Nameplate hp | Full load amps | Frame | Speed (rpm) |   |   |
| EM-20 | 20 | 27 | 256TC | 1770 |   |   |
| EM-25 | 25 | 34 | 284TC | 1770 |   |   |
| EM-30 | 30 | 40 | 286TC | 1770 |   |   |
| EM-40 | 40 | 52 | 324TC | 1770 |   |   |
| EM-50 | 50 | 65 | 326TC | 1770 |   |   |
| EM-60 | 60 | 77 | 364TC | 1770 |   |   |
| EM-75 | 75 | 96 | 365TC | 1770 |   |   |
| Reservoirs |   |   |   |   |   |   |
| Cat. no. | Working volume (gal) | L x W x H (in) |   |   |   |   |
| RT-60 | 60 | 42 x 24 x 24 |   |   |   |   |
| RT-80 | 80 | 48 x 26 x 26 |   |   |   |   |
| RT-100 | 100 | 54 x 28 x 27 |   |   |   |   |
| RT-120 | 120 | 60 x 30 x 28 |   |   |   |   |
| RT-150 | 150 | 66 x 32 x 30 |   |   |   |   |
| RT-200 | 200 | 72 x 38 x 32 |   |   |   |   |
| Air-oil coolers, hp per °F (oil in minus air in) |   |   |   |   |   |   |
| Cat. no. | At 10 gpm | At 20 gpm | At 30 gpm | At 40 gpm | Max flow (gpm) | Fan hp |
| AC-12 | 0.09 | 0.12 | 0.14 | 0.15 | 40 | 0.5 |
| AC-26 | 0.19 | 0.25 | 0.28 | 0.3 | 60 | 0.75 |
| AC-40 | 0.29 | 0.4 | 0.45 | 0.49 | 80 | 1 |
| AC-58 | 0.41 | 0.57 | 0.66 | 0.72 | 80 | 1.5 |
| AC-85 | 0.56 | 0.83 | 0.97 | 1.06 | 100 | 2 |
| Bladder accumulators, 3,000 psi, ASME |   |   |   |   |   |   |
| Cat. no. | Nominal size (gal) | Actual gas volume (gal) | Max discharge (gpm) |   |   |   |
| BA-2.5 | 2.5 | 2.4 | 150 |   |   |   |
| BA-5 | 5 | 4.9 | 150 |   |   |   |
| BA-10 | 10 | 9.2 | 150 |   |   |   |
| BA-15 | 15 | 14 | 150 |   |   |   |
| Return filters, 10 micron |   |   |   |   |   |   |
| Cat. no. | Rated flow (gpm) | Port |   |   |   |   |
| RF-40 | 40 | 1 in NPT |   |   |   |   |
| RF-60 | 60 | 1-1/4 in NPT |   |   |   |   |
| RF-90 | 90 | 1-1/2 in SAE flange |   |   |   |   |
| RF-120 | 120 | 2 in SAE flange |   |   |   |   |
| Mill-type cylinders, 3,000 psi, clevis both ends |   |   |   |   |   |   |
| Bore (in) | Bore area (sq in) | Rod 1 (in) | Rod 2 (in) | Rod 3 (in) | Rod 4 (in) | Cat. no. |
| 3.25 | 8.296 | 1.375 | 1.75 | 2 |   | MC-325 |
| 4 | 12.566 | 1.75 | 2 | 2.5 |   | MC-4 |
| 5 | 19.635 | 2 | 2.5 | 3 | 3.5 | MC-5 |
| 6 | 28.274 | 2.5 | 3 | 3.5 | 4 | MC-6 |
| 7 | 38.485 | 3 | 3.5 | 4 | 5 | MC-7 |
| Carbon steel tube |   |   |   |   |   |   |
| OD (in) | Wall (in) | ID (in) | Working pressure 4:1 (psi) |   |   |   |
| 1/2 | 0.049 | 0.402 | 2950 |   |   |   |
| 3/4 | 0.083 | 0.584 | 3350 |   |   |   |
| 1 | 0.109 | 0.782 | 3300 |   |   |   |
| 1-1/4 | 0.134 | 0.982 | 3250 |   |   |   |

… (8 more rows in the original file)

**Sheet: Winch**

| Winch: pressure and flow at the existing hydraulic motors |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |
| By rope layer (ES-04 2.3: stacked, not nested, to rope centerline) |   |   |   |   |   |   |
| Line | Item | Layer 1 | Layer 2 | Layer 3 | How it is worked | Source |
| W1 | Pitch diameter (in) | 16.875 | 18.625 | 20.375 | Drum + rope + 2 x rope x (layer - 1) | ES-04 2.3 |
| W2 | Drum torque at full pull (lb-in) | 118125 | 130375 | 142625 | Pull x pitch diameter / 2 |   |
| W3 | Drum to motor efficiency | 0.8944 |   |   | Drum bearings x gearing^3 | ES-04 Table 1 |
| W4 | Hydraulic motor torque (lb-in) | 4232.98 | 4671.95 | 5110.93 | Drum torque / (ratio x efficiency) |   |
| W5 | Hydraulic motor pressure (psi) | 1650.94 | 1822.14 | 1993.35 | Torque x 2 pi / (displacement x mech. eff.) |   |
| W6 | Drum speed at shift haul (rpm) | 7.9224 | 7.178 | 6.5615 | Speed x 12 / (pi x pitch diameter) |   |
| W7 | Hydraulic motor speed (rpm) | 247.178 | 223.953 | 204.718 | Drum rpm x ratio |   |
| W8 | Flow at shift haul (gpm) | 20.3762 | 18.4617 | 16.876 | rpm x displacement / 231 / vol. eff. |   |
| W9 | Flow at creep haul (gpm) | 5.8218 | 5.2748 | 4.8217 | Shift flow x creep speed / shift speed |   |
| What the winch asks for, worst layer for each |   |   |   |   |   |   |
| Line | Item | Value | Unit |   | How it is worked | Source |
| W10 | Motor load pressure | 1993.35 | psi |   | Highest of W5. Third layer, full pull | ES-04 2.3 |
| W11 | Motor speed | 247.178 | rpm |   | Highest of W7. First layer, shift haul | ES-04 2.3 |
| W12 | Haul flow, shift speed | 20.3762 | gpm |   | Highest of W8. First layer | ES-04 2.3 |
| W13 | Haul flow, creep speed | 5.8218 | gpm |   | Highest of W9. First layer | ES-04 2.3 |
| Check of the existing motors |   |   |   |   |   |   |
| W14 | Pressure margin, rated over required | 0.1288 |   |   | Continuous rating / W10 - 1 | M. Rice survey 1/29/2026, Winches tab |
| W15 | Speed margin, rated over required | 0.5778 |   |   | Continuous rating / W11 - 1 | M. Rice survey 1/29/2026, Winches tab |
| W16 | Existing motors | OK |   |   | Both within the continuous rating |   |

**Sheet: Cylinders**

| Boom and gate cylinders |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | How it is worked | Source |
| Boom luff cylinders: bore |   |   |   |   |   |
| C1 | Highest load in the stroke, each | 24880 | lb | Largest in the load table (+10 deg) | Boom cylinder loads 2/6/2026 |
| C2 | Bore area needed, each | 14.5497 | sq in | C1 / (0.95 x 1,800) | ES-04 2.1 |
| C3 | Row of the first bore that is big enough | 3 |   | Counts listed areas below C2, plus one | ES-04A Cylinders |
| C4 | Bore picked | 5 | in | Next standard size up | ES-04A Cylinders |
| C5 | Bore area | 19.635 | sq in |   | ES-04A Cylinders |
| C6 | Load pressure at the picked bore | 1333.82 | psi | C1 / (0.95 x C5). Limit 1,800 | ES-04 2.1 |
| C7 | Load pressure one bore smaller | 2084.15 | psi | Over 1,800 means the smaller bore does not pass | ES-04 2.1 |
| Boom luff cylinders: rod |   |   |   |   |   |
| C8 | Length pin to pin, fully extended | 112.4 | in | Retracted length + stroke. Agrees with the load table at +38 deg | Boom cylinder loads, note 3 |
| C9 | Rod diameter needed | 2.9747 | in | From SF x F = pi² E I / L², with I = pi d^4 / 64. Highest load held at full extension | ES-04 2.2 |
| C10 | Column of the first rod that is big enough | 3 |   | Rods listed for the picked bore | ES-04A Cylinders |
| C11 | Rod picked | 3 | in | Next standard rod up | ES-04A Cylinders |
| C12 | Buckling safety factor at the picked rod | 3.6205 |   | Limit 3.5 or better | ES-04 2.2 |
| C13 | Safety factor one rod smaller | 1.746 |   | Under 3.5 means the smaller rod does not pass | ES-04 2.2 |
| C14 | Rod side area | 12.5664 | sq in | Bore area - rod area |   |
| C15 | Order number | MC-5-3-48 |   | Catalog prefix - rod - stroke. Two required | ES-04A Cylinders, example |
| Boom flow, both cylinders moving |   |   |   |   |   |
| C16 | Bore side flow | 12.24 | gpm | 2 x C5 x 48 / 40 s x 60 / 231. Raising, pump flow | GBT-26-003 Rev 0, sec. 2 |
| C17 | Rod side flow | 7.8336 | gpm | Same with C14. Lowering takes this from the pump, so raising governs | GBT-26-003 Rev 0, sec. 2 |
| Feed gate cylinder (existing) |   |   |   |   |   |
| C18 | Bore area | 12.5664 | sq in |   | M. Rice survey 1/29/2026, Boom and gate tab |
| C19 | Rod side area | 9.4248 | sq in |   | M. Rice survey 1/29/2026, Boom and gate tab |
| C20 | Load pressure, closing | 1005.19 | psi | 12,000 / (0.95 x C18) | ES-04 Table 1 |
| C21 | Load pressure, opening | 837.658 | psi | 7,500 / (0.95 x C19) | ES-04 Table 1 |
| C22 | Flow, closing in 6 s | 9.792 | gpm | Bore side | GBT-26-003 Rev 0, sec. 2 |
| C23 | Rod side flow at 6 s | 7.344 | gpm | Opening takes this from the pump, so closing governs | GBT-26-003 Rev 0, sec. 2 |
| C24 | Emergency flow, closing in 4 s | 14.688 | gpm | Bore side, from the accumulator | GBT-26-003 Rev 0, sec. 2 |
| C25 | Emergency flow, rod side | 11.016 | gpm | Back to tank | GBT-26-003 Rev 0, sec. 2 |

**Sheet: Lines**

| Lines: size, velocity and loss |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Velocity = gpm x 231 / 60 / 12 / tube area. Loss = psi per 100 ft x length with 25% fittings / 100 (ES-04 7.1, 7.2). Each block tries every tube in ES-04A. The pick is the smallest that passes both limits: 15 ft/s and 200 psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| psi per 100 ft is read between two flow columns of ES-04 Table 2. The first line of each block gives the lower column number and how far past it the flow sits (0 to 1), for flow out and flow back. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Out = the side the pump (or accumulator) feeds. Winch flow back is taken equal to flow out. For cylinders, rod side flow is used in the rod side line. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WH-1 working lines, shift haul. The longer winch run sets both winches (ES-04 7.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L1 | Table 2 column and fraction: out, then back | 7 | 0.0752 | 7 | 0.0752 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Passes? |
| L2 | 1/2 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 0.402 | 51.5064 | 1848.11 | 1848.11 | 3927.23 | 3927.23 | 7854.45 | No |
| L3 | 3/4 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 0.584 | 24.4055 | 313.58 | 313.58 | 666.357 | 666.357 | 1332.72 | No |
| L4 | 1 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 0.782 | 13.6113 | 55.3898 | 55.3898 | 117.703 | 117.703 | 235.406 | No |
| L5 | 1-1/4 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 0.982 | 8.6316 | 20.7837 | 20.7837 | 44.1654 | 44.1654 | 88.3309 | Yes |
| L6 | 1-1/2 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 1.188 | 5.8977 | 9.6806 | 9.6806 | 20.5712 | 20.5712 | 41.1425 | Yes |
| L7 | 2 in tube | 170 | 212.5 | 20.3762 | 20.3762 | 1.594 | 3.2759 | 2.9602 | 2.9602 | 6.2904 | 6.2904 | 12.5808 | Yes |
| L8 | Smallest tube that passes: row in block, size | 4 | 1-1/4 in |   |   |   |   |   |   |   |   |   |   |
| WH-2 working lines, shift haul (loss only, same tube as WH-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L9 | Table 2 column and fraction: out, then back | 7 | 0.0752 | 7 | 0.0752 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Within limits? |
| L10 | 1/2 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 0.402 | 51.5064 | 1848.11 | 1848.11 | 1963.61 | 1963.61 | 3927.23 | No |
| L11 | 3/4 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 0.584 | 24.4055 | 313.58 | 313.58 | 333.179 | 333.179 | 666.357 | No |
| L12 | 1 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 0.782 | 13.6113 | 55.3898 | 55.3898 | 58.8516 | 58.8516 | 117.703 | Yes |
| L13 | 1-1/4 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 0.982 | 8.6316 | 20.7837 | 20.7837 | 22.0827 | 22.0827 | 44.1654 | Yes |
| L14 | 1-1/2 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 1.188 | 5.8977 | 9.6806 | 9.6806 | 10.2856 | 10.2856 | 20.5712 | Yes |
| L15 | 2 in tube | 85 | 106.25 | 20.3762 | 20.3762 | 1.594 | 3.2759 | 2.9602 | 2.9602 | 3.1452 | 3.1452 | 6.2904 | Yes |
| WH-1 working lines, creep haul (loss only) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L16 | Table 2 column and fraction: out, then back | 1 | 0.3287 | 1 | 0.3287 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Within limits? |
| L17 | 1/2 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 0.402 | 14.7161 | 211.547 | 211.547 | 449.537 | 449.537 | 899.074 | No |
| L18 | 3/4 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 0.584 | 6.973 | 47.5057 | 47.5057 | 100.95 | 100.95 | 201.899 | No |
| L19 | 1 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 0.782 | 3.8889 | 14.7709 | 14.7709 | 31.3881 | 31.3881 | 62.7762 | Yes |
| L20 | 1-1/4 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 0.982 | 2.4662 | 5.9546 | 5.9546 | 12.6536 | 12.6536 | 25.3072 | Yes |
| L21 | 1-1/2 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 1.188 | 1.685 | 2.7945 | 2.7945 | 5.9382 | 5.9382 | 11.8764 | Yes |
| L22 | 2 in tube | 170 | 212.5 | 5.8218 | 5.8218 | 1.594 | 0.936 | 0.8315 | 0.8315 | 1.7669 | 1.7669 | 3.5338 | Yes |
| Boom working lines, raising in 40 s |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L23 | Table 2 column and fraction: out, then back | 3 | 0.896 | 2 | 0.1334 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Passes? |
| L24 | 1/2 in tube | 110 | 137.5 | 12.24 | 7.8336 | 0.402 | 30.9399 | 740.078 | 284.63 | 1017.61 | 391.366 | 1408.97 | No |
| L25 | 3/4 in tube | 110 | 137.5 | 12.24 | 7.8336 | 0.584 | 14.6604 | 99.8784 | 63.9223 | 137.333 | 87.8931 | 225.226 | No |
| L26 | 1 in tube | 110 | 137.5 | 12.24 | 7.8336 | 0.782 | 8.1763 | 31.0448 | 19.854 | 42.6866 | 27.2993 | 69.9859 | Yes |
| L27 | 1-1/4 in tube | 110 | 137.5 | 12.24 | 7.8336 | 0.982 | 5.185 | 12.5296 | 8.0336 | 17.2282 | 11.0462 | 28.2744 | Yes |
| L28 | 1-1/2 in tube | 110 | 137.5 | 12.24 | 7.8336 | 1.188 | 3.5427 | 5.8752 | 3.7601 | 8.0784 | 5.1702 | 13.2486 | Yes |
| L29 | 2 in tube | 110 | 137.5 | 12.24 | 7.8336 | 1.594 | 1.9679 | 1.7688 | 1.1534 | 2.4321 | 1.5859 | 4.018 | Yes |
| L30 | Smallest tube that passes: row in block, size | 3 | 1 in |   |   |   |   |   |   |   |   |   |   |
| Gate working lines, normal 6 s close |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L31 | Table 2 column and fraction: out, then back | 2 | 0.9168 | 1 | 0.9376 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Passes? |
| L32 | 1/2 in tube | 95 | 118.75 | 9.792 | 7.344 | 0.402 | 24.7519 | 355.836 | 266.834 | 422.556 | 316.865 | 739.42 | No |
| L33 | 3/4 in tube | 95 | 118.75 | 9.792 | 7.344 | 0.584 | 11.7283 | 79.9025 | 59.9269 | 94.8843 | 71.1632 | 166.048 | Yes |
| L34 | 1 in tube | 95 | 118.75 | 9.792 | 7.344 | 0.782 | 6.541 | 24.8675 | 18.6068 | 29.5301 | 22.0956 | 51.6257 | Yes |
| L35 | 1-1/4 in tube | 95 | 118.75 | 9.792 | 7.344 | 0.982 | 4.148 | 9.992 | 7.5377 | 11.8655 | 8.9511 | 20.8165 | Yes |
| L36 | 1-1/2 in tube | 95 | 118.75 | 9.792 | 7.344 | 1.188 | 2.8342 | 4.7001 | 3.5251 | 5.5814 | 4.1861 | 9.7675 | Yes |
| L37 | 2 in tube | 95 | 118.75 | 9.792 | 7.344 | 1.594 | 1.5743 | 1.4667 | 1.075 | 1.7417 | 1.2766 | 3.0183 | Yes |
| L38 | Smallest tube that passes: row in block, size | 2 | 3/4 in |   |   |   |   |   |   |   |   |   |   |
| Gate working lines, 4 s emergency close from the accumulator (ES-04 7.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L39 | Table 2 column and fraction: out, then back | 4 | 0.8752 | 3 | 0.4064 |   |   |   |   |   |   |   |   |
| Line | Tube | Run one way (ft) | With fittings (ft) | Flow out (gpm) | Flow back (gpm) | Tube ID (in) | Velocity (ft/s) | psi/100 ft out | psi/100 ft back | Loss out (psi) | Loss back (psi) | Loss total (psi) | Passes? |
| L40 | 1/2 in tube | 95 | 118.75 | 14.688 | 11.016 | 0.402 | 37.1278 | 1041.28 | 534.246 | 1236.52 | 634.417 | 1870.94 | No |
| L41 | 3/4 in tube | 95 | 118.75 | 14.688 | 11.016 | 0.584 | 17.5924 | 119.854 | 89.8903 | 142.326 | 106.745 | 249.071 | No |
| L42 | 1 in tube | 95 | 118.75 | 14.688 | 11.016 | 0.782 | 9.8116 | 37.3012 | 27.9603 | 44.2952 | 33.2028 | 77.498 | Yes |
| L43 | 1-1/4 in tube | 95 | 118.75 | 14.688 | 11.016 | 0.982 | 6.222 | 14.988 | 11.2566 | 17.7982 | 13.3672 | 31.1654 | Yes |

… (37 more rows in the original file)

**Sheet: Modes**

| Pump outlet pressure and operating modes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |   |   |   |
| Pump outlet pressure by function = load pressure + line loss + 300 psi (ES-04 3.1). Static head ignored, all within 12 ft (3.2) |   |   |   |   |   |   |   |   |
| Line | Function | Load (psi) | Line loss (psi) | Allowance (psi) | Outlet (psi) |   |   | Where it comes from |
| M1 | Haul, shift speed | 1993.35 | 88.3309 | 300 | 2381.68 |   |   | Load W10, loss L47. WH-1, the longer run |
| M2 | Haul, creep speed | 1993.35 | 25.3072 | 300 | 2318.66 |   |   | Load W10, loss L49. WH-1. Full pull assumed at creep |
| M3 | Boom raising | 1333.82 | 69.9859 | 300 | 1703.8 |   |   | Load C6, loss L50. Raising governs over lowering |
| M4 | Gate closing | 1005.19 | 51.6257 | 300 | 1356.81 |   |   | Load C20, loss L51. Normal 6 s close |
| Operating modes (what moves together: F. Kelly email items 1 and 2) |   |   |   |   |   |   |   |   |
| Line | Mode | Haul (gpm) | Boom (gpm) | Gate (gpm) | Total flow (gpm) | Outlet (psi) | Shaft hp | Duty |
| M5 | 1. Tow make-up: haul at shift speed | 20.3762 | 0 | 0 | 20.3762 | 2381.68 | 32.5445 | Continuous. Up to an hour |
| M6 | 2. Shift: haul at shift speed + boom | 20.3762 | 12.24 | 0 | 32.6162 | 2381.68 | 52.094 | Short-time. One 40 s boom stroke |
| M7 | 3. Loading: creep haul + boom + gate | 5.8218 | 12.24 | 9.792 | 27.8538 | 2318.66 | 43.3102 | Short-time. One boom stroke, 6 s gate |
| M8 | 4. Loading: creep haul alone | 5.8218 | 0 | 0 | 5.8218 | 2318.66 | 9.0524 | Continuous |
| hp = gpm x psi / 1,714 / 0.87. Flow is without the 10% and all of it is at the highest outlet pressure in the mode (ES-04 5.1). Gate is shut during a shift. The paying-out winch takes no oil and both winches never pull together (GBT-26-003 sec. 3). |   |   |   |   |   |   |   |   |

**Sheet: Pump\_Motor**

| Pump, electric motor and settings |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | How it is worked | Source |
| Pump |   |   |   |   |   |
| P1 | Highest mode flow | 32.6162 | gpm | Highest of M5 to M8 | ES-04 4.1 |
| P2 | Design flow | 35.8778 | gpm | P1 x 1.10 | ES-04 4.2 |
| P3 | Displacement needed | 4.9812 | cu in/rev | P2 x 231 / (1,770 x 0.94) | ES-04 4.2 |
| P4 | Row of the first pump that is big enough | 4 |   |   | ES-04A Pumps |
| P5 | Pump picked | VP-85LS |   | Next standard size up | ES-04A Pumps |
| P6 | Displacement | 5.19 | cu in/rev |   | ES-04A Pumps |
| P7 | Flow at motor speed, full stroke | 37.3815 | gpm | P6 x 1,770 x 0.94 / 231 | ES-04 4.2 |
| P8 | Margin over design flow | 0.0419 |   | P7 / P2 - 1 |   |
| P9 | Flow from one pump size smaller | 31.1872 | gpm | Under P2 means the smaller pump does not pass. VP-71LS is short of P1 too | ES-04A Pumps |
| Electric motor |   |   |   |   |   |
| P10 | Highest continuous load | 32.5445 | hp | Higher of M5 and M8. Must be at or under nameplate | ES-04 5.2 |
| P11 | Highest short-time load | 52.094 | hp | Higher of M6 and M7. May go to 1.10 x nameplate | ES-04 5.2 |
| P12 | Nameplate needed | 47.3582 | hp | Larger of P10 and P11 / 1.10 | ES-04 5.2 |
| P13 | Row of the first motor that is big enough | 5 |   |   | ES-04A Motors |
| P14 | Motor picked | EM-50 |   | Next standard size up | ES-04A Motors |
| P15 | Nameplate | 50 | hp |   | ES-04A Motors |
| P16 | Full load amps / frame | 65 A / 326TC |   |   | ES-04A Motors |
| P17 | Mode 1 margin, nameplate over load | 0.5364 |   | P15 / P10 - 1 |   |
| P18 | Mode 2 margin, short-time limit over load | 0.0558 |   | 1.10 x P15 / P11 - 1 | ES-04 5.2 |
| P19 | Mode 2 load as a share of nameplate | 1.0419 |   | Over nameplate for one boom stroke, inside the short-time rule | ES-04 5.2 |
| P20 | Fits the spare MCC bucket | OK |   | P15 against 60 hp max | F. Kelly email 2/4/2026 item 4 |
| P21 | Short-time limit one motor size smaller | 44 | hp | Under P11 means the smaller motor does not pass | ES-04 5.2 |
| Settings |   |   |   |   |   |
| P22 | Highest pump outlet pressure | 2381.68 | psi | Highest outlet of M5 to M8 | ES-04 3.3 |
| P23 | Pump compensator | 2600 | psi | P22 + 200, up to the next 50 | ES-04 3.3 |
| P24 | Main relief | 2850 | psi | P23 + 250 | ES-04 3.3 |
| P25 | Relief within limit | OK |   | Not over 3,000 psi | ES-04 3.3 |
| P26 | Pump volume stop | 35.9 | gpm | Design flow, set at test | ES-04 4.2 |

**Sheet: Tank\_Filter\_Cooler**

| Reservoir, return filter and oil cooler |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | How it is worked | Source |
| Reservoir |   |   |   |   |   |
| T1 | Working volume needed | 107.633 | gal | 3 min x P2 | ES-04 6.1 |
| T2 | Row of the first tank that is big enough | 4 |   |   | ES-04A Reservoirs |
| T3 | Reservoir picked | RT-120 |   | Next standard size up | ES-04A Reservoirs |
| T4 | Working volume | 120 | gal |   | ES-04A Reservoirs |
| T5 | Margin | 0.1149 |   | T4 / T1 - 1 |   |
| T6 | Size L x W x H | 60 x 30 x 28 | in | Goes through the 48 x 80 in HPU house door end on, as a separate piece | ES-04A; M. Rice survey 1/29/2026, Old HPU tab row 9 |
| Return filter |   |   |   |   |   |
| T7 | Rated flow needed | 71.7557 | gpm | 2 x P2, at 10 micron | ES-04 6.2 |
| T8 | Row of the first filter that is big enough | 3 |   |   | ES-04A Return filters |
| T9 | Filter picked | RF-90 |   | Next standard size up | ES-04A Return filters |
| T10 | Rated flow | 90 | gpm |   | ES-04A Return filters |
| T11 | Margin | 0.2543 |   | T10 / T7 - 1 |   |
| Oil cooler: worst continuous mode is mode 1, tow make-up, up to an hour |   |   |   |   |   |
| T12 | Pump shaft power | 32.5445 | hp | Mode 1, M5 | ES-04 6.3 |
| T13 | Hydraulic motor output power | 20.0478 | hp | Same flow and pressure as T12: gpm x psi / 1,714 x 0.94 x 0.90. This is the winch on the third layer with the haul section set at full shift flow | ES-04 6.3, Table 1 |
| T14 | Heat into the oil | 12.4967 | hp | T12 - T13. Gear and drum losses stay out of the oil | ES-04 6.3 |
| T15 | With fouling | 14.3712 | hp | T14 x 1.15 | ES-04 6.3 |
| T16 | Oil to air difference | 45 | °F | 140 - 95 | ES-04 6.3; F. Kelly email 2/4/2026 item 3 |
| T17 | Cooler capacity needed | 0.3194 | hp/°F | T15 / T16 | ES-04 6.3 |
| T18 | Actual return flow | 20.3762 | gpm | Mode 1 return flow, not design flow | ES-04 6.3 |
| Capacity of each cooler at that return flow, interpolated between the 10, 20, 30 and 40 gpm columns of ES-04A: |   |   |   |   |   |
| Line | Cooler | hp/°F |   | Passes? |   |
| T19 | AC-12 | 0.1208 | hp/°F | No | ES-04A Coolers |
| T20 | AC-26 | 0.2511 | hp/°F | No | ES-04A Coolers |
| T21 | AC-40 | 0.4019 | hp/°F | Yes | ES-04A Coolers |
| T22 | AC-58 | 0.5734 | hp/°F | Yes | ES-04A Coolers |
| T23 | AC-85 | 0.8353 | hp/°F | Yes | ES-04A Coolers |
| Line | Item | Value | Unit | How it is worked | Source |
| T24 | Row of the first cooler that passes | 3 |   |   |   |
| T25 | Cooler picked | AC-40 |   | Next standard size up. Wide-spaced bar and plate, so no fine fins | ES-04A Coolers; GBT-26-003 sec. 4 |
| T26 | Capacity at the actual return flow | 0.4019 | hp/°F |   | ES-04A Coolers |
| T27 | Margin | 0.2584 |   |   |   |
| T28 | Tank oil temperature it settles at, 95°F day | 130.76 | °F | Air + T15 / T26, fouled |   |
| T29 | Fan | 1 | hp | 230/460 V. Fed off the lighting and small power panel | ES-04A; F. Kelly email 2/4/2026 item 4 |

**Sheet: Accumulator**

| Gate accumulator: one full close in 4 s with the pump dead |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014 Glenwood Bend Terminal Co., dock hydraulic system replacement. Work order 26-014-03. |   |   |   |   |   |
| Line | Item | Value | Unit | How it is worked | Source |
| A1 | Cylinder volume, full stroke, bore side | 0.9792 | gal | C18 x 18 / 231 | ES-04 8.1 |
| A2 | Oil needed | 1.224 | gal | A1 x 1.25 | ES-04 8.1 |
| A3 | Lowest pressure before rounding | 1182.69 | psi | C20 + L52 + 100. Accumulator taken as mounted at the HPU, so the full 95 ft run counts | ES-04 8.3 |
| A4 | Lowest pressure P1 | 1200 | psig | Up to the next 50 | ES-04 8.3 |
| A5 | Precharge P0 | 1080 | psig | 0.9 x P1 | ES-04 8.4 |
| A6 | P2, absolute | 1914.7 | psia | 1,900 + 14.7. Not the compensator setting | ES-04 8.2 |
| A7 | P1, absolute | 1214.7 | psia |   | ES-04 8.4 |
| A8 | P0, absolute | 1094.7 | psia |   | ES-04 8.4 |
| A9 | Usable oil per gallon of gas volume | 0.2196 |   | (P0/P2) x \[(P2/P1)^(1/1.4) - 1\] | ES-04 8.4 |
| A10 | Gas volume needed | 5.5738 | gal | A2 / A9 | ES-04 8.4 |
| A11 | Row of the first accumulator that is big enough | 3 |   | On actual gas volume, not nominal | ES-04A Accumulators |
| A12 | Accumulator picked | BA-10 |   | Next standard size up | ES-04A Accumulators |
| A13 | Actual gas volume | 9.2 | gal |   | ES-04A Accumulators |
| A14 | Margin | 0.6506 |   | A13 / A10 - 1 |   |
| A15 | Gas volume one size smaller | 4.9 | gal | Under A10 means the smaller size does not pass | ES-04A Accumulators |
| A16 | Discharge rate within rating | OK |   | Emergency flow against the 150 gpm rating | ES-04A Accumulators |
| A17 | Oil the picked accumulator gives from P2 to P1 | 2.0203 | gal | A13 x A9, against A2 needed |   |

… (1 more sheets in the original file: Checks)
