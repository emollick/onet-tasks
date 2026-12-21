# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ADCP\_meas\_87\_HKVO1\_20261014.pdf

[Open the file](inputs/ADCP_meas_87_HKVO1_20261014.pdf) · PDF, 4 KB

```
HCCD Discharge Measurement Summary (ADCP, moving boat)
Site
102  HKVO1  Harker Creek at Vance Mill Road
Meas. no.
87
Date
Wed Oct 14, 2026
Party
E. Rios, P. Abernathy
Start / end
02:38 / 03:06 EDT
Mid-time
02:52 EDT
Method
Tethered boat, upstream bridge rail
Boat reference
GPS (VTG)
Moving bed test
Loop, 02:29 to 02:35. Moving bed found
Edges
Sloping, 0.35
Compass cal.
02:24, passed
Rated
Good (5%)
Transects
No.
Dir.
Start
End
Ens.
Width
ft
Area
sq ft
Vel.
ft/s
Top
cfs
Meas.
cfs
Bottom
cfs
Left
cfs
Right
cfs
Total
cfs
1
L to R
02:38
02:44
322
143.1
987
5.58
948
3,806
650
61
47
5,512
2
R to L
02:45
02:51
341
144.0
1003
5.67
961
3,928
688
60
51
5,688
3
L to R
02:53
02:59
335
143.6
992
5.61
968
3,834
651
62
46
5,561
4
R to L
03:00
03:06
338
144.3
1001
5.63
959
3,892
677
61
50
5,639
Mean
143.8
996
5.62
5,600
COV of total discharge 1.4%. All four transects used.
Gage height during measurement, ft
EDT
Staff
Recorder
02:38
16.91
16.91
02:52
17.05
17.05
03:06
17.14
17.14
Mean
17.03
17.03
Remarks
Heavy drift on the downstream pier, partly blocking the right span and holding water up at the gage. Section upstream
of it is clean. Creek rising slowly through the measurement.
Office use
Rated discharge, cfs
Percent difference
New shift, ft
In effect from
```

## FD-3\_flood\_bulletins\_and\_SHEF.docx

[Open the file](inputs/FD-3_flood_bulletins_and_SHEF.docx) · Word document, 37 KB

#### Harker Creek Conservancy District

**Procedure FD-3: Flood bulletins and data to NWS and County EMA**  
Rev. 5, March 9, 2026. A. Hunter, District Manager

##### 1. What goes out

- During a flood event we issue a bulletin every 6 hours, with data as of 00:00, 06:00, 12:00 and 18:00 local time.

- Each issue is two files: the bulletin (PDF) for County EMA, NWS and our own staff, and the SHEF file (plain text) for NWS.

- File names: HCCD_Bulletin_NN_YYYYMMDD_HHMMEDT.pdf and HCCD_YYYYMMDD_HHMMZ_shef.txt, using the data time.

- We report what the gages read. We do not forecast crests. NWS does that.

##### 2. Stage

- The base station export is in UTC and holds raw values. Apply any correction from the field log before using the data.

- Stage to 0.01 ft. Elevation is gage datum plus stage.

- 1-hour change is the reading at the data time minus the reading one hour before. 0.10 ft or more either way is Rising or Falling. Less than that is Steady.

- Highest this event: highest 15-minute reading since the event opened. If it repeats, give the first time.

- A level is crossed at the first 15-minute reading at or above it. It is fallen below at the first reading under it.

- If telemetry is out at the data time, use a staff reading taken within 30 minutes of it. Mark it "staff" with its time, and leave the 1-hour change blank.

##### 3. Flow

- Add the shift to the gage height, enter the rating, and take a straight line between table rows. Round to 3 significant figures.

- Compare each flood measurement with the flow from the rating with the shift then in use, at the mean gage height of the measurement. Report the percent difference.

- If the difference is more than 5 percent, work out a new shift: the rating stage for the measured flow, minus the mean gage height, to 0.01 ft. The new shift replaces the old one for all readings from the mid-time of the measurement on. Readings before that keep the old shift.

##### 4. Rain and basin

- Rain totals are differences of the accumulator. If a rain gage is out, give the total since the event opened up to its last report, with the time, and leave the other columns blank.

- Basin storage comes from the capacity table, to the nearest ac-ft. Percent is storage now over storage at the emergency spillway crest, to the nearest whole percent.

##### 5. Bulletin

- Keep the layout of the last bulletin: summary, stream gages, basin, levels crossed since the last bulletin, rain, hydrographs for the NWS forecast points from the opening of the event, data notes, next bulletin.

- In the summary, put the most serious site first. For any site at Minor or higher, or a basin notice level, say what is affected, from the Thresholds sheet.

- Data notes list flood measurements, shift changes, gage corrections and outages.

- If a correction changes something in a bulletin already issued, say so in the data notes, with the old and new values.

