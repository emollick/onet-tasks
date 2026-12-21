# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FOM\_desk\_manual\_section4.docx

[Open the file](inputs/FOM_desk_manual_section4.docx) · Word document, 39 KB

#### Section 4. Planning forecast package

##### 4.1 Purpose

The planning forecast package is prepared when Operations Control expects to decide on schedule reductions, ferry positioning or extra fuel a day ahead. It is the company forecast under the EWINS approval and takes the place of the National Weather Service forecast for the stations listed. One forecaster prepares it from a fixed data set so that the planning meeting, dispatch and the stations all work from the same picture. The duty desk amends it afterwards in the normal way.

##### 4.2 Contents

1.  Coded aerodrome forecasts, one per station, 30-hour valid period, plain text file. Code form, change groups, weather and wind shear groups follow the United States practice in NWSI 10-813. Each forecast must stand alone.

2.  Planning workbook on the standard template. The Hourly sheet carries one line per station per hour for the whole valid period. The Station summary sheet carries one line per station.

3.  Forecast reasoning in Word, three pages at most, including any figures.

The three parts are read by different people. They must say the same thing.

##### 4.3 Conventions

- All times UTC. Local time may be added in brackets in the reasoning.

- Wind direction in degrees true. Ceilings in feet above field elevation. Blank ceiling cell means no ceiling.

- Weather column: use the same code as the aerodrome forecast.

- Probability figures in the workbook are the forecaster's assessed probability, whole per cent, that the ceiling is below 1,000 ft and/or the visibility is below 3 SM at the stated hour.

- Frontal timing: give the most likely hour and the range the forecaster would expect to contain the passage eight times in ten.

- Confidence: H, M or L, with a short reason.

##### 4.4 Planning thresholds used by Operations Control

| Threshold                          | Use                                                                              |
|------------------------------------|----------------------------------------------------------------------------------|
| 1,000 ft / 3 SM                    | KPHL visual approaches end; hub arrival rate falls from 46 to 32 an hour.        |
| 2,000 ft / 3 SM                    | Station is counted as a planning alternate only while forecast at or above both. |
| 600 ft / 2 SM                      | Station manager notified; regional jet alternates reviewed.                      |
| Surface gust 35 kt                 | Ramp work restrictions; ground staff briefed.                                    |
| Surface gust 45 kt                 | Ramp closed.                                                                     |
| Forecast non-convective wind shear | Dispatch adds to release and briefs crews.                                       |

##### 4.5 Stations in the package

| ICAO | Place                    | Lat / Lon     | Elev (ft) | Site                                                                          |
|------|--------------------------|---------------|-----------|-------------------------------------------------------------------------------|
| KPHL | Philadelphia PA          | 39.87N 75.24W | 36        | Delaware River tidal flats, SW of the city. Hub.                              |
| KACY | Atlantic City NJ         | 39.46N 74.58W | 75        | Pine Barrens, 9 miles inland from the ocean.                                  |
| KILG | Wilmington DE            | 39.68N 75.61W | 80        | Near the river. Maintenance base.                                             |
| KABE | Allentown PA             | 40.65N 75.44W | 393       | Lehigh Valley floor. Blue Mountain 12 miles NW.                               |
| KAVP | Wilkes-Barre/Scranton PA | 41.34N 75.72W | 962       | Shelf on the SE side of the Wyoming Valley. Ridges near 2,000 ft either side. |
| KMDT | Harrisburg PA            | 40.19N 76.76W | 310       | East bank of the Susquehanna.                                                 |
| KBWI | Baltimore MD             | 39.18N 76.67W | 146       | Coastal plain, 10 miles W of the Bay.                                         |
| KJST | Johnstown PA             | 40.32N 78.83W | 2,284     | Allegheny plateau, W of the Allegheny Front.                                  |

##### 4.6 Filing

File names: PFP_yyyymmdd_TAF.txt, PFP_yyyymmdd_planning.xlsx, PFP_yyyymmdd_reasoning.docx, where the date is the first UTC date of the valid period. Retain 90 days (Ops Spec A010 file).

## PFP\_planning\_template.xlsx

[Open the file](inputs/PFP_planning_template.xlsx) · Excel workbook, 9 KB

**Sheet: Hourly**

| STATION | VALID\_UTC | T\_F | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | VIS\_SM | WX | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-18 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 01:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 02:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 03:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 04:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 05:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 06:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 07:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 08:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 09:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 10:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 11:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 12:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 13:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 14:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 15:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 16:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 17:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 18:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 19:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 20:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 21:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 22:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-18 23:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 01:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 02:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 03:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 04:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 05:00 |   |   |   |   |   |   |   |   |   |
| KPHL | 2026-03-19 06:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 01:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 02:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 03:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 04:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 05:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 06:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 07:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 08:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 09:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 10:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 11:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 12:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 13:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 14:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 15:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 16:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 17:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 18:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 19:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 20:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 21:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 22:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-18 23:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-19 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-19 01:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-19 02:00 |   |   |   |   |   |   |   |   |   |
| KACY | 2026-03-19 03:00 |   |   |   |   |   |   |   |   |   |

… (189 more rows in the original file)

**Sheet: Station summary**

| STATION | Frontal passages expected (type, most likely Z, 80% range Z) | Max temp 18/1200-19/0000Z (F) | Lowest ceiling expected (ft) and when (Z) | Below 2,000 ft / 3 SM: from - to (Z) | Below 1,000 ft / 3 SM: from - to (Z) | Prob below 1,000/3 at 18/0600Z (%) | Prob at 18/1200Z (%) | Prob at 18/1800Z (%) | Prob at 18/2100Z (%) | Peak surface gust (kt) and when (Z) | Confidence (H/M/L) | Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KPHL |   |   |   |   |   |   |   |   |   |   |   |   |
| KACY |   |   |   |   |   |   |   |   |   |   |   |   |
| KILG |   |   |   |   |   |   |   |   |   |   |   |   |
| KABE |   |   |   |   |   |   |   |   |   |   |   |   |
| KAVP |   |   |   |   |   |   |   |   |   |   |   |   |
| KMDT |   |   |   |   |   |   |   |   |   |   |   |   |
| KBWI |   |   |   |   |   |   |   |   |   |   |   |   |
| KJST |   |   |   |   |   |   |   |   |   |   |   |   |

## backdoor\_front\_log.xlsx

[Open the file](inputs/backdoor_front_log.xlsx) · Excel workbook, 10 KB

**Sheet: Cases**

| FOM BACKDOOR FRONT LOG - spring season (Mar-May), cases with FROPA at KHVN and warm air (850 mb &gt; 10C) over SE Pennsylvania |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Started by K. Palmer 2016. Last entry O. Contreras 2025-04-27. Times UTC; "+1" = next UTC day after the KHVN passage. DNR = did not reach. M = not recorded. See Notes sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | KHVN FROPA date | Parent high (mb) at KHVN FROPA | High location | KHVN FROPA (Z) | KPHL FROPA (Z) | KHVN-KPHL (h) | KACY vs KPHL (h) | KABE vs KPHL (h) | KAVP vs KPHL (h) | KILG vs KPHL (h) | KBWI vs KPHL (h) | KMDT vs KPHL (h) | KPHL first BKN/OVC after shift (h) | KPHL first cig &lt;1000 ft after shift (h) | KPHL cig 12Z next day (ft) |
| 1 | 2016-04-06 | 1036 | S Quebec | 0212 | 1006 | 7.9 | -1.4 | -0.9 | -2.5 | 1 | 3.7 | 4.1 | 1.6 | 3.4 | 600 |
| 2 | 2016-04-22 | 1028 | Gulf of St Lawrence | 1306 | DNR |   |   |   |   |   |   |   |   |   |   |
| 3 | 2017-03-30 | 1039 | N Maine | 2348 | 0654 +1 | 7.1 | -1.1 | -1.5 | -3.1 | 0.8 | 3.9 | 3.8 | 1.7 | 4.3 | 800 |
| 4 | 2017-04-12 | 1027 | Nova Scotia, moving E | 0830 | DNR |   |   |   |   |   |   |   |   |   |   |
| 5 | 2018-04-14 | 1041 | S Quebec | 1412 | 0130 +1 | 11.3 | -1.9 | -1.1 | -3.1 | 1.2 | 3.4 | 5 | 1.9 | 4.1 | 900 |
| 6 | 2018-05-04 | 1026 | E Ontario | 1642 | DNR |   |   |   |   |   |   |   |   |   |   |
| 7 | 2019-03-14 | 1030 | Nova Scotia, moving E | 2036 | DNR |   |   |   |   |   |   |   |   |   |   |
| 8 | 2019-04-15 | 1035 | N New Hampshire | 0424 | 1200 | 7.6 | -1.3 | -0.9 | -3 | 0.8 | 4.4 | 3.8 | 2.1 | 3.9 | 900 |
| 9 | 2019-05-20 | 1029 | Gulf of Maine | 0106 | 1130 | 10.4 | -1.5 | -1.4 | -3.7 | 1 | DNR | DNR | 1.9 | M | 1200 |
| 10 | 2020-03-27 | 1037 | SW Quebec | 1324 | 0118 +1 | 11.9 | -0.8 | -0.9 | -3.4 | 1.2 | 4 | 4.2 | 2.1 | 3.3 | 600 |
| 11 | 2020-04-08 | 1031 | Nova Scotia, moving E | 1800 | DNR |   |   |   |   |   |   |   |   |   |   |
| 12 | 2021-03-25 | 1038 | N Maine | 0318 | 1018 | 7 | -1.1 | -0.9 | -2.7 | 1.1 | 4.2 | 5.7 | 1.7 | 4.1 | 600 |
| 13 | 2021-04-10 | 1040 | S Quebec | 1506 | 0200 +1 | 10.9 | -1.5 | -0.5 | -3.3 | 0.9 | 3.9 | 4.4 | 1.3 | 3.9 | 700 |
| 14 | 2021-04-28 | 1028 | E Ontario | 1012 | 2300 | 12.8 | -1.5 | -1.1 | -2.7 | 1 | DNR | DNR | 2.4 | 4.9 | 1200 |
| 15 | 2022-03-19 | 1027 | Gulf of St Lawrence | 1924 | DNR |   |   |   |   |   |   |   |   |   |   |
| 16 | 2022-04-13 | 1036 | S Quebec | 1248 | 0112 +1 | 12.4 | -1.6 | -0.8 | -2.9 | 1.4 | 4 | 3.8 | 2.3 | 4.3 | 600 |
| 17 | 2022-05-31 | 1033 | Gulf of Maine | 0600 | 1436 | 8.6 | -1 | -0.9 | -2.5 | 1 | DNR | DNR | 2.5 | 5 | 900 |
| 18 | 2023-03-23 | 1036 | Nova Scotia, moving E | 1530 | DNR |   |   |   |   |   |   |   |   |   |   |
| 19 | 2023-04-12 | 1030 | E Ontario | 1712 | DNR |   |   |   |   |   |   |   |   |   |   |
| 20 | 2023-04-14 | 1038 | N Maine | 0136 | 0948 | 8.2 | -2 | -1.3 | -2.6 | 0.9 | 3.5 | 4.4 | 1.9 | 4.5 | 800 |
| 21 | 2024-03-14 | 1042 | S Quebec | 1618 | 0354 +1 | 11.6 | -1.6 | -1.5 | -3 | 0.9 | 3.8 | 4.4 | 2.1 | 4.2 | 800 |
| 22 | 2024-04-09 | 1037 | N Maine | 2242 | 0530 +1 | 6.8 | -1.3 | -0.8 | -3.5 | 1.3 | 4.4 | 4.5 | 1.3 | 4.7 | 800 |
| 23 | 2025-03-20 | 1039 | S Quebec | 1354 | 0200 +1 | 12.1 | -1.6 | -0.7 | -3.3 | 0.8 | 3.6 | 4.7 | 1.8 | 4.1 | 600 |
| 24 | 2025-04-25 | 1029 | Gulf of Maine | 0924 | DNR |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Notes**

- Error sign: model minus observed, hours. Positive arrival error = model brought the front in late. Negative wedge-end error = model cleared the cold air too early.
- Model arrival and wedge-end taken from the 12Z cycle nearest the KHVN passage (00Z for ECMWF). "missed" = model kept the station in the warm air throughout. "false alarm" = model took the front through KPHL and it did not arrive.
- HRRR entries from Dec 2020 on are v4.
- Arrival = wind shift to 010-120 degrees with temperature fall, from the ASOS. Wedge end = return to a 160-320 wind with ceiling above 2000 ft or none.
- "Guidance max" is MOS through 2018 and NBM after.
- Offsets in columns H-M: negative = station passed before KPHL. Blank where front did not reach KPHL.
- Cases where the front never reached KHVN are not logged.

## buoy\_cman\_obs\_17Mar2026.csv

[Open the file](inputs/buoy_cman_obs_17Mar2026.csv) · CSV table, 9 KB

