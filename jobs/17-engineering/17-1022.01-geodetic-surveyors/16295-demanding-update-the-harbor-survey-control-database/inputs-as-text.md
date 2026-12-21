# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-21\_Fwd\_survey\_disk\_at\_Slip\_3.eml

[Open the file](inputs/2026-08-21_Fwd_survey_disk_at_Slip_3.eml) · email, 2 KB

```
From: Lisa Roberts <lroberts@horseshoereefhydro.com>
To: Control Desk <control@horseshoereefhydro.com>
Cc: Roger Mensah <rmensah@tifftmarine.com>
Date: Fri, 21 Aug 2026 07:52:10 -0400
Subject: Fwd: your survey disk at Slip 3

Morning,

For the file. Roger was good about it and called me as soon as it happened. I told him we'd sort out the paperwork at year end. We're working off GNSS over there this month so it isn't holding up the boat.

Lisa

Lisa Roberts
Master, R/V Windmill Point

---------- Forwarded message ----------
From: Roger Mensah <rmensah@tifftmarine.com>
Date: Thu, Aug 20, 2026 at 4:16 PM
Subject: your survey disk at Slip 3
To: Lisa Roberts <lroberts@horseshoereefhydro.com>

Hi Lisa,

Following up on my call Tuesday. When we were breaking out the bad section of cap on the N wall at Slip 3 on the 18th the machine took out the piece with your survey disk in it (HRH 12 2009). The disk itself is fine, we knocked the old concrete off it.

New cap went in this morning and my guy set the disk back in while it was wet. He had taped it off the third bollard and the face before we dug, 31 ft and 4.6 ft, so it's back in the same spot and it's flush same as before. Your numbers should still be good.

Sorry for the trouble. Let me know if you need anything else from us.

Roger Mensah
Superintendent, Tifft Marine Contracting
(716) 555-0148
```

## Control\_Database\_Standard\_Rev5.docx

[Open the file](inputs/Control_Database_Standard_Rev5.docx) · Word document, 39 KB

Horseshoe Reef Hydrographic, Inc. Revision 5, March 2025 E. Murphy

#### 1. What it is for

The database holds every mark we use between Athol Springs and North Tonawanda. The boats, the dredge inspectors and our own shore crews take their starting numbers from it. One workbook, one current version. It is cut once a year in the winter lay-up and sometimes again in season.

Versions are numbered by the season they serve: 2026.1, 2026.2, then 2027.1. Put the new version and date on the README sheet.

#### 2. Tables

| Sheet      | Holds                                                                                |
|------------|--------------------------------------------------------------------------------------|
| STATION    | One row per mark. Who set it, stamping, setting, description, status, last recovery. |
| POSITION   | Every horizontal position we have had for a mark, any datum.                         |
| HEIGHT     | Every height we have had for a mark, any datum.                                      |
| RECOVERY   | Every visit to a mark.                                                               |
| SOURCE     | One row for each job, datasheet pull or office computation a number came from.       |
| CHANGE_LOG | What changed, old value, new value, why, who.                                        |

Keep the sheet names, column names and column order. The boat software and two of the clients read them. New rows carry on the existing numbering. Rows are never deleted.

#### 3. Datums and units

- Horizontal: NAD 83(2011) epoch 2010.00. Grid is SPCS 83 New York West, zone 3103, in US survey feet. Latitude and longitude to five decimals of a second for survey positions.

- Vertical: NAVD 88 in US survey feet, to 0.001.

- IGLD 85: carried for every mark with a current leveled NAVD 88 height. It is the dynamic height of the mark in US survey feet, to 0.001, with no hydraulic corrector. The corrector belongs to the water level gauge and is applied on the boat. GRAV_MGAL on the STATION sheet is the NGS modeled gravity.

- NGVD 29 and older NAD 83 realizations are kept for history.

- We stay on NAD 83(2011) and NAVD 88 until we decide as an office to move to the new national datums. That will be its own project.

#### 4. Stations

- Numbers run HR-001 up. A new mark takes the next free number.

- STATUS is ACTIVE, DESTROYED or RETIRED. DESTROYED closes the station: all its positions and heights go to HISTORICAL. RETIRED is for a number we have stopped using because the mark is carried under another number.

- If two numbers turn out to be one mark, the lower number stays. The other goes RETIRED, SEE_ALSO points to the one that stays, and its positions, heights and recoveries move across to it.

- SEE_ALSO is also used for marks that are related, such as a station and its reference mark.

- DESCRIPTION is what a crew reads to find the mark. When a tie in it is gone and the crew has measured new ones, rewrite it.

- LAST_RECOV and LAST_COND repeat the latest row in RECOVERY for that mark.

#### 5. Positions and heights

| FLAG       | Meaning                                                                                       |
|------------|-----------------------------------------------------------------------------------------------|
| CURRENT    | The value we hand out. No more than one per mark for each of horizontal, NAVD 88 and IGLD 85. |
| SUPERSEDED | Replaced by a better or newer value.                                                          |
| SUSPECT    | In doubt. Not handed out until it is settled.                                                 |
| HISTORICAL | Kept for the record. Old datums, and marks that are gone.                                     |

When more than one good value is on hand, take them in this order. Within a rank the newer one wins.

| Rank | Horizontal (POS_TYPE)          | NAVD 88                    |
|------|--------------------------------|----------------------------|
| 1    | NGS-ADJ, NAD 83(2011)          | NGS published leveling     |
| 2    | GNSS-NET, our network          | Our leveling, second order |
| 3    | GNSS-SUB, from a subconsultant | GNSS with a geoid model    |
| 4    | NGS-ADJ, NAD 83(1996)          | VERTCON                    |
| 5    | HANDHELD, then SCALED          |                            |

- A new survey that agrees with the current value is a check, not a change. The limits are 0.07 ft horizontal and 0.010 ft for leveling. Keep the current value, add the new one as SUPERSEDED with "check" in REMARKS.

- A leveled height that differs from the current one by more than 0.020 ft is explained in the change log before either of them is made CURRENT.

- METHOD says how the value was measured. An office correction to a leveled height is still LEVEL.

- Anything worked out in the office from somebody else's numbers gets its own SOURCE row, numbered OFF-27-01 and up, type Office, saying what was done and from what.

#### 6. Recoveries

Crews record GOOD, POOR, NOT FOUND or DESTROYED in the field app. The words are the NGS ones and mean what NGS means by them. The desk goes over each row before it goes in. If the desk changes what the crew entered, say so at the end of the narrative.

#### 7. Boat load

A CSV cut from the database for the survey boats and the shore base stations, in the same layout as last year. A mark goes in when all of these are true:

- STATUS is ACTIVE and LAST_COND is GOOD.

- LAST_RECOV is within five years of 1 April of the season.

- It has a CURRENT NAD 83(2011) position of type NGS-ADJ, GNSS-NET or GNSS-SUB, or a CURRENT leveled NAVD 88 height, or both.

Leave the horizontal or the vertical columns blank where the mark does not have one that qualifies. Coordinates and heights to 0.01 ft. Sort by station number.

HZ_SOURCE and VT_SOURCE are the SOURCE_ID of the row the number came from.

#### 8. Change log

One line for each thing that changed, with the old and new values and a reason somebody can follow in five years. Batches that change for the same reason can share a line if every mark is named.

## G26-02\_GNSS\_network.txt

[Open the file](inputs/G26-02_GNSS_network.txt) · text, 4 KB

```
HORSESHOE REEF HYDROGRAPHIC, INC.
STATIC GNSS NETWORK  G26-02
Observed 15-17 September 2026 (DOY 258-260)      Processed 2026-09-29  C. Burke

Receivers        3 x dual frequency GNSS, calibrated antennas, 2.000 m fixed-height tripods
Sessions         2 per mark, 90 min minimum, different time of day
Constraints      CORS NYBU, NYLV, NYBT and NYGV held, NAD 83(2011) epoch 2010.00
Geoid            GEOID18
Orbits           IGS final
Antenna heights  reduced to the mark

Adjustment       minimally constrained: variance factor 1.04, 96 vectors, 0 rejected
                 fully constrained:     variance factor 1.11, passed chi-square at 95%

1. POSITIONS   NAD 83(2011) epoch 2010.00, sigmas 1-sigma in meters

STATION  NAME                DOY  LATITUDE N        LONGITUDE W        ELLIP HT m     sN     sE     sH
------------------------------------------------------------------------------------------------------
HR-003   WOODLAWN            258  42 47 22.51773    78 51 05.90239        144.066  0.006  0.005  0.013
HR-058   OUTER HARBOR        258  42 51 32.00346    78 52 26.79151        142.650  0.005  0.004  0.013
HR-074   LG 19-1             258  42 51 18.83986    78 52 15.35963        142.265  0.004  0.005  0.009
HR-076   LG 19-3             258  42 52 32.04522    78 52 59.52789        142.059  0.005  0.005  0.011
HR-078   LG 19-5             259  42 51 53.27065    78 52 16.75765        142.246  0.004  0.004  0.012
HR-026   NAVAL PARK          259  42 52 40.48916    78 52 50.05476        143.156  0.003  0.004  0.012
HR-088   HRH 47              259  42 53 13.66153    78 53 34.84607        143.220  0.005  0.003  0.014
HR-089   HRH 48              259  42 53 35.92230    78 53 47.62162        143.426  0.005  0.003  0.008
HR-017   K 411               259  42 54 02.90382    78 54 04.79781        143.501  0.005  0.004  0.011
HR-064   INTAKE CRIB LANDING 259  42 54 00.10959    78 54 05.08872        142.659  0.005  0.004  0.012
HR-071   HRH 36              260  42 51 34.80671    78 52 18.83525        142.205  0.003  0.004  0.012
HR-023   SLIP 3              260  42 51 11.75801    78 52 07.38227        142.408  0.005  0.005  0.010
HR-091   HRH 50              260  42 55 53.42594    78 54 25.51882        141.778  0.005  0.003  0.012
HR-012   BIRD ISLAND PIER    260  42 54 28.01317    78 54 16.92585        141.203  0.003  0.005  0.012

2. GRID AND ORTHOMETRIC   SPCS 83 New York West (3103), meters.  H = h - N, GEOID18

STATION  NAME                   NORTHING m    EASTING m  GEOID18 N  NAVD 88 H m
-------------------------------------------------------------------------------
HR-003   WOODLAWN               309831.620   328048.912    -34.825      178.891
HR-058   OUTER HARBOR           317535.905   326237.183    -34.879      177.529
HR-074   LG 19-1                317128.832   326495.307    -34.875      177.140
HR-076   LG 19-3                319391.188   325500.643    -34.894      176.953
HR-078   LG 19-5                318191.352   326467.202    -34.881      177.127
HR-026   NAVAL PARK             319650.976   325716.551    -34.894      178.050
HR-088   HRH 47                 320678.225   324703.836    -34.905      178.125
HR-089   HRH 48                 321366.189   324416.511    -34.911      178.337
HR-017   K 411                  322200.209   324029.963    -34.918      178.419
HR-064   INTAKE CRIB LANDING    322114.013   324023.037    -34.917      177.576
HR-071   HRH 36                 317621.782   326418.091    -34.878      177.083
HR-023   SLIP 3                 316909.696   326675.669    -34.873      177.281
HR-091   HRH 50                 325612.354   323573.023    -34.940      176.718
HR-012   BIRD ISLAND PIER       322976.045   323757.793    -34.924      176.127

3. NOTES

  Marks occupied under the station numbers on the September visit list.
  HR-003 and HR-058 were included as ties to NGS control and were not held.
  HR-091 and HR-023: partial sky to the E, longer sessions used.
  No comparison made to database positions.
```

## HRH\_ControlDB\_v2026.2.xlsx

[Open the file](inputs/HRH_ControlDB_v2026.2.xlsx) · Excel workbook, 57 KB

**Sheet: README**

| Horseshoe Reef Hydrographic, Inc. |   |
|---|---|
| Control database |   |
| Version | 2026.2 |
| Cut | 2026-02-11 |
| Cut by | J. Montgomery |
| Tables |   |
| STATION | one row per mark |
| POSITION | all positions, any datum |
| HEIGHT | all heights, any datum |
| RECOVERY | every visit |
| SOURCE | where the numbers came from |
| CHANGE\_LOG | edits since 2023 |
| Rules are in the Control Database Standard, Rev 5. |   |

**Sheet: STATION**