##### 6. SHEF file

- Same layout as the last file. Times in Z. One .E line per site and element, hourly values on the hour, from the hour after the last file through the data time.

- HG stage in ft, QR flow in kcfs to 3 decimals, HP pool elevation in ft, PPH rain in the hour ending at that time.

- Hours with no telemetry go as M. Send a staff reading on its own .A line at the time it was read, for example:  
  .A HKSO1 20260404 Z DH1325/HG 4.12/QR 0.258

- If a correction changes hours already sent, send those hours again on .ER lines (same form as .E) at the end of the file. Resend only what changed.

## HCCD\_20261014\_0400Z\_shef.txt

[Open the file](inputs/HCCD_20261014_0400Z_shef.txt) · text, 1 KB

```
: HARKER CREEK CONSERVANCY DISTRICT  CINCINNATI OH
: BULLETIN 2  DATA THROUGH 0400Z 14 OCT 2026  PROVISIONAL
: HG FT  QR KCFS  HP FT NAVD88  PPH IN
.E HKSO1 20261013 Z DH23/HG/DIH1/1.65/2.13/3.27/5.28/7.30/9.30
.E HKSO1 20261013 Z DH23/QR/DIH1/0.021/0.046/0.146/0.462/0.962/1.640
.E HKSO1 20261013 Z DH23/PPH/DIH1/0.16/0.19/0.52/0.62/0.72/0.55
.E HKVO1 20261013 Z DH23/HG/DIH1/2.34/3.19/4.88/7.68/10.45/12.97
.E HKVO1 20261013 Z DH23/QR/DIH1/0.065/0.141/0.385/1.070/2.100/3.360
.E HKVO1 20261013 Z DH23/PPH/DIH1/0.28/0.15/0.40/0.57/0.56/0.42
.E HKLO1 20261013 Z DH23/HG/DIH1/2.62/3.28/4.85/7.57/10.25/12.76
.E WFHO1 20261013 Z DH23/HG/DIH1/1.88/2.60/4.17/6.56/8.51/10.35
.E WFHO1 20261013 Z DH23/QR/DIH1/0.053/0.116/0.342/0.911/1.570/2.370
.E WFHO1 20261013 Z DH23/PPH/DIH1/0.23/0.18/0.76/0.74/0.85/0.73
.E SUTO1 20261013 Z DH23/HG/DIH1/1.71/2.14/3.31/5.48/6.16/6.32
.E SUTO1 20261013 Z DH23/QR/DIH1/0.021/0.041/0.131/0.438/0.573/0.607
.E SUTO1 20261013 Z DH23/PPH/DIH1/0.19/0.12/0.30/0.62/0.51/0.46
.E PELO1 20261013 Z DH23/HG/DIH1/1.92/2.62/3.19/3.60/3.96/4.21
.E PELO1 20261013 Z DH23/QR/DIH1/0.022/0.053/0.089/0.120/0.150/0.174
.E RDGO1 20261013 Z DH23/HP/DIH1/685.63/686.72/688.16/691.22/694.76/698.12
.E RDGO1 20261013 Z DH23/PPH/DIH1/0.24/0.19/0.32/0.72/0.61/0.61
```

## HCCD\_Bulletin\_02\_20261014\_0000EDT.docx

[Open the file](inputs/HCCD_Bulletin_02_20261014_0000EDT.docx) · Word document, 113 KB

#### Harker Creek Conservancy District - Flood Bulletin No. 2

**Data as of 00:00 EDT Wednesday, October 14, 2026 (0400Z)** Issued 00:50 EDT Prepared by J. Ryan  
To: NWS Wilmington hydrology desk (K. Jordan); Hamilton County EMA duty desk (C. Parker); HCCD staff  
All data are provisional. All times EDT. Event opened 13:00 Tue Oct 13. HCCD reports observations only; river forecasts come from NWS Wilmington.

##### Summary

- All six stream gages are above Action stage and rising. No gage has reached Minor.

- West Fork at Dunlop Pike (10.35 ft) is closest to Minor, 0.15 ft below. Harker Creek at Vance Mill Road is 0.53 ft below Minor and rose 2.52 ft in the last hour.

- Ridgeway Basin is at 698.12 ft, 24% of storage at spillway crest, up 3.36 ft in the last hour. Below Notice 1.

- Rain since the event opened is 2.65 to 4.13 in. Heaviest is at Dunlop Pike. Rain is still falling at 0.4 to 0.7 in per hour.

##### Stream gages