| station | name | lat | lon | valid\_utc | wdir\_deg\_true | wspd\_kt | gust\_kt | air\_temp\_F | dewpoint\_F | water\_temp\_F | mslp\_mb |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T06:00Z | 50 | 15 | 18 | 36.4 | 33.6 | 38.1 | 1032.3 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T07:00Z | 40 | 18 | 22 | 36.5 | 33.3 | 38.1 | 1032.6 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T08:00Z | 40 | 14 | 17 | 36.6 | 32.8 | 38.2 | 1032.8 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T09:00Z | 40 | 16 | 20 | 36.6 | 33.2 | 38.1 | 1033.1 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T10:00Z | 50 | 16 | 21 | 36.3 | 33.4 | 38.3 | 1033.3 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T11:00Z | 50 | 17 | 21 | 36.9 | 32.6 | 38.0 | 1033.6 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T12:00Z | 50 | 13 | 17 | 36.9 | 32.7 | 38.0 | 1033.8 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T13:00Z | 40 | 16 | 20 | 36.9 | 33.4 | 38.1 | 1034.1 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T14:00Z | 70 | 18 | 22 | 36.0 | 33.5 | 38.2 | 1034.3 |
| 44007 | Portland ME 12NM SE | 43.53 | -70.14 | 2026-03-17T15:00Z | 40 | 15 | 18 | 36.2 | 33.2 | 38.0 | 1034.6 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T06:00Z | 210 | 9 | 12 | 43.6 | 43.0 | 38.8 | 1028.0 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T07:00Z | 210 | 9 | 12 | 43.5 | 43.0 | 38.8 | 1028.3 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T08:00Z | 40 | 16 | 20 | 36.9 | 33.3 | 38.7 | 1028.5 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T09:00Z | 60 | 15 | 18 | 37.3 | 34.5 | 38.8 | 1028.8 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T10:00Z | 50 | 15 | 19 | 37.1 | 34.3 | 38.8 | 1029.0 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T11:00Z | 50 | 15 | 19 | 37.6 | 33.2 | 38.9 | 1029.3 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T12:00Z | 50 | 15 | 19 | 38.0 | 34.0 | 38.7 | 1029.5 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T13:00Z | 40 | 13 | 17 | 38.1 | 33.2 | 39.0 | 1029.8 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T14:00Z | 50 | 17 | 21 | 36.8 | 33.2 | 38.7 | 1030.0 |
| 44013 | Boston 16NM E | 42.35 | -70.65 | 2026-03-17T15:00Z | 30 | 15 | 19 | 37.1 | 33.6 | 38.8 | 1030.3 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T06:00Z | 210 | 11 | 14 | 44.5 | 42.8 | 39.3 | 1025.0 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T07:00Z | 210 | 8 | 10 | 44.8 | 43.6 | 39.4 | 1025.2 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T08:00Z | 200 | 11 | 14 | 44.3 | 43.1 | 39.5 | 1025.5 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T09:00Z | 220 | 12 | 15 | 45.5 | 43.8 | 39.4 | 1025.7 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T10:00Z | 50 | 14 | 17 | 37.3 | 34.0 | 39.3 | 1026.0 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T11:00Z | 30 | 16 | 21 | 37.7 | 34.1 | 39.4 | 1026.2 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T12:00Z | 40 | 15 | 19 | 38.2 | 34.5 | 39.4 | 1026.5 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T13:00Z | 60 | 15 | 19 | 37.2 | 34.5 | 39.4 | 1026.7 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T14:00Z | 50 | 18 | 22 | 38.8 | 33.8 | 39.3 | 1027.0 |
| 44020 | Nantucket Sound | 41.49 | -70.28 | 2026-03-17T15:00Z | 30 | 17 | 22 | 38.1 | 34.5 | 39.5 | 1027.2 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T06:00Z | 210 | 10 | 13 | 45.2 | 45.2 | 40.7 | 1022.3 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T07:00Z | 210 | 10 | 13 | 45.9 | 44.7 | 40.9 | 1022.6 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T08:00Z | 210 | 11 | 14 | 45.7 | 45.2 | 40.7 | 1022.8 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T09:00Z | 220 | 11 | 14 | 45.7 | 45.1 | 40.9 | 1023.1 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T10:00Z | 220 | 12 | 15 | 46.5 | 44.3 | 40.8 | 1023.3 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T11:00Z | 210 | 12 | 15 | 47.5 | 44.8 | 40.8 | 1023.6 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T12:00Z | 220 | 10 | 12 | 46.9 | 44.7 | 40.9 | 1023.8 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T13:00Z | 210 | 10 | 12 | 47.2 | 45.0 | 40.8 | 1024.1 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T14:00Z | 230 | 13 | 16 | 47.6 | 44.6 | 40.7 | 1024.3 |
| 44017 | Montauk 23NM SSW | 40.69 | -72.05 | 2026-03-17T15:00Z | 220 | 10 | 12 | 47.7 | 45.0 | 40.8 | 1024.6 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T06:00Z | 220 | 11 | 14 | 46.8 | 45.2 | 41.3 | 1020.8 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T07:00Z | 230 | 9 | 11 | 46.7 | 45.0 | 41.2 | 1021.1 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T08:00Z | 230 | 12 | 15 | 46.1 | 45.4 | 41.3 | 1021.3 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T09:00Z | MM | MM | MM | MM | MM | 41.2 | MM |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T10:00Z | MM | MM | MM | MM | MM | 41.2 | MM |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T11:00Z | 220 | 9 | 11 | 47.2 | 44.5 | 41.3 | 1022.1 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T12:00Z | 210 | 10 | 13 | 46.6 | 45.2 | 41.3 | 1022.3 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T13:00Z | 210 | 11 | 14 | 47.6 | 45.8 | 41.2 | 1022.6 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T14:00Z | 210 | 13 | 16 | 47.4 | 44.6 | 41.3 | 1022.8 |
| 44025 | Long Island 30NM S of Islip | 40.25 | -73.16 | 2026-03-17T15:00Z | 230 | 13 | 16 | 47.5 | 45.4 | 41.1 | 1023.1 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T06:00Z | 220 | 12 | 15 | 46.2 | 45.1 | 41.0 | 1021.0 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T07:00Z | 210 | 14 | 17 | 46.1 | 45.1 | 41.0 | 1021.2 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T08:00Z | 220 | 10 | 12 | 46.9 | 44.9 | 41.0 | 1021.5 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T09:00Z | 210 | 10 | 12 | 46.4 | 44.7 | 41.0 | 1021.7 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T10:00Z | 210 | 11 | 13 | 47.2 | 44.1 | 41.0 | 1022.0 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T11:00Z | 200 | 13 | 17 | 45.9 | 44.6 | 40.9 | 1022.2 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T12:00Z | 220 | 12 | 15 | 47.1 | 45.2 | 40.9 | 1022.5 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T13:00Z | 210 | 9 | 12 | 47.6 | 44.1 | 41.0 | 1022.7 |
| 44065 | New York Harbor Entrance | 40.37 | -73.7 | 2026-03-17T14:00Z | 210 | 11 | 13 | 46.9 | 44.4 | 40.9 | 1023.0 |

… (41 more rows in the original file)

## chart\_package\_17Mar2026.pdf

[Open the file](inputs/chart_package_17Mar2026.pdf) · PDF, 1.0 MB

```
--- page 1 of 4 ---
−82
−80
−78
−76
−74
−72
−70
−68
−66
−64
37
39
41
43
45
47
SURFACE ANALYSIS   VALID 1500Z TUE 17 MAR 2026
MSLP (mb, 2 mb interval), fronts, station plots (F, kt, SLP)
1016
1018
1020
1022
1024
1026
1028
1032
1034
1036
1038
1040
ABE
ACK
ACY
ALB
AVP
BDL
BGM
BOS
BWI
CON
EEN
EWR
FIT
GFL
HVN
IPT
ISP
JFK
JST
MDT
MHT
ORH
PHL
PIT
POU
PVD
PWM
SBY
SYR
TTN
UNV
Penn Atlantic Airlines FOM   analyst: J. Davis   drawn 1512Z   page 1 of 4

--- page 2 of 4 ---
−80
−78
−76
−74
−72
−70
−68
−66
37
39
41
43
45
47
GOES-EAST ABI BAND 2 (0.64 um) VISIBLE   1446Z TUE 17 MAR 2026
Penn Atlantic Airlines FOM   page 2 of 4

--- page 3 of 4 ---
F12  VALID 0000Z WED 18 MAR
1000
1004
1008
1012
1016
1020
1024
1028
1032
1036
1040
F24  VALID 1200Z WED 18 MAR
996
1000
1004
1008
1012
1016
1020
1024
10
1028
1032
1036
1040
F36  VALID 0000Z THU 19 MAR
992
996
1000
1004
1008
1012
1016
1020
1024
1028
1032
1036
F42  VALID 0600Z THU 19 MAR
988
992
996
1000
1004
1008
1012
1016
1016
1020
1020
1024
1028
1032
1036
GFS 12Z 17 MAR 2026   MSLP (4 mb) AND FRONTS AS DEPICTED BY THE MODEL
Penn Atlantic Airlines FOM   fronts added by J. Davis from model wind and theta-e fields   page 3 of 4

--- page 4 of 4 ---
−20
−10
0
10
20
30
1000
925
850
700
600
500
KGYX 74389 GRAY ME 43.89N 70.25W
−20
−10
0
10
20
30
1000
925
850
700
600
500
AMDAR KBOS DESCENT 1416-1427Z
−20
−10
0
10
20
30
1000
925
850
700
600
500
KOKX 72501 UPTON NY 40.87N 72.86W
−20
−10
0
10
20
30
1000
925
850
700
600
500
KIAD 72403 STERLING VA 38.98N 77.48W
SKEW-T / LOG-P   17 MAR 2026   (red: temperature C, green: dewpoint C)
Penn Atlantic Airlines FOM   page 4 of 4
```

## ecmwf\_ens\_17Mar2026\_00Z.csv

[Open the file](inputs/ecmwf_ens_17Mar2026_00Z.csv) · CSV table, 260 KB

| member | station | valid\_utc | t2m\_f | td2m\_f | wdir\_true | wspd\_kt | cloud\_base\_ft\_agl |
|---|---|---|---|---|---|---|---|
| 0 | KHVN | 2026-03-17T00:00Z | 57.7 | 44.3 | 210 | 12 |   |
| 0 | KHVN | 2026-03-17T03:00Z | 54.7 | 44.6 | 210 | 11 |   |
| 0 | KHVN | 2026-03-17T06:00Z | 51.7 | 44.9 | 200 | 10 |   |
| 0 | KHVN | 2026-03-17T09:00Z | 49.0 | 45.2 | 190 | 13 |   |
| 0 | KHVN | 2026-03-17T12:00Z | 48.7 | 46.1 | 190 | 11 |   |
| 0 | KHVN | 2026-03-17T15:00Z | 56.2 | 47.3 | 210 | 11 |   |
| 0 | KHVN | 2026-03-17T18:00Z | 54.7 | 45.6 | 70 | 7 |   |
| 0 | KHVN | 2026-03-17T21:00Z | 47.5 | 43.0 | 60 | 9 | 2100 |
| 0 | KHVN | 2026-03-18T00:00Z | 46.0 | 41.5 | 70 | 10 | 1500 |
| 0 | KHVN | 2026-03-18T03:00Z | 45.2 | 40.7 | 60 | 9 | 1500 |
| 0 | KHVN | 2026-03-18T06:00Z | 44.5 | 40.0 | 80 | 11 | 1400 |
| 0 | KHVN | 2026-03-18T09:00Z | 44.3 | 39.9 | 60 | 9 | 1400 |
| 0 | KHVN | 2026-03-18T12:00Z | 55.2 | 52.2 | 200 | 12 |   |
| 0 | KHVN | 2026-03-18T15:00Z | 56.7 | 53.8 | 200 | 17 | 5000 |
| 0 | KHVN | 2026-03-18T18:00Z | 61.1 | 55.3 | 220 | 19 | 6000 |
| 0 | KHVN | 2026-03-18T21:00Z | 61.7 | 56.3 | 190 | 19 | 4900 |
| 0 | KHVN | 2026-03-19T00:00Z | 61.7 | 57.3 | 190 | 21 | 3300 |
| 0 | KHVN | 2026-03-19T03:00Z | 57.7 | 57.3 | 190 | 16 | 4500 |
| 0 | KHVN | 2026-03-19T06:00Z | 52.0 | 43.0 | 280 | 14 |   |
| 0 | KJFK | 2026-03-17T00:00Z | 58.6 | 44.8 | 200 | 12 |   |
| 0 | KJFK | 2026-03-17T03:00Z | 55.6 | 45.1 | 200 | 12 |   |
| 0 | KJFK | 2026-03-17T06:00Z | 52.6 | 45.4 | 220 | 11 |   |
| 0 | KJFK | 2026-03-17T09:00Z | 50.0 | 45.7 | 220 | 10 |   |
| 0 | KJFK | 2026-03-17T12:00Z | 49.6 | 46.6 | 190 | 12 |   |
| 0 | KJFK | 2026-03-17T15:00Z | 57.1 | 47.8 | 200 | 10 |   |
| 0 | KJFK | 2026-03-17T18:00Z | 64.0 | 47.8 | 190 | 14 |   |
| 0 | KJFK | 2026-03-17T21:00Z | 63.9 | 48.0 | 190 | 8 |   |
| 0 | KJFK | 2026-03-18T00:00Z | 50.1 | 43.5 | 40 | 12 |   |
| 0 | KJFK | 2026-03-18T03:00Z | 45.2 | 40.7 | 70 | 10 | 1700 |
| 0 | KJFK | 2026-03-18T06:00Z | 44.5 | 40.0 | 40 | 12 | 1900 |
| 0 | KJFK | 2026-03-18T09:00Z | 43.7 | 39.2 | 30 | 11 | 1800 |
| 0 | KJFK | 2026-03-18T12:00Z | 49.5 | 45.6 | 200 | 16 |   |
| 0 | KJFK | 2026-03-18T15:00Z | 57.6 | 54.3 | 220 | 18 | 3800 |
| 0 | KJFK | 2026-03-18T18:00Z | 62.0 | 55.8 | 210 | 17 | 5800 |
| 0 | KJFK | 2026-03-18T21:00Z | 62.6 | 56.8 | 190 | 21 | 4600 |
| 0 | KJFK | 2026-03-19T00:00Z | 62.6 | 57.8 | 210 | 20 | 4900 |
| 0 | KJFK | 2026-03-19T03:00Z | 58.6 | 57.8 | 210 | 15 | 3800 |
| 0 | KJFK | 2026-03-19T06:00Z | 52.9 | 43.9 | 280 | 14 |   |
| 0 | KPHL | 2026-03-17T00:00Z | 59.7 | 45.4 | 210 | 13 |   |
| 0 | KPHL | 2026-03-17T03:00Z | 56.7 | 45.7 | 200 | 13 |   |
| 0 | KPHL | 2026-03-17T06:00Z | 53.7 | 46.0 | 220 | 13 |   |
| 0 | KPHL | 2026-03-17T09:00Z | 51.0 | 46.3 | 210 | 12 |   |
| 0 | KPHL | 2026-03-17T12:00Z | 50.7 | 47.2 | 210 | 11 |   |
| 0 | KPHL | 2026-03-17T15:00Z | 64.2 | 48.4 | 190 | 12 |   |
| 0 | KPHL | 2026-03-17T18:00Z | 74.7 | 48.4 | 200 | 12 |   |
| 0 | KPHL | 2026-03-17T21:00Z | 75.2 | 48.6 | 210 | 8 |   |
| 0 | KPHL | 2026-03-18T00:00Z | 66.7 | 49.4 | 210 | 9 |   |
| 0 | KPHL | 2026-03-18T03:00Z | 62.7 | 50.4 | 210 | 9 |   |
| 0 | KPHL | 2026-03-18T06:00Z | 59.7 | 51.4 | 210 | 9 |   |
| 0 | KPHL | 2026-03-18T09:00Z | 57.4 | 52.4 | 190 | 10 |   |
| 0 | KPHL | 2026-03-18T12:00Z | 57.2 | 53.4 | 210 | 13 |   |
| 0 | KPHL | 2026-03-18T15:00Z | 64.7 | 54.9 | 210 | 18 | 4600 |
| 0 | KPHL | 2026-03-18T18:00Z | 72.7 | 56.4 | 200 | 17 | 5900 |
| 0 | KPHL | 2026-03-18T21:00Z | 73.9 | 57.4 | 210 | 20 | 4100 |
| 0 | KPHL | 2026-03-19T00:00Z | 68.7 | 58.4 | 200 | 24 | 5100 |
| 0 | KPHL | 2026-03-19T03:00Z | 54.0 | 45.0 | 280 | 14 |   |
| 0 | KPHL | 2026-03-19T06:00Z | 54.0 | 45.0 | 280 | 18 |   |
| 0 | KABE | 2026-03-17T00:00Z | 56.9 | 44.4 | 210 | 11 |   |
| 0 | KABE | 2026-03-17T03:00Z | 53.9 | 44.7 | 220 | 7 |   |