| STN\_ID | DESIGNATION | NGS\_PID | STAMPING | SET\_BY | YEAR\_SET | SETTING | STABILITY | DESCRIPTION | COUNTY | GRAV\_MGAL | STATUS | SEE\_ALSO | LAST\_RECOV | LAST\_COND |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HR-001 | ATHOL 2 | NC0388 | ATHOL 2 1934 | CGS | 1934 | Disk in top of concrete post | C | At Athol Springs, 46 ft NW of the centerline of Lake Shore Road, 21 ft SW of the SW corner of the old pump station, 1.5 ft SE of a witness post. Post projects 4 in. | Erie | 980351 | ACTIVE | HR-002 | 2024-06-11 | GOOD |
| HR-002 | ATHOL 2 RM 1 | NC0389 | ATHOL 2 NO 1 1934 | CGS | 1934 | Disk in boulder | C | Reference mark 1 for ATHOL 2, 112.40 ft NNE of the station, in a boulder flush with the lawn. | Erie | 980351 | ACTIVE | HR-001 | 2018-07-19 | GOOD |
| HR-003 | WOODLAWN | NC0391 | WOODLAWN 1942 | CGS | 1942 | Disk in concrete footing | B | Set in the NW footing of the beach bathhouse at Woodlawn, 38 ft E of the toe of the dune fence, 2.0 ft above grade. | Erie | 980356 | ACTIVE |   | 2023-05-30 | GOOD |
| HR-004 | HRH 1 |   | HRH 1 1998 | HRH | 1998 | Disk in concrete seawall | B | Top of seawall at the N end of the Woodlawn beach lot, 3.3 ft S of the N end of the wall. | Erie | 980356 | ACTIVE |   | 2022-08-02 | GOOD |
| HR-005 | SHIP CANAL EAST | NC0394 | SHIP CANAL E 1951 | USE | 1951 | Disk in concrete dock cap | B | E side of the Lackawanna ship canal, in the dock cap 9.2 ft from the dock face, opposite bollard 14. | Erie | 980361 | ACTIVE |   | 2022-06-21 | GOOD |
| HR-006 | SHIP CANAL WEST | NC0395 | SHIP CANAL W 1951 | USE | 1951 | Disk in concrete dock cap | B | W side of the Lackawanna ship canal, 11.0 ft from the dock face, 27.5 ft N of a utility pole numbered 1147, 4 ft E of the rail. | Erie | 980361 | ACTIVE |   | 2022-06-21 | GOOD |
| HR-007 | HRH 2 |   | HRH 2 1998 | HRH | 1998 | Disk in concrete dock cap | B | N end of the Lackawanna ship canal turning basin, in the dock cap at the fourth bollard S of the end. | Erie | 980362 | ACTIVE |   | 2023-08-15 | GOOD |
| HR-008 | HRH 3 |   | HRH 3 1998 | HRH | 1998 | Disk in concrete gatehouse slab | B | In the slab at the SE corner of the former steel plant gatehouse, 1.1 ft from each edge. | Erie | 980363 | ACTIVE |   | 2022-06-21 | GOOD |
| HR-009 | GATE 4 |   | GATE 4 1976 | BSC | 1976 | Chiseled square on concrete | B | Chiseled square on the NW corner of the concrete base of the old gate 4 light tower. | Erie | 980363 | ACTIVE |   | 2019-09-05 | GOOD |
| HR-010 | L 408 | NC0402 | L 408 1968 | CGS | 1968 | Disk in bridge abutment | B | In the N abutment of the railroad bridge over Smokes Creek, E face, 3.5 ft below the rail. Position scaled from the quad. | Erie | 980363 | ACTIVE |   | 2019-09-05 | GOOD |
| HR-011 | SMALL BOAT |   | SMALL BOAT 1986 | USE | 1986 | Disk in concrete breakwall | B | At the Small Boat Harbor, top of the N breakwall, 14 ft W of the navigation light base. | Erie | 980364 | ACTIVE |   | 2024-05-14 | GOOD |
| HR-012 | BIRD ISLAND PIER |   | BIRD IS PIER USE 1907 | USE | 1907 | Disk in cut stone on ledge | A | S end of Bird Island Pier in the first full course of cut stone, 5.8 ft from the W face, founded on ledge. | Erie | 980372 | ACTIVE |   | 2023-09-12 | GOOD |
| HR-013 | LIGHTHOUSE 1833 |   | none | USLHS | 1833 | Cut cross in stone step | B | Cross cut in the second stone step, W side of the old harbor light tower. | Erie | 980368 | ACTIVE |   | 2024-07-18 | GOOD |
| HR-014 | LOCK WALL |   | USE BM 12 1913 | USE | 1913 | Disk in lock wall | A | Black Rock Lock, top of the E lock wall at the lower gate recess, 2.2 ft from the edge. | Erie | 980376 | ACTIVE |   | 2023-09-12 | GOOD |
| HR-015 | LOCK GUIDE WALL N |   | USE BM 13 1913 | USE | 1913 | Disk in guide wall | B | N guide wall of Black Rock Lock, 61 ft N of the lower gates. | Erie | 980376 | ACTIVE |   | 2022-09-27 | GOOD |
| HR-016 | R 411 | NC0415 | R 411 1968 | CGS | 1968 | Disk in retaining wall | B | In the N end of the retaining wall along the E side of the Thruway at Porter Avenue, 2.8 ft above the walk. | Erie | 980370 | ACTIVE |   | 2021-10-06 | GOOD |
| HR-017 | K 411 | NC0417 | K 411 1968 | CGS | 1968 | Disk in concrete seawall apron | C | At the foot of Porter Avenue, in the concrete apron behind the seawall, 12.4 ft E of the wall face, 33 ft S of a light standard, flush. | Erie | 980371 | ACTIVE | HR-018 | 2025-06-03 | GOOD |
| HR-018 | K 411 RM |   | HRH RM 1 2001 | HRH | 2001 | Disk in curb | C | Reference mark for K 411, in the top of the curb 58.2 ft NE of the station. | Erie | 980371 | ACTIVE | HR-017 | 2021-10-06 | GOOD |
| HR-019 | FRONT PARK |   | C OF BUF 88 1958 | C OF BUF | 1958 | Disk in concrete post | C | Front Park, W edge of the parade ground, 17 ft E of the top of slope, 2.5 ft N of a steel witness post. | Erie | 980370 | ACTIVE |   | 2025-04-16 | GOOD |
| HR-020 | PEACE BRIDGE PIER |   | PBA 4 1990 | PBA | 1990 | Disk in bridge pier | B | In the W face of the first land pier of the bridge, 3.0 ft above the bike path. | Erie | 980372 | ACTIVE |   | 2023-08-22 | GOOD |
| HR-021 | OHIO ST BRIDGE |   | C OF BUF 101 1962 | C OF BUF | 1962 | Disk in bridge abutment | B | NE wingwall of the Ohio Street lift bridge, 21.6 ft N of the bridge tender's stair, 6 ft W of a timber utility pole. | Erie | 980367 | ACTIVE |   | 2023-09-13 | GOOD |
| HR-022 | RIVER FEST |   | HRH 11 2009 | HRH | 2009 | Disk in shallow concrete post | D | In the lawn at the river park off Ohio Street, 19 ft from the bulkhead, post 24 in deep and flush with the sod. | Erie | 980368 | ACTIVE |   | 2023-09-13 | GOOD |
| HR-023 | SLIP 3 |   | HRH 12 2009 | HRH | 2009 | Disk in concrete dock wall | B | Outer Harbor Slip 3, N wall, in the top of the concrete 4.6 ft from the face, 31 ft W of the third bollard. | Erie | 980365 | ACTIVE |   | 2024-05-14 | GOOD |
| HR-024 | CANAL WALL FERRY |   | USE BM 9 1911 | USE | 1911 | Disk in canal wall | A | E wall of the Black Rock Canal, 240 ft S of the Ferry Street bridge, 3.0 ft from the edge. | Erie | 980373 | ACTIVE |   | 2023-09-12 | GOOD |
| HR-025 | FERRY ST BRIDGE | NC0421 | V 88 1935 | CGS | 1935 | Disk in bridge abutment | B | E abutment of the Ferry Street bridge, S end of the backwall. Position scaled from the quad. | Erie | 980373 | ACTIVE |   | 2020-07-29 | GOOD |
| HR-026 | NAVAL PARK | NC0409 | P 411 1968 | CGS | 1968 | Disk in granite building step | B | Foot of Main Street, N end of the bottom granite step of the old railroad terminal, 1.0 ft from the wall. | Erie | 980368 | ACTIVE |   | 2024-07-18 | GOOD |
| HR-027 | HRH 13 |   | HRH 13 2009 | HRH | 2009 | Disk in concrete bulkhead cap | B | City Ship Canal, W bulkhead cap, 88 ft N of the grain elevator conveyor leg. | Erie | 980368 | ACTIVE |   | 2022-05-11 | GOOD |
| HR-028 | HRH 14 |   | HRH 14 2009 | HRH | 2009 | Disk in concrete bulkhead cap | B | City Ship Canal, E bulkhead cap, at the S property line of the cement terminal. | Erie | 980367 | ACTIVE |   | 2022-05-11 | GOOD |
| HR-029 | SCAJAQUADA | NC0426 | S 411 1968 | CGS | 1968 | Disk in bridge abutment | B | In the top of the NW wingwall of the Niagara Street bridge over Scajaquada Creek, 4 ft from its outer end. | Erie | 980375 | ACTIVE |   | 2023-09-12 | GOOD |
| HR-030 | T 52 | NC0430 | T 52 1935 | CGS | 1935 | Disk in stone culvert headwall | B | Niagara Street 0.3 mi N of Hertel Avenue, in the W headwall of a stone culvert. Position scaled from the quad. Headwall buried by road work about 1961. | Erie | 980377 | ACTIVE | HR-031 | 1979-08-14 | NOT FOUND |
| HR-031 | T 52 RESET | NC0431 | T 52 RESET 1961 | CGS | 1961 | Disk in concrete post | C | Niagara Street 0.4 mi N of Hertel Avenue, 24 ft W of the W curb, 3 ft S of a witness post. Replaces T 52. | Erie | 980377 | ACTIVE | HR-030 | 2020-07-29 | GOOD |
| HR-032 | ONTARIO ST | NC0433 | W 52 1935 | CGS | 1935 | Disk in school foundation | B | Foot of Ontario Street, in the SW corner of the brick school foundation, 1.9 ft above grade. | Erie | 980377 | ACTIVE |   | 2022-10-12 | GOOD |
| HR-033 | RIVERSIDE | NC0435 | RIVERSIDE 1942 | CGS | 1942 | Disk in concrete post | C | Riverside Park, 40 ft SE of the bandstand, 2 ft N of a witness post, post projects 2 in. | Erie | 980378 | ACTIVE | HR-034 | 2023-06-14 | GOOD |
| HR-034 | RIVERSIDE RM 2 | NC0436 | RIVERSIDE NO 2 1942 | CGS | 1942 | Disk in concrete post | C | Reference mark 2 for RIVERSIDE, 98.71 ft NW of the station. | Erie | 980378 | ACTIVE | HR-033 | 2023-06-14 | GOOD |
| HR-035 | UNITY PUMP |   | BSA 7 1971 | BSA | 1971 | Disk in pump station slab | B | Unity Island, SW corner of the pump station loading slab, 0.8 ft from each edge. | Erie | 980374 | ACTIVE |   | 2025-05-21 | GOOD |
| HR-036 | HRH 15 |   | HRH 15 2009 | HRH | 2009 | Disk in curb | C | Top of curb at the SE corner of the marina parking lot entrance, Erie Basin. | Erie | 980369 | ACTIVE |   | 2022-07-07 | GOOD |
| HR-037 | ERIE BASIN LIGHT |   | USE EB 2 1964 | USE | 1964 | Disk in concrete light base | B | In the base of the light on the Erie Basin outer wall, S side. | Erie | 980368 | ACTIVE |   | 2024-07-18 | GOOD |
| HR-038 | RIVER RD PUMP |   | TOT 22 1979 | TOT | 1979 | Disk in pump station foundation | B | Town of Tonawanda water intake, 9.5 ft S of the NE corner of the pump house along the E wall, 30 ft W of a chain link gate. | Erie | 980381 | ACTIVE |   | 2023-06-14 | GOOD |
| HR-039 | HUNTLEY INTAKE |   | NMPC 3 1953 | NMPC | 1953 | Disk in concrete intake deck | B | Former generating station, riverside intake deck, SE corner. | Erie | 980381 | ACTIVE |   | 2021-06-16 | GOOD |
| HR-040 | HRH 16 |   | HRH 16 2011 | HRH | 2011 | Disk in concrete dock | B | Barge dock off River Road, in the dock apron 6 ft from the face and 15 ft N of a ladder. | Erie | 980382 | ACTIVE |   | 2022-10-12 | GOOD |
| HR-041 | HRH 17 |   | HRH 17 2011 | HRH | 2011 | Disk in concrete dock | B | Oil terminal dock off River Road, downstream end, 3.1 ft from the face. | Erie | 980382 | ACTIVE |   | 2022-10-12 | GOOD |
| HR-042 | X 52 | NC0440 | X 52 1935 | CGS | 1935 | Disk in culvert headwall | C | River Road culvert over Two Mile Creek, E headwall. Position scaled from the quad. | Erie | 980383 | ACTIVE |   | 2017-08-09 | GOOD |
| HR-043 | ISLE VIEW |   | TOT 31 1984 | TOT | 1984 | Disk in concrete walk | C | Isle View Park, in the walk at the head of the boat launch, 2 ft from the E edge. | Erie | 980386 | ACTIVE |   | 2023-06-14 | GOOD |
| HR-044 | Y 52 | NC0442 | Y 52 1935 | CGS | 1935 | Disk in church foundation | B | Stone church on Niagara Street, City of Tonawanda, in the foundation left of the main door. Position scaled from the quad. | Erie | 980387 | ACTIVE |   | 2018-10-03 | GOOD |
| HR-045 | CITY SHIP CANAL |   | C OF BUF 114 1974 | C OF BUF | 1974 | Disk in concrete bulkhead | B | S end of the City Ship Canal, top of the E concrete bulkhead, 7.1 ft from the face and 22 ft N of the end wall. | Erie | 980367 | ACTIVE |   | 2024-07-17 | GOOD |
| HR-046 | NIAWANDA |   | C OF TON 5 1981 | C OF TON | 1981 | Disk in concrete pavilion slab | C | Niawanda Park, NW corner of the pavilion slab, 0.7 ft from each edge. | Erie | 980389 | ACTIVE |   | 2023-06-15 | GOOD |
| HR-047 | CANAL MOUTH |   | C OF TON 6 1981 | C OF TON | 1981 | Disk in bridge wingwall | B | SW wingwall of the Main Street bridge at the mouth of the canal, 1.4 ft above the walk. | Erie | 980390 | ACTIVE |   | 2023-06-15 | GOOD |
| HR-048 | HRH 18 |   | HRH 18 2011 | HRH | 2011 | Disk in asphalt lot island curb | D | In the curb of the third island from the river in the marina lot, City of Tonawanda. | Erie | 980390 | ACTIVE |   | 2022-10-13 | GOOD |
| HR-049 | GATEWAY |   | C OF NT 2 1983 | C OF NT | 1983 | Disk in concrete dock wall | B | Gateway Harbor, N wall, 5 ft E of the second pedestal from the bridge. | Niagara | 980391 | ACTIVE |   | 2024-08-20 | GOOD |
| HR-050 | NT INTAKE |   | C OF NT 9 1977 | C OF NT | 1977 | Disk in water plant foundation | B | North Tonawanda water plant, river side, 16 ft N of the SW corner of the building, 12 ft E of a maple. | Niagara | 980391 | ACTIVE |   | 2023-06-15 | GOOD |
| HR-051 | HRH 19 |   | HRH 19 2011 | HRH | 2011 | Disk in concrete dock | B | Boat club dock, North Tonawanda, in the approach slab 2.5 ft from the N edge. | Niagara | 980392 | ACTIVE |   | 2020-08-18 | GOOD |
| HR-052 | N 88 | NC0411 | N 88 1935 | CGS | 1935 | Disk in stone retaining wall | B | In the stone retaining wall along the W side of Erie Street, 0.9 ft below the coping. N 88 RESET is in the coping 2.9 ft NE. | Erie | 980369 | ACTIVE | HR-053 | 2024-07-18 | GOOD |
| HR-053 | N 88 RESET | NC0412 | N 88 RESET 1974 | NGS | 1974 | Disk in wall coping | B | In the coping of the stone retaining wall along the W side of Erie Street, 2.9 ft NE of and 0.9 ft higher than N 88. | Erie | 980369 | ACTIVE | HR-052 | 2024-07-18 | GOOD |
| HR-054 | HRH 20 |   | HRH 20 2012 | HRH | 2012 | Disk in concrete dock | B | Outer Harbor, Slip 1, S wall, 5 ft from the face at the head of the slip. | Erie | 980366 | ACTIVE |   | 2022-05-11 | GOOD |
| HR-055 | Q 411 | NC0419 | Q 411 1968 | CGS | 1968 | Disk in concrete post | C | Ganson Street at the rail crossing, 31 ft E of the track. Position scaled from the quad. | Erie | 980366 | ACTIVE |   | 2016-06-22 | GOOD |
| HR-056 | HRH 21 |   | HRH 21 2012 | HRH | 2012 | Disk in concrete dock | B | Union Ship Canal, S wall, 110 ft W of the head. Not found in 2023 under stockpiled stone. | Erie | 980364 | ACTIVE |   | 2023-08-15 | NOT FOUND |
| HR-057 | TIFFT ST |   | C OF BUF 120 1977 | C OF BUF | 1977 | Disk in bridge pier | B | In the SW pier of the Tifft Street overpass, 2.2 ft above grade. | Erie | 980364 | ACTIVE |   | 2022-08-03 | GOOD |
| HR-058 | OUTER HARBOR | NC0404 | OUTER HARBOR 1979 | NGS | 1979 | Disk in concrete post | C | Outer Harbor, 60 ft E of the shoreline path, 3 ft W of an orange carsonite witness post, post flush. | Erie | 980366 | ACTIVE | HR-059 | 2023-06-13 | GOOD |
| HR-059 | OUTER HARBOR AZ MK | NC0405 | OUTER HARBOR 1979 | NGS | 1979 | Disk in concrete post | C | Azimuth mark for OUTER HARBOR, 0.35 mi NNW, 18 ft E of the Fuhrmann Boulevard curb. | Erie | 980366 | ACTIVE | HR-058 | 2023-06-13 | GOOD |