| **Gage**                                      | **Stage, ft** | **Elev., ft NAVD88** | **Flow, cfs** | **1-h change, ft** | **Trend** | **Highest this event, ft** | **Level** | **Feet to next level** |
|-----------------------------------------------|---------------|----------------------|---------------|--------------------|-----------|----------------------------|-----------|------------------------|
| Harker Creek at Stillwell Road (HKSO1)        | 9.30          | 651.48               | 1,640         | +2.00              | Rising    | 9.30 Wed 00:00             | Action    | 0.90 to Minor          |
| Harker Creek at Vance Mill Road (HKVO1)       | 12.97         | 574.70               | 3,360         | +2.52              | Rising    | 12.97 Wed 00:00            | Action    | 0.53 to Minor          |
| Harker Creek at Lockard Avenue (HKLO1)        | 12.76         | 480.96               | stage only    | +2.51              | Rising    | 12.76 Wed 00:00            | Action    | 3.24 to Minor          |
| West Fork Harker Creek at Dunlop Pike (WFHO1) | 10.35         | 665.75               | 2,370         | +1.84              | Rising    | 10.35 Wed 00:00            | Action    | 0.15 to Minor          |
| Sutter Run at Mill Hill Drive (SUTO1)         | 6.32          | 595.38               | 607           | +0.16              | Rising    | 6.32 Wed 00:00             | Action    | 0.18 to Minor          |
| Pell Run below Ridgeway Dam (PELO1)           | 4.21          | 652.98               | 174           | +0.25              | Rising    | 4.21 Wed 00:00             | Action    | 1.79 to Minor          |

##### Ridgeway Detention Basin (RDGO1)

| **Pool elev., ft NAVD88** | **1-h change, ft** | **Trend** | **Storage, ac-ft** | **% of storage at spillway crest** | **Feet below spillway crest (712.0)** | **Highest this event, ft** | **Level**      |
|---------------------------|--------------------|-----------|--------------------|------------------------------------|---------------------------------------|----------------------------|----------------|
| 698.12                    | +3.36              | Rising    | 238                | 24%                                | 13.88                                 | 698.12 Wed 00:00           | Below Notice 1 |

##### Levels crossed since the last bulletin (18:00 Tue)

| **Time**  | **Gage**                              | **Level**     | **Crossing** | **Reading, ft** |
|-----------|---------------------------------------|---------------|--------------|-----------------|
| Tue 22:00 | Sutter Run at Mill Hill Drive         | Action (5.0)  | reached      | 5.48            |
| Tue 23:00 | Harker Creek at Vance Mill Road       | Action (10.0) | reached      | 10.45           |
| Tue 23:00 | West Fork Harker Creek at Dunlop Pike | Action (8.0)  | reached      | 8.51            |
| Tue 23:00 | Pell Run below Ridgeway Dam           | Action (3.9)  | reached      | 3.96            |
| Tue 23:30 | Harker Creek at Stillwell Road        | Action (8.0)  | reached      | 8.34            |
| Tue 23:45 | Harker Creek at Lockard Avenue        | Action (12.0) | reached      | 12.12           |

##### Rain, inches

| **Gage**                              | **Last 1 h** | **Last 3 h** | **Last 6 h** | **Last 24 h** | **Since event opened** |
|---------------------------------------|--------------|--------------|--------------|---------------|------------------------|
| Harker Creek at Stillwell Road        | 0.55         | 1.89         | 2.76         | 3.49          | 3.25                   |
| Harker Creek at Vance Mill Road       | 0.42         | 1.55         | 2.38         | 3.01          | 2.79                   |
| West Fork Harker Creek at Dunlop Pike | 0.73         | 2.32         | 3.49         | 4.39          | 4.13                   |
| Sutter Run at Mill Hill Drive         | 0.46         | 1.59         | 2.20         | 2.90          | 2.65                   |
| Ridgeway Detention Basin (pool)       | 0.61         | 1.94         | 2.69         | 3.48          | 3.24                   |

##### Hydrographs at the NWS forecast points

(picture)

##### Data notes

- Harker Creek at Vance Mill Road: staff checked 19:42 Tue, agrees with the recorder.

- Harker Creek at Lockard Avenue is stage only (Ohio River backwater).

- Ratings and shifts are those in the station tables. No measurements yet this event.

Next bulletin: data as of 06:00 EDT Wednesday, October 14. HCCD flood room 513-555-0142

## HCCD\_station\_tables.xlsx

[Open the file](inputs/HCCD_station_tables.xlsx) · Excel workbook, 27 KB

**Sheet: Stations**

