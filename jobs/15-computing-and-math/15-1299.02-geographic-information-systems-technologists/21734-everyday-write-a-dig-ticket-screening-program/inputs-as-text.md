# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_C\_Ticket\_Screening\_Rev2.pdf

[Open the file](inputs/Exhibit_C_Ticket_Screening_Rev2.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
RCC-2024-017, Exhibit C, Rev 2
Page 1
Exhibit C: Ticket Screening Requirements
Locating Services Agreement RCC-2024-017 between Richardson Creek Communications (RCC) and Sugar Creek
Utility Locating, Inc. (SCUL)
Revision 2, 27 February 2026. In force from 1 April 2026.
Prepared by
Accepted for SCUL
Virginia Armstrong, Damage Prevention Manager, RCC
Kevin Graham, Contract Manager, SCUL
C1. Purpose
SCUL receives every NC 811 ticket sent to member code RCC01. From 1 April, each day's tickets are screened by
a program against RCC's facility records before a locator is sent. SCUL writes the program and RCC hosts it, so that
both parties work from the same result. The program gives every ticket one disposition. RCC pays the dispatch rate
only on tickets marked LOCATE or REVIEW.
C2. Inputs
Day file. JSON, one per calendar day, from SCUL's ticket system. The export block carries the file date. Each
record holds one revision of one ticket. Dig sites are GeoJSON polygons or multipolygons in longitude and latitude,
NAD83. Apply no datum shift between the day file and the facility file.
Facility file. GeoPackage, issued by RCC at the start of each month. All three layers are in NAD83 / North Carolina
State Plane, US survey feet (EPSG:2264). Layers: fiber_lines, structures, service_area.
Field
Layer
Codes
CLASS
fiber_lines
BB backbone; DI distribution; DR drop
TYPE
structures
VT vault; HH handhole; PED pedestal; POLE pole
PLACE
fiber_lines
UG buried; AE aerial
STATUS
both
IS in service; IN SVC same as IS, on records from the 2011 New Salem conversion
(FAC_ID starts NST); UC placed, not yet lit; AB abandoned in place; PR proposed, not
built; RM removed
ACC
both
Position accuracy. A surveyed with GPS at install; B taped from curb or pavement edge;
C traced from paper prints. Blank on New Salem and proposed records.
C3. Which facilities count
A facility counts if it is in the ground now. Buried lines, vaults, handholes and pedestals count when STATUS is IS,
IN SVC, UC or AB. Aerial lines, poles, and anything with STATUS PR or RM do not count.
A blank or unlisted code is read the cautious way: STATUS as in service, PLACE as buried, CLASS as backbone,
TYPE as vault, ACC as C. The log lists each such record by FAC_ID, except blank ACC, which needs only a count.
C4. Screening distance
The screening distance for a facility is its base distance plus the addition for its accuracy. If the ticket has blasting =
Y, add a further 75 ft to every facility.

--- page 2 of 3 ---
RCC-2024-017, Exhibit C, Rev 2
Page 2
Base distance
ft
BB backbone
50
VT vault
30
DI distribution
25
HH handhole
20
PED pedestal
20
DR drop
15
Accuracy addition
ft
A
0
B
10
C or blank
40
Distance is measured on the State Plane grid from the nearest edge of the dig site to the facility. It is 0 where the
facility touches or lies inside the dig site. Round each distance to one decimal of a foot before comparing or ranking
it. A facility is a hit when its distance is equal to or less than its screening distance. Example: a buried distribution
cable with accuracy B is a hit at 35 ft or less, and at 110 ft or less on a blasting ticket.
C5. Dispositions
Where a day file holds more than one revision of a ticket, screen only the highest revision. The log lists the revisions
passed over. Then take the first rule that applies:
Rule
Condition
DISPOSITION
REASON
1
Type is CNCL
CANCEL
CNCL
2
Type is EMER
LOCATE
EMER
3
Dig site is missing, or its outline is not a valid polygon (for example, it
crosses itself)
REVIEW
GEOM
4
One or more hits
LOCATE
HIT
5
Any part of the dig site is outside the service area
REVIEW
AREA
6
None of the above
CLEAR
NOFAC
NORM (new) and UPDT (update of an earlier ticket) are treated alike. Do not repair a bad outline; a person will look
at it. Boring and depth play no part in screening.
C6. Output
Three files per run. YYYYMMDD is the file date in the day file, not the run date.
responses_YYYYMMDD.csv: one row per ticket, in ticket number order, with these columns in this order:
Column
Content
TICKET, REVISION, TYPE, RESPOND_BY,
ADDRESS
As in the day file
DISPOSITION, REASON
From C5
NEAREST_ID, NEAREST_FT
The nearest facility that counts, of any class, whether or not it is a hit,
and its distance in feet to one decimal. On a tie, the lower FAC_ID.
HIT_COUNT
Number of hits; 0 if none
HIT_IDS
FAC_ID of every hit, nearest first, ties in FAC_ID order, separated by
semicolons
The last four columns are blank for CANCEL tickets and for any ticket without a usable dig site. EMER tickets with a
usable dig site are measured like any other.

--- page 3 of 3 ---
RCC-2024-017, Exhibit C, Rev 2
Page 3
crewmap_YYYYMMDD.geojson: one FeatureCollection in longitude and latitude for the locators' tablets, with two
kinds of feature, told apart by the property LAYER:
LAYER
Features
Other properties
digsite
Every LOCATE and REVIEW ticket. Geometry is null where
there is no usable dig site, so the ticket still shows in the list.
TICKET, REVISION, TYPE, RESPOND_BY,
ADDRESS, WORK_TYPE, REMARKS,
DISPOSITION, REASON
facility
One for each hit on each ticket, with the whole facility as
geometry. A facility hit by two tickets appears twice.
TICKET, FAC_ID, CLASS (TYPE for structures),
STATUS, ACC, SCREEN_FT, DISTANCE_FT
runlog_YYYYMMDD.txt: input and settings file names; distances in force; records read; tickets screened; revisions
passed over; facilities that count and facilities set aside; records read under the blank-code rule; tickets by
disposition and reason.
C7. Running it
The program runs unattended from a scheduled task, with no prompts and no paths written into the code:
python screen_tickets.py --tickets FILE --facilities FILE --settings FILE --out FOLDER
It must run on Python 3.11 or later with only shapely 2 and pyproj added. There is no Esri or GDAL installation on
the RCC server. Every distance in C4, and the lists of codes that do not count, sit in the settings file so that RCC can
change them without touching the program.
One bad ticket must not stop a run. If an input or the settings file is missing or cannot be read, the program writes no
output files, prints the reason and ends with a non-zero exit code. A second run on the same inputs replaces the first
and gives the same three files.
```

## Hand\_screened\_20260309.xlsx

[Open the file](inputs/Hand_screened_20260309.xlsx) · Excel workbook, 6 KB

**Sheet: Hand screened**

| Hand-screened tickets, 9 March 2026 day file |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| R. Lynch, RCC Damage Prevention, 10 March 2026. Measured in the map viewer to the nearest foot. Allow 1 ft either way. |   |   |   |   |   |   |   |   |
| Ticket | Revision | Address | Disposition | Reason | Nearest facility | Distance (ft) | Hits | Note |
| 260680024 | 1 | 4635 SIKES FERRY RD | LOCATE | HIT | DI-01177 | 60 | 1 | Used rev 1. The hit is the abandoned cable DI-01178, not the new one. |
| 260680107 | 1 | 204 BLACKJACK LN | CLEAR | NOFAC | DI-01158 | 30 | 0 | Used rev 1, staked corner only. |
| 260680137 | 1 | 1704 CROOKED BRANCH RD | CANCEL | CNCL |   |   |   | Cancelled on rev 1. |
| 260680216 | 0 | 5232 LOVE GROVE RD | REVIEW | GEOM |   |   |   | Outline crosses itself. |
| 260680251 | 0 | 4264 SIKES FERRY RD | LOCATE | HIT | BB-00245 | 26 | 3 | Cable goes from aerial to buried partway along. |
| 260680383 | 0 | 132 ELDER ST | LOCATE | HIT | NST-02107 | 35 | 1 | New Salem drop, no accuracy code. |
| 260680550 | 0 | 132 LARKMEADOW DR | CLEAR | NOFAC | BB-00257 | 412 | 0 | Only our planned cable on this street. |
| 260680746 | 0 | 116 BARKIS LN | REVIEW | GEOM |   |   |   | No dig site. |
| 260681347 | 0 | 5733 HARKEY MILL RD | CLEAR | NOFAC | BB-00219 | 62 | 0 | Close, but outside backbone distance. |
| 260681375 | 0 | 1427 LOVE GROVE RD | REVIEW | AREA | DI-01102 | 71 | 0 | Dig site runs past the service area line. |
| 260681479 | 0 | 196 LINTEL LN | LOCATE | EMER | BB-00245 | 1805 | 0 | Emergency. Nothing of ours near. |
| 260681770 | 0 | 1478 SIKES FERRY RD | CLEAR | NOFAC | NST-02072 | 921 | 0 | Our cable on the road here is aerial. |
| 260681781 | 0 | 3566 HARKEY MILL RD | LOCATE | HIT | BB-00211 | 78 | 1 | Blasting. Backbone is accuracy A. |
| 260681863 | 0 | 149 SEXTON ST | LOCATE | EMER |   |   |   | Emergency, no dig site. |

## RCC01\_tickets\_20260309.json

[Open the file](inputs/RCC01_tickets_20260309.json) · JSON data, 108 KB

```
{
 "export": {
  "system": "TicketDesk",
  "layout": "JSON day file 3.1",
  "member_code": "RCC01",
  "member": "Richardson Creek Communications",
  "file_date": "2026-03-09",
  "generated": "2026-03-09T23:45:08",
  "record_count": 155,
  "coordinates": "longitude, latitude; decimal degrees; NAD83"
 },
 "tickets": [
  {
   "ticket": "260680024",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T06:52:45",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "4635 SIKES FERRY RD",
   "work_type": "Install irrigation system",
   "done_for": "Homeowner",
   "excavator": "GreenSpan Irrigation",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 2,
   "remarks": "DIG AREA SETS BACK APPROX 110 FT FROM ROAD, LEFT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.496802, 35.088573],
      [-80.496456, 35.088575],
      [-80.496458, 35.088844],
      [-80.496804, 35.088842],
      [-80.496802, 35.088573]
     ]
    ]
   }
  },
  {
   "ticket": "260680032",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T06:58:28",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "108 PEGGOTTY WAY",
   "work_type": "Install in-ground pool",
   "done_for": "Homeowner",
   "excavator": "Blue Heron Pools LLC",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 9,
   "remarks": "MARK REAR OF LOT ONLY",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.498657, 35.085121],
      [-80.498934, 35.085119],
      [-80.498932, 35.084941],
      [-80.498656, 35.084943],
      [-80.498657, 35.085121]
     ]
    ]
   }
  },
  {
   "ticket": "260680054",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T06:59:33",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "FAIRVIEW",
   "address": "5458 LOVE GROVE RD",
   "work_type": "Plant trees and shrubs",
   "done_for": "Homeowner",
   "excavator": "Homeowner",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 3,
   "remarks": "DIG AREA SETS BACK APPROX 170 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.482903, 35.098678],
      [-80.482983, 35.099006],
      [-80.482462, 35.099092],
      [-80.482382, 35.098763],
      [-80.482903, 35.098678]
     ]
    ]
   }
  },
  {
   "ticket": "260680071",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:04:01",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "1597 PRESSLEY BOTTOM RD",
   "work_type": "Install irrigation system",
   "done_for": "Homeowner",
   "excavator": "GreenSpan Irrigation",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 2,
   "remarks": "DIG AREA SETS BACK APPROX 170 FT FROM ROAD, LEFT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.472547, 35.07354],
      [-80.472042, 35.073491],
      [-80.472003, 35.073766],
      [-80.472507, 35.073815],
      [-80.472547, 35.07354]
     ]
    ]
   }
  },
  {
   "ticket": "260680080",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:05:09",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "6829 SIKES FERRY RD",
   "work_type": "Clear and grade home site",
   "done_for": "Homeowner",
   "excavator": "Crane Branch Builders",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 6,
   "remarks": "MARK STAKED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.460288, 35.08572],
      [-80.459295, 35.08567],
      [-80.459254, 35.086273],
      [-80.460239, 35.086323],
      [-80.460288, 35.08572]
     ]
    ]
   }
  },
  {
   "ticket": "260680092",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:06:52",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "MONROE",
   "address": "204 PECTIN LN",
   "work_type": "Install fence",
   "done_for": "Homeowner",
   "excavator": "Stallworth Fence & Rail",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 3,
   "remarks": "MARK REAR OF LOT ONLY",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.482675, 35.052568],
      [-80.482675, 35.052795],
      [-80.482458, 35.052795],
      [-80.482458, 35.052568],
      [-80.482675, 35.052568]
     ]
    ]
   }
  },
  {
   "ticket": "260680107",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:10:22",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "MONROE",
   "address": "204 BLACKJACK LN",
   "work_type": "Install irrigation system",
   "done_for": "Homeowner",
   "excavator": "GreenSpan Irrigation",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 2,
   "remarks": "MARK ENTIRE LOT",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.510693, 35.055198],
      [-80.510415, 35.055239],
      [-80.51034, 35.054888],
      [-80.510618, 35.054847],
      [-80.510693, 35.055198]
     ]
    ]
   }
  },
  {
   "ticket": "260680125",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:11:51",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "MONROE",
   "address": "2466 HARKEY MILL RD",
   "work_type": "Install storage building footings",
   "done_for": "Homeowner",
   "excavator": "Homeowner",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 4,
   "remarks": "DIG AREA SETS BACK APPROX 15 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.53223, 35.055202],
      [-80.531659, 35.055204],
      [-80.531656, 35.054771],
      [-80.532229, 35.054769],
      [-80.53223, 35.055202]
     ]
    ]
   }
  },
  {
   "ticket": "260650874",
   "revision": 1,
   "type": "CNCL",
   "taken": "2026-03-09T07:18:46",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "MONROE",
   "address": "4206 HARKEY MILL RD",
   "work_type": "Install in-ground pool",
   "done_for": "Homeowner",
   "excavator": "Blue Heron Pools LLC",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 9,
   "remarks": "DIG AREA SETS BACK APPROX 290 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA. CANCELLED BY CALLER",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.503238, 35.057492],
      [-80.502409, 35.057625],
      [-80.502264, 35.057009],
      [-80.503092, 35.056877],
      [-80.503238, 35.057492]
     ]
    ]
   }
  },
  {
   "ticket": "260680137",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:23:58",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "1704 CROOKED BRANCH RD",
   "work_type": "Bore and place conduit",
   "done_for": "Other communications company",
   "excavator": "Foothill Boring Inc",
   "blasting": "N",
   "boring": "Y",
   "depth_ft": 8,
   "remarks": "MARK RIGHT SIDE OF ROAD FOR APPROX 900 FT",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.54519, 35.073974],
      [-80.544438, 35.073987],
      [-80.543659, 35.073992],
      [-80.542879, 35.073989],
      [-80.542182, 35.07398],
      [-80.542185, 35.073892],
      [-80.54288, 35.073901],
      [-80.543658, 35.073904],
      [-80.544436, 35.073899],
      [-80.545187, 35.073886],
      [-80.54519, 35.073974]
     ]
    ]
   }
  },
  {
   "ticket": "260680153",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:25:17",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "2076 PRESSLEY BOTTOM RD",
   "work_type": "Plant trees and shrubs",
   "done_for": "Homeowner",
   "excavator": "Homeowner",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 3,
   "remarks": "DIG AREA SETS BACK APPROX 30 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.46463, 35.072175],
      [-80.463814, 35.072132],
      [-80.463839, 35.071789],
      [-80.464659, 35.071833],
      [-80.46463, 35.072175]
     ]
    ]
   }
  },
  {
   "ticket": "260401626",
   "revision": 1,
   "type": "UPDT",
   "taken": "2026-03-09T07:30:41",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "180 TROTWOOD CT",
   "work_type": "Bore and place conduit",
   "done_for": "Other communications company",
   "excavator": "Foothill Boring Inc",
   "blasting": "N",
   "boring": "Y",
   "depth_ft": 8,
   "remarks": "MARK LEFT SIDE OF ROAD FOR APPROX 250 FT. UPDATE: WORK CONTINUING, MARKS FADED",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.494958, 35.087209],
      [-80.495794, 35.087204],
      [-80.495795, 35.087292],
      [-80.494959, 35.087297],
      [-80.494958, 35.087209]
     ]
    ]
   }
  },
  {
   "ticket": "260680173",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:33:08",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "3609 LOVE GROVE RD",
   "work_type": "Install in-ground pool",
   "done_for": "Homeowner",
   "excavator": "Blue Heron Pools LLC",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 9,
   "remarks": "DIG AREA SETS BACK APPROX 15 FT FROM ROAD, LEFT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.48216, 35.073365],
      [-80.482118, 35.073618],
      [-80.482664, 35.073678],
      [-80.482705, 35.073427],
      [-80.48216, 35.073365]
     ]
    ]
   }
  },
  {
   "ticket": "260680189",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:34:53",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "3097 LOVE GROVE RD",
   "work_type": "Install in-ground pool",
   "done_for": "Homeowner",
   "excavator": "Blue Heron Pools LLC",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 9,
   "remarks": "DIG AREA SETS BACK APPROX 290 FT FROM ROAD, LEFT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.484403, 35.066547],
      [-80.48428, 35.067149],
      [-80.485117, 35.067266],
      [-80.48524, 35.066663],
      [-80.484403, 35.066547]
     ]
    ]
   }
  },
  {
   "ticket": "260680200",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:35:08",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "UNIONVILLE",
   "address": "3906 LOVE GROVE RD",
   "work_type": "Clear and grade home site",
   "done_for": "Homeowner",
   "excavator": "Eastwind Home Builders",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 6,
   "remarks": "DIG AREA SETS BACK APPROX 60 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.48116, 35.0774],
      [-80.481125, 35.077747],
      [-80.48067, 35.077717],
      [-80.480705, 35.077369],
      [-80.48116, 35.0774]
     ]
    ]
   }
  },
  {
   "ticket": "260680216",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:36:56",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",
   "place": "FAIRVIEW",
   "address": "5232 LOVE GROVE RD",
   "work_type": "Install fence",
   "done_for": "Homeowner",
   "excavator": "Stallworth Fence & Rail",
   "blasting": "N",
   "boring": "N",
   "depth_ft": 3,
   "remarks": "DIG AREA SETS BACK APPROX 290 FT FROM ROAD, RIGHT SIDE. MARK FLAGGED AREA",
   "digsite": {
    "type": "Polygon",
    "coordinates": [
     [
      [-80.481792, 35.095686],
      [-80.481073, 35.096366],
      [-80.481917, 35.096235],
      [-80.480947, 35.095814],
      [-80.481792, 35.095686]
     ]
    ]
   }
  },
  {
   "ticket": "260680226",
   "revision": 0,
   "type": "NORM",
   "taken": "2026-03-09T07:46:15",
   "respond_by": "2026-03-12T23:59",
   "county": "UNION",

… (the rest is in the original file)
```

## RCC\_facilities\_20260302.gpkg

[Open the file](inputs/RCC_facilities_20260302.gpkg) · map data, 164 KB

**Table: fiber\_lines** (506 rows)

| fid | geom | FAC\_ID | CLASS | PLACE | STATUS | ACC | FIBERS | INSTALL\_DT | WO\_NO | ROAD | OWNER\_NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | BB-00201 | BB | UG | IS | A | 288 | 2017-01-14 | WO-17-1885 | Harkey Mill Rd |   |
| 2 | (binary) | BB-00202 | BB | UG | IS | A | 144 | 2016-10-21 | WO-16-2079 | Harkey Mill Rd |   |
| 3 | (binary) | BB-00204 | BB | UG | IS | A | 288 | 2019-10-21 | WO-19-0773 | Harkey Mill Rd |   |
| 4 | (binary) | BB-00205 | BB | UG | IS | A | 288 | 2017-06-17 | WO-17-0254 | Harkey Mill Rd |   |
| 5 | (binary) | BB-00206 | BB | UG | IS | A | 144 | 2018-08-02 | WO-18-0190 | Harkey Mill Rd |   |
| 6 | (binary) | BB-00207 | BB | UG | IS | A | 288 | 2017-06-26 | WO-17-0423 | Harkey Mill Rd |   |
| 7 | (binary) | BB-00208 | BB | UG | IS | A | 144 | 2019-07-28 | WO-19-0635 | Harkey Mill Rd |   |
| 8 | (binary) | BB-00211 | BB | UG | IS | A | 288 | 2016-11-17 | WO-16-2029 | Harkey Mill Rd |   |
| 9 | (binary) | BB-00212 | BB | UG | IS | A | 288 | 2020-06-30 | WO-20-0671 | Harkey Mill Rd |   |
| 10 | (binary) | BB-00213 | BB | UG | IS | A | 288 | 2016-04-06 | WO-16-2454 | Harkey Mill Rd |   |
| 11 | (binary) | BB-00215 | BB | UG | IS | A | 288 | 2019-12-03 | WO-19-1328 | Harkey Mill Rd |   |
| 12 | (binary) | BB-00216 | BB | UG | IS | A | 288 | 2019-09-24 | WO-19-2532 | Harkey Mill Rd |   |
| 13 | (binary) | BB-00217 | BB | UG | IS | A | 288 | 2018-07-09 | WO-18-1545 | Harkey Mill Rd |   |
| 14 | (binary) | BB-00218 | BB | UG | IS | A | 144 | 2018-10-18 | WO-18-1439 | Harkey Mill Rd |   |
| 15 | (binary) | BB-00219 | BB | UG | IS | A | 144 | 2020-12-10 | WO-20-0207 | Harkey Mill Rd |   |

… (491 more rows in the original file)

**Table: structures** (363 rows)

| fid | geom | FAC\_ID | TYPE | STATUS | ACC | INSTALL\_DT | WO\_NO | ROAD |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | VT-00412 | VT | IS | A | 2021-09-15 | WO-21-1953 | Harkey Mill Rd |
| 2 | (binary) | VT-00414 | VT | IS | A | 2021-02-09 | WO-21-1374 | Harkey Mill Rd |
| 3 | (binary) | VT-00416 | VT | IS | A | 2020-07-01 | WO-20-0720 | Harkey Mill Rd |
| 4 | (binary) | VT-00418 | VT | IS | A | 2020-11-20 | WO-20-1130 | Harkey Mill Rd |
| 5 | (binary) | VT-00419 | VT | IS | A | 2020-07-21 | WO-20-1095 | Harkey Mill Rd |
| 6 | (binary) | VT-00420 | VT | IS | A | 2018-02-01 | WO-18-1251 | Harkey Mill Rd |
| 7 | (binary) | VT-00421 | VT | IS | A | 2016-03-22 | WO-16-1238 | Harkey Mill Rd |
| 8 | (binary) | VT-00424 | VT | IS | A | 2017-05-18 | WO-17-2595 | Harkey Mill Rd |
| 9 | (binary) | VT-00425 | VT | IS | A | 2016-01-10 | WO-16-0371 | Harkey Mill Rd |
| 10 | (binary) | VT-00428 | VT | IS | A | 2020-09-01 | WO-20-0874 | Harkey Mill Rd |
| 11 | (binary) | VT-00429 | VT | IS | A | 2021-06-09 | WO-21-0756 | Harkey Mill Rd |
| 12 | (binary) | VT-00431 | VT | IS | A | 2021-08-17 | WO-21-2239 | Harkey Mill Rd |
| 13 | (binary) | VT-00432 | VT | IS | A | 2019-02-03 | WO-19-2859 | Harkey Mill Rd |
| 14 | (binary) | VT-00433 | VT | IS | A | 2018-06-30 | WO-18-1375 | Harkey Mill Rd |
| 15 | (binary) | VT-00434 | VT | IS | A | 2018-06-17 | WO-18-2821 | Harkey Mill Rd |

… (348 more rows in the original file)

**Table: service\_area** (1 rows)

| fid | geom | NAME | REV\_DATE |
|---|---|---|---|
| 1 | (binary) | RCC service area | 2025-11-18 |