… (37 more rows in the original file)

**Sheet: POSITION**

| POS\_ID | STN\_ID | DATUM | EPOCH | LAT | LON | ELLIP\_HT\_M | N\_USFT | E\_USFT | POS\_TYPE | HZ\_ACC\_FT | SOURCE\_ID | SURVEY\_DATE | FLAG | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P0001 | HR-001 | NAD 83(1996) |   | 42 46 01.87633 | 78 52 00.61131 | 147.547 | 1,008,355.65 | 1,072,167.26 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | SUPERSEDED |   |
| P0002 | HR-001 | NAD 83(2011) | 2010.00 | 42 46 01.87742 | 78 52 00.61346 | 147.523 | 1,008,355.76 | 1,072,167.10 | NGS-ADJ | 0.03 | NGS-19 | 2012-06-27 | CURRENT |   |
| P0003 | HR-002 | NAD 83(1986) |   | 42 46 04 | 78 52 02 |   | 1008571 | 1072064 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |
| P0004 | HR-003 | NAD 83(1996) |   | 42 47 22.51680 | 78 51 05.90022 | 144.093 | 1,016,505.81 | 1,076,273.97 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | SUPERSEDED |   |
| P0005 | HR-003 | NAD 83(2011) | 2010.00 | 42 47 22.51788 | 78 51 05.90237 | 144.069 | 1,016,505.92 | 1,076,273.81 | NGS-ADJ | 0.03 | NGS-19 | 2012-06-27 | CURRENT |   |
| P0006 | HR-004 | NAD 83(2011) | 2010.00 | 42 47 31.56753 | 78 51 08.75585 | 142.911 | 1,017,422.73 | 1,076,063.98 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0007 | HR-005 | NAD 83(1996) |   | 42 49 25.05053 | 78 51 11.27130 | 143.388 | 1,028,911.65 | 1,075,913.19 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | CURRENT |   |
| P0008 | HR-006 | NAD 83(1996) |   | 42 49 26.00894 | 78 51 20.86013 | 143.303 | 1,029,010.97 | 1,075,198.95 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | SUPERSEDED |   |
| P0009 | HR-006 | NAD 83(2011) | 2010.00 | 42 49 26.01002 | 78 51 20.86228 | 143.279 | 1,029,011.08 | 1,075,198.79 | NGS-ADJ | 0.03 | NGS-19 | 2012-06-27 | CURRENT |   |
| P0010 | HR-007 | NAD 83(2011) | 2010.00 | 42 49 48.43264 | 78 51 14.42169 | 143.44 | 1,031,279.47 | 1,075,686.03 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0011 | HR-008 | NAD 83(2011) | 2010.00 | 42 50 16.10817 | 78 51 21.63332 | 144.609 | 1,034,082.92 | 1,075,157.74 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0012 | HR-009 | NAD 83(2011) |   | 42 50 24.8 | 78 51 18.7 |   | 1034962 | 1075379 | HANDHELD | 30 | REC | 2016-06-22 | CURRENT |   |
| P0013 | HR-010 | NAD 83(1986) |   | 42 50 31 | 78 51 14 |   | 1035589 | 1075731 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |
| P0014 | HR-011 | NAD 83(2011) |   | 42 50 50.7 | 78 51 45.5 |   | 1037591 | 1073391 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0015 | HR-011 | NAD 83(2011) | 2010.00 | 42 50 50.52493 | 78 51 45.41427 | 142.215 | 1,037,572.89 | 1,073,397.56 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0016 | HR-012 | NAD 83(2011) |   | 42 54 28.0 | 78 54 17.0 |   | 1059629 | 1062190 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0017 | HR-012 | NAD 83(2011) | 2010.00 | 42 54 28.01318 | 78 54 16.92556 | 141.206 | 1,059,630.58 | 1,062,195.38 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0018 | HR-013 | NAD 83(2011) |   | 42 52 39.2 | 78 53 21.4 |   | 1048599 | 1066287 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0019 | HR-013 | NAD 83(2011) | 2010.00 | 42 52 39.38633 | 78 53 21.20984 | 142.317 | 1,048,618.24 | 1,066,301.69 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0020 | HR-014 | NAD 83(2011) | 2010.00 | 42 56 01.06680 | 78 54 30.95368 | 141.916 | 1,069,054.96 | 1,061,187.85 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0021 | HR-015 | NAD 83(2011) | 2010.00 | 42 56 06.39804 | 78 54 32.45587 | 141.41 | 1,069,595.10 | 1,061,078.20 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0022 | HR-016 | NAD 83(2011) |   | 42 54 01.1 | 78 53 52.6 |   | 1056899 | 1063995 | HANDHELD | 30 | REC | 2016-06-22 | CURRENT |   |
| P0023 | HR-017 | NAD 83(2011) |   | 42 54 02.9 | 78 54 05.0 |   | 1057085 | 1063073 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0024 | HR-017 | NAD 83(2011) | 2010.00 | 42 54 02.90394 | 78 54 04.79791 | 143.53 | 1,057,085.20 | 1,063,088.29 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0025 | HR-018 | NAD 83(2011) |   | 42 54 03.3 | 78 54 04.1 |   | 1057125 | 1063140 | HANDHELD | 30 | REC | 2016-06-22 | CURRENT |   |
| P0026 | HR-019 | NAD 83(2011) | 2010.00 | 42 54 12.17968 | 78 53 58.47820 | 149.283 | 1,058,022.46 | 1,063,562.18 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0027 | HR-020 | NAD 83(2011) | 2010.00 | 42 54 24.09058 | 78 54 02.77142 | 144.497 | 1,059,229.47 | 1,063,247.21 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0028 | HR-021 | NAD 83(2011) |   | 42 52 01.6 | 78 52 12.9 |   | 1044775 | 1071375 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0029 | HR-021 | NAD 83(2011) | 2010.00 | 42 52 01.44782 | 78 52 12.77804 | 143.966 | 1,044,759.60 | 1,071,383.66 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0030 | HR-022 | NAD 83(2011) | 2010.00 | 42 52 18.56424 | 78 52 23.06257 | 143.114 | 1,046,495.00 | 1,070,623.76 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0031 | HR-023 | NAD 83(2011) | 2010.00 | 42 51 11.75379 | 78 52 07.37712 | 142.375 | 1,039,727.47 | 1,071,768.80 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0032 | HR-024 | NAD 83(2011) |   | 42 54 59.3 | 78 54 11.1 |   | 1062796 | 1062641 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0033 | HR-024 | NAD 83(2011) | 2010.00 | 42 54 59.45677 | 78 54 11.25217 | 141.669 | 1,062,812.18 | 1,062,629.68 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0034 | HR-025 | NAD 83(1986) |   | 42 55 03 | 78 54 10 |   | 1063171 | 1062724 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |
| P0035 | HR-026 | NAD 83(2011) |   | 42 52 40.3 | 78 52 50.1 |   | 1048702 | 1068618 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0036 | HR-026 | NAD 83(2011) | 2010.00 | 42 52 40.48936 | 78 52 50.05466 | 143.151 | 1,048,721.60 | 1,068,621.72 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0037 | HR-027 | NAD 83(2011) | 2010.00 | 42 52 27.40603 | 78 52 40.43549 | 142.015 | 1,047,394.59 | 1,069,333.28 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0038 | HR-028 | NAD 83(2011) | 2010.00 | 42 52 11.35709 | 78 52 30.72335 | 142.085 | 1,045,767.35 | 1,070,050.80 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0039 | HR-029 | NAD 83(1996) |   | 42 55 44.35216 | 78 53 57.50962 | 145.379 | 1,067,353.35 | 1,063,669.30 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | SUPERSEDED |   |
| P0040 | HR-029 | NAD 83(2011) | 2010.00 | 42 55 44.35324 | 78 53 57.51177 | 145.355 | 1,067,353.46 | 1,063,669.14 | NGS-ADJ | 0.03 | NGS-19 | 2012-06-27 | CURRENT |   |
| P0041 | HR-030 | NAD 83(1986) |   | 42 56 44 | 78 54 36 |   | 1073403 | 1060829 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |
| P0042 | HR-031 | NAD 83(1996) |   | 42 56 51.34343 | 78 54 36.28801 | 144.893 | 1,074,146.31 | 1,060,810.82 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | SUPERSEDED |   |
| P0043 | HR-031 | NAD 83(2011) | 2010.00 | 42 56 51.34451 | 78 54 36.29017 | 144.869 | 1,074,146.42 | 1,060,810.66 | NGS-ADJ | 0.03 | NGS-19 | 2012-06-27 | CURRENT |   |
| P0044 | HR-032 | NAD 83(2011) |   | 42 56 55.6 | 78 54 31.9 |   | 1074576 | 1061139 | HANDHELD | 30 | REC | 2016-06-22 | CURRENT |   |
| P0045 | HR-033 | NAD 83(1996) |   | 42 57 15.74680 | 78 54 30.66272 | 148.947 | 1,076,615.20 | 1,061,238.73 | NGS-ADJ | 0.07 | NGS-09 | 1997-06-17 | CURRENT |   |
| P0046 | HR-034 | NAD 83(2011) |   | 42 57 16.6 | 78 54 31.7 |   | 1076702 | 1061162 | HANDHELD | 30 | REC | 2016-06-22 | CURRENT |   |
| P0047 | HR-035 | NAD 83(2011) |   | 42 55 23.6 | 78 54 22.4 |   | 1065260 | 1061810 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0048 | HR-035 | NAD 83(2011) | 2010.00 | 42 55 23.45484 | 78 54 22.18728 | 142.731 | 1,065,244.76 | 1,061,825.35 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0049 | HR-036 | NAD 83(2011) | 2010.00 | 42 52 52.46080 | 78 53 00.86523 | 142.886 | 1,049,936.38 | 1,067,821.15 | GNSS-NET | 0.05 | G19-01 | 2019-08-20 | CURRENT |   |
| P0050 | HR-037 | NAD 83(2011) |   | 42 52 50.4 | 78 53 28.5 |   | 1049735 | 1065763 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0051 | HR-037 | NAD 83(2011) | 2010.00 | 42 52 50.27542 | 78 53 28.62760 | 142.152 | 1,049,722.61 | 1,065,753.43 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0052 | HR-038 | NAD 83(2011) |   | 42 58 18.6 | 78 55 13.9 |   | 1082991 | 1058049 | HANDHELD | 30 | REC | 2016-06-22 | SUPERSEDED |   |
| P0053 | HR-038 | NAD 83(2011) | 2010.00 | 42 58 18.38806 | 78 55 14.06045 | 141.501 | 1,082,969.51 | 1,058,037.02 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0054 | HR-039 | NAD 83(2011) | 2010.00 | 42 58 11.69985 | 78 55 23.08732 | 140.63 | 1,082,295.12 | 1,057,363.22 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0055 | HR-040 | NAD 83(2011) | 2010.00 | 42 58 37.93004 | 78 55 36.24857 | 140.418 | 1,084,954.56 | 1,056,395.61 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0056 | HR-041 | NAD 83(2011) | 2010.00 | 42 58 49.52352 | 78 55 41.15037 | 140.461 | 1,086,129.74 | 1,056,036.05 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0057 | HR-042 | NAD 83(1986) |   | 42 59 15 | 78 55 36 |   | 1088707 | 1056429 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |
| P0058 | HR-043 | NAD 83(2011) | 2010.00 | 43 00 12.37931 | 78 54 49.18547 | 141.01 | 1,094,502.31 | 1,059,931.62 | GNSS-NET | 0.05 | G23-01 | 2023-10-18 | CURRENT |   |
| P0059 | HR-044 | NAD 83(1986) |   | 43 00 37 | 78 53 59 |   | 1096980 | 1063670 | SCALED | 600 | NGS-19 | 1991-06-15 | CURRENT |   |

… (59 more rows in the original file)

**Sheet: HEIGHT**

