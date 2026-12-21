# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-09\_Reed\_to\_Carr\_model\_needs.eml

[Open the file](inputs/2026-04-09_Reed_to_Carr_model_needs.eml) · email, 2 KB

```
From: William Reed <w.reed@penroseharbor.com>
To: Linh Carr <lcarr@forereachferry.org>
Cc: Roy Welch <roy@welchsurvey.net>
Date: Thu, 09 Apr 2026 16:52:10 -0400
Subject: RE: RE: Merrow's Wharf 25-118 - deck elevation, what we ran and what we need

Linh,

What we did for the March Board packet, so whoever picks this up has it. We took the Fort Merrow highs and lows for 2021 through 2025, the most recent five years, moved them up by the change in the Intermediate curve from 2023 to each year, and counted against the DBM rules. At 9.25 ft fixed that gave a worst year of about 8 low-water closures (2031) and about 6 high-water closures (2060). So inside both limits for the whole life with no lift. That is the slide Cheryl Wilson showed. It was a one-afternoon spreadsheet and I would like a proper model behind it before we put 9.25 on the drawings.

What we need from the model:

- Runs from one command on Python 3.11 or later with numpy, pandas, scipy and openpyxl. No internet on the design machines.
- Settings in a file we can edit: opening deck elevation, lift and lift year (or none), bridge length, ferry deck height, trigger, service hours, sea level table.
- Out: expected high-water and low-water closures for each calendar year, as csv or xlsx.
- It has to give the same answer twice.

We will be rerunning it when the ferry changes, so please no hard-coded answers.

Roy's logger was in from late September to early December. Roy says the download went fine and the pipe did not move. We have not used it yet.

Drawings for the bridge seats go out on 15 May.

William Reed, PE
Penrose Harbor Engineers
Portland, Maine

> From: Linh Carr
> Sent: Thursday, April 9, 2026 11:20 AM
> Subject: RE: Merrow's Wharf 25-118 - deck elevation
>
> William, I have Strandberg lined up to do the tide model. Can you write
> down what your pass did and what format you need? Eric is pulling the
> closure log off the terminal PC today.
>
> Linh
```

## DBM-03\_Rev2\_tidal\_operating\_criteria.docx

[Open the file](inputs/DBM-03_Rev2_tidal_operating_criteria.docx) · Word document, 98 KB

**DESIGN BASIS MEMORANDUM DBM-03**

Merrow's Wharf Replacement, Portland, Maine  
Tidal operating criteria for wharf deck and transfer bridge

| **Item**    | **Detail**                                                                                |
|-------------|-------------------------------------------------------------------------------------------|
| Client      | Fore Reach Ferry District                                                                 |
| Prepared by | William Reed, PE, Penrose Harbor Engineers                                                |
| Revision    | Rev 2, 27 March 2026 (Rev 1, 9 January 2026, superseded: service dates, Section 5 limits) |
| Project no. | 25-118                                                                                    |

#### 1. Scope

This memorandum sets the criteria for choosing the deck elevation of the replacement wharf. Structural loads, wave uplift, scour and the fender system are in DBM-01 and DBM-02. All elevations are in feet, NAVD88.

#### 2. Service life and sea level

The new wharf opens on 1 January 2031. Criteria are checked for each calendar year from 2031 through 2060. The District adopted the Intermediate curve below on 11 February 2026. The High curve is a stress case. It does not set the design, but results under it are to be reported. Interpolate linearly between decades.

| **Relative sea level, Portland, ft above mean sea level in 2000** | **Intermediate** | **High** |
|-------------------------------------------------------------------|------------------|----------|
| 2000                                                              | 0.00             | 0.00     |
| 2010                                                              | 0.14             | 0.15     |
| 2020                                                              | 0.33             | 0.40     |
| 2030                                                              | 0.62             | 0.95     |
| 2040                                                              | 1.02             | 1.80     |
| 2050                                                              | 1.50             | 3.00     |
| 2060                                                              | 2.05             | 4.30     |
| 2070                                                              | 2.66             | 5.70     |

#### 3. Geometry

|                                                 | **Existing wharf**    | **Proposed**          |
|-------------------------------------------------|-----------------------|-----------------------|
| Deck elevation                                  | 7.90                  | To be set (D)         |
| Transfer bridge, hinge to lip along the deck    | 95.0 ft               | 100.0 ft              |
| Hinge                                           | At deck level         | At deck level         |
| Ferry vehicle deck above still water at the lip | 3.85 ft               | 3.85 ft               |
| Maximum grade, vehicles                         | 12.0% (rise over run) | 12.0% (rise over run) |