| HCCD gage network - station list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Revised 2026-08-19  EMR |   |   |   |   |   |   |   |
| Site | NWS ID | Gage | Drainage area, sq mi | Gage datum, ft NAVD88 | Rain gage | Current rating no. | Notes |
| 101 | HKSO1 | Harker Creek at Stillwell Road | 14.2 | 642.18 | Y | 6 | Radar. Staff on LB wingwall. |
| 102 | HKVO1 | Harker Creek at Vance Mill Road | 34.6 | 561.73 | Y | 9 | NWS forecast point. Bubbler. Bridge measurements from upstream rail. |
| 103 | HKLO1 | Harker Creek at Lockard Avenue | 52.3 | 468.2 | N | none | NWS forecast point. Radar. Stage only: backwater from the Ohio River, no rating. |
| 104 | WFHO1 | West Fork Harker Creek at Dunlop Pike | 11.8 | 655.4 | Y | 4 | Submersible PT in 2-in conduit on RB abutment. Staff on RB abutment. |
| 105 | SUTO1 | Sutter Run at Mill Hill Drive | 3.1 | 589.06 | Y | 7 | Submersible PT. Radio box on LB headwall, low. |
| 106 | PELO1 | Pell Run below Ridgeway Dam | 6.6 | 648.77 | N | 3 | Bubbler. Flow is mostly basin release. |
| 107 | RDGO1 | Ridgeway Detention Basin (pool) | 6.4 | n/a | Y | Capacity table | Dry basin, ungated conduit. Reads pool elevation direct in NAVD88, no datum to add. |

**Sheet: Thresholds**

| Flood stages and basin notice levels |   |   |   |   |
|---|---|---|---|---|
| Stages are gage height, ft. Site 107 is pool elevation, ft NAVD88. A level is reached when the reading is at or above it. |   |   |   |   |
| Site | NWS ID | Level | Stage or elevation, ft | What happens |
| 101 | HKSO1 | Action | 8 | Field crew on call |
| 101 | HKSO1 | Minor | 10.2 | Water on Stillwell Rd shoulder, north approach |
| 101 | HKSO1 | Moderate | 12 | Stillwell Rd under water at north approach; close road |
| 101 | HKSO1 | Major | 14.5 | Water at first floor, 3 houses on Stillwell Ct |
| 102 | HKVO1 | Action | 10 | Field crew on call |
| 102 | HKVO1 | Minor | 13.5 | Vance Mill Park lower lot and ball fields under water |
| 102 | HKVO1 | Moderate | 16.5 | Vance Mill Rd under water east of bridge; close road |
| 102 | HKVO1 | Major | 19 | Water at low chord of Vance Mill Rd bridge |
| 103 | HKLO1 | Action | 12 | Close flap gate at Lockard Ave storm outfall |
| 103 | HKLO1 | Minor | 16 | Lockard Ave boat ramp and lower Front St under water |
| 103 | HKLO1 | Moderate | 20 | Front St closed, Lockard Ave to Pruitt St; first yards and basements |
| 103 | HKLO1 | Major | 24 | Water at first floor, 22 buildings on Front St; evacuation zone A |
| 104 | WFHO1 | Action | 8 | Field crew on call |
| 104 | WFHO1 | Minor | 10.5 | Water on Dunlop Pike pull-off and farm lane |
| 104 | WFHO1 | Moderate | 12.5 | Dunlop Pike under water at sag south of bridge; close road |
| 104 | WFHO1 | Major | 14 | Water at Dunlop Pike bridge deck |
| 105 | SUTO1 | Action | 5 | Field crew on call |
| 105 | SUTO1 | Minor | 6.5 | Mill Hill Dr culvert surcharged; water in street |
| 105 | SUTO1 | Moderate | 8 | Mill Hill Dr closed; basements, 6 houses |
| 106 | PELO1 | Action | 3.9 | Walk the outlet channel |
| 106 | PELO1 | Minor | 6 | Ridgeway Trail footbridge under water |
| 107 | RDGO1 | Notice 1 | 700 | Basin operator on site |
| 107 | RDGO1 | Notice 2 | 706 | 24-hour watch on the dam; tell County EMA |
| 107 | RDGO1 | Spillway | 712 | Emergency spillway crest; spillway flows, dam EAP opens |

**Sheet: Shifts**

| Shifts in use |   |   |   |   |
|---|---|---|---|---|
| Shift is added to gage height before entering the rating. |   |   |   |   |
| Site | NWS ID | Shift, ft | In effect since | Basis |
| 101 | HKSO1 | -0.06 | 2026-06-11 | Meas. 64 |
| 102 | HKVO1 | 0.04 | 2026-07-22 | Meas. 86 |
| 104 | WFHO1 | 0 | 2026-03-30 | Meas. 51, checks rating |
| 105 | SUTO1 | -0.1 | 2026-08-05 | Meas. 39, cobble bar at control |
| 106 | PELO1 | 0 | 2025-11-18 | Meas. 28, checks rating |

**Sheet: Rating\_101**

