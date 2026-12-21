# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## N917WA\_Data\_Reduction.xlsx

[Open the file](output/N917WA_Data_Reduction.xlsx) · Excel workbook, 841 KB

**Sheet: README**

| N917WA sensor pod: data reduction for flights FE-1 to FE-4 |   |
|---|---|
| Test plan TP-26-07 Rev B. Supports the flight evaluation report of December 2026. |   |
| Sheet | What it does |
| Results | The main numbers in the report, linked to the cells that calculate them, and the cross-checks. |
| Inputs | Calibration tables, aircraft data, constants and the assumptions (yellow). Change an input and the whole workbook follows. |
| Points | All 120 points from the as-flown cards: times, whether used, and why not if excluded. |
| 1\_Airspeed | Objective 1. Leg averages, wind-triangle solution, position error (airspeed), static error (altitude), limits, GNSS height cross-check. |
| 2\_Stalls | Objective 2. Break and horn speeds in CAS, weight correction to 8,750 lb, entry rate, roll. |
| 3\_Climb | Objective 3. Rate of climb corrected to 8,750 lb, 5,000 ft, standard day. Sensitivity to the two assumed values. |
| 4\_Lines | Objective 4. Percent of each survey line within 6 m and 12 m, beside the ratings as given. |
| 5\_Raps | Objective 5. Damping and frequency for each rap, trend and extrapolation. |
| Rap\_windows | Working for 5\_Raps: amplitude of the 8 Hz motion in successive 0.25 s windows. |
| WB | Weight and CG of each test flight, the production survey sortie, and planned loadings for FE-6 and FE-7. |
| Raw\_FE1 ... Raw\_Raps | Recorded data, unaltered, for the card windows only. Column B gives the line number in the CSV file. No other recorded data are used. |
| How to check it | 1. Compare Points with the cards.  2. Spot-check raw rows against the CSV line number.  3. Follow one speed through 1\_Airspeed.  4. The Cross-checks block on Results must read OK. |
| Method, airspeed | Pilots held heading, not track, so averaging the four ground speeds is wrong in wind (it gives 1 to 3 kt too much on FE-2). TAS and wind are solved from the four ground-speed vectors by least squares. Each leg is first adjusted for its small difference from the mean IAS. |
| Method, static error | The pilot’s static source error is taken as the whole of the airspeed error. The GNSS height cross-check on 1\_Airspeed supports this: the change of (pressure altitude minus GNSS height) with speed agrees with it within 1.5 ft. |
| Method, stalls | Position error is extrapolated below the lowest calibrated speed (7 kt for flaps 30, 12 kt for flaps UP). Baseline: straight line in ln(error). Pod: baseline plus a straight-line increment. The report gives stall speeds to about 1 kt for this reason. FE-1 takeoff weight calculates as 8,758 lb, 8 lb … |
| Method, climb | Tapeline rate, then total drag from assumed propeller efficiency, then induced drag and TAS changed to 8,750 lb and standard day. Torque was on 1,865 ft-lb in both flights, so no power correction. |
| Method, damping | Demodulation at 8.3 Hz in 0.25 s windows; damping ratio = -(slope of ln amplitude) / (2 pi f). Structural damping g = 2 x damping ratio. |
| Colors | Yellow = input or assumption.  Blue = result used in the report.  Red = outside a limit. |
| Regulation limits | Limits from 14 CFR 23.1323(b), 23.1325(e), 23.49(c), 23.201(d), 23.207(c) at Amendment 23-62 are entered on Inputs. The regulation text was not in the package; C. Matthews to confirm the wording. |
| Prepared by / date |   |
| Checked by / date |   |

**Sheet: Results**

| Results used in the report |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Where / note |
| Objective 1. Airspeed and static error |   |   |   |
| Clean, flaps UP, 85 KIAS: airspeed error | 2.8497 | kt | CAS 88.5 kt; airspeed limit 5.0 kt; static error 22 ft, limit 30 ft |
| Clean, flaps UP, 100 KIAS: airspeed error | 1.9041 | kt | CAS 101.8 kt; airspeed limit 5.0 kt; static error 17 ft, limit 31 ft |
| Clean, flaps UP, 120 KIAS: airspeed error | 1.0768 | kt | CAS 121.5 kt; airspeed limit 5.0 kt; static error 12 ft, limit 36 ft |
| Clean, flaps UP, 140 KIAS: airspeed error | 0.5992 | kt | CAS 140.6 kt; airspeed limit 5.0 kt; static error 7 ft, limit 42 ft |
| Clean, flaps UP, 160 KIAS: airspeed error | 0.3647 | kt | CAS 159.7 kt; airspeed limit 5.0 kt; static error 5 ft, limit 48 ft |
| Pod, flaps UP, 85 KIAS: airspeed error | 5.0533 | kt | CAS 89.7 kt; airspeed limit 5.0 kt; static error 40 ft, limit 30 ft |
| Pod, flaps UP, 100 KIAS: airspeed error | 4.4656 | kt | CAS 103.3 kt; airspeed limit 5.0 kt; static error 41 ft, limit 31 ft |
| Pod, flaps UP, 120 KIAS: airspeed error | 4.153 | kt | CAS 122.4 kt; airspeed limit 5.0 kt; static error 45 ft, limit 37 ft |
| Pod, flaps UP, 140 KIAS: airspeed error | 4.1999 | kt | CAS 142.8 kt; airspeed limit 5.0 kt; static error 53 ft, limit 43 ft |
| Pod, flaps UP, 150 KIAS: airspeed error | 4.2744 | kt | CAS 152.7 kt; airspeed limit 5.0 kt; static error 58 ft, limit 46 ft |
| Clean, flaps 30, 60 KIAS: airspeed error | 4.0777 | kt | CAS 63.5 kt; airspeed limit 5.0 kt; static error 23 ft, limit 30 ft |
| Clean, flaps 30, 68 KIAS: airspeed error | 2.7401 | kt | CAS 70.6 kt; airspeed limit 5.0 kt; static error 17 ft, limit 30 ft |
| Clean, flaps 30, 78 KIAS: airspeed error | 1.7469 | kt | CAS 79.8 kt; airspeed limit 5.0 kt; static error 12 ft, limit 30 ft |
| Clean, flaps 30, 92 KIAS: airspeed error | 0.8994 | kt | CAS 94.0 kt; airspeed limit 5.0 kt; static error 7 ft, limit 30 ft |
| Clean, flaps 30, 110 KIAS: airspeed error | 0.4218 | kt | CAS 110.0 kt; airspeed limit 5.0 kt; static error 4 ft, limit 33 ft |
| Pod, flaps 30, 60 KIAS: airspeed error | 5.286 | kt | CAS 66.8 kt; airspeed limit 5.0 kt; static error 31 ft, limit 30 ft |
| Pod, flaps 30, 68 KIAS: airspeed error | 4.4058 | kt | CAS 73.2 kt; airspeed limit 5.0 kt; static error 29 ft, limit 30 ft |
| Pod, flaps 30, 78 KIAS: airspeed error | 3.7555 | kt | CAS 81.6 kt; airspeed limit 5.0 kt; static error 27 ft, limit 30 ft |
| Pod, flaps 30, 92 KIAS: airspeed error | 3.2467 | kt | CAS 93.9 kt; airspeed limit 5.0 kt; static error 27 ft, limit 30 ft |
| Pod, flaps 30, 110 KIAS: airspeed error | 3.1698 | kt | CAS 112.1 kt; airspeed limit 5.0 kt; static error 31 ft, limit 34 ft |
| Largest leg residual after the wind solution | 0.3197 | kt | Quality of the solution |
| GNSS height cross-check, rms | 0.6147 | ft |   |
| Objective 2. Stalls (averages of valid points) |   |   |   |
| Flaps UP: CAS at 8,750 lb, clean | 77.754 | kt |   |
| Flaps UP: CAS at 8,750 lb, pod | 80.038 | kt |   |
| Flaps UP: Increase with pod | 2.284 | kt |   |
| Flaps UP: Smallest warning margin, pod | 9.5734 | kt |   |
| Flaps UP: Largest roll, clean | 7.2 | deg |   |
| Flaps UP: Largest roll, pod (valid entries) | 11.9 | deg |   |
| Flaps UP: CAS at 8,750 lb, pod, other extrapolation | 79.6399 | kt | Straight line from two lowest speeds |
| Flaps 30: CAS at 8,750 lb, clean | 60.6039 | kt |   |
| Flaps 30: CAS at 8,750 lb, pod | 62.6212 | kt |   |
| Flaps 30: Increase with pod | 2.0173 | kt |   |
| Flaps 30: Smallest warning margin, pod | 8.2516 | kt |   |
| Flaps 30: Largest roll, clean | 9.7 | deg |   |
| Flaps 30: Largest roll, pod (valid entries) | 21.2 | deg |   |
| Flaps 30: CAS at 8,750 lb, pod, other extrapolation | 62.2768 | kt | Straight line from two lowest speeds |
| Flaps 30, S2.2 (3.2 kt/s entry): roll | 25.1 | deg | Excluded from the averages |
| Objective 3. Climb |   |   |   |
| Clean, altimeter rate, uncorrected | 921.116 | ft/min |   |
| Pod, altimeter rate, uncorrected | 983.091 | ft/min |   |
| Clean, true rate as flown | 953.859 | ft/min |   |
| Pod, true rate as flown | 946.735 | ft/min |   |
| Clean, standard conditions | 956.874 | ft/min |   |
| Pod, standard conditions | 821.097 | ft/min |   |
| LOSS WITH POD (limit 75) | 135.777 | ft/min |   |
| Loss, lowest sensitivity case | 124.136 | ft/min |   |
| Loss, highest sensitivity case | 145.955 | ft/min |   |
| Objective 4. Survey lines |   |   |   |
| Wells: within 6 m (desired 90) | 79.6296 | % |   |
| Wells: within 12 m (adequate 95) | 99.4444 | % |   |
| Murphy: within 6 m (desired 90) | 75.7407 | % |   |
| Murphy: within 12 m (adequate 95) | 100 | % |   |
| Objective 5. Damping |   |   |   |
| 120 KIAS: damping ratio, pylon | 0.0571 |   | freq 8.54 Hz; half amplitude in 0.23 s; vibration 0.025 g rms; tip ratio 0.056 |
| 130 KIAS: damping ratio, pylon | 0.056 |   | freq 8.49 Hz; half amplitude in 0.23 s; vibration 0.028 g rms; tip ratio 0.056 |
| 140 KIAS: damping ratio, pylon | 0.0516 |   | freq 8.42 Hz; half amplitude in 0.25 s; vibration 0.030 g rms; tip ratio 0.053 |

… (21 more rows in the original file)

**Sheet: Inputs**

| Inputs, calibration and assumptions |   |   |   |
|---|---|---|---|
| ASI reading, KIAS | S/N 30417-A (FE-1) | S/N 41882-C (FE-2 on) |   |
| 40 | 0 | 2 |   |
| 60 | 0 | 1 |   |
| 80 | 0.5 | 0 |   |
| 100 | 0.5 | -1 |   |
| 120 | 0 | -1.5 |   |
| 140 | 0 | -1.5 |   |
| 160 | -1 | -2 |   |
| 180 | -1 | -2 |   |
| Altimeter reading, ft | Correction, ft |   |   |
| 0 | 0 |   |   |
| 1000 | 0 |   |   |
| 2000 | 5 |   |   |
| 3000 | 5 |   |   |
| 4000 | 10 |   |   |
| 5000 | 10 |   |   |
| 6000 | 10 |   |   |
| 8000 | 15 |   |   |
| 10000 | 20 |   |   |
| Item | Value |   | Source |
| Probe correction, deg C | -0.5 |   | Calibration file |
| Recovery factor | 0.8 |   | Calibration file |
| Magnetic variation, deg west | 12.7 |   | DAS channel sheet |
| Wing area, sq ft | 279.4 |   | TP-26-07 |
| Wing span, ft | 52.1 |   | TP-26-07 |
| Standard weight, lb | 8750 |   | TP-26-07 |
| Stall speed flaps UP, AFM, KCAS | 78 |   | TP-26-07 (8,750 lb, most forward CG) |
| Stall speed flaps 30, AFM, KCAS | 61 |   | TP-26-07 (8,750 lb, most forward CG) |
| Stall speed limit VS0, KCAS | 61 |   | 23.49(c), single-engine, maximum weight |
| Roll limit at stall, deg | 15 |   | 23.201(d), normal use of controls |
| Stall warning margin, kt | 5 |   | 23.207(c) |
| Airspeed error limit, kt | 5 |   | 23.1323(b), or 3 percent of CAS if greater |
| Airspeed error limit, fraction of CAS | 0.03 |   | 23.1323(b) |
| Static error limit, ft per 100 kt | 30 |   | 23.1325(e), sea level; need not be less than 30 ft |
| CR-3 limit on loss of climb, ft/min | 75 |   | TP-26-07 |
| Shaft power at 1,865 ft-lb, 1,900 rpm, hp | 674.681 |   | 675 shp |
| ASSUMED propeller efficiency at 104 KIAS | 0.8 |   | Typical for this propeller speed and airspeed. Sensitivity on 3\_Climb |
| ASSUMED span efficiency factor e | 0.8 |   | Typical strut-braced wing. Sensitivity on 3\_Climb |
| g, ft/s2 | 32.174 |   |   |
| ft/s per knot | 1.6878 |   |   |
| Sea level speed of sound, kt | 661.48 |   |   |
| Standard temperature at 5,000 ft, K | 278.244 |   |   |
| Rap analysis center frequency, Hz | 8.3 |   | Close to all observed frequencies |
| Rap window, samples | 32 |   | 0.25 s at 128 samples/s |
| Smallest amplitude used, g | 0.02 |   | About 5 times the noise in a window |

**Sheet: Points**

