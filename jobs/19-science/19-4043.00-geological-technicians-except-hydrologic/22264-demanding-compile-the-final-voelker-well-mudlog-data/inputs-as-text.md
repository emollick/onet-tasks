# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-DD-07\_Mudlog\_Data\_Requirements.pdf

[Open the file](inputs/CC-DD-07_Mudlog_Data_Requirements.pdf) · PDF, 4 KB

```
Copperas Creek Gas Storage Company
Mudlog Digital Data Delivery Requirements, CC-DD-07, Rev. 2 (March 2025)
Prepared by Ama Riley, Data Management. Approved by Emily Chavez, P.E., Reservoir Engineering.
1. Purpose
Contractor mudlog data are loaded directly to the storage field database and used beside wireline logs. Each well is
delivered as one LAS file and one workbook. Raw recorder files stay with the contractor.
2. LAS file
CWLS LAS 2.0, unwrapped, null value -999.25, step 1.0 ft. File name is the 10-digit API number followed by
_MUDLOG.las. The first index is the first whole foot below the depth at which logging began; the last is driller's total
depth. The well section carries company, well, field, location, county, state, service company, date and API number.
The parameter section carries KB and ground elevation, casing depth and size, and bit size.
Mnemonic
Unit
Content
DEPT
FT
Index. Driller's depth below KB, corrected to steel line measurement.
ROP
FT/HR
Average penetration rate over the foot, rotating on-bottom time only.
WOB
KLBF
Average on-bottom weight on bit.
SPP
PSI
Average on-bottom standpipe pressure.
LAGS
STK
Pump strokes, as the pump was dressed at the time, needed to carry cuttings from that foot to surface.
TGAS
UNITS
Total gas released by that foot of rock.
C1, C2, C3
PPM
Chromatograph methane, ethane, propane released by that foot of rock. Values may be interpolated between
consecutive valid analyses.
3. Index convention
Each value describes the foot of hole that ends at the index depth. The value at 901.0 is for rock drilled from 900.0 to
901.0. Gas and cuttings are placed at the depth they came from, not at bit depth when they reached surface. Do not
shift to wireline depth. We tie to wireline after loading.
4. Gas
Gas curves hold only gas released from the rock as it was drilled. Gas from any other source is left out of the curves
and entered in the event register with its time, bit depth and size. Footage with no valid reading is null. Zero means
measured zero.
5. Workbook
Sheet
Content
DATA
Same values as the LAS file, one row per foot.
SAMPLES
One row per sample caught: sample number, interval as bagged, corrected interval (from, to), catch time, lithology
percentages, description, shows.
EVENTS
Register of connections, trips, gas events, lost returns, and equipment or recorder interruptions, with rig time and
corrected depth.
LAG
Lag check tests, and how the lag in use was worked out from them.
ADJUSTMENTS
Every change made between the field record and the delivered value: what, where, how much, on what evidence.
6. Time
Times in the workbook are Central rig time. State CDT or CST where a time could be read two ways.
```

## EDR\_Voelker2OB\_10sec.csv

[Open the file](inputs/EDR_Voelker2OB_10sec.csv) · CSV table, 1.3 MB

| # SPOON RIVER DRILLING CO. RIG 4 - ELECTRONIC DRILLING RECORDER EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # WELL: VOELKER TRUST NO. 2-OB   COUNTY: PEORIA IL   INTERVAL: 10-SEC |   |   |   |   |   |   |   |   |   |   |   |   |
| # CLOCK: DOGHOUSE (CENTRAL | WINDOWS AUTO)   DEPTH DATUM: KB |   |   |   |   |   |   |   |   |   |   |   |
| # PUMP 1: TRIPLEX  STROKE 8.000 IN  LINER 6.000 IN  EFF 95 PCT  0.06645 BBL/STK |   |   |   |   |   |   |   |   |   |   |   |   |
| # EXPORTED 11/02/2026 08:12 |   |   |   |   |   |   |   |   |   |   |   |   |
| DATE | TIME | HOLE\_DEPTH\_FT | BIT\_DEPTH\_FT | ROP\_FPH | WOB\_KLB | RPM | SPM1 | STKS\_TOTAL | SPP\_PSI | FLOW\_IN\_GPM | FLOW\_OUT\_PCT | HKLD\_KLB |
| 10/30/2026 | 07:14:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.4 |
| 10/30/2026 | 07:14:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.0 |
| 10/30/2026 | 07:14:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 33.3 |
| 10/30/2026 | 07:14:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.6 |
| 10/30/2026 | 07:14:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |
| 10/30/2026 | 07:14:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:15:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.1 |
| 10/30/2026 | 07:15:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.7 |
| 10/30/2026 | 07:15:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.5 |
| 10/30/2026 | 07:15:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.8 |
| 10/30/2026 | 07:15:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:15:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.9 |
| 10/30/2026 | 07:16:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.3 |
| 10/30/2026 | 07:16:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.6 |
| 10/30/2026 | 07:16:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.5 |
| 10/30/2026 | 07:16:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.7 |
| 10/30/2026 | 07:16:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.6 |
| 10/30/2026 | 07:16:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.0 |
| 10/30/2026 | 07:17:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:17:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |
| 10/30/2026 | 07:17:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.4 |
| 10/30/2026 | 07:17:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.8 |
| 10/30/2026 | 07:17:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:17:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.6 |
| 10/30/2026 | 07:18:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.0 |
| 10/30/2026 | 07:18:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:18:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.0 |
| 10/30/2026 | 07:18:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.1 |
| 10/30/2026 | 07:18:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.3 |
| 10/30/2026 | 07:18:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.8 |
| 10/30/2026 | 07:19:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.9 |
| 10/30/2026 | 07:19:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.1 |
| 10/30/2026 | 07:19:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.9 |
| 10/30/2026 | 07:19:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.6 |
| 10/30/2026 | 07:19:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.4 |
| 10/30/2026 | 07:19:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.3 |
| 10/30/2026 | 07:20:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.9 |
| 10/30/2026 | 07:20:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |
| 10/30/2026 | 07:20:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.6 |
| 10/30/2026 | 07:20:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.5 |
| 10/30/2026 | 07:20:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.6 |
| 10/30/2026 | 07:20:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:21:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.9 |
| 10/30/2026 | 07:21:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.6 |
| 10/30/2026 | 07:21:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.1 |
| 10/30/2026 | 07:21:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.2 |
| 10/30/2026 | 07:21:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.1 |
| 10/30/2026 | 07:21:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.8 |
| 10/30/2026 | 07:22:00 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 31.8 |
| 10/30/2026 | 07:22:10 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |
| 10/30/2026 | 07:22:20 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.3 |
| 10/30/2026 | 07:22:30 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.4 |
| 10/30/2026 | 07:22:40 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |
| 10/30/2026 | 07:22:50 | 262.00 | 200.00 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0 | 0 | 0 | 32.5 |

… (19,184 more rows in the original file)

## GAS\_Unit2\_Voelker2OB\_30sec.csv

[Open the file](inputs/GAS_Unit2_Voelker2OB_30sec.csv) · CSV table, 194 KB