(picture)

The berth has no useful grade limit at high water. The ferry deck figure is for the MV Cheverus loaded to the mark. Ballast adjustment is not available to the crew.

#### 4. Closure rules

- High-water closure. The bridge closes to all traffic when still water at the wharf comes within 0.50 ft of the deck.

- Low-water closure. The bridge closes to vehicles when its grade from deck to ferry would exceed 12.0%.

- What counts. A closure counts when the high or low water that causes it falls between 05:45 and 22:30 local clock time, any day of the year. Each high water and each low water counts once.

The same rules have applied at the existing wharf since before 2008.

#### 5. District limits

From Board resolution 2026-07, 11 March 2026. Both apply to every calendar year from 2031 through 2060 under the Intermediate curve.

| **Closure type** | **Limit**                                             |
|------------------|-------------------------------------------------------|
| High water       | Expected number not more than 8 in any calendar year  |
| Low water        | Expected number not more than 16 in any calendar year |

#### 6. Options

- Option A, fixed deck. One elevation from 8.50 to 10.50 in steps of 0.25 ft.

- Option B, liftable deck. Opens at one elevation from the same list. The seats allow one later lift of 0.25, 0.50, 0.75 or 1.00 ft, deck and hinge together. One lift only. The lift is done in the winter shutdown and taken as effective 1 January of the lift year. It must be ordered 24 months ahead.

Option B adds \$640,000 to first cost and \$1,350,000 at the lift, both in 2026 dollars. Within the range shown, a change of deck elevation at first construction costs about \$85,000 per 0.25 ft. The deck cannot be lowered.

#### 7. Switchgear floor

The switchgear room floor is outside the bridge criteria. It will be set by Penrose from the still-water level at the wharf with a 1% chance of being reached or passed in a year, stated for 2031 and for 2060 under the Intermediate curve.

#### 8. Data supplied

Fort Merrow high and low waters 1996-2025, constituents and station sheet (Casco Harbor Observing Cooperative). Temporary level logger at the wharf, 22 September to 3 December 2025 (Roy Welch Survey). Pilots Station weather for the same months. District closure log 2008-2025. Fort Merrow is 2.6 statute miles seaward of Merrow's Wharf.

## fort\_merrow\_constituents.csv

[Open the file](inputs/fort_merrow_constituents.csv) · CSV table, 1 KB

| # Fort Merrow Tide Station (CHOC 17-204) - harmonic constituents |   |   |   |   |
|---|---|---|---|---|
| # Least-squares analysis of hourly heights | 1983-2001. Amplitude in feet | phase G in degrees referred to GMT | speed in degrees per mean solar hour |   |
| # Heights are relative to MSL (1983-2001) |   |   |   |   |
| no | name | amplitude\_ft | phase\_gmt\_deg | speed\_deg\_per\_hr |
| 1 | M2 | 4.512 | 102.9 | 28.9841042 |
| 2 | S2 | 0.694 | 138.2 | 30.0000000 |
| 3 | N2 | 1.006 | 71.6 | 28.4397295 |
| 4 | K1 | 0.463 | 201.4 | 15.0410686 |
| 5 | M4 | 0.041 | 56.3 | 57.9682085 |
| 6 | O1 | 0.364 | 183.9 | 13.9430356 |
| 7 | M6 | 0.052 | 331.0 | 86.9523127 |
| 8 | NU2 | 0.212 | 75.1 | 28.5125832 |
| 9 | MU2 | 0.096 | 39.8 | 27.9682085 |
| 10 | 2N2 | 0.131 | 43.0 | 27.8953548 |
| 11 | OO1 | 0.015 | 229.5 | 16.1391017 |
| 12 | LDA2 | 0.051 | 118.9 | 29.4556253 |
| 13 | J1 | 0.024 | 214.0 | 15.5854433 |
| 14 | SSA | 0.083 | 47.3 | 0.0821373 |
| 15 | SA | 0.137 | 186.5 | 0.0410686 |
| 16 | RHO | 0.014 | 172.6 | 13.4715145 |
| 17 | Q1 | 0.066 | 171.9 | 13.3986609 |
| 18 | T2 | 0.042 | 124.7 | 29.9589333 |
| 19 | 2Q1 | 0.009 | 166.0 | 12.8542862 |
| 20 | P1 | 0.152 | 200.3 | 14.9589314 |
| 21 | L2 | 0.128 | 135.8 | 29.5284789 |
| 22 | K2 | 0.189 | 136.7 | 30.0821373 |
| 23 | MN4 | 0.019 | 21.4 | 57.4238338 |
| 24 | MS4 | 0.016 | 101.2 | 58.9841042 |