… (5,755 more rows in the original file)

## model\_point\_guidance\_17Mar2026.xlsx

[Open the file](inputs/model_point_guidance_17Mar2026.xlsx) · Excel workbook, 71 KB

**Sheet: README**

- STATION POINT GUIDANCE - extracted 17 Mar 2026 1502Z for FOM planning package
- Sheet = model. Valid times UTC. Wind direction degrees true, speeds kt, temps F, ceiling ft AGL (blank = no ceiling), vis SM, QPF in/h (3-h for ECMWF), CAPE = surface-based J/kg.
- HRRR      12Z 17 Mar cycle, hourly (48-h run)
- NAMNEST   12Z 17 Mar cycle, 3 km CONUS nest, hourly
- GFS       12Z 17 Mar cycle, hourly
- ECMWF     00Z 17 Mar cycle (HRES), 3-hourly; 12Z run not in until approx 1900Z
- NBM       13Z 17 Mar cycle, hourly. T\_SD is the blend's temperature standard deviation. P\_IFR\_PCT = probability of ceiling below 1000 ft and/or vis below 3 SM.
- Forecast hours before each station's first listed time are dropped by the extractor.
- Extractor: fom\_ptx v3.2   run by: S. Wells

**Sheet: HRRR**

| STATION | VALID\_UTC | T\_F | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | VIS\_SM | WX | QPF\_IN | SBCAPE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-17 16:00 | 69 | 48 | 240 | 11 | 20 |   | 10 |   | 0 | 10 |
| KPHL | 2026-03-17 17:00 | 73 | 48 | 240 | 11 | 19 |   | 10 |   | 0 | 170 |
| KPHL | 2026-03-17 18:00 | 76 | 47 | 240 | 12 | 19 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-17 19:00 | 76 | 48 | 240 | 12 | 19 |   | 10 |   | 0 | 90 |
| KPHL | 2026-03-17 20:00 | 78 | 49 | 240 | 12 | 19 |   | 10 |   | 0 | 130 |
| KPHL | 2026-03-17 21:00 | 77 | 48 | 240 | 12 | 17 |   | 10 |   | 0 | 110 |
| KPHL | 2026-03-17 22:00 | 75 | 49 | 240 | 10 | 18 |   | 10 |   | 0 | 40 |
| KPHL | 2026-03-17 23:00 | 71 | 49 | 230 | 10 | 16 |   | 10 |   | 0 | 80 |
| KPHL | 2026-03-18 | 68 | 49 | 230 | 7 | 12 |   | 10 |   | 0 | 30 |
| KPHL | 2026-03-18 01:00 | 66 | 50 | 230 | 7 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 02:00 | 64 | 49 | 230 | 4 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 03:00 | 56 | 48 | 60 | 2 | 13 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 04:00 | 50 | 45 | 50 | 8 | 12 | 1700 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 05:00 | 49 | 44 | 50 | 10 | 13 | 1400 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 06:00 | 47 | 43 | 60 | 9 | 13 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 07:00 | 46 | 43 | 60 | 10 | 13 | 1600 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 08:00 | 47 | 43 | 60 | 10 | 14 | 1600 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 09:00 | 46 | 43 | 60 | 9 | 13 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 10:00 | 46 | 42 | 60 | 8 | 13 | 1300 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 11:00 | 46 | 41 | 60 | 9 | 13 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 12:00 | 45 | 41 | 70 | 10 | 13 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 13:00 | 46 | 43 | 70 | 9 | 13 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 14:00 | 46 | 43 | 80 | 8 | 13 | 1600 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 15:00 | 52 | 46 | 120 | 6 | 16 | 1500 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 16:00 | 63 | 52 | 190 | 14 | 29 | 5100 | 10 |   | 0 | 320 |
| KPHL | 2026-03-18 17:00 | 70 | 54 | 190 | 21 | 36 | 4800 | 10 |   | 0 | 360 |
| KPHL | 2026-03-18 18:00 | 74 | 55 | 190 | 23 | 40 | 4800 | 10 |   | 0 | 420 |
| KPHL | 2026-03-18 19:00 | 75 | 56 | 190 | 24 | 42 | 5200 | 10 |   | 0 | 510 |
| KPHL | 2026-03-18 20:00 | 76 | 56 | 190 | 27 | 45 | 4100 | 10 |   | 0 | 590 |
| KPHL | 2026-03-18 21:00 | 76 | 57 | 190 | 25 | 45 | 4600 | 10 |   | 0 | 570 |
| KPHL | 2026-03-18 22:00 | 74 | 57 | 190 | 25 | 43 | 4300 | 10 |   | 0 | 660 |
| KPHL | 2026-03-18 23:00 | 72 | 57 | 190 | 23 | 40 | 3700 | 10 |   | 0 | 610 |
| KPHL | 2026-03-19 | 70 | 58 | 190 | 15 | 47 | 2500 | 3 | TSRA | 0.26 | 290 |
| KPHL | 2026-03-19 01:00 | 57 | 49 | 260 | 14 | 27 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 02:00 | 55 | 44 | 280 | 16 | 26 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 03:00 | 51 | 37 | 290 | 17 | 26 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 04:00 | 49 | 32 | 290 | 15 | 28 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 05:00 | 47 | 30 | 290 | 18 | 27 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 06:00 | 47 | 31 | 290 | 17 | 27 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-17 16:00 | 69 | 49 | 240 | 12 | 18 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-17 17:00 | 72 | 47 | 240 | 12 | 19 |   | 10 |   | 0 | 70 |
| KACY | 2026-03-17 18:00 | 74 | 48 | 240 | 12 | 18 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-17 19:00 | 74 | 47 | 240 | 12 | 20 |   | 10 |   | 0 | 110 |
| KACY | 2026-03-17 20:00 | 75 | 49 | 240 | 13 | 19 |   | 10 |   | 0 | 120 |
| KACY | 2026-03-17 21:00 | 74 | 48 | 240 | 11 | 19 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-17 22:00 | 72 | 49 | 240 | 11 | 17 |   | 10 |   | 0 | 110 |
| KACY | 2026-03-17 23:00 | 69 | 48 | 230 | 10 | 14 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-18 | 65 | 49 | 230 | 7 | 11 |   | 10 |   | 0 | 60 |
| KACY | 2026-03-18 01:00 | 62 | 49 | 230 | 3 | 10 |   | 10 |   | 0 | 10 |
| KACY | 2026-03-18 02:00 | 54 | 48 | 50 | 5 | 14 | 1600 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 03:00 | 50 | 46 | 50 | 10 | 14 | 1400 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 04:00 | 49 | 46 | 50 | 10 | 14 | 1700 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 05:00 | 47 | 44 | 50 | 10 | 15 | 1300 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 06:00 | 48 | 45 | 60 | 9 | 14 | 1600 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 07:00 | 46 | 43 | 60 | 9 | 15 | 1500 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 08:00 | 47 | 43 | 60 | 10 | 13 | 1600 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 09:00 | 46 | 43 | 60 | 9 | 14 | 1500 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 10:00 | 47 | 43 | 60 | 10 | 13 | 1400 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 11:00 | 47 | 42 | 60 | 8 | 12 | 1400 | 6 |   | 0 | 0 |

… (253 more rows in the original file)

**Sheet: NAMNEST**

| STATION | VALID\_UTC | T\_F | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | VIS\_SM | WX | QPF\_IN | SBCAPE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-17 16:00 | 69 | 48 | 240 | 12 | 19 |   | 10 |   | 0 | 30 |
| KPHL | 2026-03-17 17:00 | 72 | 49 | 240 | 12 | 18 |   | 10 |   | 0 | 140 |
| KPHL | 2026-03-17 18:00 | 74 | 48 | 240 | 11 | 21 |   | 10 |   | 0 | 120 |
| KPHL | 2026-03-17 19:00 | 75 | 47 | 240 | 12 | 21 |   | 10 |   | 0 | 130 |
| KPHL | 2026-03-17 20:00 | 76 | 48 | 240 | 12 | 18 |   | 10 |   | 0 | 140 |
| KPHL | 2026-03-17 21:00 | 75 | 49 | 240 | 12 | 18 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-17 22:00 | 74 | 48 | 240 | 12 | 16 |   | 10 |   | 0 | 190 |
| KPHL | 2026-03-17 23:00 | 71 | 49 | 230 | 10 | 15 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 | 67 | 50 | 230 | 7 | 9 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 01:00 | 65 | 49 | 230 | 7 | 10 |   | 10 |   | 0 | 80 |
| KPHL | 2026-03-18 02:00 | 64 | 50 | 230 | 6 | 9 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 03:00 | 63 | 49 | 230 | 7 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 04:00 | 60 | 50 | 220 | 4 | 11 |   | 10 |   | 0 | 30 |
| KPHL | 2026-03-18 05:00 | 54 | 46 | 70 | 2 | 11 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 06:00 | 48 | 42 | 60 | 8 | 15 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 07:00 | 45 | 42 | 60 | 8 | 14 | 1000 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 08:00 | 45 | 42 | 60 | 11 | 12 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 09:00 | 46 | 41 | 60 | 10 | 14 | 1200 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 10:00 | 44 | 40 | 60 | 10 | 13 | 1300 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 11:00 | 44 | 41 | 60 | 9 | 14 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 12:00 | 44 | 40 | 70 | 9 | 13 | 1200 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 13:00 | 44 | 41 | 70 | 8 | 12 | 1000 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 14:00 | 45 | 42 | 70 | 7 | 14 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 15:00 | 46 | 42 | 80 | 8 | 13 | 1000 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 16:00 | 46 | 42 | 80 | 8 | 14 | 1200 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 17:00 | 47 | 43 | 80 | 8 | 13 | 1300 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 18:00 | 48 | 43 | 90 | 9 | 13 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 19:00 | 47 | 43 | 90 | 9 | 11 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 20:00 | 47 | 43 | 90 | 10 | 12 | 1200 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 21:00 | 47 | 44 | 100 | 10 | 14 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 22:00 | 49 | 44 | 110 | 6 | 13 | 1200 | 6 |   | 0 | 0 |
| KPHL | 2026-03-18 23:00 | 53 | 48 | 140 | 9 | 20 | 1100 | 6 |   | 0 | 0 |
| KPHL | 2026-03-19 | 63 | 54 | 180 | 13 | 23 | 3700 | 10 |   | 0 | 530 |
| KPHL | 2026-03-19 01:00 | 66 | 58 | 190 | 16 | 44 | 2500 | 3 | TSRA | 0.19 | 210 |
| KPHL | 2026-03-19 02:00 | 56 | 48 | 260 | 17 | 26 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 03:00 | 54 | 42 | 280 | 17 | 26 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 04:00 | 52 | 36 | 290 | 17 | 30 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 05:00 | 48 | 32 | 290 | 14 | 30 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 06:00 | 49 | 32 | 290 | 16 | 28 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-17 16:00 | 68 | 48 | 240 | 13 | 19 |   | 10 |   | 0 | 60 |
| KACY | 2026-03-17 17:00 | 71 | 48 | 240 | 13 | 20 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-17 18:00 | 72 | 48 | 240 | 12 | 20 |   | 10 |   | 0 | 100 |
| KACY | 2026-03-17 19:00 | 73 | 48 | 240 | 12 | 19 |   | 10 |   | 0 | 100 |
| KACY | 2026-03-17 20:00 | 73 | 48 | 240 | 12 | 20 |   | 10 |   | 0 | 150 |
| KACY | 2026-03-17 21:00 | 72 | 49 | 240 | 12 | 18 |   | 10 |   | 0 | 110 |
| KACY | 2026-03-17 22:00 | 71 | 49 | 240 | 11 | 17 |   | 10 |   | 0 | 130 |
| KACY | 2026-03-17 23:00 | 68 | 49 | 230 | 9 | 15 |   | 10 |   | 0 | 60 |
| KACY | 2026-03-18 | 65 | 50 | 230 | 7 | 11 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 01:00 | 64 | 49 | 230 | 7 | 10 |   | 10 |   | 0 | 30 |
| KACY | 2026-03-18 02:00 | 63 | 51 | 230 | 7 | 10 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 03:00 | 59 | 48 | 220 | 4 | 11 |   | 10 |   | 0 | 30 |
| KACY | 2026-03-18 04:00 | 51 | 45 | 50 | 5 | 13 | 1000 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 05:00 | 47 | 43 | 50 | 10 | 13 | 1000 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 06:00 | 46 | 42 | 60 | 10 | 12 | 1200 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 07:00 | 45 | 42 | 60 | 9 | 13 | 1100 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 08:00 | 46 | 42 | 60 | 10 | 13 | 1100 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 09:00 | 45 | 41 | 60 | 10 | 14 | 1200 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 10:00 | 45 | 41 | 60 | 9 | 12 | 1100 | 6 |   | 0 | 0 |
| KACY | 2026-03-18 11:00 | 45 | 41 | 60 | 9 | 13 | 1000 | 6 |   | 0 | 0 |

… (253 more rows in the original file)

**Sheet: GFS**

