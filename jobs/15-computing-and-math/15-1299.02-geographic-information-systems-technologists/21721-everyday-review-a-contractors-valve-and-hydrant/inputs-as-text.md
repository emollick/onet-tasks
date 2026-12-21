# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lost\_Horse\_Delivery\_1\_notes.docx

[Open the file](inputs/Lost_Horse_Delivery_1_notes.docx) · Word document, 37 KB

**Lost Horse Survey & Locating, LLC**

PO Box 418, Hamilton, MT 59840

**Delivery 1 notes: valves and hydrants, Zones 1 and 2**

Client: Sapphire Bench Water & Sewer District  
Our job: LH-26-031  
Delivered: April 10, 2026  
Prepared by: Christopher Ellis

##### Files

| File                           | Contents                        | Records |
|--------------------------------|---------------------------------|---------|
| SBW_VALVE_D1_20260410.csv      | Valves                          | 121     |
| SBW_HYDRANT_D1_20260410.csv    | Hydrants                        | 48      |
| SBW_CHECKSHOTS_D1_20260410.csv | Check shots on District control | 13      |
| Photos (thumb drive)           | One per asset                   | 167     |

##### Coordinates

State Plane Montana, NAD83, feet. Elevations NAVD88, feet.

##### Equipment and crew

Trimble R12i rover on a 2 m fixed-height pole (6.562 ft), TSC7 controller running Trimble Access. One-person crew: Brittany Okafor. Field dates March 16 to 19 and March 23 to 25, 2026.

##### Corrections

| Date           | Correction source                                                                                     |
|----------------|-------------------------------------------------------------------------------------------------------|
| March 16 to 19 | Montana State Reference Network, VRS                                                                  |
| March 23       | Montana State Reference Network, VRS                                                                  |
| March 24       | State network was down all day. Used our commercial correction subscription, same settings otherwise. |
| March 25       | Montana State Reference Network, VRS                                                                  |

##### Check shots

Brittany checked into District control at the start and end of every day. All checks were within tolerance.

##### Could not locate

| Asset  | What we found                                                                     |
|--------|-----------------------------------------------------------------------------------|
| V-1012 | Paved over. Strong metal signal at map location but no box at the surface.        |
| V-2022 | Box found full of gravel and a broken lid. Could not confirm it is a water valve. |
| V-2036 | End of street buried under plowed snow and gravel berm on both visits.            |
| V-2053 | No box and no signal within 20 ft of map location.                                |

##### Field remarks

Three valves that are not on the District map were shot and numbered NEW-01 to NEW-03. Valves were operated and returned to the position they were found in. Tree cover along Chokecherry Ln made for slow fixes.

Valve and hydrant records were exported straight from the controller. Descriptions were typed in the field and checked for spelling in the office.

##### Contact

Christopher Ellis, chris.ellis@losthorsesurvey.com, 406-555-0148

## SBWSD\_GS-2\_GNSS\_asset\_survey\_standard.pdf