| HT\_ID | STN\_ID | VDATUM | HEIGHT\_USFT | METHOD | HT\_ORDER | SOURCE\_ID | SURVEY\_DATE | FLAG | REMARKS |
|---|---|---|---|---|---|---|---|---|---|
| H0001 | HR-001 | NGVD 29 | 598.801 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0002 | HR-001 | NAVD 88 | 598.214 | LEVEL | 2-I | NGS-19 | 1991-06-15 | CURRENT |   |
| H0003 | HR-001 | IGLD 85 | 598.055 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0004 | HR-003 | NGVD 29 | 587.502 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0005 | HR-003 | NAVD 88 | 586.902 | LEVEL | 2-I | NGS-19 | 1991-06-15 | CURRENT |   |
| H0006 | HR-003 | IGLD 85 | 586.748 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0007 | HR-004 | NAVD 88 | 583.117 | LEVEL | 2-II | L98-01 | 1998-07-16 | CURRENT |   |
| H0008 | HR-004 | IGLD 85 | 582.965 | COMPUTED |   | L98-01 | 1998-07-16 | CURRENT |   |
| H0009 | HR-005 | NGVD 29 | 585.259 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0010 | HR-005 | NAVD 88 | 584.661 | LEVEL | 2-I | NGS-19 | 1991-06-15 | CURRENT |   |
| H0011 | HR-005 | IGLD 85 | 584.511 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0012 | HR-006 | NGVD 29 | 584.971 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0013 | HR-006 | NAVD 88 | 584.385 | LEVEL | 2-I | NGS-19 | 1991-06-15 | CURRENT |   |
| H0014 | HR-006 | IGLD 85 | 584.235 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0015 | HR-007 | NAVD 88 | 584.902 | LEVEL | 2-II | L98-01 | 1998-07-16 | CURRENT |   |
| H0016 | HR-007 | IGLD 85 | 584.753 | COMPUTED |   | L98-01 | 1998-07-16 | CURRENT |   |
| H0017 | HR-008 | NAVD 88 | 588.773 | LEVEL | 2-II | L98-01 | 1998-07-16 | CURRENT |   |
| H0018 | HR-008 | IGLD 85 | 588.623 | COMPUTED |   | L98-01 | 1998-07-16 | CURRENT |   |
| H0019 | HR-009 | NGVD 29 | 591.932 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0020 | HR-009 | NAVD 88 | 591.336 | LEVEL | 2-II | L98-01 | 1998-07-16 | CURRENT |   |
| H0021 | HR-009 | IGLD 85 | 591.186 | COMPUTED |   | L98-01 | 1998-07-16 | CURRENT |   |
| H0022 | HR-010 | NGVD 29 | 597.658 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0023 | HR-010 | NAVD 88 | 597.066 | LEVEL | 1-II | NGS-19 | 1991-06-15 | CURRENT |   |
| H0024 | HR-010 | IGLD 85 | 596.914 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0025 | HR-011 | NAVD 88 | 580.948 | LEVEL | 2-II | L98-01 | 1998-07-16 | CURRENT |   |
| H0026 | HR-011 | IGLD 85 | 580.801 | COMPUTED |   | L98-01 | 1998-07-16 | CURRENT |   |
| H0027 | HR-012 | NGVD 29 | 578.426 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0028 | HR-012 | NAVD 88 | 577.826 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0029 | HR-012 | IGLD 85 | 577.684 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0030 | HR-013 | NAVD 88 | 581.402 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0031 | HR-013 | IGLD 85 | 581.257 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0032 | HR-014 | NGVD 29 | 580.811 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0033 | HR-014 | NAVD 88 | 580.214 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0034 | HR-014 | IGLD 85 | 580.074 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0035 | HR-015 | NGVD 29 | 579.154 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0036 | HR-015 | NAVD 88 | 578.57 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0037 | HR-015 | IGLD 85 | 578.431 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0038 | HR-016 | NGVD 29 | 603.483 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0039 | HR-016 | NAVD 88 | 602.879 | LEVEL | 1-II | NGS-19 | 1991-06-15 | CURRENT |   |
| H0040 | HR-016 | IGLD 85 | 602.73 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0041 | HR-017 | NGVD 29 | 586.022 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0042 | HR-017 | NAVD 88 | 585.432 | LEVEL | 1-II | NGS-19 | 1991-06-15 | CURRENT |   |
| H0043 | HR-017 | IGLD 85 | 585.288 | COMPUTED |   | NGS-19 | 1991-06-15 | CURRENT |   |
| H0044 | HR-019 | NAVD 88 | 604.318 | LEVEL | 2-II | L17-02 | 2017-05-18 | SUSPECT | Flagged 2025-05-02, see L25-04 |
| H0045 | HR-019 | IGLD 85 | 604.169 | COMPUTED |   | L17-02 | 2017-05-18 | SUSPECT | Flagged 2025-05-02, see L25-04 |
| H0046 | HR-020 | NAVD 88 | 588.651 | LEVEL | 2-II | L17-02 | 2017-05-18 | CURRENT |   |
| H0047 | HR-020 | IGLD 85 | 588.506 | COMPUTED |   | L17-02 | 2017-05-18 | CURRENT |   |
| H0048 | HR-021 | NGVD 29 | 587.341 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0049 | HR-021 | NAVD 88 | 586.74 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0050 | HR-021 | IGLD 85 | 586.593 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0051 | HR-022 | NAVD 88 | 583.965 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0052 | HR-022 | IGLD 85 | 583.819 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0053 | HR-023 | NAVD 88 | 581.527 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0054 | HR-023 | IGLD 85 | 581.38 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0055 | HR-024 | NGVD 29 | 579.991 | LEVEL |   | COE-88 | 1988-06-01 | HISTORICAL |   |
| H0056 | HR-024 | NAVD 88 | 579.386 | LEVEL | 2-I | L12-03 | 2012-08-22 | CURRENT |   |
| H0057 | HR-024 | IGLD 85 | 579.245 | COMPUTED |   | L12-03 | 2012-08-22 | CURRENT |   |
| H0058 | HR-025 | NGVD 29 | 588.6 | LEVEL |   | NGS-19 | 1968-10-01 | HISTORICAL |   |
| H0059 | HR-025 | NAVD 88 | 588.004 | LEVEL | 2-0 | NGS-19 | 1991-06-15 | CURRENT |   |

… (148 more rows in the original file)

**Sheet: RECOVERY**

| REC\_ID | STN\_ID | REC\_DATE | CREW | COND | NARRATIVE |
|---|---|---|---|---|---|
| R0001 | HR-001 | 1991-07-17 | EM | GOOD | Added to the database. As described. |
| R0002 | HR-001 | 1992-09-17 | EM | GOOD | Found by taping the ties. |
| R0003 | HR-001 | 1998-05-23 | EM | GOOD | As described. Easy to find. |
| R0004 | HR-001 | 2004-06-09 | EM | GOOD | Good, legible stamping. |
| R0005 | HR-001 | 2010-09-11 | FC/EM | GOOD | Found by taping the ties. |
| R0006 | HR-001 | 2016-05-18 | CB/EM | GOOD | Good, legible stamping. |
| R0007 | HR-001 | 2022-07-10 | CB/CW | GOOD | As described. Photographed. |
| R0008 | HR-001 | 2024-06-11 | BP/CW | GOOD | Found and cleaned. |
| R0009 | HR-002 | 1991-09-23 | EM | GOOD | Added to the database. As described. |
| R0010 | HR-002 | 1992-08-03 | EM | GOOD | As described. |
| R0011 | HR-002 | 2000-07-10 | EM | GOOD | As described. Easy to find. |
| R0012 | HR-002 | 2008-07-14 | EM | GOOD | Found and cleaned. |
| R0013 | HR-002 | 2016-09-11 | FC/EM | GOOD | Found and cleaned. |
| R0014 | HR-002 | 2018-07-19 | CB/EM | GOOD | As described. Brushed off and photographed. |
| R0015 | HR-003 | 1989-09-27 | EM | GOOD | Added to the database. As described. |
| R0016 | HR-003 | 1992-06-13 | EM | GOOD | As described. Easy to find. |
| R0017 | HR-003 | 1998-07-17 | EM | GOOD | As described. Easy to find. |
| R0018 | HR-003 | 2004-06-23 | EM | GOOD | As described. |
| R0019 | HR-003 | 2010-05-02 | FC/EM | GOOD | Found and cleaned. |
| R0020 | HR-003 | 2016-06-18 | CB/EM | GOOD | As described. Photographed. |
| R0021 | HR-003 | 2022-05-25 | BP/CW | GOOD | As described. Brushed off and photographed. |
| R0022 | HR-003 | 2023-05-30 | BP/CW | GOOD | As described. Photographed. |
| R0023 | HR-004 | 1998-06-02 | EM | MONUMENTED | Set. |
| R0024 | HR-004 | 1998-07-16 | FC/EM | GOOD | Leveled for L98-01. |
| R0025 | HR-004 | 2000-08-18 | EM | GOOD | Found by taping the ties. |
| R0026 | HR-004 | 2007-07-02 | EM | GOOD | As described. |
| R0027 | HR-004 | 2014-06-02 | CB/EM | GOOD | Found and cleaned. |
| R0028 | HR-004 | 2021-09-11 | CB/CW | GOOD | As described. |
| R0029 | HR-004 | 2022-08-02 | BP/CW | GOOD | Good, legible stamping. |
| R0030 | HR-005 | 1989-10-25 | EM | GOOD | Added to the database. As described. |
| R0031 | HR-005 | 1992-10-21 | EM | GOOD | As described. |
| R0032 | HR-005 | 1999-08-11 | EM | GOOD | As described. |
| R0033 | HR-005 | 2006-06-04 | EM | GOOD | As described. Easy to find. |
| R0034 | HR-005 | 2013-07-19 | FC/EM | GOOD | As described. |
| R0035 | HR-005 | 2020-09-19 | CB/EM | GOOD | As described. Brushed off and photographed. |
| R0036 | HR-005 | 2022-06-21 | BP/CW | GOOD | As described. Photographed. |
| R0037 | HR-006 | 1991-08-21 | EM | GOOD | Added to the database. As described. |
| R0038 | HR-006 | 1992-10-21 | EM | GOOD | As described. Brushed off and photographed. |
| R0039 | HR-006 | 1997-10-03 | EM | GOOD | Found by taping the ties. |
| R0040 | HR-006 | 2002-10-02 | EM | GOOD | Good, legible stamping. |
| R0041 | HR-006 | 2007-05-13 | EM | GOOD | Good, legible stamping. |
| R0042 | HR-006 | 2012-08-17 | FC/EM | GOOD | As described. Easy to find. |
| R0043 | HR-006 | 2017-09-18 | FC/EM | GOOD | Found by taping the ties. |
| R0044 | HR-006 | 2022-06-21 | BP/CW | GOOD | As described. |
| R0045 | HR-007 | 1998-07-16 | FC/EM | GOOD | Leveled for L98-01. |
| R0046 | HR-007 | 1998-08-18 | EM | MONUMENTED | Set. |
| R0047 | HR-007 | 2000-09-02 | EM | GOOD | As described. |
| R0048 | HR-007 | 2008-08-07 | EM | GOOD | Good, legible stamping. |
| R0049 | HR-007 | 2016-10-06 | FC/EM | GOOD | Good, legible stamping. |
| R0050 | HR-007 | 2023-08-15 | BP/CW | GOOD | Found by taping the ties. |
| R0051 | HR-008 | 1998-07-16 | FC/EM | GOOD | Leveled for L98-01. |
| R0052 | HR-008 | 1998-08-14 | EM | MONUMENTED | Set. |
| R0053 | HR-008 | 2000-06-09 | EM | GOOD | As described. Easy to find. |
| R0054 | HR-008 | 2008-05-14 | EM | GOOD | Found by taping the ties. |
| R0055 | HR-008 | 2016-09-16 | FC/EM | GOOD | Found and cleaned. |
| R0056 | HR-008 | 2022-06-21 | BP/CW | GOOD | As described. |
| R0057 | HR-009 | 1991-07-21 | EM | GOOD | Added to the database. As described. |
| R0058 | HR-009 | 1992-07-21 | EM | GOOD | As described. Easy to find. |
| R0059 | HR-009 | 1998-07-16 | FC/EM | GOOD | Leveled for L98-01. |

… (449 more rows in the original file)

**Sheet: SOURCE**

| SOURCE\_ID | TITLE | SOURCE\_DATE | PARTY | SOURCE\_TYPE | NOTES |
|---|---|---|---|---|---|
| COE-88 | Corps harbor bench mark list, NGVD 29 | 1988-06-01 | USACE Buffalo | List | Typed in from the paper list. |
| NGS-09 | NGS datasheets, retrieved Oct 2009 | 2009-10-14 | NGS | Datasheet | NAD 83(1996) positions. |
| NGS-19 | NGS datasheets, retrieved Nov 2019 | 2019-11-06 | NGS | Datasheet | NAD 83(2011) where NGS had it at the time. NAVD 88 and dynamic heights carried to 0.001 m, converted on entry. |
| REC | Handheld positions from recovery visits |   | HRH | Handheld | Good to about 30 ft. |
| L98-01 | Lackawanna to Woodlawn levels | 1998-07-16 | HRH (E. Murphy) | Leveling | Held HR-010. Closed on HR-003 at -0.006. |
| L12-03 | Harbor-wide levels, Outer Harbor to the lock and N | 2012-08-22 | HRH (F. Cruz) | Leveling | Held HR-026 and HR-029. Checked HR-017 at -0.001 and HR-053 at +0.002. |
| L17-02 | City and river marks | 2017-05-18 | HRH (F. Cruz) | Leveling | Held HR-026 and HR-032. Third party marks picked up for the dredging contract. |
| G19-01 | Harbor static GNSS network | 2019-08-20 | HRH (C. Burke) | GNSS | Constrained to 4 CORS, NAD 83(2011) epoch 2010.00. |
| S19-06 | Lakeshore Geomatics control, terminals and City Ship Canal | 2019-06-12 | Lakeshore Geomatics | GNSS | Delivered as a spreadsheet, positions and grid coordinates loaded as received. Job LG19-044. Heights GEOID12B. |
| L21-02 | River Road levels | 2021-06-16 | HRH (F. Cruz) | Leveling | Held HR-032. Checked HR-039 at +0.003. Entered 2021-07-08 by summer help. |
| L22-01 | Outer Harbor and lakefront levels | 2022-05-11 | HRH (F. Cruz) | Leveling | Held HR-017. Checked HR-026 at -0.002. |
| L23-02 | Fall check run, Ohio Street to the lock | 2023-09-13 | HRH (F. Cruz) | Leveling | Check only, no heights entered. Held HR-026. HR-017 +0.002, HR-012 -0.001, HR-014 +0.001, HR-021 -0.002, HR-022 +0.003, HR-024 +0.002, HR-029 -0.002, HR-071 +0.001. |
| G23-01 | Harbor and river GNSS with total station ties | 2023-10-18 | HRH (C. Burke) | GNSS | Constrained to 4 CORS, NAD 83(2011) epoch 2010.00. Wall and pier marks tied by total station. |
| L24-02 | Erie Basin levels | 2024-05-22 | HRH (F. Cruz) | Leveling | Held HR-017. Checked HR-026 at +0.003. |
| L24-05 | Tonawanda Island levels | 2024-08-21 | HRH (F. Cruz) | Leveling | Held HR-050. Checked HR-047 at -0.004. |
| L25-04 | Lakefront walk to the lock, new marks | 2025-04-16 | HRH (F. Cruz) | Leveling | Held HR-017. Checked HR-019 at +0.088, put down as frost in the post and flagged. Ran single marks N from there, no other old marks tied. |
| L25-07 | Unity Island levels | 2025-05-22 | HRH (F. Cruz) | Leveling | Held HR-090. HR-035 came in +0.090 on its 2012 height, newer value taken. |
| L25-09 | Pumping station levels | 2025-09-10 | HRH (F. Cruz) | Leveling | Held HR-063. Closed back on HR-063 at 0.001. |