| STATION | VALID\_UTC | T\_F | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | VIS\_SM | WX | QPF\_IN | SBCAPE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-17 16:00 | 68 | 48 | 240 | 11 | 19 |   | 10 |   | 0 | 40 |
| KPHL | 2026-03-17 17:00 | 70 | 48 | 240 | 13 | 19 |   | 10 |   | 0 | 10 |
| KPHL | 2026-03-17 18:00 | 74 | 48 | 240 | 12 | 20 |   | 10 |   | 0 | 40 |
| KPHL | 2026-03-17 19:00 | 74 | 49 | 240 | 12 | 18 |   | 10 |   | 0 | 70 |
| KPHL | 2026-03-17 20:00 | 75 | 47 | 240 | 13 | 20 |   | 10 |   | 0 | 120 |
| KPHL | 2026-03-17 21:00 | 74 | 48 | 240 | 13 | 18 |   | 10 |   | 0 | 60 |
| KPHL | 2026-03-17 22:00 | 73 | 49 | 240 | 10 | 18 |   | 10 |   | 0 | 10 |
| KPHL | 2026-03-17 23:00 | 70 | 49 | 230 | 9 | 15 |   | 10 |   | 0 | 80 |
| KPHL | 2026-03-18 | 66 | 48 | 230 | 7 | 10 |   | 10 |   | 0 | 10 |
| KPHL | 2026-03-18 01:00 | 63 | 50 | 230 | 7 | 12 |   | 10 |   | 0 | 80 |
| KPHL | 2026-03-18 02:00 | 63 | 49 | 230 | 7 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 03:00 | 62 | 51 | 230 | 7 | 9 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-18 04:00 | 60 | 49 | 230 | 7 | 9 |   | 10 |   | 0 | 30 |
| KPHL | 2026-03-18 05:00 | 60 | 50 | 220 | 6 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 06:00 | 58 | 51 | 220 | 8 | 9 |   | 10 |   | 0 | 60 |
| KPHL | 2026-03-18 07:00 | 58 | 51 | 220 | 8 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 08:00 | 57 | 51 | 220 | 7 | 10 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 09:00 | 56 | 52 | 210 | 7 | 13 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-18 10:00 | 56 | 53 | 210 | 7 | 14 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 11:00 | 55 | 53 | 210 | 9 | 15 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-18 12:00 | 56 | 54 | 200 | 11 | 15 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-18 13:00 | 58 | 54 | 200 | 11 | 20 |   | 10 |   | 0 | 50 |
| KPHL | 2026-03-18 14:00 | 60 | 54 | 200 | 14 | 23 |   | 10 |   | 0 | 130 |
| KPHL | 2026-03-18 15:00 | 63 | 54 | 200 | 17 | 30 | 5000 | 10 |   | 0 | 200 |
| KPHL | 2026-03-18 16:00 | 67 | 55 | 200 | 20 | 33 | 4800 | 10 |   | 0 | 330 |
| KPHL | 2026-03-18 17:00 | 70 | 54 | 200 | 23 | 38 | 5200 | 10 |   | 0 | 330 |
| KPHL | 2026-03-18 18:00 | 71 | 57 | 190 | 23 | 39 | 4800 | 10 |   | 0 | 470 |
| KPHL | 2026-03-18 19:00 | 73 | 57 | 190 | 25 | 43 | 4700 | 10 |   | 0 | 550 |
| KPHL | 2026-03-18 20:00 | 73 | 57 | 190 | 27 | 46 | 4300 | 10 |   | 0 | 580 |
| KPHL | 2026-03-18 21:00 | 73 | 57 | 190 | 26 | 43 | 4700 | 10 |   | 0 | 610 |
| KPHL | 2026-03-18 22:00 | 71 | 57 | 190 | 25 | 42 | 3700 | 10 |   | 0 | 720 |
| KPHL | 2026-03-18 23:00 | 69 | 58 | 190 | 22 | 38 | 3800 | 10 |   | 0 | 630 |
| KPHL | 2026-03-19 | 68 | 58 | 190 | 16 | 28 | 3800 | 10 |   | 0 | 530 |
| KPHL | 2026-03-19 01:00 | 66 | 58 | 190 | 16 | 25 | 3600 | 10 |   | 0 | 460 |
| KPHL | 2026-03-19 02:00 | 64 | 58 | 190 | 14 | 43 | 2500 | 3 | TSRA | 0.22 | 200 |
| KPHL | 2026-03-19 03:00 | 58 | 50 | 260 | 17 | 29 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 04:00 | 54 | 43 | 280 | 15 | 31 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 05:00 | 51 | 37 | 290 | 18 | 27 |   | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 06:00 | 49 | 33 | 290 | 16 | 27 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-17 16:00 | 67 | 48 | 240 | 11 | 19 |   | 10 |   | 0 | 20 |
| KACY | 2026-03-17 17:00 | 69 | 48 | 240 | 12 | 21 |   | 10 |   | 0 | 30 |
| KACY | 2026-03-17 18:00 | 71 | 48 | 240 | 13 | 21 |   | 10 |   | 0 | 60 |
| KACY | 2026-03-17 19:00 | 72 | 48 | 240 | 12 | 19 |   | 10 |   | 0 | 140 |
| KACY | 2026-03-17 20:00 | 71 | 48 | 240 | 12 | 21 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-17 21:00 | 71 | 49 | 240 | 12 | 17 |   | 10 |   | 0 | 120 |
| KACY | 2026-03-17 22:00 | 69 | 49 | 240 | 10 | 17 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-17 23:00 | 66 | 50 | 230 | 10 | 16 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-18 | 64 | 50 | 230 | 8 | 11 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 01:00 | 63 | 50 | 230 | 6 | 11 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-18 02:00 | 61 | 50 | 230 | 7 | 9 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 03:00 | 61 | 50 | 230 | 7 | 10 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 04:00 | 60 | 50 | 230 | 6 | 9 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-18 05:00 | 58 | 52 | 220 | 6 | 10 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 06:00 | 58 | 52 | 220 | 7 | 11 |   | 10 |   | 0 | 30 |
| KACY | 2026-03-18 07:00 | 56 | 51 | 220 | 8 | 8 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-18 08:00 | 57 | 51 | 210 | 6 | 12 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-18 09:00 | 53 | 49 | 120 | 2 | 12 |   | 10 |   | 0 | 20 |
| KACY | 2026-03-18 10:00 | 51 | 46 | 70 | 7 | 12 | 2200 | 9 |   | 0 | 0 |
| KACY | 2026-03-18 11:00 | 50 | 45 | 60 | 8 | 12 | 2400 | 9 |   | 0 | 0 |

… (253 more rows in the original file)

**Sheet: ECMWF**

| STATION | VALID\_UTC | T\_F | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | VIS\_SM | WX | QPF\_IN | SBCAPE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-17 15:00 | 62 | 48 | 230 | 12 | 17 |   | 10 |   | 0 | 120 |
| KPHL | 2026-03-17 18:00 | 74 | 48 | 240 | 11 | 20 |   | 10 |   | 0 | 110 |
| KPHL | 2026-03-17 21:00 | 74 | 48 | 240 | 11 | 18 |   | 10 |   | 0 | 190 |
| KPHL | 2026-03-18 | 65 | 49 | 230 | 7 | 11 |   | 10 |   | 0 | 70 |
| KPHL | 2026-03-18 03:00 | 62 | 51 | 230 | 6 | 10 |   | 10 |   | 0 | 20 |
| KPHL | 2026-03-18 06:00 | 59 | 51 | 220 | 6 | 8 |   | 10 |   | 0 | 20 |
| KPHL | 2026-03-18 09:00 | 49 | 44 | 60 | 7 | 12 | 1900 | 9 |   | 0 | 0 |
| KPHL | 2026-03-18 12:00 | 47 | 42 | 70 | 9 | 12 | 2000 | 9 |   | 0 | 0 |
| KPHL | 2026-03-18 15:00 | 51 | 44 | 90 | 6 | 14 | 2100 | 9 |   | 0 | 0 |
| KPHL | 2026-03-18 18:00 | 71 | 55 | 190 | 23 | 39 | 5600 | 10 |   | 0 | 470 |
| KPHL | 2026-03-18 21:00 | 74 | 58 | 190 | 26 | 45 | 4400 | 10 |   | 0 | 580 |
| KPHL | 2026-03-19 | 68 | 57 | 190 | 16 | 27 | 4100 | 10 |   | 0 | 580 |
| KPHL | 2026-03-19 03:00 | 56 | 46 | 270 | 14 | 26 | 4500 | 10 |   | 0 | 0 |
| KPHL | 2026-03-19 06:00 | 48 | 32 | 290 | 19 | 26 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-17 15:00 | 63 | 48 | 230 | 11 | 19 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-17 18:00 | 71 | 48 | 240 | 12 | 19 |   | 10 |   | 0 | 60 |
| KACY | 2026-03-17 21:00 | 71 | 48 | 240 | 11 | 19 |   | 10 |   | 0 | 120 |
| KACY | 2026-03-18 | 65 | 49 | 230 | 7 | 11 |   | 10 |   | 0 | 40 |
| KACY | 2026-03-18 03:00 | 61 | 50 | 230 | 7 | 11 |   | 10 |   | 0 | 50 |
| KACY | 2026-03-18 06:00 | 56 | 50 | 210 | 3 | 12 |   | 10 |   | 0 | 0 |
| KACY | 2026-03-18 09:00 | 49 | 43 | 60 | 8 | 14 | 1800 | 9 |   | 0 | 0 |
| KACY | 2026-03-18 12:00 | 48 | 42 | 70 | 9 | 13 | 1900 | 9 |   | 0 | 0 |
| KACY | 2026-03-18 15:00 | 49 | 44 | 80 | 8 | 14 | 1800 | 9 |   | 0 | 0 |
| KACY | 2026-03-18 18:00 | 66 | 55 | 190 | 21 | 37 | 4300 | 10 |   | 0 | 420 |
| KACY | 2026-03-18 21:00 | 69 | 58 | 190 | 26 | 45 | 4200 | 10 |   | 0 | 530 |
| KACY | 2026-03-19 | 66 | 57 | 190 | 16 | 27 | 3400 | 10 |   | 0 | 520 |
| KACY | 2026-03-19 03:00 | 64 | 59 | 190 | 12 | 44 | 2500 | 3 | TSRA | 0.32 | 220 |
| KACY | 2026-03-19 06:00 | 50 | 35 | 290 | 17 | 26 |   | 10 |   | 0 | 0 |
| KILG | 2026-03-17 15:00 | 64 | 49 | 230 | 11 | 16 |   | 10 |   | 0 | 110 |
| KILG | 2026-03-17 18:00 | 74 | 48 | 240 | 12 | 20 |   | 10 |   | 0 | 130 |
| KILG | 2026-03-17 21:00 | 74 | 49 | 240 | 11 | 19 |   | 10 |   | 0 | 120 |
| KILG | 2026-03-18 | 66 | 49 | 230 | 7 | 11 |   | 10 |   | 0 | 60 |
| KILG | 2026-03-18 03:00 | 63 | 50 | 230 | 7 | 10 |   | 10 |   | 0 | 40 |
| KILG | 2026-03-18 06:00 | 59 | 51 | 220 | 7 | 9 |   | 10 |   | 0 | 0 |
| KILG | 2026-03-18 09:00 | 54 | 49 | 200 | 4 | 11 |   | 10 |   | 0 | 40 |
| KILG | 2026-03-18 12:00 | 48 | 43 | 70 | 9 | 13 | 1700 | 9 |   | 0 | 0 |
| KILG | 2026-03-18 15:00 | 62 | 54 | 200 | 15 | 28 | 5200 | 10 |   | 0 | 270 |
| KILG | 2026-03-18 18:00 | 72 | 55 | 190 | 23 | 39 | 4900 | 10 |   | 0 | 410 |
| KILG | 2026-03-18 21:00 | 73 | 57 | 190 | 26 | 44 | 4100 | 10 |   | 0 | 640 |
| KILG | 2026-03-19 | 68 | 58 | 190 | 16 | 27 | 3400 | 10 |   | 0 | 640 |
| KILG | 2026-03-19 03:00 | 56 | 44 | 280 | 17 | 25 | 4500 | 10 |   | 0 | 0 |
| KILG | 2026-03-19 06:00 | 48 | 32 | 290 | 18 | 31 |   | 10 |   | 0 | 0 |
| KABE | 2026-03-17 15:00 | 61 | 46 | 230 | 11 | 18 |   | 10 |   | 0 | 20 |
| KABE | 2026-03-17 18:00 | 71 | 47 | 240 | 12 | 20 |   | 10 |   | 0 | 60 |
| KABE | 2026-03-17 21:00 | 72 | 47 | 240 | 13 | 18 |   | 10 |   | 0 | 120 |
| KABE | 2026-03-18 | 64 | 49 | 230 | 8 | 10 |   | 10 |   | 0 | 0 |
| KABE | 2026-03-18 03:00 | 60 | 49 | 230 | 7 | 9 |   | 10 |   | 0 | 120 |
| KABE | 2026-03-18 06:00 | 55 | 49 | 220 | 5 | 11 |   | 10 |   | 0 | 0 |
| KABE | 2026-03-18 09:00 | 45 | 39 | 60 | 9 | 13 | 1600 | 9 |   | 0 | 0 |
| KABE | 2026-03-18 12:00 | 45 | 39 | 70 | 9 | 14 | 1600 | 9 |   | 0 | 0 |
| KABE | 2026-03-18 15:00 | 48 | 42 | 90 | 6 | 16 | 2000 | 9 |   | 0 | 0 |
| KABE | 2026-03-18 18:00 | 69 | 55 | 190 | 21 | 38 | 4700 | 10 |   | 0 | 480 |
| KABE | 2026-03-18 21:00 | 71 | 56 | 190 | 26 | 45 | 3600 | 10 |   | 0 | 550 |
| KABE | 2026-03-19 | 65 | 57 | 190 | 17 | 26 | 3900 | 10 |   | 0 | 570 |
| KABE | 2026-03-19 03:00 | 51 | 40 | 280 | 14 | 28 | 4500 | 10 |   | 0 | 0 |
| KABE | 2026-03-19 06:00 | 44 | 28 | 290 | 17 | 24 |   | 10 |   | 0 | 0 |
| KAVP | 2026-03-17 15:00 | 57 | 46 | 230 | 12 | 17 |   | 10 |   | 0 | 100 |
| KAVP | 2026-03-17 18:00 | 68 | 45 | 240 | 12 | 19 |   | 10 |   | 0 | 150 |
| KAVP | 2026-03-17 21:00 | 68 | 46 | 240 | 12 | 19 |   | 10 |   | 0 | 70 |

… (53 more rows in the original file)

**Sheet: NBM**

