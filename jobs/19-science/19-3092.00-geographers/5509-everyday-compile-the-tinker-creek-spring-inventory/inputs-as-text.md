# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## compilation\_standard\_rev4.docx

[Open the file](inputs/compilation_standard_rev4.docx) · Word document, 40 KB

Owyhee Headwaters Trust, Boise. Revision 4, March 2026. Maintained by Peggy Stone, Data Manager.

#### 1. What an inventory contains

An inventory lists every spring known or reasonably indicated inside one watershed, one row per spring, with the best position we have and what each source says about it. It also accounts for every source record, including those that did not become a site. Four sources are compiled: field visit forms, the photo interpretation log, springs digitized from USGS quads, and the older range water list for the unit.

#### 2. Coordinates

- Final positions are NAD83, UTM zone 11 north, in whole meters. We treat WGS84 and NAD83 as the same at this accuracy.

- Quad positions are NAD27 UTM. For the Tinker Butte and Coyote Rim quads, change to NAD83 UTM by subtracting 78 m from the easting and adding 201 m to the northing. These office constants are good to a few meters across both quads. A NADCON transformation is also acceptable; say so if you use it.

- A 1981 list position is the center of the quarter-quarter section, worked out from the section polygons in the base file.

- The base file holds the watershed boundary, quad outlines and sections in longitude and latitude. A spring belongs in the inventory if its final position is inside the boundary.

#### 3. Which position to use

Use the highest source in this table that has the spring. Where there were two visits, use the latest.

| **LOC_SOURCE** | **Position**                              | **LOC_ACC_M**        |
|----------------|-------------------------------------------|----------------------|
| FIELD          | GPS position at the source, 2026 visit    | Accuracy on the form |
| PHOTO          | Photo log position                        | 6                    |
| MAP            | Digitized quad position                   | 12                   |
| MAP            | Position a crew read off the quad by hand | Accuracy on the form |
| PLSS           | Center of quarter-quarter                 | 285                  |

If a crew visited and found no spring, the GPS point is only the center of the search. Keep the position from the next source down.

#### 4. Matching records and setting status

- Field, photo and quad records within about 75 m of each other after conversion normally describe one spring. Names and field notes settle the closer and wider cases.

- A 1981 list record matches a spring in the same quarter-quarter. Those descriptions were often off by one quarter-quarter, so a matching name in the adjoining one is also a match.

- A spring with several openings that join in one channel is one site.

- A spring digitized from both quads along their shared edge is one site.

- A photo record of L confidence that no other source supports is not a site. List it as HELD.

- A visited feature that the crew reports is not a spring is not a site. List it as NOTSPR, along with reservoirs and wells from the range water list, whatever their location.

STATUS takes the latest field visit first. FLOW is any water at the source, flowing or ponded. DRY is a spring located without water. NOTF is a visit that found no spring; the site stays in the inventory. Sites never visited are PHOTO if the imagery shows them at H or M confidence, and UNVER if only the quad or the 1981 list has them. All codes are on the CODES sheet of the template.

#### 5. SITES sheet

Fill the columns in this order. Examples are from the 2025 Willow Creek inventory.

| **Field**    | **Format**     | **What to enter**                                                                                                                                                                    | **Example**                 |
|--------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| SITE_ID      | text           | Watershed prefix (TK for Tinker Creek) and three digits from 001. Number from north to south by final NORTHING.                                                                      | WC-014                      |
| SITE_NAME    | text           | Name on the USGS quad. If the quad gives none, the name on the 1981 list; if none there, the crew's working name. Otherwise UNNAMED. Write names out in full, capital first letters. | Cedar Draw Spring           |
| ALT_NAMES    | text           | Other names or spellings found in the sources, separated by semicolons.                                                                                                              | Ceder Spr                   |
| EASTING      | m, whole       | NAD83 UTM zone 11 north.                                                                                                                                                             | 512340                      |
| NORTHING     | m, whole       | NAD83 UTM zone 11 north.                                                                                                                                                             | 4781256                     |
| LAT          | dd, 5 places   | Decimal degrees, from the final UTM position.                                                                                                                                        | 43.18397                    |
| LON          | dd, 5 places   | Decimal degrees, west negative.                                                                                                                                                      | -116.84815                  |
| LOC_SOURCE   | code           | Source of the final position. See section 3.                                                                                                                                         | FIELD                       |
| LOC_ACC_M    | m, whole       | Horizontal accuracy of that source. See section 3.                                                                                                                                   | 4                           |
| ELEV_M       | m, whole       | DEM elevation from the photo log (largest patch if several). If none, quad elevation changed from feet. If neither, leave blank.                                                     | 1342                        |
| SECTION      | text           | Township, range and section of the final position.                                                                                                                                   | T03S R04W Sec 8             |
| QUAD         | text           | Quad the final position falls on. Give both names for a spring on the neatline.                                                                                                      | Hart Ridge                  |
| STATUS       | code           | See section 4.                                                                                                                                                                       | FLOW                        |
| LAST_VISIT   | date           | Most recent field visit. Blank if never visited.                                                                                                                                     | 2025-06-18                  |
| SPRING_TYPE  | text           | As recorded by the crew.                                                                                                                                                             | Rheocrene                   |
| DISCH_LPS    | L/s, 3 places  | Discharge at the latest visit. Volumetric: container volume over mean fill time. Enter 0.000 for dry sites and for water with no measurable flow.                                    | 0.205                       |
| DISCH_METHOD | code           | V, E or N.                                                                                                                                                                           | V                           |
| SPC_US       | uS/cm          | Specific conductance, latest visit.                                                                                                                                                  | 297                         |
| TEMP_C       | deg C, 1 place | Water temperature, latest visit.                                                                                                                                                     | 12.4                        |
| PH           | 1 place        | Latest visit.                                                                                                                                                                        | 7.3                         |
| HIST_LPS     | L/s, 3 places  | Flow on the 1981 list, changed from gallons per minute.                                                                                                                              | 0.284                       |
| DEVELOPED    | code           | Y, N or U. Take the field form first. If not visited, Y where the photo log, the quad symbol or the 1981 list shows a structure, otherwise U.                                        | Y                           |
| DEVEL_DESC   | text           | Structures, in plain words, with the source and year if not from a 2026 visit.                                                                                                       | Headbox, trough (1981 list) |
| CONDITION    | code           | Riparian condition from the latest visit.                                                                                                                                            | FAR                         |
| GREEN_M2     | m2, whole      | Green vegetation area on the 2023 imagery, all patches at the site added together.                                                                                                   | 1150                        |
| FIELD_REC    | text           | Field form number or numbers.                                                                                                                                                        | F25-08                      |
| PHOTO_REC    | text           | Photo log number or numbers.                                                                                                                                                         | P012                        |
| MAP_REC      | text           | Quad record number or numbers.                                                                                                                                                       | HR-09                       |
| LIST_REC     | text           | 1981 list number.                                                                                                                                                                    | RW-052                      |
| N_SOURCES    | 1 to 4         | How many of the four sources record the spring. A visit that found no spring does not count.                                                                                         | 4                           |
| REMARKS      | text           | Anything a later user needs to know about the match, the position or the visit, including readings from an earlier visit the same season.                                            |                             |