**Sheet: CHANGE\_LOG**

| LOG\_ID | LOG\_DATE | TABLE | KEY | FIELD | OLD | NEW | REASON | BY |
|---|---|---|---|---|---|---|---|---|
| C0301 | 2023-08-21 | STATION | HR-056 | LAST\_COND | GOOD | NOT FOUND | Recovery 2023-08-15 | EM |
| C0302 | 2023-09-20 | SOURCE | L23-02 | (all) |   | added | Check run, no heights changed | EM |
| C0303 | 2023-11-06 | POSITION | (36 rows) | (all) | handheld | G23-01 | GNSS positions loaded | EM |
| C0304 | 2024-06-04 | STATION | HR-084 to HR-086 | (all) |   | added | New marks, L24-02 | EM |
| C0305 | 2024-09-03 | HEIGHT | HR-080 to HR-083 | HEIGHT\_USFT |   | added | L24-05 | EM |
| C0306 | 2024-09-03 | STATION | HR-083 | (all) |   | added | New rod mark | EM |
| C0307 | 2025-05-02 | HEIGHT | HR-019 | FLAG | CURRENT | SUSPECT | L25-04 check +0.088 | EM |
| C0308 | 2025-05-02 | STATION | HR-087 to HR-091 | (all) |   | added | New marks, L25-04 | EM |
| C0309 | 2025-06-09 | HEIGHT | HR-035 | FLAG | CURRENT | SUPERSEDED | 2012 row replaced | EM |
| C0310 | 2025-06-09 | HEIGHT | HR-035 | HEIGHT\_USFT | 582.871 | 582.961 | L25-07 newer leveling | EM |
| C0311 | 2025-06-09 | STATION | HR-092 to HR-094 | (all) |   | added | New marks, L25-07 | EM |
| C0312 | 2025-09-18 | STATION | HR-095 to HR-096 | (all) |   | added | New marks, L25-09 | EM |
| C0313 | 2025-12-19 | RECOVERY | (16 rows) | (all) |   | added | 2025 season recoveries | EM |
| C0314 | 2026-02-11 | (all) | (all) | VERSION | 2026.1 | 2026.2 | Boat load 2026 cut | JM |
| C0315 | 2026-02-11 | STATION | HR-078 | DESCRIPTION | City Ship Canal, head of canal | City Ship Canal, head of the canal at the S end, disk in top of wall on the Ohio Street side, about 7 ft back from the water. | Filled out from Lakeshore sketch | JM |

## HRH\_boat\_load\_2026.csv

[Open the file](inputs/HRH_boat_load_2026.csv) · CSV table, 6 KB

| STN\_ID | DESIGNATION | N\_USFT | E\_USFT | NAVD88\_USFT | IGLD85\_USFT | HZ\_SOURCE | VT\_SOURCE | LAST\_RECOV |
|---|---|---|---|---|---|---|---|---|
| HR-001 | ATHOL 2 | 1008355.76 | 1072167.10 | 598.21 | 598.05 | NGS-19 | NGS-19 | 2024-06-11 |
| HR-003 | WOODLAWN | 1016505.92 | 1076273.81 | 586.90 | 586.75 | NGS-19 | NGS-19 | 2023-05-30 |
| HR-004 | HRH 1 | 1017422.73 | 1076063.98 | 583.12 | 582.97 | G19-01 | L98-01 | 2022-08-02 |
| HR-005 | SHIP CANAL EAST |   |   | 584.66 | 584.51 |   | NGS-19 | 2022-06-21 |
| HR-006 | SHIP CANAL WEST | 1029011.08 | 1075198.79 | 584.38 | 584.24 | NGS-19 | NGS-19 | 2022-06-21 |
| HR-007 | HRH 2 | 1031279.47 | 1075686.03 | 584.90 | 584.75 | G19-01 | L98-01 | 2023-08-15 |
| HR-008 | HRH 3 | 1034082.92 | 1075157.74 | 588.77 | 588.62 | G19-01 | L98-01 | 2022-06-21 |
| HR-011 | SMALL BOAT | 1037572.89 | 1073397.56 | 580.95 | 580.80 | G19-01 | L98-01 | 2024-05-14 |
| HR-012 | BIRD ISLAND PIER | 1059630.58 | 1062195.38 | 577.83 | 577.68 | G19-01 | L12-03 | 2023-09-12 |
| HR-013 | LIGHTHOUSE 1833 | 1048618.24 | 1066301.69 | 581.40 | 581.26 | G19-01 | L12-03 | 2024-07-18 |
| HR-014 | LOCK WALL | 1069054.96 | 1061187.85 | 580.21 | 580.07 | G19-01 | L12-03 | 2023-09-12 |
| HR-015 | LOCK GUIDE WALL N | 1069595.10 | 1061078.20 | 578.57 | 578.43 | G19-01 | L12-03 | 2022-09-27 |
| HR-016 | R 411 |   |   | 602.88 | 602.73 |   | NGS-19 | 2021-10-06 |
| HR-017 | K 411 | 1057085.20 | 1063088.29 | 585.43 | 585.29 | G19-01 | NGS-19 | 2025-06-03 |
| HR-019 | FRONT PARK | 1058022.46 | 1063562.18 |   |   | G23-01 |   | 2025-04-16 |
| HR-020 | PEACE BRIDGE PIER | 1059229.47 | 1063247.21 | 588.65 | 588.51 | G23-01 | L17-02 | 2023-08-22 |
| HR-021 | OHIO ST BRIDGE | 1044759.60 | 1071383.66 | 586.74 | 586.59 | G23-01 | L12-03 | 2023-09-13 |
| HR-022 | RIVER FEST | 1046495.00 | 1070623.76 | 583.97 | 583.82 | G23-01 | L12-03 | 2023-09-13 |
| HR-023 | SLIP 3 | 1039727.47 | 1071768.80 | 581.53 | 581.38 | G19-01 | L12-03 | 2024-05-14 |
| HR-024 | CANAL WALL FERRY | 1062812.18 | 1062629.68 | 579.39 | 579.25 | G23-01 | L12-03 | 2023-09-12 |
| HR-026 | NAVAL PARK | 1048721.60 | 1068621.72 | 584.13 | 583.98 | G19-01 | NGS-19 | 2024-07-18 |
| HR-027 | HRH 13 | 1047394.59 | 1069333.28 | 580.38 | 580.23 | G23-01 | L12-03 | 2022-05-11 |
| HR-028 | HRH 14 | 1045767.35 | 1070050.80 | 580.61 | 580.47 | G23-01 | L12-03 | 2022-05-11 |
| HR-029 | SCAJAQUADA | 1067353.46 | 1063669.14 | 591.48 | 591.34 | NGS-19 | NGS-19 | 2023-09-12 |
| HR-032 | ONTARIO ST |   |   | 601.72 | 601.57 |   | NGS-19 | 2022-10-12 |
| HR-033 | RIVERSIDE |   |   | 603.25 | 603.11 |   | NGS-19 | 2023-06-14 |
| HR-035 | UNITY PUMP | 1065244.76 | 1061825.35 | 582.96 | 582.82 | G23-01 | L25-07 | 2025-05-21 |
| HR-036 | HRH 15 | 1049936.38 | 1067821.15 | 583.25 | 583.10 | G19-01 | L12-03 | 2022-07-07 |
| HR-037 | ERIE BASIN LIGHT | 1049722.61 | 1065753.43 | 580.88 | 580.74 | G23-01 | L12-03 | 2024-07-18 |
| HR-038 | RIVER RD PUMP | 1082969.51 | 1058037.02 | 578.94 | 578.94 | G23-01 | L21-02 | 2023-06-14 |
| HR-039 | HUNTLEY INTAKE | 1082295.12 | 1057363.22 | 576.10 | 575.97 | G23-01 | L17-02 | 2021-06-16 |
| HR-040 | HRH 16 | 1084954.56 | 1056395.61 | 575.43 | 575.29 | G23-01 | L12-03 | 2022-10-12 |
| HR-041 | HRH 17 | 1086129.74 | 1056036.05 | 575.62 | 575.48 | G23-01 | L12-03 | 2022-10-12 |
| HR-043 | ISLE VIEW | 1094502.31 | 1059931.62 | 577.38 | 577.25 | G23-01 | L17-02 | 2023-06-14 |
| HR-045 | CITY SHIP CANAL | 1043932.81 | 1071084.46 | 581.06 | 580.92 | G23-01 | L17-02 | 2024-07-17 |
| HR-046 | NIAWANDA | 1099707.88 | 1066496.65 | 574.87 | 574.74 | G23-01 | L17-02 | 2023-06-15 |
| HR-047 | CANAL MOUTH | 1101389.63 | 1068658.63 | 577.93 | 577.80 | G23-01 | L17-02 | 2023-06-15 |
| HR-048 | HRH 18 | 1101097.72 | 1067650.83 | 576.05 | 575.92 | G23-01 | L12-03 | 2022-10-13 |
| HR-049 | GATEWAY | 1101829.52 | 1069333.21 | 571.28 | 571.15 | G23-01 | L17-02 | 2024-08-20 |
| HR-050 | NT INTAKE | 1104179.33 | 1066988.51 | 579.60 | 579.47 | G23-01 | L17-02 | 2023-06-15 |
| HR-052 | N 88 | 1050946.68 | 1067930.01 | 588.32 | 588.17 | G19-01 | L12-03 | 2024-07-18 |
| HR-053 | N 88 RESET | 1050948.68 | 1067932.12 | 589.25 | 589.11 | G19-01 | NGS-19 | 2024-07-18 |
| HR-054 | HRH 20 | 1041552.16 | 1071655.23 | 580.79 | 580.64 | G23-01 | L12-03 | 2022-05-11 |
| HR-057 | TIFFT ST | 1037140.15 | 1074875.51 | 589.08 | 588.93 | G23-01 | L17-02 | 2022-08-03 |
| HR-058 | OUTER HARBOR |   |   | 582.44 | 582.29 |   | NGS-19 | 2023-06-13 |
| HR-060 | HRH 22 | 1052931.52 | 1065457.45 | 587.13 | 586.99 | G23-01 | L12-03 | 2022-07-07 |
| HR-061 | LAKEFRONT POOL | 1053946.16 | 1064966.89 | 588.43 | 588.28 | G23-01 | L17-02 | 2023-08-22 |
| HR-063 | COLONEL WARD | 1056474.93 | 1063191.75 | 590.30 | 590.15 | G19-01 | L12-03 | 2025-09-10 |
| HR-064 | INTAKE CRIB LANDING |   |   | 582.54 | 582.39 |   | L12-03 | 2022-07-07 |
| HR-065 | UNION SHIP CANAL N | 1036113.64 | 1074523.75 | 581.70 | 581.55 | G23-01 | L17-02 | 2021-08-04 |
| HR-066 | HRH 31 | 1080745.11 | 1058441.55 | 576.38 | 576.38 | G23-01 | L21-02 | 2023-06-14 |
| HR-067 | HRH 32 | 1084613.73 | 1056982.14 | 574.59 | 574.59 | G23-01 | L21-02 | 2023-06-14 |
| HR-068 | HRH 33 | 1090379.33 | 1057385.71 | 578.26 | 578.26 | G23-01 | L21-02 | 2023-06-14 |
| HR-069 | HRH 34 |   |   | 573.92 | 573.92 |   | L21-02 | 2022-10-12 |
| HR-070 | HRH 35 | 1095454.06 | 1061448.75 | 580.05 | 580.05 | G23-01 | L21-02 | 2024-08-20 |
| HR-071 | HRH 36 | 1042064.11 | 1070923.38 | 580.96 | 580.81 | G23-01 | L22-01 | 2023-09-13 |
| HR-072 | HRH 37 | 1054880.21 | 1063995.71 | 584.21 | 584.06 | G23-01 | L22-01 | 2023-08-22 |
| HR-073 | HRH 38 | 1051868.26 | 1065780.64 | 586.61 | 586.47 | G23-01 | L22-01 | 2024-07-18 |
| HR-074 | LG 19-1 | 1040448.91 | 1071178.82 |   |   | S19-06 |   | 2022-05-11 |

… (22 more rows in the original file)

## L26-03\_level\_report.pdf