| STATION | VALID\_UTC | T\_F | T\_SD | TD\_F | WDIR | WSPD\_KT | GUST\_KT | CIG\_FT | P\_IFR\_PCT | WX |
|---|---|---|---|---|---|---|---|---|---|---|
| KPHL | 2026-03-17 16:00 | 68 | 1.8 | 48 | 240 | 10 | 19 |   | 2 |   |
| KPHL | 2026-03-17 17:00 | 71 | 1.8 | 48 | 240 | 10 | 19 |   | 2 |   |
| KPHL | 2026-03-17 18:00 | 75 | 1.8 | 48 | 240 | 11 | 20 |   | 1 |   |
| KPHL | 2026-03-17 19:00 | 75 | 1.8 | 48 | 240 | 10 | 20 |   | 1 |   |
| KPHL | 2026-03-17 20:00 | 76 | 1.8 | 48 | 240 | 10 | 20 |   | 1 |   |
| KPHL | 2026-03-17 21:00 | 75 | 1.8 | 48 | 240 | 10 | 19 |   | 2 |   |
| KPHL | 2026-03-17 22:00 | 73 | 1.8 | 49 | 240 | 9 | 17 |   | 2 |   |
| KPHL | 2026-03-17 23:00 | 70 | 1.8 | 49 | 230 | 8 | 15 |   | 1 |   |
| KPHL | 2026-03-18 | 66 | 1.8 | 49 | 230 | 6 | 11 |   | 1 |   |
| KPHL | 2026-03-18 01:00 | 65 | 1.8 | 49 | 230 | 6 | 11 |   | 3 |   |
| KPHL | 2026-03-18 02:00 | 63 | 1.6 | 49 | 230 | 5 | 11 |   | 5 |   |
| KPHL | 2026-03-18 03:00 | 60 | 2.9 | 49 | 230 | 4 | 11 |   | 11 |   |
| KPHL | 2026-03-18 04:00 | 57 | 5 | 49 | 220 | 6 | 11 |   | 20 |   |
| KPHL | 2026-03-18 05:00 | 55 | 5.5 | 48 | 180 | 6 | 11 |   | 24 |   |
| KPHL | 2026-03-18 06:00 | 53 | 6 | 47 | 110 | 7 | 12 |   | 27 |   |
| KPHL | 2026-03-18 07:00 | 52 | 5.7 | 47 | 110 | 7 | 12 |   | 31 |   |
| KPHL | 2026-03-18 08:00 | 51 | 5 | 46 | 90 | 6 | 12 |   | 36 |   |
| KPHL | 2026-03-18 09:00 | 50 | 4.8 | 46 | 80 | 7 | 13 | 1900 | 43 |   |
| KPHL | 2026-03-18 10:00 | 49 | 4.6 | 45 | 80 | 8 | 13 | 1800 | 44 |   |
| KPHL | 2026-03-18 11:00 | 49 | 4.8 | 45 | 80 | 8 | 13 | 1800 | 44 |   |
| KPHL | 2026-03-18 12:00 | 49 | 5 | 45 | 90 | 8 | 14 | 1800 | 44 |   |
| KPHL | 2026-03-18 13:00 | 50 | 5.7 | 46 | 100 | 8 | 15 | 1800 | 45 |   |
| KPHL | 2026-03-18 14:00 | 51 | 6.3 | 46 | 120 | 9 | 17 | 1800 | 42 |   |
| KPHL | 2026-03-18 15:00 | 54 | 6.6 | 48 | 150 | 9 | 20 | 2700 | 38 |   |
| KPHL | 2026-03-18 16:00 | 60 | 7 | 51 | 180 | 12 | 27 | 3600 | 23 |   |
| KPHL | 2026-03-18 17:00 | 65 | 8.2 | 53 | 190 | 16 | 32 | 3500 | 19 |   |
| KPHL | 2026-03-18 18:00 | 68 | 9.2 | 54 | 190 | 18 | 36 | 3300 | 16 |   |
| KPHL | 2026-03-18 19:00 | 70 | 9.8 | 54 | 190 | 19 | 38 | 3300 | 15 |   |
| KPHL | 2026-03-18 20:00 | 71 | 10.1 | 55 | 190 | 20 | 41 | 3200 | 16 |   |
| KPHL | 2026-03-18 21:00 | 70 | 9.7 | 55 | 190 | 20 | 40 | 3100 | 16 |   |
| KPHL | 2026-03-18 22:00 | 69 | 8.9 | 55 | 190 | 19 | 39 | 2900 | 16 |   |
| KPHL | 2026-03-18 23:00 | 68 | 6.3 | 56 | 190 | 17 | 36 | 2800 | 13 |   |
| KPHL | 2026-03-19 | 68 | 2.7 | 57 | 190 | 13 | 32 | 3200 | 8 | TSRA |
| KPHL | 2026-03-19 01:00 | 64 | 4.3 | 55 | 210 | 13 | 34 | 3100 | 7 | TSRA |
| KPHL | 2026-03-19 02:00 | 61 | 4.8 | 52 | 230 | 12 | 36 | 3400 | 6 | TSRA |
| KPHL | 2026-03-19 03:00 | 55 | 2.6 | 44 | 280 | 14 | 27 | 4500 | 7 |   |
| KPHL | 2026-03-19 04:00 | 52 | 2.6 | 38 | 290 | 14 | 27 |   | 3 |   |
| KPHL | 2026-03-19 05:00 | 49 | 2.1 | 34 | 290 | 14 | 27 |   | 6 |   |
| KPHL | 2026-03-19 06:00 | 47 | 1.8 | 31 | 290 | 14 | 27 |   | 6 |   |
| KACY | 2026-03-17 16:00 | 68 | 1.8 | 48 | 240 | 10 | 19 |   | 2 |   |
| KACY | 2026-03-17 17:00 | 70 | 1.8 | 48 | 240 | 10 | 19 |   | 1 |   |
| KACY | 2026-03-17 18:00 | 72 | 1.8 | 48 | 240 | 10 | 20 |   | 1 |   |
| KACY | 2026-03-17 19:00 | 73 | 1.8 | 48 | 240 | 10 | 20 |   | 2 |   |
| KACY | 2026-03-17 20:00 | 73 | 1.8 | 48 | 240 | 10 | 20 |   | 1 |   |
| KACY | 2026-03-17 21:00 | 72 | 1.8 | 48 | 240 | 10 | 19 |   | 2 |   |
| KACY | 2026-03-17 22:00 | 71 | 1.8 | 49 | 240 | 9 | 17 |   | 2 |   |
| KACY | 2026-03-17 23:00 | 68 | 1.7 | 49 | 230 | 8 | 15 |   | 1 |   |
| KACY | 2026-03-18 | 65 | 1.7 | 49 | 230 | 6 | 11 |   | 1 |   |
| KACY | 2026-03-18 01:00 | 63 | 1.7 | 49 | 230 | 5 | 11 |   | 6 |   |
| KACY | 2026-03-18 02:00 | 60 | 3.9 | 49 | 230 | 6 | 11 |   | 14 |   |
| KACY | 2026-03-18 03:00 | 58 | 5 | 49 | 220 | 6 | 12 |   | 21 |   |
| KACY | 2026-03-18 04:00 | 55 | 5.4 | 48 | 140 | 6 | 12 |   | 26 |   |
| KACY | 2026-03-18 05:00 | 54 | 5.7 | 48 | 100 | 7 | 12 |   | 29 |   |
| KACY | 2026-03-18 06:00 | 52 | 5.3 | 47 | 80 | 6 | 12 |   | 31 |   |
| KACY | 2026-03-18 07:00 | 51 | 4.7 | 46 | 70 | 7 | 13 | 1900 | 42 |   |
| KACY | 2026-03-18 08:00 | 50 | 4.3 | 46 | 70 | 7 | 13 | 1800 | 46 |   |
| KACY | 2026-03-18 09:00 | 49 | 3.4 | 45 | 60 | 6 | 13 | 1600 | 53 |   |
| KACY | 2026-03-18 10:00 | 48 | 2.6 | 44 | 60 | 7 | 13 | 1700 | 61 |   |
| KACY | 2026-03-18 11:00 | 47 | 2.5 | 43 | 60 | 8 | 13 | 1700 | 62 |   |

… (253 more rows in the original file)

## model\_profiles\_17Mar2026\_12Z.csv

[Open the file](inputs/model_profiles_17Mar2026_12Z.csv) · CSV table, 215 KB

| model | cycle | station | valid\_utc | hgt\_ft\_agl | hgt\_ft\_msl | temp\_c | dewpt\_c | wdir\_true | wspd\_kt |
|---|---|---|---|---|---|---|---|---|---|
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 33 | 69 | 24.8 | 8.8 | 240 | 13 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 250 | 286 | 23.9 | 8.8 | 245 | 13 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 500 | 536 | 23.1 | 8.7 | 245 | 16 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 750 | 786 | 22.6 | 8.7 | 245 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 1000 | 1036 | 21.7 | 8.6 | 245 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 1250 | 1286 | 21.0 | 8.6 | 250 | 20 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 1500 | 1536 | 20.5 | 8.6 | 250 | 20 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 1750 | 1786 | 19.5 | 8.5 | 250 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 2000 | 2036 | 19.1 | 8.5 | 250 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 2500 | 2536 | 18.1 | 8.4 | 250 | 23 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 3000 | 3036 | 17.2 | 8.3 | 255 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 4000 | 4036 | 15.2 | 8.2 | 260 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 5000 | 5036 | 13.7 | 6.4 | 265 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 6500 | 6536 | 10.4 | 2.1 | 270 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 8000 | 8036 | 7.3 | -2.3 | 275 | 23 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T18:00Z | 10000 | 10036 | 2.8 | -8.0 | 285 | 23 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 33 | 69 | 24.7 | 9.0 | 235 | 12 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 250 | 286 | 23.9 | 8.9 | 240 | 12 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 500 | 536 | 23.3 | 8.9 | 240 | 15 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 750 | 786 | 22.6 | 8.9 | 240 | 16 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 1000 | 1036 | 21.8 | 8.8 | 240 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 1250 | 1286 | 21.2 | 8.8 | 245 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 1500 | 1536 | 20.5 | 8.7 | 245 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 1750 | 1786 | 19.7 | 8.7 | 245 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 2000 | 2036 | 19.0 | 8.7 | 245 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 2500 | 2536 | 18.2 | 8.6 | 245 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 3000 | 3036 | 17.2 | 8.5 | 250 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 4000 | 4036 | 15.3 | 8.4 | 255 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 5000 | 5036 | 13.4 | 6.4 | 260 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 6500 | 6536 | 10.3 | 2.1 | 265 | 21 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 8000 | 8036 | 7.1 | -2.3 | 270 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-17T21:00Z | 10000 | 10036 | 2.9 | -8.0 | 280 | 24 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 33 | 69 | 19.9 | 9.4 | 230 | 7 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 250 | 286 | 20.6 | 9.4 | 235 | 10 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 500 | 536 | 20.7 | 9.4 | 235 | 11 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 750 | 786 | 20.3 | 9.3 | 235 | 13 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 1000 | 1036 | 19.9 | 9.3 | 235 | 15 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 1250 | 1286 | 19.2 | 9.3 | 240 | 16 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 1500 | 1536 | 19.0 | 9.2 | 240 | 17 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 1750 | 1786 | 18.5 | 9.2 | 240 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 2000 | 2036 | 18.1 | 9.1 | 240 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 2500 | 2536 | 17.3 | 9.1 | 240 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 3000 | 3036 | 16.5 | 9.0 | 245 | 20 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 4000 | 4036 | 14.5 | 8.8 | 250 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 5000 | 5036 | 12.8 | 6.4 | 255 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 6500 | 6536 | 10.2 | 2.1 | 260 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 8000 | 8036 | 7.2 | -2.3 | 265 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T00:00Z | 10000 | 10036 | 2.9 | -8.0 | 275 | 22 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 33 | 69 | 13.5 | 8.8 | 55 | 2 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 250 | 286 | 15.2 | 8.8 | 85 | 5 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 500 | 536 | 16.5 | 8.7 | 120 | 9 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 750 | 786 | 18.1 | 8.7 | 145 | 11 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 1000 | 1036 | 19.5 | 8.6 | 170 | 14 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 1250 | 1286 | 20.9 | 8.6 | 190 | 16 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 1500 | 1536 | 20.4 | 8.6 | 205 | 16 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 1750 | 1786 | 19.8 | 8.5 | 220 | 18 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 2000 | 2036 | 19.3 | 8.5 | 235 | 20 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 2500 | 2536 | 18.4 | 8.4 | 240 | 19 |
| HRRR | 2026-03-17T12Z | KPHL | 2026-03-18T03:00Z | 3000 | 3036 | 17.2 | 8.3 | 245 | 21 |

… (3,061 more rows in the original file)

## shift\_handoff\_17Mar\_1000Z.eml

[Open the file](inputs/shift_handoff_17Mar_1000Z.eml) · email, 2 KB

```
From: Igor Tucker <igor.tucker@pennatlanticair.com>
To: FOM Duty Desk <fom-desk@pennatlanticair.com>
Cc: Olga Contreras <olga.contreras@pennatlanticair.com>
Date: Tue, 17 Mar 2026 06:04:00 -0400
Subject: Handoff, overnight to day desk, 1000Z

Good morning.

Quiet night. All eight of our stations VFR. KPHL 51 degrees with a light southwest wind at 09Z.

Main items:

1. Backdoor front is through Boston and Worcester and should be into Connecticut by mid-morning. 00Z GFS and the 00Z European both slow it up over southeast New York and northern New Jersey tonight. The two agree well. The GFS never gets it to Philadelphia. The European brings a weak shift to KPHL about 08Z with mid 40s, and it has us back in the south wind by 16Z.

2. I have carried KPHL VFR in the overnight package. SCT015 for a few hours Wednesday morning, then SW wind and low 70s in the afternoon. NBM is close to that.

3. Wednesday evening line looks on track. JST about 20Z, KPHL about half past midnight Z. Models are within an hour or so of one another on it. Strong southerly wind ahead, 35 to 40 kt gusts in the afternoon at all stations.

4. Buoy 44025 dropped out 09Z to 10Z. KMMU METARs were out 07Z to 09Z and are back now. Ticket is still open with comms.

5. AMDAR count is low this morning, parts of the fleet late out of maintenance at ILG.

Keoni has the 12Z cycle pulls scheduled. HRRR and the nest should be in by 1430Z, GFS just after 1500Z. The 12Z European will not be in for your package.

Igor
```

## surface\_obs\_17Mar2026\_0600-1500Z.txt

[Open the file](inputs/surface_obs_17Mar2026_0600-1500Z.txt) · text, 39 KB