Leave a field blank when no source gives a value. For NOTF sites leave type, discharge, condition and water quality blank and set DEVELOPED from the other sources, or U.

#### 6. SOURCE_RECORDS sheet

One row for every record in every source, in source order. GPS waypoints that are not cited on a form (camp, gates and so on) are not source records. Records with a disposition other than SITE have no SITE_ID.

| **Field**      | **What to enter**                          |
|----------------|--------------------------------------------|
| SOURCE         | FIELD, PHOTO, MAP or LIST81                |
| REC_ID         | Record number in the source                |
| NAME_IN_SOURCE | Name as the source gives it, blank if none |
| ORIG_LOCATION  | Position exactly as the source gives it    |
| ORIG_CRS       | Datum and grid, or PLSS                    |
| E_NAD83        | Converted easting, whole meters            |
| N_NAD83        | Converted northing, whole meters           |
| DISPOSITION    | SITE, OUT, NOTSPR or HELD                  |
| SITE_ID        | Site it belongs to, if DISPOSITION is SITE |
| NOTE           | Reason for anything not obvious            |

#### 7. GeoJSON file

One point per row of SITES, longitude and latitude (RFC 7946), with the SITES fields as properties under the same names. Use null for blanks. Dates as YYYY-MM-DD.

## crew1\_waypoints.gpx

[Open the file](inputs/crew1_waypoints.gpx) · GPX file, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="GPSMAP 66i" xmlns="http://www.topografix.com/GPX/1/1">
  <metadata><name>Tinker Creek Crew 1 June 2026</name></metadata>
  <wpt lat="43.109404" lon="-116.660290"><ele>1130.8</ele><time>2026-06-09T13:01:48Z</time><name>GATE CATTLEGD</name><sym>Flag, Blue</sym></wpt>
  <wpt lat="43.111952" lon="-116.669372"><ele>1104.3</ele><time>2026-06-09T13:07:35Z</time><name>TRUCK 1</name><sym>Flag, Blue</sym></wpt>
  <wpt lat="43.056397" lon="-116.684453"><ele>1526.2</ele><time>2026-06-09T15:40:58Z</time><name>TC0609-1</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.091104" lon="-116.679971"><ele>1226.6</ele><time>2026-06-09T19:15:54Z</time><name>TC0609-2</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.072351" lon="-116.676709"><ele>1438.3</ele><time>2026-06-09T20:39:42Z</time><name>TURNAROUND</name><sym>Flag, Blue</sym></wpt>
  <wpt lat="43.064748" lon="-116.686208"><ele>1476.3</ele><time>2026-06-09T22:05:21Z</time><name>TC0609-3</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.083296" lon="-116.662400"><ele>1322.4</ele><time>2026-06-10T01:12:09Z</time><name>CAMP</name><sym>Flag, Blue</sym></wpt>
  <wpt lat="43.062158" lon="-116.638596"><ele>1478.8</ele><time>2026-06-10T14:50:24Z</time><name>TC0610-1</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.061504" lon="-116.640579"><ele>1493.1</ele><time>2026-06-10T16:10:55Z</time><name>TC0610-2</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.050044" lon="-116.647186"><ele>1603.0</ele><time>2026-06-10T20:20:41Z</time><name>TC0610-3</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.090289" lon="-116.652164"><ele>1274.9</ele><time>2026-06-10T21:17:21Z</time><name>WATER GAP</name><sym>Flag, Blue</sym></wpt>
  <wpt lat="43.058869" lon="-116.667001"><ele>1579.2</ele><time>2026-06-11T15:05:26Z</time><name>TC0611-1</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.103243" lon="-116.678710"><ele>1163.5</ele><time>2026-06-11T18:30:39Z</time><name>TC0611-2</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.102012" lon="-116.664196"><ele>1207.0</ele><time>2026-06-11T21:10:37Z</time><name>TC0611-3</name><sym>Drinking Water</sym></wpt>
  <wpt lat="43.117215" lon="-116.643219"><ele>983.6</ele><time>2026-06-11T23:00:20Z</time><name>TC0611-4</name><sym>Drinking Water</sym></wpt>