[Open the file](inputs/L26-03_level_report.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
L26-03   Horseshoe Reef Hydrographic, Inc., Buffalo, NY
Page 1
Horseshoe Reef Hydrographic, Inc.
Level line L26-03, Slip 3 to Black Rock Lock
Party chief F. Cruz, rod B. Pena. Run 8 to 12 June 2026. Reduced and adjusted 18 June 2026.
Item
Instrument
Digital level, 0.3 mm/km, with a pair of 2 m invar bar code staffs
Procedure
Double run, second order class I. Sights 50 m or less, setups balanced to 2 m
Collimation
Checked daily, largest 2.1 arc-seconds
Corrections
Staff scale, staff temperature, refraction, orthometric
Allowable
6 mm x sqrt(K) between forward and backward runs
Held
HR-017 K 411, 585.432 ft NAVD 88 (NGS, first order class II)
Units
Differences in meters. Heights in US survey feet
1. Sections south of K 411
From
To
Dist km
Forward m
Backward m
F+B mm
Allow mm
Mean m
HR-017
HR-089
1.17
-0.07878
+0.07910
+0.32
6.5
-0.07894
HR-089
HR-088
0.96
-0.22296
+0.22205
-0.91
5.9
-0.22251
HR-088
HR-085
0.79
-0.20050
+0.20061
+0.11
5.3
-0.20056
HR-085
HR-026
1.12
+0.13336
-0.13120
+2.16
6.3
+0.13228
HR-026
HR-022
1.16
-0.03485
+0.03586
+1.01
6.5
-0.03535
HR-022
HR-021
0.75
+0.83216
-0.83144
+0.72
5.2
+0.83180
HR-021
HR-045
0.38
-1.73079
+1.72992
-0.87
3.7
-1.73035
HR-045
OH 4
0.85
+0.19056
-0.19105
-0.49
5.5
+0.19081
OH 4
HR-071
1.04
-0.22324
+0.22421
+0.97
6.1
-0.22373
HR-071
OH 2
0.47
-0.05383
+0.05468
+0.85
4.1
-0.05425
OH 2
OH 1
0.37
+0.13224
-0.13355
-1.31
3.7
+0.13289
OH 1
HR-023
0.72
+0.09509
-0.09510
-0.01
5.1
+0.09509
2. Sections north of K 411
From
To
Dist km
Forward m
Backward m
F+B mm
Allow mm
Mean m
HR-017
HR-019
0.44
+5.78449
-5.78269
+1.80
4.0
+5.78359
HR-019
HR-012
0.83
-8.07425
+8.07470
+0.45
5.5
-8.07447
HR-012
HR-024
1.24
+0.47632
-0.47527
+1.05
6.7
+0.47580
HR-024
HR-090
0.18
+1.16106
-1.16030
+0.76
2.6
+1.16068
HR-090
HR-029
1.67
+2.52301
-2.52571
-2.70
7.8
+2.52436
HR-029
HR-091
0.90
-3.56957
+3.56947
-0.10
5.7
-3.56952
HR-091
HR-014
0.37
+0.13728
-0.13704
+0.24
3.7
+0.13716
Total 15.4 km of line, double run. All sections passed on the first pair of runs except HR-022 to HR-021,
which was rerun on 9 June for traffic on the lift bridge. The rerun is shown.

--- page 2 of 2 ---
L26-03   Horseshoe Reef Hydrographic, Inc., Buffalo, NY
Page 2
3. Adjusted heights, NAVD 88
Station
Name
Height US ft
Std dev ft
Run
HR-023
SLIP 3
581.617
0.011
06-08/09
OH 1
OH 1 (Lakeshore, 2026)
581.305
0.010
06-08/09
OH 2
OH 2 (Lakeshore, 2026)
580.869
0.010
06-08/09
HR-071
HRH 36
581.047
0.010
06-08/09
OH 4
OH 4 (Lakeshore, 2026)
581.781
0.009
06-08/09
HR-045
CITY SHIP CANAL
581.155
0.009
06-08/09
HR-021
OHIO ST BRIDGE
586.832
0.008
06-08/09
HR-022
RIVER FEST
584.103
0.008
06-09/10
HR-026
NAVAL PARK
584.219
0.007
06-09/10
HR-085
HRH 44
583.785
0.006
06-09/10
HR-088
HRH 47
584.443
0.005
06-09/10
HR-089
HRH 48
585.173
0.004
06-09/10
HR-017
K 411
585.432
held
06-10
HR-019
FRONT PARK
604.407
0.003
06-11
HR-012
BIRD ISLAND PIER
577.916
0.004
06-11
HR-024
CANAL WALL FERRY
579.477
0.006
06-11
HR-090
HRH 49
583.285
0.006
06-11
HR-029
SCAJAQUADA
591.567
0.007
06-12
HR-091
HRH 50
579.856
0.008
06-12
HR-014
LOCK WALL
580.306
0.008
06-12
4. Remarks
K 411 is the highest order mark on the line and sits in the middle of it, so I held it alone and let everything
else float. Same as we did for L25-04.
The four marks from L25-04 that we could get to (HR-088, 089, 090, 091) all come back within 0.002 ft of last
year, so I am happy with the line.
HR-087 was behind the sewer authority fence and is not in this run. OH 3 and OH 5 were blocked by
stockpiles and were not leveled.
I have not compared the rest of the marks to the database. The heights above are ready to go in.
F. Cruz, 18 June 2026
```

## LG26-118\_outer\_harbor\_control.xlsx

[Open the file](inputs/LG26-118_outer_harbor_control.xlsx) · Excel workbook, 7 KB

**Sheet: Coordinates**

| LAKESHORE GEOMATICS, PLLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Job LG26-118  Outer Harbor control densification |   |   |   |   |   |   |   |   |   |
| Client: Horseshoe Reef Hydrographic, Inc. |   |   |   |   |   |   |   |   |   |
| Horizontal: NAD 83(2011) epoch 2010.00, SPCS NY West 3103.  Vertical: NAVD 88 by GNSS, GEOID18 |   |   |   |   |   |   |   |   |   |
| Point | Latitude (N) | Longitude (W) | Ellip. ht (m) | Northing (ft) | Easting (ft) | Elev (ft) | Grid scale factor | NGS modeled gravity (mgal) | Set / observed |
| OH 1 | 42 51 22.35621 | 78 52 26.75757 | 142.289 | 1,040,807.82 | 1,070,331.12 | 581.25 | 0.9999 | 980365 | 2026-05-19 |
| OH 2 | 42 51 29.84973 | 78 52 32.50904 | 142.144 | 1,041,567.91 | 1,069,905.38 | 580.78 | 0.9999 | 980366 | 2026-05-19 |
| OH 3 | 42 51 40.20536 | 78 52 39.39862 | 142.533 | 1,042,618.05 | 1,069,395.92 | 582.07 | 0.9999 | 980366 | 2026-05-19 |
| OH 4 | 42 51 52.42733 | 78 52 45.53455 | 142.437 | 1,043,856.94 | 1,068,943.30 | 581.77 | 0.9999 | 980366 | 2026-05-20 |
| OH 5 | 42 52 07.68140 | 78 52 50.25510 | 142.02 | 1,045,402.43 | 1,068,597.21 | 580.41 | 0.9999 | 980367 | 2026-05-20 |

**Sheet: Marks**

| Point | Stamping | Setting | Location |
|---|---|---|---|
| OH 1 | OH 1 2026 | Disk in concrete dock | Outer Harbor, Slip 3 to Slip 2 bulkhead, top of cap 5.5 ft from the face, 40 ft S of a blue cleat. |
| OH 2 | OH 2 2026 | Disk in concrete dock | Outer Harbor, bulkhead at the kayak launch, 4.0 ft from the face and 2.5 ft N of the stair. |
| OH 3 | OH 3 2026 | Disk in concrete light base | Outer Harbor, base of the fourth light pole N of the bell slip, river side. |
| OH 4 | OH 4 2026 | Disk in concrete abutment | Outer Harbor, S abutment of the path footbridge, top of wingwall, 1 ft from the end. |
| OH 5 | OH 5 2026 | Disk in concrete outfall | Outer Harbor, top of outfall headwall, 2.0 ft from the N end. |

**Sheet: Notes**

- All five are 3.25 in aluminum disks epoxied in drilled holes, set by Lakeshore 19-20 May 2026.
- Two 60 min static sessions each, tied to CORS NYBU and NYLV. 95% horizontal 0.04 ft, vertical 0.10 ft.
- Same coordinate template as our 2019 job for you (LG19-044), so it should drop in the same way.
- Elevations are for information. Floyd said he would level to the ones he can reach.
- C. Spencer, PLS   2026-06-01

## ngs\_datasheets\_2026-11-20.txt

[Open the file](inputs/ngs_datasheets_2026-11-20.txt) · text, 40 KB

```
1        National Geodetic Survey,   Retrieval Date = NOVEMBER 20, 2026
 NC0388  ***********************************************************************
 NC0388  DESIGNATION -  ATHOL 2
 NC0388  PID         -  NC0388
 NC0388  STATE/COUNTY-  NY/ERIE
 NC0388  COUNTRY     -  US
 NC0388  USGS QUAD   -  BUFFALO SE (2023)
 NC0388
 NC0388                          *CURRENT SURVEY CONTROL
 NC0388  ______________________________________________________________________
 NC0388* NAD 83(2011) POSITION- 42 46 01.87742(N) 078 52 00.61346(W)   ADJUSTED
 NC0388* NAD 83(2011) ELLIP HT-   147.523 (meters)        (06/27/12)   ADJUSTED
 NC0388* NAD 83(2011) EPOCH   -  2010.00
 NC0388* NAVD 88 ORTHO HEIGHT -   182.336 (meters)      598.21  (feet) ADJUSTED
 NC0388  ______________________________________________________________________
 NC0388  GEOID HEIGHT    -         -34.819 (meters)                     GEOID18
 NC0388  DYNAMIC HEIGHT  -         182.287 (meters)      598.05  (feet) COMP
 NC0388  MODELED GRAVITY -    980,351.1   (mgal)                     NAVD 88
 NC0388
 NC0388  VERT ORDER      -  SECOND    CLASS I
 NC0388
 NC0388  .The horizontal coordinates were established by GPS observations
 NC0388  .and adjusted by the National Geodetic Survey.
 NC0388
 NC0388  .The orthometric height was determined by differential leveling and
 NC0388  .adjusted by the National Geodetic Survey in June 1991.
 NC0388
 NC0388  .The dynamic height is computed by dividing the NAVD 88
 NC0388  .geopotential number by the normal gravity value computed on the
 NC0388  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0388  .degrees latitude (g = 980.6199 gals.).
 NC0388
 NC0388  .The modeled gravity was interpolated from observed gravity values.
 NC0388
 NC0388  ;                    North         East     Units Scale Factor Converg.
 NC0388  ;SPC NY W     -  307,347.450  326,797.187   MT  0.99994413   -0 11 33.0
 NC0388  ;SPC NY W     - 1,008,355.76 1,072,167.10  sFT  0.99994413   -0 11 33.0
 NC0388
 NC0388                           SUPERSEDED SURVEY CONTROL
 NC0388
 NC0388  NAD 83(1996)- 42 46 01.87633(N)    078 52 00.61131(W) AD(       ) 1
 NC0388  ELLIP H (06/17/97)  147.547  (m)                        GP(       ) 4 1
 NC0388  NGVD 29 (09/01/92)  182.515  (m)          598.80   (f) ADJ UNCH    1 2
 NC0388
 NC0388  _MARKER: DD = SURVEY DISK
 NC0388  _STAMPING: ATHOL 2 1934
 NC0388  _MARK LOGO: CGS
 NC0388  _STABILITY: C
 NC0388
 NC0388  HISTORY     - Date     Condition        Report By
 NC0388  HISTORY     - 1934     MONUMENTED       CGS
 NC0388  HISTORY     - 1982     GOOD             NGS
 NC0388
 NC0388                            STATION DESCRIPTION
 NC0388
 NC0388  'DESCRIBED BY COAST AND GEODETIC SURVEY 1934
 NC0388  'AT ATHOL SPRINGS, 46 FT NW OF THE CENTERLINE OF LAKE SHORE ROAD,
 NC0388  '21 FT SW OF THE SW CORNER OF THE OLD PUMP STATION, 1.5 FT SE OF A
 NC0388  'WITNESS POST. POST PROJECTS 4 IN.
 NC0388
 NC0391  ***********************************************************************
 NC0391  DESIGNATION -  WOODLAWN
 NC0391  PID         -  NC0391
 NC0391  STATE/COUNTY-  NY/ERIE
 NC0391  COUNTRY     -  US
 NC0391  USGS QUAD   -  BUFFALO SE (2023)
 NC0391
 NC0391                          *CURRENT SURVEY CONTROL
 NC0391  ______________________________________________________________________
 NC0391* NAD 83(2011) POSITION- 42 47 22.51788(N) 078 51 05.90237(W)   ADJUSTED
 NC0391* NAD 83(2011) ELLIP HT-   144.069 (meters)        (06/27/12)   ADJUSTED
 NC0391* NAD 83(2011) EPOCH   -  2010.00
 NC0391* NAVD 88 ORTHO HEIGHT -   178.888 (meters)      586.90  (feet) ADJUSTED
 NC0391  ______________________________________________________________________
 NC0391  GEOID HEIGHT    -         -34.825 (meters)                     GEOID18
 NC0391  DYNAMIC HEIGHT  -         178.841 (meters)      586.75  (feet) COMP
 NC0391  MODELED GRAVITY -    980,355.7   (mgal)                     NAVD 88
 NC0391
 NC0391  VERT ORDER      -  SECOND    CLASS I
 NC0391
 NC0391  .The horizontal coordinates were established by GPS observations
 NC0391  .and adjusted by the National Geodetic Survey.
 NC0391
 NC0391  .The orthometric height was determined by differential leveling and
 NC0391  .adjusted by the National Geodetic Survey in June 1991.
 NC0391
 NC0391  .The dynamic height is computed by dividing the NAVD 88
 NC0391  .geopotential number by the normal gravity value computed on the
 NC0391  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0391  .degrees latitude (g = 980.6199 gals.).
 NC0391
 NC0391  .The modeled gravity was interpolated from observed gravity values.
 NC0391
 NC0391  ;                    North         East     Units Scale Factor Converg.
 NC0391  ;SPC NY W     -  309,831.624  328,048.913   MT  0.99994344   -0 10 56.1
 NC0391  ;SPC NY W     - 1,016,505.92 1,076,273.81  sFT  0.99994344   -0 10 56.1
 NC0391
 NC0391                           SUPERSEDED SURVEY CONTROL
 NC0391
 NC0391  NAD 83(1996)- 42 47 22.51680(N)    078 51 05.90022(W) AD(       ) 1
 NC0391  ELLIP H (06/17/97)  144.093  (m)                        GP(       ) 4 1
 NC0391  NGVD 29 (09/01/92)  179.071  (m)          587.50   (f) ADJ UNCH    1 2
 NC0391
 NC0391  _MARKER: DD = SURVEY DISK
 NC0391  _STAMPING: WOODLAWN 1942
 NC0391  _MARK LOGO: CGS
 NC0391  _STABILITY: B
 NC0391
 NC0391  HISTORY     - Date     Condition        Report By
 NC0391  HISTORY     - 1942     MONUMENTED       CGS
 NC0391  HISTORY     - 1982     GOOD             NGS
 NC0391
 NC0391                            STATION DESCRIPTION
 NC0391
 NC0391  'DESCRIBED BY COAST AND GEODETIC SURVEY 1942
 NC0391  'SET IN THE NW FOOTING OF THE BEACH BATHHOUSE AT WOODLAWN, 38 FT E
 NC0391  'OF THE TOE OF THE DUNE FENCE, 2.0 FT ABOVE GRADE.
 NC0391
 NC0394  ***********************************************************************
 NC0394  DESIGNATION -  SHIP CANAL E
 NC0394  PID         -  NC0394
 NC0394  STATE/COUNTY-  NY/ERIE
 NC0394  COUNTRY     -  US
 NC0394  USGS QUAD   -  BUFFALO SE (2023)
 NC0394
 NC0394                          *CURRENT SURVEY CONTROL
 NC0394  ______________________________________________________________________
 NC0394* NAD 83(2011) POSITION- 42 49 25.05161(N) 078 51 11.27345(W)   ADJUSTED
 NC0394* NAD 83(2011) ELLIP HT-   143.364 (meters)        (03/14/23)   ADJUSTED
 NC0394* NAD 83(2011) EPOCH   -  2010.00
 NC0394* NAVD 88 ORTHO HEIGHT -   178.205 (meters)      584.66  (feet) ADJUSTED
 NC0394  ______________________________________________________________________
 NC0394  GEOID HEIGHT    -         -34.847 (meters)                     GEOID18
 NC0394  DYNAMIC HEIGHT  -         178.159 (meters)      584.51  (feet) COMP
 NC0394  MODELED GRAVITY -    980,360.9   (mgal)                     NAVD 88
 NC0394
 NC0394  VERT ORDER      -  SECOND    CLASS I
 NC0394
 NC0394  .The horizontal coordinates were established by GPS observations
 NC0394  .and adjusted by the National Geodetic Survey.
 NC0394
 NC0394  .The orthometric height was determined by differential leveling and
 NC0394  .adjusted by the National Geodetic Survey in June 1991.
 NC0394
 NC0394  .The dynamic height is computed by dividing the NAVD 88
 NC0394  .geopotential number by the normal gravity value computed on the
 NC0394  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0394  .degrees latitude (g = 980.6199 gals.).
 NC0394
 NC0394  .The modeled gravity was interpolated from observed gravity values.
 NC0394
 NC0394  ;                    North         East     Units Scale Factor Converg.
 NC0394  ;SPC NY W     -  313,612.932  327,938.948   MT  0.99994349   -0 11 00.2
 NC0394  ;SPC NY W     - 1,028,911.76 1,075,913.03  sFT  0.99994349   -0 11 00.2
 NC0394
 NC0394                           SUPERSEDED SURVEY CONTROL
 NC0394
 NC0394  NAD 83(1996)- 42 49 25.05053(N)    078 51 11.27130(W) AD(       ) 1
 NC0394  ELLIP H (06/17/97)  143.388  (m)                        GP(       ) 4 1
 NC0394  NGVD 29 (09/01/92)  178.387  (m)          585.26   (f) ADJ UNCH    1 2
 NC0394
 NC0394  _MARKER: DD = SURVEY DISK
 NC0394  _STAMPING: SHIP CANAL E 1951
 NC0394  _MARK LOGO: USE
 NC0394  _STABILITY: B
 NC0394
 NC0394  HISTORY     - Date     Condition        Report By
 NC0394  HISTORY     - 1951     MONUMENTED       USE
 NC0394  HISTORY     - 1982     GOOD             NGS
 NC0394
 NC0394                            STATION DESCRIPTION
 NC0394
 NC0394  'DESCRIBED BY COAST AND GEODETIC SURVEY 1951
 NC0394  'E SIDE OF THE LACKAWANNA SHIP CANAL, IN THE DOCK CAP 9.2 FT FROM
 NC0394  'THE DOCK FACE, OPPOSITE BOLLARD 14.
 NC0394
 NC0395  ***********************************************************************
 NC0395  DESIGNATION -  SHIP CANAL W
 NC0395  PID         -  NC0395
 NC0395  STATE/COUNTY-  NY/ERIE
 NC0395  COUNTRY     -  US
 NC0395  USGS QUAD   -  BUFFALO SE (2023)
 NC0395
 NC0395                          *CURRENT SURVEY CONTROL
 NC0395  ______________________________________________________________________
 NC0395* NAD 83(2011) POSITION- 42 49 26.01002(N) 078 51 20.86228(W)   ADJUSTED
 NC0395* NAD 83(2011) ELLIP HT-   143.279 (meters)        (06/27/12)   ADJUSTED
 NC0395* NAD 83(2011) EPOCH   -  2010.00
 NC0395* NAVD 88 ORTHO HEIGHT -   178.121 (meters)      584.39  (feet) ADJUSTED
 NC0395  ______________________________________________________________________
 NC0395  GEOID HEIGHT    -         -34.848 (meters)                     GEOID18
 NC0395  DYNAMIC HEIGHT  -         178.075 (meters)      584.23  (feet) COMP
 NC0395  MODELED GRAVITY -    980,360.8   (mgal)                     NAVD 88
 NC0395
 NC0395  VERT ORDER      -  SECOND    CLASS I
 NC0395
 NC0395  .The horizontal coordinates were established by GPS observations
 NC0395  .and adjusted by the National Geodetic Survey.
 NC0395
 NC0395  .The orthometric height was determined by differential leveling and
 NC0395  .adjusted by the National Geodetic Survey in June 1991.
 NC0395
 NC0395  .The dynamic height is computed by dividing the NAVD 88
 NC0395  .geopotential number by the normal gravity value computed on the
 NC0395  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0395  .degrees latitude (g = 980.6199 gals.).
 NC0395
 NC0395  .The modeled gravity was interpolated from observed gravity values.
 NC0395
 NC0395  ;                    North         East     Units Scale Factor Converg.
 NC0395  ;SPC NY W     -  313,643.206  327,721.247   MT  0.99994361   -0 11 06.7
 NC0395  ;SPC NY W     - 1,029,011.08 1,075,198.79  sFT  0.99994361   -0 11 06.7
 NC0395
 NC0395                           SUPERSEDED SURVEY CONTROL
 NC0395
 NC0395  NAD 83(1996)- 42 49 26.00894(N)    078 51 20.86013(W) AD(       ) 1
 NC0395  ELLIP H (06/17/97)  143.303  (m)                        GP(       ) 4 1
 NC0395  NGVD 29 (09/01/92)  178.300  (m)          584.97   (f) ADJ UNCH    1 2
 NC0395
 NC0395  _MARKER: DD = SURVEY DISK
 NC0395  _STAMPING: SHIP CANAL W 1951
 NC0395  _MARK LOGO: USE
 NC0395  _STABILITY: B
 NC0395
 NC0395  HISTORY     - Date     Condition        Report By
 NC0395  HISTORY     - 1951     MONUMENTED       USE
 NC0395  HISTORY     - 1982     GOOD             NGS
 NC0395
 NC0395                            STATION DESCRIPTION
 NC0395
 NC0395  'DESCRIBED BY COAST AND GEODETIC SURVEY 1951
 NC0395  'W SIDE OF THE LACKAWANNA SHIP CANAL, 11.0 FT FROM THE DOCK FACE,
 NC0395  '27.5 FT N OF A UTILITY POLE NUMBERED 1147, 4 FT E OF THE RAIL.
 NC0395
 NC0402  ***********************************************************************
 NC0402  DESIGNATION -  L 408
 NC0402  PID         -  NC0402
 NC0402  STATE/COUNTY-  NY/ERIE
 NC0402  COUNTRY     -  US
 NC0402  USGS QUAD   -  BUFFALO SE (2023)
 NC0402
 NC0402                          *CURRENT SURVEY CONTROL
 NC0402  ______________________________________________________________________
 NC0402* NAD 83(1986) POSITION- 42 50 31.    (N) 078 51 14.    (W)   SCALED
 NC0402* NAVD 88 ORTHO HEIGHT -   181.986 (meters)      597.07  (feet) ADJUSTED
 NC0402  ______________________________________________________________________
 NC0402  GEOID HEIGHT    -         -34.859 (meters)                     GEOID18
 NC0402  DYNAMIC HEIGHT  -         181.940 (meters)      596.91  (feet) COMP
 NC0402  MODELED GRAVITY -    980,363.0   (mgal)                     NAVD 88
 NC0402
 NC0402  VERT ORDER      -  FIRST     CLASS II
 NC0402
 NC0402  .The horizontal coordinates were scaled from a map and have
 NC0402  .an estimated accuracy of +/- 6 seconds.
 NC0402
 NC0402  .The orthometric height was determined by differential leveling and
 NC0402  .adjusted by the National Geodetic Survey in June 1991.
 NC0402
 NC0402  .The dynamic height is computed by dividing the NAVD 88
 NC0402  .geopotential number by the normal gravity value computed on the
 NC0402  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0402  .degrees latitude (g = 980.6199 gals.).
 NC0402
 NC0402  .The modeled gravity was interpolated from observed gravity values.
 NC0402
 NC0402                           SUPERSEDED SURVEY CONTROL
 NC0402
 NC0402  NGVD 29 (09/01/92)  182.167  (m)          597.66   (f) ADJ UNCH    1 2
 NC0402
 NC0402  _MARKER: DB = BENCH MARK DISK
 NC0402  _STAMPING: L 408 1968
 NC0402  _MARK LOGO: CGS
 NC0402  _STABILITY: B
 NC0402
 NC0402  HISTORY     - Date     Condition        Report By
 NC0402  HISTORY     - 1968     MONUMENTED       CGS
 NC0402  HISTORY     - 1982     GOOD             NGS
 NC0402
 NC0402                            STATION DESCRIPTION
 NC0402
 NC0402  'DESCRIBED BY COAST AND GEODETIC SURVEY 1968
 NC0402  'IN THE N ABUTMENT OF THE RAILROAD BRIDGE OVER SMOKES CREEK, E
 NC0402  'FACE, 3.5 FT BELOW THE RAIL. POSITION SCALED FROM THE QUAD.
 NC0402
 NC0417  ***********************************************************************
 NC0417  DESIGNATION -  K 411
 NC0417  PID         -  NC0417
 NC0417  STATE/COUNTY-  NY/ERIE
 NC0417  COUNTRY     -  US
 NC0417  USGS QUAD   -  BUFFALO NW (2023)
 NC0417
 NC0417                          *CURRENT SURVEY CONTROL
 NC0417  ______________________________________________________________________
 NC0417* NAD 83(1986) POSITION- 42 54 03.0   (N) 078 54 04.9   (W)   HD_HELD2
 NC0417* NAVD 88 ORTHO HEIGHT -   178.440 (meters)      585.43  (feet) ADJUSTED
 NC0417  ______________________________________________________________________
 NC0417  GEOID HEIGHT    -         -34.918 (meters)                     GEOID18
 NC0417  DYNAMIC HEIGHT  -         178.396 (meters)      585.29  (feet) COMP
 NC0417  MODELED GRAVITY -    980,370.7   (mgal)                     NAVD 88
 NC0417
 NC0417  VERT ORDER      -  FIRST     CLASS II
 NC0417
 NC0417  .The horizontal coordinates were determined by differentially corrected
 NC0417  .hand held GPS observations or other comparable positioning techniques
 NC0417  .and have an estimated accuracy of +/- 3 meters.
 NC0417
 NC0417  .The orthometric height was determined by differential leveling and
 NC0417  .adjusted by the National Geodetic Survey in June 1991.
 NC0417
 NC0417  .The dynamic height is computed by dividing the NAVD 88
 NC0417  .geopotential number by the normal gravity value computed on the
 NC0417  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0417  .degrees latitude (g = 980.6199 gals.).
 NC0417
 NC0417  .The modeled gravity was interpolated from observed gravity values.
 NC0417
 NC0417                           SUPERSEDED SURVEY CONTROL
 NC0417
 NC0417  NGVD 29 (09/01/92)  178.620  (m)          586.02   (f) ADJ UNCH    1 2
 NC0417
 NC0417  _MARKER: DB = BENCH MARK DISK
 NC0417  _STAMPING: K 411 1968
 NC0417  _MARK LOGO: CGS
 NC0417  _STABILITY: C
 NC0417
 NC0417  HISTORY     - Date     Condition        Report By
 NC0417  HISTORY     - 1968     MONUMENTED       CGS
 NC0417  HISTORY     - 1982     GOOD             NGS
 NC0417  HISTORY     - 20080621 GOOD             GEOCAC
 NC0417  HISTORY     - 20250614 GOOD             GEOCAC
 NC0417
 NC0417                            STATION DESCRIPTION
 NC0417
 NC0417  'DESCRIBED BY COAST AND GEODETIC SURVEY 1968
 NC0417  'AT THE FOOT OF PORTER AVENUE, IN THE CONCRETE APRON BEHIND THE
 NC0417  'SEAWALL, 12.4 FT E OF THE WALL FACE, 33 FT S OF A LIGHT STANDARD,
 NC0417  'FLUSH.
 NC0417
 NC0417                            STATION RECOVERY (2025)
 NC0417
 NC0417  'RECOVERY NOTE BY GEOCACHING 2025
 NC0417  'RECOVERED IN GOOD CONDITION.
 NC0417
 NC0409  ***********************************************************************
 NC0409  DESIGNATION -  P 411
 NC0409  PID         -  NC0409
 NC0409  STATE/COUNTY-  NY/ERIE
 NC0409  COUNTRY     -  US
 NC0409  USGS QUAD   -  BUFFALO NW (2023)
 NC0409
 NC0409                          *CURRENT SURVEY CONTROL
 NC0409  ______________________________________________________________________
 NC0409* NAD 83(1986) POSITION- 42 52 40.6   (N) 078 52 50.1   (W)   HD_HELD2
 NC0409* NAVD 88 ORTHO HEIGHT -   178.042 (meters)      584.13  (feet) ADJUSTED
 NC0409  ______________________________________________________________________
 NC0409  GEOID HEIGHT    -         -34.894 (meters)                     GEOID18
 NC0409  DYNAMIC HEIGHT  -         177.998 (meters)      583.98  (feet) COMP
 NC0409  MODELED GRAVITY -    980,368.1   (mgal)                     NAVD 88
 NC0409
 NC0409  VERT ORDER      -  FIRST     CLASS II
 NC0409
 NC0409  .The horizontal coordinates were determined by differentially corrected
 NC0409  .hand held GPS observations or other comparable positioning techniques
 NC0409  .and have an estimated accuracy of +/- 3 meters.
 NC0409
 NC0409  .The orthometric height was determined by differential leveling and
 NC0409  .adjusted by the National Geodetic Survey in June 1991.
 NC0409
 NC0409  .The dynamic height is computed by dividing the NAVD 88
 NC0409  .geopotential number by the normal gravity value computed on the
 NC0409  .Geodetic Reference System of 1980 (GRS 80) ellipsoid at 45
 NC0409  .degrees latitude (g = 980.6199 gals.).
 NC0409
 NC0409  .The modeled gravity was interpolated from observed gravity values.
 NC0409
 NC0409                           SUPERSEDED SURVEY CONTROL
 NC0409
 NC0409  NGVD 29 (09/01/92)  178.221  (m)          584.71   (f) ADJ UNCH    1 2
 NC0409
 NC0409  _MARKER: DB = BENCH MARK DISK
 NC0409  _STAMPING: P 411 1968
 NC0409  _MARK LOGO: CGS
 NC0409  _STABILITY: B
 NC0409
 NC0409  HISTORY     - Date     Condition        Report By
 NC0409  HISTORY     - 1968     MONUMENTED       CGS
 NC0409  HISTORY     - 1982     GOOD             NGS
 NC0409
 NC0409                            STATION DESCRIPTION
 NC0409
 NC0409  'DESCRIBED BY COAST AND GEODETIC SURVEY 1968
 NC0409  'FOOT OF MAIN STREET, N END OF THE BOTTOM GRANITE STEP OF THE OLD
 NC0409  'RAILROAD TERMINAL, 1.0 FT FROM THE WALL.
 NC0409
 NC0426  ***********************************************************************
 NC0426  DESIGNATION -  S 411
 NC0426  PID         -  NC0426
 NC0426  STATE/COUNTY-  NY/ERIE
 NC0426  COUNTRY     -  US
 NC0426  USGS QUAD   -  BUFFALO NW (2023)
 NC0426
 NC0426                          *CURRENT SURVEY CONTROL
 NC0426  ______________________________________________________________________
 NC0426* NAD 83(2011) POSITION- 42 55 44.35324(N) 078 53 57.51177(W)   ADJUSTED
 NC0426* NAD 83(2011) ELLIP HT-   145.355 (meters)        (06/27/12)   ADJUSTED
 NC0426* NAD 83(2011) EPOCH   -  2010.00
 NC0426* NAVD 88 ORTHO HEIGHT -   180.283 (meters)      591.48  (feet) ADJUSTED
 NC0426  ______________________________________________________________________
 NC0426  GEOID HEIGHT    -         -34.934 (meters)                     GEOID18
 NC0426  DYNAMIC HEIGHT  -         180.239 (meters)      591.33  (feet) COMP
 NC0426  MODELED GRAVITY -    980,374.7   (mgal)                     NAVD 88
 NC0426
 NC0426  VERT ORDER      -  FIRST     CLASS II
 NC0426
 NC0426  .The horizontal coordinates were established by GPS observations
 NC0426  .and adjusted by the National Geodetic Survey.
 NC0426
 NC0426  .The orthometric height was determined by differential leveling and
 NC0426  .adjusted by the National Geodetic Survey in June 1991.

… (the rest is in the original file)
```

## recoveries\_2026\_export.csv

[Open the file](inputs/recoveries_2026_export.csv) · CSV table, 11 KB

| row | visit\_date | crew | station\_id | stamping\_seen | condition | hh\_lat | hh\_lon | photo | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-05-12 | BP/CW | HR-001 | ATHOL 2 1934 | GOOD | 42.76718 | -78.86682 | IMG\_0412 | Post solid, witness post replaced in the same hole. |
| 2 | 2026-05-12 | BP/CW | HR-003 | WOODLAWN 1942 | GOOD | 42.78960 | -78.85164 | IMG\_0415 | As described. |
| 3 | 2026-05-12 | BP/CW | HR-004 | HRH 1 1998 | GOOD | 42.79208 | -78.85241 | IMG\_0417 | As described. |
| 4 | 2026-05-13 | BP/CW | HR-005 | SHIP CANAL E 1951 | GOOD | 42.82362 | -78.85311 | IMG\_0421 | Found under an inch of dirt, cleaned off. |
| 5 | 2026-05-13 | BP/CW | HR-006 | SHIP CANAL W 1951 | GOOD | 42.82392 | -78.85582 | IMG\_0423 | Disk good. Pole 1147 is gone so the write-up needs changing. Now 11.0 ft from the dock face, 19.3 ft S of the S leg of the new conveyor frame, 4 ft E of the rail. |
| 6 | 2026-05-13 | BP/CW | HR-007 | HRH 2 1998 | GOOD | 42.83011 | -78.85402 | IMG\_0426 | As described. |
| 7 | 2026-05-13 | BP/CW | HR-008 | HRH 3 1998 | DESTROYED | 42.83780 | -78.85597 | IMG\_0429 | Gatehouse slab is broken up and stacked by the road. Found the piece with our disk still in it and pried the disk off. It is in the tray on Floyd's desk. |
| 8 | 2026-05-13 | BP/CW | HR-009 | GATE 4 1976 | GOOD | 42.84016 | -78.85517 | IMG\_0431 | Square still crisp. Tower is gone but the base is there. |
| 9 | 2026-05-13 | BP/CW | HR-010 | L 408 1968 | GOOD | 42.84309 | -78.85413 | IMG\_0433 | Took a while. Good disk, right where the description says, but a long way from the database position. |
| 10 | 2026-05-13 | BP/CW | HR-056 | HRH 23 2013 | GOOD | 42.84338 | -78.85840 | IMG\_0436 | Good disk. Mooring post has been pulled. Still 64 ft W of the head of the canal and 3.5 ft from the face, now 11.8 ft E of a yellow gate post. |
| 11 | 2026-05-13 | BP/CW | HR-057 | C OF BUF 120 1977 | GOOD | 42.84623 | -78.85707 | IMG\_0437 | As described. |
| 12 | 2026-05-14 | BP/CW | HR-011 | SMALL BOAT 1986 | GOOD | 42.84736 | -78.86261 | IMG\_0440 | As described. |
| 13 | 2026-05-14 | BP/CW | HR-054 | HRH 20 2012 | GOOD | 42.85829 | -78.86920 | IMG\_0442 | As described. |
| 14 | 2026-05-14 | BP/CW | HR-055 |   | NOT FOUND | 42.86139 | -78.86444 |   | 35 min with probe and shovel. Crossing has been rebuilt, lot of new stone. |
| 15 | 2026-05-14 | BP/CW | HR-075 | LG 19-2 | GOOD | 42.85707 | -78.87249 | IMG\_0446 | As described. |
| 16 | 2026-05-14 | BP/CW | HR-079 | LG 19-6 | GOOD | 42.86818 | -78.87407 | IMG\_0447 | Truck scale is out of service, disk is fine. |
| 17 | 2026-05-14 | BP/CW | HR-027 | HRH 13 2009 | POOR | 42.87429 | -78.87795 | IMG\_0449 | Cap is spalled around the disk and the disk rocks under a finger. |
| 18 | 2026-05-14 | BP/CW | HR-028 | HRH 14 2009 | GOOD | 42.86981 | -78.87518 | IMG\_0451 | As described. |
| 19 | 2026-06-08 | FC/BP | HR-071 | HRH 36 2022 | GOOD | 42.85968 | -78.87190 | IMG\_0502 | Leveled. As described. |
| 20 | 2026-06-09 | FC/BP | HR-023 | HRH 12 2009 | GOOD | 42.85324 | -78.86870 | IMG\_0504 | Leveled. As described. |
| 21 | 2026-06-09 | FC/BP | HR-045 | C OF BUF 114 1974 | GOOD | 42.86475 | -78.87135 | IMG\_0506 | Leveled. As described. |
| 22 | 2026-06-09 | FC/BP | HR-021 | C OF BUF 101 1962 | GOOD | 42.86704 | -78.87020 | IMG\_0507 | Leveled. The timber pole was swapped for a steel one. 21.6 ft N of the tender's stair, 8.3 ft W of a steel utility pole. |
| 23 | 2026-06-09 | FC/BP | HR-022 | HRH 11 2009 | GOOD | 42.87182 | -78.87305 | IMG\_0509 | Leveled. Post stands about a half inch proud of the sod, mower scars on the edge. |
| 24 | 2026-06-10 | FC/BP | HR-026 | P 411 1968 | GOOD | 42.87791 | -78.88056 | IMG\_0511 | Leveled. As described. |
| 25 | 2026-06-10 | FC/BP | HR-085 | HRH 44 2024 | GOOD | 42.88240 | -78.88937 | IMG\_0513 | Leveled. As described. |
| 26 | 2026-06-10 | FC/BP | HR-088 | HRH 47 2025 | GOOD | 42.88711 | -78.89308 | IMG\_0514 | Leveled. As described. |
| 27 | 2026-06-10 | FC/BP | HR-089 | HRH 48 2025 | GOOD | 42.89330 | -78.89654 | IMG\_0516 | Leveled. As described. |
| 28 | 2026-06-10 | FC/BP | HR-017 | K 411 1968 | GOOD | 42.90080 | -78.90132 | IMG\_0518 | Leveled. Disk is good and the stamping is clear. Steel sheeting for the wall job is all in and capped, about 10 ft off the mark. Apron slab has a crack across it now and water stands on the wall side. |
| 29 | 2026-06-11 | FC/BP | HR-019 | C OF BUF 88 1958 | GOOD | 42.90338 | -78.89962 | IMG\_0520 | Leveled. Post solid, flush, no sign of movement. |
| 30 | 2026-06-11 | FC/BP | HR-012 | BIRD IS PIER USE 1907 | GOOD | 42.90780 | -78.90471 | IMG\_0522 | Leveled. As described. |
| 31 | 2026-06-11 | FC/BP | HR-024 | USE BM 9 1911 | GOOD | 42.91651 | -78.90313 | IMG\_0524 | Leveled. As described. |
| 32 | 2026-06-11 | FC/BP | HR-090 | HRH 49 2025 | GOOD | 42.91743 | -78.90357 | IMG\_0525 | Leveled. As described. |
| 33 | 2026-06-12 | FC/BP | HR-029 | S 411 1968 | GOOD | 42.92896 | -78.89932 | IMG\_0528 | Leveled. As described. |
| 34 | 2026-06-12 | FC/BP | HR-091 | HRH 50 2025 | GOOD | 42.93150 | -78.90708 | IMG\_0530 | Leveled. As described. |
| 35 | 2026-06-12 | FC/BP | HR-014 | USE BM 12 1913 | GOOD | 42.93361 | -78.90862 | IMG\_0531 | Leveled. As described. |
| 36 | 2026-06-12 | FC/BP | HR-015 | USE BM 13 1913 | GOOD | 42.93512 | -78.90899 | IMG\_0533 | As described. Did not level, boat on the wall. |
| 37 | 2026-07-21 | BP/CW | HR-013 | none | GOOD | 42.87759 | -78.88923 | IMG\_0602 | As described. |
| 38 | 2026-07-21 | BP/CW | HR-036 |   | DESTROYED | 42.88122 | -78.88357 | IMG\_0604 | Lot entrance rebuilt with new curb all the way round. Looked 20 min, nothing. Has to be gone. Photo is of the new curb. |
| 39 | 2026-07-21 | BP/CW | HR-037 | USE EB 2 1964 | GOOD | 42.88063 | -78.89126 | IMG\_0606 | As described. |
| 40 | 2026-07-21 | BP/CW | HR-052 | N 88 1935 | GOOD | 42.88403 | -78.88317 | IMG\_0608 | As described. |
| 41 | 2026-07-21 | BP/CW | HR-053 | N 88 RESET 1974 | GOOD | 42.88403 | -78.88318 | IMG\_0609 | As described, 2.9 ft from N 88. |
| 42 | 2026-07-21 | BP/CW | HR-077 | LG 19-4 | POOR | 42.87971 | -78.88674 | IMG\_0611 | Cap gone and the rebar is bent over, mower. |
| 43 | 2026-07-22 | BP/CW | HR-060 |   | DESTROYED | 42.88947 | -78.89241 | IMG\_0614 | Park construction. Old sidewalk is out, area graded and seeded. Swept it with the locator, no signal. Photo looking N. |
| 44 | 2026-07-22 | BP/CW | HR-061 | C OF BUF 131 1981 | GOOD | 42.89226 | -78.89427 | IMG\_0616 | As described. |
| 45 | 2026-07-22 | BP/CW | HR-072 | HRH 37 2022 | GOOD | 42.89476 | -78.89794 | IMG\_0617 | As described. |
| 46 | 2026-07-22 | BP/CW | HR-073 | HRH 38 2022 | GOOD | 42.88651 | -78.89122 | IMG\_0619 | As described. |
| 47 | 2026-07-22 | BP/CW | HR-086 | HRH 45 2024 | GOOD | 42.88573 | -78.89190 | IMG\_0620 | As described. |
| 48 | 2026-07-22 | BP/CW | HR-095 | HRH 54 2025 | GOOD | 42.89417 | -78.89948 | IMG\_0622 | As described. |
| 49 | 2026-07-23 | BP/CW | HR-096 | HRH 55 2025 | GOOD | 42.89884 | -78.90121 | IMG\_0625 | As described. |
| 50 | 2026-07-23 | BP/CW | HR-063 | BWW 1 1915 | GOOD | 42.89910 | -78.90094 | IMG\_0626 | As described. |
| 51 | 2026-07-23 | BP/CW | HR-087 | HRH 46 2025 | GOOD | 42.91205 | -78.90222 | IMG\_0628 | Got the gate key from the sewer authority. As described. |
| 52 | 2026-07-23 | BP/CW | HR-020 | PBA 4 1990 | GOOD | 42.90666 | -78.90078 | IMG\_0629 | As described. |
| 53 | 2026-07-28 | BP/CW | HR-031 | T 52 1935 | GOOD | 42.94617 | -78.91078 | IMG\_0633 | City has the old culvert dug out for replacement. Disk is in the stone headwall, W side, clean and solid, stamping easy to read. Foreman says the headwall stays. |
| 54 | 2026-07-28 | BP/CW | HR-032 | W 52 1935 | GOOD | 42.94882 | -78.90889 | IMG\_0635 | As described. |
| 55 | 2026-07-28 | BP/CW | HR-033 | RIVERSIDE 1942 | GOOD | 42.95441 | -78.90852 | IMG\_0637 | As described. |
| 56 | 2026-07-28 | BP/CW | HR-034 | RIVERSIDE NO 2 1942 | GOOD | 42.95461 | -78.90876 | IMG\_0638 | As described. |
| 57 | 2026-07-29 | BP/CW | HR-035 | BSA 7 1971 | GOOD | 42.92316 | -78.90615 | IMG\_0641 | As described. |
| 58 | 2026-07-29 | BP/CW | HR-092 | HRH 51 2025 | GOOD | 42.91958 | -78.90585 | IMG\_0643 | As described. |
| 59 | 2026-07-29 | BP/CW | HR-093 | HRH 52 2025 | GOOD | 42.92547 | -78.90890 | IMG\_0644 | As described. |

… (35 more rows in the original file)