## fort\_merrow\_high\_low\_1996-2025.csv

[Open the file](inputs/fort_merrow_high_low_1996-2025.csv) · CSV table, 1.1 MB

| # Casco Harbor Observing Cooperative - Fort Merrow Tide Station (CHOC 17-204) |   |   |   |   |   |
|---|---|---|---|---|---|
| # Product: verified high and low waters | 1 Jan 1996 - 31 Dec 2025 |   |   |   |   |
| # Datum: MLLW (1983-2001 epoch) | feet. Time zone: Local Standard Time (UTC-5) | no daylight saving |   |   |   |
| # Type: HH higher high | H high | L low | LL lower low. Flag: V verified | I inferred from backup sensor | M missing |
| date | time\_lst | type | height\_ft\_mllw | flag |   |
| 1996-01-01 | 01:24 | L | 0.83 | V |   |
| 1996-01-01 | 07:30 | HH | 9.64 | V |   |
| 1996-01-01 | 14:00 | LL | 0.16 | V |   |
| 1996-01-01 | 20:18 | H | 8.47 | V |   |
| 1996-01-02 | 02:12 | L | 1.00 | V |   |
| 1996-01-02 | 08:18 | HH | 9.81 | V |   |
| 1996-01-02 | 15:00 | LL | 0.19 | V |   |
| 1996-01-02 | 21:00 | H | 8.22 | V |   |
| 1996-01-03 | 03:00 | L | 0.84 | V |   |
| 1996-01-03 | 09:12 | HH | 10.00 | V |   |
| 1996-01-03 | 15:30 | LL | 0.17 | V |   |
| 1996-01-03 | 21:48 | H | 8.94 | V |   |
| 1996-01-04 | 03:36 | L | 1.58 | V |   |
| 1996-01-04 | 09:54 | HH | 10.25 | V |   |
| 1996-01-04 | 16:18 | LL | 0.26 | V |   |
| 1996-01-04 | 22:30 | H | 8.81 | V |   |
| 1996-01-05 | 04:24 | L | 1.11 | V |   |
| 1996-01-05 | 10:36 | HH | 10.05 | V |   |
| 1996-01-05 | 16:54 | LL | 0.00 | V |   |
| 1996-01-05 | 23:06 | H | 8.86 | V |   |
| 1996-01-06 | 05:00 | L | 0.78 | V |   |
| 1996-01-06 | 11:18 | HH | 9.59 | V |   |
| 1996-01-06 | 17:30 | LL | -0.60 | V |   |
| 1996-01-06 | 23:48 | H | 8.46 | V |   |
| 1996-01-07 | 05:48 | L | 0.51 | V |   |
| 1996-01-07 | 11:54 | HH | 9.70 | V |   |
| 1996-01-07 | 18:12 | LL | -0.10 | V |   |
| 1996-01-08 | 00:18 | H | 9.17 | V |   |
| 1996-01-08 | 06:24 | L | 0.97 | V |   |
| 1996-01-08 | 12:30 | HH | 9.87 | V |   |
| 1996-01-08 | 18:48 | LL | 0.01 | V |   |
| 1996-01-09 | 01:06 | H | 8.76 | V |   |
| 1996-01-09 | 07:00 | L | 0.96 | V |   |
| 1996-01-09 | 13:12 | HH | 9.90 | V |   |
| 1996-01-09 | 19:36 | LL | 0.10 | V |   |
| 1996-01-10 | 01:36 | H | 8.89 | V |   |
| 1996-01-10 | 07:42 | L | 0.79 | V |   |
| 1996-01-10 | 13:48 | HH | 9.42 | V |   |
| 1996-01-10 | 20:12 | LL | 0.13 | V |   |
| 1996-01-11 | 02:18 | HH | 9.02 | V |   |
| 1996-01-11 | 08:24 | L | 1.18 | V |   |
| 1996-01-11 | 14:36 | H | 8.65 | V |   |
| 1996-01-11 | 20:54 | LL | 0.33 | V |   |
| 1996-01-12 | 03:00 | HH | 8.77 | V |   |
| 1996-01-12 | 09:18 | L | 0.64 | V |   |
| 1996-01-12 | 15:12 | H | 8.29 | V |   |
| 1996-01-12 | 21:30 | LL | 0.23 | V |   |
| 1996-01-13 | 03:54 | HH | 8.23 | V |   |
| 1996-01-13 | 10:06 | L | 0.19 | V |   |
| 1996-01-13 | 16:18 | H | 7.78 | V |   |
| 1996-01-13 | 22:24 | LL | -0.09 | V |   |
| 1996-01-14 | 04:42 | HH | 8.64 | V |   |
| 1996-01-14 | 11:06 | L | 0.59 | V |   |
| 1996-01-14 | 17:06 | H | 8.00 | V |   |
| 1996-01-14 | 23:12 | LL | 0.20 | V |   |