| HKSO1  Harker Creek at Stillwell Road |   |
|---|---|
| Rating no. 6. Gage height plus shift, ft, to discharge, cfs. |   |
| Stage, ft | Discharge, cfs |
| 0.7 | 0.2 |
| 0.8 | 0.81 |
| 0.9 | 1.85 |
| 1 | 3.3 |
| 1.1 | 5.18 |
| 1.2 | 7.48 |
| 1.3 | 10.2 |
| 1.4 | 13.4 |
| 1.5 | 17 |
| 1.6 | 21 |
| 1.7 | 25.5 |
| 1.8 | 30.4 |
| 1.9 | 35.7 |
| 2 | 41.4 |
| 2.1 | 47.6 |
| 2.2 | 54.3 |
| 2.3 | 61.3 |
| 2.4 | 68.8 |
| 2.5 | 76.8 |
| 2.6 | 85.2 |
| 2.7 | 94 |
| 2.8 | 103 |
| 2.9 | 113 |
| 3 | 123 |
| 3.1 | 134 |
| 3.2 | 145 |
| 3.3 | 156 |
| 3.4 | 168 |
| 3.5 | 180 |
| 3.6 | 193 |
| 3.7 | 206 |
| 3.8 | 220 |
| 3.9 | 234 |
| 4 | 249 |
| 4.1 | 264 |
| 4.2 | 279 |
| 4.3 | 295 |
| 4.4 | 311 |
| 4.5 | 328 |
| 4.6 | 345 |
| 4.7 | 363 |
| 4.8 | 381 |
| 4.9 | 400 |
| 5 | 419 |
| 5.1 | 438 |
| 5.2 | 458 |
| 5.3 | 478 |
| 5.4 | 499 |
| 5.5 | 520 |
| 5.6 | 542 |
| 5.7 | 564 |
| 5.8 | 587 |
| 5.9 | 610 |
| 6 | 633 |
| 6.1 | 657 |
| 6.2 | 682 |
| 6.3 | 706 |

… (137 more rows in the original file)

**Sheet: Rating\_102**

| HKVO1  Harker Creek at Vance Mill Road |   |
|---|---|
| Rating no. 9. Gage height plus shift, ft, to discharge, cfs. |   |
| Stage, ft | Discharge, cfs |
| 0.6 | 0.15 |
| 0.7 | 0.62 |
| 0.8 | 1.43 |
| 0.9 | 2.6 |
| 1 | 4.14 |
| 1.1 | 6.05 |
| 1.2 | 8.33 |
| 1.3 | 11 |
| 1.4 | 14.1 |
| 1.5 | 17.5 |
| 1.6 | 21.3 |
| 1.7 | 25.6 |
| 1.8 | 30.2 |
| 1.9 | 35.2 |
| 2 | 40.7 |
| 2.1 | 46.5 |
| 2.2 | 52.8 |
| 2.3 | 59.4 |
| 2.4 | 66.5 |
| 2.5 | 74 |
| 2.6 | 81.9 |
| 2.7 | 90.2 |
| 2.8 | 99 |
| 2.9 | 108 |
| 3 | 118 |
| 3.1 | 128 |
| 3.2 | 138 |
| 3.3 | 149 |
| 3.4 | 160 |
| 3.5 | 172 |
| 3.6 | 184 |
| 3.7 | 197 |
| 3.8 | 210 |
| 3.9 | 223 |
| 4 | 237 |
| 4.1 | 251 |
| 4.2 | 266 |
| 4.3 | 281 |
| 4.4 | 297 |
| 4.5 | 313 |
| 4.6 | 329 |
| 4.7 | 346 |
| 4.8 | 364 |
| 4.9 | 381 |
| 5 | 400 |
| 5.1 | 418 |
| 5.2 | 438 |
| 5.3 | 457 |
| 5.4 | 477 |
| 5.5 | 498 |
| 5.6 | 519 |
| 5.7 | 540 |
| 5.8 | 562 |
| 5.9 | 584 |
| 6 | 607 |
| 6.1 | 630 |
| 6.2 | 654 |

… (138 more rows in the original file)

**Sheet: Rating\_104**

| WFHO1  West Fork Harker Creek at Dunlop Pike |   |
|---|---|
| Rating no. 4. Gage height plus shift, ft, to discharge, cfs. |   |
| Stage, ft | Discharge, cfs |
| 0.5 | 0.24 |
| 0.6 | 0.96 |
| 0.7 | 2.16 |
| 0.8 | 3.84 |
| 0.9 | 6 |
| 1 | 8.64 |
| 1.1 | 11.8 |
| 1.2 | 15.4 |
| 1.3 | 19.4 |
| 1.4 | 24 |
| 1.5 | 29 |
| 1.6 | 34.6 |
| 1.7 | 40.6 |
| 1.8 | 47 |
| 1.9 | 54 |
| 2 | 61.4 |
| 2.1 | 69.4 |
| 2.2 | 77.8 |
| 2.3 | 86.6 |
| 2.4 | 96 |
| 2.5 | 106 |
| 2.6 | 116 |
| 2.7 | 127 |
| 2.8 | 138 |
| 2.9 | 150 |
| 3 | 162 |
| 3.1 | 175 |
| 3.2 | 188 |
| 3.3 | 202 |
| 3.4 | 216 |
| 3.5 | 231 |
| 3.6 | 246 |
| 3.7 | 261 |
| 3.8 | 277 |
| 3.9 | 294 |
| 4 | 311 |
| 4.1 | 329 |
| 4.2 | 347 |
| 4.3 | 365 |
| 4.4 | 384 |
| 4.5 | 403 |
| 4.6 | 423 |
| 4.7 | 444 |
| 4.8 | 465 |
| 4.9 | 486 |
| 5 | 508 |
| 5.1 | 530 |
| 5.2 | 553 |
| 5.3 | 576 |
| 5.4 | 600 |
| 5.5 | 624 |
| 5.6 | 649 |
| 5.7 | 674 |
| 5.8 | 700 |
| 5.9 | 726 |
| 6 | 753 |
| 6.1 | 780 |