| # ILLINOIS VALLEY WELLSITE SERVICES | INC. - LOGGING UNIT 2 - GAS RECORDER EXPORT |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # WELL: VOELKER TRUST NO. 2-OB |   |   |   |   |   |   |
| # TIME = UNIT 2 RECORDER CLOCK |   |   |   |   |   |   |
| # TGAS: FID TOTAL GAS | UNITS (1 UNIT = 100 PPM METHANE EQUIV.) |   |   |   |   |   |
| # C1-C4: CHROMATOGRAPH | PPM BY VOL. | 3-MIN CYCLE | STAMPED AT INJECTION |   |   |   |
| DATE | TIME | TGAS\_U | C1\_PPM | C2\_PPM | C3\_PPM | C4\_PPM |
| 10/30/2026 | 07:14:00 | 4.4 | 367 | 31 | 13 | 5 |
| 10/30/2026 | 07:14:30 | 4.4 |   |   |   |   |
| 10/30/2026 | 07:15:00 | 4.0 |   |   |   |   |
| 10/30/2026 | 07:15:30 | 4.0 |   |   |   |   |
| 10/30/2026 | 07:16:00 | 6.3 |   |   |   |   |
| 10/30/2026 | 07:16:30 | 3.6 |   |   |   |   |
| 10/30/2026 | 07:17:00 | 4.0 | 161 | 13 | 6 | 2 |
| 10/30/2026 | 07:17:30 | 3.5 |   |   |   |   |
| 10/30/2026 | 07:18:00 | 99.5 |   |   |   |   |
| 10/30/2026 | 07:18:30 | 101.0 |   |   |   |   |
| 10/30/2026 | 07:19:00 | 99.5 |   |   |   |   |
| 10/30/2026 | 07:19:30 | 100.7 |   |   |   |   |
| 10/30/2026 | 07:20:00 | 100.0 | 10418 | 0 | 0 | 0 |
| 10/30/2026 | 07:20:30 | 1.0 |   |   |   |   |
| 10/30/2026 | 07:21:00 | 0.6 |   |   |   |   |
| 10/30/2026 | 07:21:30 | 2.6 |   |   |   |   |
| 10/30/2026 | 07:22:00 | 1.2 |   |   |   |   |
| 10/30/2026 | 07:22:30 | 1.4 |   |   |   |   |
| 10/30/2026 | 07:23:00 | 1.2 | 100 | 8 | 4 | 1 |
| 10/30/2026 | 07:23:30 | 1.2 |   |   |   |   |
| 10/30/2026 | 07:24:00 | 2.2 |   |   |   |   |
| 10/30/2026 | 07:24:30 | 1.5 |   |   |   |   |
| 10/30/2026 | 07:25:00 | 2.2 |   |   |   |   |
| 10/30/2026 | 07:25:30 | 0.8 |   |   |   |   |
| 10/30/2026 | 07:26:00 | 3.7 | 315 | 26 | 11 | 5 |
| 10/30/2026 | 07:26:30 | 3.0 |   |   |   |   |
| 10/30/2026 | 07:27:00 | 4.1 |   |   |   |   |
| 10/30/2026 | 07:27:30 | 3.4 |   |   |   |   |
| 10/30/2026 | 07:28:00 | 4.0 |   |   |   |   |
| 10/30/2026 | 07:28:30 | 3.0 |   |   |   |   |
| 10/30/2026 | 07:29:00 | 4.1 | 345 | 29 | 12 | 5 |
| 10/30/2026 | 07:29:30 | 4.0 |   |   |   |   |
| 10/30/2026 | 07:30:00 | 3.4 |   |   |   |   |
| 10/30/2026 | 07:30:30 | 4.6 |   |   |   |   |
| 10/30/2026 | 07:31:00 | 4.5 |   |   |   |   |
| 10/30/2026 | 07:31:30 | 3.5 |   |   |   |   |
| 10/30/2026 | 07:32:00 | 3.4 | 279 | 25 | 10 | 4 |
| 10/30/2026 | 07:32:30 | 3.9 |   |   |   |   |
| 10/30/2026 | 07:33:00 | 3.5 |   |   |   |   |
| 10/30/2026 | 07:33:30 | 4.0 |   |   |   |   |
| 10/30/2026 | 07:34:00 | 4.2 |   |   |   |   |
| 10/30/2026 | 07:34:30 | 3.4 |   |   |   |   |
| 10/30/2026 | 07:35:00 | 4.6 | 386 | 32 | 14 | 6 |
| 10/30/2026 | 07:35:30 | 3.0 |   |   |   |   |
| 10/30/2026 | 07:36:00 | 3.8 |   |   |   |   |
| 10/30/2026 | 07:36:30 | 4.1 |   |   |   |   |
| 10/30/2026 | 07:37:00 | 4.6 |   |   |   |   |
| 10/30/2026 | 07:37:30 | 4.4 |   |   |   |   |
| 10/30/2026 | 07:38:00 | 4.3 | 371 | 31 | 13 | 5 |
| 10/30/2026 | 07:38:30 | 3.3 |   |   |   |   |
| 10/30/2026 | 07:39:00 | 4.4 |   |   |   |   |
| 10/30/2026 | 07:39:30 | 3.1 |   |   |   |   |
| 10/30/2026 | 07:40:00 | 3.3 |   |   |   |   |
| 10/30/2026 | 07:40:30 | 4.9 |   |   |   |   |

… (6,359 more rows in the original file)

## Rig4\_Pipe\_Tally\_Voelker2OB.xlsx

[Open the file](inputs/Rig4_Pipe_Tally_Voelker2OB.xlsx) · Excel workbook, 10 KB

**Sheet: Rack strap**

| SPOON RIVER DRILLING CO. - RIG 4 |   |
|---|---|
| Pipe strap on rack, 10/29/2026 - 4-1/2 in. 16.60# DP and BHA |   |
| Strapped by W. Boudreaux / threads off |   |
| BHA |   |
| Item | Length (ft) |
| 7-7/8 in. IADC 517 insert bit | 0.75 |
| Bit sub w/ float | 2.48 |
| 6-1/4 x 2-1/4 in. DC #1 | 30.42 |
| 6-1/4 x 2-1/4 in. DC #2 | 30.18 |
| 6-1/4 x 2-1/4 in. DC #3 | 30.61 |
| 6-1/4 x 2-1/4 in. DC #4 | 29.94 |
| 6-1/4 x 2-1/4 in. DC #5 | 30.37 |
| 6-1/4 x 2-1/4 in. DC #6 | 30.55 |
| 6-1/4 x 2-1/4 in. DC #7 | 30.22 |
| 6-1/4 x 2-1/4 in. DC #8 | 30.08 |
| XO sub | 1.35 |
| BHA total | 246.95 |
| Kelly in below KB, kelly down | 38.5 |
| Drill pipe, order picked up off rack |   |
| Rack no. | Length (ft) |
| 1 | 31.12 |
| 2 | 31.17 |
| 3 | 31.82 |
| 4 | 31.66 |
| 5 | 31.13 |
| 6 | 31.61 |
| 7 | 31.57 |
| 8 | 32.12 |
| 9 | 31.28 |
| 10 | 31.95 |
| 11 | 31.88 |
| 12 | 31.46 |
| 13 | 31.66 |
| 14 | 31.35 |
| 15 | 31.25 |
| 16 | 31.99 |
| 17 | 31.3 |
| 18 | 30.81 |
| 19 | 31.66 |
| 20 | 31.54 |
| 21 | 31.18 |
| 22 | 31.55 |
| 23 | 31.36 |
| 24 | 31.55 |
| 25 | 31.25 |
| 26 | 31.89 |
| 27 | 31.75 |
| 28 | 31.49 |
| 29 | 31.48 |
| 30 | 31.05 |
| 31 | 31.24 |
| 32 | 31.19 |
| 33 | 31.58 |
| 34 | 31.23 |
| 35 | 30.94 |
| 36 | 31.92 |
| 37 | 31.26 |
| 38 | 31.33 |
| 39 | 31.25 |
| 40 | 30.81 |

… (12 more rows in the original file)

**Sheet: KD record**