[Open the file](inputs/SBWSD_GS-2_GNSS_asset_survey_standard.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
SBWSD Standard GS-2, rev. 2
Page 1
GNSS Asset Survey Standard
Sapphire Bench Water & Sewer District, 1180 Lower Bench Rd, Missoula, MT 59803
Standard GS-2, revision 2. Adopted by the Board November 18, 2025. Raymond Taylor, Board President.
1. Scope
1.1 This standard applies to every GNSS survey of water system assets delivered to the District, by contractors
or by District staff. It sets what is collected, how accurate it must be, what comes with it, and how the District
decides whether to accept it.
1.2 The survey replaces asset positions on the District map that were digitized from as-built drawings. Those
positions are generally within 10 ft. Deliveries are split by pressure zone. Delivery 1 is Zones 1 and 2. Delivery 2
is Zone 3.
1.3 Each delivery covers every active valve and hydrant in its zones. Service curb stops and meters are not
included.
2. Coordinates
2.1 Horizontal: NAD83(2011) epoch 2010.00, Montana State Plane (single zone, FIPS 2500), international feet
(EPSG:6515).
2.2 Vertical: NAVD88 orthometric heights in feet, GEOID18. Hydrants are shot at the breakaway flange. Valves
are shot at the top of the box lid.
3. Field requirements for each point
Field
Requirement
SOLN
FIXED
H_PREC
0.10 ft or less, as reported by the receiver
V_PREC
0.15 ft or less, as reported by the receiver
PDOP
4.0 or less
SATS
8 or more
EPOCHS
30 or more, at one per second
ANT_HT_FT
Antenna height used in the solution, in feet. A 2 m pole is 6.562 ft.
METHOD
RTK where the asset itself is occupied. OFFSET where it cannot be. An OFFSET record must give the
distance and direction from the occupied point in COMMENTS. The limits above then apply to the occupied
point.
3.1 Check shots. The crew shoots a District control mark (Appendix A) at the start and at the end of every field
day. Each shot must agree with the published position within 0.10 ft horizontally and 0.15 ft vertically.
3.2 Day without a good check. If a check shot fails, none of that day's points can be used until the cause is
found and the day is corrected or shot again. If a day has only one check shot and it passes, the day's points are
held until the contractor supplies the second shot from the raw file or re-observes 10 percent of the day's points
(at least 3) within the limits in 3.1.
3.3 Agreement with the map. A point more than 15 ft from the District's mapped position for that asset needs a
comment saying what was found in the field.
4. Identity
4.1 ASSET_ID is the District's number, taken from the District map. Each asset has one record per delivery.
Where a number appears twice, the finding goes against the record that is wrong or extra, and the other one
stands.

--- page 2 of 3 ---
SBWSD Standard GS-2, rev. 2
Page 2
4.2 An asset found in the field that is not on the District map is delivered as NEW-01, NEW-02 and so on, with a
comment. This is not an error. The record is held until the District gives it a number.
4.3 An asset on the District map that cannot be found is listed in the delivery notes with the reason. An active
asset that is neither delivered nor listed is missing.
5. Attributes
5.1 Every field is filled in unless the table says otherwise. Codes are entered exactly as shown.
Valves
Field
Allowed values
VLV_TYPE
GATE, BFV (butterfly), BALL
VLV_USE
MAINLINE, HYD_AUX, BLOWOFF, AIR_REL
SIZE_IN
1, 2, 4, 6, 8, 10, 12. Mainline and hydrant auxiliary valves match the diameter of the pipe they sit on, or a
comment explains the difference.
OPEN_DIR
LEFT, RIGHT. Blank for BALL.
TURNS
Whole number of turns, full open to full closed. For a GATE valve the count should fall between 3 times the
size and 3 times the size plus 4. Blank for BALL. Blank for a valve that was not operated, with the reason in
COMMENTS.
NUT_DEPTH_FT
Lid to operating nut, feet and tenths. Expected range 2.0 to 9.0.
POS_FOUND
OPEN, CLOSED, PARTIAL: the position the valve was in when found. It is left in that position.
BOX_COND
GOOD, FAIR, POOR
Hydrants
Field
Allowed values
MAKE
MUELLER, WATEROUS, CLOW, AMERICAN-DARLING, KENNEDY, OTHER
MFR_YEAR
Year cast on the barrel, 1950 to 2026. Enter 0 where it cannot be read, with a comment.
NOZZLES
2S1P (two 2.5 in., one pumper), 2S, 1P
OPEN_DIR
LEFT, RIGHT
AUX_ID
ASSET_ID of the auxiliary valve on the hydrant lead
COND
GOOD, FAIR, POOR
Both: PT_NO (unique point number), OBS_DT (local time), EASTING, NORTHING, ELEV, CREW, PHOTO (file
name), and COMMENTS where this standard asks for one.
6. Delivery notes
Every delivery comes with notes that state:
(a) horizontal datum with realization and epoch, zone, and which foot is used
(b) vertical datum and geoid model
(c) receiver and antenna height
(d) correction source for each field day
(e) field dates and crew
(f) check-shot results against the published positions, by day
(g) assets that could not be found, with reasons
(h) file names and record counts
(i) a contact for questions

--- page 3 of 3 ---
SBWSD Standard GS-2, rev. 2
Page 3
7. Review and decision
7.1 The District reviews the whole delivery against this standard, the District map and the operations log. The
review does not stop at the first failure, so the contractor gets one complete list. The District does not correct the
contractor's files.
Class
What it covers
1. Position or identity
Failed or missing check shot (every point that day). Any miss under section 3. Wrong, swapped or
duplicate ASSET_ID. Missing asset.
2. Attribute
Blank, invalid or inconsistent value under section 5.
3. Documentation
Anything required by section 6 that is absent or wrong.
Decision
When
Progress payment
Accept
No Class 1 findings, and Class 2 findings on no more than 2 percent of
delivered records.
Released
Accept with corrections
Every field day passed its check shots, Class 1 findings on no more than 5
percent of delivered records, and Class 2 findings on no more than 10
percent. Corrections due in 10 working days.
Released
Return
Anything else. Corrected delivery due 15 working days from the date of the
District's letter.
Held until the
corrected delivery is
accepted
7.2 Whatever the decision, each delivered record is marked LOAD or HOLD. A record is LOAD only when
nothing is open against it. A record is also held when the operations log shows the asset was moved or replaced
after it was surveyed. That is not counted against the contractor, and the District arranges the new shot.
7.3 The findings list has one line per finding and gives the file, PT_NO, ASSET_ID, field, value delivered, what is
wrong, section of this standard, class, and what the contractor needs to do. A finding that covers a whole field
day is written once, with the number of points affected.
Appendix A. District control marks
NAD83(2011) epoch 2010.00, Montana State Plane, international feet. NAVD88 (GEOID18), feet. Static
observations, August 2025.
Mark
Easting
Northing
Elevation
Description
SB-1
852395.499
957616.947
3239.73
Brass cap in concrete, NW corner of District office lot,
Lower Bench Rd
SB-2
853709.037
958580.326
3298.73
Rebar and 2 in. aluminum cap, Well 2 fence, Sapphire Dr
SB-3
854802.060
959735.934
3351.49
Mag nail and washer in curb, Serviceberry St at
Meadowlark Ln
SB-4
854518.024
961713.706
3431.14
Brass cap in slab, Upper Bench tank site
```

## SBWSD\_ops\_log\_2025-2026.xlsx

[Open the file](inputs/SBWSD_ops_log_2025-2026.xlsx) · Excel workbook, 8 KB

**Sheet: Ops log**

| Sapphire Bench Water &amp; Sewer District: water operations log |   |   |   |   |
|---|---|---|---|---|
| January 2025 to April 13, 2026. HG = Hector Greene, TW = Tyrone Wells |   |   |   |   |
| Date | Asset | Work | Details | By |
| 2025-01-14 |   | Leak check | Night flow up 9 gpm. Walked Zone 1, nothing at surface. | HG |
| 2025-01-22 | H-113 | Hydrant repair | Barrel not draining, pumped out and flagged. Drain thawed and cleared 1/24. | TW |
| 2025-02-06 |   | Service repair | Curb stop replaced, 1729 Camas St. | TW |
| 2025-03-11 |   | Pump station | Booster pump 2 seal replaced. | HG |
| 2025-04-08 | V-2002 | Air valve | Cleaned and rebuilt float. | TW |
| 2025-04-08 | V-1042 | Air valve | Cleaned. OK. | TW |
| 2025-05-05 | H-101 | Flush | Flushed, clear in 4 min. | HG |
| 2025-05-05 | H-102 | Flush | Flushed, clear in 4 min. | HG |
| 2025-05-05 | H-104 | Flush | Flushed, clear in 4 min. | TW |
| 2025-05-06 | H-106 | Flush | Flushed, clear in 6 min. Drains OK. | TW |
| 2025-05-06 | H-108 | Flush | Flushed, clear in 6 min. Drains OK. | TW |
| 2025-05-06 | H-111 | Flush | Flushed, rusty first 5 min then clear. | TW |
| 2025-05-07 | H-115 | Flush | Flushed. Caps greased. | HG |
| 2025-05-07 | H-119 | Flush | Flushed. Caps greased. | TW |
| 2025-05-12 | H-201 | Flush | Flushed, clear in 6 min. Drains OK. | HG |
| 2025-05-12 | H-204 | Flush | Flushed, clear in 4 min. | HG |
| 2025-05-13 | H-209 | Flush | Flushed, clear in 4 min. | TW |
| 2025-05-13 | H-216 | Flush | Flushed, rusty first 5 min then clear. | TW |
| 2025-05-14 | H-221 | Flush | Flushed, clear in 4 min. | HG |
| 2025-05-14 | H-225 | Flush | Flushed. Caps greased. | TW |
| 2025-06-02 | V-1001 | Valve exercise | 8 in. gate, 26 turns, opens right. | TW |
| 2025-06-02 | V-1004 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-06-02 | V-1010 | Valve exercise | 8 in. gate, 27 turns, opens left. Box full of dirt, vacuumed out. | TW |
| 2025-06-03 | V-1013 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-06-03 | V-1017 | Valve exercise | 12 in. gate, 38 turns, opens right. | HG |
| 2025-06-04 | V-1022 | Valve exercise | 6 in. gate, 20 turns, opens left. | TW |
| 2025-06-04 | V-1025 | Valve exercise | 6 in. gate, 20 turns, opens left. | TW |
| 2025-06-04 | V-1023 | Valve exercise | 6 in. gate. Stem turns free, will not seat. Tag for replacement or abandonment. | TW |
| 2025-06-10 | V-1034 | Valve exercise | 8 in. gate, 26 turns, opens left. | HG |
| 2025-06-10 | V-1043 | Valve exercise | 8 in. gate, 27 turns, opens left. | HG |
| 2025-06-10 | V-1044 | Valve exercise | 6 in. gate, 20 turns, opens left. | HG |
| 2025-06-11 | V-1046 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-06-11 | V-1048 | Valve exercise | 12 in. gate, 38 turns, opens left. | HG |
| 2025-06-11 | V-1050 | Valve exercise | 8 in. gate, 27 turns, opens left. | TW |
| 2025-06-18 |   | Main tap | 1 in. service tap, 1620 Yarrow St. | HG |
| 2025-06-25 | V-1054 | Zone valve check | Found closed, locked lid. OK. | HG |
| 2025-06-25 | V-1058 | Zone valve check | Found closed. OK. | HG |
| 2025-06-25 | V-2052 | Zone valve check | Found closed. OK. | HG |
| 2025-06-25 | V-2062 | Zone valve check | Found closed. OK. | HG |
| 2025-06-25 | V-2065 | Zone valve check | Found closed. OK. | HG |
| 2025-07-08 | V-2005 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-07-08 | V-2009 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-07-08 | V-2016 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-07-09 | V-2028 | Valve exercise | 8 in. gate, 27 turns, opens left. Leaks by when closed, will not seat fully. | TW |
| 2025-07-15 | V-2041 | Valve exercise | 10 in. gate, 33 turns, opens left. | HG |
| 2025-07-15 | V-2051 | Valve exercise | 8 in. gate, 27 turns, opens left. | HG |
| 2025-07-16 | V-2056 | Valve exercise | 6 in. gate, 20 turns, opens left. | TW |
| 2025-07-16 | V-2061 | Valve exercise | 8 in. gate, 26 turns, opens left. | TW |
| 2025-08-05 |   | Service repair | Leak at corp stop, 2048 Serviceberry St. Clamp and new saddle. | HG |
| 2025-08-19 | H-109 | Hydrant repair | Operating nut and stem seal replaced. | TW |
| 2025-09-16 | V-2068 | New valve | New 8 in. gate cut in on Serviceberry St in front of 1640, so the block can be split. Number V-2068 assigned. Not on the map yet. | HG |
| 2025-10-07 | H-107 | Hydrant replaced | Old Mueller pulled. New Waterous (2025) set about 22 ft north to clear the new driveway at 1541 Ditch Rd. Aux valve V-1014 stays where it was. | HG |
| 2025-10-21 |   | Winterize | All hydrants checked for drain-down. | TW |
| 2025-11-04 | V-1023 | Valve abandoned | Left open in the ground. Box pulled and street patched. Off the list, no replacement planned. | HG |
| 2025-12-09 |   | Meter read | Read route complete, 3 re-reads. | TW |
| 2026-01-13 | H-206 | Hydrant repair | Broken cap chain, replaced. | TW |
| 2026-02-11 | V-1053, V-1056 | Main break | 8 in. main split in front of 2016 Lupine St. Closed V-1053 and V-1056, full-circle clamp. V-1056 reopened 5:20 pm, flushed at H-122. | HG |

… (6 more rows in the original file)

## SBW\_CHECKSHOTS\_D1\_20260410.csv

[Open the file](inputs/SBW_CHECKSHOTS_D1_20260410.csv) · CSV table, 1 KB

| SHOT | CONTROL\_PT | OBS\_DT | EASTING | NORTHING | ELEV | SOLN | H\_PREC | V\_PREC | PDOP | SATS | EPOCHS | ANT\_HT\_FT | CREW |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHK-0316A | SB-1 | 2026-03-16 07:49 | 852395.534 | 957616.993 | 3239.79 | FIXED | 0.03 | 0.04 | 1.3 | 22 | 180 | 6.562 | BO |
| CHK-0316B | SB-1 | 2026-03-16 14:35 | 852395.470 | 957616.898 | 3239.67 | FIXED | 0.04 | 0.03 | 1.7 | 20 | 180 | 6.562 | BO |
| CHK-0317A | SB-1 | 2026-03-17 07:55 | 852395.540 | 957616.971 | 3239.73 | FIXED | 0.02 | 0.05 | 1.6 | 20 | 180 | 6.562 | BO |
| CHK-0317B | SB-2 | 2026-03-17 14:55 | 853708.989 | 958580.291 | 3298.77 | FIXED | 0.03 | 0.05 | 1.7 | 15 | 180 | 6.562 | BO |
| CHK-0318A | SB-2 | 2026-03-18 07:55 | 853709.001 | 958580.358 | 3298.71 | FIXED | 0.02 | 0.03 | 1.3 | 21 | 180 | 6.562 | BO |
| CHK-0318B | SB-1 | 2026-03-18 14:52 | 852395.487 | 957616.931 | 3239.74 | FIXED | 0.04 | 0.05 | 1.9 | 19 | 180 | 6.562 | BO |
| CHK-0319A | SB-2 | 2026-03-19 08:01 | 853709.049 | 958580.282 | 3298.67 | FIXED | 0.04 | 0.03 | 2.0 | 21 | 180 | 6.562 | BO |
| CHK-0323A | SB-3 | 2026-03-23 08:01 | 854802.067 | 959735.993 | 3351.56 | FIXED | 0.02 | 0.05 | 1.4 | 18 | 180 | 6.562 | BO |
| CHK-0323B | SB-3 | 2026-03-23 14:21 | 854802.094 | 959735.913 | 3351.44 | FIXED | 0.03 | 0.05 | 1.8 | 19 | 180 | 6.562 | BO |
| CHK-0324A | SB-3 | 2026-03-24 08:03 | 854797.219 | 959737.530 | 3349.82 | FIXED | 0.03 | 0.05 | 1.9 | 19 | 180 | 6.562 | BO |
| CHK-0324B | SB-4 | 2026-03-24 15:09 | 854513.171 | 961715.337 | 3429.48 | FIXED | 0.04 | 0.04 | 1.5 | 15 | 180 | 6.562 | BO |
| CHK-0325A | SB-4 | 2026-03-25 07:49 | 854518.042 | 961713.744 | 3431.07 | FIXED | 0.02 | 0.04 | 1.9 | 15 | 180 | 6.562 | BO |
| CHK-0325B | SB-3 | 2026-03-25 14:37 | 854802.089 | 959735.980 | 3351.42 | FIXED | 0.03 | 0.05 | 1.2 | 20 | 180 | 6.562 | BO |

## SBW\_HYDRANT\_D1\_20260410.csv

[Open the file](inputs/SBW_HYDRANT_D1_20260410.csv) · CSV table, 7 KB

| PT\_NO | ASSET\_ID | MAKE | MFR\_YEAR | NOZZLES | OPEN\_DIR | AUX\_ID | COND | OBS\_DT | EASTING | NORTHING | ELEV | METHOD | SOLN | H\_PREC | V\_PREC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1003 | H-101 | MUELLER | 1977 | 2S1P | LEFT | V-1002 | GOOD | 2026-03-16 08:47 | 852588.019 | 957959.358 | 3259.03 | RTK | FIXED | 0.05 | 0.03 |
| 1004 | H-102 | MUELLER | 1978 | 2S1P | LEFT | V-1003 | GOOD | 2026-03-16 08:56 | 852887.021 | 957549.937 | 3246.46 | RTK | FIXED | 0.04 | 0.06 |
| 1009 | H-103 | CLOW | 1978 | 2S1P | LEFT | V-1006 | GOOD | 2026-03-16 10:05 | 853411.256 | 957757.355 | 3263.46 | RTK | FIXED | 0.05 | 0.07 |
| 1010 | H-104 | MULLER | 1978 | 2S1P | LEFT | V-1007 | GOOD | 2026-03-16 10:17 | 853730.152 | 957367.281 | 3249.72 | RTK | FIXED | 0.02 | 0.04 |
| 1014 | H-105 | WATEROUS | 1978 | 2S | LEFT | V-1009 | FAIR | 2026-03-16 11:26 | 854224.808 | 957499.980 | 3262.04 | RTK | FIXED | 0.04 | 0.05 |
| 1016 | H-106 | WATEROUS | 1977 | 2S | LEFT | V-1011 | GOOD | 2026-03-16 11:51 | 854500.265 | 957149.934 | 3249.78 | OFFSET | FIXED | 0.03 | 0.03 |
| 1020 | H-107 | WATEROUS | 2025 | 2S1P | LEFT | V-1014 | GOOD | 2026-03-16 13:28 | 852755.846 | 958464.690 | 3281.05 | RTK | FIXED | 0.04 | 0.06 |
| 1021 | H-108 | WATEROUS | 1978 | 2S1P | LEFT | V-1016 | POOR | 2026-03-16 13:43 | 853013.921 | 958131.309 | 3272.59 | RTK | FIXED | 0.05 | 0.07 |
| 1028 | H-109 | CLOW | 1878 | 2S1P | LEFT | V-1020 | GOOD | 2026-03-17 09:27 | 853566.822 | 958371.317 | 3290.20 | RTK | FIXED | 0.03 | 0.08 |
| 1030 | H-110 | WATROUS | 1978 | 2S1P | LEFT | V-1021 | GOOD | 2026-03-17 09:50 | 853953.117 | 957974.887 | 3279.47 | RTK | FIXED | 0.05 | 0.07 |
| 1032 | H-111 | MUELLER | 0 | 2S1P | LEFT | V-1024 | FAIR | 2026-03-17 10:15 | 854761.570 | 957638.221 | 3274.62 | RTK | FIXED | 0.04 | 0.05 |
| 1037 | H-112 | CLOW | 1978 | 2S1P | LEFT | V-1126 | GOOD | 2026-03-17 11:36 | 855265.925 | 957778.996 | 3286.02 | RTK | FIXED | 0.03 | 0.05 |
| 1039 | H-113 | AMERICAN-DARLING | 1978 | 2S1P | LEFT | V-1028 | GOOD | 2026-03-17 12:38 | 855518.858 | 957388.215 | 3273.46 | RTK | FIXED | 0.02 | 0.08 |
| 1041 | H-114 | MUELLER | 1986 | 2S1P | LEFT | V-1032 | FAIR | 2026-03-17 13:04 | 852875.574 | 959077.388 | 3304.42 | RTK | FIXED | 0.05 | 0.09 |
| 1049 | H-115 | CLOW | 1985 | 2S1P | LEFT | V-1036 | FAIR | 2026-03-18 08:21 | 853737.199 | 958999.088 | 3314.61 | RTK | FIXED | 0.03 | 0.08 |
| 1051 | H-116 | MUELLER | 1986 | 2S1P | LEFT | V-1037 | FAIR | 2026-03-18 08:57 | 854068.594 | 958566.348 | 3303.14 | RTK | FIXED | 0.04 | 0.04 |
| 1054 | H-117 | MUELLER | 1985 | 2S1P | LEFT | V-1039 |   | 2026-03-18 09:40 | 854599.287 | 958732.953 | 3314.35 | RTK | FIXED | 0.05 | 0.03 |
| 1057 | H-118 | MUELLER | 1986 | 2S1P | LEFT | V-1041 | GOOD | 2026-03-18 10:08 | 854961.355 | 958255.835 | 3300.48 | RTK | FIXED | 0.04 | 0.06 |
| 1061 | H-119 | WATEROUS | 1985 | 2S1P | LEFT | V-1045 | FAIR | 2026-03-18 11:06 | 855428.088 | 958367.044 | 3308.21 | RTK | FIXED | 0.05 | 0.04 |
| 1063 | H-120 | AMERICAN-DARLING | 1985 | 2S1P | LEFT | V-1047 | GOOD | 2026-03-18 11:37 | 853294.643 | 959291.928 | 3318.23 | RTK | FIXED | 0.05 | 0.03 |
| 1069 | H-121 | WATEROUS | 1986 | 2S1P | LEFT | V-1051 | FAIR | 2026-03-18 13:28 | 854350.856 | 959111.407 | 3324.65 | RTK | FIXED | 0.04 | 0.06 |
| 1074 | H-122 | WATEROUS | 1985 | 2S1P | LEFT | V-1055 | GOOD | 2026-03-19 08:27 | 855056.729 | 958856.136 | 3322.09 | RTK | FIXED | 0.03 | 0.08 |
| 1078 | H-123 | WATEROUS | 1986 | 2S1P | LEFT | V-1059 | POOR | 2026-03-19 09:33 | 855825.030 | 958497.700 | 3317.02 | RTK | FIXED | 0.03 | 0.06 |
| 1082 | H-201 | CLOW | 1986 | 2S1P | LEFT | V-2001 | GOOD | 2026-03-19 10:42 | 853873.832 | 959593.123 | 3336.41 | RTK | FIXED | 0.05 | 0.05 |
| 1085 | H-202 | CLOW | 1985 | 2S1P | LEFT | V-2003 | GOOD | 2026-03-19 11:20 | 854738.929 | 959338.629 | 3336.75 | RTK | FIXED | 0.02 | 0.09 |
| 1088 | H-203 | CLOW | 0 | 2S1P | LEFT | V-2004 | FAIR | 2026-03-19 12:38 | 853225.819 | 960383.386 | 3357.58 | RTK | FIXED | 0.03 | 0.07 |
| 1089 | H-204 | MUELLER | 1993 | 2S1P | LEFT | V-2006 | GOOD | 2026-03-19 12:50 | 853541.948 | 959962.289 | 3345.55 | RTK | FIXED | 0.05 | 0.05 |
| 1094 | H-205 | CLOW | 1994 | 2S1P | LEFT | V-2010 | GOOD | 2026-03-19 13:55 | 854053.018 | 960156.942 | 3360.84 | RTK | FIXED | 0.03 | 0.04 |
| 1096 | H-206 | MUELLER |   | 2S1P | LEFT | V-2011 | FAIR | 2026-03-19 14:30 | 854336.782 | 959791.136 | 3349.30 | RTK | FIXED | 0.04 | 0.06 |
| 1101 | H-207 | MUELLER | 1994 | 2S1P | LEFT | V-2015 | FAIR | 2026-03-23 08:55 | 855175.115 | 959505.248 | 3346.82 | RTK | FIXED | 0.04 | 0.08 |
| 1106 | H-208 | MUELLER | 1994 | 2S1P | LEFT | V-2018 | GOOD | 2026-03-23 09:55 | 855729.099 | 959663.216 | 3360.59 | RTK | FIXED | 0.04 | 0.05 |
| 1108 | H-209 | MUELLER | 1994 | 2S1P | LEFT | V-2020 | GOOD | 2026-03-23 10:18 | 853591.702 | 960563.624 | 3371.50 | RTK | FIXED | 0.04 | 0.05 |
| 1112 | H-210 | MUELLER | 1994 | 2S1P | LEFT | V-2023 | FAIR | 2026-03-23 11:12 | 854169.613 | 960805.363 | 3391.39 | RTK | FIXED | 0.03 | 0.06 |
| 1115 | H-211 | WATEROUS | 1994 | 2S1P | LEFT | V-2025 | FAIR | 2026-03-23 11:49 | 854467.527 | 960429.837 | 3378.66 | RTK | FIXED | 0.04 | 0.06 |
| 1118 | H-212 | MUELLER | 1994 | 2S1P | LEFT | V-2027 | POOR | 2026-03-23 13:15 | 855031.411 | 960555.239 | 3391.11 | RTK | FIXED | 0.05 | 0.05 |
| 1121 | H-213 | CLOW | 1994 | 2S1P | LEFT | V-2030 | GOOD | 2026-03-23 13:47 | 855423.182 | 960048.129 | 3374.28 | RTK | FLOAT | 0.62 | 0.97 |
| 1124 | H-214 | CLOW | 1994 | 2S1P | LEFT | V-2033 | POOR | 2026-03-24 08:43 | 855815.618 | 960226.149 | 3384.40 | RTK | FIXED | 0.03 | 0.08 |
| 1129 | H-215 | AMERICAN-DARLING | 1994 | 2S1P | LEFT | V-2035 | GOOD | 2026-03-24 09:58 | 856128.115 | 959816.774 | 3371.26 | RTK | FIXED | 0.05 | 0.06 |
| 1133 | H-217 | WATEROUS | 1998 | 2S1P | LEFT | V-2039 | FAIR | 2026-03-24 10:51 | 853753.211 | 961187.013 | 3399.88 | RTK | FIXED | 0.04 | 0.07 |
| 1137 | H-218 | AMERICAN-DARLING | 1998 | 2S1P | LEFT | V-2042 | GOOD | 2026-03-24 11:46 | 854320.276 | 961327.044 | 3413.70 | RTK | FIXED | 0.04 | 0.05 |
| 1138 | H-118 | MUELLER | 1986 | 2S1P | LEFT | V-1041 | GOOD | 2026-03-24 12:49 | 854956.505 | 958257.413 | 3298.80 | RTK | FIXED | 0.05 | 0.04 |
| 1142 | H-219 | AMERICAN-DARLING | 1998 | 2S1P | LEFT | V-2045 | FAIR | 2026-03-24 13:44 | 854810.144 | 960956.047 | 3404.95 | RTK | FIXED | 0.04 | 0.06 |
| 1147 | H-220 | WATEROUS | 0 | 2S1P | LEFT | V-2049 | FAIR | 2026-03-25 08:20 | 855251.599 | 961111.654 | 3417.27 | RTK | FIXED | 0.04 | 0.08 |
| 1149 | H-221 | CLOW | 1999 | 2S1P | LEFT | V-2050 | FAIR | 2026-03-25 08:50 | 855599.750 | 960670.391 | 3403.42 | RTK | FIXED | 0.02 | 0.06 |
| 1153 | H-222 | MUELLER | 1999 | 2S1P | LEFT | V-2055 | GOOD | 2026-03-25 09:43 | 853959.196 | 961754.859 | 3425.87 | RTK | FIXED | 0.06 | 0.11 |
| 1158 | H-223 | MUELLER | 1999 | 2S1P | LEFT | V-2059 | GOOD | 2026-03-25 10:53 | 854937.601 | 961544.596 | 3431.24 | RTK | FIXED | 0.04 | 0.04 |
| 1163 | H-224 | CLOW | 1998 | 2S1P | LEFT | V-2063 | GOOD | 2026-03-25 12:43 | 855711.532 | 961219.420 | 3426.27 | OFFSET | FIXED | 0.04 | 0.05 |
| 1167 | H-225 | MUELLER | 1999 | 2S1P | LEFT | V-2066 | GOOD | 2026-03-25 13:51 | 856468.519 | 960916.391 | 3422.80 | RTK | FIXED | 0.04 | 0.09 |

… (more columns in the original file)

## SBW\_VALVE\_D1\_20260410.csv

[Open the file](inputs/SBW_VALVE_D1_20260410.csv) · CSV table, 19 KB

| PT\_NO | ASSET\_ID | VLV\_TYPE | VLV\_USE | SIZE\_IN | OPEN\_DIR | TURNS | NUT\_DEPTH\_FT | POS\_FOUND | BOX\_COND | OBS\_DT | EASTING | NORTHING | ELEV | METHOD | SOLN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | V-1001 | GATE | MAINLINE | 8 | RIGHT | 26 | 5.6 | OPEN | GOOD | 2026-03-16 08:24 | 852454.809 | 957664.919 | 3242.05 | RTK | FIXED |
| 1002 | V-1002 | GATE | HYD\_AUX | 6 | LEFT | 20 | 6.1 | OPEN | FAIR | 2026-03-16 08:36 | 852574.940 | 957959.617 | 3256.99 | OFFSET | FIXED |
| 1005 | V-1003 | GATE | HYD\_AUX | 6 | LEFT | 21 | 6.0 | OPEN | GOOD | 2026-03-16 09:09 | 852891.367 | 957564.983 | 3245.46 | RTK | FIXED |
| 1006 | V-1004 | GATE | MAINLINE | 8 | LEFT | 26 | 5.3 | OPEN | GOOD | 2026-03-16 09:23 | 853268.639 | 957504.681 | 3248.63 | RTK | FIXED |
| 1007 | V-1005 | BFV | MAINLINE | 12 | RIGHT | 40 | 6.0 | OPEN | FAIR | 2026-03-16 09:42 | 853301.449 | 957523.131 | 3249.66 | RTK | FIXED |
| 1008 | V-1006 | GATE | HYD\_AUX | 6 | RIGHT | 20 | 5.5 | OPEN | POOR | 2026-03-16 09:52 | 853399.798 | 957759.158 | 3261.28 | RTK | FIXED |
| 1011 | V-1007 | GV | HYD\_AUX | 6 | RIGHT | 21 | 5.7 | OPEN | FAIR | 2026-03-16 10:32 | 853733.081 | 957377.533 | 3248.64 | RTK | FIXED |
| 1012 | V-1008 | GATE | MAINLINE | 8 | LEFT | 27 | 4.8 | OPEN | GOOD | 2026-03-16 10:50 | 854135.758 | 957261.129 | 3248.21 | RTK | FIXED |
| 1013 | V-1009 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.5 | OPEN | FAIR | 2026-03-16 11:07 | 854235.921 | 957497.789 | 3260.97 | RTK | FIXED |
| 1015 | V-1011 | GATE | HYD\_AUX | 6 | LEFT | 20 | 6.1 | OPEN | GOOD | 2026-03-16 11:42 | 854496.984 | 957138.032 | 3247.68 | RTK | FIXED |
| 1017 | V-1013 | GATE | MAINLINE | 6 | LEFT | 26 | 6.1 | OPEN | GOOD | 2026-03-16 12:46 | 852642.025 | 958189.448 | 3267.81 | RTK | FIXED |
| 1018 | V-1014 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.3 | OPEN | GOOD | 2026-03-16 13:05 | 852739.661 | 958449.328 | 3279.13 | RTK | FIXED |
| 1019 | V-1015 | GATE | MAINLINE | 8 | RIGHT | 20 | 5.7 | OPEN | FAIR | 2026-03-16 13:14 | 852672.674 | 958207.036 | 3268.79 | RTK | FIXED |
| 1022 | V-1016 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.6 | OPEN | FAIR | 2026-03-16 13:55 | 853016.098 | 958143.809 | 3272.82 | RTK | FLOAT |
| 1023 | NEW-01 | GATE | MAINLINE | 6 | LEFT | 20 | 5.2 | OPEN | GOOD | 2026-03-16 14:10 | 853287.773 | 958106.220 | 3274.55 | RTK | FIXED |
| 1024 | V-1017 | GATE | MAINLINE | 12 | RIGHT | 38 | 4.7 | OPEN | GOOD | 2026-03-17 08:27 | 853485.352 | 958044.446 | 3274.89 | RTK | FIXED |
| 1025 | V-1018 | GATE | MAINLINE | 6 |   | 20 | 5.9 | OPEN | FAIR | 2026-03-17 08:44 | 853470.404 | 958071.582 | 3275.72 | RTK | FIXED |
| 1026 | V-1019 | BFV | MAINLINE | 12 | RIGHT | 44 | 4.9 | OPEN | FAIR | 2026-03-17 08:56 | 853501.760 | 958086.861 | 3276.94 | RTK | FIXED |
| 1027 | V-1020 | GATE | HYD\_AUX | 6 | RIGHT | 20 | 4.6 | OPEN | GOOD | 2026-03-17 09:12 | 853579.839 | 958367.401 | 3288.96 | RTK | FIXED |
| 1029 | V-1021 | GATE | HYD\_AUX | 6 | LEFT | 20 | 6.3 | OPEN | FAIR | 2026-03-17 09:37 | 853950.708 | 957962.947 | 3277.29 | RTK | FIXED |
| 1031 | V-1022 | GATE | MAINLINE | 6 | LEFT | 12 | 5.7 | OPEN | GOOD | 2026-03-17 10:04 | 854339.008 | 957827.255 | 3275.93 | RTK | FIXED |
| 1033 | V-1024 | GATE | HYD\_AUX | 6 | RIGHT | 21 | 5.8 | OPEN | FAIR | 2026-03-17 10:28 | 854766.525 | 957652.132 | 3273.39 | RTK | FIXED |
| 1034 | V-1025 | GATE | MAINLINE | 6 | LEFT | 20 | 4.8 | OPEN | GOOD | 2026-03-17 10:45 | 855159.472 | 957530.356 | 3272.98 | RTK | FIXED |
| 1035 | V-1026 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.9 | OPEN | GOOD | 2026-03-17 11:02 | 855254.873 | 957782.442 | 3283.81 | RTK | FIXED |
| 1036 | V-1027 | GATE | MAINLINE | 6 | LEFT | 21 | 6.3 | OPEN | FAIR | 2026-03-17 11:18 | 855173.941 | 957495.837 | 3272.00 | RTK | FIXED |
| 1038 | V-1028 | GATE | HYD\_AUX | 6 | LEFT | 20 | 4.7 | OPEN | FAIR | 2026-03-17 11:48 | 855516.806 | 957377.398 | 3271.39 | RTK | FIXED |
| 1040 | V-1029 | GATE | BLOWOFF | 2 | LEFT | 9 | 5.0 | CLOSED | GOOD | 2026-03-17 12:52 | 855595.816 | 957333.945 | 3270.76 | RTK | FIXED |
| 1042 | V-1030 | GATE | MAINLINE | 8 | RIGHT | 26 | 62.0 | OPEN | GOOD | 2026-03-17 13:21 | 852818.564 | 958763.174 | 3291.38 | RTK | FIXED |
| 1043 | V-1031 | GATE | MAINLINE | 8 | LEFT | 26 | 5.1 | OPEN | FAIR | 2026-03-17 13:31 | 852835.616 | 958836.093 | 3293.69 | RTK | FIXED |
| 1044 | V-1032 | GATE | HYD\_AUX | 6 | LEFT | 21 | 5.9 | OPEN | GOOD | 2026-03-17 13:41 | 852885.534 | 959075.065 | 3303.12 | RTK | FIXED |
| 1045 | V-1033 | GATE | MAINLINE | 12 | RIGHT |   | 4.6 | OPEN | FAIR | 2026-03-17 13:50 | 853664.500 | 958620.806 | 3298.71 | RTK | FIXED |
| 1046 | V-1034 | GATE | MAINLINE | 8 | LEFT | 26 | 5.8 | OPEN | GOOD | 2026-03-17 14:04 | 853647.220 | 958643.401 | 3299.86 | RTK | FIXED |
| 1047 | V-1035 | BFV | MAINLINE | 12 | LEFT | 44 | 5.1 | OPEN | FAIR | 2026-03-17 14:21 | 853672.734 | 958661.883 | 3300.49 | RTK | FIXED |
| 1048 | V-1036 | GATE | HYD\_AUX | 6 | LEFT | 21 | 5.2 | OPEN | GOOD | 2026-03-17 14:39 | 853748.607 | 958997.790 | 3312.82 | RTK | FIXED |
| 1050 | V-1037 | GATE | HYD\_AUX | 6 | LEFT | 20 | 4.8 | OPEN | GOOD | 2026-03-18 08:39 | 854063.176 | 958556.907 | 3301.55 | RTK | FIXED |
| 1052 | V-1038 | GATE | MAINLINE | 8 | LEFT | 27 | 6.2 |   | FAIR | 2026-03-18 09:09 | 854511.170 | 958399.692 | 3300.30 | RTK | FIXED |
| 1053 | V-1039 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.2 | OPEN | GOOD | 2026-03-18 09:23 | 854609.974 | 958729.211 | 3311.78 | RTK | FIXED |
| 1055 | V-1040 | GATE | MAINLINE | 8 | LEFT | 26 | 5.9 | OPEN | GOOD | 2026-03-18 09:50 | 854537.587 | 958416.241 | 3300.75 | RTK | FIXED |
| 1056 | V-1041 | GATE | HYD\_AUX | 6 | LEFT | 21 | 5.6 | OPEN | GOOD | 2026-03-18 09:59 | 854957.739 | 958243.645 | 3298.21 | RTK | FIXED |
| 1058 | V-1042 | BALL | AIR\_REL | 1 |   |   | 2.4 | OPEN | FAIR | 2026-03-18 10:26 | 854983.366 | 958222.682 | 3297.98 | RTK | FIXED |
| 1059 | V-1034 | GATE | MAINLINE | 8 | LEFT | 27 | 4.8 | OPEN | POOR | 2026-03-18 10:37 | 855310.482 | 958087.427 | 3296.04 | RTK | FIXED |
| 1060 | V-1045 | GATE | HYD\_AUX | 6 | LEFT | 20 | 4.8 | OPEN | GOOD | 2026-03-18 10:52 | 855415.523 | 958373.982 | 3306.75 | RTK | FIXED |
| 1062 | V-1046 | GATE | MAINLINE | 8 | LEFT | 62 | 6.3 | OPEN | FAIR | 2026-03-18 11:19 | 852965.988 | 959340.457 | 3313.20 | RTK | FIXED |
| 1064 | V-1047 | GATE | HYD\_AUX | 6 | LEFT | 21 | 5.8 | OPEN | GOOD | 2026-03-18 11:48 | 853296.043 | 959305.700 | 3317.06 | RTK | FIXED |
| 1065 | V-1050 | GATE | MAINLINE | 12 | LEFT | 38 | 4.7 | OPEN | GOOD | 2026-03-18 11:59 | 853810.188 | 959199.788 | 3320.45 | RTK | FIXED |
| 1066 | V-1049 | BFV | MAINLINE | 12 | LEFT | 42 | 5.4 | OPEN | GOOD | 2026-03-18 12:41 | 853820.874 | 959245.538 | 3322.32 | RTK | FIXED |
| 1067 | V-1048 | GATE | MAINLINE | 8 | LEFT | 27 | 4.8 | OPEN | GOOD | 2026-03-18 12:53 | 853837.890 | 959216.334 | 3321.24 | RTK | FIXED |
| 1068 | V-1051 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.4 | OPEN | POOR | 2026-03-18 13:12 | 854348.135 | 959099.487 | 3322.27 | RTK | FIXED |
| 1070 | V-1052 | GATE | MAINLINE | 8 | LEFT | 27 | 6.4 | OPEN | GOOD | 2026-03-18 13:46 | 854675.833 | 958952.842 | 3320.83 | RTK | FIXED |
| 1071 | V-1053 | GATE | MAINLINE | 8 | LEFT | 26 | 5.6 | CLOSED | GOOD | 2026-03-18 14:05 | 854703.573 | 958969.563 | 3321.11 | RTK | FIXED |
| 1072 | V-1054 | GATE | MAINLINE | 8 | LEFT | 26 | 5.6 | CLOSED | GOOD | 2026-03-18 14:17 | 854687.970 | 958998.635 | 3322.91 | RTK | FIXED |
| 1073 | V-1055 | GATE | HYD\_AUX | 6 | LEFT | 20 | 6.4 | OPEN | POOR | 2026-03-18 14:31 | 855051.023 | 958848.613 | 3319.79 | RTK | FIXED |
| 1075 | V-1056 | GATE | MAINLINE | 8 | LEFT | 26 | 5.0 | OPEN | GOOD | 2026-03-19 08:45 | 855450.440 | 958672.741 | 3317.11 | RTK | FIXED |
| 1076 | V-1057 | GATE | MAINLINE | 6 | LEFT | 21 | 5.8 | OPEN | GOOD | 2026-03-19 08:59 | 855470.648 | 958643.957 | 3316.34 | RTK | FIXED |
| 1077 | V-1058 | GATE | MAINLINE | 6 | LEFT | 20 | 5.7 | CLOSED | GOOD | 2026-03-19 09:18 | 855477.857 | 958684.764 | 3318.43 | RTK | FIXED |
| 1079 | V-1059 | GATE | HYD\_AUX | 6 | LEFT | 20 | 5.4 | OPEN | FAIR | 2026-03-19 09:52 | 855831.001 | 958510.278 | 3315.98 | RTK | FIXED |
| 1080 | V-1060 | GATE | BLOWOFF | 2 | LEFT | 8 | 5.4 | CLOSED | FAIR | 2026-03-19 10:09 | 855917.831 | 958489.493 | 3315.78 | RTK | FIXED |
| 1081 | V-2001 | GATE | HYD\_AUX | 6 | LEFT | 21 | 5.4 | OPEN | FAIR | 2026-03-19 10:25 | 853885.548 | 959588.906 | 3334.86 | RTK | FIXED |
| 1083 | V-2002 | BALL | AIR\_REL | 2 |   |   | 2.6 | OPEN | GOOD | 2026-03-19 10:57 | 853912.153 | 959641.087 | 3337.25 | RTK | FIXED |

… (62 more rows and more columns in the original file)

## SBW\_water\_system.gpkg

[Open the file](inputs/SBW_water_system.gpkg) · map data, 248 KB

**Table: water\_main** (123 rows)

| fid | geom | MAIN\_ID | CLASS | DIAM\_IN | MATERIAL | INST\_YEAR | STREET | ZONE | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | M-001 | MAIN | 8 | AC | 1978 | Lower Bench Rd | 1 | 1978 as-built |
| 2 | (binary) | M-002 | MAIN | 8 | AC | 1978 | Lower Bench Rd | 1 | 1978 as-built |
| 3 | (binary) | M-003 | MAIN | 8 | AC | 1978 | Lower Bench Rd | 1 | 1978 as-built |
| 4 | (binary) | M-004 | MAIN | 6 | AC | 1978 | Camas St | 1 | 1978 as-built |
| 5 | (binary) | M-005 | MAIN | 6 | AC | 1978 | Camas St | 1 | 1978 as-built |
| 6 | (binary) | M-006 | MAIN | 6 | AC | 1978 | Camas St | 1 | 1978 as-built |
| 7 | (binary) | M-007 | MAIN | 6 | AC | 1978 | Camas St | 1 | 1978 as-built |
| 8 | (binary) | M-008 | MAIN | 8 | DI | 1986 | Yarrow St | 1 | 1986 as-built |
| 9 | (binary) | M-009 | MAIN | 8 | DI | 1986 | Yarrow St | 1 | 1986 as-built |
| 10 | (binary) | M-010 | MAIN | 8 | DI | 1986 | Yarrow St | 1 | 1986 as-built |
| 11 | (binary) | M-011 | MAIN | 8 | DI | 1986 | Lupine St | 1 | 1986 as-built |
| 12 | (binary) | M-012 | MAIN | 8 | DI | 1986 | Lupine St | 1 | 1986 as-built |
| 13 | (binary) | M-013 | MAIN | 8 | DI | 1986 | Lupine St | 1 | 1986 as-built |
| 14 | (binary) | M-014 | MAIN | 8 | DI | 1986 | Lupine St | 1 | 1986 as-built |
| 15 | (binary) | M-015 | MAIN | 8 | PVC | 1994 | Serviceberry St | 2 | 1994 as-built |

… (108 more rows in the original file)

**Table: water\_valve** (154 rows)

| fid | geom | ASSET\_ID | ZONE | STREET | LOC\_DESC | VLV\_TYPE | VLV\_USE | SIZE\_IN | NORM\_POS | INST\_YEAR | STATUS | SOURCE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | V-1001 | 1 | Ditch Rd | Lower Bench Rd &amp; Ditch Rd, N leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 2 | (binary) | V-1002 | 1 | Ditch Rd | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 3 | (binary) | V-1003 | 1 | Lower Bench Rd | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 4 | (binary) | V-1004 | 1 | Lower Bench Rd | Lower Bench Rd &amp; Sapphire Dr, W leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 5 | (binary) | V-1005 | 1 | Sapphire Dr | Lower Bench Rd &amp; Sapphire Dr, N leg | BFV | MAINLINE | 12 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 6 | (binary) | V-1006 | 1 | Sapphire Dr | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 7 | (binary) | V-1007 | 1 | Lower Bench Rd | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 8 | (binary) | V-1008 | 1 | Lower Bench Rd | Lower Bench Rd &amp; Meadowlark Ln, W leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 9 | (binary) | V-1009 | 1 | Meadowlark Ln | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 10 | (binary) | V-1010 | 1 | Meadowlark Ln | Lower Bench Rd &amp; Meadowlark Ln, N leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 11 | (binary) | V-1011 | 1 | Lower Bench Rd | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 12 | (binary) | V-1012 | 1 | Lower Bench Rd | Lower Bench Rd &amp; Magpie Ln, W leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 13 | (binary) | V-1013 | 1 | Ditch Rd | Camas St &amp; Ditch Rd, S leg | GATE | MAINLINE | 8 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 14 | (binary) | V-1014 | 1 | Ditch Rd | hydrant lead | GATE | HYD\_AUX | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |
| 15 | (binary) | V-1015 | 1 | Camas St | Camas St &amp; Ditch Rd, E leg | GATE | MAINLINE | 6 | OPEN | 1978 | ACTIVE | 1978 as-built |

… (139 more rows in the original file)

**Table: water\_hydrant** (59 rows)

| fid | geom | ASSET\_ID | ZONE | STREET | LOC\_DESC | MAKE | INST\_YEAR | STATUS | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | H-101 | 1 | Ditch Rd | in front of 1337 Ditch Rd | MUELLER | 1978 | ACTIVE | 1978 as-built |
| 2 | (binary) | H-102 | 1 | Lower Bench Rd | across from 1380 Lower Bench Rd | MUELLER | 1978 | ACTIVE | 1978 as-built |
| 3 | (binary) | H-103 | 1 | Sapphire Dr | across from 1313 Sapphire Dr | CLOW | 1978 | ACTIVE | 1978 as-built |
| 4 | (binary) | H-104 | 1 | Lower Bench Rd | across from 1724 Lower Bench Rd | MUELLER | 1978 | ACTIVE | 1978 as-built |
| 5 | (binary) | H-105 | 1 | Meadowlark Ln | across from 1304 Meadowlark Ln | WATEROUS | 1978 | ACTIVE | 1978 as-built |
| 6 | (binary) | H-106 | 1 | Lower Bench Rd | across from 2045 Lower Bench Rd | WATEROUS | 1978 | ACTIVE | 1978 as-built |
| 7 | (binary) | H-107 | 1 | Ditch Rd | across from 1541 Ditch Rd | MUELLER | 1978 | ACTIVE | 1978 as-built |
| 8 | (binary) | H-108 | 1 | Camas St | across from 1348 Camas St | WATEROUS | 1978 | ACTIVE | 1978 as-built |
| 9 | (binary) | H-109 | 1 | Sapphire Dr | in front of 1568 Sapphire Dr | CLOW | 1978 | ACTIVE | 1978 as-built |
| 10 | (binary) | H-110 | 1 | Camas St | in front of 1729 Camas St | WATEROUS | 1978 | ACTIVE | 1978 as-built |
| 11 | (binary) | H-111 | 1 | Camas St | across from 2076 Camas St | MUELLER | 1978 | ACTIVE | 1978 as-built |
| 12 | (binary) | H-112 | 1 | Magpie Ln | across from 1557 Magpie Ln | CLOW | 1978 | ACTIVE | 1978 as-built |
| 13 | (binary) | H-113 | 1 | Camas St | across from 2393 Camas St | AMERICAN-DARLING | 1978 | ACTIVE | 1978 as-built |
| 14 | (binary) | H-114 | 1 | Ditch Rd | across from 1800 Ditch Rd | MUELLER | 1986 | ACTIVE | 1986 as-built |
| 15 | (binary) | H-115 | 1 | Sapphire Dr | across from 1828 Sapphire Dr | CLOW | 1986 | ACTIVE | 1986 as-built |

… (44 more rows in the original file)

**Table: street** (14 rows)

| fid | geom | NAME |
|---|---|---|
| 1 | (binary) | Lower Bench Rd |
| 2 | (binary) | Camas St |
| 3 | (binary) | Yarrow St |
| 4 | (binary) | Lupine St |
| 5 | (binary) | Serviceberry St |
| 6 | (binary) | Chokecherry Ln |
| 7 | (binary) | Kinnikinnick Dr |
| 8 | (binary) | Upper Bench Rd |
| 9 | (binary) | Ninebark Dr |
| 10 | (binary) | Ridgeline Dr |
| 11 | (binary) | Ditch Rd |
| 12 | (binary) | Sapphire Dr |
| 13 | (binary) | Meadowlark Ln |
| 14 | (binary) | Magpie Ln |