… (139 more rows in the original file)

**Sheet: Rating\_105**

| SUTO1  Sutter Run at Mill Hill Drive |   |
|---|---|
| Rating no. 7. Gage height plus shift, ft, to discharge, cfs. |   |
| Stage, ft | Discharge, cfs |
| 0.6 | 0.15 |
| 0.7 | 0.63 |
| 0.8 | 1.44 |
| 0.9 | 2.6 |
| 1 | 4.11 |
| 1.1 | 5.97 |
| 1.2 | 8.18 |
| 1.3 | 10.8 |
| 1.4 | 13.7 |
| 1.5 | 17 |
| 1.6 | 20.7 |
| 1.7 | 24.7 |
| 1.8 | 29.1 |
| 1.9 | 33.9 |
| 2 | 39 |
| 2.1 | 44.6 |
| 2.2 | 50.5 |
| 2.3 | 56.7 |
| 2.4 | 63.4 |
| 2.5 | 70.4 |
| 2.6 | 77.8 |
| 2.7 | 85.6 |
| 2.8 | 93.8 |
| 2.9 | 102 |
| 3 | 111 |
| 3.1 | 121 |
| 3.2 | 130 |
| 3.3 | 140 |
| 3.4 | 151 |
| 3.5 | 162 |
| 3.6 | 173 |
| 3.7 | 185 |
| 3.8 | 197 |
| 3.9 | 209 |
| 4 | 222 |
| 4.1 | 235 |
| 4.2 | 248 |
| 4.3 | 262 |
| 4.4 | 277 |
| 4.5 | 292 |
| 4.6 | 307 |
| 4.7 | 322 |
| 4.8 | 338 |
| 4.9 | 354 |
| 5 | 371 |
| 5.1 | 388 |
| 5.2 | 406 |
| 5.3 | 424 |
| 5.4 | 442 |
| 5.5 | 461 |
| 5.6 | 480 |
| 5.7 | 499 |
| 5.8 | 519 |
| 5.9 | 539 |
| 6 | 560 |
| 6.1 | 581 |
| 6.2 | 603 |

… (138 more rows in the original file)

**Sheet: Rating\_106**

| PELO1  Pell Run below Ridgeway Dam |   |
|---|---|
| Rating no. 3. Gage height plus shift, ft, to discharge, cfs. |   |
| Stage, ft | Discharge, cfs |
| 0.8 | 0.17 |
| 0.9 | 0.65 |
| 1 | 1.43 |
| 1.1 | 2.51 |
| 1.2 | 3.88 |
| 1.3 | 5.54 |
| 1.4 | 7.48 |
| 1.5 | 9.71 |
| 1.6 | 12.2 |
| 1.7 | 15 |
| 1.8 | 18.1 |
| 1.9 | 21.4 |
| 2 | 25 |
| 2.1 | 28.9 |
| 2.2 | 33.1 |
| 2.3 | 37.5 |
| 2.4 | 42.2 |
| 2.5 | 47.2 |
| 2.6 | 52.4 |
| 2.7 | 58 |
| 2.8 | 63.7 |
| 2.9 | 69.8 |
| 3 | 76.1 |
| 3.1 | 82.7 |
| 3.2 | 89.6 |
| 3.3 | 96.7 |
| 3.4 | 104 |
| 3.5 | 112 |
| 3.6 | 120 |
| 3.7 | 128 |
| 3.8 | 136 |
| 3.9 | 145 |
| 4 | 154 |
| 4.1 | 163 |
| 4.2 | 173 |
| 4.3 | 182 |
| 4.4 | 192 |
| 4.5 | 203 |
| 4.6 | 213 |
| 4.7 | 224 |
| 4.8 | 235 |
| 4.9 | 246 |
| 5 | 258 |
| 5.1 | 270 |
| 5.2 | 282 |
| 5.3 | 294 |
| 5.4 | 307 |
| 5.5 | 320 |
| 5.6 | 333 |
| 5.7 | 346 |
| 5.8 | 360 |
| 5.9 | 374 |
| 6 | 388 |
| 6.1 | 402 |
| 6.2 | 417 |
| 6.3 | 432 |
| 6.4 | 447 |