| SPOON RIVER DRILLING CO. - RIG 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kelly-down record - Voelker Trust No. 2-OB |   |   |   |   |   |   |   |
| KD = BHA + kelly in + pipe in hole. Driller fills in at each connection, doghouse clock. |   |   |   |   |   |   |   |
| Line | Date | Time | KD depth before conn (ft) | Jt added (ft) | KD depth after (ft) | Driller | Note |
| 1 | 10/30 | 08:26 | 285.45 | 31.12 | 316.57 | WB |   |
| 2 | 10/30 | 08:55 | 316.57 | 31.17 | 347.74 | WB |   |
| 3 | 10/30 | 09:23 | 347.74 | 31.82 | 379.56 | WB |   |
| 4 | 10/30 | 09:51 | 379.56 | 31.66 | 411.22 | WB |   |
| 5 | 10/30 | 10:22 | 411.22 | 31.13 | 442.35 | WB |   |
| 6 | 10/30 | 11:05 | 442.35 | 31.61 | 473.96 | WB |   |
| 7 | 10/30 | 12:01 | 473.96 | 31.57 | 505.53 | WB |   |
| 8 | 10/30 | 12:56 | 505.53 | 32.12 | 537.65 | WB |   |
| 9 | 10/30 | 13:55 | 537.65 | 31.28 | 568.93 | WB |   |
| 10 | 10/30 | 14:52 | 568.93 | 31.95 | 600.88 | WB |   |
| 11 | 10/30 | 15:52 | 600.88 | 31.88 | 632.76 | WB |   |
| 12 | 10/30 | 16:35 | 632.76 | 31.46 | 664.22 | WB |   |
| 13 | 10/30 | 17:10 | 664.22 | 31.66 | 695.88 | WB |   |
| 14 | 10/30 | 17:45 | 695.88 | 31.35 | 727.23 | WB |   |
| 15 | 10/30 | 18:16 | 727.23 | 31.25 | 758.48 | WB |   |
| 16 | 10/30 | 19:18 | 758.48 | 31.3 | 789.78 | DG | EDR reading long, set back to book |
| 17 | 10/30 | 19:48 | 789.78 | 30.81 | 820.59 | DG |   |
| 18 | 10/30 | 20:31 | 820.59 | 31.66 | 852.25 | DG |   |
| 19 | 10/30 | 21:32 | 852.25 | 31.54 | 883.79 | DG |   |
| 20 | 10/30 | 22:24 | 883.79 | 31.18 | 914.97 | DG |   |
| 21 | 10/30 | 23:02 | 914.97 | 31.55 | 946.52 | DG | lost returns, see tour sheet |
| 22 | 10/31 | 00:04 | 946.52 | 31.36 | 977.88 | DG |   |
| 23 | 10/31 | 01:06 | 977.88 | 31.55 | 1009.43 | DG |   |
| 24 | 10/31 | 02:07 | 1009.43 | 31.25 | 1040.68 | DG |   |
|   | 10/31 |   |   |   | 1072.69 | WB | SLM out of hole, hole depth 1043.0. Book was 1011.0. Corr to SLM. |
| 25 | 10/31 | 12:37 | 1072.69 | 31.89 | 1104.58 | WB |   |
| 26 | 10/31 | 13:38 | 1104.58 | 31.75 | 1136.33 | WB |   |
| 27 | 10/31 | 14:41 | 1136.33 | 31.49 | 1167.82 | WB |   |
| 28 | 10/31 | 15:44 | 1167.82 | 31.48 | 1199.3 | WB |   |
| 29 | 10/31 | 16:38 | 1199.3 | 31.05 | 1230.35 | WB |   |
| 30 | 10/31 | 17:15 | 1230.35 | 31.24 | 1261.59 | WB |   |
| 31 | 10/31 | 17:54 | 1261.59 | 31.19 | 1292.78 | WB |   |
| 32 | 10/31 | 18:35 | 1292.78 | 31.58 | 1324.36 | WB |   |
| 33 | 10/31 | 19:13 | 1324.36 | 31.23 | 1355.59 | DG |   |
| 34 | 10/31 | 19:51 | 1355.59 | 30.94 | 1386.53 | DG |   |
| 35 | 10/31 | 20:30 | 1386.53 | 31.92 | 1418.45 | DG |   |
| 36 | 10/31 | 21:36 | 1418.45 | 31.26 | 1449.71 | DG |   |
| 37 | 10/31 | 22:48 | 1449.71 | 31.33 | 1481.04 | DG |   |
| 38 | 10/31 | 23:59 | 1481.04 | 31.25 | 1512.29 | DG |   |
| 39 | 11/01 | 01:10 | 1512.29 | 30.81 | 1543.1 | DG |   |
| 40 | 11/01 | 01:19 | 1543.1 | 31.77 | 1574.87 | DG |   |
| 41 | 11/01 | 02:24 | 1574.87 | 31.32 | 1606.19 | DG |   |
| 42 | 11/01 | 03:38 | 1606.19 | 31.82 | 1638.01 | DG |   |
| 43 | 11/01 | 06:50 | 1638.01 | 31.51 | 1669.52 | DG |   |
| 44 | 11/01 | 08:02 | 1669.52 | 31.48 | 1701 | WB |   |
| 45 | 11/01 | 09:15 | 1701 | 31.58 | 1732.58 | WB |   |
| 46 | 11/01 | 10:08 | 1732.58 | 31.58 | 1764.16 | WB |   |

**Sheet: SLM 10-31**

| SPOON RIVER DRILLING CO. - RIG 4 |   |
|---|---|
| Steel line measurement out of hole, trip for bit, 10/31/2026 |   |
| Top joint first. D. Gray / R. Pruitt on tape |   |
| Out no. | Length (ft) |
| 1 | 31.27 |
| 2 | 31.55 |
| 3 | 31.37 |
| 4 | 31.57 |
| 5 | 31.18 |
| 6 | 31.55 |
| 7 | 31.66 |
| 8 | 30.8 |
| 9 | 31.29 |
| 10 | 31.98 |
| 11 | 31.25 |
| 12 | 31.34 |
| 13 | 31.66 |
| 14 | 31.47 |
| 15 | 31.9 |
| 16 | 31.95 |
| 17 | 31.29 |
| 18 | 32.09 |
| 19 | 31.55 |
| 20 | 31.61 |
| 21 | 31.13 |
| 22 | 31.66 |
| 23 | 31.82 |
| 24 | 31.17 |
| 25 | 31.13 |
| DP total | 787.24 |
| BHA | 246.95 |
| Kelly in, bit on btm | 8.83 |
| SLM hole depth | 1043.02 |

## Rig4\_Tour\_Reports\_V2-03\_to\_V2-09.pdf

[Open the file](inputs/Rig4_Tour_Reports_V2-03_to_V2-09.pdf) · PDF, 14 KB

```
--- page 1 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-03
Date 10/29/2026
Tour 07:00-19:00
Driller W. Boudreaux
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 4
Depth in 262
Depth out 262
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
4.00
WOC, cut off and weld head
3.50
Nipple up BOP, flow line, rotating head
1.00
Test BOP and csg to 300 psi, 30 min, held
2.00
Strap and caliper DP on rack, 52 jts
1.50
Set up for loggers, clean pits
12.00
Total
Pump
#1 triplex, 8 in. stroke, 6 in. liners, 95% eff by bucket test 10/28
Mud
Fresh water and gel, 8.7 ppg, vis 34
Bit / string
4-1/2 in. 16.60# (3.826 ID); BHA 246.95 ft: bit, sub w/ float, 8 DC 6-1/4 x 2-1/4, XO. Not in hole yet.
Remarks
Surface hole 12-1/4 to 262, pipe set at 258 KB, cmt to surface 10/28.
Illinois Valley loggers rigged up, trap in possum belly, line run to unit.
Signed: W. Boudreaux

--- page 2 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-04
Date 10/29/2026
Tour 19:00-07:00
Driller D. Gray
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 3
Depth in 262
Depth out 262
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
3.00
Finish WOC
3.50
PU BHA and DP, tag cmt at 231
5.50
Wait on daylight, service rig
12.00
Total
Pump
#1 triplex 6 in. x 8 in.
Mud
Gel 8.7 ppg, vis 34
Bit / string
Bit #2 7-7/8 in. IADC 517. 4-1/2 in. 16.60# (3.826 ID); BHA 246.95 ft: bit, sub w/ float, 8 DC 6-1/4 x 2-1/4, XO
Remarks
Quiet night. Doghouse recorder synced to phone time.
Signed: D. Gray

--- page 3 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-05
Date 10/30/2026
Tour 07:00-19:00
Driller W. Boudreaux
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 4
Depth in 262
Depth out 769
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
1.00
Drill cmt and shoe 231-262
9.00
Drill 262-769
1.75
Connections
0.25
Service rig, circ, misc
12.00
Total
Pump
64 spm, 6 in. liners, 179 gpm
Mud
8.9 ppg, vis 36, WL 12
Bit / string
Bit #2 in at 262. WOB 22, 62 rpm. 4-1/2 in. 16.60# (3.826 ID); BHA 246.95 ft: bit, sub w/ float, 8 DC 6-1/4 x 2-1/4, XO
Remarks
Shale and coal to about 400, then Keokuk and Burlington lime, slow. Back in shale near 612, drilling
good.
Busy end of tour, pit jet plugged. Tongs slipping, changed dies 18:40.
No losses.
Signed: W. Boudreaux

--- page 4 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-06
Date 10/30/2026
Tour 19:00-07:00
Driller D. Gray
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 4
Depth in 737
Depth out 1011
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
6.25
Drill to 1011
1.00
Connections
0.75
Circ for trip
3.00
POOH for bit, SLM out
1.00
Out of hole. Bit, rig service
12.00
Total
Pump
64 spm, 6 in. liners
Mud
9.0 ppg, vis 38. Mixed 20 sx fiber and 10 sx mica
Bit / string
Bit #2 out at 1011, 7-7/8, teeth T4 B3 I. 4-1/2 in. 16.60# (3.826 ID); BHA 246.95 ft: bit, sub w/ float, 8 DC 6-1/4 x 2-1/4, XO
Remarks
Recorder 32 ft long to pipe book at first connection. Set recorder back to book.
Lost partial returns at 890, 22:35. Flow line down by about a third. Kept drilling, LCM pill 23:40. Full
returns by 00:30 at 958. Lost about 150 bbl, built volume with gel water.
Strung out of hole on steel line. Tape says 1043.0, book says 1011.0. Left for daylights to sort.
Signed: D. Gray

--- page 5 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-07
Date 10/31/2026
Tour 07:00-19:00
Driller W. Boudreaux
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 4
Depth in 1043
Depth out 1313
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
2.25
Out of hole. Pump work, test BOP
2.25
TIH
0.25
Wash to btm, circ
6.50
Drill 1043-1313
0.75
Connections
12.00
Total
Pump
Pulled 6 in. liners, two washed. Put in 5-1/2 in. liners and pistons, 8 in. stroke. 74 spm, 173 gpm
Mud
9.3 ppg, vis 40. Bar to 9.3 before TIH
Bit / string
Bit #3 in at 1043, 7-7/8 in. IADC 517. Same string.
Remarks
Corrected board and recorder to SLM 1043.02 at 09:12.
Gas at btms up after trip. Shale under the dolomite from 1190.
Signed: W. Boudreaux

--- page 6 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-08
Date 10/31/2026
Tour 19:00-07:00
Driller D. Gray
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 3
Depth in 1313
Depth out 1641
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
9.75
Drill to 1641
1.25
Connections
0.75
Circ before short trip
1.25
Short trip to 1000, tight 1210-1290
13.00
Total
Pump
74 spm, 5-1/2 in. liners
Mud
9.3 ppg, vis 41, WL 10
Bit / string
Bit #3. WOB 22, 62 rpm. Same string.
Remarks
13 hr tour, clocks back.
Trenton lime and dolomite, hard, even drilling.
Full returns all night.
Signed: D. Gray

--- page 7 of 7 ---
SPOON RIVER DRILLING CO. - RIG 4 - DRILLER'S TOUR REPORT
Report V2-09
Date 11/01/2026
Tour 07:00-19:00
Driller W. Boudreaux
Well Voelker Trust No. 2-OB
Loc Sec 14-T7N-R6E Peoria Co.
Operator Copperas Creek Gas
Storage
Crew 4
Depth in 1641
Depth out 1748 TD
Datum KB, 11.0 ft above GL
Casing 8-5/8 in. 24# (8.097 ID) at
258 ft
Hours
Operation
3.00
Drill 1641-1748, TD 10:25
0.25
Connections
1.25
Circ and cond for logs
2.25
POOH, lay down DC
3.50
Tri-County Wireline, GR-caliper, M. Novak
1.75
Rig down loggers, service rig
12.00
Total
Pump
74 spm, 5-1/2 in. liners
Mud
9.3 ppg, vis 44
Bit / string
Bit #3 out at TD 1748, T3 B3 I
Remarks
Sand at 1718, drilled off fast. TD called by geologist.
Wireline TD 1744.5, few ft of fill.
Signed: W. Boudreaux
```

