# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bldg3\_utility\_waste\_factors\_FY26.xlsx

[Open the file](inputs/Bldg3_utility_waste_factors_FY26.xlsx) · Excel workbook, 7 KB

**Sheet: Factors**

| Utility, material and waste factors, Building 3 |   |   |   |
|---|---|---|---|
| Facilities / EHS planning basis FY2026. S. Stone, rev. 2026-03-02. |   |   |   |
| Item | Value | Unit | Basis |
| GC-40 batches, plan | 120 | batches/yr | Even loading, 10 per month |
| City water per liter of PW made | 1.35 | L/L | RO/EDI skid reject and backwash included |
| PW electricity | 0.0095 | kWh/L | RO/EDI, ambient loop and UV |
| PW supply temperature | 20 | °C | Loop return average |
| CIP heating | 0.0014 | kWh/L per °C rise | TK-310 jacket heater, losses and hold included |
| Purified water (PW) | 0.045 | \$/L | Includes city water and sewer |
| Electricity | 0.092 | \$/kWh |   |
| BSA, Fraction V | 1.85 | \$/g | RM-0211 |
| Sodium azide solution, 5 % w/v | 0.06 | \$/mL | RM-0192, stocked for MB-series bead bulk |
| NaOH, 10 N | 3.1 | \$/L | RM-0054. PW for dilution counted 1:1 with solution volume |
| Citric acid, 50 % w/v | 2.4 | \$/L | Used at NT-2. 128 mL per mol NaOH |
| Azide aqueous waste, WT-12 | 1.15 | \$/L | Hauled in 1,000 L totes, transport and treatment |
| Gold reclaim liquid, GR-07 | 0.3 | \$/L | Net of gold credit |
| Electricity emission factor | 0.37 | kg CO2e/kWh | Corporate reporting factor |

**Sheet: Waste routes**

| Where Building 3 liquid streams may go |   |   |
|---|---|---|
| From EHS-114 rev 7. |   |   |
| Stream | Route | Condition |
| Any liquid containing sodium azide | WT-12 tote only | No azide to any drain, at any concentration. Copper and lead in the building drain lines. |
| Azide-free TFF permeate (borate, BSA, IgG) | Process sewer PS-3 | pH 6.0 to 11.5. No volume cap at current plan. |
| Caustic storage solution, spent CIP and their rinses | NT-2, then PS-3 | Neutralized in NT-2 to pH 6.0 to 9.0 before release. NT-2 working volume 300 L. |
| Liquid with visible gold (OD530 above 0.05) | GR-07 reclaim drum | No gold nanoparticles to the sewer. Drum returned to the refiner. |
| PW rinse with OD530 at or below 0.05 | Process sewer PS-3 | pH 6.0 to 11.5. |

## DR-26-031\_TFF\_characterization.xlsx