</gpx>
```

## field\_forms\_2026.pdf

[Open the file](inputs/field_forms_2026.pdf) · PDF, 30 KB

```
--- page 1 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-01
DATE
06/09/2026
TIME (MDT)
09:40
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0609-1
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
4
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
10 L
FILL TIME 1 (s)
31.2
FILL TIME 2 (s)
30.6
FILL TIME 3 (s)
31.5
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
312
WATER TEMP (C)
11.4
pH
7.4
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Spring box, 1 in. pipe, steel trough
NOTES
Timed at trough inlet, float valve tied open. Trampling around box on downhill side. Name
board on gate reads Coffeepot.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-02
DATE
06/09/2026
TIME (MDT)
13:15
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0609-2
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
3
ELEVATION
see GPX
WATER AT SOURCE
Ponded, no outflow
SPRING TYPE
Limnocrene
DISCHARGE METHOD
Not measured: no measurable flow
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
486
WATER TEMP (C)
15.8
pH
7.9
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Excavated pond, fence (down on N side)
NOTES
Pool about 6 x 9 m, 0.4 m deep. Rye Patch Spring on quad. Wet margin but nothing leaving
the pool.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 2 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-03
DATE
06/09/2026
TIME (MDT)
16:05
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0609-3
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
5
ELEVATION
see GPX
WATER AT SOURCE
Ponded, no outflow
SPRING TYPE
Helocrene
DISCHARGE METHOD
Not measured: no measurable flow
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
402
WATER TEMP (C)
13.6
pH
7.6
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Sedge and cattail bench, saturated across about 40 m. Not shown on quad. Crew calling it
Cattail Bench Spring.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-04
DATE
06/10/2026
TIME (MDT)
08:50
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0610-1
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
4
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
10 L
FILL TIME 1 (s)
18.4
FILL TIME 2 (s)
18.9
FILL TIME 3 (s)
18.5
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
274
WATER TEMP (C)
10.2
pH
7.2
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Headbox, buried pipe, 2 troughs
NOTES
Lower of the two Basque springs. Timed at overflow pipe with both troughs full.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 3 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-05
DATE
06/10/2026
TIME (MDT)
10:10
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0610-2
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
3
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Volumetric
CONTAINER
10 L
FILL TIME 1 (s)
42.7
FILL TIME 2 (s)
41.9
FILL TIME 3 (s)
43.2
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
268
WATER TEMP (C)
9.8
pH
7.2
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Upper Basque Spring. Separate source from lower one, own channel, dry ground between the
two. Willow in good shape.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-06
DATE
06/10/2026
TIME (MDT)
14:20
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0610-3
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
5
ELEVATION
see GPX
WATER AT SOURCE
Dry
SPRING TYPE
Helocrene
DISCHARGE METHOD
Not measured: dry
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
--
WATER TEMP (C)
--
pH
--
RIPARIAN CONDITION (PFC / FAR / NF)
NF
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Alkali Spring. White crust and dead rush over about 15 m, soil dry at 30 cm. No water, no
green-up.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 4 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-07
DATE
06/11/2026
TIME (MDT)
09:05
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0611-1
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
3
ELEVATION
see GPX
WATER AT SOURCE
No spring found
SPRING TYPE
--
DISCHARGE METHOD
Not measured: n/a
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
--
WATER TEMP (C)
--
pH
--
RIPARIAN CONDITION (PFC / FAR / NF)
--
DEVELOPED (Y/N)
--
DEVELOPMENT DESCRIPTION
--
NOTES
Searched 100 m radius around quad symbol, both sides of draw. Sagebrush and cheatgrass, no
seep, crust, channel or riparian plants. Waypoint is center of search, not a spring.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-08
DATE
06/11/2026
TIME (MDT)
12:30
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0611-2
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
4
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Visual estimate
CONTAINER
FILL TIME 1 (s)
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
0.01
SPEC. CONDUCTANCE (uS/cm at 25C)
355
WATER TEMP (C)
12.9
pH
7.5
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Seep line at base of rhyolite. Too spread out to catch. Unnamed on quad; crew calling it
Slickrock Seep.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 5 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-09
DATE
06/11/2026
TIME (MDT)
15:10
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0611-3
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
4
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
10 L
FILL TIME 1 (s)
88.0
FILL TIME 2 (s)
90.5
FILL TIME 3 (s)
89.2
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
431
WATER TEMP (C)
14.1
pH
7.7
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Headbox, trough
NOTES
Shearing Corral Spring. Weak flow for June. Worth another look late season.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-10
DATE
06/11/2026
TIME (MDT)
17:00
CREW
L. Li / H. Matthews
QUAD
Tinker Butte
GPS WAYPOINT
TC0611-4
EASTING
see GPX
NORTHING
see GPX
DATUM / GRID
ACCURACY (+/- m)
5
ELEVATION
see GPX
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Visual estimate
CONTAINER
FILL TIME 1 (s)
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
0.05
SPEC. CONDUCTANCE (uS/cm at 25C)
390
WATER TEMP (C)
13.0
pH
7.6
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Stopped on way out to the road. Shown on quad, no name. Looks to be over the divide,
please check against boundary.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 6 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-11
DATE
06/23/2026
TIME (MDT)
09:20
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
530611
NORTHING
4770003
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
4
ELEVATION
1293 m
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
22.6
FILL TIME 2 (s)
23.1
FILL TIME 3 (s)
22.4
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
338
WATER TEMP (C)
11.9
pH
7.5
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Spring box, plastic trough
NOTES
Unnamed on quad. Two old cedar posts at box, we put it down as Two Posts Spring. Trough
cracked, leaking at N end.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-12
DATE
06/23/2026
TIME (MDT)
12:45
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
531697
NORTHING
4769443
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1383 m
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
9.8
FILL TIME 2 (s)
10.1
FILL TIME 3 (s)
9.9
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
295
WATER TEMP (C)
10.7
pH
7.3
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Chokecherry Spring. Best flow of the trip. Nothing left of any trough.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 7 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-13
DATE
06/23/2026
TIME (MDT)
15:50
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
531213
NORTHING
4771618
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
4
ELEVATION
1175 m
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
41.5
FILL TIME 2 (s)
40.2
FILL TIME 3 (s)
41.0
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
367
WATER TEMP (C)
13.2
pH
7.6
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Unnamed on quad. Cattle trail crosses just below source.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-14
DATE
06/23/2026
TIME (MDT)
17:30
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
532835
NORTHING
4772036
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
4
ELEVATION
1176 m
WATER AT SOURCE
Flowing
SPRING TYPE
--
DISCHARGE METHOD
Visual estimate
CONTAINER
FILL TIME 1 (s)
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
0.02
SPEC. CONDUCTANCE (uS/cm at 25C)
310
WATER TEMP (C)
19.5
pH
7.8
RIPARIAN CONDITION (PFC / FAR / NF)
--
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Stock pipeline, split coupling
NOTES
NOT A SPRING. Green strip on the photo is a leaking coupling on the poly line to the Flat
trough. Told permittee.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 8 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-15
DATE
06/24/2026
TIME (MDT)
08:40
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
533766
NORTHING
4766704
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
4
ELEVATION
1589 m
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
14.2
FILL TIME 2 (s)
14.6
FILL TIME 3 (s)
14.3
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
251
WATER TEMP (C)
9.1
pH
7.1
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Mahogany Spring. Two openings about 60 m apart on same contact, joining in one channel.
Recorded as one spring, GPS at main (SW) opening, flow timed below where they join.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-16
DATE
06/24/2026
TIME (MDT)
11:30
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
532798
NORTHING
4767497
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1528 m
WATER AT SOURCE
Flowing
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
30.8
FILL TIME 2 (s)
31.6
FILL TIME 3 (s)
31.2
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
288
WATER TEMP (C)
10.5
pH
7.3
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Headbox, pipe, trough (trough now dry, pipe broken)
NOTES
Magpie Spring. Source is about 130 m SSE of the quad symbol, which falls on a dry slope.
Looked around the symbol, nothing there. Same spring, quad just has it in the wrong place.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 9 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-17
DATE
06/24/2026
TIME (MDT)
14:55
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
531928
NORTHING
4768157
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1462 m
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Volumetric
CONTAINER
1 gal
FILL TIME 1 (s)
55.3
FILL TIME 2 (s)
56.9
FILL TIME 3 (s)
56.1
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
322
WATER TEMP (C)
12.3
pH
7.4
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Not on quad, no local name. Found from the photo log. Aspen clump.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-18
DATE
06/25/2026
TIME (MDT)
09:30
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
531460
NORTHING
4766179
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1632 m
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Visual estimate
CONTAINER
FILL TIME 1 (s)
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
0.03
SPEC. CONDUCTANCE (uS/cm at 25C)
240
WATER TEMP (C)
9.4
pH
7.0
RIPARIAN CONDITION (PFC / FAR / NF)
NF
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Headbox (silted in), trough
NOTES
Dobbin Spring. Source pugged up, flow spread through hoof prints so could not time it.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 10 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-19
DATE
06/25/2026
TIME (MDT)
12:20
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
534467
NORTHING
4768567
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1447 m
WATER AT SOURCE
Dry
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Not measured: dry
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
--
WATER TEMP (C)
--
pH
--
RIPARIAN CONDITION (PFC / FAR / NF)
NF
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Collapsed headbox, trough on its side
NOTES
Sage Hen Spring. Headbox located but bone dry, old channel filled with litter.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-20
DATE
09/15/2026
TIME (MDT)
10:40
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
none, see notes
EASTING
532460
NORTHING
4771770
DATUM / GRID
NAD27 UTM11
ACCURACY (+/- m)
25
ELEVATION
3860 ft (map)
WATER AT SOURCE
Flowing
SPRING TYPE
Hillslope
DISCHARGE METHOD
Visual estimate
CONTAINER
FILL TIME 1 (s)
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
0.02
SPEC. CONDUCTANCE (uS/cm at 25C)
348
WATER TEMP (C)
12.6
pH
7.5
RIPARIAN CONDITION (PFC / FAR / NF)
PFC
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
GPS batteries dead, spare set in truck. Position read off Coyote Rim quad with grid
reader, NAD27 grid, about 25 m either way. Elevation 3,860 ft from contours. Under closed
juniper, would not show on a photo. Not on quad. Crew calling it Pole Corral Seep.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number