## Sample\_Catch\_Log\_Voelker2OB.xlsx

[Open the file](inputs/Sample_Catch_Log_Voelker2OB.xlsx) · Excel workbook, 16 KB

**Sheet: Samples**

| ILLINOIS VALLEY WELLSITE SERVICES, INC.  -  CUTTINGS SAMPLE CATCH LOG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Well: Voelker Trust No. 2-OB    Rig: Spoon River Drilling Rig 4    Unit 2    10-ft samples, washed &amp; dried, 1 set to ISGS, 1 set to client |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loggers: H. Hughes (days 06-18), R. Pruitt (nights 18-06)    Times: doghouse clock    Depths: KB |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spl No. | From (ft) | To (ft) | Date | Time caught | By | % SH | % SLTST | % SS | % LS | % DOL | % CHT | % COAL | Description | Fluor / cut | Remarks |
| 1 | 262 | 270 | 10/30 | 08:17 | HH | 70 | 20 | 10 |   |   |   |   | SH, gry, mica, sft; SLTST, gry, arg; SS, lt gry, v f-f gr, mica, arg | NFSOC |   |
| 2 | 270 | 280 | 10/30 | 08:23 | HH | 70 | 20 | 10 |   |   |   |   | SH, gry, mica, sft; SLTST, gry, arg; SS, lt gry, v f-f gr, mica, arg | NFSOC |   |
| 3 | 280 | 290 | 10/30 | 08:36 | HH | 50 | 15 | 5 |   |   |   | 30 | SH, gry, sft, slty; COAL, blk, brt, blky, pyr; SLTST, gry, arg | NFSOC |   |
| 4 | 290 | 300 | 10/30 | 08:44 | HH | 75 | 25 |   |   |   |   |   | SH, gry, sft, slty; SLTST, gry, arg | NFSOC |   |
| 5 | 300 | 310 | 10/30 | 08:51 | HH | 75 | 25 |   |   |   |   |   | SH, gry, mica, sft; SLTST, gry, arg | NFSOC |   |
| 6 | 310 | 320 | 10/30 | 09:05 | HH | 75 | 25 |   |   |   |   |   | SH, gry, sft, slty; SLTST, gry, mica | NFSOC |   |
| 7 | 320 | 330 | 10/30 | 09:11 | HH | 75 | 25 |   |   |   |   |   | SH, med-dk gry, sl carb; SLTST, gry, mica | NFSOC |   |
| 8 | 330 | 340 | 10/30 | 09:19 | HH | 30 | 20 | 50 |   |   |   |   | SS, lt gry, v f-f gr, mica, arg; SH, gry, sft, slty; SLTST, gry, mica | NFSOC |   |
| 9 | 340 | 350 | 10/30 | 09:32 | HH | 25 | 20 | 55 |   |   |   |   | SS, lt gry, v f-f gr, mica, arg; SH, med-dk gry, sl carb; SLTST, gry, mica | NFSOC |   |
| 10 | 350 | 360 | 10/30 | 09:39 | HH | 70 | 15 | 10 | 5 |   |   |   | SH, gry, mica, sft; SLTST, gry, mica; SS, lt gry, v f-f gr, mica, arg | NFSOC |   |
| 11 | 360 | 370 | 10/30 | 09:46 | HH | 80 | 15 |   | 5 |   |   |   | SH, gry, sft, slty; SLTST, gry, mica | NFSOC |   |
| 12 | 370 | 380 | 10/30 | 10:00 | HH | 80 | 15 |   | 5 |   |   |   | SH, gry, mica, sft; SLTST, gry, arg | NFSOC |   |
| 13 | 380 | 390 | 10/30 | 10:06 | HH | 80 | 15 |   | 5 |   |   |   | SH, med-dk gry, sl carb; SLTST, gry, mica | NFSOC |   |
| 14 | 390 | 400 | 10/30 | 10:13 | HH | 80 | 15 |   | 5 |   |   |   | SH, med-dk gry, sl carb; SLTST, gry, arg | NFSOC |   |
| 15 | 400 | 410 | 10/30 | 10:27 | HH | 65 | 10 |   | 15 | 10 |   |   | SH, gry, mica, sft; LS, lt gry-bf, crin, med xln, tt; SLTST, gry, mica; DOL, lt gry, f xln, sl argil | NFSOC |   |
| 16 | 410 | 420 | 10/30 | 10:40 | HH | 65 | 10 |   | 15 | 10 |   |   | SH, gry, sft, slty; LS, lt gry-bf, crin, med xln, tt; SLTST, gry, mica; DOL, lt gry, f xln, sl argil | NFSOC |   |
| 17 | 420 | 430 | 10/30 | 10:49 | HH | 65 | 10 |   | 15 | 10 |   |   | SH, med-dk gry, sl carb; LS, wh-bf, crin, crs, sl chalky; SLTST, gry, mica; DOL, lt gry, f xln, sl argil | NFSOC |   |
| 18 | 430 | 440 | 10/30 | 11:04 | HH | 15 |   |   | 70 |   | 15 |   | LS, wh-bf, crin, crs, sl chalky; SH, med-dk gry, sl carb; CHT, wh-lt gry, trnsl | NFSOC |   |
| 19 | 440 | 450 | 10/30 | 11:27 | HH | 5 |   |   | 80 |   | 15 |   | LS, crm-lt gry, foss, crin, tt; CHT, wh-lt gry, trnsl | NFSOC |   |
| 20 | 450 | 460 | 10/30 | 11:42 | HH | 10 |   |   | 75 |   | 15 |   | LS, lt gry, f-med xln, foss; CHT, wh, opq; SH, gry, sft, slty | NFSOC |   |
| 21 | 460 | 470 | 10/30 | 11:58 | HH | 5 |   |   | 80 |   | 15 |   | LS, wh-bf, crin, crs, sl chalky; CHT, wh, trip | NFSOC |   |
| 22 | 470 | 480 | 10/30 | 12:20 | HH | 5 |   |   | 80 |   | 15 |   | LS, lt gry, f-med xln, foss; CHT, wh-lt gry, trnsl | NFSOC |   |
| 23 | 480 | 490 | 10/30 | 12:36 | HH | 10 |   |   | 75 |   | 15 |   | LS, crm-lt gry, foss, crin, tt; CHT, wh-lt gry, trnsl; SH, gry, sft, slty | NFSOC |   |
| 24 | 490 | 500 | 10/30 | 12:51 | HH | 10 |   |   | 75 |   | 15 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh-lt gry, trnsl; SH, gry, mica, sft | NFSOC |   |
| 25 | 500 | 510 | 10/30 | 13:15 | HH |   |   |   | 80 |   | 20 |   | LS, lt gry, f-med xln, foss; CHT, wh-lt gry, trnsl | NFSOC |   |
| 26 | 510 | 520 | 10/30 | 13:32 | HH | 5 |   |   | 80 |   | 15 |   | LS, lt gry, f-med xln, foss; CHT, wh, opq | NFSOC |   |
| 27 | 520 | 530 | 10/30 | 13:47 | HH | 5 |   |   | 70 |   | 25 |   | LS, crm-lt gry, foss, crin, tt; CHT, wh, trip | NFSOC |   |
| 28 | 530 | 540 | 10/30 | 14:10 | HH | 5 |   |   | 70 |   | 25 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh, opq | NFSOC |   |
| 29 | 540 | 550 | 10/30 | 14:26 | HH |   |   |   | 75 |   | 25 |   | LS, lt gry, f-med xln, foss; CHT, wh, opq | NFSOC |   |
| 30 | 550 | 560 | 10/30 | 14:43 | HH | 10 |   |   | 70 |   | 20 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh-lt gry, trnsl; SH, med-dk gry, sl carb | NFSOC |   |
| 31 | 560 | 570 | 10/30 | 15:05 | HH | 10 |   |   | 70 |   | 20 |   | LS, lt gry, f-med xln, foss; CHT, wh-lt gry, trnsl; SH, gry, mica, sft | NFSOC |   |
| 32 | 570 | 580 | 10/30 | 15:23 | HH | 5 |   |   | 70 |   | 25 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh, opq | NFSOC |   |
| 33 | 580 | 590 | 10/30 | 15:38 | HH | 5 |   |   | 70 |   | 25 |   | LS, wh-bf, crin, crs, sl chalky; CHT, wh-lt gry, trnsl | NFSOC |   |
| 34 | 590 | 600 | 10/30 | 15:58 | HH | 5 |   |   | 70 |   | 25 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh, trip | NFSOC |   |
| 35 | 600 | 610 | 10/30 | 16:16 | HH | 10 |   |   | 70 |   | 20 |   | LS, lt gry-bf, crin, med xln, tt; CHT, wh, opq; SH, med-dk gry, sl carb | NFSOC |   |
| 36 | 610 | 620 | 10/30 | 16:28 | HH | 70 | 10 |   | 15 |   | 5 |   | SH, lt gry-grn, sft, blky; LS, lt gry-bf, crin, med xln, tt; SLTST, gry, mica | NFSOC |   |
| 37 | 620 | 630 | 10/30 | 16:41 | HH | 85 | 15 |   |   |   |   |   | SH, lt gry-grn, sft, blky; SLTST, gry, arg | NFSOC |   |
| 38 | 630 | 640 | 10/30 | 16:52 | HH | 85 | 15 |   |   |   |   |   | SH, gry-grn, slty i/p, sft; SLTST, gry, mica | NFSOC |   |
| 39 | 640 | 650 | 10/30 | 17:01 | HH | 85 | 15 |   |   |   |   |   | SH, lt gry-grn, sft, blky; SLTST, gry, mica | NFSOC |   |
| 40 | 650 | 660 | 10/30 | 17:16 | HH | 85 | 15 |   |   |   |   |   | SH, grn-gry, sft, sl slty; SLTST, gry, mica | NFSOC |   |
| 41 | 660 | 670 | 10/30 | 17:27 | HH | 85 | 15 |   |   |   |   |   | SH, grn-gry, sft, sl slty; SLTST, gry, arg | NFSOC |   |
| 42 | 670 | 680 | 10/30 | 17:37 | HH | 85 | 15 |   |   |   |   |   | SH, grn-gry, sft, sl slty; SLTST, gry, mica | NFSOC |   |
| 43 | 680 | 690 | 10/30 | 17:51 | HH | 90 | 10 |   |   |   |   |   | SH, gry-grn, slty i/p, sft; SLTST, gry, arg | NFSOC |   |
| 44 | 690 | 700 | 10/30 | 18:01 | HH | 100 |   |   |   |   |   |   | SH, blk-dk brn, carb, v fis, pyr strks | NFSOC |   |
| 45 | 710 | 720 | 10/30 | 18:09 | RP | 100 |   |   |   |   |   |   | SH, blk-dk brn, carb, v fis, pyr strks | NFSOC | prev 10 ft missed at relief |
| 46 | 720 | 730 | 10/30 | 18:23 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, hd, plty, petrolif odor when broken | NFSOC |   |
| 47 | 730 | 740 | 10/30 | 18:31 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, carb, fis, pyr, tr Tasmanites | NFSOC |   |
| 48 | 740 | 750 | 10/30 | 18:39 | RP | 100 |   |   |   |   |   |   | SH, blk-dk brn, carb, v fis, pyr strks | NFSOC |   |
| 49 | 750 | 760 | 10/30 | 18:54 | RP | 100 |   |   |   |   |   |   | SH, blk-dk brn, carb, v fis, pyr strks | NFSOC |   |
| 50 | 760 | 770 | 10/30 | 19:01 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, hd, plty, petrolif odor when broken | NFSOC |   |
| 51 | 770 | 780 | 10/30 | 19:09 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, hd, plty, petrolif odor when broken | NFSOC |   |
| 52 | 780 | 790 | 10/30 | 19:17 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, hd, plty, petrolif odor when broken | NFSOC |   |
| 53 | 750 | 760 | 10/30 | 19:23 | RP | 100 |   |   |   |   |   |   | SH, dk brn, sl carb, fis, tr pyr | NFSOC | EDR backed up at conn, started over on 10s |
| 54 | 760 | 770 | 10/30 | 19:31 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, carb, fis, pyr, tr Tasmanites | NFSOC |   |
| 55 | 770 | 780 | 10/30 | 19:39 | RP | 100 |   |   |   |   |   |   | SH, brn-blk, hd, plty, petrolif odor when broken | NFSOC |   |
| 56 | 780 | 790 | 10/30 | 19:53 | RP | 100 |   |   |   |   |   |   | SH, dk brn, sl carb, fis, tr pyr | NFSOC |   |

