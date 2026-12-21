# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Reach\_4\_Crossing\_Calculations.xlsx

[Open the file](output/Reach_4_Crossing_Calculations.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| Reach 4 trenchless crossings: calculation summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Contract 2026-03. Backs the methods memo of May 20, 2026. Basis for design; sealed calculations follow from our engineer. |   |   |   |   |   |
| Result | Value | Limit | Check | Sheet | What it decides |
| Railroad, Crossing C |   |   |   |   |   |
| Uplift FS, launch at 51+80 in the dry | 1.2689 | 1.25 | OK | Shaft base | Launch from the west side |
| Deep head that takes that to 1.25 (ft) | 4220.5 | 4219.56 | CHECK: thin, rising | Shaft base | Limit column is the May 8 reading. Trigger set just below |
| Uplift FS, bid launch at 54+10 in the dry | 0.8954 | 1.25 | FAIL | Shaft base | The bid shaft would blow in |
| Uplift FS, caisson at 54+10: dug wet | 1.3429 | 1.25 | OK | Shaft base | Reception is a caisson dug under water |
| Uplift FS, caisson at 54+10: pumped out | 1.4937 | 1.25 | OK | Shaft base | Wall and plug weight carry it |
| Settlement, 60 in with 0.5 in cutters (in) | 0.3844 | 0.5 | CHECK: high case over | Settlement | Order the 0.5 in cutters |
| Settlement, 60 in with 1.0 in cutters (in) | 0.7752 | 0.5 | FAIL | Settlement | As supplied is not acceptable |
| Settlement, 48 in with 1.0 in cutters (in) | 0.6227 | 0.5 | FAIL | Settlement | Bid machine is out; it has no smaller cutters |
| Clear to gas casing after tolerance, 60 in (in) | 27.73 | 24 | OK | Casing grade | Casing axis 3 in below carrier axis |
| Clear to gas casing after tolerance, 72 in (in) | 18.73 | 24 | FAIL | Casing grade | 72 in out unless lowered 6 in; also not here after Nov 25 |
| Planned thrust (tons) | 278.424 | 800 | OK | Jacking | Thrust wall governs, not the frame |
| Brennan Lateral, Crossing B |   |   |   |   |   |
| Bed on the sewer line, March 2026 (ft) | 4210.2 | 4213.5 | CHECK: scoured | Canal | 3.3 ft below the bid drawing |
| Slurry window under the canal, in season (psf) | -351.257 | 0 | FAIL: no window | Face pressure | No microtunnel under the canal |
| Uplift FS, canal trench | 1.3616 | 1.25 | OK | Shaft base | Trench can be dug in the dry inside sheets |
| Casing cover below restored bed (ft) | 7.9162 | 4 | OK | Casing grade | 48 in casing is enough |
| 3650 West, Crossing A |   |   |   |   |   |
| Center piles standing in the bore | 6 | 0 | CHECK: cut by hand | Spur piles | 60 in open shield with face access |
| Open-face stability number | 2.6863 | 5 | OK | Face pressure | Clay face stands open |
| Settlement with face loss, 0.5 in overcut (in) | 0.5162 | 0.75 | OK under limit | Settlement | Hold overcut to 0.5 in; alert is 0.40 |
| Clear to storm drain after tolerance (in) | 34.126 | 18 | OK | Casing grade |   |
| Thrust wall FS on planned thrust | 1.0831 | 1.5 | CHECK: strengthen | Jacking | Engineer to widen wall or treat ground |
| Dates |   |   |   |   |   |
| Railroad acceptance, one resubmittal | 2026-08-10 | 2026-08-14 | OK | Schedule | Limit is the last date that still allows the fall drive |
| Railroad casing grouted | 2026-10-08 | 2026-10-14 | OK | Schedule | Exhibit B, 7.1 |
| Canal restored | 2026-12-30 | 2027-03-01 | OK | Schedule | Canal Agreement 4.3 |
| Last manhole | 2027-03-12 | 2027-04-30 | OK | Schedule | M-3, before final testing of the full line |
| How to read this file: blue values come from a job document, orange values are my assumptions, black values are formulas, yellow cells are the results used in the memo. |   |   |   |   |   |
| Start at Inputs. Change a value there and every sheet follows. Stations are written without the plus sign in formulas and shown with it. |   |   |   |   |   |
| FAIL on a row marked "bid", "as supplied" or another size is the reason that option was dropped, not an open problem. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue = from a job document (source in column D). Orange = my assumption; our engineer should confirm. Every other sheet reads from here. |   |   |   |
| Item | Value | Unit | Source or reason |
| Carrier pipe and sewer profile |   |   |   |
| Carrier invert at MH 4-1 | 4201 | ft | G-001 manhole schedule |
| Station of MH 4-1 | 4000 | sta ft | G-001. Station 40+00 is written 4000 throughout this workbook |
| Sewer slope | 0.001 | ft/ft | G-001 note 3. Fixed (Addendum 2, Part C) |
| Carrier inside diameter | 36.5 | in | 33 31 11, 2.01A |
| Carrier outside diameter | 38.3 | in | 33 31 11, 2.01A |
| Coupling outside diameter | 40.6 | in | 33 31 11, 2.01A |
| Carrier invert tolerance, plus or minus | 0.5 | in | 33 05 07, 3.01A |
| Casing vertical tolerance | 1 | in | 33 05 07, 3.01B as changed by Addendum 2 item 2 (was 2 in) |
| Minimum coupling to casing gap | 1 | in | C-501 detail note 2 |
| Casing walls and offsets chosen |   |   |   |
| Wall, 48 in | 0.688 | in | 33 05 44, 2.01B; Exhibit B Table B-1 |
| Wall, 60 in | 0.875 | in | 33 05 44, 2.01B; Exhibit B Table B-1 |
| Wall, 72 in | 1 | in | 33 05 44, 2.01B; Exhibit B Table B-1 |
| Crossing A: casing axis below carrier axis | 0 | in | Decision. Concentric |
| Crossing B: casing axis below carrier axis | 0 | in | Decision. Concentric |
| Crossing C: casing axis below carrier axis | 3 | in | Decision. Buys clearance under the gas casing; bore stays above the clay at El. 4,200 |
| Facilities as found |   |   |   |
| 24 in storm drain: surface El. less depth to top | 4210.98 | ft | Test hole TH-2 |
| 24 in storm drain outside diameter | 30 | in | TH-2 |
| 12 in water main: top | 4214.96 | ft | TH-1 |
| 12 in water main outside diameter | 13.2 | in | TH-1 |
| 24 in gas casing: surface El. less depth to top | 4210.5 | ft | TH-5. Record drawing showed only a 16 in main |
| Gas casing outside diameter | 24 | in | TH-5 |
| Required clearance, gas | 24 | in | 33 05 07, 3.02A |
| Required clearance, water and sewer | 18 | in | 33 05 07, 3.02A |
| Base of rail | 4224.6 | ft | Exhibit B, 1.1 |
| Canal bed, 1978 record | 4213.5 | ft | C-402 / BL-14. Also the bed to be restored (Agreement 4.2, 4.4) |
| Required cover, canal bed to casing | 4 | ft | Canal Agreement 3.1 and 4.2 |
| Canal operating water surface | 4217.4 | ft | Canal Agreement 2.1 |
| Ground |   |   |   |
| Shallow groundwater, baseline | 4216 | ft | GBR Table 5. Piezometers P-1S, P-3S read 4,216.1 on May 8 |
| Base of channel sand / top of lake clay | 4200 | ft | GDR 1.3, all B and C borings |
| Top of channel sand | 4211 | ft | B and C boring logs |
| Top of lower gravel at Sta. 51+80 | 4157.5 | ft | Boring C-1 |
| Top of lower gravel at Sta. 54+10 | 4180.5 | ft | Boring C-3 |
| Top of lower gravel at the canal | 4156 | ft | Boring B-2. B-1 ended at 4,161 without reaching it |
| Unit weight, lake clay | 120 | pcf | GBR 2.5 |
| Unit weight, channel sand | 118 | pcf | GDR Table 2 (118 to 121) |
| Unit weight, upper clay | 112 | pcf | GDR Table 2, C-1 at 7 ft |
| Unit weight, fill | 120 | pcf | Assumed, not tested |
| Unit weight, clay at Crossing A | 120 | pcf | GBR Table 5 |
| Undrained strength, lake clay and Crossing A clay | 900 | psf | GBR 2.5 and Table 5 |
| Undrained strength, upper clay (Unit 2) | 420 | psf | GDR Table 2, C-1 at 7 ft |
| Friction angle, channel sand | 30 | deg | Assumed from N = 8 to 17. Our engineer to set |
| Unit weight of water | 62.4 | pcf | Piezometer file header |
| Unit weight, concrete and tremie | 145 | pcf | Assumed. Unreinforced value used throughout |
| Surcharge | 300 | psf | 31 50 00, 1.02C minimum. Use actual equipment in final design |
| Hydraulic conductivity, sand, high | 0.023 | cm/s | GDR Table 3, P-3S |
| Hydraulic conductivity, sand, low | 0.016 | cm/s | GDR Table 3, P-1S |
| Hydraulic conductivity, lower gravel | 0.1 | cm/s | GDR Table 3, P-3D |
| Thickness, lower gravel | 20 | ft | GBR 2.5, at least |
| Drainable porosity, sand | 0.35 | - | Assumed |
| Sheet interlock resistance, sealed joint | 0 | m/s | Assumed, sealed interlocks (EN 12063 form). Confirm with sheet supplier |
| Sheet interlock spacing | 2 | ft | Assumed |
| Limits |   |   |   |
| Minimum safety factor, uplift over confined zone | 1.25 | - | 31 50 00, 1.02B. Weight of soil and structure only; no friction counted |

… (22 more rows in the original file)

**Sheet: Piezometers**

| Piezometer readings converted to head |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Head El. = sensor tip El. + psi x 144 / 62.4. Readings are the District file; tips are GDR Table 1. |   |   |   |   |   |   |   |   |   |
| Tip El. (ft) | P-1S | P-1D | P-3S | P-3D |   |   |   |   |   |
|   | 4204 | 4154 | 4204 | 4176 |   |   |   |   |   |
| Date | P-1S psi | P-1D psi | P-3S psi | P-3D psi | P-1S head | P-1D head | P-3S head | P-3D head | District note |
| 2025-12-12 | 4.96 | 27.42 | 4.99 | 17.89 | 4215.45 | 4217.28 | 4215.52 | 4217.28 |   |
| 2025-12-19 | 4.99 | 27.48 | 5.01 | 17.95 | 4215.52 | 4217.42 | 4215.56 | 4217.42 |   |
| 2026-01-02 | 5 | 27.51 | 5.02 | 17.98 | 4215.54 | 4217.48 | 4215.58 | 4217.49 |   |
| 2026-01-09 | 4.99 | 27.58 | 5.01 | 18.05 | 4215.52 | 4217.65 | 4215.56 | 4217.65 |   |
| 2026-01-16 | 5.06 | 27.62 | 5.08 | 18.08 | 4215.68 | 4217.74 | 4215.72 | 4217.72 |   |
| 2026-01-23 | 5.08 | 27.68 | 5.1 | 18.14 | 4215.72 | 4217.88 | 4215.77 | 4217.86 |   |
| 2026-01-30 | 5.04 | 27.68 | 5.06 | 18.14 | 4215.63 | 4217.88 | 4215.68 | 4217.86 |   |
| 2026-02-06 | 5.03 | 27.74 | 5.05 | 18.21 | 4215.61 | 4218.02 | 4215.65 | 4218.02 |   |
| 2026-02-13 | 5.1 | 27.75 | 5.12 | 18.22 | 4215.77 | 4218.04 | 4215.82 | 4218.05 |   |
| 2026-02-20 | 5.1 | 27.81 | 5.12 | 18.28 | 4215.77 | 4218.18 | 4215.82 | 4218.18 | P-3S cable wet, re-read next day |
| 2026-02-27 | 5.1 | 27.88 | 5.12 | 18.34 | 4215.77 | 4218.34 | 4215.82 | 4218.32 |   |
| 2026-03-06 | 5.13 | 27.9 | 5.15 | 18.37 | 4215.84 | 4218.38 | 4215.88 | 4218.39 |   |
| 2026-03-13 | 5.09 | 28.01 | 5.11 | 18.47 | 4215.75 | 4218.64 | 4215.79 | 4218.62 |   |
| 2026-03-20 | 5.13 | 28.02 | 5.15 | 18.48 | 4215.84 | 4218.66 | 4215.88 | 4218.65 |   |
| 2026-03-27 | 5.13 | 28.09 | 5.15 | 18.55 | 4215.84 | 4218.82 | 4215.88 | 4218.81 |   |
| 2026-04-03 | 5.12 | 28.12 | 5.14 | 18.59 | 4215.82 | 4218.89 | 4215.86 | 4218.9 |   |
| 2026-04-10 | 5.12 | 28.16 | 5.14 | 18.62 | 4215.82 | 4218.98 | 4215.86 | 4218.97 |   |
| 2026-04-17 | 5.15 | 28.24 | 5.17 | 18.71 | 4215.88 | 4219.17 | 4215.93 | 4219.18 |   |
| 2026-04-24 | 5.14 | 28.26 | 5.16 | 18.73 | 4215.86 | 4219.22 | 4215.91 | 4219.22 |   |
| 2026-05-01 | 5.18 | 28.38 | 5.2 | 18.85 | 4215.95 | 4219.49 | 4216 | 4219.5 |   |
| 2026-05-08 | 5.22 | 28.41 | 5.24 | 18.87 | 4216.05 | 4219.56 | 4216.09 | 4219.55 |   |
| Design heads and trend |   |   |   |   |   |   |   |   |   |
| Deep head for design, west side (highest P-1D) |   |   |   |   | 4219.56 | ft. GBR 2.5: baseline is the highest reading before Notice to Proceed |   |   |   |
| Deep head for design, east side (highest P-3D) |   |   |   |   | 4219.55 | ft |   |   |   |
| Rise in P-1D, Dec 12 to May 8 |   |   |   |   | 2.2846 | ft |   |   |   |
| Average rate of rise |   |   |   |   | 0.1084 | ft per week. No reading has turned down yet |   |   |   |
| Head at Notice to Proceed, June 8, if the trend holds |   |   |   |   | 4220.04 | ft |   |   |   |
| Head at September 15 (base open) if the trend holds |   |   |   |   | 4221.57 | ft. Straight-line; the zone may crest sooner. See Shaft base for the trigger |   |   |   |
| Deep head above shallow groundwater |   |   |   |   | 3.5615 | ft. The gravel is artesian |   |   |   |

(1 chart on this sheet)

**Sheet: Casing grade**

| Casing elevations and clearances |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Carrier axis = carrier invert + half the inside diameter. Casing axis = carrier axis less offset. All elevations NAVD88, ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Station | Carrier invert | Carrier axis | Casing OD (in) | Wall (in) | Axis offset (in) | Casing axis | Outside top | Outside bottom | Inside invert | Facility at this point | Facility El. (ft) | Clear (in) | Less tolerance (in) | Required (in) |
| Chosen casings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A, west end | 4420 | 4201.42 | 4202.94 | 60 | 0.875 | 0 | 4202.94 | 4205.44 | 4200.44 | 4200.51 |   |   |   |   |   |
| A, water main | 4452 | 4201.45 | 4202.97 | 60 | 0.875 | 0 | 4202.97 | 4205.47 | 4200.47 | 4200.55 | 12 in water, bottom | 4213.86 | 100.646 | 99.646 | 18 |
| A, storm drain | 4532 | 4201.53 | 4203.05 | 60 | 0.875 | 0 | 4203.05 | 4205.55 | 4200.55 | 4200.63 | 24 in storm drain, bottom | 4208.48 | 35.126 | 34.126 | 18 |
| A, east end | 4570 | 4201.57 | 4203.09 | 60 | 0.875 | 0 | 4203.09 | 4205.59 | 4200.59 | 4200.66 |   |   |   |   |   |
| B, west end | 5000 | 4202 | 4203.52 | 48 | 0.688 | 0 | 4203.52 | 4205.52 | 4201.52 | 4201.58 |   |   |   |   |   |
| B, deepest bed on line, surveyed | 5063 | 4202.06 | 4203.58 | 48 | 0.688 | 0 | 4203.58 | 4205.58 | 4201.58 | 4201.64 | Canal bed, March 2026 | 4210.2 | 55.394 | 54.394 | 48 |
| B, bed as restored | 5063 | 4202.06 | 4203.58 | 48 | 0.688 | 0 | 4203.58 | 4205.58 | 4201.58 | 4201.64 | Canal bed, BL-14 | 4213.5 | 94.994 | 93.994 | 48 |
| B, east end | 5120 | 4202.12 | 4203.64 | 48 | 0.688 | 0 | 4203.64 | 4205.64 | 4201.64 | 4201.7 |   |   |   |   |   |
| C, MH 4-4 | 5180 | 4202.18 | 4203.7 | 60 | 0.875 | 3 | 4203.45 | 4205.95 | 4200.95 | 4201.02 |   |   |   |   |   |
| C, launch wall | 5196 | 4202.2 | 4203.72 | 60 | 0.875 | 3 | 4203.47 | 4205.97 | 4200.97 | 4201.04 |   |   |   |   |   |
| C, middle track | 5290 | 4202.29 | 4203.81 | 60 | 0.875 | 3 | 4203.56 | 4206.06 | 4201.06 | 4201.13 | Base of rail | 4224.6 | 222.47 | 221.47 | 120 |
| C, gas casing | 5335 | 4202.34 | 4203.86 | 60 | 0.875 | 3 | 4203.61 | 4206.11 | 4201.11 | 4201.18 | 24 in gas casing, bottom | 4208.5 | 28.73 | 27.73 | 24 |
| C, caisson wall | 5399 | 4202.4 | 4203.92 | 60 | 0.875 | 3 | 4203.67 | 4206.17 | 4201.17 | 4201.24 |   |   |   |   |   |
| C, MH 4-5 | 5410 | 4202.41 | 4203.93 | 60 | 0.875 | 3 | 4203.68 | 4206.18 | 4201.18 | 4201.25 |   |   |   |   |   |
| Other sizes at the controlling points (concentric unless noted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas, 48 in | 5335 | 4202.34 | 4203.86 | 48 | 0.688 | 0 | 4203.86 | 4205.86 | 4201.86 | 4201.91 | 24 in gas casing, bottom | 4208.5 | 31.73 | 30.73 | 24 |
| Gas, 60 in | 5335 | 4202.34 | 4203.86 | 60 | 0.875 | 0 | 4203.86 | 4206.36 | 4201.36 | 4201.43 | 24 in gas casing, bottom | 4208.5 | 25.73 | 24.73 | 24 |
| Gas, 72 in | 5335 | 4202.34 | 4203.86 | 72 | 1 | 0 | 4203.86 | 4206.86 | 4200.86 | 4200.94 | 24 in gas casing, bottom | 4208.5 | 19.73 | 18.73 | 24 |
| Gas, 72 in lowered 6 in | 5335 | 4202.34 | 4203.86 | 72 | 1 | 6 | 4203.36 | 4206.36 | 4200.36 | 4200.44 | 24 in gas casing, bottom | 4208.5 | 25.73 | 24.73 | 24 |
| Canal, 48 in bored | 5063 | 4202.06 | 4203.58 | 48 | 0.688 | 0 | 4203.58 | 4205.58 | 4201.58 | 4201.64 | Canal bed, March 2026 | 4210.2 | 55.394 | 54.394 | 48 |
| Canal, 60 in bored | 5063 | 4202.06 | 4203.58 | 60 | 0.875 | 0 | 4203.58 | 4206.08 | 4201.08 | 4201.16 | Canal bed, March 2026 | 4210.2 | 49.394 | 48.394 | 48 |
| Canal, 72 in bored | 5063 | 4202.06 | 4203.58 | 72 | 1 | 0 | 4203.58 | 4206.58 | 4200.58 | 4200.67 | Canal bed, March 2026 | 4210.2 | 43.394 | 42.394 | 48 |
| Runner heights and coupling gap (casing inside radius, less carrier half diameter, less or plus offset) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Casing OD (in) | Wall (in) | Axis offset (in) | Bottom runner (in) | Coupling gap at bottom (in) | Gap with casing high and carrier low (in) | Needed (in) | Check |   |   |   |   |   |   |   |
| A, 60 in | 60 | 0.875 | 0 | 9.975 | 8.825 | 7.325 | 1 | OK |   |   |   |   |   |   |   |
| B, 48 in | 48 | 0.688 | 0 | 4.162 | 3.012 | 1.512 | 1 | OK |   |   |   |   |   |   |   |
| C, 60 in | 60 | 0.875 | 3 | 12.975 | 11.825 | 10.325 | 1 | OK |   |   |   |   |   |   |   |
| Bid: 48 in on 2 in runners (C-501 detail) | 48 | 0.688 | 0 | 2 | 0.85 | -0.65 | 1 | FAIL |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Canal**

| Canal bed: March 2026 survey against the 1978 section |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Company point file. Offsets: positive is left, downstream. Template is BL-14 as drawn on C-402: bed 4,213.5 from 50+48 to 50+72, top of bank 4,221.0 at 50+25.5 and 50+94.5. |   |   |   |   |   |   |
| Key results |   |   |   |   |   |   |
| Lowest bed on sewer line (ft) |   | 4210.2 | At Sta. 50+63. Base of upper clay is 4,211.0, so the scour has cut into the channel sand. |   |   |   |
| Lowest bed anywhere in file (ft) |   | 4209.36 | 25 ft downstream (left) of the line. |   |   |   |
| Below 1978 bed, on line (ft) |   | 3.3 |   |   |   |   |
| Fill to 1978 section, plus/minus 50 ft (cy) |   | 200.18 |   |   |   |   |
| Fill to 1978 section, plus/minus 60 ft (cy) |   | 223.656 | Includes riprap thickness. Survey stops at 50 ft; last 10 ft each way is extended. Resurvey at dry-up. |   |   |   |
| Section | Fill area (sf) |   |   |   |   |   |
| -50 | 20.8338 |   |   |   |   |   |
| -25 | 38.1125 |   |   |   |   |   |
| 0 | 61.7166 |   |   |   |   |   |
| 25 | 84.6726 |   |   |   |   |   |
| 50 | 42.5521 |   |   |   |   |   |
| Section | Point | Station | Survey El. | Template El. | Below template (ft) | Increment area to previous point (sf) |
| -50 | GND | 5011.87 | 4221.01 | 4221 | -0.01 |   |
| -50 | RD EDGE | 5018.09 | 4222.1 | 4221 | -1.1 | 0 |
| -50 | TOB | 5025.64 | 4221.15 | 4220.95 | -0.1967 | 0 |
| -50 | SLOPE | 5033.16 | 4218.56 | 4218.45 | -0.1133 | 0 |
| -50 | SLOPE | 5039.83 | 4216.23 | 4216.22 | -0.0067 | 0 |
| -50 | TOE | 5045.84 | 4213.13 | 4214.22 | 1.09 | 3.2755 |
| -50 | BED | 5050 | 4214.91 | 4213.5 | -1.41 | 2.2672 |
| -50 | BED | 5054 | 4213.34 | 4213.5 | 0.16 | 0.32 |
| -50 | BED | 5057 | 4212.6 | 4213.5 | 0.9 | 1.59 |
| -50 | BED | 5060 | 4212.3 | 4213.5 | 1.2 | 3.15 |
| -50 | BED | 5063 | 4212.61 | 4213.5 | 0.89 | 3.135 |
| -50 | BED | 5066 | 4213.33 | 4213.5 | 0.17 | 1.59 |
| -50 | BED | 5070 | 4214.95 | 4213.5 | -1.45 | 0.34 |
| -50 | TOE | 5073.92 | 4213.19 | 4214.14 | 0.95 | 1.862 |
| -50 | SLOPE | 5080.02 | 4216.04 | 4216.17 | 0.1333 | 3.3042 |
| -50 | SLOPE | 5086.99 | 4218.42 | 4218.5 | 0.0767 | 0 |
| -50 | TOB | 5094.52 | 4221.2 | 4221 | -0.2 | 0 |
| -50 | RD EDGE | 5101.85 | 4222.02 | 4221 | -1.02 | 0 |
| -50 | GND | 5108.13 | 4221.1 | 4221 | -0.1 | 0 |
| -25 | GND | 5011.88 | 4221.11 | 4221 | -0.11 |   |
| -25 | RD EDGE | 5017.94 | 4221.99 | 4221 | -0.99 | 0 |
| -25 | TOB | 5025.37 | 4220.97 | 4221 | 0.03 | 0 |
| -25 | SLOPE | 5032.86 | 4218.4 | 4218.55 | 0.1467 | 0 |
| -25 | SLOPE | 5039.96 | 4216.29 | 4216.18 | -0.11 | 0 |
| -25 | TOE | 5045.82 | 4213.24 | 4214.23 | 0.9867 | 2.8909 |
| -25 | BED | 5050 | 4213.84 | 4213.5 | -0.34 | 2.0621 |
| -25 | BED | 5054 | 4213.82 | 4213.5 | -0.32 | 0 |
| -25 | BED | 5057 | 4212.63 | 4213.5 | 0.87 | 1.305 |
| -25 | BED | 5060 | 4211.66 | 4213.5 | 1.84 | 4.065 |
| -25 | BED | 5063 | 4211.24 | 4213.5 | 2.26 | 6.15 |
| -25 | BED | 5066 | 4211.35 | 4213.5 | 2.15 | 6.615 |
| -25 | BED | 5070 | 4212.23 | 4213.5 | 1.27 | 6.84 |
| -25 | TOE | 5074.14 | 4213.1 | 4214.21 | 1.1133 | 4.9335 |
| -25 | SLOPE | 5079.98 | 4216.16 | 4216.16 | 0 | 3.2509 |
| -25 | SLOPE | 5086.92 | 4218.62 | 4218.47 | -0.1467 | 0 |
| -25 | TOB | 5094.53 | 4221.02 | 4221 | -0.02 | 0 |
| -25 | RD EDGE | 5102.2 | 4222.06 | 4221 | -1.06 | 0 |
| -25 | GND | 5108.1 | 4221.04 | 4221 | -0.04 | 0 |
| 0 | GND | 5012 | 4220.99 | 4221 | 0.01 |   |
| 0 | RD EDGE | 5017.97 | 4222.05 | 4221 | -1.05 | 0 |
| 0 | TOB | 5025.55 | 4220.91 | 4220.98 | 0.0733 | 0 |
| 0 | SLOPE | 5033.04 | 4218.36 | 4218.49 | 0.1267 | 0 |
| 0 | SLOPE | 5040.14 | 4216.09 | 4216.12 | 0.03 | 0.5562 |
| 0 | TOE | 5046.01 | 4213.12 | 4214.16 | 1.0433 | 3.1502 |
| 0 | BED | 5050 | 4212.84 | 4213.5 | 0.66 | 3.3981 |

… (56 more rows in the original file)

**Sheet: Shaft base**

| Base stability of each shaft: uplift over the lower gravel, and heave in clay |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Uplift FS = (clay + concrete + water held in shaft) / (head above gravel x 62.4). Side friction is not counted, as 31 50 00 1.02B requires. |   |   |   |   |   |   |   |
| Item | C launch, 51+80, dry (chosen) | Bid: C launch, 54+10, dry | C reception, 54+10, sheeted and dry | C caisson, 54+10, dug wet (chosen) | C caisson, pumped out on plug | B trench, dry, on clay | A launch, 44+10, dry |
| Casing outside bottom (ft) | 4200.95 | 4201.18 | 4201.18 | 4201.18 | 4201.18 | 4201.52 | 4200.44 |
| Casing above slab, or bedding (in) | 18 | 18 | 6 | 6 | 6 | 6 | 18 |
| Slab, plug or zero (in) | 12 | 12 | 12 | 48 | 48 | 0 | 12 |
| Deepest excavation (ft) | 4198.45 | 4198.68 | 4199.68 | 4196.68 | 4196.68 | 4201.02 | 4197.94 |
| Top of lower gravel (ft) | 4157.5 | 4180.5 | 4180.5 | 4180.5 | 4180.5 | 4156 | not reached above 4,175 |
| Deep head (ft) | 4219.56 | 4219.55 | 4219.55 | 4219.55 | 4219.55 | 4219.56 | 4219.56 |
| Clay above gravel: thickness (ft) | 40.9508 | 18.1808 | 19.1808 | 16.1808 | 16.1808 | 44 |   |
| Clay (and sand at B) weight (psf) | 4914.1 | 2181.7 | 2301.7 | 1941.7 | 1941.7 | 5400.46 |   |
| Water held in the shaft, level (ft) |   |   |   | 4218 |   |   |   |
| Water weight (psf) | 0 | 0 | 0 | 1330.32 | 0 | 0 |   |
| Concrete: plug and caisson walls over gross area (psf) | 0 | 0 | 0 | 0 | 1697.78 | 0 |   |
| Uplift pressure at top of gravel (psf) | 3872.64 | 2436.48 | 2436.48 | 2436.48 | 2436.48 | 3966.24 |   |
| Safety factor, uplift | 1.2689 | 0.8954 | 0.9447 | 1.3429 | 1.4937 | 1.3616 |   |
| Required | 1.25 | 1.25 | 1.25 | 1.25 | 1.25 | 1.25 |   |
| Uplift check | OK | FAIL | FAIL | OK | OK | OK | CHECK: see below |
| Head at which FS falls to 1.25 (ft) | 4220.5 | 4208.47 | 4210.01 | 4222.45 | 4227.16 | 4225.24 |   |
| Margin over the highest reading (ft) | 0.9397 | -11.0756 | -9.5372 | 2.9028 | 7.6138 | 5.6751 |   |
| Base heave in clay. Nc = 5 (1 + 0.2 H/B)(1 + 0.2 B/L), H/B not over 2.5. FS = Nc Su / (weight of ground + surcharge) |   |   |   |   |   |   |   |
| Ground level (ft) | 4221.5 | 4222.5 | 4222.5 |   |   | 4221 | 4220.2 |
| Width, inside (ft) | 16 | 16 | 18 |   |   | 8 | 14 |
| Length, inside (ft) | 32 | 32 | 18 |   |   | 60 | 34 |
| Depth (ft) | 23.0492 | 23.8192 | 22.8192 |   |   | 19.9792 | 22.2592 |
| Nc | 7.0846 | 7.1376 | 7.5213 |   |   | 7.6973 | 7.1326 |
| Ground plus surcharge (psf) | 3019.8 | 3110.66 | 2992.66 |   |   | 2657.54 | 2971.1 |
| Safety factor, heave | 2.1115 | 2.0651 | 2.2619 |   |   | 2.6068 | 2.1606 |
| Heave check | OK | OK | OK |   |   | OK | OK |
| Reception caisson at 54+10 (planning size) |   |   |   |   |   |   |   |
| Inside diameter (ft) | 18 | 16 ft is the machine minimum; 2 ft allowed for plumb and working room |   |   |   |   |   |
| Wall thickness (ft) | 2 | Planning size, also gives sinking weight |   |   |   |   |   |
| Top of wall (ft) | 4223 |   |   |   |   |   |   |
| Cutting edge (ft) | 4195.68 | 1 ft below plug. 15 ft of clay stays between the edge and the gravel |   |   |   |   |   |
| Inside area (sf) | 254.469 |   |   |   |   |   |   |
| Gross area (sf) | 380.133 |   |   |   |   |   |   |
| Wall weight (kips) | 497.789 |   |   |   |   |   |   |
| Plug weight (kips) | 147.592 |   |   |   |   |   |   |
| Concrete over gross area (psf), feeds uplift above |   |   |   |   | 1697.78 |   |   |
| Flotation, empty, groundwater at 4,216 (working case) | 1.4083 | Working case, no friction |   |   |   |   |   |
| Backfill around 8 ft OD manhole (kips) | 534.666 | 8 ft manhole OD assumed |   |   |   |   |   |
| Flotation, completed, groundwater at surface | 1.9268 | Requirement 1.10 |   |   |   |   |   |
| Launch shaft 51+80: what to do if the deep head keeps rising |   |   |   |   |   |   |   |
| Trigger: head in P-1D (ft) | 4220.4 | At or above this, dig the last lift below El. 4,204 in the wet and place a 3 ft tremie slab |   |   |   |   |   |
| Safety factor on 3 ft tremie slab at highest reading | 1.3193 | Slab top stays 18 in below the casing |   |   |   |   |   |
| Head at which that slab reaches 1.25 (ft) | 4223 | Above ground level at 51+80, so the slab covers any further rise to the surface |   |   |   |   |   |
| Wet stage, shaft water at 4,218: safety factor if head is 4,221.5 | 1.5071 | Head at ground level |   |   |   |   |   |
| Safety factor in the dry on Sept 15 if the trend holds | 1.2291 | Below 1.25, so the trigger must be watched, not filed |   |   |   |   |   |
| Crossing A shafts: the gravel has not been found, so the gap must be closed |   |   |   |   |   |   |   |
| Gravel must be deeper than this for FS 1.25 (ft) | 4157.79 | Borings A-1 to A-3 stop near 4,175. B-1, 425 ft east of the A-E shaft, reached 4,161 without gravel |   |   |   |   |   |
| Safety factor if gravel lay just below the A borings (4,175) | 0.9858 | Not expected from the dip of the contact, but not disproved |   |   |   |   |   |

**Sheet: Shoring loads**

| Launch shaft 51+80: earth and water pressures for the shoring basis |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Boring C-1. Sand: effective stress, Rankine. Clays: undrained, total stress. Final design by our engineer. |   |   |   |   |   |   |   |   |   |   |
| Ka, sand | 0.3333 |   | Kp, sand | 3 |   |   |   |   |   |   |
| Top El. | Bottom El. | Layer | Unit wt (pcf) | Mid El. | Total vertical (psf) | Pore water (psf) | Effective vertical (psf) | Active total with surcharge (psf) | Passive total (psf) | Passive force (kip/ft of wall) |
| 4221.5 | 4219.75 | Fill | 120 | 4220.62 | 105 | 0 | 105 | 135 | 315 | 0.5513 |
| 4219.75 | 4218 | Fill | 120 | 4218.88 | 315 | 0 | 315 | 205 | 945 | 1.6538 |
| 4218 | 4216 | Upper clay | 112 | 4217 | 532 | 0 | 532 | 133 | 1372 | 2.744 |
| 4216 | 4214 | Upper clay | 112 | 4215 | 756 | 62.4 | 693.6 | 216 | 1596 | 3.192 |
| 4214 | 4212.5 | Upper clay | 112 | 4213.25 | 952 | 171.6 | 780.4 | 412 | 1792 | 2.688 |
| 4212.5 | 4211 | Upper clay | 112 | 4211.75 | 1120 | 265.2 | 854.8 | 580 | 1960 | 2.94 |
| 4211 | 4209 | Sand | 118 | 4210 | 1322 | 374.4 | 947.6 | 790.267 | 3217.2 | 6.4344 |
| 4209 | 4207 | Sand | 118 | 4208 | 1558 | 499.2 | 1058.8 | 952.133 | 3675.6 | 7.3512 |
| 4207 | 4205 | Sand | 118 | 4206 | 1794 | 624 | 1170 | 1114 | 4134 | 8.268 |
| 4205 | 4203 | Sand | 118 | 4204 | 2030 | 748.8 | 1281.2 | 1275.87 | 4592.4 | 9.1848 |
| 4203 | 4201 | Sand | 118 | 4202 | 2266 | 873.6 | 1392.4 | 1437.73 | 5050.8 | 10.1016 |
| 4201 | 4200 | Sand | 118 | 4200.5 | 2443 | 967.2 | 1475.8 | 1559.13 | 5394.6 | 5.3946 |
| 4200 | 4199.45 | Lake clay | 120 | 4199.73 | 2535 | 1015.56 | 1519.44 | 1035 | 4335 | 2.3843 |
| 4199.45 | 4198.45 | Lake clay | 120 | 4198.95 | 2628 | 1063.92 | 1564.08 | 1128 | 4428 | 4.428 |
| 4198.45 | 4196 | Lake clay | 120 | 4197.23 | 2835 | 1171.56 | 1663.44 | 1335 | 4635 | 11.3557 |
| 4196 | 4193 | Lake clay | 120 | 4194.5 | 3162 | 1341.6 | 1820.4 | 1662 | 4962 | 14.886 |
| 4193 | 4190 | Lake clay | 120 | 4191.5 | 3522 | 1528.8 | 1993.2 | 2022 | 5322 | 15.966 |
| 4190 | 4188 | Lake clay | 120 | 4189 | 3822 | 1684.8 | 2137.2 | 2322 | 5622 | 11.244 |
| Excavation to El. 4,198.45. Slab top 4,199.45. Planning toe El. 4,188, 10 ft below the base and 30 ft above the gravel (31 50 00, 3.01A). |   |   |   |   |   |   |   |   |   |   |
| Clay active pressure has a floor of 0.25 x total vertical, or pore water if higher. Flexible-wall apparent pressures for staged bracing are for the engineer. |   |   |   |   |   |   |   |   |   |   |
| Passive column is the outside face, total stress, for the jacking thrust wall. It is used on the Jacking sheet down to slab level. |   |   |   |   |   |   |   |   |   |   |
| Installation: press-in only (Exhibit B 4.2 within 75 ft of track; loose sand beside the canal bank). No sheets into the lower gravel. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Groundwater**

| Groundwater: why not dewater, and what cut-off shafts will make |   |   |   |
|---|---|---|---|
| Thiem steady flow to an equivalent well. Order-of-magnitude, to compare with the 20 gpm and 2 ft limits. |   |   |   |
| Item | Value | Unit | Method or note |
| 1. Open-face drive at C, sand dewatered |   |   |   |
| Sand conductivity (average of two slug tests) | 55.2747 | ft/day | 1 cm/s = 2,834.6 ft/day |
| Head above top of lake clay | 16 | ft |   |
| Confined sand thickness | 11 | ft |   |
| Equivalent radius of a 230 ft line | 57.5 | ft | L / 4 |
| Radius of influence | 650 | ft | Sichardt for about 16 ft drawdown gives 600 to 700 |
| Flow to draw sand down to the clay | 85.9176 | gpm | Confined turning unconfined. Limit is 20 gpm |
| Drawdown needed under the tracks | 16 | ft | Invert is within 1 ft of the clay. Limit is 2.0 ft at the right-of-way line, which the bore passes under |
| 2. Wellpoints at the launch shaft, 51+80, instead of a cut-off |   |   |   |
| Equivalent radius of 32 x 16 ft shaft | 12.7662 | ft |   |
| Flow | 53.017 | gpm |   |
| Drawdown at the right-of-way line, 45 ft away | 7.1341 | ft | Limit 2.0 ft |
| 3. Relief of the lower gravel for a dry shaft at 54+10 |   |   |   |
| Drawdown needed at 54+10 for FS 1.25, launch in the dry | 11.0756 | ft | From Shaft base. Limit is 2.0 ft at the warehouse, 45 ft away |
| Transmissivity | 5669.2 | sf/day |   |
| Flow for that drawdown | 471.888 | gpm | R = 1,000 ft, r = 13 ft. Wells would also break the bar on entering the gravel (31 50 00, 3.01A) |
| 4. Seepage through sheet interlocks, sealed, toe in clay |   |   |   |
| Launch shaft 51+80: sheeted perimeter | 96 | ft |   |
| Launch shaft 51+80: interlock seepage | 1.0884 | gpm | Joint resistance x head area x number of joints |
| Canal trench, 120 x 8 ft: sheeted perimeter | 256 | ft |   |
| Canal trench, 120 x 8 ft: interlock seepage | 2.1145 | gpm | Joint resistance x head area x number of joints |
| Canal trench if the joints are ten times leakier | 21.1454 | gpm | At the cap. Reason to seal interlocks and work in cells |
| 5. Pump-out volumes |   |   |   |
| Launch shaft: water stored in sand | 14744.6 | gal |   |
| Canal trench: water stored in sand | 27646.1 | gal |   |
| Caisson 54+10: pump-out on tremie plug | 32965.8 | gal | PCE present (C-3: 61 ug/L) |
| Tanks with WTP-25 | 42000 | gal | Equipment sheet |
| Caisson pump-out time at 15 gpm | 36.6287 | hours | Leaves 5 gpm for the other side |
| Storm flooding of one 45 ft canal cell | 44161.9 | gal | If the trench has to be flooded on 24 hours notice |
| Time to clear it at 15 gpm | 2.0445 | days |   |
| 6. Discharge budget against 20 gpm (pumped rates set by us, equalized in tanks) |   |   |   |
| Period | Planned max | Limit | What is running |
| Aug to Sep 2026 | 11 | 20 | Launch shaft seepage 1 gpm plus drawdown of stored water at 10 gpm. A shafts under 1 gpm, held in tank |
| Oct 2026 | 17 | 20 | Launch shaft 1, A shafts 1, caisson pump-out 15 |
| Nov 2026 to Jan 2027 | 15 | 20 | Launch shaft 1, A shafts 1, canal trench seepage 3, stored water 10 |
| All water goes through treatment and to the MH 4-6 bypass connection at 58+50, east of the railroad (31 23 19, 1.02A). |   |   |   |
| Until the C casing is in, west-side water is tanked and trucked. After that a 3 in line through the C casing can carry it east, if the Railroad agrees. |   |   |   |

**Sheet: Face pressure**

| Slurry pressure window for a pressurized face, and open-face stability in clay |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Window at the crown. Low = water + active soil (Ka). Target = low + 3 psi working margin. High = total weight of soil and water over the crown / 1.1. |   |   |   |   |   |   |   |   |   |   |   |
| Point | Ground or bed El. | Crown El. | Water El. | Soil cover (ft) | Pore water (psf) | Effective soil (psf) | Low (psf) | Target (psf) | High (psf) | Room above target (psf) | Check |
| C: launch side, 51+96 | 4221.5 | 4205.97 | 4216 | 15.5332 | 626.07 | 1191.31 | 1023.17 | 1455.17 | 1652.16 | 196.991 | OK |
| C: middle track (no train load) | 4224.6 | 4206.06 | 4216 | 18.5392 | 620.204 | 1567.42 | 1142.68 | 1574.68 | 1988.75 | 414.07 | OK |
| C: gas casing, 53+35 | 4222.6 | 4206.11 | 4216 | 16.4942 | 617.396 | 1328.92 | 1060.37 | 1492.37 | 1769.37 | 277.006 | OK |
| Canal, 48 in bore, irrigation season | 4210.2 | 4205.58 | 4217.4 | 4.6162 | 737.329 | 256.659 | 822.882 | 1254.88 | 903.625 | -351.257 | FAIL: no window |
| Canal, 48 in bore, dry-up, 1 ft of water | 4210.2 | 4205.58 | 4211.2 | 4.6162 | 350.449 | 256.659 | 436.002 | 868.002 | 551.916 | -316.086 | FAIL: no window |
| The canal cases fail: no slurry pressure both holds the face and stays in the ground. The scoured bed is in sand, with no clay cap. |   |   |   |   |   |   |   |   |   |   |   |
| Air pressure for an entry at C (hold water at the casing bottom) |   |   |   |   |   |   |   |   |   |   |   |
| Air pressure, gauge (psi) | 6.5144 |   |   |   |   |   |   |   |   |   |   |
| Open face at Crossing A. N = (weight of ground + surcharge) / Su. Under 5 is workable open-face. |   |   |   |   |   |   |   |   |   |   |   |
| Depth to casing axis (ft) | 17.6472 |   |   |   |   |   |   |   |   |   |   |
| Stability number N | 2.6863 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Settlement**

| Predicted settlement (Peck / Gaussian trough) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| V = overcut ring area, taken as fully lost. Smax = V / (2.5066 i). i = sum of K x layer thickness, base of rail to casing axis. Contact grouting and lubricant support will reduce it; no credit taken. |   |   |   |   |   |   |   |   |
| Trough width under the tracks |   |   |   |   |   |   |   |   |
| Base of rail to casing axis (ft) | 21.0392 |   |   |   |   |   |   |   |
| Embankment and fill (ft) | 7.9 |   |   |   |   |   |   |   |
| Upper clay (ft) | 5.7 |   |   |   |   |   |   |   |
| Sand to axis (ft) | 7.4392 |   |   |   |   |   |   |   |
| K, granular | 0.35 |   |   |   |   |   |   |   |
| K, clay | 0.5 |   |   |   |   |   |   |   |
| i, layered (ft) | 8.2187 |   |   |   |   |   |   |   |
| Railroad: settlement at the center of the trough (in) |   |   |   |   |   |   |   |   |
| Machine and cutters | OD (in) | Overcut (in) | Ring area (sf) | Best estimate, layered | Low, K = 0.5 | High, K = 0.3 | Stop value | Check on best estimate |
| 48 in, 1.0 in overcut (bid) | 48 | 1 | 1.069 | 0.6227 | 0.4865 | 0.8108 | 0.5 | FAIL |
| 60 in, 1.0 in as supplied | 60 | 1 | 1.3308 | 0.7752 | 0.6056 | 1.0094 | 0.5 | FAIL |
| 60 in, 0.5 in gauge cutters (chosen) | 60 | 0.5 | 0.66 | 0.3844 | 0.3003 | 0.5006 | 0.5 | CHECK: high case over |
| 72 in, 1.0 in as supplied | 72 | 1 | 1.5926 | 0.9277 | 0.7248 | 1.208 | 0.5 | FAIL |
| 72 in, 0.5 in gauge cutters | 72 | 0.5 | 0.7909 | 0.4607 | 0.3599 | 0.5998 | 0.5 | CHECK: high case over |
| The chosen case is under the 0.50 in stop value but over the 0.25 in alert value. Tell the Railroad that now, with the response plan. |   |   |   |   |   |   |   |   |
| The high case leaves almost no margin. Any loss of ground at the face adds to it: each 0.1 sf adds about 0.06 in. |   |   |   |   |   |   |   |   |
| Our engineer seals the prediction for the Railroad package (01 33 10, 1.02A.3). |   |   |   |   |   |   |   |   |
| 3650 West: OFS-60 in clay |   |   |   |   |   |   |   |   |
| Pavement to casing axis (ft) | 17.6472 |   |   |   |   |   |   |   |
| i, K = 0.45 (ft) | 7.9412 |   |   |   |   |   |   |   |
| Case | OD (in) | Overcut (in) | Ring area (sf) | Settlement (in) | Plus 1% face loss (in) | Alert | Limit | Check |
| OFS-60, 0.5 in overcut | 60 | 0.5 | 0.66 | 0.3979 | 0.5162 | 0.4 | 0.75 | OK under limit |
| OFS-60, 1.0 in overcut | 60 | 1 | 1.3308 | 0.8023 | 0.9206 | 0.4 | 0.75 | FAIL |

**Sheet: Jacking**

| Jacking loads, casing stress and thrust wall |   |   |   |   |   |
|---|---|---|---|---|---|
| Friction from GBR Table 6 x casing surface, plus face. |   |   |   |   |   |
| Item | A: 60 in OFS, clay | C: 60 in, lubricated | C: 60 in, lubrication lost | Bid: 48 in, 440 ft, lubricated | Note |
| Casing OD (in) | 60 | 60 | 60 | 48 |   |
| Wall (in) | 0.875 | 0.875 | 0.875 | 0.688 |   |
| Drive length (ft) | 150 | 203 | 203 | 440 | C: shaft wall 51+96 to caisson wall 53+99 |
| Skin friction (psf) | 350 | 150 | 500 | 150 |   |
| Friction (tons) | 412.334 | 239.154 | 797.179 | 414.69 |   |
| Face or edge load (tons) | 10.2494 | 39.2699 | 39.2699 | 25.1327 | A: 9 Su on the cutting edge |
| Total thrust (tons) | 422.584 | 278.424 | 836.449 | 439.823 |   |
| Frame thrust (tons) | 600 | 800 | 800 | 600 |   |
| Share of frame used | 0.7043 | 0.348 | 1.0456 | 0.733 | If lubrication is lost at C the frame cannot restart the full string |
| Frame check | OK | OK | FAIL | OK | OK at 80 percent or less |
| Casing stress at full frame thrust (psi) | 7383.33 | 9844.44 | 9844.44 | 11734.7 |   |
| Share of yield | 0.211 | 0.2813 | 0.2813 | 0.3353 | Leaves room for eccentric load at joints |
| Thrust wall at the launch shaft (full-height passive, no side shear counted) |   |   |   |   |   |
| Wall width (ft) | 14 | 16 | 16 | 16 |   |
| Depth, ground to slab (ft) | 21.2592 | 22.0492 | 22.0492 |   |   |
| Passive force (kip/ft) | 65.3836 | 62.8879 | 62.8879 |   | A in clay; C from the Shoring loads sheet |
| Wall capacity (tons) | 457.685 | 503.103 | 503.103 |   | Wall must be stiffened over its full height to use this |
| Safety factor on planned thrust | 1.0831 | 1.807 | 0.6015 |   | Aim for 1.5. Under it, the engineer counts side shear or treats the ground behind the wall |
| Safety factor at A with side shear of the wedge counted | 1.5643 |   |   |   | Two 45 degree wedge sides, area D squared in total, at Su. Engineer to confirm |
| Cap jacking at (tons), FS 1.5 | 305.124 | 335.402 |   |   | The thrust wall, not the frame, sets the working limit |
| C: cap jacking at about 330 tons unless the engineer proves more. Keep lubrication running through every stop. Carry one intermediate jacking station to halve a restart load. |   |   |   |   |   |
| A: the plain wall is short of 1.5. It gets there only if the engineer accepts side shear, widens the wall or treats the ground behind it. |   |   |   |   |   |

**Sheet: Machine choice**

| Crossing C: which rental machine |   |   |   |   |
|---|---|---|---|---|
| Front Range quote FR-2291, Equipment sheet. The 60 is the only one that passes every row. |   |   |   |   |
| Test | 48 | 60 | 72 | Basis |
| Shield OD (in) | 48 | 60 | 72 | Equipment sheet |
| Largest boulder the crusher takes (in) | 16 | 20 | 24 | Rule of thumb, one third of OD. Front Range to confirm in writing |
| Baseline boulder (in) | 18 | 18 | 18 | GBR 2.3: three, up to 18 in and 24,000 psi |
| Takes the boulder? | FAIL | OK | OK |   |
| Cutterhead reachable from inside? | FAIL: no | OK: door and air lock | OK: door and air lock | No shaft is allowed in the right-of-way (Exhibit B 4.3), so the face must be reached from inside |
| Smallest overcut offered (in) | 1 | 0.5 | 0.5 | Equipment sheet |
| Best-estimate settlement (in) | 0.6227 | 0.3844 | 0.4607 | Settlement sheet. Stop value 0.50 |
| Under the stop value? | FAIL | OK | OK |   |
| Casing axis below carrier axis to clear the gas (in) | 0 | 3 | 6 | 72 in needs at least 6 in; see Casing grade |
| Uplift FS at 51+80, dry, at that grade | 1.2922 | 1.2689 | 1.2457 | 18 in to slab plus 12 in slab. Needs 1.25 |
| Launch shaft base holds? | OK | OK | FAIL |   |
| Available | Jun 22 to Dec 18 | Aug 31 to Oct 30, then from Mar 15, 2027 | Jul 6 to Nov 25 | Only the 60 can also drive after January 3 |
| Order: 60 in shield, 0.5 in gauge cutters, bulkhead door with air lock, submerged recovery module, lubrication plant, one intermediate jacking station if they have it. |   |   |   |   |
| Dates: August 31 to October 30, 2026, with a hold from March 15, 2027. |   |   |   |   |

… (4 more sheets in the original file: Layout, Spur piles, Vibration, Schedule)

## Reach\_4\_Crossing\_Methods\_Memo.docx

[Open the file](output/Reach_4_Crossing_Methods_Memo.docx) · Word document, 262 KB

**Oquirrh Bench Underground, Inc. \| Memo**

**To** Diane Russell, VP Operations

**From** Tamika Morgan

**Copy** Dmitri Haddad, Jordan King, Linh Novak

**Date** May 20, 2026

**Subject** Contract 2026-03, Reach 4: how we will build the three crossings

#### 1. Decisions

We should build three separate crossings. The bid carried the railroad and the canal as one 48-inch microtunnel from the east side, and that will not work. Its launch shaft would blow in from below. The machine is too small for the boulders and settles the tracks too much. The canal has scoured too deep to tunnel under. And the bid dates fall inside the railroad's peak-traffic ban, October 15 to January 3.

|                                      | **A. 3650 West**                                     | **B. Brennan Lateral**                                    | **C. Railroad**                                                                  |
|--------------------------------------|------------------------------------------------------|-----------------------------------------------------------|----------------------------------------------------------------------------------|
| **Method**                           | Open-shield pipe jacking with our OFS-60             | Shored open cut during the canal dry-up                   | Microtunnel, rented 60 in machine with 0.5 in gauge cutters                      |
| **Casing**                           | 60 in OD, 0.875 in wall, 150 ft, Sta. 44+20 to 45+70 | 48 in OD, 0.688 in wall, 120 ft, Sta. 50+00 to 51+20      | 60 in OD, 0.875 in wall, 203 ft, Sta. 51+96 to 53+99                             |
| **Outside top, west to east (ft)**   | 4,205.44 to 4,205.59                                 | 4,205.52 to 4,205.64                                      | 4,205.97 to 4,206.17                                                             |
| **Inside invert, west to east (ft)** | 4,200.51 to 4,200.66                                 | 4,201.58 to 4,201.70                                      | 4,201.04 to 4,201.24                                                             |
| **Shafts**                           | Launch 44+10, reception 45+80                        | None. Sheeted trench runs on to the 51+80 shaft           | Launch 51+80, reception 54+10                                                    |
| **Support and digging**              | Steel sheets, dug dry                                | Pressed-in steel sheets, dug dry in three cells           | Launch: pressed-in sheets, dug dry. Reception: concrete caisson, dug under water |
| **Drive**                            | West to east, uphill                                 | Not applicable                                            | West to east, uphill                                                             |
| **Groundwater**                      | Clay, under 1 gpm, sump                              | Sheets cut off the sand; two bypass pipes carry the canal | Sealed shafts and a pressurized face. No dewatering                              |
| **Obstructions**                     | Six timber piles, cut by hand at the face            | None expected; excavator can reach anything               | Crusher takes the boulders. Door and air lock reach the face if it stops         |
| **Casing in**                        | Oct 23 to Nov 18, 2026                               | Nov 2 to Dec 30, 2026, canal restored                     | Sep 30 to Oct 8, 2026, grouted                                                   |

**The fall railroad drive depends on three things.** If either of the first two fails, we drive in March instead. The third costs time.

- **Railroad acceptance by Friday, August 14.** The plan gives August 10, with one resubmittal. That leaves four working days of float to the October 14 cutoff. Working Saturdays on both railroad shafts raises it to ten, so I want Saturdays from the start.

- **The Canal Company's written consent by July 31 to use its haul road while the canal is in water.** It is our only way into Work Area W, and it lies inside the 20-foot strip where the agreement bars wheel loads.

- **Water pressure in the deep gravel at 51+80.** The head is El. 4,219.6 and has risen about 0.1 ft a week since December. At El. 4,220.4 we must finish that shaft under water, which adds about 8 working days. On the present trend it gets there in early July, so plan for it. Those 8 days fit only if we have been working Saturdays.

**Last call:** if the machine is not ready to enter the right-of-way by 7 a.m. on Wednesday, October 7, we do not enter. The 60 comes back March 15, 2027. That finishes about May 11, 11 days after the April 30 in-service milestone (M-3), or about May 1 on six-day weeks.

##### Dmitri: what to tell Front Range by May 22

Reserve the **60-inch machine, August 31 to October 30, 2026**, with a **hold from March 15, 2027**. Order the **0.5-inch gauge cutters**, the air lock and the submerged recovery module. Ask for one intermediate jacking station. Get their written word that the crusher takes an 18-inch boulder at 24,000 psi. The contract wants our Methods Statement in before equipment is ordered (01 33 10, 1.01A), so Linh should send the Crossing C statement to the District on May 21.

#### 2. Crossing A: 3650 West

**Figure 1.** Crossing A, looking north. The old spur runs on our centerline. Vertical scale exaggerated.

(picture: Profile of Crossing A showing a 60 inch casing passing through six old timber piles between two shafts)

**What decides it is timber.** The 1951 drawing shows six trestle bents left in place, at Sta. 44+56, 44+70, 44+84, 44+98, 45+12 and 45+26. The center pile of each stands on our line and runs the full height of the bore. Boring A-2 hit creosoted wood at 44+98, 5 feet right, which is where the drawing puts the south pile of bent 4. The piles are too close together to steer between.

- **Method.** The clay stands open (stability number 2.7; under 5 is workable). The OFS-60 gives a crew room and a door to reach the face, cut each pile flush outside the shield and carry it out.

- **Guided auger bore (bid):** the pilot tube meets the first pile 36 feet in, and the auger fills the casing so nobody can reach the face. **Plain auger boring:** same problem, and it cannot steer, which drives over 100 feet require. **Microtunnel:** the crusher is made for rock, and fiber would wrap it. The 48 has no face access at all.

- **Casing.** 60 inches is the smallest size we can work in, and it is the shield we own. It sits concentric with the carrier on runners about 10 inches high. It clears the storm drain by 34 inches after tolerance; 18 is required.

- **Shafts.** Launch 34 x 14 ft (Sta. 43+86 to 44+20) with the base at El. 4,197.9. Reception about 18 x 16 ft (45+70 to 45+88). Interlocking sheets, braced in stages, dug in the dry. We drive uphill from the west so seepage drains back to the launch shaft.

- **Groundwater.** Sump and tank. The storm drain has a wet joint at 45+32, so watch it as the face passes. Street fill may hold some perched water.

- **Settlement.** About 0.4 to 0.5 inch with a 0.5-inch overcut, against a limit of 0.75 and an alert of 0.40. Hold the overcut to 0.5 inch and grout within 48 hours. At 1 inch it would exceed the limit.

- **Two items for our engineer.** Planned thrust is about 420 tons, and a plain thrust wall gives a safety factor of only 1.1, so it needs strengthening. Also, the A borings stop at El. 4,175 without finding the deep gravel. The shaft base needs it to be below about El. 4,158. I want one sealed sounding at each shaft before we order sheets.

#### 3. Crossing B: Brennan Lateral

**What decides it is the canal bed.** The March survey puts the bed on our line at El. 4,210.2. The bid drawing, from 1978, shows 4,213.5 (Figure 2). The scour has cut through the clay into the same loose sand we would be tunneling in, leaving 4.6 feet of sand over a 48-inch casing. That meets the 4-foot cover rule but cannot hold slurry. The gap between too little pressure and too much is about 80 psf, and a machine needs about 430. We would lose slurry into a running canal. Microtunneling is the only bored method permitted here, which leaves the open cut that Addendum 2 added.

- **Casing.** 48 inches is the minimum and is enough, because we set it by hand in a trench. It sits concentric, on runners about 4 inches high. Cover is 7.9 feet below the restored bed. It covers the whole canal easement, 50+10 to 51+10.

- **Trench.** Sheets pressed in with PIP-1, 8 feet clear inside, toed into the lake clay with sealed interlocks. Base at about El. 4,201.0 on 6 inches of crushed rock. Uplift safety factor is 1.36; 1.25 is required. Bulkheads split it into west bank, canal and east bank, so a storm can only reach one cell. Hold the casing down while the flowable fill is placed.

- **Canal flow.** Two 48-inch pipes across the trench carry the 15 cfs base flow, with about 100 cfs available. On 24 hours' storm notice we pull the dams and let the canal cell flood.

- **Groundwater.** The sheets should leak about 2 gpm. Stored water is about 28,000 gallons, pumped at 10 gpm into our tanks.

- **Obstructions.** None in the baseline. Anything found comes out with the excavator.

- **Restoration.** Back to the 1978 section for 60 feet each way: about 225 cubic yards below the template, riprap included. The sheets beside the casing stay, cut off 5 feet below grade.

- **A gap in our scope.** Sta. 51+20 to 51+80 is in neither crossing and is not on the C-300 open-cut list. I have the same crew carry the sheeted trench on to the shaft wall at 51+64.

#### 4. Crossing C: Railroad

**Figure 2.** Crossings B and C, looking north. Vertical scale exaggerated.

(picture: Profile of Crossings B and C showing the scoured canal, the launch shaft at 51+80, the railroad drive, the caisson at 54+10 and the artesian gravel rising to the east)

**What decides it is the water under the clay.** A gravel layer below the lake clay is under pressure, with its head almost at ground level. The clay is the plug. At 51+80 there are 41 feet of it under the shaft. At 54+10 the gravel rises, and only 18 feet would be left under the bid shaft. The table counts weight only, as the spec requires.

| **Shaft**                                         | **Uplift safety factor** | **Required** | **Result**                  |
|---------------------------------------------------|--------------------------|--------------|-----------------------------|
| **Launch at 51+80, dug dry**                      | 1.27                     | 1.25         | Holds, with little to spare |
| **Launch at 54+10, dug dry (bid)**                | 0.90                     | 1.25         | Blows in                    |
| **Reception at 54+10, sheeted and dug dry**       | 0.94                     | 1.25         | Blows in                    |
| **Reception caisson at 54+10, dug under water**   | 1.34                     | 1.25         | Holds                       |
| **Same caisson, pumped out on its concrete plug** | 1.49                     | 1.25         | Holds                       |

- **Method.** The bore is in flowing sand below groundwater, so the face must be pressurized. **Auger boring or an open shield** would need the sand drained: about 16 feet of drawdown under the tracks against a 2-foot limit, and about 85 gpm against our 20.

- **Machine.** The **48** has no way to reach its cutterhead, takes boulders to about 16 inches against the 18-inch baseline, and has no small cutters. The **72** comes too close to the gas casing. Lowered enough to clear it, it needs a deeper launch shaft, and that base falls just under 1.25. The **60** passes every test, and it is the only one available after January 3.

- **Casing.** The casing axis sits 3 inches below the carrier axis, on runners about 13 inches high. The test hole found the gas main inside a 24-inch casing, with its bottom at El. 4,208.5. We clear it by 28.7 inches, or 27.7 after tolerance; 24 is required. The bore stays in sand, just above the clay. Cover below base of rail is 18.5 feet.

##### Shafts

- **Launch, 51+80.** 32 x 16 ft inside, Sta. 51+64 to 51+96, base at El. 4,198.5, slab 12 inches. Sheets go in with PIP-1 to about El. 4,188, well above the gravel. Vibration would pack the loose sand beside the canal bank and the tracks. Grout a block behind the exit opening before launch. Drive uphill.

- **If the deep head reaches El. 4,220.4:** flood the shaft, dig below El. 4,204 under water and place a 3-foot tremie slab. That slab holds until the head is above ground level. Read P-1D, or its replacement, weekly, then daily below El. 4,206.

- **Reception, 54+10.** Concrete caisson, 18 ft inside with 2 ft walls, sunk by digging inside it with a clamshell, which also lifts out the cobbles. Keep the water in it at El. 4,218. Place a 4-foot tremie plug and do not pump until it reaches design strength. The machine breaks into the flooded caisson and comes out with the recovery module. There is no pile driving 37 feet from the 1908 warehouse, where a vibratory hammer could exceed the 0.20 in/s limit.

- **Manholes.** MH 4-4 and MH 4-5 are built inside these shafts at their mandatory stations.

- **Crane at Work Area W.** The 138 kV line is 34 feet south. Set up on the north side and keep every part of the crane and load within 14 feet south of the sewer line. Set the swing limit and post a spotter.

##### The drive

- **Face pressure.** Target 1,455 to 1,575 psf at the crown. The upper limit is 1,650 at the launch side, rising to 1,990 under the tracks. The workbook gives it at each change in cover.

- **Settlement.** 0.38 inch predicted, with a range of 0.30 to 0.50. The stop value is 0.50, so there is no room for lost ground at the face. The cutters supplied as standard would give 0.78, and the bid machine 0.62. We are over the 0.25 alert even in the best case, so the package must say so and give the response: raise lubricant pressure, then grout early from inside the casing.

- **Thrust.** About 280 tons planned. The thrust wall, not the frame, sets the limit: about 330 tons until our engineer proves more. If lubrication stops, the load climbs to about 840, so it runs through every stop.

- **Round the clock.** Once the face enters the right-of-way we work 24 hours a day until it leaves, weekend included. I allow four days of driving and two for stops.

- **Boulder that stops the machine.** Hold the face, pressurize the chamber to about 6.5 psi, enter through the door and break it up. Nothing is dug from the surface. Notify the Railroad at four hours.

- **Machine failure under a track.** Hold face pressure and repair it from inside. If it cannot be repaired, jack it through to the caisson while rail readings allow. If they do not, grout around it from inside and finish by hand under compressed air.

##### Groundwater handling, all crossings

Addendum 2 cut the combined discharge limit to 20 gpm. Our peak is about 17, in October, when we pump out the caisson at 15 gpm. All water goes through our treatment skid to the connection at MH 4-6, which is east of the tracks. Until the railroad casing is in, west-side water has to be tanked and trucked. After that, I want to run a hose through the casing.

#### 5. Order of work

Built on Dmitri's durations and a five-day week, with one shaft crew on each side of the railroad. Dates marked \* rest on a duration I assumed.

| **Work**                                           | **Start** | **Finish** | **Controls**                                            |
|----------------------------------------------------|-----------|------------|---------------------------------------------------------|
| **Railroad package: first review, 45 days**        | May 29    | Jul 13     | Resubmit by Jul 20; Jul 24 at the latest                |
| **Railroad second review, 21 days**                | Jul 20    | Aug 10     | No digging within 75 ft of the right-of-way before this |
| **A: launch shaft 44+10**                          | Jun 29    | Aug 4      | Notice to Proceed Jun 8; shoring submittal Jun 12       |
| **C: launch shaft 51+80 (west crew)**              | Aug 11    | Sep 15     | Canal haul road consent                                 |
| **C: caisson 54+10 (east crew)**                   | Aug 11    | Sep 29     | Must be flooded and ready before break-in               |
| **C: machine set-up**                              | Sep 16    | Sep 29     | Night and Sunday authorization in hand                  |
| **C: drive 203 ft** \*                             | Sep 30    | Oct 5      | Enter right-of-way Oct 1; last call Oct 7               |
| **C: contact grout**                               | Oct 6     | Oct 8      | Railroad bar starts Oct 15                              |
| **A: reception shaft 45+80** \*                    | Sep 16    | Oct 13     | West crew, after 51+80                                  |
| **A: set-up, drive and pile cutting** \*           | Oct 9     | Nov 18     | 13 shifts of drive plus one per pile                    |
| **A: contact grout, carrier, test, annulus grout** | Nov 19    | Dec 11     |                                                         |
| **B: bypass \* and shored open cut**               | Nov 2     | Dec 30     | Canal Company deadline Mar 1: 40 working days of float  |
| **B: trench 51+20 to 51+64** \*                    | Dec 31    | Jan 14     | Needs Railroad acceptance                               |
| **C: carrier and annulus grout**                   | Jan 4     | Jan 20     | No grouting in the right-of-way before Jan 4            |
| **B: carrier and annulus grout**                   | Jan 21    | Feb 5      |                                                         |
| **Manholes 4-2, 4-3, 4-4, 4-5**                    | Jan 15    | Mar 12     | In service by Apr 30: 35 working days of float          |

The railroad shafts take the west crew in August, so the 44+10 shaft stands braced and covered until October. An east launch, dug under water, takes 50 working days and would finish October 20, after the cutoff. That is a second reason to launch from the west.

#### 6. Jordan: where this differs from the bid

| **Item**           | **Bid**                                     | **Now**                                                | **Why**                                                                      |
|--------------------|---------------------------------------------|--------------------------------------------------------|------------------------------------------------------------------------------|
| **A method**       | 48 in guided auger, from the east, 5 shifts | 60 in open shield, from the west, 19 shifts            | Six timber piles in the bore                                                 |
| **B and C**        | One 440 ft drive                            | 120 ft open cut; separate 203 ft drive                 | Scoured canal bed will not hold slurry                                       |
| **C machine**      | 48 in                                       | 60 in, 0.5 in cutters, air lock, recovery module       | Boulders, face access, settlement, gas casing                                |
| **C launch**       | 54+10, vibratory sheets, dry, sumps         | 51+80, 32 x 16 ft, pressed sheets, dry                 | Deep gravel pressure; warehouse; schedule                                    |
| **C reception**    | Sheeted shaft at 49+70                      | Concrete caisson at 54+10, dug wet, tremie plug        | Same gravel pressure. The 49+70 shaft is deleted                             |
| **MH 4-4**         | Later, in a small pit                       | Inside the launch shaft                                | It is now the launch shaft                                                   |
| **Carrier grade**  | 2 in runners                                | Runners of about 10, 4 and 13 in                       | 2 in leaves 0.85 in at the couplings; 1 in is required, before any tolerance |
| **Groundwater**    | Sumps                                       | Cut-off sheets, treatment, trucking from the west side | 20 gpm cap; all water treated                                                |
| **Railroad dates** | Oct 19 to Nov 13                            | Sep 30 to Oct 8                                        | Barred Oct 15 to Jan 3                                                       |

**Also new to the number:** canal bypass, 225 cubic yards of bed fill and riprap, sheets left in place, the 44-foot trench at 51+20, night and Saturday work, a compressed-air crew on call, replacement piezometers, two soundings, and PCE-affected spoil east of 51+50. You were right to drop the dewatered auger bore.

#### 7. What we need others to agree to

| **Who**                     | **What**                                                                                                                                                                                      | **By**                           | **If not**                                       |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|--------------------------------------------------|
| **Railroad**                | Written acceptance of the package                                                                                                                                                             | Aug 10; Aug 14 at the latest     | Spring drive                                     |
| **Railroad**                | Its holiday list. That carrier work and a hose inside the casing are acceptable, and whether annulus grouting counts as barred grouting (I assume it does). Piezometer drilling near the line | In the package, May 29           | Carrier stays in January; keep trucking water    |
| **Canal Company**           | Legal highway loads on the haul road while the canal is in water. Offer timber mats and bank survey points                                                                                    | Jul 31                           | No fall drive. We need it again in March         |
| **Canal Company**           | Written acceptance of the open cut. Confirm the 20 ft load limit lifts at dry-up with base flow running. Accept cut-off sheets left below the bed. Give us a storm flow                       | Ask now; plan in by Oct 1        | No other permitted method works. Come back to me |
| **District**                | Night and Sunday work for the drive, with the City noise exception                                                                                                                            | Apply by Sep 1 (21 days minimum) | No drive                                         |
| **District**                | Move all four piezometers. P-1S and P-1D plot inside our launch shaft, P-3S and P-3D inside the caisson. Overlap readings, then seal the old holes                                            | Jul 15                           | Shafts cannot start                              |
| **District**                | Methods Statements for all three crossings (14-day review). Who owns 51+20 to 51+80. Trucking and hose for west-side water, or a west-side discharge point under the same cap                 | Jun 19                           | We carry the trench and truck the water          |
| **City**                    | Night lane closures and vacuum holes to confirm bents 1 and 6                                                                                                                                 | Jul 31                           | Rely on the 1951 sheet and A-2                   |
| **Gas and power utilities** | Gas: crossing notice and a watcher. Power: crane clearance                                                                                                                                    | Jul 31                           | No crane at 51+80                                |
| **Our engineer**            | Sealed settlement prediction for the package; shaft, thrust wall and caisson basis                                                                                                            | May 28                           | Package goes back unreviewed                     |

**Diane, one for you.** The canal bed and the gas casing both differ from the contract drawings. I suggest written notice to the District now, so any claim stays open. I expect the old piles to be ours: there is no baseline for buried objects, and the baseline report tells us to consider all record documents.

#### 8. Linh: the railroad package, and what still needs checking

The 45 days run from receipt, so get a dated receipt on May 29. The District is the licensee, so settle with them this week whether it goes in under their cover. Exhibit B returns incomplete packages without review. Each item it lists is covered here:

| **Exhibit B 2.1 item**          | **Memo**                                                                                                                                                                                                                      | **Workbook sheet**                           |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| **Method and casing**           | Sections 1 and 4                                                                                                                                                                                                              | Machine choice, Casing grade, Jacking        |
| **Shafts**                      | Section 4, Shafts                                                                                                                                                                                                             | Shaft base, Shoring loads, Layout, Vibration |
| **Face stability, groundwater** | Section 4, The drive and Groundwater                                                                                                                                                                                          | Face pressure, Groundwater, Piezometers      |
| **Obstructions, contingency**   | Section 4, last two bullets of The drive; Section 1, last call                                                                                                                                                                | Machine choice, Schedule                     |
| **Track settlement**            | Section 4, Settlement                                                                                                                                                                                                         | Settlement                                   |
| **Monitoring**                  | Prisms every 10 ft on each rail, 50 ft each side. Hourly while the face is within 50 ft of a track, daily for 14 days, then weekly for 6 weeks. Seismographs and settlement points at the warehouse; points on the canal bank | Inputs (limits)                              |

**Assumptions to check.** These are mine, not from the documents, and are marked orange in the workbook:

- Crusher limit of one third of shield diameter (Front Range to confirm).

- Sand friction angle of 30 degrees, settlement trough factors, and interlock leakage (our engineer).

- Durations: 20 days for the 45+80 shaft, 10 for shield set-up, one shift per pile, two days for stops at C, 5 for the bypass, 10 for the 51+20 trench, 8 for a wet finish at 51+80 (Dmitri).

- The 1951 west street line is today's Sta. 44+30. Both drawings show a 130-foot street, and boring A-2 fits.

- Still to name: a microtunnel operator with three drives of 200 feet or more in five years, and a person-entry superintendent with five years (33 05 07, 1.03).