[Open the file](inputs/DR-26-031_TFF_characterization.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| DR-26-031  TFF characterization, GC-40 gold conjugate |   |
|---|---|
| L. Luna, Process Development. Runs 2026-02-23 to 2026-04-10. Issued 2026-04-14. |   |
| Item | Detail |
| Material | GC-40 conjugate (40 nm Au, adsorbed anti-analyte IgG, BSA blocked), pulled from production feed vessel CV-301. Feed OD530 0.98 to 1.03. Feed free IgG 2.9 to 3.2 µg/mL. |
| Pilot module | Halden Fluidics HF750-012: 750 kDa mPES hollow fiber, 0.75 mm lumen, 60 cm fiber length, 0.12 m². Same fiber, lumen and length as the production modules. |
| Pilot load | 24 L feed per run (200 L/m²). 20 to 22 °C. |
| OD convention | OD530, 1 cm path, read on dilution. OD·L used as the gold mass balance unit. |
| Sheets | 1 Flux-TMP; 2 Flux-OD; 3 IgG washout; 4 Stability; 5 Rinse; 6 CIP |
| Deviations | Run F-07 (OD 20, 6000 s⁻¹) repeated as F-07R after a permeate line leak. Only F-07R is reported. |
| Not tested | Loads above 200 L/m². OD above 60. Shear above 6000 s⁻¹. CIP below 0.1 N. |

**Sheet: 1 Flux-TMP**

| Permeate flux vs transmembrane pressure |   |   |   |
|---|---|---|---|
| Total recycle, crossflow set for 4000 s⁻¹ wall shear, 21 °C. Flux in L/m²·h, read after 10 min at each setting. |   |   |   |
| TMP (bar) | OD 1 | OD 10 | OD 40 |
| 0.05 | 30.7 | 22.2 | 14.5 |
| 0.1 | 50.1 | 34.8 | 22.8 |
| 0.15 | 63.4 | 42.5 | 26.7 |
| 0.2 | 72.3 | 46.9 | 29.7 |
| 0.3 | 81.8 | 50.5 | 31.7 |
| 0.4 | 86.3 | 52.1 | 32.2 |
| 0.6 | 89.2 | 52.3 | 32.6 |
| 0.8 | 88.4 | 51.9 | 32.7 |
| Module water permeability after a full run, before any cleaning (% of pre-run) |   |   |   |
| TMP during run (bar) | % of pre-run |   |   |
| 0.2 | 74 |   |   |
| 0.3 | 72 |   |   |
| 0.6 | 54 |   |   |

**Sheet: 2 Flux-OD**

| Permeate flux vs retentate OD |   |   |   |
|---|---|---|---|
| TMP 0.30 bar, 21 °C, concentration runs on the 0.12 m² pilot module. Flux in L/m²·h. |   |   |   |
| Retentate OD530 | 2000 s⁻¹ | 4000 s⁻¹ | 6000 s⁻¹ |
| 1 | 64.3 | 81 | 92.2 |
| 2 | 57.4 | 72.8 | 82.3 |
| 3 | 52 | 67.9 | 75.8 |
| 5 | 48.9 | 60.3 | 69.9 |
| 8 | 43.2 | 53.7 | 61.2 |
| 12 | 37.4 | 48 | 55.1 |
| 20 | 32.1 | 41.6 | 47.2 |
| 30 | 28.4 | 36.6 | 39.9 |
| 40 | 24.8 | 31 | 36.3 |
| 50 | 22.5 | 29.1 | 33.3 |
| 60 | 20.5 | 27.1 | 30 |

(1 chart on this sheet)

**Sheet: 3 IgG washout**

| Free IgG in retentate during constant-volume diafiltration |   |   |   |
|---|---|---|---|
| µg/mL by ELISA TM-118 (LOQ 0.010). Conjugate spun out before assay. 4000 s⁻¹, 0.30 bar. DV = diavolumes. |   |   |   |
| DV | Diafiltered at OD 10 | Diafiltered at OD 20 | Diafiltered at OD 40 |
| 0 | 3.39 | 3.57 | 3.81 |
| 1 | 1.36 | 1.48 | 1.73 |
| 2 | 0.554 | 0.603 | 0.775 |
| 3 | 0.217 | 0.259 | 0.332 |
| 4 | 0.085 | 0.103 | 0.148 |
| 5 | 0.034 | 0.044 | 0.063 |
| 6 | 0.014 | 0.018 | 0.028 |
| 8 | &lt;0.010 | &lt;0.010 | &lt;0.010 |

**Sheet: 4 Stability**

| Conjugate stability under recirculation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Total recycle, 21 °C. DLS Z-average and A650/A530 on diluted samples. Start values for this lot: 58.2 nm, 0.094. |   |   |   |   |   |   |   |
| Shear (s⁻¹) | OD530 | Z-avg 1 h (nm) | Z-avg 2 h (nm) | Z-avg 4 h (nm) | A650/A530 1 h | A650/A530 2 h | A650/A530 4 h |
| 2000 | 10 | 58.4 | 58.6 | 58.9 | 0.098 | 0.099 | 0.101 |
| 2000 | 40 | 58.7 | 59.1 | 59.8 | 0.1 | 0.105 | 0.113 |
| 2000 | 60 | 59.7 | 60.9 | 62.8 | 0.113 | 0.128 | 0.151 |
| 4000 | 10 | 58.5 | 58.7 | 59.1 | 0.098 | 0.099 | 0.104 |
| 4000 | 20 | 58.6 | 58.9 | 59.5 | 0.099 | 0.103 | 0.111 |
| 4000 | 40 | 58.8 | 59.3 | 60.3 | 0.1 | 0.107 | 0.12 |
| 4000 | 60 | 60.2 | 61.9 | 64.6 | 0.118 | 0.14 | 0.173 |
| 6000 | 10 | 58.7 | 59.1 | 59.9 | 0.099 | 0.106 | 0.114 |
| 6000 | 20 | 58.9 | 59.6 | 60.8 | 0.102 | 0.112 | 0.128 |
| 6000 | 40 | 59.4 | 60.4 | 62.3 | 0.11 | 0.121 | 0.146 |
| 6000 | 60 | 61.3 | 63.8 | 68 | 0.133 | 0.163 | 0.216 |

**Sheet: 5 Rinse**

| Rinse-out curves |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Single pass PW, samples from combined retentate and permeate outlet. Volume normalized to membrane area. |   |   |   |   |   |   |
| 5a. Flush from 0.1 N NaOH storage |   |   |   |   |   |   |
| PW (L/m²) | New module: cond. (µS/cm) | New module: pH | New module: TOC (mg/L) | 60-cycle module: cond. (µS/cm) | 60-cycle module: pH | 60-cycle module: TOC (mg/L) |
| 0 | 21800 | 12.9 | n/a | 21500 | 12.9 | n/a |
| 2.5 | 3150 | 12.1 | 18.4 | 4020 | 12.2 | 24.6 |
| 5 | 486 | 11 | 6.2 | 730 | 11.3 | 8.8 |
| 10 | 31 | 8.9 | 1.45 | 58 | 9.4 | 2.3 |
| 15 | 8.2 | 7.6 | 0.62 | 14.1 | 8.1 | 0.94 |
| 20 | 4.1 | 7.1 | 0.36 | 6.3 | 7.3 | 0.47 |
| 25 | 3 | 6.9 | 0.27 | 3.9 | 7 | 0.33 |
| 30 | 2.6 | 6.8 | 0.24 | 3.1 | 6.9 | 0.28 |
| 40 | 2.4 | 6.8 | 0.22 | 2.6 | 6.8 | 0.24 |
| 5b. Rinse after product drain and chase, before CIP |   |   |   |   |   |   |
| PW (L/m²) | OD530 of outlet |   |   |   |   |   |
| 0 | 2.6 |   |   |   |   |   |
| 2.5 | 0.41 |   |   |   |   |   |
| 5 | 0.044 |   |   |   |   |   |
| 7.5 | 0.017 |   |   |   |   |   |
| 10 | 0.008 |   |   |   |   |   |
| 15 | 0.005 |   |   |   |   |   |
| 20 | 0.004 |   |   |   |   |   |

**Sheet: 6 CIP**

| Cleaning trials |   |   |   |   |   |
|---|---|---|---|---|---|
| NaOH recirculation at 4000 s⁻¹ after the 10 L/m² rinse. Ten consecutive run/clean cycles per condition, product runs taken to OD 40. |   |   |   |   |   |
| Result is water permeability after the tenth clean, % of the value before the first run. |   |   |   |   |   |
| Trial | NaOH (N) | Temp (°C) | Time (min) | Volume (L/m²) | Permeability (%) |
| C1 | 0.5 | 45 | 60 | 20 | 98 |
| C2 | 0.5 | 45 | 30 | 10 | 97 |
| C3 | 0.25 | 45 | 30 | 10 | 96 |
| C4 | 0.1 | 45 | 60 | 10 | 95 |
| C5 | 0.1 | 45 | 30 | 10 | 93 |
| C6 | 0.1 | 22 | 30 | 10 | 81 |
| C7 | 0.1 | 22 | 60 | 10 | 86 |
| C8 | 0.25 | 22 | 60 | 10 | 91 |
| C9 | 0.5 | 22 | 60 | 10 | 94 |

## EQ-310\_TFF\_skid\_data\_sheet.pdf

[Open the file](inputs/EQ-310_TFF_skid_data_sheet.pdf) · PDF, 78 KB

```
--- page 1 of 2 ---
EQ-310  TFF skid SK-310 data sheet
Rev 3   2026-03-25   A. Webb, Process Equipment
Pedernales Diagnostics, Inc.  Building 3, Austin, TX
Page 1
1. Skid arrangement
Permeate and outlet header can be valved to WT-12, PS-3 or NT-2. Drain header XV-5 can be valved to BV-320,
GR-07, PS-3 or NT-2.
2. Vessels and volumes
Tag
Description
Volume
CV-301
Conjugation and feed vessel, glass lined
300 L, 240 L normal fill
TK-302
DF buffer tank, agitated
300 L, minimum 60 L to cover
agitator
TK-305
Portable DF buffer tank, agitated, on castors. Idle, connects at XV-2
100 L, minimum 15 L
TK-310
Recirculation tank, conical bottom, jacket heater to 60 °C
60 L maximum, 2.0 L minimum to
keep the pump suction covered
Piping
Pump, recirculation piping and fittings, less module lumen
1.3 L
BV-320
Bulk vessel, agitated, on load cells
20 L
Undrained
Left in the skid after gravity drain at XV-5, any module
0.5 L
Smallest volume that can be recirculated = TK-310 minimum + piping + module lumen volume. Chase volumes may
be pumped once around the loop and drained.

--- page 2 of 2 ---
EQ-310  TFF skid SK-310 data sheet
Rev 3   2026-03-25   A. Webb, Process Equipment
Pedernales Diagnostics, Inc.  Building 3, Austin, TX
Page 2
3. HF750 production modules (Halden Fluidics)
750 kDa mPES hollow fiber, 0.75 mm lumen, 60 cm fiber. One module mounts on the skid. All sizes below mount
with the spool kit on hand.
Part
Area (m²)
Lumen volume (L)
Price ($)
Stock
HF750-09
0.93
0.17
1,780
Order, 3 weeks
HF750-14
1.40
0.26
2,350
2 on shelf (MB-series spares)
HF750-21
2.10
0.39
3,200
Order, 3 weeks
HF750-28
2.80
0.53
4,100
3 on shelf (current)
HF750-42
4.20
0.79
5,750
Order, 6 weeks
Wall shear (s-1)
Crossflow per m² of membrane (L/min per m²)
Lumen pressure drop at 21 °C (bar)
2000
3.5
0.07
3000
5.3
0.10
4000
7.0
0.14
5000
8.8
0.17
6000
10.5
0.20
Vendor limits: TMP 2.0 bar, 60 °C, pH 2 to 13.5 (0.5 N NaOH at 50 °C).
4. Recirculation pump P-311
Rotary lobe, VFD. Operating range 5 to 60 L/min. Power at the meter with the HF750 module installed (read
2026-03-18):
Flow (L/min)
5
10
15
20
30
45
60
Power (kW)
0.15
0.21
0.28
0.38
0.62
1.05
1.60
5. Control
Level in TK-310 is held by LIC-310 on XV-1 (feed) or XV-2 (buffer) between 4 and 55 L. Crossflow is held by the
VFD on FI-312. TMP is held by PCV-316 and taken as (PI-313 + PI-315)/2 minus PI-317. Permeate total is read on
FI-318, ± 1 %. PW used by the skid and by DF buffer prep is totalized on FQ-31.
```

## MPI-0417\_RevF\_GC-40\_TFF\_purification.docx

[Open the file](inputs/MPI-0417_RevF_GC-40_TFF_purification.docx) · Word document, 93 KB

#### 1. Purpose and scope

Concentrates and purifies GC-40 gold conjugate from conjugation (MPI-0416) and formulates it as OD 20 bulk for dispensing (MPI-0419). Removes free IgG and conjugation salts. One batch is 240 L at OD530 1.0.

#### 2. References

QS-2208 GC-40 purification and bulk limits. EQ-310 skid data sheet. EHS-114 liquid waste routing. MPI-0416 Conjugation. MPI-0419 Bulk filtration and fill.

#### 3. Equipment and materials

| **Item**            | **ID / part**                                               | **Quantity per batch**                   |
|---------------------|-------------------------------------------------------------|------------------------------------------|
| TFF skid            | SK-310, recirculation tank TK-310                           | 1                                        |
| Hollow fiber module | HF750-28, 750 kDa mPES, 2.8 m²                              | 1 installed                              |
| DF buffer tank      | TK-302, 300 L                                               | 1                                        |
| DF buffer           | 5 mM borate, pH 8.5, BSA 2.0 mg/mL, sodium azide 0.05 % w/v | 275 L                                    |
| CIP solution        | 0.5 N NaOH                                                  | 56 L                                     |
| Storage solution    | 0.1 N NaOH                                                  | 14 L                                     |
| Purified water      | PW drop, meter FQ-31                                        | 280 L to skid, plus make-up of the above |

#### 4. Process settings

| **Setting**              | **Value**                                      | **Control**                   |
|--------------------------|------------------------------------------------|-------------------------------|
| Crossflow                | 29.5 L/min (6000 s⁻¹)                          | FI-312 / P-311 VFD            |
| TMP                      | 0.60 bar                                       | PCV-316                       |
| TK-310 level, feed stage | 50 L in the loop, held while CV-301 feeds      | LIC-310 on XV-1               |
| First concentration      | 240 L to 24 L (OD 10)                          | FI-318 total                  |
| Diafiltration            | 10 diavolumes at 24 L, constant volume (240 L) | LIC-310 on XV-2, FI-318 total |
| Final concentration      | 24 L to 8 L (OD 30)                            | FI-318 total                  |
| Temperature              | 18 to 24 °C                                    | Room                          |

#### 5. Process flow

(picture)

*Figure 1. Rev F process flow with nominal volumes per batch. The storage solution left in the skid (14 L) goes to NT-2 at the start of the next batch.*

#### 6. Procedure

| **Step** | **Instruction**                                                        | **Target**           | **Actual** | **By / date** |
|----------|------------------------------------------------------------------------|----------------------|------------|---------------|
|          | **6.1 Preparation**                                                    |                      |            |               |
| 1        | Prepare DF buffer in TK-302. Check pH and conductivity.                | 275 L; pH 8.5 ± 0.1  |            |               |
| 2        | Record module serial number and last permeability result.              | ≥ 70 % of new        |            |               |
| 3        | Drain storage solution from SK-310 to NT-2.                            | 14 L                 |            |               |
| 4        | Flush with PW, single pass, retentate and permeate outlets to NT-2.    | 112 L (40 L/m²)      |            |               |
| 5        | Equilibrate with DF buffer, single pass, to WT-12.                     | 14 L (5 L/m²)        |            |               |
|          | **6.2 Concentration and diafiltration**                                |                      |            |               |
| 6        | Sample CV-301 for OD530, Z-average, free IgG. Open XV-1 and fill loop. | 50 L in the loop     |            |               |
| 7        | Start P-311. Bring crossflow and TMP to setting. Permeate to WT-12.    | 29.5 L/min; 0.60 bar |            |               |
| 8        | Hold level until CV-301 is empty, then close XV-1 and concentrate.     | 24 L; permeate 216 L |            |               |
| 9        | Open XV-2. Diafilter at constant volume. Permeate to WT-12.            | 10 DV; 240 L         |            |               |
| 10       | Close XV-2. Concentrate. Permeate to WT-12.                            | 8 L; permeate 16 L   |            |               |
|          | **6.3 Recovery and formulation**                                       |                      |            |               |
| 11       | Stop P-311. Drain loop to BV-320.                                      | about 7.5 L          |            |               |
| 12       | Chase with DF buffer, once around the loop, drain to BV-320. Repeat.   | 2 × 1.5 L            |            |               |
| 13       | Read OD530. Adjust with DF buffer. Discard unused DF buffer to WT-12.  | OD 20.0 ± 1.0        |            |               |
| 14       | Sample bulk for QS-2208 release. Transfer to MPI-0419.                 | about 11.6 L         |            |               |
|          | **6.4 Cleaning and storage**                                           |                      |            |               |
| 15       | Rinse with PW, single pass. First 14 L to GR-07, balance to PS-3.      | 56 L (20 L/m²)       |            |               |
| 16       | Recirculate 0.5 N NaOH at 45 °C. Drain to NT-2.                        | 56 L; 60 min         |            |               |
| 17       | Flush with PW, single pass, to NT-2.                                   | 112 L (40 L/m²)      |            |               |
| 18       | Measure water permeability on the last of the flush.                   | ≥ 70 % of new        |            |               |
| 19       | Fill with 0.1 N NaOH, cap and tag.                                     | 14 L (5 L/m²)        |            |               |

#### 7. Waste

WT-12 receives everything that has touched DF buffer, about 503 L per batch with unused buffer. Neutralize NT-2 with 50 % citric acid before release to PS-3. Return GR-07 to the refiner when full.

#### 8. Revision history

| **Rev** | **Date**   | **Change**                                                      | **Author** |
|---------|------------|-----------------------------------------------------------------|------------|
| D       | 2021-11-08 | First issue on SK-310. Settings scaled from bead line MPI-0388. | J. Tanaka  |
| E       | 2023-02-27 | Second chase added. Yield limit raised to 94 %.                 | J. Tanaka  |
| F       | 2024-09-16 | Module changed from HF750-42 to HF750-28. Volumes per m² kept.  | A. White   |

## QS-2208\_GC-40\_purification\_limits.pdf

[Open the file](inputs/QS-2208_GC-40_purification_limits.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
QS-2208  GC-40 purification and bulk limits
Rev 5   Effective 2026-04-20   Owner: R. Thompson, Quality
Pedernales Diagnostics, Inc.  Building 3, Austin, TX
Page 1
1. Scope
Limits that any purification process for GC-40 bulk conjugate (40 nm gold, anti-analyte IgG) has to meet, whatever
equipment settings are used. GC-40 bulk goes to dispensing on the flu A/B and RSV strip lines.
2. Bulk release specification
Attribute
Limit
Method
OD530
20.0 ± 1.0
TM-104
Free IgG
≤ 0.050 µg/mL in the OD 20 bulk
TM-118
Z-average
≤ 65 nm
TM-121
A650/A530
≤ 0.150
TM-104
Buffer
5 mM borate, pH 8.5 ± 0.2, BSA 2.0 ± 0.3 mg/mL
TM-109, TM-112
Sodium azide
0.045 to 0.055 % w/v in the bulk
TM-115
Gold step yield
≥ 94 % of feed OD·L
Batch record
3. In-process limits
Item
Limit
Note
Purification time
≤ 5.0 h
From opening the feed valve to the end of the
last chase. 18 to 24 °C.
Growth in Z-average during
purification
≤ 3.0 nm
Against the feed sample. Applies to the whole
time the conjugate is recirculated.
OD530 in the skid
No fixed limit
Must sit inside the tested range and pass the
growth limit.
Feed free IgG
Up to 3.6 µg/mL
Upper action limit at conjugation. The
purification must clear this level, not just the
average.
Membrane water permeability
≥ 70 % of new
One measurement per batch, on PW, before
product is introduced.
Cleaning, each clean
Recovers permeability to ≥ 90 % over
ten run/clean cycles
Basis for choosing CIP conditions.
Flush before product contact
Conductivity ≤ 10 µS/cm, pH 6.0 to 8.0,
TOC ≤ 0.50 mg/L
At the outlet, both new and aged modules.
Setpoint to carry some margin above the first
passing volume.
Rinse before CIP
Outlet OD530 ≤ 0.05
Module storage
0.1 N NaOH, filled, capped, up to 14
days
Use fresh solution, not spent CIP.
4. Sodium azide
Azide is the storage preservative for the bulk. The purification runs the same day as conjugation and has been
assessed for bioburden without preservative for up to 8 h at 18 to 24 °C (MA-231, 2025-11-06). Azide is required
from bulk formulation onward. The feed from CV-301 contains none.

--- page 2 of 2 ---
QS-2208  GC-40 purification and bulk limits
Rev 5   Effective 2026-04-20   Owner: R. Thompson, Quality
Pedernales Diagnostics, Inc.  Building 3, Austin, TX
Page 2
5. What may change under CR-26-052
Open
Fixed
Module area within the HF750 family; crossflow; TMP;
concentration targets; diavolumes; level setpoint; recovery
chase
Colloid synthesis and conjugation (MPI-0415, MPI-0416);
batch size of 240 L at OD 1.0
Flush, rinse, CIP and storage conditions, and the order of
these steps
Membrane chemistry, cutoff and lumen size
Point of azide addition; buffer quantity prepared
Bulk buffer composition and the release specification
Waste routing within EHS-114
Skid SK-310 piping and vessels. No capital this fiscal year.
```

## SK-310\_GC40\_batch\_log\_2026.csv

[Open the file](inputs/SK-310_GC40_batch_log_2026.csv) · CSV table, 5 KB

| batch | date | module\_sn | nwp\_pct\_of\_new\_last\_cip | feed\_L | feed\_od530 | feed\_free\_igg\_ug\_mL | conc1\_min | df\_min | conc2\_min | bulk\_L | bulk\_od530 | yield\_pct | bulk\_a650\_a530 | bulk\_zavg\_nm | bulk\_free\_igg\_ug\_mL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GC40-26-001 | 2026-01-05 | HF750-28-1163 | 86 | 238 | 1.00 | 3.0 | 70 | 102 | 8 | 11.4 | 20.0 | 96.2 | 0.107 | 59.2 | &lt;0.010 |
| GC40-26-002 | 2026-01-06 | HF750-28-1163 | 85 | 240 | 1.04 | 2.9 | 73 | 107 | 8 | 12.2 | 19.7 | 96.5 | 0.114 | 59.7 | &lt;0.010 |
| GC40-26-003 | 2026-01-08 | HF750-28-1163 | 85 | 244 | 1.02 | 3.2 | 76 | 108 | 8 | 12.0 | 20.4 | 97.7 | 0.109 | 59.9 | &lt;0.010 |
| GC40-26-004 | 2026-01-09 | HF750-28-1163 | 84 | 244 | 1.00 | 2.8 | 71 | 102 | 8 | 11.6 | 20.2 | 96.6 | 0.109 | 60.3 | &lt;0.010 |
| GC40-26-005 | 2026-01-12 | HF750-28-1163 | 84 | 241 | 0.98 | 2.9 | 71 | 104 | 8 | 11.4 | 20.4 | 97.9 | 0.115 | 59.9 | &lt;0.010 |
| GC40-26-006 | 2026-01-14 | HF750-28-1163 | 83 | 237 | 1.02 | 2.7 | 72 | 106 | 8 | 11.4 | 20.4 | 96.9 | 0.112 | 59.7 | &lt;0.010 |
| GC40-26-007 | 2026-01-20 | HF750-28-1163 | 82 | 245 | 0.98 | 2.6 | 74 | 106 | 8 | 12.0 | 19.5 | 97.5 | 0.106 | 60.3 | &lt;0.010 |
| GC40-26-008 | 2026-01-27 | HF750-28-1163 | 82 | 238 | 0.99 | 2.5 | 72 | 106 | 8 | 11.7 | 19.7 | 97.6 | 0.111 | 59.3 | &lt;0.010 |
| GC40-26-009 | 2026-01-28 | HF750-28-1163 | 81 | 236 | 0.98 | 3.1 | 72 | 107 | 8 | 11.2 | 20.3 | 97.6 | 0.121 | 59.5 | &lt;0.010 |
| GC40-26-010 | 2026-02-03 | HF750-28-1163 | 80 | 238 | 0.99 | 3.0 | 72 | 106 | 8 | 11.7 | 19.5 | 97.2 | 0.116 | 59.9 | &lt;0.010 |
| GC40-26-011 | 2026-02-19 | HF750-28-1163 | 80 | 239 | 1.03 | 2.4 | 75 | 110 | 8 | 11.7 | 20.2 | 95.7 | 0.107 | 59.7 | &lt;0.010 |
| GC40-26-012 | 2026-02-24 | HF750-28-1163 | 79 | 242 | 0.98 | 3.2 | 74 | 107 | 8 | 11.5 | 20.0 | 97.0 | 0.113 | 59.9 | &lt;0.010 |
| GC40-26-013 | 2026-02-27 | HF750-28-1163 | 78 | 245 | 0.99 | 3.1 | 77 | 110 | 8 | 11.5 | 20.4 | 97.0 | 0.110 | 59.9 | &lt;0.010 |
| GC40-26-014 | 2026-03-02 | HF750-28-1163 | 77 | 236 | 1.03 | 2.9 | 72 | 107 | 8 | 11.7 | 20.1 | 96.2 | 0.117 | 60.3 | &lt;0.010 |
| GC40-26-015 | 2026-03-05 | HF750-28-1163 | 77 | 244 | 1.02 | 2.8 | 75 | 108 | 8 | 11.9 | 20.2 | 96.2 | 0.121 | 60.2 | &lt;0.010 |
| GC40-26-016 | 2026-03-09 | HF750-28-1163 | 76 | 236 | 1.03 | 3.2 | 73 | 109 | 8 | 12.1 | 19.6 | 97.6 | 0.114 | 60.2 | &lt;0.010 |
| GC40-26-017 | 2026-03-10 | HF750-28-1163 | 75 | 242 | 1.01 | 3.2 | 77 | 112 | 9 | 11.5 | 20.2 | 95.5 | 0.117 | 59.8 | &lt;0.010 |
| GC40-26-018 | 2026-03-11 | HF750-28-1163 | 74 | 241 | 0.97 | 3.3 | 75 | 109 | 8 | 11.4 | 19.7 | 96.0 | 0.114 | 59.3 | &lt;0.010 |
| GC40-26-019 | 2026-03-12 | HF750-28-1207 | 98 | 240 | 1.02 | 3.4 | 69 | 100 | 8 | 12.0 | 19.6 | 95.9 | 0.107 | 59.4 | &lt;0.010 |
| GC40-26-020 | 2026-03-17 | HF750-28-1207 | 98 | 235 | 1.01 | 3.5 | 65 | 96 | 7 | 11.3 | 20.1 | 95.5 | 0.112 | 59.9 | &lt;0.010 |
| GC40-26-021 | 2026-03-19 | HF750-28-1207 | 97 | 239 | 0.97 | 3.5 | 66 | 97 | 7 | 11.5 | 19.5 | 96.9 | 0.109 | 59.4 | &lt;0.010 |
| GC40-26-022 | 2026-03-24 | HF750-28-1207 | 96 | 240 | 1.04 | 2.8 | 68 | 99 | 8 | 11.9 | 20.1 | 96.2 | 0.121 | 59.9 | &lt;0.010 |
| GC40-26-023 | 2026-03-25 | HF750-28-1207 | 96 | 238 | 1.01 | 3.6 | 67 | 98 | 8 | 11.5 | 20.2 | 96.8 | 0.123 | 59.7 | &lt;0.010 |
| GC40-26-024 | 2026-03-27 | HF750-28-1207 | 95 | 240 | 0.99 | 2.8 | 70 | 101 | 8 | 11.6 | 20.0 | 98.1 | 0.122 | 60.1 | &lt;0.010 |
| GC40-26-025 | 2026-03-30 | HF750-28-1207 | 94 | 237 | 1.03 | 2.8 | 68 | 100 | 8 | 11.8 | 20.1 | 97.2 | 0.117 | 60.2 | &lt;0.010 |
| GC40-26-026 | 2026-03-31 | HF750-28-1207 | 94 | 239 | 1.01 | 2.8 | 68 | 100 | 8 | 11.2 | 20.4 | 95.6 | 0.119 | 59.7 | &lt;0.010 |
| GC40-26-027 | 2026-04-01 | HF750-28-1207 | 93 | 244 | 0.97 | 2.9 | 68 | 98 | 7 | 11.2 | 20.5 | 96.2 | 0.116 | 59.6 | &lt;0.010 |
| GC40-26-028 | 2026-04-02 | HF750-28-1207 | 93 | 243 | 0.98 | 2.7 | 68 | 98 | 8 | 11.9 | 19.5 | 97.9 | 0.122 | 59.5 | &lt;0.010 |
| GC40-26-029 | 2026-04-03 | HF750-28-1207 | 92 | 235 | 0.98 | 3.1 | 67 | 100 | 8 | 11.1 | 20.1 | 97.8 | 0.119 | 60.2 | &lt;0.010 |
| GC40-26-030 | 2026-04-06 | HF750-28-1207 | 91 | 238 | 1.03 | 3.0 | 69 | 101 | 8 | 11.8 | 20.0 | 96.7 | 0.109 | 60.1 | &lt;0.010 |
| GC40-26-031 | 2026-04-08 | HF750-28-1207 | 91 | 241 | 1.04 | 3.2 | 70 | 102 | 8 | 12.2 | 19.9 | 97.3 | 0.112 | 59.7 | &lt;0.010 |
| GC40-26-032 | 2026-04-10 | HF750-28-1207 | 90 | 239 | 1.02 | 3.0 | 68 | 100 | 8 | 12.0 | 19.9 | 97.7 | 0.111 | 60.3 | &lt;0.010 |
| GC40-26-033 | 2026-04-14 | HF750-28-1207 | 89 | 238 | 0.97 | 2.6 | 69 | 102 | 8 | 11.1 | 20.4 | 97.6 | 0.114 | 59.2 | &lt;0.010 |
| GC40-26-034 | 2026-04-16 | HF750-28-1207 | 89 | 237 | 1.00 | 2.9 | 69 | 113 | 8 | 11.4 | 20.0 | 96.3 | 0.114 | 60.0 | &lt;0.010 |
| GC40-26-035 | 2026-04-17 | HF750-28-1207 | 88 | 236 | 1.04 | 2.5 | 69 | 103 | 8 | 12.2 | 19.7 | 97.7 | 0.117 | 59.2 | &lt;0.010 |
| GC40-26-036 | 2026-04-20 | HF750-28-1207 | 87 | 238 | 1.04 | 3.5 | 71 | 105 | 8 | 12.3 | 19.8 | 98.0 | 0.106 | 60.2 | &lt;0.010 |
| GC40-26-037 | 2026-04-21 | HF750-28-1207 | 86 | 243 | 1.01 | 2.8 | 72 | 103 | 8 | 11.9 | 19.9 | 96.3 | 0.115 | 59.2 | &lt;0.010 |
| GC40-26-038 | 2026-04-24 | HF750-28-1207 | 86 | 242 | 1.03 | 3.2 | 73 | 105 | 8 | 12.5 | 19.6 | 98.0 | 0.108 | 59.4 | &lt;0.010 |
| GC40-26-039 | 2026-04-27 | HF750-28-1207 | 85 | 238 | 1.03 | 3.2 | 70 | 102 | 8 | 11.7 | 20.2 | 96.8 | 0.112 | 59.5 | &lt;0.010 |
| GC40-26-040 | 2026-04-30 | HF750-28-1207 | 84 | 239 | 1.01 | 2.8 | 74 | 108 | 8 | 11.8 | 19.8 | 96.2 | 0.115 | 59.4 | &lt;0.010 |

… (more columns in the original file)