… (92 more rows in the original file)

## Unit2\_Logbook\_Voelker2OB.docx

[Open the file](inputs/Unit2_Logbook_Voelker2OB.docx) · Word document, 38 KB

#### Illinois Valley Wellsite Services, Inc.

LOGGING UNIT 2 LOGBOOK (typed up from the book, 11/03/2026, M. Woods)

| Well             | Voelker Trust No. 2-OB, API 12-143-26418-00                                                                 |
|------------------|-------------------------------------------------------------------------------------------------------------|
| Operator / field | Copperas Creek Gas Storage Company / Copperas Creek Storage                                                 |
| Location         | SE NW NE Sec. 14, T7N, R6E, 4th PM, Peoria County, Illinois                                                 |
| Elevations       | GL 612.4, KB 623.4                                                                                          |
| Surface casing   | 8-5/8 in. at 258 KB, logging from 262                                                                       |
| Crew             | Hassan Hughes 06:00-18:00, Ryan Pruitt 18:00-06:00                                                          |
| Gas system       | Agitator trap in possum belly. FID total gas, 3-min GC. 1 unit = 100 ppm. 1% methane = 100 units.           |
| Sample line      | 5/16 poly, trap to unit. Lighter gas at trap to kick on recorder 1 min 40 s (10/29). Same on recheck 10/31. |
| Job dates        | Rigged up 10/29/2026, released 11/01/2026                                                                   |

Times are doghouse time. Depths are off the rig recorder unless noted.