```
PENN ATLANTIC AIRLINES - FLIGHT OPERATIONS METEOROLOGY
SURFACE OBSERVATION COLLECTIVE   17 MAR 2026   0600Z THRU 1500Z
SOURCE: ADDS/LDM FEED   RETRIEVED 171501Z   47 STNS   SORTED BY STN THEN TIME
NOTE: KMMU 07Z-09Z NOT RECEIVED (COMMS)

--- KABE  40.65N 75.44W  ELEV 393 FT
METAR KABE 170555Z 23006KT 10SM SCT250 10/07 A3014 RMK AO2 SLP205 T01040071=
METAR KABE 170655Z 20006KT 10SM FEW220 10/07 A3014 RMK AO2 SLP207 T01030067=
METAR KABE 170755Z 22005KT 10SM FEW250 09/07 A3015 RMK AO2 SLP210 T00920075=
METAR KABE 170855Z 22004KT 10SM CLR 09/07 A3016 RMK AO2 SLP212 T00950072=
METAR KABE 170955Z 00000KT 6SM BR SCT250 08/07 A3016 RMK AO2 SLP215 T00840072=
METAR KABE 171055Z 00000KT 6SM BR SCT250 09/08 A3017 RMK AO2 SLP217 T00850076=
METAR KABE 171155Z 21004KT 10SM FEW250 09/07 A3018 RMK AO2 SLP220 T00920075=
METAR KABE 171255Z 23008KT 10SM CLR 10/07 A3019 RMK AO2 SLP222 T01050074=
METAR KABE 171355Z 21008KT 10SM FEW250 14/08 A3019 RMK AO2 SLP225 T01420082=
METAR KABE 171455Z 24009KT 10SM SCT250 16/08 A3020 RMK AO2 SLP227 T01560082=

--- KACK  41.25N 70.06W  ELEV 47 FT
METAR KACK 170555Z 22004KT 10SM FEW220 11/07 A3023 RMK AO2 SLP237 T01080070=
METAR KACK 170655Z 22004KT 10SM SCT250 10/07 A3024 RMK AO2 SLP239 T01030068=
METAR KACK 170755Z 23006KT 10SM CLR 10/07 A3024 RMK AO2 SLP242 T01020069=
METAR KACK 170855Z 22005KT 10SM CLR 09/07 A3025 RMK AO2 SLP244 T00950071=
METAR KACK 170955Z 00000KT 10SM CLR 09/07 A3026 RMK AO2 SLP247 T00900071=
SPECI KACK 171021Z 03013G21KT 10SM FEW014 09/06 A3028 RMK AO2 WSHFT 1018 FROPA SLP253 T00920062=
METAR KACK 171055Z 03012G20KT 7SM BKN012 07/04 A3028 RMK AO2 WSHFT 1018 FROPA PRESRR SLP254 T00710042=
METAR KACK 171155Z 02012G20KT 5SM BR OVC011 06/03 A3029 RMK AO2 SLP257 T00580031=
METAR KACK 171255Z 03009KT 5SM BR OVC010 06/03 A3030 RMK AO2 SLP259 T00560031=
METAR KACK 171355Z 04009KT 4SM BR OVC010 06/03 A3030 RMK AO2 SLP262 T00560031=
METAR KACK 171455Z 04011KT 4SM BR OVC009 06/03 A3031 RMK AO2 SLP264 T00570034=

--- KACY  39.46N 74.58W  ELEV 75 FT
METAR KACY 170551Z 22003KT 10SM FEW250 13/08 A3006 RMK AO2 SLP180 T01260077=
METAR KACY 170651Z 20004KT 10SM CLR 12/08 A3007 RMK AO2 SLP183 T01190079=
METAR KACY 170751Z 21004KT 10SM FEW220 12/08 A3008 RMK AO2 SLP185 T01180076=
METAR KACY 170851Z 22004KT 10SM CLR 11/08 A3009 RMK AO2 SLP188 T01070082=
METAR KACY 170951Z 20005KT 10SM CLR 11/08 A3009 RMK AO2 SLP190 T01070077=
METAR KACY 171051Z 22003KT 10SM FEW220 11/08 A3010 RMK AO2 SLP193 T01080082=
METAR KACY 171151Z 23005KT 10SM CLR 10/08 A3011 RMK AO2 SLP195 T01030080=
METAR KACY 171251Z 21008KT 10SM CLR 12/09 A3011 RMK AO2 SLP198 T01250086=
METAR KACY 171351Z 20009KT 10SM CLR 16/09 A3012 RMK AO2 SLP200 T01570087=
METAR KACY 171451Z 21010KT 10SM FEW250 18/09 A3013 RMK AO2 SLP203 T01780091=

--- KALB  42.75N 73.80W  ELEV 285 FT
METAR KALB 170556Z 22004KT 10SM BKN250 09/06 A3035 RMK AO2 SLP279 T00920061=
METAR KALB 170656Z 24005KT 10SM FEW200 09/06 A3036 RMK AO2 SLP282 T00860062=
METAR KALB 170756Z 00000KT 10SM BKN250 09/06 A3037 RMK AO2 SLP284 T00850063=
METAR KALB 170856Z 20004KT 10SM BKN250 08/06 A3038 RMK AO2 SLP287 T00790059=
METAR KALB 170956Z 22003KT 6SM BR BKN250 07/06 A3038 RMK AO2 SLP289 T00710063=
METAR KALB 171056Z 21005KT 6SM BR BKN250 07/07 A3039 RMK AO2 SLP292 T00730066=
METAR KALB 171156Z 21004KT 6SM BR BKN250 07/07 A3040 RMK AO2 SLP294 T00740066=
SPECI KALB 171245Z 05012G20KT 10SM FEW014 07/04 A3042 RMK AO2 WSHFT 1242 FROPA SLP301 T00660044=
METAR KALB 171256Z 04013G21KT 10SM SCT010 06/04 A3042 RMK AO2 WSHFT 1242 FROPA PRESRR SLP302 T00560036=
METAR KALB 171356Z 04010KT 7SM BKN009 04/02 A3043 RMK AO2 SLP304 T00380016=
METAR KALB 171456Z 04011G19KT 5SM BR OVC008 04/01 A3044 RMK AO2 SLP307 T00350010=

--- KAVP  41.34N 75.72W  ELEV 962 FT
METAR KAVP 170555Z 22006KT 10SM CLR 08/06 A3019 RMK AO2 SLP222 T00830061=
METAR KAVP 170655Z 22005KT 10SM CLR 08/07 A3019 RMK AO2 SLP224 T00780067=
METAR KAVP 170755Z 23005KT 10SM CLR 08/06 A3020 RMK AO2 SLP227 T00810062=
METAR KAVP 170855Z 22005KT 10SM FEW220 07/07 A3021 RMK AO2 SLP229 T00740067=
METAR KAVP 170955Z 22006KT 10SM CLR 07/06 A3022 RMK AO2 SLP232 T00690065=
METAR KAVP 171055Z 20005KT 10SM SCT250 07/07 A3022 RMK AO2 SLP234 T00690068=
METAR KAVP 171155Z 21004KT 10SM SCT250 06/06 A3023 RMK AO2 SLP237 T00650065=
METAR KAVP 171255Z 21005KT 10SM CLR 09/07 A3024 RMK AO2 SLP239 T00910070=
METAR KAVP 171355Z 22009KT 10SM FEW250 12/07 A3024 RMK AO2 SLP242 T01170069=
METAR KAVP 171455Z 23012KT 10SM FEW250 14/08 A3025 RMK AO2 SLP244 T01430078=

--- KBDL  41.94N 72.68W  ELEV 173 FT
METAR KBDL 170555Z 21003KT 10SM FEW220 10/07 A3029 RMK AO2 SLP256 T00980068=
METAR KBDL 170655Z 21005KT 10SM CLR 10/07 A3029 RMK AO2 SLP259 T00980068=
METAR KBDL 170755Z 22003KT 10SM CLR 09/07 A3030 RMK AO2 SLP261 T00900066=
METAR KBDL 170855Z 22004KT 10SM CLR 09/06 A3031 RMK AO2 SLP264 T00880064=
METAR KBDL 170955Z 21005KT 6SM BR FEW220 08/07 A3032 RMK AO2 SLP266 T00820068=
METAR KBDL 171055Z 19006KT 6SM BR CLR 08/07 A3032 RMK AO2 SLP269 T00820069=
METAR KBDL 171155Z 22004KT 10SM FEW250 09/07 A3033 RMK AO2 SLP271 T00870071=
SPECI KBDL 171227Z 06016G24KT 10SM FEW014 08/05 A3035 RMK AO2 WSHFT 1224 FROPA SLP278 T00780051=
METAR KBDL 171255Z 04013G21KT 10SM SCT011 06/03 A3035 RMK AO2 WSHFT 1224 FROPA PRESRR SLP279 T00560030=
METAR KBDL 171355Z 05013G21KT 7SM OVC010 05/02 A3036 RMK AO2 SLP281 T00460019=
METAR KBDL 171455Z 02011G19KT 5SM BR OVC009 04/02 A3037 RMK AO2 SLP284 T00420018=

--- KBDR  41.16N 73.13W  ELEV 9 FT
METAR KBDR 170554Z 22003KT 10SM CLR 11/07 A3021 RMK AO2 SLP229 T01110072=
METAR KBDR 170654Z 23007KT 10SM CLR 10/07 A3021 RMK AO2 SLP232 T01050067=
METAR KBDR 170754Z 21005KT 10SM CLR 10/07 A3022 RMK AO2 SLP234 T01020071=
METAR KBDR 170854Z 20006KT 10SM SCT250 10/07 A3023 RMK AO2 SLP237 T00960073=
METAR KBDR 170954Z 22004KT 10SM CLR 09/07 A3024 RMK AO2 SLP239 T00950072=
METAR KBDR 171054Z 00000KT 6SM BR SCT250 09/08 A3024 RMK AO2 SLP242 T00890077=
METAR KBDR 171154Z 23007KT 10SM FEW220 09/08 A3025 RMK AO2 SLP244 T00930076=
METAR KBDR 171254Z 22006KT 10SM FEW220 10/08 A3026 RMK AO2 SLP247 T01040079=
METAR KBDR 171354Z 22006KT 10SM FEW220 12/08 A3027 RMK AO2 SLP249 T01220079=
METAR KBDR 171454Z 24012KT 10SM SCT250 14/09 A3027 RMK AO2 SLP252 T01350089=

--- KBED  42.47N 71.29W  ELEV 133 FT
METAR KBED 170551Z 23006KT 10SM SCT250 10/06 A3035 RMK AO2 SLP279 T01000063=
METAR KBED 170651Z 24005KT 10SM FEW200 10/07 A3036 RMK AO2 SLP281 T00970067=
METAR KBED 170751Z 23005KT 10SM BKN250 08/06 A3037 RMK AO2 SLP284 T00840062=
SPECI KBED 170819Z 03014G22KT 10SM FEW014 05/03 A3039 RMK AO2 WSHFT 0818 FROPA SLP290 T00540026=
METAR KBED 170851Z 04013G21KT 10SM SCT011 05/02 A3039 RMK AO2 WSHFT 0818 FROPA PRESRR SLP291 T00490024=
METAR KBED 170951Z 04009KT 7SM OVC010 03/01 A3040 RMK AO2 SLP294 T00300007=
METAR KBED 171051Z 03012G20KT 5SM BR OVC009 03/00 A3040 RMK AO2 SLP296 T00260000=
METAR KBED 171151Z 04012G20KT 4SM BR OVC009 02/00 A3041 RMK AO2 SLP299 T00210003=
METAR KBED 171251Z 05010KT 4SM BR OVC008 03/00 A3042 RMK AO2 SLP301 T00270001=
METAR KBED 171351Z 02011KT 4SM BR OVC008 03/01 A3043 RMK AO2 SLP304 T00310009=
METAR KBED 171451Z 05011KT 4SM BR OVC008 03/01 A3043 RMK AO2 SLP306 T00350012=

--- KBGM  42.21N 75.98W  ELEV 1636 FT
METAR KBGM 170554Z 22009KT 10SM FEW200 09/06 A3026 RMK AO2 SLP246 T00890059=
METAR KBGM 170654Z 21009KT 10SM SCT250 09/06 A3026 RMK AO2 SLP248 T00870061=
METAR KBGM 170754Z 19012KT 10SM BKN250 08/05 A3027 RMK AO2 SLP251 T00800054=
METAR KBGM 170854Z 22009KT 10SM BKN250 07/06 A3028 RMK AO2 SLP253 T00740061=
METAR KBGM 170954Z 23009KT 10SM FEW200 07/06 A3028 RMK AO2 SLP256 T00740062=
METAR KBGM 171054Z 24007KT 10SM SCT250 06/06 A3029 RMK AO2 SLP258 T00630059=
METAR KBGM 171154Z 22012KT 10SM SCT250 08/06 A3030 RMK AO2 SLP261 T00750059=
METAR KBGM 171254Z 21012KT 10SM BKN250 09/07 A3031 RMK AO2 SLP263 T00950069=
METAR KBGM 171354Z 20017G25KT 10SM SCT250 13/07 A3031 RMK AO2 SLP266 T01260068=
METAR KBGM 171454Z 23016G24KT 10SM BKN250 12/07 A3032 RMK AO2 SLP268 T01240069=

--- KBOS  42.36N 71.01W  ELEV 20 FT
METAR KBOS 170551Z 20005KT 10SM BKN250 10/06 A3034 RMK AO2 SLP275 T01020062=
METAR KBOS 170651Z 19007KT 10SM BKN250 10/06 A3035 RMK AO2 SLP277 T00980062=
METAR KBOS 170751Z 00000KT 10SM FEW200 09/06 A3036 RMK AO2 SLP280 T00940064=
METAR KBOS 170851Z 20007KT 10SM FEW200 09/06 A3036 RMK AO2 SLP282 T00910065=
METAR KBOS 170951Z 04012G20KT 7SM BKN012 05/02 A3039 RMK AO2 WSHFT 0854 FROPA PRESRR SLP290 T00450016=
METAR KBOS 171051Z 05010KT 5SM BR OVC011 04/01 A3039 RMK AO2 SLP292 T00350006=
METAR KBOS 171151Z 04009KT 5SM BR OVC010 03/01 A3040 RMK AO2 SLP295 T00320007=
METAR KBOS 171251Z 04009KT 4SM BR OVC010 03/01 A3041 RMK AO2 SLP297 T00320006=
METAR KBOS 171351Z 03010KT 4SM BR OVC009 03/01 A3042 RMK AO2 SLP300 T00310011=
METAR KBOS 171451Z 04009KT 3SM -DZ BR OVC009 04/01 A3042 RMK AO2 SLP302 T00350014=

--- KBWI  39.18N 76.67W  ELEV 146 FT
METAR KBWI 170553Z 21004KT 10SM CLR 13/08 A3002 RMK AO2 SLP166 T01260078=
METAR KBWI 170653Z 22003KT 10SM FEW220 12/07 A3003 RMK AO2 SLP169 T01240075=
METAR KBWI 170753Z 23005KT 10SM FEW220 12/08 A3004 RMK AO2 SLP171 T01160077=
METAR KBWI 170853Z 22004KT 10SM FEW250 11/08 A3004 RMK AO2 SLP174 T01100082=
METAR KBWI 170953Z 20003KT 10SM CLR 10/08 A3005 RMK AO2 SLP176 T01040079=
METAR KBWI 171053Z 24004KT 10SM FEW220 10/08 A3006 RMK AO2 SLP179 T01000082=
METAR KBWI 171153Z 23005KT 10SM SCT250 10/09 A3007 RMK AO2 SLP181 T01040086=
METAR KBWI 171253Z 21008KT 10SM SCT250 13/09 A3007 RMK AO2 SLP184 T01250088=
METAR KBWI 171353Z 21009KT 10SM CLR 16/09 A3008 RMK AO2 SLP186 T01550094=
METAR KBWI 171453Z 21008KT 10SM SCT250 18/09 A3009 RMK AO2 SLP189 T01800090=

--- KCON  43.20N 71.50W  ELEV 342 FT
METAR KCON 170555Z 21007KT 6SM BR BKN250 06/05 A3043 RMK AO2 SLP305 T00630053=
METAR KCON 170655Z 21003KT 6SM BR FEW200 06/06 A3044 RMK AO2 SLP308 T00590062=
SPECI KCON 170701Z 06013G21KT 10SM FEW014 04/02 A3045 RMK AO2 WSHFT 0700 FROPA SLP313 T00420020=
METAR KCON 170755Z 04011G19KT 7SM BKN008 03/01 A3046 RMK AO2 WSHFT 0700 FROPA PRESRR SLP315 T00310010=
METAR KCON 170855Z 04010KT 5SM BR OVC008 02/M00 A3047 RMK AO2 SLP318 T00191002=
METAR KCON 170955Z 02011KT 5SM BR OVC007 01/M01 A3048 RMK AO2 SLP320 T00151006=
METAR KCON 171055Z 03010KT 4SM BR OVC006 01/M01 A3048 RMK AO2 SLP323 T00081008=
METAR KCON 171155Z 04013KT 4SM BR OVC006 01/M00 A3049 RMK AO2 SLP325 T00061005=
METAR KCON 171255Z 05008KT 4SM BR OVC006 02/M00 A3050 RMK AO2 SLP328 T00171002=
METAR KCON 171355Z 05010KT 4SM BR OVC006 02/00 A3050 RMK AO2 SLP330 T00170002=
METAR KCON 171455Z 04008KT 4SM BR OVC006 02/00 A3051 RMK AO2 SLP333 T00200003=

--- KDOV  39.13N 75.47W  ELEV 28 FT
METAR KDOV 170556Z 00000KT 10SM FEW250 13/08 A3004 RMK AO2 SLP172 T01270078=
METAR KDOV 170656Z 21004KT 10SM FEW220 12/08 A3004 RMK AO2 SLP174 T01230083=
METAR KDOV 170756Z 23004KT 10SM CLR 12/08 A3005 RMK AO2 SLP177 T01230077=
METAR KDOV 170856Z 21006KT 10SM CLR 12/07 A3006 RMK AO2 SLP179 T01170075=
METAR KDOV 170956Z 22004KT 10SM CLR 11/08 A3007 RMK AO2 SLP182 T01090084=
METAR KDOV 171056Z 22004KT 10SM FEW250 10/08 A3007 RMK AO2 SLP184 T01050081=
METAR KDOV 171156Z 19005KT 10SM FEW220 11/09 A3008 RMK AO2 SLP187 T01130089=
METAR KDOV 171256Z 22006KT 10SM FEW220 13/08 A3009 RMK AO2 SLP189 T01270085=
METAR KDOV 171356Z 21009KT 10SM FEW250 16/09 A3010 RMK AO2 SLP192 T01630092=
METAR KDOV 171456Z 22011KT 10SM FEW250 19/10 A3010 RMK AO2 SLP194 T01860097=

--- KEEN  42.90N 72.27W  ELEV 488 FT
METAR KEEN 170553Z 23003KT 10SM FEW200 09/06 A3039 RMK AO2 SLP292 T00870063=
METAR KEEN 170653Z 22003KT 10SM FEW200 08/06 A3040 RMK AO2 SLP294 T00790058=
METAR KEEN 170753Z 22004KT 6SM BR FEW200 07/06 A3041 RMK AO2 SLP297 T00700059=
METAR KEEN 170853Z 19005KT 6SM BR BKN250 07/06 A3041 RMK AO2 SLP299 T00670064=
SPECI KEEN 170926Z 06013G21KT 10SM FEW014 05/03 A3043 RMK AO2 WSHFT 0924 FROPA SLP306 T00540035=
METAR KEEN 170953Z 03012G20KT 10SM SCT008 03/02 A3044 RMK AO2 WSHFT 0924 FROPA PRESRR SLP307 T00340015=
METAR KEEN 171053Z 02015G23KT 7SM OVC007 02/00 A3044 RMK AO2 SLP309 T00170002=
METAR KEEN 171153Z 04012G20KT 5SM BR OVC006 02/00 A3045 RMK AO2 SLP312 T00160001=
METAR KEEN 171253Z 04012G20KT 5SM BR OVC005 01/00 A3046 RMK AO2 SLP314 T00150001=
METAR KEEN 171353Z 04011KT 4SM BR OVC005 01/00 A3047 RMK AO2 SLP317 T00140002=
METAR KEEN 171453Z 04009KT 4SM BR OVC004 02/01 A3047 RMK AO2 SLP319 T00190005=

--- KEWR  40.69N 74.17W  ELEV 18 FT
METAR KEWR 170556Z 23003KT 10SM CLR 12/07 A3016 RMK AO2 SLP212 T01160071=
METAR KEWR 170656Z 20005KT 10SM CLR 11/08 A3016 RMK AO2 SLP214 T01110079=
METAR KEWR 170756Z 22005KT 10SM FEW250 10/07 A3017 RMK AO2 SLP217 T00990068=
METAR KEWR 170856Z 23006KT 10SM CLR 10/07 A3018 RMK AO2 SLP219 T00970069=
METAR KEWR 170956Z 23003KT 10SM SCT250 10/07 A3018 RMK AO2 SLP222 T00970073=
METAR KEWR 171056Z 21004KT 10SM CLR 10/07 A3019 RMK AO2 SLP224 T00980074=
METAR KEWR 171156Z 23008KT 10SM CLR 10/08 A3020 RMK AO2 SLP227 T00970077=
METAR KEWR 171256Z 00000KT 10SM FEW250 12/08 A3021 RMK AO2 SLP229 T01220079=
METAR KEWR 171356Z 22007KT 10SM CLR 15/09 A3021 RMK AO2 SLP232 T01460089=
METAR KEWR 171456Z 20010KT 10SM FEW250 17/08 A3022 RMK AO2 SLP234 T01750083=

--- KFIT  42.55N 71.76W  ELEV 340 FT
METAR KFIT 170554Z 22004KT 10SM SCT250 09/07 A3036 RMK AO2 SLP281 T00890066=
METAR KFIT 170654Z 00000KT 10SM FEW200 10/06 A3037 RMK AO2 SLP283 T00970064=
METAR KFIT 170754Z 21004KT 10SM SCT250 08/06 A3037 RMK AO2 SLP286 T00780059=
METAR KFIT 170854Z 06013G21KT 10SM FEW014 05/02 A3040 RMK AO2 WSHFT 0848 FROPA PRESRR SLP293 T00460022=
METAR KFIT 170954Z 02011G19KT 7SM BKN008 03/01 A3040 RMK AO2 SLP296 T00330012=
METAR KFIT 171054Z 05012G20KT 5SM BR OVC008 02/00 A3041 RMK AO2 SLP298 T00210004=
METAR KFIT 171154Z 04011KT 5SM BR OVC007 02/M00 A3042 RMK AO2 SLP301 T00221000=
METAR KFIT 171254Z 03009KT 4SM BR OVC006 02/00 A3043 RMK AO2 SLP303 T00180001=
METAR KFIT 171354Z 05008KT 4SM BR OVC006 02/01 A3043 RMK AO2 SLP306 T00220008=
METAR KFIT 171454Z 04010KT 4SM BR OVC006 03/01 A3044 RMK AO2 SLP308 T00270011=

--- KGDM  42.55N 72.02W  ELEV 955 FT
METAR KGDM 170555Z 21004KT 10SM FEW200 08/06 A3036 RMK AO2 SLP280 T00800064=
METAR KGDM 170655Z 22004KT 10SM FEW200 08/06 A3036 RMK AO2 SLP283 T00750060=
METAR KGDM 170755Z 22006KT 10SM BKN250 07/06 A3037 RMK AO2 SLP285 T00650056=
METAR KGDM 170855Z 22003KT 10SM BKN250 07/06 A3038 RMK AO2 SLP288 T00660063=
SPECI KGDM 170915Z 04012G20KT 10SM FEW014 04/03 A3040 RMK AO2 WSHFT 0912 FROPA SLP293 T00440034=
METAR KGDM 170955Z 03014G22KT 10SM SCT003 02/01 A3040 RMK AO2 WSHFT 0912 FROPA PRESRR SLP295 T00190013=
METAR KGDM 171055Z 04012G20KT 7SM OVC002 01/M00 A3041 RMK AO2 SLP298 T00061001=
METAR KGDM 171155Z 05012G20KT 5SM BR OVC001 00/M00 A3042 RMK AO2 SLP300 T00031003=
METAR KGDM 171255Z 06010KT 1/4SM FG VV001 00/M00 A3042 RMK AO2 SLP303 T00011001=
METAR KGDM 171355Z 04010KT 1/8SM FG VV001 01/00 A3043 RMK AO2 SLP305 T00060003=
METAR KGDM 171455Z 03008KT 1/4SM FG VV001 01/01 A3044 RMK AO2 SLP308 T00070007=

--- KGFL  43.34N 73.61W  ELEV 328 FT
METAR KGFL 170552Z 19006KT 10SM BKN250 09/06 A3042 RMK AO2 SLP301 T00870056=
METAR KGFL 170652Z 22007KT 10SM SCT250 08/06 A3043 RMK AO2 SLP303 T00830063=
METAR KGFL 170752Z 20007KT 10SM SCT250 08/05 A3043 RMK AO2 SLP306 T00750054=
METAR KGFL 170852Z 00000KT 6SM BR FEW200 07/07 A3044 RMK AO2 SLP308 T00680066=
METAR KGFL 170952Z 21003KT 6SM BR BKN250 06/06 A3045 RMK AO2 SLP311 T00590059=
SPECI KGFL 171039Z 04015G23KT 10SM FEW014 05/03 A3047 RMK AO2 WSHFT 1036 FROPA SLP318 T00540030=
METAR KGFL 171052Z 05011G19KT 10SM SCT009 04/02 A3047 RMK AO2 WSHFT 1036 FROPA PRESRR SLP318 T00440021=
METAR KGFL 171152Z 04013G21KT 7SM BKN008 02/00 A3048 RMK AO2 SLP321 T00240004=
METAR KGFL 171252Z 05014G22KT 5SM BR OVC008 02/00 A3048 RMK AO2 SLP323 T00190001=
METAR KGFL 171352Z 04009KT 5SM BR OVC007 02/00 A3049 RMK AO2 SLP326 T00190000=
METAR KGFL 171452Z 03011KT 4SM BR OVC006 02/00 A3050 RMK AO2 SLP328 T00170003=

--- KGON  41.33N 72.05W  ELEV 9 FT
METAR KGON 170556Z 19004KT 10SM CLR 10/07 A3023 RMK AO2 SLP238 T01050070=
METAR KGON 170656Z 20005KT 10SM SCT250 11/07 A3024 RMK AO2 SLP240 T01100070=
METAR KGON 170756Z 20005KT 10SM SCT250 10/07 A3025 RMK AO2 SLP243 T01010069=
METAR KGON 170856Z 20007KT 10SM FEW220 09/07 A3025 RMK AO2 SLP245 T00950069=
METAR KGON 170956Z 21003KT 10SM CLR 09/07 A3026 RMK AO2 SLP248 T00890070=
METAR KGON 171056Z 23003KT 6SM BR SCT250 09/07 A3027 RMK AO2 SLP250 T00870074=
METAR KGON 171156Z 21006KT 10SM FEW250 09/08 A3028 RMK AO2 SLP253 T00940076=
SPECI KGON 171213Z 03015G23KT 10SM FEW014 10/07 A3029 RMK AO2 WSHFT 1212 FROPA SLP258 T00960067=
METAR KGON 171256Z 03011G19KT 7SM BKN012 07/05 A3030 RMK AO2 WSHFT 1212 FROPA PRESRR SLP260 T00750047=
METAR KGON 171356Z 05015G23KT 5SM BR OVC011 06/03 A3031 RMK AO2 SLP263 T00640035=
METAR KGON 171456Z 03010KT 5SM BR OVC011 07/03 A3031 RMK AO2 SLP265 T00680034=

--- KHPN  41.07N 73.71W  ELEV 439 FT
METAR KHPN 170552Z 23003KT 10SM FEW220 11/07 A3019 RMK AO2 SLP224 T01050071=
METAR KHPN 170652Z 23005KT 10SM CLR 10/07 A3020 RMK AO2 SLP227 T00950071=
METAR KHPN 170752Z 19003KT 10SM CLR 09/07 A3021 RMK AO2 SLP229 T00930069=
METAR KHPN 170852Z 24003KT 10SM CLR 09/07 A3021 RMK AO2 SLP232 T00910072=
METAR KHPN 170952Z 20003KT 6SM BR CLR 08/07 A3022 RMK AO2 SLP234 T00830070=
METAR KHPN 171052Z 21003KT 6SM BR FEW250 08/08 A3023 RMK AO2 SLP237 T00800076=
METAR KHPN 171152Z 24006KT 6SM BR FEW250 08/08 A3024 RMK AO2 SLP239 T00820075=
METAR KHPN 171252Z 21007KT 10SM CLR 11/07 A3024 RMK AO2 SLP242 T01050073=
METAR KHPN 171352Z 22010KT 10SM FEW250 13/08 A3025 RMK AO2 SLP244 T01290083=
METAR KHPN 171452Z 20007KT 10SM FEW250 16/08 A3026 RMK AO2 SLP247 T01600082=

--- KHVN  41.26N 72.89W  ELEV 12 FT
METAR KHVN 170554Z 22004KT 10SM CLR 11/07 A3022 RMK AO2 SLP233 T01090073=
METAR KHVN 170654Z 19004KT 10SM FEW250 11/07 A3023 RMK AO2 SLP236 T01100071=
METAR KHVN 170754Z 23008KT 10SM FEW250 10/07 A3023 RMK AO2 SLP238 T01040072=
METAR KHVN 170854Z 00000KT 10SM CLR 10/07 A3024 RMK AO2 SLP241 T01020072=
METAR KHVN 170954Z 21006KT 10SM FEW250 09/07 A3025 RMK AO2 SLP243 T00930071=
METAR KHVN 171054Z 23004KT 10SM FEW220 09/07 A3026 RMK AO2 SLP246 T00920072=
METAR KHVN 171154Z 20009KT 10SM CLR 09/08 A3026 RMK AO2 SLP248 T00910076=
METAR KHVN 171254Z 23007KT 10SM FEW220 10/08 A3027 RMK AO2 SLP251 T01020077=
METAR KHVN 171354Z 19010KT 10SM FEW250 12/08 A3028 RMK AO2 SLP253 T01200081=
SPECI KHVN 171433Z 03014G22KT 10SM FEW014 10/07 A3030 RMK AO2 WSHFT 1430 FROPA SLP260 T01050072=
METAR KHVN 171454Z 04013G21KT 10SM SCT012 09/06 A3030 RMK AO2 WSHFT 1430 FROPA PRESRR SLP261 T00860057=

--- KHYA  41.67N 70.28W  ELEV 54 FT
METAR KHYA 170551Z 22006KT 10SM SCT250 10/06 A3027 RMK AO2 SLP251 T01010064=
METAR KHYA 170651Z 21004KT 10SM CLR 10/07 A3028 RMK AO2 SLP253 T01040067=
METAR KHYA 170751Z 20006KT 10SM FEW250 10/07 A3028 RMK AO2 SLP256 T00990069=
METAR KHYA 170851Z 22005KT 10SM SCT250 09/07 A3029 RMK AO2 SLP258 T00900069=
SPECI KHYA 170933Z 04013G21KT 10SM FEW014 08/05 A3031 RMK AO2 WSHFT 0930 FROPA SLP265 T00770049=
METAR KHYA 170951Z 02012G20KT 10SM SCT012 06/04 A3031 RMK AO2 WSHFT 0930 FROPA PRESRR SLP266 T00620037=
METAR KHYA 171051Z 03013G21KT 7SM OVC011 05/02 A3032 RMK AO2 SLP268 T00460019=
METAR KHYA 171151Z 03010KT 5SM BR OVC010 04/02 A3033 RMK AO2 SLP271 T00380015=
METAR KHYA 171251Z 05010KT 5SM BR OVC010 04/02 A3034 RMK AO2 SLP273 T00390015=
METAR KHYA 171351Z 05009KT 4SM BR OVC009 04/02 A3034 RMK AO2 SLP276 T00370017=
METAR KHYA 171451Z 05010KT 3SM -DZ BR OVC009 04/02 A3035 RMK AO2 SLP278 T00400018=

--- KILG  39.68N 75.61W  ELEV 80 FT
METAR KILG 170552Z 21007KT 10SM CLR 13/08 A3007 RMK AO2 SLP182 T01270076=
METAR KILG 170652Z 21005KT 10SM SCT250 12/08 A3007 RMK AO2 SLP184 T01160077=
METAR KILG 170752Z 22006KT 10SM FEW220 11/08 A3008 RMK AO2 SLP187 T01100076=
METAR KILG 170852Z 00000KT 10SM FEW250 11/08 A3009 RMK AO2 SLP189 T01060083=
METAR KILG 170952Z 22005KT 10SM CLR 10/07 A3010 RMK AO2 SLP192 T01010075=
METAR KILG 171052Z 22004KT 10SM FEW220 10/08 A3010 RMK AO2 SLP194 T01040085=

… (the rest is in the original file)
```