… (42,293 more rows in the original file)

## fort\_merrow\_station\_sheet.pdf

[Open the file](inputs/fort_merrow_station_sheet.pdf) · PDF, 3 KB

```
Fort Merrow Tide Station (CHOC 17-204)
Casco Harbor Observing Cooperative. Station information sheet, issued 16 January 2026. Data
manager: Judith Martin.
Station
Item
Detail
Location
Fort Merrow pier, outer Portland Harbor, Maine
Established
11 May 1974
Primary sensor
Acoustic to 9 May 2017, microwave radar since
Well and housing
Stilling well, electronics at 14.9 ft MLLW
Last leveling
22 October 2025, stable to 0.01 ft against five marks
Datums, 1983-2001 epoch
Datum
ft above MLLW
Mean higher high water (MHHW)
10.05
Mean high water (MHW)
9.63
NAVD88
5.23
Mean sea level (MSL)
5.01
Mean low water (MLW)
0.31
Mean lower low water (MLLW)
0.00
High and low water product
Verified high and low waters are picked from 6-minute heights after a smoothing pass. Times are Local
Standard Time all year. No correction for sea level change is applied. Waters lost in an outage are
listed with time from the prediction, no height, and flag M. Waters recovered from the backup pressure
sensor carry flag I. The constituents file comes from the 19 years 1983-2001.
Outages longer than 24 hours, 1996-2025
From (LST)
To (LST)
Cause
1997-04-08 06:00
1997-04-11 15:00
Orifice fouled
2001-07-19 08:00
2001-07-25 14:00
Datalogger replacement
2005-10-04 11:00
2005-10-07 09:00
Telemetry fault
2009-06-15 07:00
2009-06-19 18:00
Pier repairs at station
2013-08-21 00:00
2013-08-23 12:00
Power outage
2017-05-09 09:00
2017-05-16 16:00
Sensor change (acoustic to radar)
2021-09-14 06:00
2021-09-16 20:00
Datalogger firmware
2024-01-13 09:40
2024-01-15 16:10
Surge flooded instrument well; primary power lost
Contact the data manager for 6-minute data before 2004, which are held off line.
```

## merrows\_wharf\_closure\_log\_2008-2025.xlsx

[Open the file](inputs/merrows_wharf_closure_log_2008-2025.xlsx) · Excel workbook, 28 KB

**Sheet: Closure log**

