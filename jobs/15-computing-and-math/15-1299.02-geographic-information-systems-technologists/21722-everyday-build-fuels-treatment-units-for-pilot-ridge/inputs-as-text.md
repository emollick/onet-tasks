# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Phase2\_Treatment\_Unit\_Specification.pdf

[Open the file](inputs/Phase2_Treatment_Unit_Specification.pdf) · PDF, 238 KB

```
--- page 1 of 3 ---
Pilot Ridge Fire Safe Council
Treatment Unit Specification
Pilot Ridge Fuels Reduction, Phase 2   |   Project PRFSC-2025-02   |   El Dorado County, California
Adopted by the Council May 6, 2026. Prepared by Frances West, Program Coordinator, with Stephen Fisher, 
RPF, and Latoya Morales, biologist.
1. Purpose
This specification sets the rules for dividing the Phase 2 area into treatment units. The units go into the 
contractor bid package and into the Council's acreage reporting under the grant agreement. The grant 
agreement commits the Council to 440 treated acres in Phase 2.
Figure 1. Phase 2 area, for orientation only.
2. Base data
All layers are in NAD83 California State Plane Zone 2, US survey feet (EPSG:2226). Products are to be in the 
same system. Acres are grid acres computed from the geometry.
PRFSC-2025-02   Treatment Unit Specification   May 6, 2026

--- page 2 of 3 ---
Layer
Source and use
ProjectBoundary
Phase 2 limit from the grant agreement.
Parcels
County parcel fabric, January 2026, for the parcels Phase 2 touches.
Vegetation
Stands by CWHR type (WHR_TYPE). L. Morales, fall 2025.
Watercourses
Class (WC_CLASS) and field-measured sideslope in percent (SIDESLP_P) 
for each reach. S. Fisher, October 2025.
ResourceSites_pt, ResourceSites_poly
Sites to protect, by TYPE. L. Morales, fall 2025.
Structures, Roads
Building footprints and roads digitized by the Council from 2024 county 
imagery.
PilotRidge_DEM_10ft.tif
Bare-earth elevation, 10-foot cells, US survey feet, NAVD88. Resampled 
from county lidar.
ROE log (Excel)
Right-of-entry status and owner conditions, as of the date on the log.
3. Land that gets no treatment
Work through these in order. An acre that meets more than one is counted under the first.
Code
Reason
Rule
RE
No right of entry
Any parcel whose ROE status is not "Signed."
RP
Resource protection
Elderberry (VELB): 100 feet around the point. Layne's ragwort (LARA): the 
polygon plus 50 feet. Protection area (CULT): the polygon as drawn, no 
added buffer.
ST
Structures
Within 100 feet of any mapped structure. This ground is the owner's own 
defensible space.
SL
Steep slope
Slope over 60 percent.
VG
Vegetation type not treated
VRI, URB and LAC.
WG
Grass in a watercourse zone
AGS inside a watercourse zone (Section 4).
OC
Owner condition
Ground left untreated because of a condition on the ROE form (Section 5).
SM
Too small
Pieces dropped under Section 6.
The resource and structure distances apply across parcel lines.
4. Watercourse zones
Zone width is measured horizontally from the mapped line, on each side, and follows the Forest Practice 
Rules (14 CCR § 936.5 and § 936.4(c)). Use the reach's own sideslope value.
Class
Sideslope under 30%
30% to 50%
Over 50%
I
75 ft
100 ft
150 ft
II
50 ft
75 ft
100 ft
III (equipment limitation zone)
25 ft
50 ft
50 ft
Inside a zone, woody types may be treated by hand only. There is no equipment and no livestock inside a 
zone.
PRFSC-2025-02   Treatment Unit Specification   May 6, 2026

--- page 3 of 3 ---
5. Treatment by vegetation and slope
This applies to all ground left after Section 3, items RE through VG. Slope is percent slope computed from the 
DEM.
Vegetation (WHR_TYPE)
0 to 35%
Over 35 to 60%
In a watercourse zone, to 
60%
MCH, CRC, BOP, MHC
Mastication (MA)
Hand cut and pile (HC)
Hand cut and pile (HC)
BOW
Prescribed herbivory 
(PH)
Prescribed herbivory (PH)
Hand cut and pile (HC)
AGS
Prescribed herbivory 
(PH)
Prescribed herbivory (PH)
No treatment (WG)
Owner conditions on a signed ROE form control. Where the owner bars heavy equipment, ground that would 
be MA becomes HC. Where the owner bars goats and sheep, ground that would be PH is not treated (OC). 
Notice and gate requests do not change the units.
6. Building the units

Slope breaks have to be flagged on the ground. Before drawing units, absorb any slope-class patch 
smaller than 0.5 acre into the class around it.

A unit is all the ground on one parcel with one treatment. It may have several pieces and is one record.

Drop any separate piece smaller than 0.10 acre and count it as SM.

Unit IDs are the last six digits of the APN plus the treatment code, for example 030-014-HC.

Units may not overlap one another or the no-treatment ground. Together they must account for the 
whole Phase 2 area.
7. Products
Product
Content
TreatmentUnits shapefile
One record per unit: UNIT_ID, APN, TREATMENT (code), ACRES (two decimals), 
PIECES (number of separate pieces).
NoTreatment shapefile
One record per parcel and reason: APN, REASON (code), ACRES.
Acreage workbook (.xlsx)
(1) The unit list. (2) One row per parcel with acres by treatment and by no-
treatment reason, totaling to the parcel's acres inside Phase 2. (3) A project 
summary with the same breakdown and the comparison with the grant 
commitment.
Unit map (PDF)
11 x 17 inches, 1 inch = 600 feet. Units colored by treatment and labeled, no-
treatment ground, parcel lines, watercourses, roads, structures and the Phase 2 
boundary.
The shapefiles and the map go to bidders. On both, RP ground is to be called "Protected area" only. Do not 
show site numbers, species or the word "cultural."
PRFSC-2025-02   Treatment Unit Specification   May 6, 2026
```