## upper\_air\_17Mar2026\_12Z.txt

[Open the file](inputs/upper_air_17Mar2026_12Z.txt) · text, 11 KB

```
UPPER AIR DATA - DECODED   17 MAR 2026
HEIGHTS ABOVE MEAN SEA LEVEL.  WIND DEGREES TRUE.
RAOB 12Z PLUS AMDAR PROFILES RECEIVED BEFORE 1500Z
KBUF 12Z NOT RECEIVED (GROUND EQUIPMENT)

==================================================================
KGYX 74389 GRAY ME 43.89N 70.25W ELEV 410 FT  17/12Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1021.2     125     410       0.3    -0.4     30        9
    1002.4     274     900      -0.7    -0.7     35       14
     998.6     305    1000      -0.7    -0.9     35       15
     979.7     457    1500      -1.7    -1.7     40       20
     961.1     610    2000      -2.1    -2.3     45       19
     950.2     701    2300      -2.5    -2.7     50       18
     942.9     762    2500      -1.1    -2.0     65       15
     932.2     853    2800       1.4    -1.0     95       12
     925.2     914    3000       2.9    -0.2    110        9
     908.1    1067    3500       6.8     1.5    155       13
     891.5    1219    4000       6.6     1.0    200       17
     859.0    1524    5000       6.2     0.0    210       21
     827.6    1829    6000       4.7    -2.4    225       24
     797.2    2134    7000       2.6    -4.8    235       28
     753.2    2591    8500      -0.1    -8.4    240       32
     711.2    3048   10000      -3.4   -12.0    250       36
     658.1    3658   12000      -7.5   -16.8    250       41
     608.3    4267   14000     -11.6   -21.6    250       45
     511.5    5578   18300     -19.8   -32.0    255       55
     411.3    7163   23500     -31.6   -43.6    260       67
     308.5    9144   30000     -45.8   -58.0    260       82

==================================================================
KALB 72518 ALBANY NY 42.69N 73.83W ELEV 305 FT  17/12Z (RELEASE 1106Z)
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1018.4      93     305       7.2     6.5    205        4
    1011.1     152     500       7.8     6.4    205        6
    1003.7     213     700       8.6     6.4    210        8
     992.7     305    1000      10.1     6.3    210       12
     978.3     427    1400      12.9     6.2    215       16
     974.8     457    1500      12.6     6.1    215       17
     957.2     610    2000      12.7     5.8    220       19
     940.0     762    2500      13.0     5.4    220       22
     923.1     914    3000      12.9     5.0    225       24
     890.2    1219    4000      11.9     4.0    230       26
     858.3    1524    5000      10.5     3.0    230       27
     827.4    1829    6000       8.4     0.4    235       29
     797.3    2134    7000       6.0    -2.2    240       31
     753.8    2591    8500       2.2    -6.1    245       33
     712.2    3048   10000      -1.3   -10.0    250       36
     659.5    3658   12000      -5.8   -14.8    250       40
     609.9    4267   14000      -9.9   -19.6    250       44
     513.3    5578   18300     -18.6   -30.0    255       53
     413.2    7163   23500     -30.3   -42.0    255       64
     310.3    9144   30000     -45.0   -57.0    260       78

==================================================================
KOKX 72501 UPTON NY 40.87N 72.86W ELEV 66 FT  17/12Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1022.9      20      66       8.4     7.6    215        6
    1010.4     122     400       9.4     7.5    215        9
    1006.7     152     500      10.1     7.4    215       10
     988.5     305    1000      13.5     7.2    220       15
     985.0     335    1100      14.0     7.2    220       16
     970.9     457    1500      14.2     6.9    220       20
     953.5     610    2000      14.5     6.6    225       21
     936.5     762    2500      15.0     6.3    225       23
     919.8     914    3000      15.3     6.0    230       24
     887.2    1219    4000      14.0     5.0    235       25
     855.6    1524    5000      12.0     4.0    235       26
     824.9    1829    6000       9.6     1.4    240       28
     795.1    2134    7000       7.4    -1.2    240       30
     751.9    2591    8500       3.8    -5.1    245       32
     710.6    3048   10000      -0.0    -9.0    250       35
     658.2    3658   12000      -4.5   -13.8    250       39
     608.9    4267   14000      -8.9   -18.6    250       43
     512.9    5578   18300     -17.4   -29.0    255       51
     413.3    7163   23500     -29.1   -41.0    260       61
     310.8    9144   30000     -44.1   -56.0    260       74

==================================================================
KIAD 72403 STERLING VA 38.98N 77.48W ELEV 295 FT  17/12Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1008.8      90     295       9.1     7.4    200        4
    1001.2     152     500      10.7     7.3    205        7
     994.0     213     700      12.1     7.2    205       10
     983.2     305    1000      13.9     7.1    210       14
     972.7     396    1300      15.6     7.0    215       18
     965.7     457    1500      15.5     6.9    215       21
     948.5     610    2000      16.3     6.7    220       22
     931.7     762    2500      16.3     6.5    225       24
     915.1     914    3000      16.5     6.3    230       25
     882.9    1219    4000      14.9     5.3    235       26
     851.6    1524    5000      13.4     4.4    240       26
     821.2    1829    6000      11.1     1.9    240       28
     791.6    2134    7000       8.9    -0.6    245       29
     748.8    2591    8500       5.1    -4.3    250       32
     707.8    3048   10000       1.5    -8.0    250       34
     655.9    3658   12000      -3.3   -12.8    255       38
     607.0    4267   14000      -7.7   -17.6    255       41
     511.7    5578   18300     -16.3   -28.0    255       49
     412.8    7163   23500     -28.1   -40.0    260       58
     310.8    9144   30000     -42.9   -55.0    265       70

==================================================================
KWAL 72402 WALLOPS ISLAND VA 37.94N 75.46W ELEV 40 FT  17/12Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1019.4      12      40       9.8     8.8    210        5
    1002.4     152     500      12.6     8.4    215        9
     988.1     274     900      15.4     8.0    215       13
     984.5     305    1000      15.5     7.9    215       14
     967.0     457    1500      15.7     7.6    220       19
     949.8     610    2000      15.7     7.2    225       20
     932.9     762    2500      16.1     6.9    225       22
     916.3     914    3000      16.2     6.5    230       23
     884.0    1219    4000      14.6     5.5    235       24
     852.6    1524    5000      13.4     4.5    240       24
     822.1    1829    6000      10.8     2.0    245       26
     792.5    2134    7000       8.7    -0.5    245       27
     749.7    2591    8500       5.2    -4.2    250       30
     708.7    3048   10000       1.6    -8.0    255       32
     656.8    3658   12000      -2.8   -12.8    255       35
     607.9    4267   14000      -7.0   -17.6    255       39
     512.6    5578   18300     -15.6   -28.0    260       46
     413.6    7163   23500     -27.6   -40.0    260       55
     311.6    9144   30000     -42.4   -55.0    265       66

==================================================================
KPIT 72520 PITTSBURGH PA 40.53N 80.22W ELEV 1180 FT  17/12Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
     974.6     360    1180       9.9     7.0    195        6
     963.3     457    1500      12.0     6.8    200       13
     952.9     549    1800      13.9     6.7    210       20
     946.0     610    2000      14.4     6.5    210       25
     929.1     762    2500      14.5     6.3    220       28
     912.5     914    3000      15.3     6.0    225       30
     880.2    1219    4000      13.9     5.2    230       32
     848.9    1524    5000      12.9     4.5    235       33
     818.5    1829    6000      10.4     2.2    240       35
     789.0    2134    7000       8.1    -0.1    240       37
     746.2    2591    8500       4.0    -3.6    245       39
     705.2    3048   10000       0.4    -7.0    250       42
     653.3    3658   12000      -4.3   -11.8    250       46
     604.3    4267   14000      -9.0   -16.6    250       50
     509.0    5578   18300     -17.9   -27.0    255       59
     410.0    7163   23500     -29.6   -39.4    255       70
     308.1    9144   30000     -44.5   -55.0    260       84

==================================================================
AMDAR KBOS DESCENT 1416-1427Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1028.6       6      20       3.6     1.3     40       10
    1017.8      91     300       3.1     1.2     40       14
    1006.4     183     600       2.1     1.0     45       18
     995.1     274     900       1.0     0.9     45       22
     980.1     396    1300       0.7     0.2     50       21
     969.0     488    1600      -0.3    -0.3     55       20
     958.0     579    1900      -0.4    -0.8     55       19
     947.2     671    2200       1.5     0.0     90       14
     933.1     792    2600       4.8     1.1    140       10
     916.0     945    3100       8.7     2.5    180       14
     886.1    1219    4000       8.1     1.8    215       19
     854.0    1524    5000       7.5     1.0    220       22
     792.7    2134    7000       3.8    -3.8    230       27
     707.5    3048   10000      -2.8   -11.0    250       35

==================================================================
AMDAR KBDL ASCENT 1438-1449Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1022.5      53     173       4.4     2.0     45       12
    1010.1     152     500       3.3     1.8     45       16
     995.0     274     900       2.6     1.6     50       20
     980.1     396    1300       1.6     1.2     50       18
     965.4     518    1700       1.1     0.9     55       17
     954.6     610    2000       3.6     1.7    100       13
     940.4     732    2400       6.6     2.7    150       10
     923.3     884    2900      10.6     4.0    190       16
     886.8    1219    4000       9.9     3.0    220       22
     854.9    1524    5000       9.2     2.0    225       24
     793.9    2134    7000       5.1    -2.8    235       28
     708.9    3048   10000      -1.7   -10.0    250       35

==================================================================
AMDAR KPHL ASCENT 1405-1415Z
   PRES_MB   HGT_M  HGT_FT    TEMP_C  DWPT_C   WDIR  WSPD_KT
    1020.9      11      36      15.8     8.6    215       10
    1004.0     152     500      14.6     8.2    215       13
     989.6     274     900      15.2     7.7    220       16
     979.0     366    1200      15.3     7.4    220       19
     951.3     610    2000      15.6     6.9    225       22
     917.7     914    3000      16.0     6.2    230       24
     885.3    1219    4000      14.6     5.2    235       25
     853.9    1524    5000      13.1     4.2    240       26
     793.7    2134    7000       8.2    -0.7    245       29
     709.5    3048   10000       0.6    -8.0    250       34
```