| **Date** | **Time** | **Entry**                                                                                                                             | **By** |
|----------|----------|---------------------------------------------------------------------------------------------------------------------------------------|--------|
| 10/29    | 14:30    | On location. Spot unit, run line, set trap. Microscope and oven up.                                                                   | HH     |
| 10/29    | 16:50    | Recorder clock set to doghouse. Time service off, no signal out here.                                                                 | HH     |
| 10/30    | 07:18    | Cal gas 1%: 100 u, GC 10,000. Good.                                                                                                   | HH     |
| 10/30    | 08:10    | Out from under shoe. Catching on lag.                                                                                                 | HH     |
| 10/30    | 08:36    | Coal, about 3 ft, good kick.                                                                                                          | HH     |
| 10/30    | 12:58    | Carbide \#1 in pipe at connection, 506 ft. Stroke counter zeroed at pump on. Peak 100 u on recorder at 496 stk.                       | HH     |
| 10/30    | 16:25    | In shale. Background coming up slowly.                                                                                                | HH     |
| 10/30    | 17:56    | Black shale, 70 to 80 u. Handed over to Ryan.                                                                                         | HH     |
| 10/30    | 18:04    | On. Bagging on the even tens as she drills them.                                                                                      | RP     |
| 10/30    | 18:28    | Trap agitator found stopped, GFCI tripped. Reset, gas back. Did not see it go down.                                                   | RP     |
| 10/30    | 19:24    | Driller set recorder back at connection. Redid bags from 760.                                                                         | RP     |
| 10/30    | 20:33    | Carbide \#2 in pipe at connection, 821 ft. Stroke counter zeroed at pump on. Peak 111 u on recorder at 853 stk.                       | RP     |
| 10/30    | 22:04    | Dolomite.                                                                                                                             | RP     |
| 10/30    | 22:42    | Big gas. Rig losing some returns.                                                                                                     | RP     |
| 10/30    | 23:03    | Carbide \#3 in pipe at connection, 915 ft. Stroke counter zeroed at pump on. Peak 149 u on recorder at 1296 stk. Flow line still low. | RP     |
| 10/30    | 23:45    | LCM going down. Fiber in samples.                                                                                                     | RP     |
| 10/31    | 00:30    | Flow line back to normal. Gas kick after each connection since the porous zone.                                                       | RP     |
| 10/31    | 02:55    | POOH for bit. On tape with Dennis.                                                                                                    | RP     |
| 10/31    | 07:40    | Cal gas 1%: 100 u. Line and trap checked, 1:40. Cleaned trap.                                                                         | HH     |
| 10/31    | 11:43    | Bottoms up from trip, 880 u. Highest of the well.                                                                                     | HH     |
| 10/31    | 12:00    | Drilling new hole.                                                                                                                    | HH     |
| 10/31    | 14:10    | Connection gas smaller with the heavier mud.                                                                                          | HH     |
| 10/31    | 17:56    | Carbide \#4 in pipe at connection, 1262 ft. Stroke counter zeroed at pump on. Peak 135 u on recorder at 1455 stk.                     | HH     |
| 10/31    | 18:15    | On. Quiet shale.                                                                                                                      | RP     |
| 10/31    | 21:15    | Out of shale, brown dolomite.                                                                                                         | RP     |
| 11/01    | 01:56    | Slight stain and cut in the dolomite. Gas up some. Second 1 o'clock hour.                                                             | RP     |
| 11/01    | 03:39    | Carbide \#5 in pipe at connection, 1606 ft. Stroke counter zeroed at pump on. Peak 98 u on recorder at 1843 stk.                      | RP     |
| 11/01    | 05:20    | Cal gas 1% during short trip: 100 u.                                                                                                  | RP     |
| 11/01    | 06:44    | Short trip gas 228 u.                                                                                                                 | HH     |
| 11/01    | 10:12    | White sand.                                                                                                                           | HH     |
| 11/01    | 10:46    | TD sample. Circulating for logs.                                                                                                      | HH     |
| 11/01    | 12:30    | Copied recorder files. Rigging down.                                                                                                  | HH     |

## Voelker2OB\_TriCounty\_GR-CAL.las

[Open the file](inputs/Voelker2OB_TriCounty_GR-CAL.las) · LAS file, 92 KB