--- page 11 of 11 ---
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-21
DATE
09/15/2026
TIME (MDT)
14:10
CREW
J. Vargas / M. Padilla
QUAD
Coyote Rim
GPS WAYPOINT
EASTING
532515
NORTHING
4772857
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
3
ELEVATION
1124 m
WATER AT SOURCE
Dry
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Not measured: dry
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
--
WATER TEMP (C)
--
pH
--
RIPARIAN CONDITION (PFC / FAR / NF)
NF
DEVELOPED (Y/N)
N
DEVELOPMENT DESCRIPTION
--
NOTES
Unnamed on quad. Small cut channel with dead rush at the head, no water.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
SPRING VISIT FORM
Owyhee Headwaters Trust  |  Tinker Creek Watershed  |  Form SV-2
F26-22
DATE
09/16/2026
TIME (MDT)
09:15
CREW
J. Vargas / M. Padilla
QUAD
Tinker Butte
GPS WAYPOINT
EASTING
527331
NORTHING
4772199
DATUM / GRID
NAD83 UTM11
ACCURACY (+/- m)
6
ELEVATION
1205 m
WATER AT SOURCE
Dry
SPRING TYPE
Rheocrene
DISCHARGE METHOD
Not measured: dry
FILL TIME 2 (s)
FILL TIME 3 (s)
ESTIMATE (L/s)
SPEC. CONDUCTANCE (uS/cm at 25C)
--
WATER TEMP (C)
--
pH
--
RIPARIAN CONDITION (PFC / FAR / NF)
FAR
DEVELOPED (Y/N)
Y
DEVELOPMENT DESCRIPTION
Headbox, trough (empty)
NOTES
Shearing Corral Spring, second visit this season. Headbox dry, mud only, no standing
water.
PFC proper functioning condition   FAR functional at risk   NF nonfunctional
Photos filed by form number
```

## photo\_interpretation\_log\_2023.csv

[Open the file](inputs/photo_interpretation_log_2023.csv) · CSV table, 4 KB

| PHOTO\_ID | TILE | IMG\_DATE | EASTING | NORTHING | GREEN\_M2 | WOODY\_PCT | OPEN\_WATER | TROUGH\_VIS | CONF | DEM\_ELEV\_M | INTERP | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P001 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 528493 | 4774446 | 590 | 0 | N | N | M | 966.0 | EA |   |
| P002 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 529022 | 4773889 | 760 | 5 | N | N | H | 983.3 | EA |   |
| P003 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 526143 | 4772332 | 410 | 5 | N | N | M | 1163.9 | EA | Narrow band below outcrop |
| P004 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 528667 | 4772450 | 620 | 0 | N | N | M | 1140.9 | EA |   |
| P005 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 526042 | 4770985 | 1960 | 0 | Y | N | H | 1228.7 | EA | Open pool |
| P006 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 527328 | 4772204 | 640 | 0 | N | Y | M | 1207.8 | EA |   |
| P007 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 527425 | 4770684 | 1360 | 0 | Y | N | H | 1291.2 | EA | Wet meadow |
| P008 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 529071 | 4769498 | 1680 | 20 | N | N | H | 1324.0 | EA |   |
| P009 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 525561 | 4768053 | 3840 | 0 | Y | N | H | 1470.7 | EA | Broad wet bench |
| P010 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 527865 | 4769065 | 530 | 0 | N | N | M | 1414.7 | EA |   |
| P011 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 528600 | 4768299 | 1830 | 15 | N | Y | H | 1461.0 | EA | Two troughs |
| P012 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 529429 | 4767792 | 2280 | 25 | N | Y | H | 1473.6 | EA |   |
| P013 | m\_4311659\_ne\_11\_060\_20230712 | 2023-07-12 | 530182 | 4768228 | 1390 | 35 | N | N | H | 1404.6 | EA | Head of green channel |
| P014 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 525703 | 4767136 | 1450 | 10 | N | Y | H | 1523.5 | EA | Trough and trail convergence |
| P015 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 527296 | 4766990 | 150 | 5 | N | N | L | 1598.0 | EA | Possibly shrubs only |
| P016 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 527720 | 4766911 | 720 | 0 | N | Y | H | 1604.3 | EA | Trough with vehicle track |
| P017 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 529266 | 4767698 | 1120 | 60 | N | N | H | 1490.0 | EA | Separate patch upslope of larger one |
| P018 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 528797 | 4765608 | 1740 | 65 | N | N | H | 1645.7 | EA | Aspen stand |
| P019 | m\_4311659\_se\_11\_060\_20230712 | 2023-07-12 | 529692 | 4765193 | 820 | 45 | N | N | M | 1647.1 | EA |   |
| P020 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 531220 | 4771612 | 930 | 10 | N | N | H | 1179.0 | EA |   |
| P021 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 531466 | 4771043 | 210 | 0 | N | N | L | 1247.5 | EA | Slight green, north aspect |
| P022 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 532844 | 4772038 | 390 | 0 | N | N | M | 1176.5 | EA | Straight green strip, no channel above |
| P023 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 532849 | 4770786 | 1110 | 20 | N | N | H | 1297.6 | EA |   |
| P024 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 533394 | 4771725 | 890 | 5 | N | N | H | 1198.5 | EA |   |
| P025 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 534173 | 4771122 | 1510 | 40 | N | N | H | 1220.1 | EA |   |
| P026 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 530600 | 4769999 | 780 | 0 | N | N | M | 1298.2 | EA |   |
| P027 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 531246 | 4770361 | 970 | 0 | N | N | H | 1301.5 | EA |   |
| P028 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 531703 | 4769440 | 3150 | 55 | N | N | H | 1379.8 | EA | Green ribbon continues about 200 m down channel |
| P029 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 534412 | 4770165 | 480 | 0 | N | N | M | 1303.6 | EA | Faint, but channel starts here |
| P030 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 534953 | 4770626 | 2060 | 10 | Y | N | H | 1230.0 | EA | Small open water |
| P031 | m\_4311660\_ne\_11\_060\_20230714 | 2023-07-14 | 536402 | 4770400 | 180 | 0 | N | N | L | 1238.2 | EA | Dark tone, could be shadow |
| P032 | m\_4311660\_nw\_11\_060\_20230714 | 2023-07-14 | 531937 | 4768157 | 1290 | 70 | N | N | H | 1459.0 | EA | Aspen |
| P033 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 530463 | 4766817 | 1240 | 30 | N | N | H | 1551.9 | EA | At tile edge, seen on both images, logged once |
| P034 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 532796 | 4767492 | 1070 | 15 | N | N | H | 1530.4 | EA |   |
| P035 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 533510 | 4767638 | 350 | 0 | N | N | M | 1518.9 | EA |   |
| P036 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 533771 | 4766702 | 1340 | 30 | N | N | H | 1582.8 | EA |   |
| P037 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 533808 | 4766746 | 560 | 15 | N | N | H | 1577.9 | EA | Second patch, same slope break |
| P038 | m\_4311660\_sw\_11\_060\_20230714 | 2023-07-14 | 531453 | 4766184 | 860 | 5 | N | N | M | 1634.4 | EA | Bare ground around green core |

## quad\_springs\_digitized.xlsx

[Open the file](inputs/quad_springs_digitized.xlsx) · Excel workbook, 8 KB

**Sheet: Springs**

| MAP\_ID | QUAD | NAME\_ON\_MAP | SYMBOL | E\_NAD27 | N\_NAD27 | ELEV\_FT | DIG\_BY | DIG\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|
| TB-01 | Tinker Butte |   | Spring | 529117 | 4773677 | 3220 | ET | 2026-03-10 |   |
| TB-02 | Tinker Butte | Willow Spring | Spring | 525574 | 4771265 | 3860 | ET | 2026-03-10 |   |
| TB-03 | Tinker Butte |   | Spring | 526242 | 4772125 | 3820 | ET | 2026-03-10 |   |
| TB-04 | Tinker Butte | Shearing Corral Spring | Spring | 527410 | 4771995 | 3960 | ET | 2026-03-10 |   |
| TB-05 | Tinker Butte |   | Spring | 526060 | 4769670 | 4360 | ET | 2026-03-10 |   |
| TB-06 | Tinker Butte | Rye Patch Spring | Spring | 526131 | 4770800 | 4040 | ET | 2026-03-10 |   |
| TB-07 | Tinker Butte |   | Spring | 527945 | 4768869 | 4640 | ET | 2026-03-10 |   |
| TB-08 | Tinker Butte | Cold Spring | Spring | 529163 | 4769293 | 4340 | ET | 2026-03-10 |   |
| TB-09 | Tinker Butte | Coffeepot Spring | Spring, with water tank | 525770 | 4766937 | 5000 | ET | 2026-03-10 |   |
| TB-10 | Tinker Butte |   | Spring | 527198 | 4767226 | 5160 | ET | 2026-03-10 |   |
| TB-11 | Tinker Butte | Antelope Spring | Spring | 527812 | 4766733 | 5260 | ET | 2026-03-10 |   |
| TB-12 | Tinker Butte | Line Camp Spring | Spring, with water tank | 528680 | 4768089 | 4800 | ET | 2026-03-10 |   |
| TB-13 | Tinker Butte | Alkali Spring | Spring | 528793 | 4766219 | 5260 | ET | 2026-03-10 |   |
| TB-14 | Tinker Butte | Upper Basque Spring | Spring | 529361 | 4767507 | 4880 | ET | 2026-03-10 |   |
| TB-15 | Tinker Butte | Lower Basque Spring | Spring | 529508 | 4767588 | 4840 | ET | 2026-03-10 |   |
| TB-16 | Tinker Butte |   | Spring | 530259 | 4768025 | 4600 | ET | 2026-03-10 |   |
| TB-17 | Tinker Butte |   | Spring | 530545 | 4766612 | 5100 | ET | 2026-03-10 | On E neatline, only half of symbol shows |
| TB-18 | Tinker Butte | Soda Spring | Spring | 528215 | 4764216 | 5820 | ET | 2026-03-10 |   |
| CR-01 | Coyote Rim |   | Spring | 531306 | 4771424 | 3860 | ET | 2026-03-12 |   |
| CR-02 | Coyote Rim | Rattlesnake Spring | Spring | 531709 | 4772572 | 3580 | ET | 2026-03-12 |   |
| CR-03 | Coyote Rim |   | Spring | 532587 | 4772643 | 3680 | ET | 2026-03-12 |   |
| CR-04 | Coyote Rim |   | Spring | 533473 | 4771534 | 3920 | ET | 2026-03-12 |   |
| CR-05 | Coyote Rim |   | Spring | 530699 | 4769793 | 4260 | ET | 2026-03-12 |   |
| CR-06 | Coyote Rim | Badger Spring | Spring | 531324 | 4770158 | 4260 | ET | 2026-03-12 |   |
| CR-07 | Coyote Rim | Chokecherry Spring | Spring | 531790 | 4769227 | 4520 | ET | 2026-03-12 |   |
| CR-08 | Coyote Rim |   | Spring | 532292 | 4770712 | 4200 | ET | 2026-03-12 |   |
| CR-09 | Coyote Rim |   | Spring | 533415 | 4769160 | 4680 | ET | 2026-03-12 |   |
| CR-10 | Coyote Rim |   | Spring | 534260 | 4770920 | 4000 | ET | 2026-03-12 |   |
| CR-11 | Coyote Rim |   | Spring | 535030 | 4770426 | 4020 | ET | 2026-03-12 |   |
| CR-12 | Coyote Rim |   | Spring | 535335 | 4768786 | 4560 | ET | 2026-03-12 |   |
| CR-13 | Coyote Rim |   | Spring | 530539 | 4766607 | 5080 | ET | 2026-03-12 | On W neatline |
| CR-14 | Coyote Rim | Magpie Spring | Spring | 532817 | 4767406 | 4980 | ET | 2026-03-12 |   |
| CR-15 | Coyote Rim |   | Spring | 533597 | 4767410 | 4980 | ET | 2026-03-12 |   |
| CR-16 | Coyote Rim | Mahogany Spring | Spring | 533853 | 4766503 | 5200 | ET | 2026-03-12 |   |
| CR-17 | Coyote Rim | Sage Hen Spring | Spring | 534535 | 4768346 | 4760 | ET | 2026-03-12 |   |
| CR-18 | Coyote Rim | Dobbin Spring | Spring, with water tank | 531552 | 4765974 | 5360 | ET | 2026-03-12 |   |
| CR-19 | Coyote Rim |   | Spring | 532563 | 4765887 | 5480 | ET | 2026-03-12 |   |
| CR-20 | Coyote Rim |   | Spring | 530727 | 4763189 | 5900 | ET | 2026-03-12 |   |

**Sheet: Map info**

| Item | Tinker Butte | Coyote Rim |
|---|---|---|
| Series | USGS 7.5-minute, topographic | USGS 7.5-minute, topographic |
| Map scale | 1:24,000 | 1:24,000 |
| Edition | 1972, photoinspected 1979 | 1972, photoinspected 1979 |
| Compiled from | Aerial photographs taken 1969, field checked 1972 | Aerial photographs taken 1969, field checked 1972 |
| Contour interval | 40 feet | 40 feet |
| Horizontal datum | NAD27 | NAD27 |
| Vertical datum | NGVD 29 | NGVD 29 |
| Grid digitized from | UTM zone 11 north, 1000-meter blue ticks | UTM zone 11 north, 1000-meter blue ticks |
| West edge, NAD27 | 116 45 00 W | 116 37 30 W |
| East edge, NAD27 | 116 37 30 W | 116 30 00 W |
| South / north edge, NAD27 | 43 00 00 N / 43 07 30 N | 43 00 00 N / 43 07 30 N |
| How digitized | Symbol center, paper map on tablet, 4-point registration | Symbol center, paper map on tablet, 4-point registration |
| Registration RMS error | 4.1 m | 3.6 m |
| Elevations | Interpolated between contours to nearest 20 ft | Interpolated between contours to nearest 20 ft |

## range\_water\_list\_1981.pdf

[Open the file](inputs/range_water_list_1981.pdf) · PDF, 3 KB

```
TINKER CREEK GRAZING ASSOCIATION
RANGE WATER DEVELOPMENTS - TINKER CREEK UNIT
LISTED 1 SEPTEMBER 1981                                   SHEET 1 OF 1
ALL LOCATIONS BOISE MERIDIAN.  SUBDIVISION READ SMALL TO LARGE: "SE NW" IS
THE SE 1/4 OF THE NW 1/4 OF THE SECTION.  FLOW IS GPM AT TIME OF INSPECTION.
NO.    NAME                 TYPE TWP RGE SEC  SUBDIV YEAR  GPM   REMARKS
RW-104 SHEARING CORRAL SPR  SPR  4S  3W  2    SE SW  1938  4.0   HB, 1 TR
RW-105 HEADQUARTERS WELL    WEL  4S  3W  2    NW SE  1946  12.0  CSG 8 IN, 145 FT
RW-112 RYEPATCH SPR         SPR  4S  3W  10   NW SE  1952        EXC, FNC
RW-114 RYE PATCH RES        RES  4S  3W  10   SE NE  1953        EARTH DAM, 2.1 AC FT
RW-131 BASQUE RES           RES  4S  3W  13   SE SE  1962        EARTH DAM, 1.6 AC FT
RW-106 LINE CAMP SPR        SPR  4S  3W  24   SW NW  1947  6.0   HB, 2 TR
RW-110 BASQ SPR (LOWER)     SPR  4S  3W  24   NW SE  1949  9.5   HB, PL 300 FT, 2 TR
RW-121 COFFEE POT SPR       SPR  4S  3W  27   NE NW  1958  5.0   HB, 1 TR
RW-117 SODA SPR             SPR  4S  3W  35   SE SE  1956  1.5   HB, 1 TR
RW-125 RATTLESNAKE SPR      SPR  4S  2W  5    NW SW  1959  2.0   HB, 1 TR
RW-141 FLAT WELL            WEL  4S  2W  5    SE SW  1969  8.0   CSG 6 IN, 210 FT, PL TO TR
RW-120 LOWER FLAT RES       RES  4S  2W  9    NW NE  1957        EARTH DAM, 3.4 AC FT
RW-147 RIM RES              RES  4S  2W  15   NW SE  1974        EARTH DAM, 0.9 AC FT
RW-145 MUD FLAT SPR         SPR  4S  2W  16   NW SW  1972  1.0   EXC
RW-116 CHOKECHERRY SPR      SPR  4S  2W  17   NW SW  1955  7.0   1 TR
RW-138 JUNIPER TROUGH SPR   SPR  4S  2W  18   SE NW  1966  3.0   HB, 1 TR
RW-143 BADGER HOLE SPR      SPR  4S  2W  18   SE NE  1970  2.5   HB, 1 TR
RW-140 NORTH FORK SPR NO 1  SPR  4S  2W  19   SW NW  1968  3.5   HB, PL 150 FT, 1 TR
RW-132 SAGEHEN SPR          SPR  4S  2W  21   NE NE  1963  1.5   HB, 1 TR
RW-135 TWIN PIPE SPR        SPR  4S  2W  21   NW SE  1964  2.0   HB, 2 TR
RW-111 ARREGUI SPR          SPR  4S  2W  30   NE NE  1951  1.5   HB, 1 TR, NEEDS REPAIR
RW-127 DOBBINS SPR          SPR  4S  2W  30   NE SE  1961  2.0   HB, 1 TR
TYPE: SPR SPRING   RES RESERVOIR   WEL WELL
HB HEADBOX   TR TROUGH   PL PIPELINE   EXC EXCAVATED   FNC FENCED   CSG CASING
NAMES ARE THOSE IN USE BY MEMBERS.  LOCATIONS TO NEAREST 40 ACRES ONLY.
```

## spring\_inventory\_template.xlsx

[Open the file](inputs/spring_inventory_template.xlsx) · Excel workbook, 8 KB

**Sheet: SITES**

| SITE\_ID | SITE\_NAME | ALT\_NAMES | EASTING | NORTHING | LAT | LON | LOC\_SOURCE | LOC\_ACC\_M | ELEV\_M | SECTION | QUAD | STATUS | LAST\_VISIT | SPRING\_TYPE | DISCH\_LPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: SOURCE\_RECORDS**

| SOURCE | REC\_ID | NAME\_IN\_SOURCE | ORIG\_LOCATION | ORIG\_CRS | E\_NAD83 | N\_NAD83 | DISPOSITION | SITE\_ID | NOTE |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: CODES**

| FIELD | CODE | MEANING |
|---|---|---|
| LOC\_SOURCE | FIELD | GPS position from a 2026 visit |
| LOC\_SOURCE | PHOTO | Photo interpretation position, 2023 imagery |
| LOC\_SOURCE | MAP | Position from a USGS quad, digitized or read by hand |
| LOC\_SOURCE | PLSS | Center of the quarter-quarter section on the 1981 list |
| STATUS | FLOW | Visited; water present at the latest visit, flowing or ponded |
| STATUS | DRY | Visited; spring located, no water at the latest visit |
| STATUS | NOTF | Visited; no spring found at or near the recorded position |
| STATUS | PHOTO | Not visited; H or M confidence on the 2023 imagery |
| STATUS | UNVER | Not visited; known only from the quad, the 1981 list or both |
| DISCH\_METHOD | V | Volumetric, timed fills |
| DISCH\_METHOD | E | Visual estimate |
| DISCH\_METHOD | N | Nothing to measure: dry, or water without measurable flow |
| DEVELOPED | Y | Structure or excavation recorded |
| DEVELOPED | N | Visited, no development |
| DEVELOPED | U | Unknown |
| CONDITION | PFC | Proper functioning condition |
| CONDITION | FAR | Functional at risk |
| CONDITION | NF | Nonfunctional |
| SOURCE | FIELD | 2026 spring visit forms |
| SOURCE | PHOTO | 2023 photo interpretation log |
| SOURCE | MAP | Springs digitized from USGS quads |
| SOURCE | LIST81 | 1981 range water list |
| DISPOSITION | SITE | Matched to a site in SITES |
| DISPOSITION | OUT | Outside the watershed boundary |
| DISPOSITION | NOTSPR | Not a spring (pipeline leak, reservoir, well) |
| DISPOSITION | HELD | L confidence photo record with no support from another source |

## tinker\_creek\_base.geojson

[Open the file](inputs/tinker_creek_base.geojson) · map data, 22 KB

```
{"type":"FeatureCollection","name":"tinker_creek_base","features":[
{"type": "Feature", "properties": {"LAYER": "watershed", "NAME": "Tinker Creek"}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5420429, 43.0750429], [-116.5401852, 43.0789764], [-116.5414598, 43.0828589], [-116.5466878, 43.0861811], [-116.5506626, 43.0893947], [-116.5564816, 43.0919714], [-116.558681, 43.0953035], [-116.5622071, 43.0982717], [-116.5655174, 43.1013647], [-116.5694718, 43.1042608], [-116.5756858, 43.1058561], [-116.5818414, 43.1072062], [-116.5868119, 43.1093689], [-116.5923119, 43.1111335], [-116.5973566, 43.113729], [-116.603995, 43.1141459], [-116.6108826, 43.1132736], [-116.6172357, 43.1126352], [-116.6232842, 43.1113401], [-116.629241, 43.1121902], [-116.6356191, 43.1132226], [-116.642284, 43.1137532], [-116.6490258, 43.113666], [-116.655197, 43.1124359], [-116.6611413, 43.1108948], [-116.6682739, 43.1102006], [-116.6766162, 43.1098495], [-116.6840549, 43.1083603], [-116.6891566, 43.1053977], [-116.6925414, 43.1017384], [-116.6926093, 43.097157], [-116.6932713, 43.0931642], [-116.6931037, 43.0892609], [-116.6951374, 43.0859408], [-116.6955951, 43.0824321], [-116.6942512, 43.0788989], [-116.6908426, 43.0755417], [-116.6894667, 43.0724177], [-116.6896863, 43.0692306], [-116.6909647, 43.0657736], [-116.6917782, 43.0621186], [-116.6918705, 43.0583255], [-116.6889112, 43.0551464], [-116.6849921, 43.0522869], [-116.679924, 43.0499693], [-116.6757303, 43.0473361], [-116.6730468, 43.0436708], [-116.6682848, 43.0410358], [-116.6624981, 43.0391229], [-116.6560673, 43.0379207], [-116.6492562, 43.03748], [-116.6430808, 43.036349], [-116.6373965, 43.0335342], [-116.6308656, 43.03149], [-116.6237774, 43.0307547], [-116.6166858, 43.0314774], [-116.610068, 43.033266], [-116.6039526, 43.0352916], [-116.597881, 43.0368057], [-116.591836, 43.0382178], [-116.5863797, 43.0402158], [-116.5828448, 43.0436295], [-116.5801382, 43.0471151], [-116.5776816, 43.0503059], [-116.5747489, 43.0529743], [-116.5690303, 43.0544644], [-116.5628217, 43.0561345], [-116.5572705, 43.0583692], [-116.5533868, 43.061266], [-116.5496004, 43.064352], [-116.5474192, 43.0678037], [-116.5456422, 43.0713719], [-116.5420429, 43.0750429]]]}},
{"type": "Feature", "properties": {"LAYER": "quad", "NAME": "Tinker Butte"}, "geometry": {"type": "Polygon", "coordinates": [[[-116.7509504, 42.9998762], [-116.6259471, 42.9998772], [-116.625949, 43.1248758], [-116.7509523, 43.1248747], [-116.7509504, 42.9998762]]]}},
{"type": "Feature", "properties": {"LAYER": "quad", "NAME": "Coyote Rim"}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6259471, 42.9998772], [-116.5009438, 42.9998783], [-116.5009458, 43.1248768], [-116.625949, 43.1248758], [-116.6259471, 42.9998772]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "2W", "SEC": 31}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6324671, 43.1154153], [-116.6127167, 43.1153858], [-116.6127729, 43.1300234], [-116.6325187, 43.1298788], [-116.6324671, 43.1154153]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "2W", "SEC": 32}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6127167, 43.1153858], [-116.5929501, 43.1153922], [-116.593016, 43.1300191], [-116.6127729, 43.1300234], [-116.6127167, 43.1153858]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "2W", "SEC": 33}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5929501, 43.1153922], [-116.5731503, 43.1153951], [-116.5732997, 43.1299312], [-116.593016, 43.1300191], [-116.5929501, 43.1153922]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "2W", "SEC": 34}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5731503, 43.1153951], [-116.5534611, 43.1154874], [-116.5534979, 43.1298941], [-116.5732997, 43.1299312], [-116.5731503, 43.1153951]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "3W", "SEC": 33}, "geometry": {"type": "Polygon", "coordinates": [[[-116.7116386, 43.1154253], [-116.6919961, 43.1153889], [-116.6920181, 43.1300033], [-116.7117805, 43.1299013], [-116.7116386, 43.1154253]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "3W", "SEC": 34}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6919961, 43.1153889], [-116.672047, 43.1155252], [-116.6720735, 43.1298652], [-116.6920181, 43.1300033], [-116.6919961, 43.1153889]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "3W", "SEC": 35}, "geometry": {"type": "Polygon", "coordinates": [[[-116.672047, 43.1155252], [-116.6522624, 43.1155166], [-116.6522556, 43.1298701], [-116.6720735, 43.1298652], [-116.672047, 43.1155252]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "3S", "RGE": "3W", "SEC": 36}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6522624, 43.1155166], [-116.6324671, 43.1154153], [-116.6325187, 43.1298788], [-116.6522556, 43.1298701], [-116.6522624, 43.1155166]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 2}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5534708, 43.1010032], [-116.5337166, 43.100964], [-116.5336744, 43.1153731], [-116.5534611, 43.1154874], [-116.5534708, 43.1010032]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 3}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5733078, 43.1009468], [-116.5534708, 43.1010032], [-116.5534611, 43.1154874], [-116.5731503, 43.1153951], [-116.5733078, 43.1009468]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 4}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5930741, 43.1009137], [-116.5733078, 43.1009468], [-116.5731503, 43.1153951], [-116.5929501, 43.1153922], [-116.5930741, 43.1009137]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 5}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6126882, 43.1010076], [-116.5930741, 43.1009137], [-116.5929501, 43.1153922], [-116.6127167, 43.1153858], [-116.6126882, 43.1010076]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 6}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6325633, 43.1009313], [-116.6126882, 43.1010076], [-116.6127167, 43.1153858], [-116.6324671, 43.1154153], [-116.6325633, 43.1009313]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 7}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6326328, 43.0864852], [-116.6127852, 43.0864783], [-116.6126882, 43.1010076], [-116.6325633, 43.1009313], [-116.6326328, 43.0864852]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 8}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6127852, 43.0864783], [-116.593013, 43.0864687], [-116.5930741, 43.1009137], [-116.6126882, 43.1010076], [-116.6127852, 43.0864783]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 9}, "geometry": {"type": "Polygon", "coordinates": [[[-116.593013, 43.0864687], [-116.5732336, 43.0864637], [-116.5733078, 43.1009468], [-116.5930741, 43.1009137], [-116.593013, 43.0864687]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 10}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5732336, 43.0864637], [-116.5533987, 43.0865275], [-116.5534708, 43.1010032], [-116.5733078, 43.1009468], [-116.5732336, 43.0864637]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 11}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5533987, 43.0865275], [-116.5337849, 43.0864859], [-116.5337166, 43.100964], [-116.5534708, 43.1010032], [-116.5533987, 43.0865275]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 12}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5337849, 43.0864859], [-116.5138441, 43.0863533], [-116.5139362, 43.1008519], [-116.5337166, 43.100964], [-116.5337849, 43.0864859]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 13}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5336273, 43.0719091], [-116.5139932, 43.0719863], [-116.5138441, 43.0863533], [-116.5337849, 43.0864859], [-116.5336273, 43.0719091]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 14}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5535338, 43.071876], [-116.5336273, 43.0719091], [-116.5337849, 43.0864859], [-116.5533987, 43.0865275], [-116.5535338, 43.071876]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 15}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5732242, 43.0719256], [-116.5535338, 43.071876], [-116.5533987, 43.0865275], [-116.5732336, 43.0864637], [-116.5732242, 43.0719256]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 16}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5930357, 43.0719437], [-116.5732242, 43.0719256], [-116.5732336, 43.0864637], [-116.593013, 43.0864687], [-116.5930357, 43.0719437]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 17}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6128135, 43.0720593], [-116.5930357, 43.0719437], [-116.593013, 43.0864687], [-116.6127852, 43.0864783], [-116.6128135, 43.0720593]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 18}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6326582, 43.0719899], [-116.6128135, 43.0720593], [-116.6127852, 43.0864783], [-116.6326328, 43.0864852], [-116.6326582, 43.0719899]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 19}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6325546, 43.057488], [-116.6128786, 43.0574167], [-116.6128135, 43.0720593], [-116.6326582, 43.0719899], [-116.6325546, 43.057488]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 20}, "geometry": {"type": "Polygon", "coordinates": [[[-116.6128786, 43.0574167], [-116.5929712, 43.0574652], [-116.5930357, 43.0719437], [-116.6128135, 43.0720593], [-116.6128786, 43.0574167]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 21}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5929712, 43.0574652], [-116.5732914, 43.0575154], [-116.5732242, 43.0719256], [-116.5930357, 43.0719437], [-116.5929712, 43.0574652]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 22}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5732914, 43.0575154], [-116.5535698, 43.0575149], [-116.5535338, 43.071876], [-116.5732242, 43.0719256], [-116.5732914, 43.0575154]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 23}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5535698, 43.0575149], [-116.5338297, 43.0573673], [-116.5336273, 43.0719091], [-116.5535338, 43.071876], [-116.5535698, 43.0575149]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 24}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5338297, 43.0573673], [-116.5139711, 43.0573759], [-116.5139932, 43.0719863], [-116.5336273, 43.0719091], [-116.5338297, 43.0573673]]]}},
{"type": "Feature", "properties": {"LAYER": "section", "TWP": "4S", "RGE": "2W", "SEC": 26}, "geometry": {"type": "Polygon", "coordinates": [[[-116.5534804, 43.0430208], [-116.5337434, 43.042917], [-116.5338297, 43.0573673], [-116.5535698, 43.0575149], [-116.5534804, 43.0430208]]]}},

… (the rest is in the original file)
```