… (136 more rows in the original file)

**Sheet: Basin\_107**

| Ridgeway Detention Basin capacity |   |
|---|---|
| 2021 survey. Emergency spillway crest 712.0 ft. Straight line between rows. |   |
| Pool elevation, ft NAVD88 | Storage, ac-ft |
| 684 | 0 |
| 685 | 1 |
| 686 | 4 |
| 687 | 10 |
| 688 | 18 |
| 689 | 28 |
| 690 | 41 |
| 691 | 56 |
| 692 | 74 |
| 693 | 94 |
| 694 | 117 |
| 695 | 143 |
| 696 | 170 |
| 697 | 201 |
| 698 | 234 |
| 699 | 270 |
| 700 | 308 |
| 701 | 349 |
| 702 | 393 |
| 703 | 439 |
| 704 | 488 |
| 705 | 540 |
| 706 | 594 |
| 707 | 651 |
| 708 | 711 |
| 709 | 773 |
| 710 | 838 |
| 711 | 906 |
| 712 | 977 |
| 713 | 1050 |
| 714 | 1126 |
| 715 | 1204 |
| 716 | 1286 |

## field\_log\_Rios\_20261013-14.pdf

[Open the file](inputs/field_log_Rios_20261013-14.pdf) · PDF, 3 KB

```
HCCD Field Log
Event: October 2026 flood    Dates: Tue Oct 13 to Wed Oct 14, 2026    Party: E. Rios, P. Abernathy    Truck 2
All times EDT. Gage heights in ft. Typed from tablet, sent 06:03 Wed.
Time
Site
Entry
Tue 19:42
102 Vance Mill
Staff 2.92, recorder 2.92. No correction. Bubbler pressure fine. Drift starting to
come down.
Tue 20:25
103 Lockard
Staff 3.66, recorder 3.66. Flap gate already closed by Township.
Tue 21:10
106 Pell Run
Staff 3.25, recorder 3.25. Outlet channel clear.
Wed 01:20
104 Dunlop Pike
Staff 11.80, recorder 11.45. Recorder reads 0.35 low. A floating log has hit the
PT conduit and pushed the sensor up. Logger 2-min file shows the step at 22:20
Tue, steady since. Correction +0.35 ft on readings 22:30 Tue through 01:15 Wed.
Reset logger offset at 01:25. Recorder 11.81, staff 11.81 at 01:27. Good from
01:30 on.
Wed 02:20
102 Vance Mill
Set up for ADCP from upstream rail. Meas. 87, 02:38 to 03:06, sheet attached
separately. Big drift pile on the downstream pier, water backed up behind it. Road
closed at east end by Township, 02:15.
Wed 04:35
107 Ridgeway
Basin
Pool staff 706.7, recorder agrees. Trash rack about a quarter blocked, Tuan
raking it. No flow in emergency spillway. No seepage seen at the toe.
Wed 05:40
105 Mill Hill
No telemetry since 04:15. Radio box has water in it, battery dead, logger wet and
will not talk. Staff 2.62 at 05:40, falling. Rain gage looks fine but has no logger.
Needs a new box and battery, will not be back this morning. High-water mark on
headwall flagged.
Wed 05:55
-
Back to shop for dry gear.
E. Rios
```

## telemetry\_20261013\_0400Z\_to\_20261014\_1000Z.csv

[Open the file](inputs/telemetry_20261013_0400Z_to_20261014_1000Z.csv) · CSV table, 58 KB

