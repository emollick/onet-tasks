# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DIS-114\_RevB\_FS-26D\_design\_inputs.pdf

[Open the file](inputs/DIS-114_RevB_FS-26D_design_inputs.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Ahtanum Infusion Systems, Inc.   Yakima, WA
DIS-114 Rev B   FS-26D Flow Set
Released 2026-01-09
Page 1 of 2
Design Input Sheet: FS-26D Flow Set for SI-50 Infuser
Document
Revision
Project
Owner
Approved
DIS-114
B, 2026-01-09
P-2207 (20% IgG, two-site)
H. Jenkins
H. Jenkins, L. Perkins
1. System
The SI-50 is a mechanical spring driver for home subcutaneous infusion. It has no electronics or rate control. Flow
rate is set by the disposable flow set: one cut length of 40-0200 microbore tube in series with an ND-26D dual
needle set. The syringe, flow set and infusion sites are treated as level. Connector losses and tubing compliance
are negligible at these flows. Residual volume in the syringe and flow set is ignored.
SI-50
spring driver
60 mL syringe
filled to 50 mL
40-0200 microbore tube
cut length L (to be selected)
26G x 9 mm
26G x 9 mm
ND-26D needle set
force at pusher plate
glide force opposes plunger
one tube per set
two subcutaneous sites
2. Performance requirements
ID
Requirement
Acceptance across the use
population
DI-07
Peak total flow (both sites together) at any point in the 50 mL infusion is no
more than 64 mL/h
At least 99% of infusions
DI-08
Full 50 mL is delivered within 90 minutes
At least 95% of infusions
One infusion is any released pump, any syringe, a flow set from any accepted tubing lot, and any drug lot, under the
use conditions in section 4.
3. Candidate cut lengths
40-0200 tube: 16, 20, 24, 28 or 32 in. The cutter holds ± 0.25 in at all five. One length will be released. If more than
one meets DI-07 and DI-08, the shorter is preferred.

--- page 2 of 2 ---
Ahtanum Infusion Systems, Inc.   Yakima, WA
DIS-114 Rev B   FS-26D Flow Set
Released 2026-01-09
Page 2 of 2
4. Inputs to the flow model
Parameter
Value or source
Distribution
Spring force at pusher plate
SI-50_force_tests.xlsx, sheet Spring force
Fit to data
Syringe plunger glide force
SI-50_force_tests.xlsx, sheet Syringe glide
Fit to data
Syringe barrel ID
26.7 ± 0.1 mm (supplier drawing)
Uniform over tolerance
Tube ID, P/N 40-0200
Tubing_incoming_log_2025.xlsx, accepted lots
Fit to data, with lot-to-lot and
within-lot variation
Tube cut length
Nominal ± 0.25 in
Uniform over tolerance
Needle set flow resistance
ND26_needle_set_flow_test.csv
Fit to data
Drug viscosity
IgG20_viscosity_runs.csv
Fit against temperature, with
lot-to-lot variation
Drug temperature during
infusion
Mean 22.5 °C, SD 2.0 °C (home logger study HL-03, 61
patients, drug equilibrated to room)
Normal, limited to 17 to 28 °C
Tissue back pressure
Min 10, most likely 35, max 110 mmHg, same at both sites
and constant over the infusion (clinical advisor,
2025-10-02)
Triangular
Parameters are independent of one another unless the data show otherwise. IgG at 20% is treated as Newtonian
over the range of shear in this set.
5. Model check
Before the model is used for length selection, it is run against the 12 bench runs in TR-0219 using each run's own
pump, needle set, tube dimensions and fluid viscosity. The bench runs discharge to air, so back pressure is zero.
Criterion: mean error in 50 mL delivery time within ± 5%, and every run within ± 10%.
6. Part references
P/N
Description
Note
40-0200
Microbore tube, PVC, ID 0.0200 ± 0.0010 in, OD 0.060 in
Used in FS-26D
40-0240
Microbore tube, PVC, ID 0.0240 ± 0.0010 in, OD 0.060 in
Used in FS-18 only
30-0026
ND-26D dual needle set, 26G x 9 mm
Purchased complete
20-0060
60 mL luer-lock syringe
Purchased
7. Revision history
Rev
Date
Change
A
2025-10-06
First issue
B
2026-01-09
Added 16 in and 32 in candidates. Added model check criterion. Updated drug temperature to
HL-03 results.
```

## IgG20\_viscosity\_runs.csv

[Open the file](inputs/IgG20_viscosity_runs.csv) · CSV table, 2 KB

| # 20% IgG solution | customer-supplied lots (6). Cone-plate CP40 | 1000 1/s. Operator R. Padilla | 2025-12-08 to 2025-12-10 |   |
|---|---|---|---|---|
| # Shear sweep on IG5-1188 at 25 C: flat within 2% from 10 to 5000 1/s |   |   |   |   |
| run | drug\_lot | rep | temp\_C | viscosity\_mPa\_s |
| R1201 | IG5-1140 | 1 | 15.07 | 18.31 |
| R1202 | IG5-1140 | 2 | 15.01 | 18.45 |
| R1203 | IG5-1140 | 1 | 20.02 | 15.35 |
| R1204 | IG5-1140 | 2 | 19.99 | 15.16 |
| R1205 | IG5-1140 | 1 | 25.06 | 12.64 |
| R1206 | IG5-1140 | 2 | 25.03 | 12.78 |
| R1207 | IG5-1140 | 1 | 30.02 | 10.77 |
| R1208 | IG5-1140 | 2 | 29.89 | 10.89 |
| R1209 | IG5-1140 | 1 | 35.01 | 9.15 |
| R1210 | IG5-1140 | 2 | 34.99 | 9.12 |
| R1211 | IG5-1162 | 1 | 15.08 | 17.58 |
| R1212 | IG5-1162 | 2 | 15.0 | 17.64 |
| R1213 | IG5-1162 | 1 | 19.95 | 14.51 |
| R1214 | IG5-1162 | 2 | 20.04 | 14.41 |
| R1215 | IG5-1162 | 1 | 25.03 | 12.00 |
| R1216 | IG5-1162 | 2 | 24.98 | 12.09 |
| R1217 | IG5-1162 | 1 | 29.93 | 10.22 |
| R1218 | IG5-1162 | 2 | 29.94 | 10.30 |
| R1219 | IG5-1162 | 1 | 34.93 | 8.64 |
| R1220 | IG5-1162 | 2 | 35.05 | 8.50 |
| R1221 | IG5-1188 | 1 | 15.0 | 18.59 |
| R1222 | IG5-1188 | 2 | 15.09 | 18.12 |
| R1223 | IG5-1188 | 1 | 20.0 | 15.12 |
| R1224 | IG5-1188 | 2 | 19.99 | 15.34 |
| R1225 | IG5-1188 | 1 | 24.95 | 12.77 |
| R1226 | IG5-1188 | 2 | 25.02 | 12.72 |
| R1227 | IG5-1188 | 1 | 29.98 | 10.81 |
| R1228 | IG5-1188 | 2 | 30.14 | 10.57 |
| R1229 | IG5-1188 | 1 | 35.02 | 9.06 |
| R1230 | IG5-1188 | 2 | 34.9 | 9.10 |
| R1231 | IG5-1203 | 1 | 15.11 | 18.12 |
| R1232 | IG5-1203 | 2 | 14.98 | 18.21 |
| R1233 | IG5-1203 | 1 | 19.99 | 15.10 |
| R1234 | IG5-1203 | 2 | 19.97 | 15.07 |
| R1235 | IG5-1203 | 1 | 25.05 | 12.66 |
| R1236 | IG5-1203 | 2 | 24.93 | 12.55 |
| R1237 | IG5-1203 | 1 | 29.91 | 10.51 |
| R1238 | IG5-1203 | 2 | 29.99 | 10.57 |
| R1239 | IG5-1203 | 1 | 35.01 | 8.87 |
| R1240 | IG5-1203 | 2 | 34.99 | 8.83 |
| R1241 | IG5-1219 | 1 | 15.0 | 19.59 |
| R1242 | IG5-1219 | 2 | 14.92 | 19.93 |
| R1243 | IG5-1219 | 1 | 20.03 | 16.45 |
| R1244 | IG5-1219 | 2 | 20.03 | 16.27 |
| R1245 | IG5-1219 | 1 | 25.08 | 13.64 |
| R1246 | IG5-1219 | 2 | 25.1 | 13.70 |
| R1247 | IG5-1219 | 1 | 30.02 | 11.28 |
| R1248 | IG5-1219 | 2 | 30.03 | 11.32 |
| R1249 | IG5-1219 | 1 | 34.91 | 9.68 |
| R1250 | IG5-1219 | 2 | 34.96 | 9.59 |
| R1251 | IG5-1236 | 1 | 15.0 | 18.82 |
| R1252 | IG5-1236 | 2 | 15.02 | 18.93 |
| R1253 | IG5-1236 | 1 | 20.03 | 15.53 |
| R1254 | IG5-1236 | 2 | 20.04 | 15.69 |
| R1255 | IG5-1236 | 1 | 25.0 | 13.05 |
| R1256 | IG5-1236 | 2 | 25.0 | 12.87 |
| R1257 | IG5-1236 | 1 | 30.09 | 10.86 |

… (3 more rows in the original file)

## ND26\_needle\_set\_flow\_test.csv

[Open the file](inputs/ND26_needle_set_flow_test.csv) · CSV table, 2 KB

| # ND-26D dual 26G x 9 mm needle set (luer | Y | both legs | both needles). Set tested as one unit | both needles open to air |   |   |   |
|---|---|---|---|---|---|---|---|
| # Method TM-038 rev A. Regulated pressure at luer. Fluid 60% w/w glycerin-water | density 1.153 g/mL |   |   |   |   |   |   |
| # Needle set lot N5K022. Tech: P. Nakamura |   |   |   |   |   |   |   |
| date | set\_id | pressure\_kPa | fluid\_temp\_C | fluid\_visc\_mPa\_s | collect\_time\_s | mass\_collected\_g | remarks |
| 2025-12-03 | ND26-101 | 69.1 | 22.2 | 9.95 | 120 | 8.54 |   |
| 2025-12-03 | ND26-102 | 69.0 | 22.0 | 10.02 | 120 | 8.54 |   |
| 2025-12-03 | ND26-103 | 68.9 | 21.9 | 10.06 | 120 | 9.17 |   |
| 2025-12-03 | ND26-104 | 68.8 | 22.0 | 10.02 | 120 | 8.96 |   |
| 2025-12-03 | ND26-105 | 68.9 | 22.3 | 9.92 | 120 | 8.71 |   |
| 2025-12-03 | ND26-106 | 69.0 | 22.2 | 9.95 | 120 | 8.52 |   |
| 2025-12-03 | ND26-107 | 68.7 | 21.9 | 10.06 | 120 | 8.67 |   |
| 2025-12-03 | ND26-108 | 69.0 | 22.2 | 9.95 | 120 | 8.62 |   |
| 2025-12-03 | ND26-109 | 68.9 | 21.8 | 10.09 | 120 | 9.23 |   |
| 2025-12-03 | ND26-110 | 68.9 | 21.9 | 10.06 | 120 | 8.39 |   |
| 2025-12-03 | ND26-111 | 69.3 | 21.9 | 10.06 | 120 | 8.68 |   |
| 2025-12-03 | ND26-112 | 69.2 | 22.3 | 9.92 | 120 | 8.74 |   |
| 2025-12-03 | ND26-113 | 68.8 | 21.6 | 10.16 | 120 | 9.09 |   |
| 2025-12-03 | ND26-114 | 69.2 | 21.9 | 10.06 | 120 | 8.27 |   |
| 2025-12-03 | ND26-115 | 69.0 | 21.6 | 10.16 | 120 | 8.58 |   |
| 2025-12-03 | ND26-116 | 68.8 | 22.1 | 9.98 | 120 | 12.89 | VOID leak at luer, re-seated and rerun |
| 2025-12-03 | ND26-116 | 68.8 | 22.1 | 9.98 | 120 | 9.84 | rerun |
| 2025-12-04 | ND26-117 | 69.0 | 22.2 | 9.95 | 120 | 8.42 |   |
| 2025-12-04 | ND26-118 | 68.9 | 22.2 | 9.95 | 120 | 7.93 |   |
| 2025-12-04 | ND26-119 | 69.2 | 22.0 | 10.02 | 120 | 8.05 |   |
| 2025-12-04 | ND26-120 | 69.3 | 22.3 | 9.92 | 120 | 8.24 |   |
| 2025-12-04 | ND26-121 | 69.0 | 22.0 | 10.02 | 120 | 9.79 |   |
| 2025-12-04 | ND26-122 | 69.4 | 22.3 | 9.92 | 120 | 8.4 |   |
| 2025-12-04 | ND26-123 | 69.0 | 21.8 | 10.09 | 120 | 8.63 |   |
| 2025-12-04 | ND26-124 | 68.9 | 22.0 | 10.02 | 120 | 8.77 |   |

## SI-50\_force\_tests.xlsx

[Open the file](inputs/SI-50_force_tests.xlsx) · Excel workbook, 9 KB

**Sheet: Spring force**

| SI-50 driver: force at syringe pusher plate |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Build | Pilot build PB-07, 30 units |   |   |   |   |   |   |   |   |   |   |
| Method | TM-031 rev C, constant travel 20 mm/min, 22 °C lab |   |   |   |   |   |   |   |   |   |   |
| Units | N, at plunger position given as mL remaining in 60 mL syringe |   |   |   |   |   |   |   |   |   |   |
| Tested by | P. Nakamura |   |   |   |   |   |   |   |   |   |   |
| Pump S/N | Date | Time | Tech | Load cell | Force at 50 mL (N) | Force at 40 mL (N) | Force at 30 mL (N) | Force at 20 mL (N) | Force at 10 mL (N) | Force at 0 mL (N) | Remarks |
| SI50-0212 | 2025-11-17 | 08:00 | PN | LC-03 | 57.9 | 56.9 | 55.7 | 54.7 | 53.3 | 51.7 |   |
| SI50-0213 | 2025-11-17 | 08:35 | PN | LC-03 | 55.1 | 54 | 53.1 | 51.7 | 50.7 | 49 |   |
| SI50-0214 | 2025-11-17 | 09:10 | PN | LC-03 | 56.2 | 55.2 | 54.3 | 52.9 | 51.7 | 50.3 |   |
| SI50-0215 | 2025-11-17 | 09:45 | PN | LC-03 | 56.2 | 55.6 | 54.3 | 53.2 | 51.7 | 50.2 |   |
| SI50-0216 | 2025-11-17 | 10:20 | PN | LC-03 | 54.4 | 53.8 | 52.9 | 51.8 | 50.7 | 49.2 |   |
| SI50-0217 | 2025-11-17 | 10:55 | PN | LC-03 | 56.8 | 55.9 | 54.8 | 53.9 | 52.3 | 51 |   |
| SI50-0218 | 2025-11-17 | 11:30 | PN | LC-03 | 56.3 | 55.4 | 54.2 | 53.1 | 51.8 | 50.3 |   |
| SI50-0219 | 2025-11-17 | 12:05 | PN | LC-03 | 57.2 | 56.1 | 55.1 | 53.9 | 52.7 | 51 | slow first reading, repeated ok |
| SI50-0220 | 2025-11-17 | 12:40 | PN | LC-03 | 56.4 | 55.5 | 54.5 | 53 | 52.2 | 50.6 |   |
| SI50-0221 | 2025-11-17 | 13:15 | PN | LC-03 | 56.8 | 55.8 | 54.8 | 53.5 | 52.1 | 50.6 |   |
| SI50-0222 | 2025-11-18 | 08:00 | PN | LC-03 | 58.2 | 57.2 | 55.8 | 54.5 | 53.3 | 51.7 |   |
| SI50-0223 | 2025-11-18 | 08:35 | PN | LC-03 | 55.9 | 55 | 53.8 | 52.5 | 51.2 | 49.7 |   |
| SI50-0224 | 2025-11-18 | 09:10 | PN | LC-03 | 57.6 | 56.9 | 55.9 | 54.6 | 53.5 | 51.6 |   |
| SI50-0225 | 2025-11-18 | 09:45 | PN | LC-03 | 55.5 | 54.5 | 53.4 | 52.2 | 50.9 | 49.3 |   |
| SI50-0226 | 2025-11-18 | 10:20 | PN | LC-03 | 52.1 | 51.2 | 50.3 | 48.9 | 47.6 | 46.2 | VOID - load cell not zeroed, retest next row |
| SI50-0226 | 2025-11-18 | 10:34 | PN | LC-03 | 55.4 | 54.6 | 53.6 | 52.3 | 51 | 49.6 | retest, zero checked |
| SI50-0227 | 2025-11-18 | 10:55 | PN | LC-03 | 56.7 | 55.7 | 54.7 | 53.6 | 52 | 50.7 |   |
| SI50-0228 | 2025-11-18 | 11:30 | PN | LC-03 | 56.4 | 55.6 | 54.5 | 53.4 | 52.1 | 50.5 |   |
| SI50-0229 | 2025-11-18 | 12:05 | PN | LC-03 | 57.5 | 56.3 | 55.2 | 54.1 | 52.7 | 51.1 |   |
| SI50-0230 | 2025-11-18 | 12:40 | PN | LC-03 | 55.6 | 54.9 | 53.6 | 52.3 | 51.4 | 49.7 |   |
| SI50-0231 | 2025-11-18 | 13:15 | PN | LC-03 | 58.3 | 57.3 | 55.9 | 55 | 53.7 | 51.9 |   |
| SI50-0232 | 2025-11-19 | 08:00 | PN | LC-03 | 57.7 | 56.8 | 55.4 | 54.3 | 53 | 51 |   |
| SI50-0233 | 2025-11-19 | 08:35 | PN | LC-03 | 55.3 | 54.3 | 53.2 | 52.1 | 50.8 | 49.6 |   |
| SI50-0234 | 2025-11-19 | 09:10 | PN | LC-03 | 56.7 | 55.5 | 54.2 | 53.1 | 51.7 | 49.8 |   |
| SI50-0235 | 2025-11-19 | 09:45 | PN | LC-03 | 57.3 | 56.6 | 55 | 54 | 52.6 | 51 | cover screw replaced before test |
| SI50-0236 | 2025-11-19 | 10:20 | PN | LC-03 | 55.2 | 53.9 | 52.8 | 51.8 | 50.3 | 48.6 |   |
| SI50-0237 | 2025-11-19 | 10:55 | PN | LC-03 | 58.7 | 57.8 | 56.6 | 55.3 | 54.1 | 52.3 |   |
| SI50-0238 | 2025-11-19 | 11:30 | PN | LC-03 | 57 | 55.9 | 55 | 53.8 | 52.4 | 50.7 |   |
| SI50-0239 | 2025-11-19 | 12:05 | PN | LC-03 | 58.4 | 57.8 | 56.4 | 55.3 | 54.1 | 52.6 |   |
| SI50-0240 | 2025-11-19 | 12:40 | PN | LC-03 | 57.8 | 57 | 55.9 | 54.7 | 53.6 | 52 |   |
| SI50-0241 | 2025-11-19 | 13:15 | PN | LC-03 | 54.6 | 53.7 | 52.4 | 51.3 | 49.6 | 47.8 |   |

**Sheet: Syringe glide**

| 60 mL luer-lock syringe: plunger glide force |   |   |
|---|---|---|
| Syringe lot | 5G1187 (purchased, P/N 20-0060) |   |
| Method | TM-034 rev A, mean force over 50 mL to 0 mL travel, empty barrel, open tip, 20 mm/min, 22 °C |   |
| Tested by | P. Nakamura, 2025-11-20 |   |
| Sample | Mean glide force (N) | Remarks |
| 1 | 3.96 |   |
| 2 | 5.17 |   |
| 3 | 4.54 |   |
| 4 | 4.78 |   |
| 5 | 4.35 |   |
| 6 | 3.92 |   |
| 7 | 4.39 |   |
| 8 | 4.34 |   |
| 9 | 4.62 |   |
| 10 | 4.76 |   |
| 11 | 3.81 |   |
| 12 | 4.7 |   |
| 13 | 3.79 |   |
| 14 | 3.55 |   |
| 15 | 2.62 |   |
| 16 | 3.43 |   |
| 17 | 2.78 |   |
| 18 | 4.58 |   |
| 19 | 4.1 |   |
| 20 | 4.94 |   |
| 21 | 3.22 |   |
| 22 | 3.06 |   |
| 23 | 4.34 |   |
| 24 | 3.77 |   |
| 25 | 4.99 |   |

## TR-0219\_bench\_runs.xlsx

[Open the file](inputs/TR-0219_bench_runs.xlsx) · Excel workbook, 7 KB

**Sheet: Bench runs**

| Prototype flow set bench runs, TR-0219 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Setup | SI-50 driver, 60 mL syringe filled to 50 mL, prototype 40-0200 tubing, ND-26D needle set. Needles dripping to a beaker on the balance, level with the syringe. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fluid | 65% w/w glycerin-water, density 1.168 g/mL. Viscosity measured at run temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Readout | Elapsed time when the balance reaches each delivered volume, from first drop. Set primed before start. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tech | P. Nakamura |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Pump S/N | Needle set | Nominal length (in) | Measured length (in) | Measured tube ID (in) | Fluid temp (°C) | Fluid viscosity (mPa·s) | Time to 10 mL (min) | Time to 20 mL (min) | Time to 30 mL (min) | Time to 40 mL (min) | Time to 50 mL (min) | Remarks |
| BV-01 | 2025-12-15 | SI50-0213 | ND26-121 | 20 | 19.96 | 0.0199 | 22.2 | 14 | 10.6 | 21.3 | 32.3 | 43.5 | 55.1 |   |
| BV-02 | 2025-12-15 | SI50-0227 | ND26-108 | 28 | 28.08 | 0.0201 | 22.6 | 13.79 | 13.5 | 27.2 | 41.3 | 55.7 | 70.5 |   |
| BV-03 | 2025-12-15 | SI50-0222 | ND26-120 | 20 | 20.2 | 0.0203 | 22.5 | 13.84 | 10 | 20.1 | 30.6 | 41.3 | 52.4 |   |
| BV-04 | 2025-12-15 | SI50-0238 | ND26-124 | 28 | 28.07 | 0.0205 | 22.2 | 14 | 12.9 | 26 | 39.3 | 52.9 | 67.3 |   |
| BV-05 | 2025-12-16 | SI50-0221 | ND26-106 | 20 | 19.9 | 0.0198 | 21.9 | 14.15 | 11.2 | 22.7 | 34.4 | 46.5 | 58.8 | bubble cleared at prime |
| BV-06 | 2025-12-16 | SI50-0216 | ND26-101 | 28 | 28.18 | 0.0199 | 21.7 | 14.26 | 14.7 | 29.5 | 44.9 | 60.3 | 76.4 |   |
| BV-07 | 2025-12-16 | SI50-0236 | ND26-103 | 20 | 20.06 | 0.0203 | 21.9 | 14.15 | 10.6 | 21.4 | 32.5 | 43.8 | 55.6 |   |
| BV-08 | 2025-12-16 | SI50-0235 | ND26-113 | 28 | 27.96 | 0.02 | 22.2 | 14 | 13.7 | 27.6 | 42 | 56.6 | 71.8 |   |
| BV-09 | 2025-12-17 | SI50-0217 | ND26-102 | 20 | 20.2 | 0.0198 | 22 | 14.1 | 11.3 | 22.9 | 34.7 | 46.8 | 59.3 |   |
| BV-10 | 2025-12-17 | SI50-0229 | ND26-104 | 28 | 27.81 | 0.0199 | 21.7 | 14.26 | 13.7 | 27.6 | 41.8 | 56.3 | 71.4 | balance draft shield fitted from here on |
| BV-11 | 2025-12-17 | SI50-0237 | ND26-118 | 20 | 20.01 | 0.0202 | 21.3 | 14.47 | 10.5 | 21.1 | 32 | 43.2 | 54.7 |   |
| BV-12 | 2025-12-17 | SI50-0241 | ND26-107 | 28 | 28.04 | 0.0201 | 21.2 | 14.52 | 14.3 | 29 | 44 | 59.5 | 75.7 |   |

## Tubing\_incoming\_log\_2025.xlsx

[Open the file](inputs/Tubing_incoming_log_2025.xlsx) · Excel workbook, 12 KB

**Sheet: Incoming log**

| Incoming inspection log: microbore tubing, 2025 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Plan | Sample 10 pieces per lot. Lot accepted on lot mean ID within drawing limits. |   |   |   |   |   |   |   |   |
| ID method | Air flow gauge AG-02, mean ID over a 12 in piece, resolution 0.00001 in |   |   |   |   |   |   |   |   |
| Drawing limits | 40-0200: ID 0.0200 ± 0.0010 in, OD 0.060 ± 0.002 in      40-0240: ID 0.0240 ± 0.0010 in, OD 0.060 ± 0.002 in |   |   |   |   |   |   |   |   |
| Inspector | L. Simpson |   |   |   |   |   |   |   |   |
| Insp. report | Date received | P/N | Extruder lot | Piece | ID (in) | OD (in) | Insp. | Lot disp. | Remarks |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 1 | 0.0203 | 0.0597 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 2 | 0.0208 | 0.0597 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 3 | 0.0207 | 0.0603 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 4 | 0.0205 | 0.0592 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 5 | 0.0209 | 0.0607 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 6 | 0.0204 | 0.0594 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 7 | 0.0205 | 0.0602 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 8 | 0.0203 | 0.0599 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 9 | 0.0208 | 0.0602 | LS | ACC |   |
| IR-1115 | 2025-02-11 | 40-0200 | T25-0318 | 10 | 0.0207 | 0.0602 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 1 | 0.0236 | 0.0606 | LS | ACC | FS-18 set, old P/N |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 2 | 0.024 | 0.0601 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 3 | 0.0244 | 0.0601 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 4 | 0.0238 | 0.0604 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 5 | 0.0243 | 0.0606 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 6 | 0.0239 | 0.0594 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 7 | 0.0238 | 0.0602 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 8 | 0.0241 | 0.0608 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 9 | 0.024 | 0.0602 | LS | ACC |   |
| IR-1125 | 2025-02-19 | 40-0240 | T25-0329 | 10 | 0.0242 | 0.0598 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 1 | 0.02 | 0.0599 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 2 | 0.0199 | 0.0604 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 3 | 0.0202 | 0.0603 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 4 | 0.0204 | 0.0604 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 5 | 0.0204 | 0.06 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 6 | 0.0202 | 0.0599 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 7 | 0.0202 | 0.0607 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 8 | 0.0199 | 0.0601 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 9 | 0.0204 | 0.0602 | LS | ACC |   |
| IR-1132 | 2025-03-10 | 40-0200 | T25-0341 | 10 | 0.0199 | 0.06 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 1 | 0.0195 | 0.0599 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 2 | 0.0197 | 0.0596 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 3 | 0.0196 | 0.0598 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 4 | 0.0191 | 0.06 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 5 | 0.0193 | 0.0606 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 6 | 0.0196 | 0.06 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 7 | 0.0198 | 0.0607 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 8 | 0.0195 | 0.0603 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 9 | 0.0198 | 0.0597 | LS | ACC |   |
| IR-1138 | 2025-04-07 | 40-0200 | T25-0367 | 10 | 0.0194 | 0.0597 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 1 | 0.0193 | 0.0601 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 2 | 0.0201 | 0.0612 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 3 | 0.0198 | 0.0595 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 4 | 0.02 | 0.06 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 5 | 0.0197 | 0.0602 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 6 | 0.0196 | 0.0603 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 7 | 0.0196 | 0.0604 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 8 | 0.0199 | 0.0605 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 9 | 0.0199 | 0.0602 | LS | ACC |   |
| IR-1142 | 2025-05-05 | 40-0200 | T25-0402 | 10 | 0.0197 | 0.0597 | LS | ACC |   |
| IR-1152 | 2025-05-29 | 40-0200 | T25-0419 | 1 | 0.0197 | 0.0597 | LS | ACC |   |
| IR-1152 | 2025-05-29 | 40-0200 | T25-0419 | 2 | 0.0199 | 0.0598 | LS | ACC |   |
| IR-1152 | 2025-05-29 | 40-0200 | T25-0419 | 3 | 0.0198 | 0.0598 | LS | ACC |   |
| IR-1152 | 2025-05-29 | 40-0200 | T25-0419 | 4 | 0.0201 | 0.0596 | LS | ACC |   |

… (96 more rows in the original file)