```
~VERSION INFORMATION
 VERS.                 2.0 : CWLS LOG ASCII STANDARD - VERSION 2.0
 WRAP.                  NO : ONE LINE PER DEPTH STEP
~WELL INFORMATION
 STRT.FT            250.0000 : START DEPTH
 STOP.FT           1745.0000 : STOP DEPTH
 STEP.FT              0.5000 : STEP
 NULL.             -999.2500 : NULL VALUE
 COMP.  COPPERAS CREEK GAS STORAGE COMPANY : COMPANY
 WELL.  VOELKER TRUST NO. 2-OB : WELL
 FLD .  COPPERAS CREEK STORAGE : FIELD
 LOC .  SEC 14-T7N-R6E, 4TH PM : LOCATION
 CNTY.  PEORIA : COUNTY
 STAT.  ILLINOIS : STATE
 SRVC.  TRI-COUNTY WIRELINE, INC. : SERVICE COMPANY
 DATE.  11/01/2026 : LOG DATE
 API .  12-143-26418-00 : API NUMBER
~PARAMETER INFORMATION
 EKB .FT   623.40 : KELLY BUSHING ELEVATION
 EGL .FT   612.40 : GROUND LEVEL ELEVATION
 TDL .FT  1744.50 : TD LOGGER
 CSGL.FT   258.50 : CASING SHOE LOGGER
 BS  .IN    7.875 : BIT SIZE
 ENGR.    M. NOVAK : LOGGING ENGINEER
~CURVE INFORMATION
 DEPT.FT   : DEPTH, WIRELINE, KB
 GR  .GAPI : GAMMA RAY
 CALI.IN   : CALIPER, 3-ARM
~A  DEPT        GR      CALI
  250.0000    56.105     8.100
  250.5000    57.123     8.100
  251.0000    57.627     8.100
  251.5000    57.457     8.100
  252.0000    53.376     8.100
  252.5000    55.454     8.100
  253.0000    56.637     8.100
  253.5000    58.646     8.100
  254.0000    57.231     8.100
  254.5000    55.841     8.100
  255.0000    57.732     8.100
  255.5000    57.269     8.100
  256.0000    55.610     8.100
  256.5000    54.613     8.100
  257.0000    49.577     8.100
  257.5000    53.801     8.100
  258.0000    56.916     8.100
  258.5000    60.632     8.857
  259.0000    92.608     8.876
  259.5000    87.596     8.811
  260.0000    86.302     8.763
  260.5000    91.713     8.594
  261.0000    89.392     8.599
  261.5000    94.436     8.396
  262.0000    87.712     8.504
  262.5000    87.972     8.710
  263.0000    83.813     8.826
  263.5000    87.562     9.029
  264.0000    87.410     9.133
  264.5000    83.928     9.310
  265.0000    82.861     9.213
  265.5000    90.880     9.266
  266.0000    97.609     9.030
  266.5000   106.535     9.056
  267.0000   101.501     8.974
  267.5000    98.053     9.396
  268.0000    90.221     9.439
  268.5000    92.875     9.163
  269.0000    94.490     8.758
  269.5000    94.622     8.780
  270.0000    91.219     8.963
  270.5000    84.842     8.871
  271.0000    86.252     8.803
  271.5000    79.518     8.847
  272.0000    81.446     9.045
  272.5000    77.914     9.069
  273.0000    80.875     9.075
  273.5000    83.085     9.089
  274.0000    90.946     9.227
  274.5000    94.061     9.135
  275.0000    90.975     8.939
  275.5000    84.686     8.759
  276.0000    84.512     8.862
  276.5000    89.998     9.058
  277.0000    88.882     9.061
  277.5000    89.727     9.048
  278.0000    87.299     9.011
  278.5000    95.286     8.997
  279.0000    92.228     8.681
  279.5000    92.933     8.734
  280.0000    88.527     8.771
  280.5000    91.243     9.022
  281.0000    90.807     9.241
  281.5000    81.574     9.046
  282.0000    85.399     8.894
  282.5000    88.473     8.771
  283.0000    99.896     8.766
  283.5000    79.750     8.766
  284.0000    64.669     8.642
  284.5000    51.592     8.731
  285.0000    48.259     8.792
  285.5000    42.095     8.826
  286.0000    40.036     8.981
  286.5000    42.076     9.003
  287.0000    54.775     8.904
  287.5000    69.028     8.990
  288.0000    77.279     9.094
  288.5000    84.705     9.072
  289.0000    98.050     8.951
  289.5000    98.644     9.134
  290.0000   100.869     9.201
  290.5000   100.366     9.155
  291.0000    97.451     8.841
  291.5000    94.441     8.731
  292.0000    90.223     8.879
  292.5000    95.082     9.021
  293.0000    98.788     9.073
  293.5000    99.473     8.966
  294.0000    97.018     8.930
  294.5000    98.685     9.001
  295.0000    99.967     8.887
  295.5000   100.466     9.079
  296.0000   100.498     9.144
  296.5000   101.881     9.116
  297.0000   107.436     8.904
  297.5000   100.938     8.668
  298.0000   100.202     8.928
  298.5000    89.811     8.793
  299.0000    93.311     8.728
  299.5000    85.998     8.733
  300.0000    90.712     8.825
  300.5000    90.996     8.821
  301.0000    97.404     8.857
  301.5000   101.424     8.954
  302.0000    98.235     9.069
  302.5000    99.572     8.958
  303.0000   100.827     8.920
  303.5000   106.701     9.132
  304.0000   107.899     8.992
  304.5000   103.980     8.963
  305.0000    95.537     8.898
  305.5000   101.462     8.992
  306.0000    99.995     8.909
  306.5000   106.079     8.868
  307.0000    98.812     8.847
  307.5000   100.839     8.994
  308.0000   102.736     8.712
  308.5000   101.850     8.565
  309.0000   104.849     8.435
  309.5000    99.230     8.709
  310.0000    97.141     8.766
  310.5000    89.981     8.821
  311.0000    93.115     8.728
  311.5000    94.469     8.741
  312.0000    99.187     8.852
  312.5000    98.354     9.040
  313.0000    95.551     9.199
  313.5000    94.366     9.006
  314.0000    91.347     8.813
  314.5000    98.917     8.887
  315.0000   101.210     8.997
  315.5000   102.324     9.142
  316.0000    99.992     9.038
  316.5000    98.916     9.008
  317.0000    97.762     8.956
  317.5000    96.458     8.773
  318.0000    94.056     8.900
  318.5000    94.218     8.845
  319.0000    94.172     9.184
  319.5000    91.590     9.220
  320.0000    98.868     9.382
  320.5000   100.093     9.045
  321.0000   103.322     8.850
  321.5000    99.223     8.516
  322.0000    95.080     8.674
  322.5000    92.150     8.705
  323.0000    92.048     9.038
  323.5000    92.525     8.987
  324.0000   100.927     9.022
  324.5000   100.880     9.001
  325.0000    99.587     8.852
  325.5000    95.949     8.853
  326.0000    99.402     8.784
  326.5000   104.270     9.011
  327.0000   101.298     9.182
  327.5000    96.558     9.131
  328.0000    88.949     9.174
  328.5000    87.313     8.929
  329.0000    86.191     8.763
  329.5000    77.701     8.539
  330.0000    76.245     8.541
  330.5000    70.729     8.865
  331.0000    68.716     9.025
  331.5000    57.070     9.280
  332.0000    55.159     9.253
  332.5000    49.692     9.224
  333.0000    48.916     8.980
  333.5000    47.673     8.974
  334.0000    54.674     8.930
  334.5000    59.988     9.032
  335.0000    68.595     8.800
  335.5000    68.298     8.787
  336.0000    69.776     8.804
  336.5000    66.025     8.918
  337.0000    62.605     8.959
  337.5000    53.531     8.791
  338.0000    54.451     8.785
  338.5000    62.375     8.850
  339.0000    63.197     9.037
  339.5000    54.288     9.187
  340.0000    46.636     9.080
  340.5000    47.373     8.913
  341.0000    53.817     8.895
  341.5000    56.872     8.943
  342.0000    55.093     9.127
  342.5000    52.744     9.051
  343.0000    52.167     9.078
  343.5000    55.647     8.815
  344.0000    57.859     8.754
  344.5000    61.560     8.373
  345.0000    60.514     8.543
  345.5000    59.986     8.683
  346.0000    59.969     9.043
  346.5000    58.753     9.002
  347.0000    57.231     9.235
  347.5000    49.286     9.228
  348.0000    45.461     9.213
  348.5000    48.260     8.893
  349.0000    52.046     9.021
  349.5000    51.272     9.119
  350.0000    50.587     9.367
  350.5000    53.682     9.057
  351.0000    59.398     8.738
  351.5000    66.825     8.495
  352.0000    74.717     8.698
  352.5000    80.912     8.939
  353.0000    87.697     8.874
  353.5000    91.890     8.721
  354.0000    95.506     8.692
  354.5000    98.472     8.729
  355.0000   102.974     8.815
  355.5000   102.672     8.930
  356.0000    99.022     8.917
  356.5000    94.470     8.998
  357.0000    88.926     8.873
  357.5000    92.425     8.768
  358.0000   101.665     8.613
  358.5000   105.682     8.754
  359.0000    99.225     8.970
  359.5000    84.399     8.948
  360.0000    80.149     8.880
  360.5000    90.501     8.762
  361.0000    97.974     8.843
  361.5000   105.142     8.709
  362.0000    98.978     8.686
  362.5000    95.316     8.842
  363.0000    93.959     9.066
  363.5000    95.823     8.925
  364.0000   105.036     8.549
  364.5000   103.446     8.660
  365.0000   107.085     8.800
  365.5000    96.402     9.060
  366.0000    93.892     8.802
  366.5000    89.048     9.030
  367.0000    87.145     8.800
  367.5000    89.106     8.841
  368.0000    85.938     8.539
  368.5000    88.645     8.608
  369.0000    88.004     8.764
  369.5000    89.522     8.682
  370.0000    97.995     8.780
  370.5000   102.275     8.483
  371.0000   108.032     8.532
  371.5000   100.956     8.452
  372.0000    98.179     8.557
  372.5000    93.352     8.660
  373.0000    88.468     8.914
  373.5000    90.250     9.054
  374.0000    91.112     9.214
  374.5000   102.693     9.197
  375.0000   104.478     9.302
  375.5000   111.877     8.993
  376.0000   110.706     9.099
  376.5000   107.710     8.920
  377.0000   100.855     9.110
  377.5000   100.701     8.915
  378.0000   101.662     8.771
  378.5000   102.729     8.707
  379.0000    93.184     8.783
  379.5000    89.606     8.929
  380.0000    86.244     9.011
  380.5000    95.858     9.000
  381.0000   104.439     9.018
  381.5000   101.719     9.094
  382.0000   103.583     9.059
  382.5000    97.952     9.158
  383.0000    97.182     9.118
  383.5000    87.839     9.128
  384.0000    82.224     8.907
  384.5000    88.366     8.778
  385.0000    93.593     8.724
  385.5000    95.697     8.711
  386.0000    98.134     8.976
  386.5000   101.490     9.102
  387.0000   105.537     9.100
  387.5000   100.824     9.002
  388.0000    90.586     8.909
  388.5000    89.567     9.097
  389.0000    89.347     8.881
  389.5000    91.529     8.900
  390.0000    94.287     8.797
  390.5000    96.388     8.922
  391.0000   100.558     8.990
  391.5000    97.073     8.860
  392.0000    97.575     8.862
  392.5000   100.906     8.746
  393.0000    96.088     8.812
  393.5000    97.222     8.803
  394.0000    96.792     8.779
  394.5000    99.918     8.742
  395.0000    95.404     8.992
  395.5000    94.584     9.002
  396.0000    97.157     9.086
  396.5000    97.871     8.972
  397.0000    92.344     9.184
  397.5000    93.451     9.162
  398.0000    95.241     9.279
  398.5000   100.013     9.091
  399.0000    98.872     9.081
  399.5000    97.781     8.802
  400.0000    90.479     8.816
  400.5000    88.035     8.859
  401.0000    80.581     8.950
  401.5000    78.868     9.058
  402.0000    82.006     9.005
  402.5000    81.105     9.032
  403.0000    85.466     8.964
  403.5000    83.697     9.084
  404.0000    88.991     9.154
  404.5000    82.805     9.231
  405.0000    80.537     9.386
  405.5000    77.507     9.431
  406.0000    84.454     9.448
  406.5000    86.936     9.141
  407.0000    89.217     8.964
  407.5000    86.103     8.782
  408.0000    84.951     8.873
  408.5000    81.655     8.845
  409.0000    81.018     8.955
  409.5000    79.432     8.698
  410.0000    81.092     8.875
  410.5000    76.319     8.788
  411.0000    78.002     8.972
  411.5000    77.043     8.693
  412.0000    77.974     8.596
  412.5000    76.252     8.746
  413.0000    78.843     8.867
  413.5000    80.406     9.089
  414.0000    86.474     8.877
  414.5000    81.775     8.868
  415.0000    81.658     8.945
  415.5000    79.240     9.003
  416.0000    83.716     8.937
  416.5000    85.707     8.761
  417.0000    84.204     8.701
  417.5000    80.684     8.818
  418.0000    81.073     8.840
  418.5000    82.305     8.761
  419.0000    82.437     8.860
  419.5000    77.700     8.722
  420.0000    72.459     8.882
  420.5000    79.003     8.757
  421.0000    86.460     8.651
  421.5000    87.534     8.730
  422.0000    81.418     8.636
  422.5000    74.217     8.968
  423.0000    80.229     9.164
  423.5000    79.981     9.216
  424.0000    84.493     8.998
  424.5000    74.066     8.814
  425.0000    74.209     8.885
  425.5000    74.914     8.850
  426.0000    81.012     8.776
  426.5000    87.595     8.971
  427.0000    87.107     9.160
  427.5000    85.699     9.345
  428.0000    82.347     8.981
  428.5000    79.375     8.646
  429.0000    77.691     8.581
  429.5000    77.510     8.567
  430.0000    79.033     8.975
  430.5000    82.730     8.973
  431.0000    77.175     9.059
  431.5000    78.592     8.897
  432.0000    64.121     8.828
  432.5000    55.399     8.939
  433.0000    36.199     8.023
  433.5000    21.949     8.079
  434.0000    10.529     8.030
  434.5000    15.798     8.036
  435.0000    21.371     7.994
  435.5000    15.182     8.099
  436.0000    15.111     8.085
  436.5000    10.407     8.057
  437.0000    17.872     7.976
  437.5000    20.394     7.939
  438.0000    22.847     7.902
  438.5000    21.891     7.901
  439.0000    23.802     7.892
  439.5000    22.228     7.923
  440.0000    23.741     7.951
  440.5000    20.004     8.022
  441.0000    18.653     8.092
  441.5000    12.667     8.083
  442.0000    12.057     8.083
  442.5000    13.128     8.025
  443.0000    17.565     7.974
  443.5000    14.969     7.940
  444.0000    11.879     7.959
  444.5000     8.074     7.992
  445.0000     4.000     7.997
  445.5000     4.000     7.979
  446.0000     5.696     8.024
  446.5000    12.433     8.022
  447.0000    14.713     8.039
  447.5000    14.415     8.006
  448.0000     9.898     8.039
  448.5000    11.538     7.990
  449.0000    10.828     8.014
  449.5000    18.013     8.024
  450.0000    19.747     8.085
  450.5000    18.670     8.070
  451.0000    16.493     8.041
  451.5000    15.232     8.063
  452.0000    13.575     8.076
  452.5000    11.002     8.064
  453.0000    17.827     8.059
  453.5000    22.207     8.029
  454.0000    26.755     8.061
  454.5000    18.800     8.000
  455.0000    14.718     8.069
  455.5000    15.851     8.060
  456.0000    13.559     8.081
  456.5000    14.711     7.989
  457.0000    12.235     7.996
  457.5000    15.299     7.970
  458.0000    18.289     7.963
  458.5000    16.500     7.920
  459.0000    14.328     7.945
  459.5000    16.826     7.990
  460.0000    14.065     7.955
  460.5000    13.252     8.011
  461.0000     6.390     7.986
  461.5000    12.798     8.072
  462.0000    11.837     8.048
  462.5000    12.336     8.089
  463.0000    12.227     8.036
  463.5000    14.234     8.071
  464.0000    21.003     8.025
  464.5000    27.354     8.063
  465.0000    28.282     7.957
  465.5000    24.559     8.034
  466.0000    22.375     7.998
  466.5000    23.147     8.064
  467.0000    24.920     7.986
  467.5000    17.660     7.986
  468.0000    16.360     7.931
  468.5000    15.919     7.988
  469.0000    16.924     8.035
  469.5000    14.982     8.022
  470.0000    17.343     7.996
  470.5000    15.550     7.986
  471.0000    14.250     8.106
  471.5000    12.993     8.110
  472.0000    17.212     8.101
  472.5000    19.854     8.028
  473.0000    16.125     7.986
  473.5000    20.289     8.025
  474.0000    21.417     8.067
  474.5000    21.715     8.112
  475.0000    19.115     8.076
  475.5000    19.981     8.080
  476.0000    19.220     8.050
  476.5000    16.055     8.031
  477.0000    11.693     8.018
  477.5000     9.405     8.044
  478.0000    15.608     8.035
  478.5000    23.102     8.025
  479.0000    28.947     8.051
  479.5000    19.450     8.000
  480.0000    16.582     7.991
  480.5000    15.896     7.995
  481.0000    14.275     8.086
  481.5000    11.695     8.057
  482.0000     7.177     7.975
  482.5000    10.584     7.960
  483.0000    11.263     7.954
  483.5000    18.725     7.981
  484.0000    17.716     7.957
  484.5000    19.169     8.005
  485.0000     7.677     8.024
  485.5000    10.588     8.067
  486.0000     6.861     8.047
  486.5000    13.657     8.049
  487.0000    16.943     7.989
  487.5000    21.376     7.904
  488.0000    23.310     7.896
  488.5000    12.158     7.974
  489.0000    10.681     8.088
  489.5000    11.545     8.077
  490.0000    21.161     8.067
  490.5000    21.869     7.978
  491.0000    22.186     7.996
  491.5000    23.577     7.946
  492.0000    20.860     7.984
  492.5000    19.009     8.093
  493.0000    15.122     8.106
  493.5000    17.242     8.100
  494.0000    15.918     7.985
  494.5000    15.048     8.044
  495.0000    16.402     8.071
  495.5000    14.966     8.179
  496.0000    17.072     8.154
  496.5000    16.375     8.141
  497.0000    15.633     8.068
  497.5000    11.747     8.035
  498.0000    13.208     8.007
  498.5000    18.062     8.010
  499.0000    19.499     8.034
  499.5000    13.447     7.997
  500.0000    15.885     7.946
  500.5000    16.089     7.893
  501.0000    20.120     7.871
  501.5000    13.923     7.919
  502.0000    13.536     7.925
  502.5000    18.982     7.995
  503.0000    17.650     8.002
  503.5000    20.971     8.051
  504.0000    12.300     8.090
  504.5000    14.494     8.065
  505.0000     6.622     8.036
  505.5000    11.686     8.029
  506.0000    10.091     8.014
  506.5000    12.317     8.026
  507.0000     9.094     8.020
  507.5000    10.117     8.084
  508.0000    14.797     8.080
  508.5000     9.104     8.039
  509.0000     5.558     7.969
  509.5000     5.071     8.000
  510.0000    14.913     8.071
  510.5000    14.549     8.089
  511.0000    15.796     8.069
  511.5000    14.470     8.042
  512.0000    24.684     8.038
  512.5000    22.785     8.000
  513.0000    22.241     8.036
  513.5000    16.751     7.960
  514.0000    19.376     7.980
  514.5000    20.744     7.935
  515.0000    19.451     8.007
  515.5000    15.825     8.002
  516.0000    14.015     7.957
  516.5000    12.879     7.963
  517.0000    15.748     7.975
  517.5000    10.454     8.027
  518.0000     9.515     8.041
  518.5000     7.999     8.079
  519.0000    14.601     8.043
  519.5000    16.166     8.020
  520.0000    12.214     7.995
  520.5000    12.730     8.015
  521.0000    13.490     7.971
  521.5000    13.053     8.021
  522.0000     8.017     8.044
  522.5000    12.313     8.055
  523.0000    20.440     7.956
  523.5000    22.935     7.976
  524.0000    14.536     7.996
  524.5000    14.437     8.025
  525.0000    16.806     7.987
  525.5000    20.764     7.963
  526.0000    15.027     7.891
  526.5000    10.561     7.889
  527.0000    10.138     7.952
  527.5000    12.684     8.015
  528.0000    16.148     8.023
  528.5000    11.431     7.983
  529.0000     9.673     8.036
  529.5000     6.653     8.059
  530.0000    18.677     8.087
  530.5000    15.524     8.072
  531.0000    18.039     8.033
  531.5000    12.615     8.012
  532.0000    15.760     7.959
  532.5000    13.986     7.971
  533.0000    14.332     8.037
  533.5000    16.714     8.083
  534.0000    20.326     8.052
  534.5000    23.787     8.006
  535.0000    21.104     8.010
  535.5000    16.916     8.036
  536.0000    15.507     8.021
  536.5000    19.384     7.965
  537.0000    22.962     7.940
  537.5000    18.459     7.899
  538.0000    14.592     7.898
  538.5000    15.030     7.932
  539.0000    13.387     7.950
  539.5000    19.034     7.982
  540.0000    16.294     7.961
  540.5000    22.090     7.901
  541.0000    24.249     7.867
  541.5000    23.211     7.890
  542.0000    21.833     7.972
  542.5000    16.615     8.004
  543.0000    13.396     7.978
  543.5000    20.037     7.944
  544.0000    20.865     7.956
  544.5000    27.208     7.984
  545.0000    14.016     7.987
  545.5000     8.003     7.955
  546.0000     7.989     7.969
  546.5000     9.935     7.987
  547.0000    15.385     7.998
  547.5000    10.557     7.995
  548.0000    14.192     7.975
  548.5000    13.243     8.031
  549.0000    14.239     8.053
  549.5000    12.444     8.093
  550.0000    11.687     8.058
  550.5000    12.326     8.035
  551.0000    13.130     8.034
  551.5000    13.099     8.006
  552.0000    14.681     7.952
  552.5000    12.892     7.946
  553.0000    18.054     7.949
  553.5000    17.284     7.991
  554.0000    16.886     8.020
  554.5000    10.710     8.055
  555.0000    13.504     8.027

… (the rest is in the original file)
```