## PilotRidge\_DEM\_10ft.tif

[Open the file](inputs/PilotRidge_DEM_10ft.tif) · picture, 1,008 KB

Picture, 750 x 675 pixels (1,008 KB).

## PilotRidge\_Ph2\_BaseData.zip

[Open the file](inputs/PilotRidge_Ph2_BaseData.zip) · ZIP archive, 24 KB

```
Parcels.dbf  (1,872 bytes)
Parcels.prj  (570 bytes)
Parcels.shp  (3,636 bytes)
Parcels.shx  (308 bytes)
ProjectBoundary.dbf  (183 bytes)
ProjectBoundary.prj  (570 bytes)
ProjectBoundary.shp  (428 bytes)
ProjectBoundary.shx  (108 bytes)
ResourceSites_poly.dbf  (430 bytes)
ResourceSites_poly.prj  (570 bytes)
ResourceSites_poly.shp  (1,284 bytes)
ResourceSites_poly.shx  (132 bytes)
ResourceSites_pt.dbf  (430 bytes)
ResourceSites_pt.prj  (570 bytes)
ResourceSites_pt.shp  (212 bytes)
ResourceSites_pt.shx  (132 bytes)
Roads.dbf  (374 bytes)
Roads.prj  (570 bytes)
Roads.shp  (2,868 bytes)
Roads.shx  (132 bytes)
Structures.dbf  (497 bytes)
Structures.prj  (570 bytes)
Structures.shp  (2,684 bytes)
Structures.shx  (252 bytes)
Vegetation.dbf  (4,310 bytes)
Vegetation.prj  (570 bytes)
Vegetation.shp  (28,488 bytes)
Vegetation.shx  (644 bytes)
Watercourses.dbf  (1,237 bytes)
Watercourses.prj  (570 bytes)
Watercourses.shp  (10,604 bytes)
Watercourses.shx  (444 bytes)
```

## ROE\_Log\_2026-05-08.xlsx

[Open the file](inputs/ROE_Log_2026-05-08.xlsx) · Excel workbook, 7 KB

**Sheet: ROE Log**