| # HARKER CREEK CD BASE STATION EXPORT  pulled 2026-10-14 10:02Z |   |   |   |   |   |
|---|---|---|---|---|---|
| # Times are UTC. Values as received from the field; no office corrections applied. |   |   |   |   |   |
| # HG = gage height | ft   HP = pool elevation | ft NAVD88   PC = rain accumulator | in | running since 2026-09-01 |   |
| utc\_time | site | nws\_id | sensor | value | path |
| 2026-10-13 04:00 | 101 | HKSO1 | HG | 1.47 | RADIO |
| 2026-10-13 04:00 | 101 | HKSO1 | PC | 6.83 | RADIO |
| 2026-10-13 04:00 | 102 | HKVO1 | HG | 1.80 | RADIO |
| 2026-10-13 04:00 | 102 | HKVO1 | PC | 7.12 | RADIO |
| 2026-10-13 04:00 | 103 | HKLO1 | HG | 2.28 | CELL |
| 2026-10-13 04:00 | 104 | WFHO1 | HG | 1.05 | RADIO |
| 2026-10-13 04:00 | 104 | WFHO1 | PC | 6.57 | RADIO |
| 2026-10-13 04:00 | 105 | SUTO1 | HG | 1.09 | RADIO |
| 2026-10-13 04:00 | 105 | SUTO1 | PC | 7.31 | RADIO |
| 2026-10-13 04:00 | 106 | PELO1 | HG | 1.40 | RADIO |
| 2026-10-13 04:00 | 107 | RDGO1 | HP | 684.30 | CELL |
| 2026-10-13 04:00 | 107 | RDGO1 | PC | 6.69 | CELL |
| 2026-10-13 04:15 | 101 | HKSO1 | HG | 1.47 | RADIO |
| 2026-10-13 04:15 | 101 | HKSO1 | PC | 6.83 | RADIO |
| 2026-10-13 04:15 | 102 | HKVO1 | HG | 1.79 | RADIO |
| 2026-10-13 04:15 | 102 | HKVO1 | PC | 7.12 | RADIO |
| 2026-10-13 04:15 | 103 | HKLO1 | HG | 2.28 | CELL |
| 2026-10-13 04:15 | 104 | WFHO1 | HG | 1.05 | RADIO |
| 2026-10-13 04:15 | 104 | WFHO1 | PC | 6.57 | RADIO |
| 2026-10-13 04:15 | 105 | SUTO1 | HG | 1.09 | RADIO |
| 2026-10-13 04:15 | 105 | SUTO1 | PC | 7.31 | RADIO |
| 2026-10-13 04:15 | 106 | PELO1 | HG | 1.40 | RADIO |
| 2026-10-13 04:15 | 107 | RDGO1 | HP | 684.30 | CELL |
| 2026-10-13 04:15 | 107 | RDGO1 | PC | 6.69 | CELL |
| 2026-10-13 04:30 | 101 | HKSO1 | HG | 1.48 | RADIO |
| 2026-10-13 04:30 | 101 | HKSO1 | PC | 6.83 | RADIO |
| 2026-10-13 04:30 | 102 | HKVO1 | HG | 1.80 | RADIO |
| 2026-10-13 04:30 | 102 | HKVO1 | PC | 7.12 | RADIO |
| 2026-10-13 04:30 | 103 | HKLO1 | HG | 2.29 | CELL |
| 2026-10-13 04:30 | 104 | WFHO1 | HG | 1.04 | RADIO |
| 2026-10-13 04:30 | 104 | WFHO1 | PC | 6.57 | RADIO |
| 2026-10-13 04:30 | 105 | SUTO1 | HG | 1.09 | RADIO |
| 2026-10-13 04:30 | 105 | SUTO1 | PC | 7.31 | RADIO |
| 2026-10-13 04:30 | 106 | PELO1 | HG | 1.41 | RADIO |
| 2026-10-13 04:30 | 107 | RDGO1 | HP | 684.30 | CELL |
| 2026-10-13 04:30 | 107 | RDGO1 | PC | 6.69 | CELL |
| 2026-10-13 04:45 | 101 | HKSO1 | HG | 1.48 | RADIO |
| 2026-10-13 04:45 | 101 | HKSO1 | PC | 6.83 | RADIO |
| 2026-10-13 04:45 | 102 | HKVO1 | HG | 1.79 | RADIO |
| 2026-10-13 04:45 | 102 | HKVO1 | PC | 7.12 | RADIO |
| 2026-10-13 04:45 | 103 | HKLO1 | HG | 2.28 | CELL |
| 2026-10-13 04:45 | 104 | WFHO1 | HG | 1.04 | RADIO |
| 2026-10-13 04:45 | 104 | WFHO1 | PC | 6.57 | RADIO |
| 2026-10-13 04:45 | 105 | SUTO1 | HG | 1.10 | RADIO |
| 2026-10-13 04:45 | 105 | SUTO1 | PC | 7.31 | RADIO |
| 2026-10-13 04:45 | 106 | PELO1 | HG | 1.40 | RADIO |
| 2026-10-13 04:45 | 107 | RDGO1 | HP | 684.30 | CELL |
| 2026-10-13 04:45 | 107 | RDGO1 | PC | 6.69 | CELL |
| 2026-10-13 05:00 | 101 | HKSO1 | HG | 1.48 | RADIO |
| 2026-10-13 05:00 | 101 | HKSO1 | PC | 6.83 | RADIO |
| 2026-10-13 05:00 | 102 | HKVO1 | HG | 1.80 | RADIO |
| 2026-10-13 05:00 | 102 | HKVO1 | PC | 7.12 | RADIO |
| 2026-10-13 05:00 | 103 | HKLO1 | HG | 2.29 | CELL |
| 2026-10-13 05:00 | 104 | WFHO1 | HG | 1.04 | RADIO |
| 2026-10-13 05:00 | 104 | WFHO1 | PC | 6.57 | RADIO |
| 2026-10-13 05:00 | 105 | SUTO1 | HG | 1.09 | RADIO |

… (1,376 more rows in the original file)
