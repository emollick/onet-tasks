# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LLT\_Stand\_Database\_Standard\_v3.2.pdf

[Open the file](inputs/LLT_Stand_Database_Standard_v3.2.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
LL&T Stand Database Standard v3.2
Page 1
Stand Database Standard
Loosahatchie Land & Timber Co.  |  GIS & Inventory, Memphis
v3.2, in force January 2, 2025  |  Owner: Judith Sorensen
1. What this covers
How the stand database is updated each quarter and released. Cruise scheduling, harvest accounting and the land
records all read from the released file, so every quarter is posted the same way.
2. What is in the file
Table
Holds
stands
Current stands, one polygon each
stands_hist
Prior versions of stands that changed line or type, and retired stands
tracts
Ownership tracts. Changed only for land sales and purchases
activities
Every completed job, one row per stand
edit_log
Every change made to stands
lu_cover_type, lu_status, lu_activity,
lu_source
Allowed codes
3. Coordinates and acres
3.1
The file is NAD83 / UTM zone 16N, meters (EPSG:26916). Field lines come in as WGS 84 and are projected on
load. At stand mapping scale WGS 84 and NAD83 are treated as the same; no datum shift is applied.
3.2
gis_acres is planar acres from the polygon, at 4,046.8564 sq m per acre, to 0.1. Recompute it for every polygon
whose shape changes. GIS acres are the acres of record.
4. Stand lines
4.1
Every acre of a tract is in one stand and only one. No gaps or overlaps. Stands that touch share the same
vertices. Tract lines do not move in a quarterly posting.
4.2
A stand is a single polygon. Holes are fine, separate pieces are not.
4.3
Smallest stand is 5.0 acres, or 1.0 acre for non-forest.
4.4
Snapping. Where a field or imagery line runs within 15 m of an existing stand line, the existing line is the line.
Only the part of a new line that crosses the inside of a stand is added, and its ends are carried to the existing
line. SMZ lines never move for a harvest.
4.5
Splits. When a job treats only part of a stand, split the stand if both the treated and the untreated part are 5.0
acres or more. This applies to thinning as well as final harvest.
4.6
Small pieces. A treated area under 5.0 acres is not split out: the stand keeps its attributes and gets a remark
with the acres and job number. An untreated piece under 5.0 acres stays in the treated stand, with the same
kind of remark.
4.7
Jobs that cross a stand line are posted stand by stand. Do not dissolve the line between two stands because
they were cut together.
4.8
Merges. Adjoining cutover stands planted as one job become one stand at planting. site_idx is the
acre-weighted average, to the whole number. bnd_src and bnd_date come from the larger stand.
4.9
Lines off satellite imagery are digitized along the cut edge, within one pixel, and smoothed so they do not follow
pixel corners.

--- page 2 of 3 ---
LL&T Stand Database Standard v3.2
Page 2
5. Stand numbers
5.1
Tract code, hyphen, three digits. A number is never used twice in a tract, including numbers now found only in
stands_hist.
5.2
In a split the untreated part keeps the number and the treated part takes the next number in the tract. If the
untreated part is in two or more pieces, the largest keeps the number and the others take the numbers after the
treated part, largest first.
5.3
In a merge both old numbers are retired and the new stand takes the next number.
5.4
Post jobs in order of completion date, so numbers run in that order. Jobs not complete by the last day of the
quarter wait for the next one.
6. What each activity changes
All activities also set last_act and last_act_dt, except salvage under 5.0 acres. Fields not listed stay as they are. New
pieces from a split start with the parent's values.
Code
Set in stands
CC
cover_type CO, status CUT. Clear origin_yr, origin_mth, tpa, ba_sqft, cruise_yr. Keep site_idx
TH1, TH2
status THN. ba_sqft = BA after thinning
SLV
5.0 acres or more, post as CC. Under 5.0 acres, remark only
SPC
status SPR
PL
cover_type LP, status REG, origin_mth P, tpa as planted. origin_yr = first growing season, so a December 2024
planting is 2025
HWC, BRN
Nothing further
CRZ
ba_sqft, cruise_yr. cover_type if the cruiser calls a different type
REG stands are rolled to EST in the Q1 release, after the third growing season. Do not roll them in other quarters.
7. History, activities and edit log
7.1
stands_hist. When a stand's line or cover_type changes, copy in its record and polygon as they stood in the last
release, one row per stand per quarter. Add hist_qtr, hist_reason (SPLIT, MERGE, TYPE or SOLD) and, for
splits and merges, replaced_by: every number now covering that ground. A stand that is both split and retyped
is SPLIT.
7.2
activities. One row per job per stand, under the stand number in force after the job is posted. acres_gis is the
ground actually treated, after snapping and net of untreated pieces. If one job covers several stands, share
acres_rpt by acres_gis, to 0.1. src_code is where the line came from; FLD for whole-stand jobs with no line.
Earlier rows are never renumbered.
7.3
edit_log. One row per stand number touched per job: SPLIT for the parent, NEW for each new number (with
parent_id), MERGE for each number merged away, ATTR for attribute changes only, RETIRE for land sold.
7.4
Set edit_by and edit_date on every stand touched. Set bnd_src and bnd_date (date the line was collected, or
the scene date) on every stand whose shape changed.
8. Release
8.1
Name the file LLT_Stands_yyyyQn.gpkg. The prior release is not edited.

--- page 3 of 3 ---
LL&T Stand Database Standard v3.2
Page 3
8.2
The tie-out workbook goes out with it, LLT_TieOut_yyyyQn.xlsx, two sheets:
Sheet
Layout
Acres
By tract, one row per status: acres last release, acres this release, change. Tract totals and a company total. A
tract total that moves more than 0.3 acre without a land sale is an error.
Harvest
One row per stand treated by CC, TH1, TH2 or SLV: job_no, activity, completion date, stand number now,
stand number before, cover_type and origin_yr before the job, acres_rpt, acres_gis, difference in acres and as
% of acres_gis. Mark rows off by more than 5%. Total by activity.
Appendix. Fields in stands
Field
Meaning
stand_id, tract_code
See section 5
cover_type, status
Codes in lu_cover_type, lu_status
mgmt_class
OP operable, SMZ streamside zone, NF non-forest
origin_yr, origin_mth
First growing season; P planted, N natural
site_idx
Feet. Base age 25 for planted pine and cutover, 50 for the rest
tpa
Trees per acre at planting
ba_sqft, cruise_yr
Basal area, sq ft per acre, and year of last cruise
last_act, last_act_dt
Most recent job and its completion date
bnd_src, bnd_date
Where the stand line came from and its date
gis_acres
See 3.2
edit_by, edit_date
Login and date of last change
remarks
Free text. Add to what is there, do not overwrite
Revisions: v3.0 Nov 2021, moved from shapefiles to GeoPackage. v3.1 Feb 2023, history table rules. v3.2 Jan 2025,
partial thinning split out, Sentinel-2 added as a source.
```

## LLT\_Stands\_2025Q3.gpkg

[Open the file](inputs/LLT_Stands_2025Q3.gpkg) · map data, 240 KB

**Table: stands** (83 rows)

| fid | geom | stand\_id | tract\_code | cover\_type | status | mgmt\_class | origin\_yr | origin\_mth | site\_idx | tpa | ba\_sqft | cruise\_yr | last\_act | last\_act\_dt | bnd\_src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | CW-001 | CW | LP | THN | OP | 1990 | P | 63 |   | 101 | 2023 | CRZ | 2023-03-03 | NAIP |
| 2 | (binary) | CW-002 | CW | LP | EST | OP | 2012 | P | 66 |   | 104 | 2022 | CRZ | 2022-01-03 | LEG |
| 3 | (binary) | CW-003 | CW | UH | EST | OP | 1951 | N | 82 |   | 78 | 2016 | CRZ | 2016-02-15 | LEG |
| 4 | (binary) | CW-004 | CW | LP | THN | OP | 2003 | P | 63 |   | 88 | 2021 | CRZ | 2021-03-12 | LEG |
| 5 | (binary) | CW-005 | CW | LP | THN | OP | 1996 | P | 64 |   | 95 | 2022 | TH1 | 2013-06-18 | DRN |
| 6 | (binary) | CW-006 | CW | SL | EST | OP | 1978 | N | 61 |   | 91 | 2019 | CRZ | 2019-03-22 | NAIP |
| 7 | (binary) | CW-007 | CW | PH | EST | OP | 1980 | N | 56 |   | 81 | 2021 | CRZ | 2021-02-25 | LEG |
| 8 | (binary) | CW-008 | CW | PH | EST | OP | 1973 | N | 60 |   | 105 | 2020 | CRZ | 2020-03-20 | LEG |
| 9 | (binary) | CW-009 | CW | LP | THN | OP | 1992 | P | 65 |   | 99 | 2023 | CRZ | 2023-02-17 | NAIP |
| 10 | (binary) | CW-010 | CW | LP | THN | OP | 1997 | P | 63 |   | 103 | 2024 | CRZ | 2024-02-21 | LEG |
| 11 | (binary) | CW-011 | CW | BH | EST | SMZ | 1947 | N | 92 |   | 104 |   |   |   | LEG |
| 12 | (binary) | CW-012 | CW | LN | EST | OP | 1984 | N | 58 |   | 92 | 2017 | CRZ | 2017-01-03 | LEG |
| 13 | (binary) | CW-013 | CW | CO | SPR | OP |   |   | 62 |   |   |   | SPC | 2025-09-09 | NAIP |
| 14 | (binary) | CW-014 | CW | LP | THN | OP | 2007 | P | 61 |   | 80 | 2024 | CRZ | 2024-03-22 | NAIP |
| 15 | (binary) | CW-015 | CW | SL | EST | OP | 1986 | N | 64 |   | 76 | 2019 | CRZ | 2019-03-15 | LEG |

… (68 more rows and more columns in the original file)

**Table: stands\_hist** (17 rows)

| fid | geom | stand\_id | tract\_code | cover\_type | status | mgmt\_class | origin\_yr | origin\_mth | site\_idx | tpa | ba\_sqft | cruise\_yr | last\_act | last\_act\_dt | bnd\_src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | SP-002 | SP | LP | THN | OP | 1991 | P | 61 |   | 109 | 2020 | TH1 | 2007-06-23 | LEG |
| 2 | (binary) | SP-022 | SP | LP | THN | OP | 1992 | P | 62 |   | 96 | 2017 | TH1 | 2007-06-05 | LEG |
| 3 | (binary) | SP-024 | SP | LP | THN | OP | 1992 | P | 62 |   | 96 | 2017 | TH1 | 2007-06-05 | GPS |
| 4 | (binary) | SP-002 | SP | CO | SPR | OP |   |   | 61 |   |   |   | SPC | 2022-09-26 | LEG |
| 5 | (binary) | TB-012 | TB | LP | THN | OP | 1991 | P | 68 |   | 98 | 2021 | TH1 | 2007-06-12 | LEG |
| 6 | (binary) | TB-013 | TB | LP | THN | OP | 1992 | P | 66 |   | 98 | 2021 | TH1 | 2008-06-18 | LEG |
| 7 | (binary) | TB-012 | TB | CO | SPR | OP |   |   | 68 |   |   |   | SPC | 2023-09-15 | LEG |
| 8 | (binary) | TB-013 | TB | CO | SPR | OP |   |   | 66 |   |   |   | SPC | 2023-09-15 | LEG |
| 9 | (binary) | CW-005 | CW | LP | THN | OP | 1996 | P | 64 |   | 95 | 2022 | TH1 | 2013-06-18 | LEG |
| 10 | (binary) | TB-021 | TB | LP | THN | OP | 1988 | P | 64 |   | 99 | 2022 | TH1 | 2004-08-15 | LEG |
| 11 | (binary) | CW-013 | CW | LP | THN | OP | 1992 | P | 62 |   | 112 | 2022 | TH1 | 2008-09-23 | NAIP |
| 12 | (binary) | CW-018 | CW | CO | SPR | OP |   |   | 64 |   |   |   | SPC | 2024-09-13 | DRN |
| 13 | (binary) | SP-014 | SP | LP | THN | OP | 1990 | P | 65 |   | 94 | 2022 | TH1 | 2006-09-23 | LEG |
| 14 | (binary) | TB-022 | TB | LP | THN | OP | 1991 | P | 68 |   | 107 | 2022 | TH1 | 2007-04-20 | NAIP |
| 15 | (binary) | WO-021 | WO | LP | THN | OP | 1993 | P | 66 |   | 108 | 2023 | TH1 | 2009-05-17 | NAIP |

… (2 more rows and more columns in the original file)

**Table: tracts** (4 rows)

| fid | geom | tract\_code | tract\_name | county | state | acq\_yr | deed\_acres | gis\_acres |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | SP | Spring Creek | Hardeman | TN | 1998 | 1680 | 1683.2 |
| 2 | (binary) | WO | Whiteoak | Fayette | TN | 2004 | 1390.5 | 1386.1 |
| 3 | (binary) | TB | Tippah Bottoms | Benton | MS | 2011 | 1355 | 1361.1 |
| 4 | (binary) | CW | Coldwater | Marshall | MS | 2007 | 1280 | 1277.1 |

**Table: activities** (130 rows)

| act\_id | stand\_id | act\_code | done\_date | qtr | job\_no | acres\_rpt | acres\_gis | contractor | forester | src\_code | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TB-021 | TH1 | 2004-08-15 | 2004Q3 |   | 58 | 57 | n/a | H. Mendez | FLD |   |
| 2 | CW-001 | TH1 | 2005-08-18 | 2005Q3 |   | 97 | 99.7 | n/a | H. Mendez | FLD |   |
| 3 | TB-008 | TH1 | 2006-04-07 | 2006Q2 |   | 56 | 57.2 | n/a | H. Mendez | FLD |   |
| 4 | CW-009 | TH1 | 2006-06-23 | 2006Q2 |   | 72 | 72.2 | n/a | H. Mendez | FLD |   |
| 5 | SP-014 | TH1 | 2006-09-23 | 2006Q3 |   | 77 | 76.5 | n/a | D. Garza | FLD |   |
| 6 | TB-022 | TH1 | 2007-04-20 | 2007Q2 |   | 68 | 69.1 | n/a | H. Mendez | FLD |   |
| 7 | SP-022 | TH1 | 2007-06-05 | 2007Q2 |   | 89 | 89.7 | n/a | D. Garza | FLD |   |
| 8 | TB-012 | TH1 | 2007-06-12 | 2007Q2 |   | 20 | 19.8 | n/a | H. Mendez | FLD |   |
| 9 | SP-002 | TH1 | 2007-06-23 | 2007Q2 |   | 33 | 34.4 | n/a | D. Garza | FLD |   |
| 10 | WO-008 | TH1 | 2007-09-12 | 2007Q3 |   | 91 | 90.6 | n/a | D. Garza | FLD |   |
| 11 | SP-019 | TH1 | 2007-09-14 | 2007Q3 |   | 76 | 76.5 | n/a | D. Garza | FLD |   |
| 12 | TB-013 | TH1 | 2008-06-18 | 2008Q2 |   | 25 | 25.7 | n/a | H. Mendez | FLD |   |
| 13 | CW-013 | TH1 | 2008-09-23 | 2008Q3 |   | 75 | 76.3 | n/a | H. Mendez | FLD |   |
| 14 | WO-013 | TH1 | 2009-04-21 | 2009Q2 |   | 62 | 60.4 | n/a | D. Garza | FLD |   |
| 15 | WO-021 | TH1 | 2009-05-17 | 2009Q2 |   | 75 | 76 | n/a | D. Garza | FLD |   |

… (115 more rows in the original file)

**Table: edit\_log** (61 rows)

| log\_id | qtr | action | stand\_id | parent\_id | note | edit\_by | edit\_date |
|---|---|---|---|---|---|---|---|
| 1 | 2022Q1 | ATTR | SP-001 |   | Cruise CR-22-05 | EVASQUEZ | 2022-04-14 |
| 2 | 2022Q1 | ATTR | SP-002 |   | CC LT-22-03 | EVASQUEZ | 2022-04-14 |
| 3 | 2022Q1 | ATTR | SP-007 |   | Cruise CR-22-05 | EVASQUEZ | 2022-04-14 |
| 4 | 2022Q1 | ATTR | SP-018 |   | Cruise CR-22-05 | EVASQUEZ | 2022-04-14 |
| 5 | 2022Q1 | ATTR | WO-007 |   | Cruise CR-22-03 | EVASQUEZ | 2022-04-14 |
| 6 | 2022Q1 | ATTR | WO-009 |   | Cruise CR-22-03 | EVASQUEZ | 2022-04-14 |
| 7 | 2022Q1 | ATTR | WO-017 |   | Cruise CR-22-03 | EVASQUEZ | 2022-04-14 |
| 8 | 2022Q1 | ATTR | WO-019 |   | Cruise CR-22-03 | EVASQUEZ | 2022-04-14 |
| 9 | 2022Q1 | ATTR | TB-017 |   | Cruise CR-22-07 | EVASQUEZ | 2022-04-14 |
| 10 | 2022Q1 | ATTR | TB-020 |   | Cruise CR-22-07 | EVASQUEZ | 2022-04-14 |
| 11 | 2022Q1 | ATTR | CW-002 |   | Cruise CR-22-01 | EVASQUEZ | 2022-04-14 |
| 12 | 2022Q1 | ATTR | CW-005 |   | Cruise CR-22-01 | EVASQUEZ | 2022-04-14 |
| 13 | 2022Q2 | ATTR | SP-004 |   | 1st thin LT-22-08 | EVASQUEZ | 2022-07-12 |
| 14 | 2022Q2 | SPLIT | SP-022 |   | Land sale parcel off W side | EVASQUEZ | 2022-07-12 |
| 15 | 2022Q2 | NEW | SP-024 | SP-022 | Land sale parcel | EVASQUEZ | 2022-07-12 |

… (46 more rows in the original file)

**Table: lu\_cover\_type** (8 rows)

| id | code | descr |
|---|---|---|
| 1 | LP | Loblolly pine, plantation |
| 2 | LN | Loblolly pine, natural |
| 3 | SL | Shortleaf pine |
| 4 | PH | Mixed pine-hardwood |
| 5 | UH | Upland hardwood |
| 6 | BH | Bottomland hardwood |
| 7 | CO | Cutover, not yet planted |
| 8 | NF | Non-forest |

**Table: lu\_status** (6 rows)

| id | code | descr |
|---|---|---|
| 1 | EST | Established, not thinned |
| 2 | THN | Thinned |
| 3 | CUT | Cutover, no site prep |
| 4 | SPR | Cutover, site prepped |
| 5 | REG | Planted, first three growing seasons |
| 6 | NON | Non-forest |

**Table: lu\_activity** (9 rows)

| id | code | descr |
|---|---|---|
| 1 | CC | Final harvest (clearcut) |
| 2 | TH1 | First thinning |
| 3 | TH2 | Second thinning |
| 4 | SLV | Salvage, incl. SPB spots |
| 5 | SPC | Chemical site prep |
| 6 | PL | Planting |
| 7 | HWC | Herbaceous weed control |
| 8 | BRN | Prescribed burn |
| 9 | CRZ | Cruise |

**Table: lu\_source** (6 rows)

| id | code | descr |
|---|---|---|
| 1 | DRN | Drone ortho |
| 2 | GPS | GPS walk |
| 3 | S2 | Sentinel-2 scene |
| 4 | NAIP | NAIP aerial |
| 5 | LEG | Legacy type map |
| 6 | FLD | Forester report, no line |

## Q4\_2025\_activity\_log.xlsx

[Open the file](inputs/Q4_2025_activity_log.xlsx) · Excel workbook, 8 KB

**Sheet: Q4 2025**

| Loosahatchie Land &amp; Timber Co.  -  Stand activity log, Q4 2025 (Oct 1 - Dec 31) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entered by area foresters. Closed 1/9/2026, C. Walker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log no. | Job no. | Tract | Stand(s) | Activity | Start | Complete | Status | Acres (rpt) | Contractor | Forester | Boundary | TPA planted | BA after (sq ft/ac) | Notes |
| AL-25-061 | RF-25-08 | Whiteoak | WO-021 | Chemical site prep | 2025-10-03 | 2025-10-03 | Complete | 76 | Delta Air Applicators | D. Garza | Whole stand |   |   | Imazapyr/glyphosate, aerial |
| AL-25-062 | RF-25-09 | Spring Creek | SP-017 | Chemical site prep | 2025-10-08 | 2025-10-08 | Complete | 73 | Delta Air Applicators | D. Garza | Whole stand |   |   | Same mix. Plant next winter |
| AL-25-063 | LT-25-31 | Spring Creek | SP-019 | Final harvest | 2025-09-29 | 2025-10-17 | Complete | 78 | Pinson Bros. Logging | D. Garza | GPS walk |   |   | Whole stand, cut to the lines |
| AL-25-064 | LT-25-32 | Spring Creek | SP-005 pt | First thinning | 2025-10-06 | 2025-10-24 | Complete | 62 | Hatchie Bottom Timber | D. Garza | Drone |   | 72 | E part only. W part held, too wet for tires |
| AL-25-065 | SPB-25-02 | Whiteoak | WO-009 pt | Salvage, SPB spot | 2025-10-27 | 2025-10-29 | Complete | 3 | Pinson Bros. Logging | D. Garza | GPS walk |   |   | One spot, incl. buffer. 4 loads |
| AL-25-066 | LT-25-34 | Whiteoak | WO-008 pt | Final harvest | 2025-10-20 | 2025-11-07 | Complete | 38 | Pinson Bros. Logging | D. Garza | GPS walk |   |   | Middle of stand. E and W ends left for 2027 |
| AL-25-067 | LT-25-33 | Spring Creek | SP-022 pt | Final harvest | 2025-10-27 | 2025-11-14 | Complete | 61 | Hatchie Bottom Timber | D. Garza | Drone |   |   | S part |
| AL-25-068 | CR-25-07 | Coldwater | CW-012 | Cruise | 2025-11-04 | 2025-11-05 | Complete | 86 | LL&amp;T | H. Mendez | Whole stand |   | 96 | Hdwd is 38% of BA. Call it PH |
| AL-25-069 | CR-25-08 | Whiteoak | WO-020 | Cruise | 2025-11-12 | 2025-11-12 | Complete | 55 | LL&amp;T | D. Garza | Whole stand |   | 94 | Type OK as LN |
| AL-25-070 | CR-25-08 | Whiteoak | WO-002 | Cruise | 2025-11-13 | 2025-11-13 | Complete | 55 | LL&amp;T | D. Garza | Whole stand |   | 108 | Due for 2nd thin |
| AL-25-071 | LT-25-36 | Tippah Bottoms | TB-008, TB-009 pt | Final harvest | 2025-10-30 | 2025-11-21 | Complete | 99 | Ripley Forest Products | H. Mendez | Drone |   |   | All of 008 plus the 009 side next to it |
| AL-25-072 | LT-25-38 | Coldwater | CW-009 | Final harvest | 2025-11-03 | 2025-11-26 | Complete | 70 | Snow Lake Logging | H. Mendez | GPS walk |   |   | Wet pocket in the middle left standing, walked out |
| AL-25-073 | LT-25-35 | Tippah Bottoms | TB-011 | First thinning | 2025-11-10 | 2025-12-05 | Complete | 92 | Ripley Forest Products | H. Mendez | Whole stand |   | 70 | 5th row + select |
| AL-25-074 | RF-25-11 | Tippah Bottoms | TB-021, TB-022 | Planting | 2025-12-03 | 2025-12-09 | Complete | 126 | Tri-State Reforestation | H. Mendez | Whole stand | 605 |   | One block, loblolly 2nd gen, both stands |
| AL-25-075 | LT-25-37 | Coldwater | CW-001 pt | Final harvest | 2025-11-17 | 2025-12-12 | Complete | 60 | Snow Lake Logging | H. Mendez | None |   |   | N part. No line, drone down. Acres are contract acres; crew pulled out early |
| AL-25-076 | RF-25-12 | Whiteoak | WO-021 | Planting | 2025-12-10 | 2025-12-12 | Complete | 76 | Tri-State Reforestation | D. Garza | Whole stand | 605 |   | Loblolly 2nd gen |
| AL-25-077 | RF-25-13 | Coldwater | CW-013 | Planting | 2025-12-15 | 2025-12-17 | Complete | 75 | Tri-State Reforestation | H. Mendez | Whole stand | 580 |   | Loblolly 2nd gen |
| AL-25-078 | RX-25-03 | Spring Creek | SP-004 | Prescribed burn | 2025-12-19 | 2025-12-19 | Complete | 84 | LL&amp;T crew | D. Garza | Whole stand |   |   |   |
| AL-25-079 | RX-25-04 | Coldwater | CW-014 | Prescribed burn | 2025-12-22 | 2025-12-22 | Complete | 93 | LL&amp;T crew | H. Mendez | Whole stand |   |   |   |
| AL-25-080 | RF-25-14 | Spring Creek | SP-014 | Planting | 2025-12-29 |   | In progress |   | Tri-State Reforestation | D. Garza | Whole stand | 605 |   | Rained out 12/30. Finish wk of Jan 5 |

## Q4\_2025\_harvest\_blocks.kml

[Open the file](inputs/Q4_2025_harvest_blocks.kml) · map data, 30 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
<name>Q4 2025 harvest blocks</name>
<Style id="blk"><LineStyle><color>ff00a5ff</color><width>2</width></LineStyle><PolyStyle><fill>0</fill></PolyStyle></Style>
<Placemark>
<name>LT-25-31</name>
<description>Final harvest</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>SP</value></Data>
<Data name="method"><value>GPS walk</value></Data>
<Data name="collected"><value>2025-10-21</value></Data>
<Data name="by"><value>D. Garza</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-88.9756433,35.1875791,0 -88.9757186,35.1874310,0 -88.9758897,35.1873891,0 -88.9760925,35.1873773,0 -88.9762893,35.1873607,0 -88.9764762,35.1873477,0 -88.9766567,35.1873397,0 -88.9768371,35.1873309,0 -88.9770205,35.1873204,0 -88.9772062,35.1873118,0 -88.9773916,35.1873021,0 -88.9775737,35.1872818,0 -88.9777514,35.1872481,0 -88.9779310,35.1872087,0 -88.9781207,35.1871769,0 -88.9783230,35.1871633,0 -88.9785297,35.1871690,0 -88.9787318,35.1871835,0 -88.9789268,35.1871931,0 -88.9791147,35.1871901,0 -88.9792952,35.1871745,0 -88.9794741,35.1871504,0 -88.9796092,35.1871806,0 -88.9796290,35.1873238,0 -88.9796469,35.1874691,0 -88.9796621,35.1876151,0 -88.9796716,35.1877684,0 -88.9796747,35.1879342,0 -88.9796375,35.1881049,0 -88.9795900,35.1882664,0 -88.9795784,35.1884142,0 -88.9795801,35.1885555,0 -88.9795919,35.1887010,0 -88.9796341,35.1888505,0 -88.9796889,35.1889993,0 -88.9797435,35.1891450,0 -88.9798025,35.1892876,0 -88.9798792,35.1894255,0 -88.9799367,35.1895711,0 -88.9799902,35.1897184,0 -88.9800814,35.1898528,0 -88.9801803,35.1899852,0 -88.9802641,35.1901258,0 -88.9803369,35.1902708,0 -88.9804083,35.1904121,0 -88.9804616,35.1905536,0 -88.9805044,35.1907022,0 -88.9805521,35.1908608,0 -88.9805813,35.1910279,0 -88.9805678,35.1911954,0 -88.9805373,35.1913529,0 -88.9805047,35.1914991,0 -88.9804625,35.1916387,0 -88.9804190,35.1917833,0 -88.9803526,35.1919275,0 -88.9802841,35.1920674,0 -88.9802191,35.1922021,0 -88.9801471,35.1923383,0 -88.9800651,35.1924834,0 -88.9799978,35.1926416,0 -88.9799669,35.1928096,0 -88.9799566,35.1929753,0 -88.9799354,35.1931296,0 -88.9798976,35.1932702,0 -88.9798436,35.1934007,0 -88.9797962,35.1935341,0 -88.9797678,35.1936809,0 -88.9797692,35.1938412,0 -88.9797909,35.1940061,0 -88.9797743,35.1941358,0 -88.9795887,35.1941323,0 -88.9794117,35.1940999,0 -88.9792356,35.1940487,0 -88.9790596,35.1939858,0 -88.9788831,35.1939270,0 -88.9787017,35.1938808,0 -88.9785168,35.1938437,0 -88.9783370,35.1938125,0 -88.9781668,35.1937886,0 -88.9779960,35.1937648,0 -88.9778128,35.1937280,0 -88.9776302,35.1937096,0 -88.9774722,35.1937782,0 -88.9773245,35.1938632,0 -88.9771688,35.1939460,0 -88.9769939,35.1940075,0 -88.9768076,35.1940592,0 -88.9766015,35.1940683,0 -88.9763884,35.1940718,0 -88.9761773,35.1940721,0 -88.9759765,35.1940730,0 -88.9758576,35.1940115,0 -88.9758462,35.1938625,0 -88.9758418,35.1937200,0 -88.9758309,35.1935805,0 -88.9758028,35.1934372,0 -88.9757727,35.1932820,0 -88.9757331,35.1931204,0 -88.9756691,35.1929674,0 -88.9755991,35.1928281,0 -88.9755305,35.1927000,0 -88.9754721,35.1925724,0 -88.9754121,35.1924408,0 -88.9753373,35.1923060,0 -88.9752649,35.1921633,0 -88.9751966,35.1920127,0 -88.9751510,35.1918510,0 -88.9751215,35.1916828,0 -88.9750919,35.1915167,0 -88.9750583,35.1913572,0 -88.9750271,35.1912045,0 -88.9750166,35.1910547,0 -88.9750328,35.1909048,0 -88.9750598,35.1907538,0 -88.9750859,35.1905992,0 -88.9751134,35.1904402,0 -88.9751237,35.1902765,0 -88.9751296,35.1901124,0 -88.9751658,35.1899573,0 -88.9752064,35.1898085,0 -88.9752242,35.1896601,0 -88.9752612,35.1895166,0 -88.9753170,35.1893756,0 -88.9753672,35.1892288,0 -88.9754099,35.1890753,0 -88.9754268,35.1889173,0 -88.9754500,35.1887653,0 -88.9754920,35.1886200,0 -88.9755373,35.1884796,0 -88.9755746,35.1883462,0 -88.9756078,35.1882164,0 -88.9756253,35.1880763,0 -88.9756344,35.1879175,0 -88.9756362,35.1877472,0 -88.9756433,35.1875791,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>LT-25-32</name>
<description>1st thin, E part</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>SP</value></Data>
<Data name="method"><value>Drone ortho</value></Data>
<Data name="collected"><value>2025-10-28</value></Data>
<Data name="by"><value>E. Vasquez</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-88.9867460,35.2037575,0 -88.9867658,35.2038547,0 -88.9867816,35.2039554,0 -88.9867934,35.2040565,0 -88.9868007,35.2041579,0 -88.9868035,35.2042607,0 -88.9868063,35.2043629,0 -88.9868140,35.2044608,0 -88.9868248,35.2045561,0 -88.9868331,35.2046547,0 -88.9868394,35.2047608,0 -88.9868491,35.2048723,0 -88.9868632,35.2049831,0 -88.9868797,35.2050881,0 -88.9868978,35.2051864,0 -88.9869166,35.2052813,0 -88.9869322,35.2053750,0 -88.9869399,35.2054675,0 -88.9869395,35.2055594,0 -88.9869364,35.2056549,0 -88.9869375,35.2057593,0 -88.9869451,35.2058707,0 -88.9869369,35.2059039,0 -88.9868942,35.2058139,0 -88.9868529,35.2057164,0 -88.9868150,35.2056163,0 -88.9867796,35.2055172,0 -88.9867408,35.2054201,0 -88.9866850,35.2053285,0 -88.9866213,35.2052411,0 -88.9865637,35.2051563,0 -88.9865232,35.2050683,0 -88.9864884,35.2049752,0 -88.9864423,35.2048797,0 -88.9863886,35.2047831,0 -88.9863337,35.2046875,0 -88.9862858,35.2045921,0 -88.9862401,35.2044977,0 -88.9861968,35.2044018,0 -88.9861540,35.2043046,0 -88.9861121,35.2042068,0 -88.9860781,35.2041073,0 -88.9860449,35.2040099,0 -88.9860130,35.2039166,0 -88.9859850,35.2038270,0 -88.9859583,35.2037407,0 -88.9859244,35.2036570,0 -88.9858818,35.2035712,0 -88.9858354,35.2034791,0 -88.9857920,35.2033795,0 -88.9857499,35.2032763,0 -88.9857129,35.2031735,0 -88.9856856,35.2030730,0 -88.9856693,35.2029745,0 -88.9856738,35.2028740,0 -88.9856751,35.2027745,0 -88.9856653,35.2026786,0 -88.9856442,35.2025869,0 -88.9856194,35.2024958,0 -88.9856120,35.2024014,0 -88.9856098,35.2023068,0 -88.9856091,35.2022134,0 -88.9856008,35.2021179,0 -88.9855830,35.2020158,0 -88.9855615,35.2019076,0 -88.9855415,35.2017985,0 -88.9855242,35.2016931,0 -88.9855204,35.2015922,0 -88.9855190,35.2014924,0 -88.9855195,35.2013889,0 -88.9855174,35.2012820,0 -88.9855189,35.2011762,0 -88.9855312,35.2010749,0 -88.9855467,35.2009777,0 -88.9855581,35.2008815,0 -88.9855634,35.2007832,0 -88.9855643,35.2006821,0 -88.9855579,35.2005812,0 -88.9855375,35.2004842,0 -88.9855213,35.2003905,0 -88.9855195,35.2002965,0 -88.9855236,35.2002012,0 -88.9855333,35.2001172,0 -88.9856443,35.2001350,0 -88.9857555,35.2001375,0 -88.9858732,35.2001351,0 -88.9859983,35.2001312,0 -88.9861246,35.2001291,0 -88.9862473,35.2001318,0 -88.9863688,35.2001308,0 -88.9864935,35.2001247,0 -88.9866188,35.2001142,0 -88.9867379,35.2001006,0 -88.9868512,35.2000888,0 -88.9869662,35.2000703,0 -88.9870900,35.2000474,0 -88.9872201,35.2000262,0 -88.9873500,35.2000108,0 -88.9874740,35.1999945,0 -88.9875923,35.1999756,0 -88.9877100,35.1999536,0 -88.9878326,35.1999302,0 -88.9879506,35.1998925,0 -88.9880583,35.1998509,0 -88.9881547,35.1998094,0 -88.9882521,35.1997759,0 -88.9883585,35.1997445,0 -88.9884771,35.1997133,0 -88.9886026,35.1996837,0 -88.9887263,35.1996547,0 -88.9888407,35.1996177,0 -88.9889525,35.1995804,0 -88.9890672,35.1995514,0 -88.9891860,35.1995337,0 -88.9893049,35.1995154,0 -88.9894239,35.1994859,0 -88.9895442,35.1994469,0 -88.9896604,35.1994030,0 -88.9897670,35.1993591,0 -88.9898677,35.1993192,0 -88.9899727,35.1992797,0 -88.9900878,35.1992375,0 -88.9902065,35.1991943,0 -88.9903222,35.1991591,0 -88.9904288,35.1991250,0 -88.9905320,35.1990923,0 -88.9906421,35.1990641,0 -88.9907608,35.1990378,0 -88.9908786,35.1990094,0 -88.9909876,35.1989794,0 -88.9910921,35.1989523,0 -88.9911579,35.1989901,0 -88.9911898,35.1990958,0 -88.9912284,35.1991966,0 -88.9912574,35.1992908,0 -88.9912825,35.1993785,0 -88.9912973,35.1994655,0 -88.9913035,35.1995575,0 -88.9912904,35.1996581,0 -88.9912722,35.1997637,0 -88.9912727,35.1998670,0 -88.9912847,35.1999640,0 -88.9912938,35.2000574,0 -88.9913017,35.2001515,0 -88.9913226,35.2002479,0 -88.9913501,35.2003467,0 -88.9913889,35.2004448,0 -88.9914279,35.2005434,0 -88.9914531,35.2006424,0 -88.9914699,35.2007380,0 -88.9914717,35.2008315,0 -88.9914684,35.2009284,0 -88.9914869,35.2010315,0 -88.9915199,35.2011399,0 -88.9915479,35.2012494,0 -88.9915717,35.2013552,0 -88.9915981,35.2014565,0 -88.9916261,35.2015533,0 -88.9916387,35.2016440,0 -88.9916340,35.2017312,0 -88.9916264,35.2018220,0 -88.9916220,35.2019201,0 -88.9916198,35.2020235,0 -88.9916203,35.2021279,0 -88.9916201,35.2022293,0 -88.9916182,35.2023274,0 -88.9916194,35.2024270,0 -88.9916247,35.2025320,0 -88.9916300,35.2026396,0 -88.9916283,35.2027448,0 -88.9916225,35.2028447,0 -88.9916198,35.2029408,0 -88.9916261,35.2030353,0 -88.9916463,35.2031314,0 -88.9916666,35.2032302,0 -88.9916839,35.2033286,0 -88.9916796,35.2034137,0 -88.9915554,35.2034214,0 -88.9914376,35.2034331,0 -88.9913246,35.2034473,0 -88.9912095,35.2034594,0 -88.9910894,35.2034679,0 -88.9909675,35.2034752,0 -88.9908478,35.2034840,0 -88.9907289,35.2034942,0 -88.9906068,35.2035045,0 -88.9904824,35.2035133,0 -88.9903595,35.2035206,0 -88.9902394,35.2035283,0 -88.9901190,35.2035396,0 -88.9899950,35.2035539,0 -88.9898690,35.2035654,0 -88.9897468,35.2035690,0 -88.9896314,35.2035657,0 -88.9895178,35.2035626,0 -88.9893982,35.2035662,0 -88.9892717,35.2035777,0 -88.9891440,35.2035926,0 -88.9890192,35.2036060,0 -88.9888976,35.2036159,0 -88.9887774,35.2036242,0 -88.9886581,35.2036337,0 -88.9885414,35.2036456,0 -88.9884260,35.2036580,0 -88.9883059,35.2036685,0 -88.9881790,35.2036773,0 -88.9880482,35.2036857,0 -88.9879196,35.2036940,0 -88.9877970,35.2037013,0 -88.9876807,35.2037078,0 -88.9875670,35.2037166,0 -88.9874508,35.2037296,0 -88.9873289,35.2037440,0 -88.9872036,35.2037543,0 -88.9870805,35.2037578,0 -88.9869642,35.2037565,0 -88.9868545,35.2037552,0 -88.9867460,35.2037575,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>LT-25-33</name>
<description>Final harvest, S part</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>SP</value></Data>
<Data name="method"><value>Drone ortho</value></Data>
<Data name="collected"><value>2025-11-18</value></Data>
<Data name="by"><value>E. Vasquez</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-88.9753184,35.1839861,0 -88.9753307,35.1840743,0 -88.9753415,35.1841649,0 -88.9753544,35.1842618,0 -88.9753664,35.1843644,0 -88.9753732,35.1844696,0 -88.9753762,35.1845754,0 -88.9753825,35.1846807,0 -88.9753954,35.1847848,0 -88.9754111,35.1848873,0 -88.9754233,35.1849884,0 -88.9754286,35.1850895,0 -88.9754293,35.1851919,0 -88.9754344,35.1852959,0 -88.9754508,35.1853998,0 -88.9754732,35.1855001,0 -88.9754897,35.1855957,0 -88.9754939,35.1856900,0 -88.9754898,35.1857859,0 -88.9754881,35.1858843,0 -88.9754966,35.1859847,0 -88.9755148,35.1860844,0 -88.9755368,35.1861803,0 -88.9755574,35.1862739,0 -88.9755734,35.1863700,0 -88.9755831,35.1864706,0 -88.9755880,35.1865725,0 -88.9755890,35.1866735,0 -88.9755883,35.1867724,0 -88.9755917,35.1868681,0 -88.9756038,35.1869613,0 -88.9756238,35.1870534,0 -88.9756484,35.1871455,0 -88.9756722,35.1872404,0 -88.9756881,35.1873412,0 -88.9757626,35.1873797,0 -88.9757267,35.1874388,0 -88.9755985,35.1874468,0 -88.9754761,35.1874483,0 -88.9753619,35.1874652,0 -88.9752515,35.1874819,0 -88.9751360,35.1874959,0 -88.9750104,35.1875123,0 -88.9748789,35.1875262,0 -88.9747512,35.1875393,0 -88.9746288,35.1875510,0 -88.9745054,35.1875633,0 -88.9743792,35.1875830,0 -88.9742530,35.1876050,0 -88.9741319,35.1876267,0 -88.9740155,35.1876461,0 -88.9739008,35.1876639,0 -88.9737869,35.1876826,0 -88.9736739,35.1876900,0 -88.9735609,35.1876838,0 -88.9734457,35.1876774,0 -88.9733248,35.1876764,0 -88.9731978,35.1876758,0 -88.9730684,35.1876699,0 -88.9729422,35.1876627,0 -88.9728237,35.1876577,0 -88.9727134,35.1876595,0 -88.9726070,35.1876712,0 -88.9724966,35.1876803,0 -88.9723774,35.1876757,0 -88.9722508,35.1876686,0 -88.9721228,35.1876739,0 -88.9719972,35.1876870,0 -88.9718748,35.1877041,0 -88.9717542,35.1877170,0 -88.9716345,35.1877217,0 -88.9715150,35.1877286,0 -88.9713959,35.1877457,0 -88.9712768,35.1877638,0 -88.9711582,35.1877716,0 -88.9710397,35.1877728,0 -88.9709198,35.1877778,0 -88.9707952,35.1877802,0 -88.9706669,35.1877787,0 -88.9705403,35.1877803,0 -88.9704174,35.1877742,0 -88.9702983,35.1877675,0 -88.9701832,35.1877759,0 -88.9700698,35.1877911,0 -88.9699546,35.1878094,0 -88.9698348,35.1878256,0 -88.9697134,35.1878414,0 -88.9695947,35.1878554,0 -88.9694766,35.1878645,0 -88.9693537,35.1878774,0 -88.9692240,35.1878958,0 -88.9690926,35.1879162,0 -88.9689649,35.1879338,0 -88.9688421,35.1879472,0 -88.9687243,35.1879561,0 -88.9686888,35.1878709,0 -88.9686717,35.1877667,0 -88.9686582,35.1876584,0 -88.9686403,35.1875502,0 -88.9686111,35.1874466,0 -88.9685803,35.1873460,0 -88.9685449,35.1872483,0 -88.9684964,35.1871567,0 -88.9684455,35.1870717,0 -88.9684051,35.1869890,0 -88.9683775,35.1869017,0 -88.9683540,35.1868070,0 -88.9683368,35.1867059,0 -88.9683147,35.1866057,0 -88.9682860,35.1865077,0 -88.9682508,35.1864091,0 -88.9682164,35.1863077,0 -88.9682002,35.1862044,0 -88.9681888,35.1861042,0 -88.9681731,35.1860083,0 -88.9681475,35.1859150,0 -88.9681225,35.1858214,0 -88.9681096,35.1857261,0 -88.9680995,35.1856303,0 -88.9680833,35.1855335,0 -88.9680628,35.1854354,0 -88.9680469,35.1853361,0 -88.9680317,35.1852358,0 -88.9680129,35.1851323,0 -88.9679928,35.1850248,0 -88.9679775,35.1849169,0 -88.9679641,35.1848149,0 -88.9679527,35.1847199,0 -88.9679424,35.1846293,0 -88.9679329,35.1845396,0 -88.9680572,35.1845343,0 -88.9681806,35.1845214,0 -88.9683016,35.1845057,0 -88.9684199,35.1844932,0 -88.9685363,35.1844841,0 -88.9686526,35.1844752,0 -88.9687687,35.1844665,0 -88.9688815,35.1844586,0 -88.9689913,35.1844510,0 -88.9691039,35.1844422,0 -88.9692241,35.1844327,0 -88.9693527,35.1844245,0 -88.9694873,35.1844194,0 -88.9696240,35.1844162,0 -88.9697561,35.1844122,0 -88.9698770,35.1844062,0 -88.9699851,35.1843974,0 -88.9700882,35.1843852,0 -88.9701976,35.1843708,0 -88.9703181,35.1843572,0 -88.9704451,35.1843467,0 -88.9705730,35.1843403,0 -88.9706994,35.1843356,0 -88.9708221,35.1843289,0 -88.9709397,35.1843182,0 -88.9710557,35.1843036,0 -88.9711768,35.1842878,0 -88.9713042,35.1842750,0 -88.9714338,35.1842666,0 -88.9715625,35.1842599,0 -88.9716904,35.1842505,0 -88.9718168,35.1842382,0 -88.9719394,35.1842282,0 -88.9720565,35.1842240,0 -88.9721704,35.1842227,0 -88.9722871,35.1842180,0 -88.9724110,35.1842083,0 -88.9725396,35.1841960,0 -88.9726656,35.1841835,0 -88.9727852,35.1841700,0 -88.9728997,35.1841553,0 -88.9730138,35.1841442,0 -88.9731303,35.1841397,0 -88.9732479,35.1841395,0 -88.9733643,35.1841388,0 -88.9734817,35.1841346,0 -88.9736043,35.1841267,0 -88.9737316,35.1841152,0 -88.9738585,35.1840999,0 -88.9739814,35.1840816,0 -88.9740997,35.1840638,0 -88.9742149,35.1840499,0 -88.9743294,35.1840402,0 -88.9744473,35.1840341,0 -88.9745695,35.1840324,0 -88.9746930,35.1840347,0 -88.9748150,35.1840351,0 -88.9749374,35.1840284,0 -88.9750632,35.1840168,0 -88.9751918,35.1840032,0 -88.9753184,35.1839861,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>LT-25-34</name>
<description>Final harvest, middle</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>WO</value></Data>
<Data name="method"><value>GPS walk</value></Data>
<Data name="collected"><value>2025-11-10</value></Data>
<Data name="by"><value>D. Garza</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-89.4529414,35.1351310,0 -89.4527629,35.1351372,0 -89.4525771,35.1351321,0 -89.4523819,35.1351221,0 -89.4521791,35.1351144,0 -89.4519801,35.1351043,0 -89.4517951,35.1350933,0 -89.4516215,35.1350730,0 -89.4514430,35.1350440,0 -89.4512495,35.1350164,0 -89.4510554,35.1349757,0 -89.4508749,35.1349230,0 -89.4507000,35.1348942,0 -89.4505189,35.1348839,0 -89.4503282,35.1348821,0 -89.4501358,35.1348828,0 -89.4500279,35.1348326,0 -89.4500648,35.1346879,0 -89.4501009,35.1345359,0 -89.4501282,35.1343831,0 -89.4501102,35.1342328,0 -89.4501218,35.1340873,0 -89.4501320,35.1339402,0 -89.4501302,35.1337871,0 -89.4501339,35.1336272,0 -89.4500938,35.1334698,0 -89.4500565,35.1333164,0 -89.4500254,35.1331650,0 -89.4499939,35.1330121,0 -89.4499559,35.1328603,0 -89.4499376,35.1327138,0 -89.4499185,35.1325721,0 -89.4498934,35.1324247,0 -89.4499108,35.1322623,0 -89.4499460,35.1320984,0 -89.4499670,35.1319455,0 -89.4499679,35.1318021,0 -89.4499711,35.1316569,0 -89.4499709,35.1315042,0 -89.4499773,35.1313483,0 -89.4499838,35.1311924,0 -89.4499850,35.1310350,0 -89.4499942,35.1308780,0 -89.4500029,35.1307240,0 -89.4499977,35.1305728,0 -89.4499780,35.1304183,0 -89.4499566,35.1302525,0 -89.4499410,35.1300755,0 -89.4499284,35.1298992,0 -89.4499283,35.1297338,0 -89.4499474,35.1295787,0 -89.4501073,35.1295979,0 -89.4502800,35.1296414,0 -89.4504495,35.1296780,0 -89.4506235,35.1297073,0 -89.4508033,35.1297334,0 -89.4509841,35.1297681,0 -89.4511710,35.1298036,0 -89.4513726,35.1298416,0 -89.4515870,35.1298975,0 -89.4518037,35.1299592,0 -89.4520037,35.1300165,0 -89.4521787,35.1300575,0 -89.4523410,35.1300730,0 -89.4524968,35.1301116,0 -89.4526630,35.1301675,0 -89.4527873,35.1302554,0 -89.4528073,35.1304137,0 -89.4528134,35.1305698,0 -89.4528220,35.1307218,0 -89.4528226,35.1308696,0 -89.4528490,35.1310142,0 -89.4528893,35.1311618,0 -89.4529038,35.1313175,0 -89.4529048,35.1314771,0 -89.4528945,35.1316365,0 -89.4529055,35.1317926,0 -89.4529573,35.1319435,0 -89.4529480,35.1320942,0 -89.4529190,35.1322403,0 -89.4528955,35.1323852,0 -89.4528909,35.1325316,0 -89.4528687,35.1326766,0 -89.4528613,35.1328214,0 -89.4528513,35.1329672,0 -89.4528387,35.1331187,0 -89.4528417,35.1332781,0 -89.4528282,35.1334377,0 -89.4528155,35.1335972,0 -89.4528060,35.1337629,0 -89.4527993,35.1339364,0 -89.4528158,35.1341087,0 -89.4528400,35.1342704,0 -89.4528600,35.1344191,0 -89.4528676,35.1345613,0 -89.4529061,35.1347020,0 -89.4528968,35.1348479,0 -89.4529074,35.1349901,0 -89.4529414,35.1351310,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>LT-25-36</name>
<description>Final harvest, 008 + part 009</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>TB</value></Data>
<Data name="method"><value>Drone ortho</value></Data>
<Data name="collected"><value>2025-11-25</value></Data>
<Data name="by"><value>E. Vasquez</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-89.2035318,34.7595086,0 -89.2035935,34.7595945,0 -89.2036534,34.7596834,0 -89.2037131,34.7597708,0 -89.2037754,34.7598535,0 -89.2038396,34.7599318,0 -89.2039031,34.7600099,0 -89.2039640,34.7600946,0 -89.2040197,34.7601898,0 -89.2040710,34.7602896,0 -89.2041185,34.7603850,0 -89.2041629,34.7604734,0 -89.2042096,34.7605579,0 -89.2042629,34.7606430,0 -89.2043225,34.7607319,0 -89.2043827,34.7608262,0 -89.2044400,34.7609244,0 -89.2044917,34.7610238,0 -89.2045393,34.7611182,0 -89.2045865,34.7612022,0 -89.2046398,34.7612786,0 -89.2046979,34.7613583,0 -89.2047596,34.7614459,0 -89.2048182,34.7615378,0 -89.2048707,34.7616281,0 -89.2049203,34.7617156,0 -89.2049735,34.7618030,0 -89.2050283,34.7618929,0 -89.2050829,34.7619837,0 -89.2051361,34.7620732,0 -89.2051884,34.7621605,0 -89.2052413,34.7622475,0 -89.2052978,34.7623365,0 -89.2053575,34.7624270,0 -89.2054111,34.7625172,0 -89.2054585,34.7626022,0 -89.2055028,34.7626824,0 -89.2055490,34.7627626,0 -89.2055982,34.7628478,0 -89.2056047,34.7629305,0 -89.2054954,34.7629768,0 -89.2053860,34.7630170,0 -89.2052785,34.7630493,0 -89.2051712,34.7630724,0 -89.2050566,34.7630763,0 -89.2049379,34.7630832,0 -89.2048204,34.7631032,0 -89.2047066,34.7631352,0 -89.2045929,34.7631633,0 -89.2044754,34.7631780,0 -89.2043576,34.7631897,0 -89.2042419,34.7632105,0 -89.2041291,34.7632479,0 -89.2040148,34.7632885,0 -89.2039030,34.7633323,0 -89.2037954,34.7633754,0 -89.2036905,34.7634177,0 -89.2035779,34.7634453,0 -89.2034614,34.7634769,0 -89.2033487,34.7635224,0 -89.2032469,34.7635856,0 -89.2031437,34.7636436,0 -89.2030342,34.7636934,0 -89.2029217,34.7637414,0 -89.2028114,34.7637913,0 -89.2027144,34.7638535,0 -89.2026207,34.7639165,0 -89.2025274,34.7639769,0 -89.2024336,34.7640306,0 -89.2023435,34.7640820,0 -89.2022576,34.7641391,0 -89.2021705,34.7642026,0 -89.2020795,34.7642685,0 -89.2019720,34.7643177,0 -89.2018612,34.7643655,0 -89.2017543,34.7644184,0 -89.2016576,34.7644789,0 -89.2015669,34.7645399,0 -89.2014737,34.7645973,0 -89.2013737,34.7646523,0 -89.2012658,34.7647046,0 -89.2011520,34.7647500,0 -89.2010424,34.7647950,0 -89.2009366,34.7648396,0 -89.2008293,34.7648843,0 -89.2007236,34.7649063,0 -89.2006356,34.7648352,0 -89.2005459,34.7647636,0 -89.2004479,34.7646944,0 -89.2003458,34.7646262,0 -89.2002513,34.7645566,0 -89.2001712,34.7644847,0 -89.2001000,34.7644121,0 -89.2000184,34.7643508,0 -89.1999306,34.7642923,0 -89.1998377,34.7642336,0 -89.1997425,34.7641702,0 -89.1996455,34.7641015,0 -89.1995461,34.7640329,0 -89.1994473,34.7639691,0 -89.1993522,34.7639098,0 -89.1992687,34.7638439,0 -89.1991874,34.7637760,0 -89.1990996,34.7637139,0 -89.1990014,34.7636632,0 -89.1988992,34.7636172,0 -89.1987967,34.7635669,0 -89.1986943,34.7635063,0 -89.1985911,34.7634368,0 -89.1984900,34.7633604,0 -89.1983901,34.7632864,0 -89.1982937,34.7632190,0 -89.1982009,34.7631594,0 -89.1981074,34.7631056,0 -89.1980049,34.7630602,0 -89.1979000,34.7630159,0 -89.1978018,34.7629658,0 -89.1977146,34.7629028,0 -89.1976291,34.7628341,0 -89.1975398,34.7627675,0 -89.1974484,34.7627050,0 -89.1973597,34.7626429,0 -89.1972792,34.7625753,0 -89.1971945,34.7625114,0 -89.1970977,34.7624538,0 -89.1969913,34.7624000,0 -89.1968863,34.7623437,0 -89.1967870,34.7622841,0 -89.1966887,34.7622236,0 -89.1965920,34.7621580,0 -89.1965084,34.7620772,0 -89.1964301,34.7619911,0 -89.1963597,34.7619018,0 -89.1962925,34.7618134,0 -89.1962215,34.7617312,0 -89.1961343,34.7616643,0 -89.1960431,34.7616031,0 -89.1959532,34.7615400,0 -89.1958682,34.7614722,0 -89.1957891,34.7614017,0 -89.1957271,34.7613221,0 -89.1956690,34.7612397,0 -89.1956071,34.7611571,0 -89.1955392,34.7610748,0 -89.1954641,34.7609931,0 -89.1955190,34.7609444,0 -89.1956289,34.7609092,0 -89.1957364,34.7608603,0 -89.1958435,34.7608023,0 -89.1959610,34.7607537,0 -89.1960797,34.7607118,0 -89.1961777,34.7606587,0 -89.1962545,34.7605934,0 -89.1963280,34.7605278,0 -89.1964072,34.7604636,0 -89.1964999,34.7604076,0 -89.1966067,34.7603615,0 -89.1967096,34.7603071,0 -89.1967995,34.7602382,0 -89.1968899,34.7601727,0 -89.1969936,34.7601258,0 -89.1970993,34.7600794,0 -89.1972004,34.7600199,0 -89.1973084,34.7599603,0 -89.1974256,34.7599116,0 -89.1975350,34.7598651,0 -89.1976358,34.7598241,0 -89.1977304,34.7597828,0 -89.1978354,34.7597508,0 -89.1979510,34.7597161,0 -89.1980725,34.7596766,0 -89.1981927,34.7596341,0 -89.1983044,34.7595850,0 -89.1984097,34.7595365,0 -89.1985135,34.7594974,0 -89.1986198,34.7594642,0 -89.1987342,34.7594343,0 -89.1988528,34.7594034,0 -89.1989655,34.7593648,0 -89.1990710,34.7593189,0 -89.1991762,34.7592722,0 -89.1992858,34.7592304,0 -89.1993926,34.7591838,0 -89.1994993,34.7591333,0 -89.1996094,34.7590808,0 -89.1997192,34.7590241,0 -89.1998211,34.7589609,0 -89.1999176,34.7588955,0 -89.2000141,34.7588320,0 -89.2001086,34.7587696,0 -89.2001991,34.7587081,0 -89.2002871,34.7586454,0 -89.2003721,34.7585767,0 -89.2004558,34.7585044,0 -89.2005471,34.7584420,0 -89.2006463,34.7583936,0 -89.2007425,34.7583430,0 -89.2008387,34.7582839,0 -89.2009372,34.7582192,0 -89.2010313,34.7581534,0 -89.2011225,34.7580906,0 -89.2012196,34.7580348,0 -89.2013167,34.7579800,0 -89.2014158,34.7579329,0 -89.2015146,34.7578875,0 -89.2016044,34.7578264,0 -89.2016948,34.7577606,0 -89.2018005,34.7577104,0 -89.2019115,34.7576633,0 -89.2020240,34.7576146,0 -89.2021095,34.7576546,0 -89.2021805,34.7577313,0 -89.2022369,34.7578154,0 -89.2022917,34.7579063,0 -89.2023528,34.7580009,0 -89.2024233,34.7580936,0 -89.2024939,34.7581845,0 -89.2025625,34.7582712,0 -89.2026334,34.7583487,0 -89.2027042,34.7584193,0 -89.2027672,34.7584931,0 -89.2028251,34.7585748,0 -89.2028827,34.7586611,0 -89.2029415,34.7587469,0 -89.2030028,34.7588294,0 -89.2030686,34.7589087,0 -89.2031336,34.7589882,0 -89.2031955,34.7590718,0 -89.2032578,34.7591614,0 -89.2033258,34.7592534,0 -89.2033952,34.7593433,0 -89.2034651,34.7594268,0 -89.2035318,34.7595086,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>LT-25-38</name>
<description>Final harvest. Wet pocket walked out</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>CW</value></Data>
<Data name="method"><value>GPS walk</value></Data>
<Data name="collected"><value>2025-12-04</value></Data>
<Data name="by"><value>H. Mendez</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-89.5395876,34.8060640,0 -89.5394036,34.8060128,0 -89.5392219,34.8059643,0 -89.5390632,34.8058920,0 -89.5389159,34.8058111,0 -89.5387628,34.8057324,0 -89.5385965,34.8056538,0 -89.5384136,34.8055844,0 -89.5382265,34.8055148,0 -89.5380344,34.8054693,0 -89.5378458,34.8054358,0 -89.5376637,34.8054287,0 -89.5374882,34.8054484,0 -89.5373123,34.8054635,0 -89.5371247,34.8054698,0 -89.5369248,34.8054718,0 -89.5367246,34.8054777,0 -89.5365335,34.8054934,0 -89.5363472,34.8055182,0 -89.5361569,34.8055450,0 -89.5359615,34.8055617,0 -89.5357668,34.8055619,0 -89.5355787,34.8055541,0 -89.5353997,34.8055449,0 -89.5352282,34.8055416,0 -89.5350591,34.8055471,0 -89.5348838,34.8055586,0 -89.5346979,34.8055694,0 -89.5345061,34.8055724,0 -89.5343260,34.8055219,0 -89.5341529,34.8054708,0 -89.5339816,34.8054255,0 -89.5338027,34.8053862,0 -89.5336317,34.8053196,0 -89.5334679,34.8052426,0 -89.5333630,34.8051470,0 -89.5334177,34.8049952,0 -89.5334491,34.8048351,0 -89.5334598,34.8046645,0 -89.5334738,34.8044895,0 -89.5334910,34.8043192,0 -89.5334838,34.8041583,0 -89.5334591,34.8040065,0 -89.5334078,34.8038629,0 -89.5333715,34.8037223,0 -89.5333609,34.8035790,0 -89.5333714,34.8034298,0 -89.5334056,34.8032787,0 -89.5334762,34.8031384,0 -89.5335398,34.8030047,0 -89.5335990,34.8028681,0 -89.5336771,34.8027242,0 -89.5337611,34.8025682,0 -89.5338230,34.8024024,0 -89.5338812,34.8022473,0 -89.5339388,34.8021092,0 -89.5339775,34.8019753,0 -89.5340104,34.8018385,0 -89.5340499,34.8016953,0 -89.5340896,34.8015414,0 -89.5341185,34.8013776,0 -89.5341230,34.8012111,0 -89.5341150,34.8010491,0 -89.5341669,34.8009024,0 -89.5343607,34.8009116,0 -89.5345409,34.8009099,0 -89.5347105,34.8009042,0 -89.5348841,34.8008949,0 -89.5350707,34.8008732,0 -89.5352699,34.8008412,0 -89.5354746,34.8008218,0 -89.5356685,34.8008067,0 -89.5358426,34.8007941,0 -89.5360033,34.8007741,0 -89.5361674,34.8007469,0 -89.5363466,34.8007206,0 -89.5365367,34.8006980,0 -89.5367241,34.8006788,0 -89.5369039,34.8006730,0 -89.5370795,34.8006694,0 -89.5372588,34.8006569,0 -89.5374441,34.8006261,0 -89.5376313,34.8005747,0 -89.5378191,34.8005416,0 -89.5379987,34.8005180,0 -89.5381718,34.8005057,0 -89.5383445,34.8004849,0 -89.5385217,34.8004474,0 -89.5387107,34.8004175,0 -89.5389145,34.8003945,0 -89.5391284,34.8003898,0 -89.5393343,34.8003837,0 -89.5394439,34.8004455,0 -89.5394387,34.8006106,0 -89.5394390,34.8007773,0 -89.5394474,34.8009443,0 -89.5394545,34.8011103,0 -89.5394606,34.8012706,0 -89.5394725,34.8014239,0 -89.5394858,34.8015763,0 -89.5394950,34.8017322,0 -89.5395059,34.8018897,0 -89.5395214,34.8020438,0 -89.5395331,34.8021927,0 -89.5395374,34.8023351,0 -89.5395418,34.8024727,0 -89.5395546,34.8026137,0 -89.5395736,34.8027647,0 -89.5395861,34.8029229,0 -89.5395834,34.8030834,0 -89.5395738,34.8032469,0 -89.5395715,34.8034127,0 -89.5395804,34.8035747,0 -89.5395945,34.8037279,0 -89.5396088,34.8038708,0 -89.5396201,34.8040077,0 -89.5396249,34.8041486,0 -89.5396238,34.8043013,0 -89.5396231,34.8044644,0 -89.5396250,34.8046302,0 -89.5396235,34.8047920,0 -89.5396166,34.8049492,0 -89.5396123,34.8051050,0 -89.5396176,34.8052597,0 -89.5396350,34.8054106,0 -89.5396685,34.8055595,0 -89.5397152,34.8057119,0 -89.5397584,34.8058674,0 -89.5397613,34.8060082,0 -89.5395876,34.8060640,0</coordinates></LinearRing></outerBoundaryIs>
<innerBoundaryIs><LinearRing><coordinates>-89.5361341,34.8038629,0 -89.5362298,34.8039085,0 -89.5363286,34.8039563,0 -89.5364329,34.8040031,0 -89.5365509,34.8040219,0 -89.5366672,34.8040411,0 -89.5367845,34.8040628,0 -89.5369092,34.8040712,0 -89.5370369,34.8040737,0 -89.5371572,34.8040692,0 -89.5372604,34.8040419,0 -89.5373535,34.8040137,0 -89.5374498,34.8039876,0 -89.5375469,34.8039403,0 -89.5376503,34.8038871,0 -89.5377515,34.8038367,0 -89.5377595,34.8037524,0 -89.5377474,34.8036596,0 -89.5377088,34.8035708,0 -89.5376470,34.8034884,0 -89.5375865,34.8034082,0 -89.5375093,34.8033398,0 -89.5374239,34.8032759,0 -89.5373187,34.8032408,0 -89.5372079,34.8032192,0 -89.5371004,34.8032011,0 -89.5369890,34.8032068,0 -89.5368722,34.8032152,0 -89.5367521,34.8032218,0 -89.5366373,34.8032402,0 -89.5365309,34.8032622,0 -89.5364374,34.8032924,0 -89.5363717,34.8033600,0 -89.5363040,34.8034323,0 -89.5362470,34.8035168,0 -89.5361849,34.8035997,0 -89.5361405,34.8036832,0 -89.5361359,34.8037731,0 -89.5361341,34.8038629,0</coordinates></LinearRing></innerBoundaryIs>
</Polygon>
</Placemark>
<Placemark>
<name>SPB-25-02</name>
<description>SPB spot</description>
<styleUrl>#blk</styleUrl>
<ExtendedData>
<Data name="tract"><value>WO</value></Data>
<Data name="method"><value>GPS walk</value></Data>
<Data name="collected"><value>2025-10-30</value></Data>
<Data name="by"><value>D. Garza</value></Data>
</ExtendedData>
<Polygon>
<outerBoundaryIs><LinearRing><coordinates>-89.4433017,35.1329661,0 -89.4433632,35.1328559,0 -89.4434216,35.1327550,0 -89.4435218,35.1326897,0 -89.4436418,35.1326321,0 -89.4437751,35.1325724,0 -89.4439149,35.1325085,0 -89.4440553,35.1324543,0 -89.4441917,35.1324152,0 -89.4443229,35.1324209,0 -89.4444550,35.1324628,0 -89.4445854,35.1325093,0 -89.4446867,35.1325969,0 -89.4447871,35.1326900,0 -89.4448628,35.1328004,0 -89.4449067,35.1329239,0 -89.4448943,35.1330307,0 -89.4448217,35.1331225,0 -89.4447343,35.1332072,0 -89.4446297,35.1332877,0 -89.4445323,35.1333786,0 -89.4444202,35.1334510,0 -89.4443045,35.1335138,0 -89.4441783,35.1335119,0 -89.4440405,35.1334773,0 -89.4438990,35.1334299,0 -89.4437572,35.1333846,0 -89.4436195,35.1333429,0 -89.4434939,35.1332858,0 -89.4433742,35.1332191,0 -89.4433403,35.1330921,0 -89.4433017,35.1329661,0</coordinates></LinearRing></outerBoundaryIs>
</Polygon>
</Placemark>
</Document>
</kml>
```

## S2\_Coldwater\_clips.zip

[Open the file](inputs/S2_Coldwater_clips.zip) · ZIP archive, 830 KB

```
T16SBD_20250919_B03_10m_clip.tif  (120,849 bytes)
T16SBD_20250919_B04_10m_clip.tif  (119,507 bytes)
T16SBD_20250919_B08_10m_clip.tif  (140,353 bytes)
T16SBD_20250919_B11_20m_clip.tif  (36,245 bytes)
T16SBD_20251218_B03_10m_clip.tif  (126,371 bytes)
T16SBD_20251218_B04_10m_clip.tif  (129,695 bytes)
T16SBD_20251218_B08_10m_clip.tif  (138,847 bytes)
T16SBD_20251218_B11_20m_clip.tif  (37,043 bytes)
README.txt  (400 bytes)
```