| Pilot Ridge Fire Safe Council |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Right-of-Entry Log, Pilot Ridge Fuels Reduction, Phase 2 (Project PRFSC-2025-02) |   |   |   |   |   |   |
| Status as of May 8, 2026. Kept by Jason Dominguez, landowner liaison. Owner names are withheld from this copy; signed originals are on file with the Council. |   |   |   |   |   |   |
| APN | Situs / location | ROE form sent | ROE form received | Status | Owner conditions on the signed form | Log notes |
| 104-030-002 | Pilot Ridge Rd | 2026-01-20 | 2026-03-17 | Signed | None | Owner walked the creek with S. Fisher 10/14/25. |
| 104-030-004 | 2960 Old Quarry Rd | 2026-01-20 | 2026-02-19 | Signed | None | Cabin is seasonal. Owner wants a copy of the unit map. |
| 104-030-007 | Old Quarry Rd | 2026-01-20 |   | No response |   | Two mailings and one door hanger, no reply. |
| 104-030-011 | 5210 Pilot Ridge Rd | 2026-01-20 | 2026-02-13 | Signed | None |   |
| 104-030-014 | Pilot Ridge Rd | 2026-01-20 | 2026-04-06 | Signed | Call 48 hours before entry. |   |
| 104-030-018 | Pilot Ridge Rd | 2026-01-20 | 2026-02-09 | Signed | None |   |
| 104-030-019 | 4780 Pilot Ridge Rd | 2026-01-20 | 2026-02-19 | Signed | No goats or sheep on the parcel (owner runs livestock guardian dogs). Other work OK. |   |
| 104-030-021 | 4470 Pilot Ridge Rd | 2026-01-20 | 2026-03-12 | Signed | No heavy equipment on the parcel (septic field and water line not located). Hand crews OK. |   |
| 104-030-022 | Pilot Ridge Rd | 2026-01-20 | 2026-03-23 | Signed | None |   |
| 104-030-026 | Pilot Ridge Rd | 2026-01-20 | 2026-03-12 | Signed | None | Same owner as 104-030-027. |
| 104-030-027 | Pilot Ridge Rd | 2026-01-20 | 2026-03-27 | Signed | No tracked or wheeled heavy equipment anywhere on the parcel. Hand crews OK. | Same owner as 104-030-026. |
| 104-030-031 | 4465 Pilot Ridge Rd | 2026-02-20 | 2026-03-04 | Signed | Close the gate behind you. | Form re-sent 2/20 after the first was lost in the mail. |
| 104-030-032 | Pilot Ridge Rd | 2026-01-20 | 2026-02-23 | Signed | None |   |
| 104-030-035 | 4120 Pilot Ridge Rd | 2026-01-20 |   | Pending |   | Verbal yes by phone 4/22. Signed form not back yet. |
| 104-030-036 | 4205 Pilot Ridge Rd | 2026-01-20 | 2026-03-09 | Signed | None | Asked to be told the start date. |
| 104-030-038 | 2015 Manzanita Ct | 2026-01-20 | 2026-02-26 | Signed | None |   |
| 104-030-039 | 1040 Quail Hollow Ln | 2026-01-20 | 2026-02-23 | Signed | No goats or sheep on the parcel (young orchard and garden). Other work OK. |   |
| 104-040-003 | Quail Hollow Ln | 2026-01-20 | 2026-02-23 | Signed | Gate code from Council office. |   |
| 104-040-005 | Quail Hollow Ln | 2026-01-20 | 2026-02-02 | Signed | Call 48 hours before entry. |   |
| 104-040-009 | No situs (landlocked) | 2026-01-20 |   | Declined |   | Declined by letter 3/9. |
| 104-040-010 | No situs (landlocked) | 2026-02-03 |   | No response |   | Absentee owner. Certified letter returned 4/14. |
| 104-040-012 | 1355 Quail Hollow Ln | 2026-02-03 | 2026-02-19 | Signed | None | Only the west corner of the parcel is in the project. |
| 104-040-013 | 1390 Quail Hollow Ln | 2026-01-20 |   | Declined |   | Declined. Does not want crews on the property. |
| 104-040-016 | Manzanita Ct | 2026-01-20 | 2026-03-05 | Signed | None |   |
| 104-040-021 | 2070 Manzanita Ct | 2026-01-20 |   | No response |   | Second mailing 4/6, no reply. |
| 104-040-022 | 2115 Manzanita Ct | 2026-01-20 | 2026-03-02 | Signed | Work 8 am to 5 pm only. |   |