| Merrow's Wharf - transfer bridge closure log, 2008-2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fore Reach Ferry District, Terminal Operations (E. Burton). Local clock time. Levels read from staff board, ft NAVD88 |   |   |   |   |   |   |   |
| No. | Date | Closed | Reopened | Reason | Level read | Agent | Remarks |
| 08-001 | 2008-01-12 | 06:05 | 08:20 | ICE |   | MKD | ice on ramp, salted |
| 08-002 | 2008-02-02 | 17:40 | 20:10 | WX |   | EB |   |
| 08-003 | 2008-02-27 | 13:35 | 16:10 | WX |   | SO | boats held by captain |
| 08-004 | 2008-02-29 | 18:25 | 21:00 | WX |   | EB | SE gale, boats held |
| 08-005 | 2008-03-29 | 06:00 | 12:20 | WX |   | MKD | NE 40 kt |
| 08-006 | 2008-04-03 | 12:30 | 19:50 | MECH |   | SO | gate motor |
| 08-007 | 2008-06-04 | 08:00 | 12:20 | MECH |   | R. Pelkey | gate motor |
| 08-008 | 2008-06-05 | 06:15 | 07:35 | TIDE-L |   | R. Pelkey |   |
| 08-009 | 2008-11-13 | 09:20 | 11:20 | TIDE-H |   | R. Pelkey |   |
| 08-010 | 2008-11-15 | 11:15 | 12:50 | TIDE-H | 7.7 | DLW | barricade up |
| 08-011 | 2008-11-16 | 11:50 | 13:20 | PREC |   | DLW | forecast high, did not reach trigger |
| 08-012 | 2008-12-09 | 18:40 | 21:15 | WX |   | EB | SE gale, boats held |
| 08-013 | 2008-12-13 | 09:50 | 11:25 | PREC |   | MKD | forecast high, did not reach trigger |
| 08-014 | 2008-12-13 | 17:05 | 17:45 | TIDE-L | -7.3 | DLW |   |
| 08-015 | 2008-12-14 | 11:05 | 12:35 | TIDE-H |   | DLW |   |
| 08-016 | 2008-12-15 | 12:15 | 13:15 | TIDE-H |   | MKD |   |
| 09-001 | 2009-01-10 | 12:35 | 17:05 | WX |   | DLW | SE gale, boats held |
| 09-002 | 2009-01-10 | 15:35 | 17:00 | TIDE-L | -7.6 | R. Pelkey | no trucks |
| 09-003 | 2009-01-11 | 16:15 | 18:00 | TIDE-L | -7.7 | EB |   |
| 09-004 | 2009-01-12 | 17:40 | 18:15 | TIDE-L |   | EB |   |
| 09-005 | 2009-02-08 | 15:15 | 17:00 | TIDE-L | -7.5 | DLW |   |
| 09-006 | 2009-02-09 | 16:05 | 17:45 | TIDE-L | -7.7 | JT |   |
| 09-007 | 2009-02-24 | 19:20 | 21:35 | ICE |   | MKD | ice on ramp, salted |
| 09-008 | 2009-03-12 | 16:00 | 2009-03-13 00:50 | MECH |   | EB | bridge winch |
| 09-009 | 2009-03-26 | 20:35 | 2009-03-27 00:50 | WX |   | SO | wind |
| 09-010 | 2009-04-27 | 18:25 | 22:15 | MECH |   | R. Pelkey | gate motor |
| 09-011 | 2009-07-19 | 17:10 | 17:25 | MED |   | SO |   |
| 09-012 | 2009-07-28 | 14:40 | 16:00 | MECH |   | DLW | hoist breaker |
| 09-013 | 2009-07-29 | 15:05 | 15:20 | MED |   | SO |   |
| 09-014 | 2009-08-15 | 19:05 | 22:40 | MECH |   | EB | hydraulic leak |
| 09-015 | 2009-08-16 | 16:00 | 21:25 | MECH |   | EB | bridge winch |
| 09-016 | 2009-09-10 | 12:35 | 13:15 | VESS |   | JT |   |
| 09-017 | 2009-12-09 | 20:55 | 2009-12-10 01:00 | MECH |   | JT | hinge pin greased |
| 09-018 | 2009-12-28 | 14:05 | 17:15 | WX |   | MKD | NE 40 kt |
| 09-019 | 2009-12-31 | 06:15 | 11:50 | MECH |   | MKD | hydraulic leak |
| 10-001 | 2010-01-03 | 18:45 | 19:30 | TIDE-L |   | MKD |   |
| 10-002 | 2010-01-19 | 18:55 | 20:45 | MECH |   | R. Pelkey | bridge winch |
| 10-003 | 2010-01-24 | 16:00 | 18:20 | ICE |   | EB | pancake ice in berth |
| 10-004 | 2010-01-30 | 10:20 | 10:55 | TIDE-H | 7.4 | R. Pelkey | sandbags ticket office |
| 10-005 | 2010-01-31 | 10:35 | 12:30 | TIDE-H |   | JT |   |
| 10-006 | 2010-02-01 | 14:20 | 18:15 | ICE |   | JT |   |
| 10-007 | 2010-02-12 | 12:00 | 13:50 | ICE |   | R. Pelkey | ice on ramp, salted |
| 10-008 | 2010-03-27 | 06:25 | 12:50 | WX |   | EB | NE 40 kt |
| 10-009 | 2010-03-31 | 20:15 | 2010-04-01 03:05 | WX |   | SO | wind |
| 10-010 | 2010-04-24 | 20:10 | 20:50 | TIDE-H |   | EB |   |
| 10-011 | 2010-04-25 | 08:20 | 09:40 | TIDE-H |   | SO |   |
| 10-012 | 2010-07-29 | 19:50 | 2010-07-30 05:05 | MECH |   | MKD | hoist limit switch |
| 10-013 | 2010-08-30 | 08:05 | 08:30 | MED |   | EB | ambulance priority |
| 10-014 | 2010-09-10 | 19:00 | 19:40 | TIDE-L |   | EB |   |
| 10-015 | 2010-10-08 | 10:45 | 12:50 | TIDE-H | 8 | JT | held 2 trucks |
| 10-016 | 2010-10-09 | 18:25 | 19:30 | TIDE-L |   | R. Pelkey |   |
| 10-017 | 2010-11-22 | 12:20 | 17:35 | WX |   | MKD | boats held by captain |
| 10-018 | 2010-12-01 | 11:30 | 18:35 | MECH |   | R. Pelkey | bridge winch |
| 10-019 | 2010-12-09 | 06:55 | 09:40 | VESS |   | MKD |   |
| 11-001 | 2011-02-05 | 18:40 | 19:20 | ICE |   | DLW | ice on ramp, salted |
| 11-002 | 2011-02-12 | 07:00 | 13:10 | WX |   | EB | boats held by captain |
| 11-003 | 2011-02-22 | 14:10 | 18:05 | WX |   | JT |   |