| Points as flown, from the cards transcribed December 9, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Flight | Point | Start UTC | End UTC | Condition | Crew remark | Used | Reason if not used |
| FE-1 | C1.1 | 13:21:18 | 13:23:30 | 4000-6000 ft, 104 KIAS, hdg 150 | Steady, 1,865 ft-lb | Yes |   |
| FE-1 | C1.2 | 13:25:02 | 13:27:11 | 4000-6000 ft, 104 KIAS, hdg 330 |   | Yes |   |
| FE-1 | C1.3 | 13:28:42 | 13:30:53 | 4000-6000 ft, 104 KIAS, hdg 150 |   | Yes |   |
| FE-1 | C1.4 | 13:32:24 | 13:34:32 | 4000-6000 ft, 104 KIAS, hdg 330 |   | Yes |   |
| FE-1 | S1.1 | 13:39:17 | 13:39:57 | flaps UP, idle, wings level | Straight ahead, light buffet | Yes |   |
| FE-1 | S1.2 | 13:41:22 | 13:42:02 | flaps UP, idle, wings level |   | Yes |   |
| FE-1 | S1.3 | 13:43:27 | 13:44:07 | flaps UP, idle, wings level |   | Yes |   |
| FE-1 | S2.1 | 13:45:32 | 13:46:12 | flaps 30, idle, wings level | Slight left wing drop | Yes |   |
| FE-1 | S2.2 | 13:47:37 | 13:48:17 | flaps 30, idle, wings level |   | Yes |   |
| FE-1 | S2.3 | 13:49:42 | 13:50:22 | flaps 30, idle, wings level | Slight right wing drop | Yes |   |
| FE-1 | P1.1.1 | 13:55:16 | 13:55:56 | 85 KIAS flaps UP hdg 060 |   | Yes |   |
| FE-1 | P1.1.2 | 13:56:50 | 13:57:30 | 85 KIAS flaps UP hdg 150 |   | Yes |   |
| FE-1 | P1.1.3 | 13:58:24 | 13:59:04 | 85 KIAS flaps UP hdg 240 |   | Yes |   |
| FE-1 | P1.1.4 | 13:59:58 | 14:00:38 | 85 KIAS flaps UP hdg 330 |   | Yes |   |
| FE-1 | P1.2.1 | 14:01:32 | 14:02:12 | 100 KIAS flaps UP hdg 060 |   | Yes |   |
| FE-1 | P1.2.2 | 14:03:06 | 14:03:46 | 100 KIAS flaps UP hdg 150 |   | Yes |   |
| FE-1 | P1.2.3 | 14:04:40 | 14:05:20 | 100 KIAS flaps UP hdg 240 |   | Yes |   |
| FE-1 | P1.2.4 | 14:06:14 | 14:06:54 | 100 KIAS flaps UP hdg 330 |   | Yes |   |
| FE-1 | P1.3.1 | 14:07:48 | 14:08:28 | 120 KIAS flaps UP hdg 060 |   | Yes |   |
| FE-1 | P1.3.2 | 14:09:22 | 14:10:02 | 120 KIAS flaps UP hdg 150 |   | Yes |   |
| FE-1 | P1.3.3 | 14:10:56 | 14:11:36 | 120 KIAS flaps UP hdg 240 |   | Yes |   |
| FE-1 | P1.3.4 | 14:12:30 | 14:13:10 | 120 KIAS flaps UP hdg 330 |   | Yes |   |
| FE-1 | P1.4.1 | 14:14:04 | 14:14:44 | 140 KIAS flaps UP hdg 060 |   | Yes |   |
| FE-1 | P1.4.2 | 14:15:38 | 14:16:18 | 140 KIAS flaps UP hdg 150 |   | Yes |   |
| FE-1 | P1.4.3 | 14:17:12 | 14:17:52 | 140 KIAS flaps UP hdg 240 |   | Yes |   |
| FE-1 | P1.4.4 | 14:18:46 | 14:19:26 | 140 KIAS flaps UP hdg 330 |   | Yes |   |
| FE-1 | P1.5.1 | 14:20:20 | 14:21:00 | 160 KIAS flaps UP hdg 060 | Engine well inside limits | Yes |   |
| FE-1 | P1.5.2 | 14:21:54 | 14:22:34 | 160 KIAS flaps UP hdg 150 |   | Yes |   |
| FE-1 | P1.5.3 | 14:23:28 | 14:24:08 | 160 KIAS flaps UP hdg 240 |   | Yes |   |
| FE-1 | P1.5.4 | 14:25:02 | 14:25:42 | 160 KIAS flaps UP hdg 330 |   | Yes |   |
| FE-1 | P2.1.1 | 14:26:36 | 14:27:16 | 60 KIAS flaps 30 hdg 060 | Busy, near the stall warning | Yes |   |
| FE-1 | P2.1.2 | 14:28:10 | 14:28:50 | 60 KIAS flaps 30 hdg 150 |   | Yes |   |
| FE-1 | P2.1.3 | 14:29:44 | 14:30:24 | 60 KIAS flaps 30 hdg 240 |   | Yes |   |
| FE-1 | P2.1.4 | 14:31:18 | 14:31:58 | 60 KIAS flaps 30 hdg 330 |   | Yes |   |
| FE-1 | P2.2.1 | 14:32:52 | 14:33:32 | 68 KIAS flaps 30 hdg 060 |   | Yes |   |
| FE-1 | P2.2.2 | 14:34:26 | 14:35:06 | 68 KIAS flaps 30 hdg 150 |   | Yes |   |
| FE-1 | P2.2.3 | 14:36:00 | 14:36:40 | 68 KIAS flaps 30 hdg 240 |   | Yes |   |
| FE-1 | P2.2.4 | 14:37:34 | 14:38:14 | 68 KIAS flaps 30 hdg 330 |   | Yes |   |
| FE-1 | P2.3.1 | 14:39:08 | 14:39:48 | 78 KIAS flaps 30 hdg 060 |   | Yes |   |
| FE-1 | P2.3.2 | 14:40:42 | 14:41:22 | 78 KIAS flaps 30 hdg 150 |   | Yes |   |
| FE-1 | P2.3.3 | 14:42:16 | 14:42:56 | 78 KIAS flaps 30 hdg 240 |   | Yes |   |
| FE-1 | P2.3.4 | 14:43:50 | 14:44:30 | 78 KIAS flaps 30 hdg 330 |   | Yes |   |
| FE-1 | P2.4.1 | 14:45:24 | 14:46:04 | 92 KIAS flaps 30 hdg 060 |   | Yes |   |
| FE-1 | P2.4.2 | 14:46:58 | 14:47:38 | 92 KIAS flaps 30 hdg 150 |   | Yes |   |
| FE-1 | P2.4.3 | 14:48:32 | 14:49:12 | 92 KIAS flaps 30 hdg 240 |   | Yes |   |
| FE-1 | P2.4.4 | 14:50:06 | 14:50:46 | 92 KIAS flaps 30 hdg 330 |   | Yes |   |
| FE-1 | P2.5.1 | 14:51:40 | 14:52:20 | 110 KIAS flaps 30 hdg 060 |   | Yes |   |
| FE-1 | P2.5.2 | 14:53:14 | 14:53:54 | 110 KIAS flaps 30 hdg 150 |   | Yes |   |
| FE-1 | P2.5.3 | 14:54:48 | 14:55:28 | 110 KIAS flaps 30 hdg 240 |   | Yes |   |
| FE-1 | P2.5.4 | 14:56:22 | 14:57:02 | 110 KIAS flaps 30 hdg 330 |   | Yes |   |
| FE-2 | P1.1.1 | 14:42:59 | 14:43:39 | 85 KIAS flaps UP hdg 080 | Needs about a quarter ball of right rudder | Yes |   |
| FE-2 | P1.1.2 | 14:44:33 | 14:45:13 | 85 KIAS flaps UP hdg 170 |   | Yes |   |
| FE-2 | P1.1.3 | 14:46:07 | 14:46:47 | 85 KIAS flaps UP hdg 260 |   | Yes |   |
| FE-2 | P1.1.4 | 14:47:41 | 14:48:21 | 85 KIAS flaps UP hdg 350 |   | Yes |   |
| FE-2 | P1.2.1 | 14:49:15 | 14:49:55 | 100 KIAS flaps UP hdg 080 |   | Yes |   |
| FE-2 | P1.2.2 | 14:50:49 | 14:51:29 | 100 KIAS flaps UP hdg 170 |   | Yes |   |
| FE-2 | P1.2.3 | 14:52:23 | 14:53:03 | 100 KIAS flaps UP hdg 260 |   | Yes |   |
| FE-2 | P1.2.4 | 14:53:57 | 14:54:37 | 100 KIAS flaps UP hdg 350 |   | Yes |   |

… (62 more rows in the original file)

**Sheet: 1\_Airspeed**

| Objective 1: pitot-static calibration, pilot’s system |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Step 1: leg averages from the recordings. Step 2: TAS and wind from the four ground-speed vectors. Step 3: CAS, position error and static error against the limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Leg averages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Leg | IAS, kt | HP, ft | GNSS height, ft | OAT ind, C | GS, kt | Track, T | Heading, M | Heading, T | IAS minus group mean | GS east, adjusted | GS north, adjusted | sin hdg | cos hdg | Residual, kt |
| FE-1 | P1.1.1 | 85.7366 | 5007.68 | 5211.24 | 16.5122 | 110.805 | 49.6561 | 60 | 47.3 | 0.5713 | 83.9913 | 71.3067 | 0.7349 | 0.6782 | 0.0443 |
| FE-1 | P1.1.2 | 84.978 | 4990.22 | 5191.83 | 16.5122 | 102.21 | 129.973 | 150.024 | 137.324 | -0.1872 | 78.4673 | -65.8136 | 0.6778 | -0.7352 | 0.0721 |
| FE-1 | P1.1.3 | 86.0732 | 4978.73 | 5180.34 | 16.5805 | 85.0756 | 224.246 | 240 | 227.3 | 0.9079 | -58.6282 | -60.2674 | -0.7349 | -0.6782 | 0.0911 |
| FE-1 | P1.1.4 | 83.8732 | 4987.78 | 5190.56 | 16.522 | 92.0927 | 325.427 | 330.122 | 317.422 | -1.2921 | -53.2189 | 76.8742 | -0.6766 | 0.7364 | 0.197 |
| FE-1 | P1.2.1 | 99.0098 | 5019.37 | 5218.39 | 16.7951 | 124.422 | 49.4049 | 59.9512 | 47.2512 | -0.3982 | 94.7983 | 81.2597 | 0.7343 | 0.6788 | 0.0534 |
| FE-1 | P1.2.2 | 100.266 | 5024.93 | 5221.66 | 16.8171 | 117.888 | 130.881 | 150.024 | 137.324 | 0.8579 | 88.4929 | -76.4622 | 0.6778 | -0.7352 | 0.1173 |
| FE-1 | P1.2.3 | 99.7073 | 5008.44 | 5205.32 | 16.8439 | 98.9537 | 224.602 | 240 | 227.3 | 0.2994 | -69.2417 | -70.2314 | -0.7349 | -0.6782 | 0.0456 |
| FE-1 | P1.2.4 | 98.6488 | 5001 | 5198.2 | 16.8439 | 107.049 | 324.327 | 330.049 | 317.349 | -0.7591 | -62.9921 | 87.5756 | -0.6775 | 0.7355 | 0.1303 |
| FE-1 | P1.3.1 | 120.666 | 5005.24 | 5194.9 | 17.4098 | 146.649 | 49.1244 | 59.8537 | 47.1537 | 0.2451 | 110.688 | 95.7864 | 0.7332 | 0.68 | 0.3197 |
| FE-1 | P1.3.2 | 119.605 | 4995.37 | 5185.07 | 17.3976 | 137.561 | 131.851 | 149.976 | 137.276 | -0.8159 | 103.075 | -92.4398 | 0.6785 | -0.7346 | 0.0439 |
| FE-1 | P1.3.3 | 121.054 | 4993.46 | 5183.22 | 17.4537 | 120.812 | 225.122 | 239.927 | 227.227 | 0.6329 | -85.0977 | -84.7723 | -0.734 | -0.6791 | 0.2996 |
| FE-1 | P1.3.4 | 120.359 | 4991.12 | 5180.95 | 17.4463 | 129.032 | 323.161 | 330.122 | 317.422 | -0.0622 | -77.4097 | 103.317 | -0.6766 | 0.7364 | 0.1515 |
| FE-1 | P1.4.1 | 140.456 | 5001.85 | 5187.49 | 18.061 | 167.742 | 48.8878 | 59.9756 | 47.2756 | 0.4866 | 125.987 | 109.932 | 0.7346 | 0.6785 | 0.1527 |
| FE-1 | P1.4.2 | 139.483 | 5020.44 | 5207.02 | 18.0073 | 158.829 | 132.507 | 150 | 137.3 | -0.4866 | 117.451 | -107.712 | 0.6782 | -0.7349 | 0.0599 |
| FE-1 | P1.4.3 | 139.115 | 5024.83 | 5211.2 | 17.9805 | 140.076 | 225.371 | 240.098 | 227.398 | -0.8549 | -100.38 | -99.0429 | -0.7361 | -0.6769 | 0.2065 |
| FE-1 | P1.4.4 | 140.824 | 5002.02 | 5186.68 | 18.0829 | 150.754 | 322.332 | 329.927 | 317.227 | 0.8549 | -91.4844 | 118.64 | -0.6791 | 0.734 | 0.1976 |
| FE-1 | P1.5.1 | 160.254 | 5004.8 | 5187.27 | 18.7976 | 188.161 | 48.7463 | 59.9512 | 47.2512 | -0.1018 | 141.542 | 124.148 | 0.7343 | 0.6788 | 0.0296 |
| FE-1 | P1.5.2 | 160.827 | 4990.05 | 5171.51 | 18.8122 | 180.663 | 133.105 | 150.049 | 137.349 | 0.4713 | 131.551 | -123.072 | 0.6775 | -0.7355 | 0.1729 |
| FE-1 | P1.5.3 | 159.388 | 4986.88 | 5168.32 | 18.778 | 160.705 | 225.615 | 240.146 | 227.446 | -0.9677 | -115.634 | -113.132 | -0.7366 | -0.6763 | 0.286 |
| FE-1 | P1.5.4 | 160.954 | 5022.95 | 5205.71 | 18.778 | 171.307 | 321.785 | 330 | 317.3 | 0.5982 | -105.525 | 134.111 | -0.6782 | 0.7349 | 0.1271 |
| FE-1 | P2.1.1 | 59.7049 | 4995.73 | 5198.17 | 16.0488 | 83.4341 | 50.6098 | 60.0488 | 47.3488 | 0.3293 | 64.2156 | 52.7024 | 0.7355 | 0.6775 | 0.0592 |
| FE-1 | P2.1.2 | 58.9951 | 4992.68 | 5195.66 | 16.0659 | 75.2976 | 127.12 | 149.951 | 137.251 | -0.3805 | 60.3241 | -45.7472 | 0.6788 | -0.7343 | 0.1389 |
| FE-1 | P2.1.3 | 59.1366 | 4997.32 | 5199.56 | 16.0195 | 56.1732 | 222.346 | 239.854 | 227.154 | -0.239 | -38.0312 | -41.6952 | -0.7332 | -0.68 | 0.1494 |
| FE-1 | P2.1.4 | 59.6659 | 5006.02 | 5209.41 | 16.0244 | 66.378 | 328.92 | 330.024 | 317.324 | 0.2902 | -34.0512 | 56.6148 | -0.6778 | 0.7352 | 0.0838 |
| FE-1 | P2.2.1 | 68.0073 | 4985.34 | 5181.56 | 16.1951 | 91.3146 | 50.3732 | 59.9268 | 47.2268 | 0.3024 | 70.0882 | 58.0136 | 0.734 | 0.6791 | 0.0202 |
| FE-1 | P2.2.2 | 66.9854 | 5000.59 | 5198.54 | 16.1439 | 82.8049 | 128.029 | 149.927 | 137.227 | -0.7195 | 65.7615 | -51.5929 | 0.6791 | -0.734 | 0.1709 |
| FE-1 | P2.2.3 | 68.461 | 5023.46 | 5219.93 | 16.1488 | 64.9146 | 222.888 | 240.049 | 227.349 | 0.7561 | -43.5681 | -46.9998 | -0.7355 | -0.6775 | 0.1865 |
| FE-1 | P2.2.4 | 67.3659 | 4996.37 | 5192.8 | 16.1561 | 73.4756 | 327.817 | 330 | 317.3 | -0.339 | -39.3873 | 62.4597 | -0.6782 | 0.7349 | 0.135 |
| FE-1 | P2.3.1 | 77.4463 | 4999.66 | 5190.07 | 16.3659 | 100.922 | 50.1146 | 59.8537 | 47.1537 | -0.203 | 77.6038 | 64.8682 | 0.7332 | 0.68 | 0.1132 |
| FE-1 | P2.3.2 | 78.039 | 4995.1 | 5185.15 | 16.3683 | 93.8756 | 129.049 | 150.024 | 137.324 | 0.3896 | 72.6147 | -58.8254 | 0.6778 | -0.7352 | 0.1217 |
| FE-1 | P2.3.3 | 77.578 | 4976.1 | 5166.63 | 16.3902 | 74.1439 | 223.476 | 240.146 | 227.446 | -0.0713 | -51.0721 | -53.8568 | -0.7366 | -0.6763 | 0.1034 |
| FE-1 | P2.3.4 | 77.5341 | 4991.15 | 5182.85 | 16.3829 | 83.5366 | 326.624 | 330.049 | 317.349 | -0.1152 | -46.0413 | 69.853 | -0.6775 | 0.7355 | 0.0993 |
| FE-1 | P2.4.1 | 92.622 | 4977.93 | 5161.98 | 16.7024 | 116.761 | 49.7537 | 59.9268 | 47.2268 | 0.0451 | 89.0842 | 75.4027 | 0.734 | 0.6791 | 0.0619 |
| FE-1 | P2.4.2 | 92.7488 | 4994.32 | 5178.34 | 16.6829 | 109.054 | 130.19 | 150.049 | 137.349 | 0.172 | 83.1787 | -70.2364 | 0.6775 | -0.7355 | 0.0709 |
| FE-1 | P2.4.3 | 91.8488 | 4998.73 | 5183.32 | 16.6512 | 88.8439 | 224.056 | 240.024 | 227.324 | -0.728 | -62.3668 | -64.3907 | -0.7352 | -0.6778 | 0.1033 |
| FE-1 | P2.4.4 | 93.0878 | 5018.34 | 5202.83 | 16.6707 | 99.4244 | 325.163 | 329.902 | 317.202 | 0.511 | -56.4135 | 81.1941 | -0.6794 | 0.7338 | 0.1624 |
| FE-1 | P2.5.1 | 109.051 | 4996.93 | 5177.95 | 17.1122 | 133.968 | 49.4805 | 59.9268 | 47.2268 | -0.2262 | 102.023 | 87.209 | 0.734 | 0.6791 | 0.0833 |
| FE-1 | P2.5.2 | 108.81 | 4977.85 | 5156.32 | 17.1366 | 125.824 | 131.117 | 149.927 | 137.227 | -0.4677 | 95.1412 | -83.1195 | 0.6791 | -0.734 | 0.2077 |
| FE-1 | P2.5.3 | 109.922 | 4984.9 | 5164.95 | 17.139 | 107.7 | 224.583 | 240.073 | 227.373 | 0.6445 | -75.0777 | -76.2279 | -0.7358 | -0.6772 | 0.1016 |
| FE-1 | P2.5.4 | 109.327 | 5013.17 | 5194.73 | 17.078 | 116.295 | 324.027 | 329.951 | 317.251 | 0.0494 | -68.2756 | 94.0769 | -0.6788 | 0.7343 | 0.1656 |
| FE-2 | P1.1.1 | 84.9366 | 5019.73 | 4942.27 | -1.6195 | 112.551 | 80.6293 | 79.9756 | 67.2756 | 0.0189 | 111.031 | 18.318 | 0.9224 | 0.3863 | 0.049 |
| FE-2 | P1.1.2 | 84.4561 | 5020.12 | 4941.15 | -1.6171 | 121.7 | 150.624 | 169.902 | 157.202 | -0.4616 | 59.8881 | -106.505 | 0.3875 | -0.9219 | 0.1783 |
| FE-2 | P1.1.3 | 84.922 | 4995.27 | 4917.2 | -1.5683 | 85.2098 | 229.505 | 259.927 | 247.227 | 0.0043 | -64.7945 | -55.332 | -0.922 | -0.3871 | 0.0976 |
| FE-2 | P1.1.4 | 85.3561 | 4986.66 | 4910.05 | -1.522 | 71.1073 | 348.812 | 349.951 | 337.251 | 0.4384 | -13.6163 | 69.326 | -0.3867 | 0.9222 | 0.1374 |
| FE-2 | P1.2.1 | 99.6098 | 4985.1 | 4908.93 | -1.2463 | 126.312 | 79.2 | 80.0488 | 67.3488 | -0.2335 | 124.304 | 23.7643 | 0.9229 | 0.3851 | 0.2047 |
| FE-2 | P1.2.2 | 100.771 | 5021.32 | 4945.34 | -1.2732 | 137.598 | 151.405 | 169.951 | 157.251 | 0.9274 | 65.4749 | -119.904 | 0.3867 | -0.9222 | 0.0705 |
| FE-2 | P1.2.3 | 99.2683 | 4997.8 | 4922.93 | -1.2585 | 98.5244 | 231.934 | 260.098 | 247.398 | -0.575 | -78.1334 | -60.982 | -0.9232 | -0.3843 | 0.1374 |
| FE-2 | P1.2.4 | 99.7244 | 4990.73 | 4914.93 | -1.2415 | 84.5805 | 346.968 | 350.024 | 337.324 | -0.1189 | -19.1209 | 82.5189 | -0.3855 | 0.9227 | 0.0721 |
| FE-2 | P1.3.1 | 119.212 | 5007.66 | 4936.34 | -0.778 | 145.981 | 77.6634 | 79.878 | 67.178 | -0.4823 | 143.083 | 31.3886 | 0.9217 | 0.3879 | 0.1583 |
| FE-2 | P1.3.2 | 120.193 | 5002.71 | 4930.8 | -0.761 | 157.385 | 152.119 | 169.927 | 157.227 | 0.4982 | 73.3925 | -138.627 | 0.3871 | -0.922 | 0.1413 |
| FE-2 | P1.3.4 | 120.463 | 5013.61 | 4942.51 | -0.7707 | 105.293 | 345.007 | 349.927 | 337.227 | 0.7689 | -26.9217 | 100.953 | -0.3871 | 0.922 | 0.1429 |
| FE-2 | P1.3.3R | 118.91 | 5011.02 | 4938.95 | -0.7927 | 118.017 | 234.366 | 259.951 | 247.251 | -0.7848 | -96.6897 | -69.0809 | -0.9222 | -0.3867 | 0.1103 |
| FE-2 | P1.4.1 | 140.578 | 5019.2 | 4957.07 | -0.1683 | 168.378 | 76.3927 | 79.9512 | 67.2512 | 0.4372 | 163.222 | 39.4334 | 0.9222 | 0.3867 | 0.1173 |
| FE-2 | P1.4.2 | 140.588 | 5015.63 | 4953.41 | -0.161 | 179.234 | 152.798 | 170.122 | 157.422 | 0.447 | 81.7513 | -158.97 | 0.3839 | -0.9234 | 0.2402 |
| FE-2 | P1.4.3 | 140.171 | 4985.41 | 4924.12 | -0.1 | 140.002 | 236.371 | 260.049 | 247.349 | 0.0299 | -116.542 | -77.5235 | -0.9229 | -0.3851 | 0.0709 |
| FE-2 | P1.4.4 | 139.227 | 4999.88 | 4936.68 | -0.1854 | 124.951 | 343.768 | 350.073 | 337.373 | -0.914 | -35.3017 | 120.87 | -0.3847 | 0.923 | 0.2985 |