… (417 more rows in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| TIDE-H | High water within 0.5 ft of wharf deck, bridge closed |
| TIDE-L | Low water, bridge grade over 12 percent, vehicles held |
| PREC | Closed on forecast, water did not reach the trigger |
| WX | Wind or sea state, boats held |
| ICE | Ice on bridge or in berth |
| MECH | Bridge, hoist or gate fault |
| VESS | Boat unavailable |
| MED | Held for medical transport |
| OTHER | See remarks |
| Note | Log is kept by the terminal agent on duty, first boat to last boat. |
| Note | Entries 2008-2013 keyed from paper book, March 2014 (JT). |

## merrows\_wharf\_level\_logger\_2025.csv

[Open the file](inputs/merrows_wharf_level_logger_2025.csv) · CSV table, 354 KB

| # Merrow's Wharf temporary water level logger - Roy Welch Survey for Fore Reach Ferry District |   |   |   |
|---|---|---|---|
| # Instrument: Corvane WL-30 absolute pressure logger (unvented) | s/n 21844 | in perforated steel pipe | NE corner of berth |
| # Sensor face surveyed -10.42 ft NAVD88 at deployment and -10.42 at recovery. Clock: EST throughout | checked at recovery (+14 s) |   |   |
| # level\_ft\_navd88 computed on download: sensor elevation + (abs\_pressure\_hpa - 1013.25) x 0.03263 ft/hPa (sea water | 10 C) |   |   |
| # Record 22 Sep 2025 14:00 - 3 Dec 2025 09:00 | 10-minute samples |   |   |
| datetime\_est | abs\_pressure\_hpa | water\_temp\_c | level\_ft\_navd88 |
| 2025-09-22 14:00 | 1364.5 | 15.2 | 1.04 |
| 2025-09-22 14:10 | 1351.2 | 15.2 | 0.61 |
| 2025-09-22 14:20 | 1338.0 | 15.2 | 0.18 |
| 2025-09-22 14:30 | 1324.4 | 15.2 | -0.27 |
| 2025-09-22 14:40 | 1312.1 | 15.3 | -0.67 |
| 2025-09-22 14:50 | 1298.7 | 15.2 | -1.11 |
| 2025-09-22 15:00 | 1286.9 | 15.3 | -1.49 |
| 2025-09-22 15:10 | 1273.9 | 15.3 | -1.92 |
| 2025-09-22 15:20 | 1263.3 | 15.3 | -2.26 |
| 2025-09-22 15:30 | 1251.2 | 15.4 | -2.66 |
| 2025-09-22 15:40 | 1239.5 | 15.3 | -3.04 |
| 2025-09-22 15:50 | 1230.4 | 15.2 | -3.33 |
| 2025-09-22 16:00 | 1220.5 | 15.3 | -3.66 |
| 2025-09-22 16:10 | 1210.8 | 15.3 | -3.97 |
| 2025-09-22 16:20 | 1203.4 | 15.3 | -4.21 |
| 2025-09-22 16:30 | 1196.4 | 15.4 | -4.44 |
| 2025-09-22 16:40 | 1190.5 | 15.3 | -4.64 |
| 2025-09-22 16:50 | 1187.1 | 15.3 | -4.75 |
| 2025-09-22 17:00 | 1184.9 | 15.3 | -4.82 |
| 2025-09-22 17:10 | 1183.6 | 15.4 | -4.86 |
| 2025-09-22 17:20 | 1183.4 | 15.3 | -4.87 |
| 2025-09-22 17:30 | 1184.4 | 15.3 | -4.83 |
| 2025-09-22 17:40 | 1186.6 | 15.3 | -4.76 |
| 2025-09-22 17:50 | 1191.4 | 15.3 | -4.61 |
| 2025-09-22 18:00 | 1195.3 | 15.4 | -4.48 |
| 2025-09-22 18:10 | 1199.5 | 15.2 | -4.34 |
| 2025-09-22 18:20 | 1205.7 | 15.2 | -4.14 |
| 2025-09-22 18:30 | 1212.7 | 15.3 | -3.91 |
| 2025-09-22 18:40 | 1221.5 | 15.3 | -3.62 |
| 2025-09-22 18:50 | 1232.3 | 15.4 | -3.27 |
| 2025-09-22 19:00 | 1243.0 | 15.4 | -2.92 |
| 2025-09-22 19:10 | 1254.0 | 15.3 | -2.57 |
| 2025-09-22 19:20 | 1265.3 | 15.4 | -2.19 |
| 2025-09-22 19:30 | 1277.3 | 15.3 | -1.81 |
| 2025-09-22 19:40 | 1289.1 | 15.4 | -1.42 |
| 2025-09-22 19:50 | 1301.1 | 15.4 | -1.03 |
| 2025-09-22 20:00 | 1313.8 | 15.4 | -0.61 |
| 2025-09-22 20:10 | 1328.3 | 15.4 | -0.14 |
| 2025-09-22 20:20 | 1341.0 | 15.3 | 0.28 |
| 2025-09-22 20:30 | 1354.2 | 15.5 | 0.70 |
| 2025-09-22 20:40 | 1367.8 | 15.4 | 1.15 |
| 2025-09-22 20:50 | 1381.2 | 15.3 | 1.59 |
| 2025-09-22 21:00 | 1394.0 | 15.4 | 2.01 |
| 2025-09-22 21:10 | 1406.2 | 15.4 | 2.40 |
| 2025-09-22 21:20 | 1418.9 | 15.4 | 2.82 |
| 2025-09-22 21:30 | 1430.3 | 15.4 | 3.19 |
| 2025-09-22 21:40 | 1442.4 | 15.4 | 3.58 |
| 2025-09-22 21:50 | 1454.8 | 15.4 | 3.99 |
| 2025-09-22 22:00 | 1464.8 | 15.4 | 4.31 |
| 2025-09-22 22:10 | 1473.4 | 15.4 | 4.59 |
| 2025-09-22 22:20 | 1480.1 | 15.5 | 4.81 |
| 2025-09-22 22:30 | 1486.1 | 15.4 | 5.01 |
| 2025-09-22 22:40 | 1492.2 | 15.3 | 5.21 |
| 2025-09-22 22:50 | 1498.0 | 15.4 | 5.40 |

… (10,285 more rows in the original file)

## pilot\_station\_met\_2025-09\_2025-12.csv

[Open the file](inputs/pilot_station_met_2025-09_2025-12.csv) · CSV table, 75 KB

| # Portland Pilots Station | Ferry Village - hourly surface observations | UTC. Pressure reduced to sea level |   |   |   |
|---|---|---|---|---|---|
| datetime\_utc | air\_temp\_f | wind\_dir\_deg | wind\_speed\_kt | gust\_kt | slp\_hpa |
| 2025-09-15 00:00 | 63 | 230 | 9 |   | 1020.3 |
| 2025-09-15 01:00 | 61 | 230 | 14 |   | 1020.7 |
| 2025-09-15 02:00 | 57 | 230 | 15 | 21 | 1021.4 |
| 2025-09-15 03:00 | 55 | 210 | 12 |   | 1021.4 |
| 2025-09-15 04:00 | 53 | 170 | 20 | 26 | 1021.4 |
| 2025-09-15 05:00 | 53 | 170 | 10 |   | 1022.9 |
| 2025-09-15 06:00 | 51 | 150 | 12 |   | 1021.4 |
| 2025-09-15 07:00 | 50 | 180 | 9 |   | 1022.1 |
| 2025-09-15 08:00 | 49 | 180 | 11 |   | 1022.2 |
| 2025-09-15 09:00 | 49 | 250 | 16 | 22 | 1023.1 |
| 2025-09-15 10:00 | 49 | 260 | 14 |   | 1024.1 |
| 2025-09-15 11:00 | 48 | 300 | 14 |   | 1025.1 |
| 2025-09-15 12:00 | 49 | 270 | 15 | 20 | 1025.7 |
| 2025-09-15 13:00 | 52 | 290 | 15 |   | 1026.2 |
| 2025-09-15 14:00 | 53 | 270 | 13 |   | 1026.9 |
| 2025-09-15 15:00 | 55 | 330 | 12 |   | 1027.5 |
| 2025-09-15 16:00 | 58 | 340 | 7 |   | 1027.3 |
| 2025-09-15 17:00 | 58 | 330 | 9 |   | 1026.7 |
| 2025-09-15 18:00 | 58 | 350 | 10 |   | 1026.6 |
| 2025-09-15 19:00 | 60 | 330 | 6 |   | 1026.6 |
| 2025-09-15 20:00 | 60 | 340 | 7 |   | 1026.3 |
| 2025-09-15 21:00 | 60 | 10 | 9 |   | 1026.8 |
| 2025-09-15 22:00 | 62 | 20 | 6 |   | 1027.0 |
| 2025-09-15 23:00 | 59 | 0 | 7 |   | 1026.7 |
| 2025-09-16 00:00 | 57 | 0 | 12 |   | 1027.0 |
| 2025-09-16 01:00 | 55 | 10 | 10 |   | 1025.7 |
| 2025-09-16 02:00 | 54 | 330 | 21 | 29 | 1027.2 |
| 2025-09-16 03:00 | 52 | 340 | 12 |   | 1028.5 |
| 2025-09-16 04:00 | 50 | 340 | 10 |   | 1027.6 |
| 2025-09-16 05:00 | 47 | 340 | 15 | 21 | 1028.6 |
| 2025-09-16 06:00 | 44 | 310 | 15 | 20 | 1029.0 |
| 2025-09-16 07:00 | 44 | 300 | 11 |   | 1029.9 |
| 2025-09-16 08:00 | 44 | 290 | 14 |   | 1029.9 |
| 2025-09-16 09:00 | 44 | 270 | 19 | 25 | 1030.9 |
| 2025-09-16 10:00 | 43 | 270 | 11 |   | 1032.3 |
| 2025-09-16 11:00 | 43 | 270 | 6 |   | 1032.3 |
| 2025-09-16 12:00 | 44 | 230 | 15 | 21 | 1031.3 |
| 2025-09-16 13:00 | 45 | 220 | 18 | 25 | 1030.2 |
| 2025-09-16 14:00 | 48 | 230 | 6 |   | 1028.9 |
| 2025-09-16 15:00 | 48 | 220 | 7 |   | 1029.8 |
| 2025-09-16 16:00 | 50 | 220 | 7 |   | 1028.2 |
| 2025-09-16 17:00 | 50 | 220 | 6 |   | 1029.1 |
| 2025-09-16 18:00 | 52 | 190 | 7 |   | 1028.9 |
| 2025-09-16 19:00 | 52 | 170 | 8 |   | 1029.9 |
| 2025-09-16 20:00 | 51 | 160 | 12 |   | 1029.9 |
| 2025-09-16 21:00 | 53 | 140 | 16 | 21 | 1028.0 |
| 2025-09-16 22:00 | 52 | 120 | 11 |   | 1027.4 |
| 2025-09-16 23:00 | 50 | 120 | 4 |   | 1026.5 |
| 2025-09-17 00:00 | 50 | 150 | 5 |   | 1027.2 |
| 2025-09-17 01:00 | 51 | 140 | 5 |   | 1026.8 |
| 2025-09-17 02:00 | 49 | 170 | 6 |   | 1027.0 |
| 2025-09-17 03:00 | 48 | 140 | 6 |   | 1025.8 |
| 2025-09-17 04:00 | 47 | 130 | 4 |   | 1026.0 |
| 2025-09-17 05:00 | 47 | 130 | 14 |   | 1025.9 |
| 2025-09-17 06:00 | 46 | 150 | 22 | 29 | 1024.6 |
| 2025-09-17 07:00 | 46 | 190 | 21 | 28 | 1023.2 |
| 2025-09-17 08:00 | 45 | 210 | 14 |   | 1022.4 |
| 2025-09-17 09:00 | 45 | 210 | 11 |   | 1022.6 |

… (2,030 more rows in the original file)