… (73 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: 2\_Stalls**

| Objective 2: stalls, idle power, wings level, mid CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Break = lowest IAS before the nose drops. All speeds corrected for instrument and position error, then to 8,750 lb by the square root of weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Point | Flaps | Used | IAS at break | Sheet row of break | Entry rate, kt/s | ASI corr, kt | Vi | Position error, kt (extrapolated) | CAS at break | Fuel used, lb | Weight, lb | CAS at 8,750 lb | IAS at horn | CAS at horn |
| FE-1 | S1.1 | UP | Yes | 72.4 | 553 | 1.0452 | 0.31 | 72.71 | 4.0865 | 76.7965 | 192 | 8593 | 77.4948 | 84.1 | 87.5258 |
| FE-1 | S1.2 | UP | Yes | 72.7 | 594 | 0.9762 | 0.3175 | 73.0175 | 4.0513 | 77.0688 | 202 | 8583 | 77.8149 | 83.6 | 87.0672 |
| FE-1 | S1.3 | UP | Yes | 72.8 | 635 | 1.0595 | 0.32 | 73.12 | 4.0396 | 77.1596 | 212 | 8573 | 77.9521 | 83.9 | 87.3422 |
| FE-1 | S2.1 | 30 | Yes | 54.9 | 676 | 0.9393 | 0 | 54.9 | 4.9653 | 59.8653 | 222 | 8563 | 60.5155 | 65.4 | 68.611 |
| FE-1 | S2.2 | 30 | Yes | 54.6 | 717 | 1.0345 | 0 | 54.6 | 5.0329 | 59.6329 | 232 | 8553 | 60.3157 | 65.8 | 68.9648 |
| FE-1 | S2.3 | 30 | Yes | 55.4 | 758 | 0.9869 | 0 | 55.4 | 4.8548 | 60.2548 | 242 | 8543 | 60.9804 | 66.2 | 69.3195 |
| FE-3 | S1.1 | UP | Yes | 72 | 29 | 0.9202 | 0.4 | 72.4 | 5.938 | 78.338 | 102 | 8343 | 80.2261 | 83.1 | 88.1012 |
| FE-3 | S1.2 | UP | Yes | 71.6 | 70 | 1.0095 | 0.42 | 72.02 | 5.9724 | 77.9924 | 112 | 8333 | 79.92 | 82.6 | 87.655 |
| FE-3 | S1.3 | UP | Yes | 71.6 | 111 | 0.9583 | 0.42 | 72.02 | 5.9724 | 77.9924 | 122 | 8323 | 79.968 | 82.5 | 87.5658 |
| FE-3 | S2.1 | 30 | Yes | 52.9 | 152 | 1.0512 | 1.355 | 54.255 | 6.5216 | 60.7766 | 132 | 8313 | 62.3536 | 63.8 | 69.4748 |
| FE-3 | S2.2 | 30 | No | 50.9 | 175 | 3.2286 | 1.455 | 52.355 | 6.9327 | 59.2877 | 141 | 8304 | 60.859 | 60.5 | 66.7509 |
| FE-3 | S2.3 | 30 | Yes | 53 | 216 | 1.0369 | 1.35 | 54.35 | 6.5021 | 60.8521 | 151 | 8294 | 62.5025 | 64.3 | 69.8933 |
| FE-3 | S2.4 | 30 | Yes | 53.6 | 256 | 0.975 | 1.32 | 54.92 | 6.3868 | 61.3068 | 161 | 8284 | 63.0075 | 63.9 | 69.5584 |
| Averages of the points used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flaps |   |   |   | IAS clean | IAS pod |   | CAS at 8,750 lb, clean | CAS at 8,750 lb, pod | Increase with pod, kt | AFM, fwd CG | Warning margin clean | Warning margin pod | Largest roll clean | Largest roll pod |   |
| UP |   |   |   | 72.6333 | 71.7333 |   | 77.754 | 80.038 | 2.284 | 78 | 9.9984 | 9.5734 | 7.2 | 11.9 |   |
| 30 |   |   |   | 54.9667 | 53.1667 |   | 60.6039 | 62.6212 | 2.0173 | 61 | 8.7457 | 8.2516 | 9.7 | 21.2 |   |
| Sensitivity: position error extrapolated in a straight line from the two lowest calibrated speeds instead (average points, flaps 30 and UP) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flaps |   |   |   | Vi clean | Vi pod |   | Error clean, kt | Error pod, kt | CAS 8,750 clean | CAS 8,750 pod | Increase with pod |   |   |   |   |
| UP |   |   |   | 72.9492 | 72.1467 |   | 3.6939 | 5.5724 | 77.3851 | 79.6399 | 2.2548 |   |   |   |   |
| 30 |   |   |   | 54.9667 | 54.5083 |   | 4.7698 | 6.135 | 60.4205 | 62.2768 | 1.8563 |   |   |   |   |

… (more columns in the original file)

**Sheet: 3\_Climb**

| Objective 3: climb at 104 KIAS, 1,865 ft-lb, 4,000 to 6,000 ft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corrected to 8,750 lb, 5,000 ft, standard day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Pass | dHp/dt, ft/min | GNSS climb, ft/min | IAS, kt | OAT ind, C | Torque, ft-lb | Fuel used, lb | Weight, lb | Vi, kt | CAS, kt | Pressure ratio | Static temp, K | TAS, kt | Tapeline climb, ft/min | q, psf |
| FE-1 | C1.1 | 906.864 | 940.019 | 103.808 | 16.8955 | 1857.92 | 83.4436 | 8701.56 | 104.213 | 105.899 | 0.8308 | 288.123 | 116.176 | 939.063 | 37.9676 |
| FE-1 | C1.2 | 920.594 | 954.963 | 104.06 | 16.9108 | 1857.22 | 107.215 | 8677.78 | 104.459 | 106.133 | 0.8309 | 288.132 | 116.426 | 953.311 | 38.1354 |
| FE-1 | C1.3 | 916.459 | 950.091 | 103.987 | 16.9129 | 1857.9 | 130.841 | 8654.16 | 104.387 | 106.065 | 0.8308 | 288.136 | 116.361 | 949.041 | 38.0868 |
| FE-1 | C1.4 | 940.549 | 975.25 | 104.187 | 16.9279 | 1863.53 | 154.388 | 8630.61 | 104.582 | 106.251 | 0.8309 | 288.146 | 116.559 | 974.022 | 38.2202 |
| FE-3 | C1.1 | 989.35 | 955.146 | 103.989 | -3.2377 | 1857.43 | 202.197 | 8242.8 | 102.89 | 107.251 | 0.8307 | 267.953 | 113.478 | 952.759 | 38.9435 |
| FE-3 | C1.2 | 967.788 | 933.617 | 103.941 | -3.2472 | 1857.1 | 224.952 | 8220.05 | 102.842 | 107.205 | 0.8307 | 267.945 | 113.425 | 931.966 | 38.9099 |
| FE-3 | C1.3 | 1001.45 | 966.617 | 104.126 | -3.2223 | 1857.39 | 247.554 | 8197.45 | 103.023 | 107.382 | 0.8309 | 267.966 | 113.601 | 964.456 | 39.0384 |
| FE-3 | C1.4 | 973.776 | 940.706 | 103.939 | -3.2395 | 1856.55 | 270.218 | 8174.78 | 102.84 | 107.203 | 0.8306 | 267.953 | 113.431 | 937.759 | 38.9085 |
| Averages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight |   | dHp/dt | GNSS climb |   |   |   |   | Weight |   | CAS |   | Static temp | TAS | Tapeline climb | q |
| FE-1 |   | 921.116 | 955.081 |   |   |   |   | 8666.03 |   | 106.087 |   | 288.135 | 116.381 | 953.859 | 38.1025 |
| FE-3 |   | 983.091 | 949.022 |   |   |   |   | 8208.77 |   | 107.26 |   | 267.954 | 113.484 | 946.735 | 38.95 |
| How the loss builds up (ft/min) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uncorrected, from the altimeter (the quick look): clean minus pod |   |   |   |   |   |   |   | -61.9747 |   |   |   |   |   |   |   |
| After temperature correction of the altimeter (true feet) |   |   |   |   |   |   |   | 7.124 |   |   |   |   |   |   |   |
| After weight, induced drag and standard day: LOSS WITH POD |   |   |   |   |   |   |   | 135.777 |   |   |   |   |   |   |   |
| Limit CR-3 |   |   |   |   |   |   |   | 75 |   |   |   |   |   |   |   |
| Spread of the four passes about their mean, clean (max-min) |   |   |   |   |   |   |   | 20.1262 |   |   |   |   |   |   |   |
| Spread of the four passes, pod (max-min) |   |   |   |   |   |   |   | 29.6871 |   |   |   |   |   |   |   |
| Sensitivity of the loss to the assumed efficiency values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prop eff. | Span eff. e | Clean std | Pod std | Loss, ft/min |   |   |   |   |   |   |   |   |   |   |   |
| 0.8 | 0.8 | 956.901 | 821.089 | 135.812 |   |   |   |   |   |   |   |   |   |   |   |
| 0.72 | 0.8 | 953.236 | 824.795 | 128.441 |   |   |   |   |   |   |   |   |   |   |   |
| 0.85 | 0.8 | 959.191 | 818.772 | 140.419 |   |   |   |   |   |   |   |   |   |   |   |
| 0.8 | 0.7 | 955.838 | 814.489 | 141.348 |   |   |   |   |   |   |   |   |   |   |   |
| 0.8 | 0.9 | 957.728 | 826.221 | 131.506 |   |   |   |   |   |   |   |   |   |   |   |
| 0.85 | 0.7 | 958.128 | 812.173 | 145.955 |   |   |   |   |   |   |   |   |   |   |   |
| 0.72 | 0.9 | 954.063 | 829.928 | 124.136 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 4\_Lines**

| Objective 4: survey line tracking, 3,000 ft, 110 KIAS |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Desired: within 6 m for at least 90 percent. Adequate: within 12 m for at least 95 percent. |   |   |   |   |   |   |   |   |
| Line | Pilot | Samples | Within 6 m, % | Within 12 m, % | Largest error, m | Desired met? | Adequate met? | Cooper-Harper rating, as given |
| L1 | Wells | 180 | 76.1111 | 100 | 12 | NO | Yes | HQR 3 (one rating for lines 1 to 3) |
| L2 | Wells | 180 | 78.3333 | 100 | 10.5 | NO | Yes |   |
| L3 | Wells | 180 | 84.4444 | 98.3333 | 12.7 | NO | Yes |   |
| L4 | Murphy | 180 | 71.6667 | 100 | 10.4 | NO | Yes | HQR 5 (one rating for lines 4 to 6) |
| L5 | Murphy | 180 | 80.5556 | 100 | 10.3 | NO | Yes |   |
| L6 | Murphy | 180 | 75 | 100 | 10.6 | NO | Yes |   |
| Average | Wells | 540 | 79.6296 | 99.4444 |   |   |   |   |
| Average | Murphy | 540 | 75.7407 | 100 |   |   |   |   |
| CR-4 asks for a rating of 4 or better from EACH of two pilots. Ratings are not averaged and are not changed here. Ratings 1 to 4 on the scale assume desired performance, which no line reached. |   |   |   |   |   |   |   |   |
| No survey lines were flown in the clean aircraft, so the data do not show how much of this is due to the pod. |   |   |   |   |   |   |   |   |

**Sheet: 5\_Raps**

| Objective 5: yoke raps and vibration, 8,000 ft |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Damping ratio from the decay of the 8 Hz pylon and wing-tip motion. Pod as flown 134.5 lb. |   |   |   |   |   |   |   |   |   |   |   |
| Rap | KIAS | KCAS | Pylon windows used | Pylon freq, Hz | PYLON DAMPING RATIO | Tip windows used | Tip freq, Hz | Tip damping ratio | Time to half amplitude, s | Structural damping g = 2 x ratio | Steady pylon vibration before rap, g rms |
| R1a | 120 | 122.648 | 4 | 8.5322 | 0.0585 | 3 | 8.536 | 0.0593 | 0.2211 | 0.1169 | 0.0243 |
| R1b | 120 | 122.648 | 4 | 8.5429 | 0.0557 | 4 | 8.5579 | 0.0522 | 0.2318 | 0.1114 | 0.0257 |
| R2a | 130 | 132.633 | 5 | 8.4996 | 0.0552 | 4 | 8.5047 | 0.0581 | 0.2351 | 0.1104 | 0.0281 |
| R2b | 130 | 132.633 | 4 | 8.4834 | 0.0569 | 4 | 8.5131 | 0.0537 | 0.2287 | 0.1137 | 0.028 |
| R3a | 140 | 142.685 | 5 | 8.4178 | 0.0502 | 4 | 8.4096 | 0.0558 | 0.2612 | 0.1004 | 0.0304 |
| R3b | 140 | 142.685 | 5 | 8.4176 | 0.053 | 4 | 8.426 | 0.0499 | 0.2473 | 0.106 | 0.029 |
| R4a | 150 | 152.535 | 6 | 8.2782 | 0.0411 | 5 | 8.2712 | 0.0413 | 0.3241 | 0.0822 | 0.0443 |
| R4b | 150 | 152.535 | 6 | 8.2937 | 0.041 | 5 | 8.2917 | 0.0405 | 0.3247 | 0.0819 | 0.0417 |
| R5a | 155 | 157.475 | 7 | 8.2269 | 0.0336 | 5 | 8.2278 | 0.0342 | 0.3985 | 0.0673 | 0.0566 |
| R5b | 155 | 157.475 | 8 | 8.1953 | 0.0343 | 6 | 8.203 | 0.0342 | 0.3925 | 0.0686 | 0.0586 |
| R6a | 160 | 162.423 | 10 | 8.1037 | 0.024 | 9 | 8.0947 | 0.0242 | 0.5669 | 0.048 | 0.0871 |
| R6b | 160 | 162.423 | 10 | 8.0922 | 0.0244 | 9 | 8.0885 | 0.0237 | 0.5579 | 0.0489 | 0.09 |
| Average by speed |   |   |   |   |   |   |   |   |   |   |   |
| KIAS | KCAS | Pylon freq, Hz | Damping ratio, pylon | Damping ratio, tip | g = 2 x ratio | Time to half, s | Pylon vibration, g rms |   |   |   |   |
| 120 | 122.648 | 8.5375 | 0.0571 | 0.0558 | 0.1142 | 0.2264 | 0.025 |   |   |   |   |
| 130 | 132.633 | 8.4915 | 0.056 | 0.0559 | 0.1121 | 0.2319 | 0.0281 |   |   |   |   |
| 140 | 142.685 | 8.4177 | 0.0516 | 0.0529 | 0.1032 | 0.2542 | 0.0297 |   |   |   |   |
| 150 | 152.535 | 8.2859 | 0.041 | 0.0409 | 0.0821 | 0.3244 | 0.043 |   |   |   |   |
| 155 | 157.475 | 8.2111 | 0.034 | 0.0342 | 0.0679 | 0.3955 | 0.0576 |   |   |   |   |
| 160 | 162.423 | 8.0979 | 0.0242 | 0.024 | 0.0485 | 0.5624 | 0.0886 |   |   |   |   |
| Where the damping trend reaches zero (extrapolation, not a prediction of flutter speed) |   |   |   |   |   |   |   |   |   |   |   |
| Straight line through all pylon raps at 150, 155 and 160 KIAS: zero at, KIAS |   |   |   |   |   |   |   | 174.675 |   |   |   |
| Straight line through the averages at 155 and 160 KIAS: zero at, KIAS |   |   |   |   |   |   |   | 172.428 |   |   |   |
| Lower of the two divided by 1.2 (interim limit basis), KIAS |   |   |   |   |   |   |   | 143.69 |   |   |   |
| Pod weight in flutter report FR-26-07 Rev A, lb |   |   |   |   |   |   |   | 118 |   |   |   |
| Pod weight as flown FE-2 to FE-4, lb |   |   |   |   |   |   |   | 134.5 |   |   |   |
| Increase, percent |   |   |   |   |   |   |   | 13.9831 |   |   |   |

(1 chart on this sheet)

**Sheet: Rap\_windows**

| Working for Objective 5: amplitude in successive 0.25 s windows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C = sum of y cos(2 pi f0 t), S = sum of y sin(2 pi f0 t), amplitude = 2/32 x sqrt(C2+S2). "Use" is 1 until the amplitude first falls below the threshold. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rap | KIAS | Window | First raw row | Mid time, s | Pylon C | Pylon S | Pylon ampl, g | ln | Use | Tip C | Tip S | Tip ampl, g | ln | Use | Pylon CC+SS |
| R1a | 120 | 1 | 4 | 0.1211 | 5.2771 | -0.1785 | 0.33 | -1.1086 | 1 | 2.8904 | -0.0964 | 0.1807 | -1.7107 | 1 |   |
| R1a | 120 | 2 | 36 | 0.3711 | 2.2333 | -0.8976 | 0.1504 | -1.8942 | 1 | 1.1497 | -0.4502 | 0.0772 | -2.5618 | 1 | 11.9456 |
| R1a | 120 | 3 | 68 | 0.6211 | 0.745 | -0.8265 | 0.0695 | -2.6658 | 1 | 0.3686 | -0.4607 | 0.0369 | -3.3002 | 1 | 2.4058 |
| R1a | 120 | 4 | 100 | 0.8711 | 0.2078 | -0.456 | 0.0313 | -3.4635 | 1 | 0.109 | -0.2309 | 0.016 | -4.1377 | 0 | 0.5317 |
| R1a | 120 | 5 | 132 | 1.1211 | 0.0111 | -0.2917 | 0.0182 | -4.0039 | 0 | 0.0291 | -0.1647 | 0.0105 | -4.5609 | 0 | 0 |
| R1a | 120 | 6 | 164 | 1.3711 | -0.0377 | -0.0222 | 0.0027 | -5.9006 | 0 | -0.041 | -0.0228 | 0.0029 | -5.8316 | 0 | 0 |
| R1a | 120 | 7 | 196 | 1.6211 | -0.0593 | -0.0902 | 0.0067 | -4.9986 | 0 | -0.1103 | 0.0631 | 0.0079 | -4.8356 | 0 | 0 |
| R1a | 120 | 8 | 228 | 1.8711 | -0.0128 | -0.062 | 0.004 | -5.5322 | 0 | -0.0488 | -0.0591 | 0.0048 | -5.3412 | 0 | 0 |
| R1a | 120 | 9 | 260 | 2.1211 | 0.0059 | -0.025 | 0.0016 | -6.4329 | 0 | 0.0168 | 0.0077 | 0.0012 | -6.7658 | 0 | 0 |
| R1a | 120 | 10 | 292 | 2.3711 | -0.056 | 0.0071 | 0.0035 | -5.6474 | 0 | 0.018 | 0.0268 | 0.002 | -6.2067 | 0 | 0 |
| R1a | 120 | 11 | 324 | 2.6211 | 0.002 | -0.0206 | 0.0013 | -6.6522 | 0 | 0.0586 | -0.014 | 0.0038 | -5.5817 | 0 | 0 |
| R1a | 120 | 12 | 356 | 2.8711 | 0.025 | 0.035 | 0.0027 | -5.9176 | 0 | -0.0094 | 0.011 | 0.0009 | -7.0101 | 0 | 0 |
| R1b | 120 | 1 | 516 | 0.1211 | 5.588 | -0.4717 | 0.3505 | -1.0484 | 1 | -2.9314 | 0.2091 | 0.1837 | -1.6946 | 1 |   |
| R1b | 120 | 2 | 548 | 0.3711 | 2.1798 | -1.0352 | 0.1508 | -1.8917 | 1 | -1.2161 | 0.6162 | 0.0852 | -2.4627 | 1 | 12.6687 |
| R1b | 120 | 3 | 580 | 0.6211 | 0.7184 | -0.9314 | 0.0735 | -2.6102 | 1 | -0.3992 | 0.5104 | 0.0405 | -3.2065 | 1 | 2.5302 |
| R1b | 120 | 4 | 612 | 0.8711 | 0.1192 | -0.5772 | 0.0368 | -3.3013 | 1 | -0.0925 | 0.3504 | 0.0227 | -3.7875 | 1 | 0.6232 |
| R1b | 120 | 5 | 644 | 1.1211 | 0.0309 | -0.254 | 0.016 | -4.1358 | 0 | -0.0276 | 0.1456 | 0.0093 | -4.682 | 0 | 0 |
| R1b | 120 | 6 | 676 | 1.3711 | -0.0591 | -0.1196 | 0.0083 | -4.7872 | 0 | 0.0054 | 0.1201 | 0.0075 | -4.8912 | 0 | 0 |
| R1b | 120 | 7 | 708 | 1.6211 | 0.018 | -0.0173 | 0.0016 | -6.4638 | 0 | 0.0786 | 0.0149 | 0.005 | -5.2987 | 0 | 0 |
| R1b | 120 | 8 | 740 | 1.8711 | 0.0305 | -0.0526 | 0.0038 | -5.5727 | 0 | 0.0364 | 0.0197 | 0.0026 | -5.9579 | 0 | 0 |
| R1b | 120 | 9 | 772 | 2.1211 | -0.0425 | -0.0518 | 0.0042 | -5.4749 | 0 | -0.0442 | 0.0338 | 0.0035 | -5.6605 | 0 | 0 |
| R1b | 120 | 10 | 804 | 2.3711 | -0.0117 | -0.0189 | 0.0014 | -6.5788 | 0 | 0.0535 | 0.0324 | 0.0039 | -5.5438 | 0 | 0 |
| R1b | 120 | 11 | 836 | 2.6211 | -0.0005 | -0.0264 | 0.0016 | -6.4079 | 0 | -0.019 | -0.034 | 0.0024 | -6.0187 | 0 | 0 |
| R1b | 120 | 12 | 868 | 2.8711 | 0.0308 | -0.0561 | 0.004 | -5.5221 | 0 | 0.0563 | -0.0366 | 0.0042 | -5.4734 | 0 | 0 |
| R2a | 130 | 1 | 1028 | 0.1211 | 7.1347 | 0.7304 | 0.4482 | -0.8024 | 1 | 3.9566 | 0.3908 | 0.2485 | -1.3923 | 1 |   |
| R2a | 130 | 2 | 1060 | 0.3711 | 3.0858 | -0.598 | 0.1965 | -1.6273 | 1 | 1.7152 | -0.3417 | 0.1093 | -2.2136 | 1 | 21.5796 |
| R2a | 130 | 3 | 1092 | 0.6211 | 1.2058 | -0.8158 | 0.091 | -2.397 | 1 | 0.6209 | -0.4792 | 0.049 | -3.0155 | 1 | 4.2086 |
| R2a | 130 | 4 | 1124 | 0.8711 | 0.4137 | -0.6084 | 0.046 | -3.0795 | 1 | 0.225 | -0.3202 | 0.0245 | -3.7107 | 1 | 0.9951 |
| R2a | 130 | 5 | 1156 | 1.1211 | 0.1371 | -0.3457 | 0.0232 | -3.7618 | 1 | 0.1054 | -0.2315 | 0.0159 | -4.1415 | 0 | 0.267 |
| R2a | 130 | 6 | 1188 | 1.3711 | -0.0141 | -0.1963 | 0.0123 | -4.3983 | 0 | 0.0509 | -0.0956 | 0.0068 | -4.9956 | 0 | 0 |
| R2a | 130 | 7 | 1220 | 1.6211 | 0.0139 | -0.077 | 0.0049 | -5.3206 | 0 | -0.0193 | 0.0065 | 0.0013 | -6.6668 | 0 | 0 |
| R2a | 130 | 8 | 1252 | 1.8711 | -0.0223 | -0.0419 | 0.003 | -5.8196 | 0 | 0.0409 | -0.0038 | 0.0026 | -5.9646 | 0 | 0 |
| R2a | 130 | 9 | 1284 | 2.1211 | 0.001 | -0.0073 | 0.0005 | -7.6844 | 0 | -0.0214 | 0.0009 | 0.0013 | -6.6161 | 0 | 0 |
| R2a | 130 | 10 | 1316 | 2.3711 | -0.0339 | 0.0558 | 0.0041 | -5.5017 | 0 | 0.0079 | -0.0099 | 0.0008 | -7.1424 | 0 | 0 |
| R2a | 130 | 11 | 1348 | 2.6211 | 0.0414 | -0.0414 | 0.0037 | -5.6102 | 0 | 0.0391 | 0.0082 | 0.0025 | -5.9929 | 0 | 0 |
| R2a | 130 | 12 | 1380 | 2.8711 | 0.0092 | 0.0096 | 0.0008 | -7.0907 | 0 | 0.0241 | -0.0408 | 0.003 | -5.821 | 0 | 0 |
| R2b | 130 | 1 | 1540 | 0.1211 | 5.0635 | 0.5116 | 0.3181 | -1.1454 | 1 | -2.7893 | -0.353 | 0.1757 | -1.7389 | 1 |   |
| R2b | 130 | 2 | 1572 | 0.3711 | 2.2597 | -0.3885 | 0.1433 | -1.9428 | 1 | -1.256 | 0.2533 | 0.0801 | -2.5248 | 1 | 11.2432 |
| R2b | 130 | 3 | 1604 | 0.6211 | 0.9026 | -0.5575 | 0.0663 | -2.7135 | 1 | -0.5166 | 0.3365 | 0.0385 | -3.2563 | 1 | 2.2562 |
| R2b | 130 | 4 | 1636 | 0.8711 | 0.3716 | -0.3729 | 0.0329 | -3.4142 | 1 | -0.1984 | 0.2599 | 0.0204 | -3.8904 | 1 | 0.5433 |
| R2b | 130 | 5 | 1668 | 1.1211 | 0.1068 | -0.2691 | 0.0181 | -4.0121 | 0 | -0.0351 | 0.1846 | 0.0117 | -4.4446 | 0 | 0 |
| R2b | 130 | 6 | 1700 | 1.3711 | 0.0046 | -0.1119 | 0.007 | -4.9618 | 0 | -0.0729 | 0.0463 | 0.0054 | -5.2221 | 0 | 0 |
| R2b | 130 | 7 | 1732 | 1.6211 | -0.0353 | -0.0398 | 0.0033 | -5.7061 | 0 | 0.0341 | 0.0051 | 0.0022 | -6.14 | 0 | 0 |
| R2b | 130 | 8 | 1764 | 1.8711 | -0.0241 | 0.0174 | 0.0019 | -6.2881 | 0 | -0.0155 | 0.0215 | 0.0017 | -6.4047 | 0 | 0 |
| R2b | 130 | 9 | 1796 | 2.1211 | -0.0717 | -0.0097 | 0.0045 | -5.3986 | 0 | 0.0731 | -0.0101 | 0.0046 | -5.3792 | 0 | 0 |
| R2b | 130 | 10 | 1828 | 2.3711 | -0.061 | -0.0184 | 0.004 | -5.5262 | 0 | 0.0257 | -0.0369 | 0.0028 | -5.874 | 0 | 0 |
| R2b | 130 | 11 | 1860 | 2.6211 | -0.0263 | -0.0391 | 0.0029 | -5.8284 | 0 | 0.0339 | -0.0296 | 0.0028 | -5.8731 | 0 | 0 |
| R2b | 130 | 12 | 1892 | 2.8711 | 0.0078 | 0.0201 | 0.0013 | -6.6078 | 0 | -0.0625 | -0.0178 | 0.0041 | -5.5066 | 0 | 0 |
| R3a | 140 | 1 | 2052 | 0.1211 | 5.7492 | 1.2502 | 0.3677 | -1.0004 | 1 | 3.1845 | 0.6654 | 0.2033 | -1.5929 | 1 |   |
| R3a | 140 | 2 | 2084 | 0.3711 | 2.846 | 0.1235 | 0.178 | -1.7257 | 1 | 1.6064 | 0.0651 | 0.1005 | -2.2978 | 1 | 16.5168 |
| R3a | 140 | 3 | 2116 | 0.6211 | 1.4506 | -0.2306 | 0.0918 | -2.3881 | 1 | 0.737 | -0.0941 | 0.0464 | -3.0697 | 1 | 4.1001 |
| R3a | 140 | 4 | 2148 | 0.8711 | 0.65 | -0.3389 | 0.0458 | -3.0831 | 1 | 0.3242 | -0.1563 | 0.0225 | -3.7945 | 1 | 1.0211 |
| R3a | 140 | 5 | 2180 | 1.1211 | 0.3083 | -0.2857 | 0.0263 | -3.6392 | 1 | 0.112 | -0.135 | 0.011 | -4.5132 | 0 | 0.2972 |
| R3a | 140 | 6 | 2212 | 1.3711 | 0.0728 | -0.0964 | 0.0076 | -4.8857 | 0 | 0.0748 | -0.0597 | 0.006 | -5.1193 | 0 | 0 |
| R3a | 140 | 7 | 2244 | 1.6211 | 0.0527 | -0.0821 | 0.0061 | -5.1002 | 0 | 0.0912 | -0.103 | 0.0086 | -4.7565 | 0 | 0 |
| R3a | 140 | 8 | 2276 | 1.8711 | 0.0562 | -0.0175 | 0.0037 | -5.6046 | 0 | 0.023 | 0.0642 | 0.0043 | -5.4573 | 0 | 0 |
| R3a | 140 | 9 | 2308 | 2.1211 | 0.0213 | -0.0325 | 0.0024 | -6.0205 | 0 | -0.0108 | 0.0645 | 0.0041 | -5.5001 | 0 | 0 |

… (87 more rows and more columns in the original file)

**Sheet: WB**

| Weight and CG |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Weights in lb, arms in inches aft of datum, from Weight\_and\_Balance\_N917WA.xlsx. Planned columns are proposals for the shop to confirm by weighing. |   |   |   |   |   |   |   |   |
| Item | FE-1 | FE-2 | FE-3 | FE-4 | Survey sortie | FE-6 plan (fwd limit) | FE-7 plan (aft limit) | Arm, in. |
| Basic empty weight, survey rack | 5610 | 5610 | 5610 | 5610 | 5610 | 5610 | 5610 | 200 |
| Pod 134.5 + pylon and fittings 22 | 0 | 156.5 | 156.5 | 156.5 | 156.5 | 156.5 | 156.5 | 175 |
| Pilots, two | 372 | 372 | 372 | 372 | 380 | 372 | 372 | 135.5 |
| Ballast, or sensor operator and equipment | 803 | 466.5 | 256.5 | 466.5 | 333.5 | 412.5 | 600 | mixed |
| Fuel at engine start | 2000 | 2050 | 2050 | 2050 | 2133.75 | 2224 | 1500 | 203.3 |
| Ramp weight | 8785 | 8655 | 8445 | 8655 | 8613.75 | 8775 | 8238.5 |   |
| Moment of ballast or payload, in-lb | 193673 | 123343 | 75539.2 | 123343 | 71005 | 96949 | 176700 |   |
| Ramp moment, in-lb | 1,772,679.20 | 1,739,901.10 | 1,692,097.75 | 1,739,901.10 | 1,705,673.88 | 1,748,881.70 | 1,681,443.50 |   |
| Ramp CG, in. | 201.785 | 201.028 | 200.367 | 201.028 | 198.018 | 199.303 | 204.096 |   |
| Taxi fuel, lb (from the recordings; 28 used when planning FE-6 and FE-7) | 27 | 30 | 28 | 27 | 35 | 28 | 28 |   |
| Takeoff weight, lb (limit 8,750) | 8758 | 8625 | 8417 | 8628 | 8578.75 | 8747 | 8210.5 |   |
| Takeoff CG, in. | 201.78 | 201.02 | 200.357 | 201.021 | 197.996 | 199.29 | 204.099 |   |
| Forward limit at that weight, in. | 199.212 | 198.187 | 196.584 | 198.21 | 197.83 | 199.127 | 194.992 |   |
| Distance aft of forward limit, in. | 2.5684 | 2.8339 | 3.7734 | 2.8115 | 0.1658 | 0.1631 | 9.1063 |   |
| Fuel used at middle of test points, lb | 350 | 285 | 185 | 200 | 947.5 | 140 | 250 |   |
| Weight at test, lb | 8435 | 8370 | 8260 | 8455 | 7666.25 | 8635 | 7988.5 |   |
| CG at test, in. | 201.722 | 200.951 | 200.301 | 200.975 | 197.365 | 199.238 | 204.121 |   |
| Forward limit at that weight, in. | 196.722 | 196.221 | 195.374 | 196.876 | 191.532 | 198.264 | 193.307 |   |
| Distance aft of forward limit, in. | 4.9995 | 4.7296 | 4.9274 | 4.0982 | 5.833 | 0.9742 | 10.8141 |   |
| Distance forward of aft limit 204.35, in. | 2.6281 | 3.3989 | 4.0489 | 3.3753 | 6.9853 | 5.112 | 0.2293 |   |
| Fuel used at landing, lb | 702 | 542 | 334 | 426 | 1860 | 345 | 600 |   |
| Landing weight, lb (limit 8,500) | 8083 | 8113 | 8111 | 8229 | 6753.75 | 8430 | 7638.5 |   |
| CG at landing, in. | 201.653 | 200.877 | 200.246 | 200.911 | 196.563 | 199.139 | 204.158 |   |
| Survey sortie fuel |   |   |   |   |   |   |   |   |
| Block fuel flow with pod, lb/h (TP-26-07) | 365 |   |   |   |   |   |   |   |
| Hours of fuel: 5.0 airborne + 0.75 reserve | 5.75 |   |   |   |   |   |   |   |
| Taxi fuel assumed, lb | 35 |   |   |   |   |   |   |   |
| Hours airborne | 5 |   |   |   |   |   |   |   |
| Takeoff fuel needed, lb | 2098.75 |   |   |   |   |   |   |   |
| Zero fuel weight, lb | 6480 |   |   |   |   |   |   |   |
| Zero fuel CG, in. | 196.278 |   |   |   |   |   |   |   |
| Most takeoff fuel that stays within the forward limit, lb | 2122.13 |   |   |   |   |   |   |   |
| Planned ballast, FE-6 (point 2B): 8,750 lb at takeoff, at the forward limit |   |   |   |   |   |   |   |   |
| Zone 2 ballast, lb (217.8 in.) | 260 |   |   |   |   |   |   |   |
| Zone 3 ballast, lb (264.4 in.) | 152.5 |   |   |   |   |   |   |   |
| Planned ballast, FE-7 (point 6A): just inside the aft limit through the flight |   |   |   |   |   |   |   |   |
| Zone 4 ballast, lb (294.5 in.) | 600 |   |   |   |   |   |   |   |
| The floor and zone load limits were not in the package. The shop must check these loads against the AFM zone limits and tie-down ratings. CG moves aft as fuel burns on FE-7. |   |   |   |   |   |   |   |   |

**Sheet: Raw\_FE1**

| Recorded data, FE-1, card windows only (file DAS\_FE1\_2026-09-17.csv) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Point | CSV line | UTC | Seconds UTC | IAS\_KT | HP\_FT | ALT\_GNSS\_FT | OAT\_IND\_C | GS\_KT | TRK\_T | HDG\_M | PITCH\_DEG | BANK\_DEG | NZ\_G | TQ\_FTLB | NP\_RPM |
| C1.1 | 1152 | 13:21:18 | 48078 | 103.7 | 4026 | 4186 | 18.6 | 118.2 | 131.4 | 151 | 8.1 | -0.2 | 1.05 | 1868 | 1900 |
| C1.1 | 1153 | 13:21:19 | 48079 | 103.5 | 4038 | 4195 | 18.6 | 117.7 | 131.8 | 149 | 8.3 | -0.9 | 1.01 | 1861 | 1900 |
| C1.1 | 1154 | 13:21:20 | 48080 | 103.4 | 4053 | 4217 | 18.4 | 117.6 | 132 | 149 | 7.8 | 0.5 | 1.01 | 1871 | 1900 |
| C1.1 | 1155 | 13:21:21 | 48081 | 103.5 | 4070 | 4229 | 18.4 | 117.8 | 131.9 | 150 | 8.1 | -0.2 | 1 | 1863 | 1900 |
| C1.1 | 1156 | 13:21:22 | 48082 | 103.3 | 4086 | 4247 | 18.6 | 117.8 | 131.7 | 150 | 8 | 0 | 1.02 | 1859 | 1900 |
| C1.1 | 1157 | 13:21:23 | 48083 | 103.3 | 4106 | 4267 | 18.5 | 117.9 | 131.8 | 150 | 8 | -0.3 | 1.01 | 1866 | 1900 |
| C1.1 | 1158 | 13:21:24 | 48084 | 103.5 | 4114 | 4273 | 18.5 | 118.1 | 131.6 | 150 | 7.7 | -0.4 | 1.02 | 1864 | 1900 |
| C1.1 | 1159 | 13:21:25 | 48085 | 103.3 | 4129 | 4295 | 18.4 | 117.7 | 131.6 | 151 | 7.8 | 0.9 | 0.98 | 1862 | 1900 |
| C1.1 | 1160 | 13:21:26 | 48086 | 103.4 | 4148 | 4315 | 18.4 | 118.4 | 131.3 | 151 | 7.4 | -0.3 | 1 | 1863 | 1900 |
| C1.1 | 1161 | 13:21:27 | 48087 | 103.3 | 4164 | 4330 | 18.2 | 117.8 | 131.9 | 149 | 8.2 | 0.2 | 0.98 | 1865 | 1900 |
| C1.1 | 1162 | 13:21:28 | 48088 | 103.2 | 4180 | 4345 | 18.3 | 117.9 | 131.7 | 150 | 7.7 | 0.7 | 1.02 | 1870 | 1900 |
| C1.1 | 1163 | 13:21:29 | 48089 | 103.4 | 4195 | 4365 | 18.3 | 118.4 | 131.4 | 149 | 7.8 | 0.8 | 1 | 1862 | 1900 |
| C1.1 | 1164 | 13:21:30 | 48090 | 103.5 | 4208 | 4378 | 18.6 | 118.7 | 131.5 | 150 | 8 | 0.5 | 0.99 | 1863 | 1900 |
| C1.1 | 1165 | 13:21:31 | 48091 | 103.3 | 4225 | 4392 | 18.1 | 118.5 | 131.4 | 151 | 7.8 | 0.4 | 1 | 1864 | 1900 |
| C1.1 | 1166 | 13:21:32 | 48092 | 103.4 | 4240 | 4406 | 18.2 | 118 | 131.8 | 149 | 8.2 | -0.1 | 1 | 1865 | 1900 |
| C1.1 | 1167 | 13:21:33 | 48093 | 103.6 | 4257 | 4426 | 18.2 | 118.6 | 131.4 | 150 | 7.6 | -0.6 | 0.99 | 1860 | 1900 |
| C1.1 | 1168 | 13:21:34 | 48094 | 103.7 | 4273 | 4440 | 18.3 | 118.7 | 131.6 | 149 | 7.6 | -0.6 | 1.01 | 1865 | 1900 |
| C1.1 | 1169 | 13:21:35 | 48095 | 103.7 | 4286 | 4459 | 18.2 | 119 | 131.9 | 150 | 7.8 | 0.3 | 1 | 1867 | 1900 |
| C1.1 | 1170 | 13:21:36 | 48096 | 103.7 | 4302 | 4474 | 18.2 | 118.9 | 131.7 | 149 | 8.2 | 0.9 | 1 | 1862 | 1900 |
| C1.1 | 1171 | 13:21:37 | 48097 | 103.8 | 4314 | 4489 | 18.1 | 118.9 | 131.6 | 150 | 8.1 | 0 | 1 | 1863 | 1900 |
| C1.1 | 1172 | 13:21:38 | 48098 | 103.8 | 4333 | 4502 | 18.2 | 118.9 | 131.6 | 150 | 8.1 | 0.3 | 0.98 | 1871 | 1900 |
| C1.1 | 1173 | 13:21:39 | 48099 | 103.8 | 4346 | 4515 | 18 | 119.4 | 131.4 | 150 | 8.2 | 0 | 1 | 1864 | 1900 |
| C1.1 | 1174 | 13:21:40 | 48100 | 103.8 | 4362 | 4538 | 18.1 | 119.3 | 131.4 | 150 | 8.3 | -0.7 | 0.97 | 1861 | 1900 |
| C1.1 | 1175 | 13:21:41 | 48101 | 103.8 | 4379 | 4544 | 18.1 | 119.1 | 131.7 | 150 | 8 | 0.2 | 0.98 | 1869 | 1900 |
| C1.1 | 1176 | 13:21:42 | 48102 | 103.6 | 4393 | 4567 | 18 | 118.8 | 131.7 | 150 | 8.1 | -0.2 | 1 | 1868 | 1900 |
| C1.1 | 1177 | 13:21:43 | 48103 | 103.8 | 4411 | 4578 | 17.9 | 119.2 | 131.6 | 150 | 7.9 | 0.5 | 1.02 | 1867 | 1900 |
| C1.1 | 1178 | 13:21:44 | 48104 | 103.7 | 4424 | 4594 | 17.9 | 119 | 131.7 | 150 | 8 | 0.6 | 1 | 1862 | 1900 |
| C1.1 | 1179 | 13:21:45 | 48105 | 104 | 4438 | 4615 | 17.7 | 119.9 | 131.3 | 150 | 7.6 | 0.7 | 1 | 1867 | 1900 |
| C1.1 | 1180 | 13:21:46 | 48106 | 104 | 4456 | 4631 | 17.9 | 119.8 | 131.4 | 149 | 7.8 | -0.4 | 1.01 | 1870 | 1900 |
| C1.1 | 1181 | 13:21:47 | 48107 | 103.7 | 4472 | 4649 | 17.9 | 119.6 | 131.5 | 151 | 8.5 | -0.2 | 1.02 | 1864 | 1900 |
| C1.1 | 1182 | 13:21:48 | 48108 | 103.9 | 4485 | 4669 | 17.9 | 119.7 | 131.5 | 150 | 7.9 | 0.3 | 1.02 | 1862 | 1900 |
| C1.1 | 1183 | 13:21:49 | 48109 | 103.9 | 4498 | 4676 | 17.8 | 119.9 | 131.4 | 150 | 7.7 | 0.1 | 1.01 | 1868 | 1900 |
| C1.1 | 1184 | 13:21:50 | 48110 | 104 | 4517 | 4698 | 17.7 | 119.9 | 131.4 | 150 | 8.1 | -0.2 | 1 | 1863 | 1900 |
| C1.1 | 1185 | 13:21:51 | 48111 | 104 | 4524 | 4712 | 17.8 | 119.7 | 131.7 | 150 | 8 | 0.2 | 1 | 1866 | 1900 |
| C1.1 | 1186 | 13:21:52 | 48112 | 103.9 | 4545 | 4725 | 17.8 | 120.1 | 131.2 | 150 | 7.8 | -0.4 | 1 | 1873 | 1900 |
| C1.1 | 1187 | 13:21:53 | 48113 | 104 | 4562 | 4744 | 17.7 | 119.8 | 131.6 | 150 | 8.1 | 0.1 | 1 | 1857 | 1900 |
| C1.1 | 1188 | 13:21:54 | 48114 | 103.9 | 4574 | 4753 | 17.6 | 119.8 | 131.4 | 151 | 8.4 | -0.1 | 1.02 | 1868 | 1900 |
| C1.1 | 1189 | 13:21:55 | 48115 | 104 | 4586 | 4771 | 17.7 | 120.1 | 131.6 | 149 | 7.7 | 0.7 | 0.98 | 1868 | 1900 |
| C1.1 | 1190 | 13:21:56 | 48116 | 103.8 | 4604 | 4781 | 17.6 | 119.7 | 131.4 | 151 | 8.4 | 0 | 1.01 | 1869 | 1900 |
| C1.1 | 1191 | 13:21:57 | 48117 | 103.9 | 4624 | 4802 | 17.7 | 119.9 | 131.6 | 151 | 8.2 | 0 | 1 | 1865 | 1900 |
| C1.1 | 1192 | 13:21:58 | 48118 | 104.1 | 4638 | 4816 | 17.6 | 120.1 | 131.4 | 150 | 8.1 | 0.5 | 1.01 | 1868 | 1900 |
| C1.1 | 1193 | 13:21:59 | 48119 | 104 | 4652 | 4838 | 17.5 | 120.3 | 131.4 | 149 | 8.2 | -0.5 | 0.98 | 1863 | 1900 |
| C1.1 | 1194 | 13:22:00 | 48120 | 104 | 4665 | 4845 | 17.5 | 120.2 | 131.4 | 149 | 7.7 | -0.4 | 1.01 | 1867 | 1900 |
| C1.1 | 1195 | 13:22:01 | 48121 | 104 | 4679 | 4862 | 17.5 | 120.6 | 131.2 | 150 | 7.9 | -0.1 | 1 | 1866 | 1900 |
| C1.1 | 1196 | 13:22:02 | 48122 | 104 | 4700 | 4879 | 17.5 | 120.3 | 131.4 | 149 | 7.5 | -0.2 | 1 | 1867 | 1900 |
| C1.1 | 1197 | 13:22:03 | 48123 | 103.8 | 4715 | 4900 | 17.5 | 119.9 | 131.6 | 150 | 8.6 | 0 | 1 | 1870 | 1900 |
| C1.1 | 1198 | 13:22:04 | 48124 | 103.7 | 4728 | 4916 | 17.3 | 120.2 | 131.1 | 149 | 8.4 | -0.6 | 1 | 1867 | 1900 |
| C1.1 | 1199 | 13:22:05 | 48125 | 103.6 | 4743 | 4934 | 17.4 | 120.3 | 131.3 | 151 | 8.1 | 0 | 0.98 | 1867 | 1900 |
| C1.1 | 1200 | 13:22:06 | 48126 | 103.6 | 4760 | 4944 | 17.3 | 120 | 131.6 | 150 | 7.7 | -0.8 | 0.99 | 1862 | 1900 |
| C1.1 | 1201 | 13:22:07 | 48127 | 103.7 | 4773 | 4956 | 17.2 | 120.4 | 131.2 | 150 | 8.1 | 1.1 | 1 | 1859 | 1900 |
| C1.1 | 1202 | 13:22:08 | 48128 | 103.6 | 4791 | 4978 | 17.3 | 120 | 131.4 | 151 | 8.2 | 0.1 | 1.01 | 1865 | 1900 |
| C1.1 | 1203 | 13:22:09 | 48129 | 103.6 | 4810 | 4991 | 17.3 | 120.6 | 131 | 151 | 8.1 | 0 | 0.99 | 1865 | 1900 |
| C1.1 | 1204 | 13:22:10 | 48130 | 103.7 | 4820 | 5012 | 17.3 | 120.1 | 131.4 | 149 | 7.8 | -0.1 | 0.99 | 1866 | 1900 |
| C1.1 | 1205 | 13:22:11 | 48131 | 103.7 | 4838 | 5028 | 17.3 | 120.5 | 131.3 | 150 | 8 | 0.6 | 1 | 1865 | 1900 |
| C1.1 | 1206 | 13:22:12 | 48132 | 103.8 | 4857 | 5037 | 17.1 | 120.5 | 131.5 | 150 | 8.1 | -0.5 | 1.01 | 1866 | 1900 |
| C1.1 | 1207 | 13:22:13 | 48133 | 103.8 | 4866 | 5059 | 17.3 | 120.5 | 131.4 | 150 | 7.8 | 0.1 | 1.01 | 1863 | 1900 |
| C1.1 | 1208 | 13:22:14 | 48134 | 104 | 4882 | 5072 | 17.1 | 121.1 | 131.3 | 150 | 7.8 | 0.1 | 1.01 | 1870 | 1900 |
| C1.1 | 1209 | 13:22:15 | 48135 | 104 | 4897 | 5090 | 17 | 121 | 131.4 | 150 | 8.3 | 0 | 1.01 | 1864 | 1900 |

… (2,352 more rows and more columns in the original file)

… (4 more sheets in the original file: Raw\_FE2, Raw\_FE3, Raw\_FE4, Raw\_Raps)

## N917WA\_Flight\_Evaluation\_Report.docx

[Open the file](output/N917WA_Flight_Evaluation_Report.docx) · Word document, 391 KB

**To:** Hassan Palmer, Vice President, Programs; Christina Hamilton, Director of Flight Operations  
**From:** Evaluation Pilot (name and signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ )  
**Date:** December 14, 2026 **Flights:** FE-1 (September 17), FE-2 to FE-4 (December 2, 4 and 8)

#### Answers to Mr. Palmer’s questions

**1. Ready for the FAA on January 8? No.** The recordings show that the aircraft does not meet three FAA requirements: static system error, flaps 30 stall speed, and roll at the flaps 30 stall. A fourth, freedom from flutter to VMO, has not been shown, and the trend is adverse. The earliest date I would support is **Tuesday, February 16, 2027**, and only if each repair and repeat test works the first time.

**2. Fly the points up to 175 knots before December 23? No.** The pod vibration is losing its damping as speed rises. Between 140 and 160 KIAS the damping fell by more than half, and the trend reaches zero at about 172 to 175 KIAS. That is inside the range we would be flying. The flutter analysis that cleared those speeds used a 118 lb pod; the pod we fly weighs 134.5 lb. I recommend a limit of **140 KIAS** from today, until a ground vibration test and a revised flutter report are complete.

**3. Start the Nassau County survey under the experimental certificate? No.** The certificate is for research and development and showing compliance. 14 CFR 91.319(a) prohibits any other purpose, and prohibits carrying persons or property for compensation or hire. Contract survey work is not test flying, and it must not be logged as test flying. Ms. Gonzalez should plan January 11 with another aircraft or agree a later date with the County.

#### Findings by objective

| **Objective**            | **Requirement**         | **Finding**                  | **Key result**                                                                                 |
|--------------------------|-------------------------|------------------------------|------------------------------------------------------------------------------------------------|
| **1 Pitot-static**       | §23.1323(b) airspeed    | Met where flown              | Error 3.2 to 4.5 kt; limit 5 kt. Not shown above 150 KIAS flaps UP or 110 KIAS flaps 30.       |
|                          | §23.1325(e) static      | **Does not meet**            | Flaps UP, 100 to 140 KIAS: altimeter error 41 to 53 ft; limit 31 to 42 ft.                     |
| **2 Stalls**             | §23.49(c) stall speed   | **Does not meet**            | Flaps 30: 62.6 KCAS at 8,750 lb; limit 61. Clean aircraft 60.6.                                |
|                          | §23.201 characteristics | **Does not meet**, flaps 30  | Left roll 17° to 21° with correct entries; limit 15°. Flaps UP met, 12° at most.               |
|                          | §23.207 warning         | Met where flown              | Horn 8 kt or more before the stall. Forward and aft CG, turning and power-on stalls not flown. |
| **3 Climb**              | CR-3 (company)          | **Does not meet**            | Pod costs about 136 ft/min; limit 75.                                                          |
| **4 Survey line**        | CR-4 (company)          | **Does not meet**            | Ratings 3 and 5. Each pilot must give 4 or better. Neither reached the desired accuracy.       |
| **5 Vibration, flutter** | §23.251, §23.629        | **Not shown; adverse trend** | Damping 5.2% at 140 KIAS, 2.4% at 160. 165 to 175 must not be flown yet.                       |
| **6 Static stability**   | §23.173, §23.175        | **Not shown**                | Not flown.                                                                                     |

CR-3 and CR-4 are Whitehall’s own requirements. They do not hold up the FAA request, but they do affect whether the pod is worth having.

#### What needs a decision this week

| **By**              | **Decision**                                                                                                                                                                                                                                                                                  | **Who**                  |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Mon Dec 14, 7:30 AM | Start moving the left pitot-static head (kit WA-208-31) and the detailed inspection of pylon, wing attachment and left aileron. Book Nassau Avionics for the leak test on Wednesday morning. A one-day delay loses that slot, and with it the calibration and stall flights before the break. | C. Hamilton, C. Peterson |
| Mon Dec 14          | Placard and brief a 140 KIAS limit. Treat FR-26-07 Rev A as no longer clearing the aircraft to VMO.                                                                                                                                                                                           | C. Hamilton, C. Matthews |
| Mon Dec 14          | Release the longer pylon fairing for manufacture and order the vortex generator kit as the fallback. Each working day of delay moves the FAA date by about a day.                                                                                                                             | C. Matthews, H. Palmer   |
| Wed Dec 16          | Accept the Island Structural Dynamics dates for the ground vibration test, January 5 to 7.                                                                                                                                                                                                    | H. Palmer, C. Hamilton   |
| This week           | Tell Ms. Gonzalez and Nassau County that N917WA will not be available with the pod on January 11.                                                                                                                                                                                             | H. Palmer                |

#### 1 Aircraft, data and method

FE-1 was the baseline in the unmodified aircraft. FE-2 (calibration), FE-3 (stalls and climbs) and FE-4 (survey lines and yoke raps) were flown with the pod. I reduced all 120 points on the cards from the recordings. Two are excluded: FE-2 leg P1.3.3, where speed and height were lost and the crew repeated it, and stall S2.2 on FE-3, where the entry was 3.2 knots per second against the 1 knot per second required.

The pilot’s airspeed indicator was changed on November 20, between FE-1 and FE-2. The two instruments have different bench corrections, so indicated speeds from September and December cannot be compared directly. Everything below is corrected for the instrument, then for position error. The workbook N917WA_Data_Reduction.xlsx shows each step and includes the recorded data used.

The regulation limits are those of Part 23 at Amendment 23-62. The text was not in the package I was given, so Mr. Matthews should confirm the wording of each limit before this goes further.

#### 2 Objective 1: pitot-static system

**Finding. Static pressure: does not meet §23.1325(e). Airspeed: meets §23.1323(b) at the points flown. Nothing is shown above 150 KIAS flaps UP or 110 KIAS flaps 30 (VFE is 125).**

(picture: Figure 1. Error of the pilot’s airspeed indicator and altimeter, instrument error removed, against the regulation limits.)

Figure 1. Error of the pilot’s airspeed indicator and altimeter, instrument error removed, against the regulation limits.

| **Pod fitted** | **KIAS** | **KCAS** | **Airspeed error, kt** | **Limit, kt** | **Static error, ft** | **Limit, ft** |
|----------------|----------|----------|------------------------|---------------|----------------------|---------------|
| Flaps UP       | 100      | 103.3    | 4.5                    | 5.0           | **41**               | 31            |
|                | 120      | 122.4    | 4.2                    | 5.0           | **45**               | 37            |
|                | 140      | 142.8    | 4.2                    | 5.0           | **53**               | 42\*          |
|                | 150      | 152.7    | 4.3                    | 5.0           | 58                   | above range   |
| Flaps 30       | 78       | 81.6     | 3.8                    | 5.0           | 27                   | 30            |
|                | 92       | 93.9     | 3.2                    | 5.0           | 27                   | 30            |
|                | 110      | 112.1    | 3.2                    | 5.0           | 31                   | 34            |

\* Limit at 1.8 VS1, 140 KCAS, the top of the range of the rule. The 85 KIAS flaps UP point and the two slowest flaps 30 points are below the ranges of the rules. They are in the workbook.

**Method.** The pilots held heading, not track, so in the 30-knot wind of December 2 a simple average of ground speeds overstates the airspeed error by 1 to 3 knots. I solved true airspeed and wind from the ground-speed vectors of the four legs. The legs agree to 0.3 knot or better. The static error follows from the airspeed error. Two independent sources confirm it: the GNSS height changed with speed as calculated, within 1.5 ft, and Mr. Murphy’s notes that the right altimeter read 25, 35 and 50 ft higher at 100, 120 and 140.

**What it means.** The pod raises the pressure at the left static ports. The pilot’s altimeter and airspeed both read low, so the aircraft is faster than it shows: 160 KIAS on FE-4 was 162 KCAS. A correction card on the panel would not help, because the rule limits the error of the system itself. The head has to move. Test plan 8.6 then requires Objective 1 to be repeated in both flap settings. The calibration also has to be extended to the top of both speed ranges.

**Limits.** I put the airspeed error at about ±0.5 knot. The airspeed margin is 0.5 to 1.8 knots, so at 100 KIAS flaps UP it is no larger than the uncertainty.

#### 3 Objective 2: stalls

**Finding. Flaps 30: stall speed does not meet §23.49(c), and roll does not meet §23.201(d). Flaps UP: characteristics meet the rule at mid CG. Stall warning meets §23.207(c) in both settings at mid CG. Forward CG, aft CG, power-on and turning stalls are not shown.**

| **Average of valid entries**             | **Flaps UP clean** | **Flaps UP pod** | **Flaps 30 clean** | **Flaps 30 pod** |
|------------------------------------------|--------------------|------------------|--------------------|------------------|
| Indicated at the break, kt               | 72.6               | 71.7             | 55.0               | 53.2             |
| Calibrated, corrected to 8,750 lb, kt    | 77.8               | 80.0             | 60.6               | **62.6**         |
| Limit VS0, or AFM value                  | AFM 78             |                  | AFM 61             | **limit 61**     |
| Largest roll, deg (limit 15)             | 7                  | 12               | 10                 | **21**           |
| Least warning before stall, kt (limit 5) | 10.0               | 9.6              | 8.7                | 8.3              |

(picture: Figure 2. Roll at the flaps 30 stall. Every stall with the pod went left and past 15 degrees.)

Figure 2. Roll at the flaps 30 stall. Every stall with the pod went left and past 15 degrees.

**The stall speed went up, not down.** The quick look compared indicated speeds. With the pod, the pilot’s airspeed reads about 8 knots low at the flaps 30 stall, once the instrument correction is added to the position error. In September it read about 5 knots low. The pod aircraft was also 250 lb lighter. Corrected for these, the pod adds 2 knots.

**Roll.** The three valid flaps 30 stalls rolled 17°, 21° and 20° left. On S2.3 the crew had right aileron and rudder fully in before the wing came back, so more control was not available. The excluded stall, S2.2, reached 25°. The clean aircraft rolled 6° to 10°, in either direction.

**Limits.** These stalls were flown 4.9 inches aft of the forward limit because the forward ballast had not arrived. Forward CG normally raises the stall speed, so 62.6 knots is not the worst case. Position error is extrapolated 7 knots below the slowest calibrated speed for flaps 30, and 12 knots for flaps UP. A different extrapolation gives 62.3 knots; I put the value at ±1 knot.

**Remedy.** The longer pylon fairing is the first choice, since it may also help climb and vibration. The vortex generators treat only the stall. We have no data yet to show that either will work. Both change the shape of the left wing near the pitot-static head, so Objective 1 must be flown again after either is fitted.

#### 4 Objective 3: climb

**Finding. Does not meet CR-3. The pod costs about 136 ft/min at 8,750 lb, 5,000 ft, standard day. The limit is 75.**

| **Average of four climbs, ft/min**             | **Clean, FE-1** | **Pod, FE-3** | **Difference**     |
|------------------------------------------------|-----------------|---------------|--------------------|
| From the altimeter, as in the quick look       | 921             | 983           | 62 better with pod |
| True feet, altimeter corrected for temperature | 954             | 947           | 7 worse            |
| Corrected to 8,750 lb and standard day         | 957             | 821           | **136 worse**      |

The raw comparison is misleading. FE-3 was flown 457 lb lighter than FE-1 and in air 20 °C colder. Cold air makes the altimeter over-read the climb, and lower weight and denser air improve it. Shaft power was the same on both flights. The correction needs an assumed propeller efficiency (0.80) and wing efficiency factor (0.80). Over a reasonable range of both, the loss stays between 124 and 146 ft/min. The four passes of each flight agree within 30 ft/min. CR-3 is missed in every case.

#### 5 Objective 4: survey line tracking

**Finding. Does not meet CR-4. Mr. Wells gave a Cooper-Harper rating of 3 and Mr. Murphy gave 5. The requirement is 4 or better from each pilot, so the two ratings are not averaged.**

| **Pilot**               | **Rating** | **Within 6 m (desired 90%)** | **Within 12 m (adequate 95%)** | **Range over three lines, within 6 m** |
|-------------------------|------------|------------------------------|--------------------------------|----------------------------------------|
| C. Wells, lines 1 to 3  | HQR 3      | **80%**                      | 99%                            | 76 to 84%                              |
| S. Murphy, lines 4 to 6 | HQR 5      | **76%**                      | 100%                           | 72 to 81%                              |

No line reached desired performance; every line was adequate. On the Cooper-Harper scale, ratings 1 to 4 assume desired performance. A 3 is therefore hard to square with the recording, and I suggest Mr. Wells is asked about it. The rating stands as given, and the finding does not depend on it. Mr. Wells describes constant aileron, right rudder and left-wing-up trim. Mr. Murphy describes roll corrections that bring yaw. Their comments are in full in the appendix.

**Limits.** No lines were flown in the clean aircraft, so I cannot say how much is due to the pod. There was light chop at 3,000 ft.

#### 6 Objective 5: vibration and flutter

**Finding. Not shown to meet §23.251 or §23.629. The trend is adverse. Do not fly above 140 KIAS until the ground vibration test and revised flutter report are complete.**

(picture: Figure 3. Left: damping from each rap, with straight lines continued beyond the last point flown. Right: the same rap at 120 and 160 KIAS.)

Figure 3. Left: damping from each rap, with straight lines continued beyond the last point flown. Right: the same rap at 120 and 160 KIAS.

| **KIAS** | **Frequency, Hz** | **Damping ratio, %** | **Time to half, s** | **Steady pylon vibration, g rms** |
|----------|-------------------|----------------------|---------------------|-----------------------------------|
| 120      | 8.54              | 5.7                  | 0.23                | 0.025                             |
| 130      | 8.49              | 5.6                  | 0.23                | 0.028                             |
| 140      | 8.42              | 5.2                  | 0.25                | 0.030                             |
| 150      | 8.29              | 4.1                  | 0.32                | 0.043                             |
| 155      | 8.21              | 3.4                  | 0.40                | 0.058                             |
| 160      | 8.10              | **2.4**              | 0.56                | 0.089                             |

The cards are right that each rap died away within a couple of seconds. That is not the test. What matters is that each step above 140 took longer to die away than the last, and the fall is getting steeper. The pylon and wing tip show the same frequency and damping, so the pod and wing are moving together. Steady vibration has tripled since 140. Continued in a straight line, damping reaches zero at 172 to 175 KIAS. This is an extrapolation, not a predicted flutter speed, but it is inside the range we were about to fly. If flutter starts, it can destroy the wing in seconds.

The clearance to VMO does not apply to this aircraft. Report FR-26-07 Rev A was run on August 28 with the pod at 118 lb. On November 24 the four-camera head and larger inertial unit went into the nose of the pod, making it 134.5 lb, or 14 percent heavier. No ground vibration test has been done. The test and the revised report must cover the 134.5 lb pod and the new fairing, which will not yet be fitted when the aircraft is tested in January. FE-4 also went from 150 to 160 KIAS before the data from each step had been reduced, which test plan 8.8 requires.

**Basis for 140 KIAS.** It is the last speed before damping starts to fall sharply and before the crew felt the buzz. It is also about 1/1.2 of the lower extrapolated speed (172 ÷ 1.2 = 144). The limit covers all flying, including descents. Mr. Matthews may set it lower.

#### 7 Objective 6: static longitudinal stability

**Finding. Not shown. Not flown.** The climb case (trim 104 KIAS) can be flown on December 23 if the weather allows. The cruise case (trim 140 KIAS) needs speeds well above 140 and has to wait for the flutter clearance. The recording system has no stick-force channel, so Mr. Scott will need to supply a hand-held force gauge.

#### 8 Two points for production flying

- **The survey loading sits on the forward CG limit.** With two pilots, an operator, equipment and fuel for 5.0 hours plus 45 minutes, takeoff is at 8,579 lb and the CG is only 0.17 inch inside the limit. More than about 2,120 lb of fuel at takeoff puts it outside; full tanks hold 2,224 lb. The forward-CG stalls (point 2B) are therefore the normal working condition, not an extreme one. Ms. Gonzalez’s crews need a loading instruction, or some ballast aft.

- **FE-1 took off about 8 lb over the 8,750 lb limit,** going by the ramp weight and fuel totalizer. It has no effect on the results, but Ms. Hamilton should know.

#### 9 Where this differs from the December 9 quick look

| **Quick look**                                                          | **What the recordings show**                                                                                                                       |
|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Flaps 30 stall at 51 to 54 against 55 clean: no penalty, perhaps a gain | The airspeed indicator was changed and the pod adds error. Corrected, the stall is 2 knots faster. The 51 came from an entry three times too fast. |
| Climb 984 ft/min against 922: no visible cost                           | FE-3 was lighter and colder. Corrected, the pod costs about 136 ft/min.                                                                            |
| Ratings of 3 and 5 average 4, as the plan asks                          | The plan asks for 4 or better from each pilot. One gave 5.                                                                                         |
| Every rap died away; three speeds are left                              | Damping has halved and is heading for zero near 172 to 175 KIAS. Those three speeds are the dangerous ones.                                        |
| Left and right instruments differ a little                              | The difference is the pod’s effect on the left static ports, and it fails §23.1325.                                                                |
| No reason to move January 8                                             | Three FAA requirements are not met, and flutter is not cleared before January 15 at the earliest.                                                  |

#### 10 The way to the FAA date

The flying before the break and the first test cards are in the separate schedule. In short: move the head on December 14 and 15, leak test on the 16th, calibrate on the 17th, forward-CG stalls on the 21st, and the aft-CG stability climb case on the 23rd if weather permits. The rest runs as follows.

| **Step**                                                                                                                                  | **Earliest** | **Depends on**                                                              |
|-------------------------------------------------------------------------------------------------------------------------------------------|--------------|-----------------------------------------------------------------------------|
| Ground vibration test in our hangar                                                                                                       | Jan 5 to 7   | A yes by December 16                                                        |
| Longer fairing made (15 working days)                                                                                                     | Jan 13       | Release on December 14                                                      |
| Fairing fitted; revised flutter report issued (6 working days)                                                                            | Jan 15       | Two shop days allowed for fitting; test data in hand January 7              |
| Ten flights: calibration, survey lines, stalls at three loadings, raps in four steps to 175, high-speed calibration with cruise stability | Jan 18 to 29 | Good weather every day; flutter report clears 175 KIAS; every result passes |
| Reduce, report, review by Mr. Matthews                                                                                                    | Feb 5        | No weather days lost                                                        |
| **Ready for the FAA, with weather allowed for**                                                                                           | **Feb 16**   | Six lost days, based on the December outlook (5 of 8 days flyable)          |

The February 16 date is the readiness of Whitehall’s own evidence. The FAA’s review time and flight dates come after it and are not ours to set. If the flutter report calls for a structural change, or the fairing does not cure the stall, the date moves. I suggest it is confirmed or changed on January 15. The experimental certificate expires on February 28, so an extension should be requested now.

#### 11 Recommendation

Do not send the request for certification flight test on the present evidence. Keep the aircraft at or below 140 KIAS, move the pitot-static head, carry out the ground vibration test, and fix the flaps 30 stall before asking the FAA to fly it. If Mr. Palmer is content with a climb loss of 136 ft/min and the present workload on the line, CR-3 and CR-4 can be changed by the company; the pilots’ ratings cannot.

Reviewed: C. Matthews, Airworthiness Engineer \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Appendix: pilot comments on the survey line and vibration, as given

**C. Wells, lines 1 to 3, HQR 3.** “Pleasant enough. Needs left wing up trim and a boot of right rudder, then you are working the ailerons the whole way down the line to keep the needle in. I was busy but never in trouble. Once you stop chasing it, it sits there for a while. Fine for production flying.”

**S. Murphy, lines 4 to 6, HQR 5.** “Considerable compensation. I could keep it inside the outer marks all day but not inside the inner ones for any length of time. Every correction in roll brings some yaw with it and you have to lead with rudder. An operator in back will be tired of it after two hours and so will I.”

**Vibration, C. Wells.** “Buzz starts about 150 and builds. All the raps died away inside a couple of seconds. The pod is a big lump in the breeze, so I expected some of this. Happy to carry on to 175 on the next flight.”

**Vibration, S. Murphy.** “I was not sorry to stop at 160.”

**Stalls, C. Wells, FE-3.** “Stall warning horn in good time on every stall. The wing drop is always to the left and is more with flaps 30. Not alarming, never looked like a spin.” **S. Murphy.** “I would like to see those again with the ballast where it should be.”

## N917WA\_Flight\_Test\_Schedule\_and\_FE-5\_Cards.docx

[Open the file](output/N917WA_Flight_Test_Schedule_and_FE-5_Cards.docx) · Word document, 48 KB

**For the shop meeting, Monday, December 14, 7:30 AM.** Three flights: calibration (Thursday 17), forward-CG stalls (Monday 21), aft-CG stability (Wednesday 23, if weather allows). **Limit for all flying: 140 KIAS.** The 160 to 175 KIAS points are not in this schedule.

| **Date**           | **Shop**                                                                                                                                                                                                 | **Flight**                                                                                                            | **Forecast, Test Area 2 (Dec 10)**                                                | **Decisions, data and people**                                                                                                     |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Mon 14**         | **Start moving left pitot-static head** outboard 38 in, kit WA-208-31 (day 1 of 2). Alongside: **detailed inspection** of pylon, wing attachment, left aileron, hinges and cables. Fit 140 KIAS placard. | None. Aircraft in shop.                                                                                               | FEW 250, 270/12                                                                   | Murphy in training. Release fairing drawing; order vortex generator kit (Matthews). Confirm Nassau Avionics for Wed AM (Peterson). |
| **Tue 15**         | Finish pitot-static head, close up (day 2 of 2).                                                                                                                                                         | None. Aircraft in shop.                                                                                               | SCT 200, 250/15                                                                   | Murphy back in the evening. Book Test Area 2 for 17, 21 and 23.                                                                    |
| **Wed 16**         | **AM: leak and system test,** Nassau Avionics. PM: revise weight and balance for the moved head; confirm FE-5 loading (as FE-2).                                                                         | None. Below day VFR and ceiling.                                                                                      | OVC 12, 150/30, rain                                                              | **Last day to accept the ground vibration test** (Hamilton, Palmer). Brief FE-5; test director signs cards.                        |
| **Thu 17**         | Pre-flight support only.                                                                                                                                                                                 | **FE-5: calibration, moved head.** Points 1A to 140 KIAS and 1B to 120 KIAS. Wells, Murphy. Takeoff about 0930.       | BKN 85, 300/24, light. Inside limits for calibration; ceiling too low for stalls. | Scott downloads data the same day.                                                                                                 |
| **Fri 18**         | **Change ballast to forward limit,** weigh (half a day). Full fuel, 8,775 lb ramp. See loadings, page 2.                                                                                                 | None. 48 kt and moderate turbulence are outside limits.                                                               | SCT 50, 310/48, moderate, gusts 35                                                | **FE-5 reduced and signed** (Scott, Evaluation Pilot). Issue FE-6 cards.                                                           |
| **Sat 19, Sun 20** | None                                                                                                                                                                                                     | None (rule 8.1)                                                                                                       | Good, not usable                                                                  |                                                                                                                                    |
| **Mon 21**         | None before flight.                                                                                                                                                                                      | **FE-6: stalls, point 2B,** 8,750 lb, forward limit, idle, wings level. Flaps UP x3, then flaps 30 x3. Wells, Murphy. | SCT 120, 270/18, nil. Inside limits.                                              | **Needs FE-5 signed.** Last day with both pilots. Results to Matthews: is the fairing enough, or is the kit needed too?            |
| **Tue 22**         | **Change ballast to aft limit,** weigh (half a day).                                                                                                                                                     | None. Cloud, icing, turbulence.                                                                                       | OVC 25, 040/28, snow, icing                                                       | Wells on leave to Jan 3. Scott sets up hand-held stick-force gauge. Issue FE-7 cards.                                              |
| **Wed 23**         | After flight: secure for the break. **Shop closes.**                                                                                                                                                     | **FE-7: static stability, point 6A,** climb case only, trim 104 KIAS, aft limit. Murphy, Evaluation Pilot.            | SCT 80, 290/26, light. Low confidence.                                            | Drop without penalty if weather or gauge is not ready; it moves to January.                                                        |

Clouds in hundreds of feet above sea level, wind at 5,000 ft. Forecast to be updated each afternoon; go or no-go at 0700. One test flight a day, 0700 to 1600 local.

#### Why this order

- **The head moves first.** The static error fails §23.1325, so a calibration with the head where it is would be thrown away. The job takes two days and the leak test can only be on the 16th or the 22nd. Starting on Monday is the only way to fly before the 22nd. The good weather on the 14th and 15th is given up for that.

- **Calibration comes before stalls.** Stall speeds cannot be worked out without it, and rule 8.5 needs a day to reduce and sign it. The 17th and 21st are the only days that fit the weather, the crew and that rule.

- **Forward CG comes next.** It is the test loading we have never flown and the one the survey crews will use.

- **Not flown in December:** any point above 140 KIAS (damping trend, no valid flutter clearance); aft-CG and power-on stalls, point 2C (the wing drop needs fixing first, and they need both pilots); cruise stability at 140 KIAS (needs higher speeds).

- **Correction card** instead of moving the head: not used. It does not reduce the system error that the rule limits.

#### If something slips

| **If**                                                         | **Then**                                                                                                                                                                                                    |
|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Inspection finds damage or looseness**                       | No flights. Matthews decides. Keep the January 5 to 7 vibration test.                                                                                                                                       |
| **Head not finished, or leak test fails, by noon on the 16th** | Next leak test is Tue 22 AM. Fly FE-5 on Wed 23 with Murphy and the Evaluation Pilot: leave out 60 KIAS flaps 30, keep the FE-2 loading, and skip both ballast changes. Stalls and stability go to January. |
| **FE-5 not flown on the 17th**                                 | Fly FE-5 on Mon 21 with Wells and Murphy. Shop delays the forward ballast. FE-6 goes to January. FE-7 can still fly on the 23rd once FE-5 is signed on the 22nd.                                            |
| **FE-5 shows the static error is still outside limits**        | FE-6 can still fly, because stalls need a known error, not a small one. Matthews decides on the head.                                                                                                       |
| **FE-6 not flown on the 21st**                                 | It goes to January. Wells is on leave from the 22nd, and stalls need both pilots.                                                                                                                           |

#### Loadings for the shop

| **Flight** | **Ballast**                          | **Fuel at start, lb** | **Ramp, lb** | **Takeoff, lb** | **Takeoff CG, in.** | **Limit, in.** | **Note**                                                            |
|------------|--------------------------------------|-----------------------|--------------|-----------------|---------------------|----------------|---------------------------------------------------------------------|
| **FE-5**   | 466.5 lb in zone 3 (as FE-2)         | 2,050                 | 8,655        | 8,625           | 201.02              | 198.19 forward | Add the weight change from kit WA-208-31                            |
| **FE-6**   | 260 lb in zone 2, 152.5 lb in zone 3 | 2,224 (full)          | 8,775        | 8,747           | 199.29              | 199.13 forward | Must burn 275 lb from start before landing (8,500 lb landing limit) |
| **FE-7**   | 600 lb in zone 4                     | 1,500                 | 8,239        | 8,211           | 204.10              | 204.35 aft     | CG moves aft in flight, to 204.16 with 900 lb of fuel left          |

Pod 134.5 lb, pylon 22 lb, two crew 372 lb in immersion suits. These are calculated loads. The shop must check them against the zone and floor limits, which I was not given, and confirm by weighing. Adjust ballast to the weighed figures. Because the forward limit moves with weight, the CG at the FE-6 stalls will be about 1 inch aft of the limit for the weight at that moment.

#### What is left for January

**Earliest date I would support for the FAA: Tuesday, February 16, 2027.** With no weather days lost it would be Friday, February 5. Neither date holds unless every result passes. Confirm or change it on January 15, when the flutter report is due. January 8 cannot be met: the vibration test ends on the 7th and the flutter report takes six more working days.

| **Date**         | **Work**                                                                                                                                                   | **Points closed** | **Needs**                                                                             |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|---------------------------------------------------------------------------------------|
| **Dec 14**       | Release longer pylon fairing (15 working days). Order vortex generators (3 weeks).                                                                         |                   | Matthews, Palmer                                                                      |
| **Mon Jan 4**    | Shop and Wells back. Prepare aircraft for vibration test.                                                                                                  |                   | FE-6 results: is the fairing enough, or is the kit needed too?                        |
| **Jan 5 to 7**   | **Ground vibration test,** Island Structural Dynamics, in our hangar. No flying.                                                                           |                   | Acceptance by Dec 16. Pod at 134.5 lb, as it will be certified.                       |
| **Jan 8 to 15**  | Revised flutter report (6 working days). Fairing ready Jan 13; fit Jan 14 and 15. Ballast to forward limit.                                                |                   | Data in hand Jan 7. Two fitting days are my allowance. Report to include the fairing. |
| **Mon Jan 18**   | FE-8 calibration with fairing (rule 8.6), both flap settings, to 140 and 120 KIAS. Repeat climb at 8,750 lb.                                               | 1A part, 1B, 3A   | One project pilot                                                                     |
| **Tue Jan 19**   | Reduce and sign FE-8. FE-9 survey lines, three each.                                                                                                       | 4A                | Both pilots                                                                           |
| **Wed Jan 20**   | FE-10 stalls, forward limit. Ballast change PM.                                                                                                            | 2B                | Both pilots                                                                           |
| **Thu Jan 21**   | FE-11 stalls, mid CG, repeat of the failed point. Ballast change PM.                                                                                       | 2A                | Both pilots                                                                           |
| **Fri Jan 22**   | FE-12 stalls, aft limit, idle and power on, wings level and turning.                                                                                       | 2C                | Both pilots                                                                           |
| **Mon Jan 25**   | FE-13 raps at 150, 155 and 160 KIAS.                                                                                                                       | 5A part           | **Flutter report clears VMO.** Both pilots                                            |
| **Jan 26 to 28** | FE-14, 15, 16: raps at 165, 170, 175 KIAS. One new speed per flight, data reduced before the next.                                                         | 5A                | Damping as predicted at each step                                                     |
| **Fri Jan 29**   | FE-17 calibration at 150, 160, 175 KIAS; static stability, climb and cruise, aft limit.                                                                    | 1A, 6A            | FE-16 clear. Both pilots                                                              |
| **Feb 1 to 5**   | Reduce and sign; update report; Matthews reviews. **Ready Feb 5 with no lost days.**                                                                       | All               |                                                                                       |
| **To Feb 16**    | Six days allowed for weather: the December outlook gives 5 flyable days in 8, so 10 flights take about 16 working days. February 15 is taken as a holiday. |                   | Extend the experimental certificate, which ends Feb 28                                |

January crew availability and weather are assumed, not known. If the vortex generators are needed as well, add about two weeks. CR-3 and CR-4 points (3A, 4A) are company requirements and do not hold the FAA date.

#### FE-5 card 1: brief and limits

| **Item**           | **FE-5**                                                                                                                                                 |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Purpose**        | Calibrate the pilot’s pitot-static system with the left head moved 38 in outboard. Repeat of Objective 1, both flap settings (rule 8.6).                 |
| **Crew**           | Wells (left), Murphy (right, recorder). No one else on board. Immersion suits.                                                                           |
| **Aircraft**       | Pod fitted. Loading as FE-2: 466.5 lb in zone 3, fuel 2,050 lb, ramp 8,655 lb, CG 201.0 in, adjusted for the kit.                                        |
| **Place and time** | Test Area 2, 5,000 ft, 29.92 set on both altimeters for all points. Takeoff about 0930, airborne about 1.5 h. Area booked to 1200; FE-4 ran out of slot. |
| **Weather limits** | Day VFR. Wind at 5,000 ft not above 35 kt. Turbulence no more than light. Forecast: BKN 8,500, 300/24, light.                                            |

##### Go only if every box is ticked

☐ Pylon, wing attachment, aileron and hinge inspection signed off with no open findings

☐ Leak and system test passed and signed; aircraft released to service under the experimental certificate

☐ Weight and balance revised for the moved head

☐ 140 KIAS placard fitted; certificate and operating limitations on board

☐ DAS running; GNSS time, IAS and HP encoders checked against the panel

☐ Ramp check at 29.92: left and right altimeters within 10 ft. L \_\_\_\_\_\_\_\_ R \_\_\_\_\_\_\_\_

☐ Test Area 2 booked; weather inside limits at 0700

##### Limits and knock-it-off

- **140 KIAS maximum, all phases, including descent.** At 143 on either indicator, reduce power and stop the point.

- **VFE 125 KIAS.** On the 120 point, stop if either indicator reaches 123.

- **Any buzz in yoke or pedals, or visible pod movement, at any speed:** slow gently to 100 KIAS or less, wings level, no sharp control inputs, no more points, return and land. Report the speed it started.

- **Flaps 30 at 60 KIAS:** fly it last, at no less than 5,000 ft. If the horn sounds, stop slowing, add 3 kt and fly the point there. This aircraft drops the left wing with flaps 30. If it departs: nose down, power up, level the wings.

- **Left and right airspeed differ by more than 8 kt, or either fluctuates:** treat the left system as failed, use the right panel, return. The left lines have just been opened.

- Turbulence more than light, or wind above 35 kt on the GNSS solution: stop and return.

Pilot \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Pilot \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Test director** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

#### FE-5 card 2: how to fly each point

1.  Set power for the speed. Stabilize at least 10 seconds before the mark.

2.  Press the event button, fly 40 seconds, then call “end.”

3.  **Hold heading, not track.** Drift may reach 20 degrees; accept it.

4.  Hold IAS within 2 kt and height within 50 ft. If either is lost, repeat that leg and mark it R.

5.  Murphy writes left and right airspeed and altimeter at mid leg. These are the cross-check on the recording.

6.  Four headings for each speed: 080, 170, 260, 350 magnetic, the same as FE-2.

##### What to expect

| **Speed, KIAS** | **Flaps** | **Torque, ft-lb (FE-2)** | **FE-2, old head: right altimeter above left** | **Pass with the moved head: largest airspeed error** | **Pass with the moved head: largest static error** |
|-----------------|-----------|--------------------------|------------------------------------------------|------------------------------------------------------|----------------------------------------------------|
| 85              | UP        | 850                      | not noted                                      | below range                                          | below range                                        |
| 100             | UP        | 1,050                    | 25 ft                                          | 5 kt                                                 | 31 ft                                              |
| 120             | UP        | 1,250                    | 35 ft                                          | 5 kt                                                 | 37 ft                                              |
| 140             | UP        | 1,450                    | 50 ft                                          | 5 kt                                                 | 42 ft                                              |
| 78 and 92       | 30        | 1,050                    | not noted                                      | 5 kt                                                 | 30 ft                                              |
| 110             | 30        | 1,050                    | not noted                                      | 5 kt                                                 | 33 ft                                              |
| 120             | 30        | set as needed            | new point                                      | 5 kt                                                 | 36 ft                                              |
| 60 and 68       | 30        | 1,050                    | not noted                                      | below range                                          | below range                                        |

If the move has worked, the right altimeter should read no more than about 15 ft above the left at 140 KIAS. The left airspeed will read closer to true, so the same indicated speed should need slightly less torque than on FE-2. Judge nothing in the air; fly the points and bring back the data.

##### Order of the flight

| **Step** | **Points**                                                                                               | **Legs** |
|----------|----------------------------------------------------------------------------------------------------------|----------|
| 1        | Climb to 5,000 ft at 104 KIAS. Set 29.92. Feel for buzz at 120, then 130, before the first point at 140. |          |
| 2        | Flaps UP: 100, 120, 140, 85 KIAS                                                                         | 16       |
| 3        | Flaps 30: 92, 110, 120, 78, 68, 60 KIAS                                                                  | 24       |
| 4        | Descend at 140 KIAS or less. Land. Ramp altimeter check at 29.92. Leave the DAS on for 5 minutes.        |          |

40 legs at about 95 seconds each is 63 minutes. If time runs short, fly 100, 120, 140 UP and 78, 92, 110, 120 flaps 30 first; those are the points the rules judge.

##### After landing

| **Item**                                 | **Record**                                            |
|------------------------------------------|-------------------------------------------------------|
| **Ramp altimeters at 29.92**             | L \_\_\_\_\_\_\_\_\_\_\_\_ R \_\_\_\_\_\_\_\_\_\_\_\_ |
| **Fuel used, lb**                        |                                                       |
| **Any buzz: speed, power, how strong**   |                                                       |
| **DAS file name, handed to D. Scott at** |                                                       |
| **Points to repeat**                     |                                                       |
| **Remarks**                              |                                                       |

#### FE-5 card 3: flaps UP, 5,000 ft, 29.92 set

| **Point** | **KIAS** | **Hdg M** | **Start UTC** | **End UTC** | **IAS left** | **IAS right** | **Alt left** | **Alt right** | **Remarks** |
|-----------|----------|-----------|---------------|-------------|--------------|---------------|--------------|---------------|-------------|
| **1.1**   | 100      | 080       |               |             |              |               |              |               |             |
| **1.2**   | 100      | 170       |               |             |              |               |              |               |             |
| **1.3**   | 100      | 260       |               |             |              |               |              |               |             |
| **1.4**   | 100      | 350       |               |             |              |               |              |               |             |
| **2.1**   | 120      | 080       |               |             |              |               |              |               |             |
| **2.2**   | 120      | 170       |               |             |              |               |              |               |             |
| **2.3**   | 120      | 260       |               |             |              |               |              |               |             |
| **2.4**   | 120      | 350       |               |             |              |               |              |               |             |
| **3.1**   | 140      | 080       |               |             |              |               |              |               |             |
| **3.2**   | 140      | 170       |               |             |              |               |              |               |             |
| **3.3**   | 140      | 260       |               |             |              |               |              |               |             |
| **3.4**   | 140      | 350       |               |             |              |               |              |               |             |
| **4.1**   | 85       | 080       |               |             |              |               |              |               |             |
| **4.2**   | 85       | 170       |               |             |              |               |              |               |             |
| **4.3**   | 85       | 260       |               |             |              |               |              |               |             |
| **4.4**   | 85       | 350       |               |             |              |               |              |               |             |

**Do not exceed 140 KIAS.** 150, 160 and 175 are closed until the flutter report is revised.

#### FE-5 card 4: flaps 30, 5,000 ft, 29.92 set

| **Point** | **KIAS** | **Hdg M** | **Start UTC** | **End UTC** | **IAS left** | **IAS right** | **Alt left** | **Alt right** | **Remarks** |
|-----------|----------|-----------|---------------|-------------|--------------|---------------|--------------|---------------|-------------|
| **5.1**   | 92       | 080       |               |             |              |               |              |               |             |
| **5.2**   | 92       | 170       |               |             |              |               |              |               |             |
| **5.3**   | 92       | 260       |               |             |              |               |              |               |             |
| **5.4**   | 92       | 350       |               |             |              |               |              |               |             |
| **6.1**   | 110      | 080       |               |             |              |               |              |               |             |
| **6.2**   | 110      | 170       |               |             |              |               |              |               |             |
| **6.3**   | 110      | 260       |               |             |              |               |              |               |             |
| **6.4**   | 110      | 350       |               |             |              |               |              |               |             |
| **7.1**   | 120      | 080       |               |             |              |               |              |               |             |
| **7.2**   | 120      | 170       |               |             |              |               |              |               |             |
| **7.3**   | 120      | 260       |               |             |              |               |              |               |             |
| **7.4**   | 120      | 350       |               |             |              |               |              |               |             |
| **8.1**   | 78       | 080       |               |             |              |               |              |               |             |
| **8.2**   | 78       | 170       |               |             |              |               |              |               |             |
| **8.3**   | 78       | 260       |               |             |              |               |              |               |             |
| **8.4**   | 78       | 350       |               |             |              |               |              |               |             |
| **9.1**   | 68       | 080       |               |             |              |               |              |               |             |
| **9.2**   | 68       | 170       |               |             |              |               |              |               |             |
| **9.3**   | 68       | 260       |               |             |              |               |              |               |             |
| **9.4**   | 68       | 350       |               |             |              |               |              |               |             |
| **10.1**  | 60 \*    | 080       |               |             |              |               |              |               |             |
| **10.2**  | 60 \*    | 170       |               |             |              |               |              |               |             |
| **10.3**  | 60 \*    | 260       |               |             |              |               |              |               |             |
| **10.4**  | 60 \*    | 350       |               |             |              |               |              |               |             |

\* Fly 60 last. If the horn sounds, add 3 kt, fly the point there and write the speed flown. VFE 125: watch 120.
