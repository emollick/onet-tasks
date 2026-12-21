# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NorthShore\_layer\_notes.txt

[Open the file](inputs/NorthShore_layer_notes.txt) · text, 2 KB

```
NORTH SHORE LICENSE REVIEW: LAYER NOTES
Aaron Mitchell, GIS, 11/16/2026

File:  NorthShore_review_2026-11.gpkg  (GeoPackage, opens in ArcGIS Pro or QGIS)
CRS:   NAD83 / Maryland State Plane, US survey feet (EPSG:2248) for every layer
Acres: take them from the geometry (sq ft / 43,560). I left acreage fields out on purpose
       so nobody picks up the old license numbers.

LAYER             WHAT IT IS                                   SOURCE / DATE
ag_fields         17 licensed fields in 12 tracts. field_id    PFWA, redigitized on 2025
                  is the tract number plus a letter.           orthos
reservoir_pool    Stansfield Reservoir at normal pool, 420 ft  PFWA, 2019 bathymetry
streams           Centerlines. flow_type = Perennial or        NHD, corrected to 2023 lidar
                  Intermittent. Stops at the pool line.
wetlands          NWI and DNR wetlands merged, one polygon     NWI / DNR, pulled 10/2026
                  each. PUBHh = excavated or diked pond.
fema_floodplain   1 percent annual chance floodplain (A, AE)   Effective FIRM, pulled 10/2026
soils_ssurgo      SSURGO map units with farmland class,        NRCS, Sept 2026 refresh
                  hydric rating, K factor and capability
                  class already joined
slope_15plus      Slope 15 percent and over, smoothed,         2023 lidar DEM
                  pieces under 1/4 acre dropped
tree_cover_2024   Tree canopy. Trimmed to the field edges      2024 orthos
                  except where a field has actually grown in.
dnr_sspra         Sensitive Species Project Review Area        MD DNR, pulled 10/2026
roads             County roads and Authority access lanes      PFWA / county
authority_land    Authority property outline, North Shore      PFWA
                  map sheet only

A few things
- The overview PDF is only for finding the fields. It does not show wetlands, soils,
  steep slopes or the DNR area.
- The soil polygons and the lidar slope layer will not line up exactly. The standards go
  by the slope layer for the 15 percent test.
- NS-10B: the NE corner is in trees now. I kept it in the field polygon because it is
  still in the license exhibit. NW corner of NS-02A is the same story.
- The creek runs through NS-05A, NS-05B and NS-12A, so those polygons sit on both banks.
- Reservoir itself is not in the wetlands layer.
```

## NorthShore\_license\_register.xlsx

[Open the file](inputs/NorthShore_license_register.xlsx) · Excel workbook, 11 KB

**Sheet: Licenses**

| North Shore agricultural licenses, expiring February 28, 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Watershed Lands register, printed 11/16/2026. Licensed acres are the figures in the signed agreements. |   |   |   |   |   |   |   |   |   |   |   |
| Tract | License no. | Tract name | Licensee | First issued | Licensed use | Licensed acres | 2026 rate (\$/ac) | 2026 fee (\$) | Renewal request | Request received | Remarks |
| NS-01 | AL-0231 | Church Road | Harrow Lane Farm LLC | 2017-03-01 | Cropland | 51 | 92 | 4692 | Renew as is | 2026-09-14 |   |
| NS-02 | AL-0198 | Pier Field | Twin Silos Dairy LLC | 2012-03-01 | Cropland | 52.5 | 92 | 4830 | Renew as is | 2026-10-02 | Silage corn and rye |
| NS-03 | AL-0199 | Long Point | Twin Silos Dairy LLC | 2012-03-01 | Cropland | 51.5 | 92 | 4738 | Renew as is | 2026-10-02 | Continuous silage corn since 2022 |
| NS-04 | AL-0240 | Schoolhouse | Upperline Grain LLC | 2019-03-01 | Cropland | 62 | 92 | 5704 | Renew as is | 2026-08-27 |   |
| NS-05 | AL-0176 | Cooks Bottom | Meadow Gate Hay &amp; Straw | 2009-03-01 | Hay | 18 | 44 | 792 | Renew as is | 2026-10-19 | Two bottom fields, A and B. One cutting most years |
| NS-06 | AL-0177 | Fox Hollow East | Meadow Gate Hay &amp; Straw | 2009-03-01 | Hay | 54 | 44 | 2376 | Change to Cropland | 2026-10-19 | Letter 10/19: wants corn and soybeans on both fields |
| NS-07 | AL-0252 | Cooks Point | Upperline Grain LLC | 2021-03-01 | Cropland | 50 | 92 | 4600 | Renew as is | 2026-08-27 |   |
| NS-08 | AL-0215 | Tannery | Bellmoor Farms LLC | 2015-03-01 | Cropland | 63 | 92 | 5796 | Renew as is | 2026-09-30 |   |
| NS-09 | AL-0261 | Upper Paddock | Long Paddock Angus LLC | 2022-03-01 | Pasture | 40 | 44 | 1760 | Renew as is | 2026-09-08 | Cow-calf, rotational |
| NS-10 | AL-0228 | Crossroads | Harrow Lane Farm LLC | 2017-03-01 | Cropland | 81.5 | 92 | 7498 | Renew as is | 2026-09-14 | Exhibit still shows NE corner of B as cropland |
| NS-11 | AL-0244 | Cedar Knob | Cobbler Hill Farm | 2019-03-01 | Hay | 26 | 44 | 1144 | Change to Cropland | 2026-10-05 | Letter 10/5: wants to rotate corn through the hay |
| NS-12 | AL-0183 | Mill Lot | Cobbler Hill Farm | 2010-03-01 | Cropland | 16 | 92 | 1472 | Renew as is | 2026-10-05 | Sweet corn, pumpkins |
| Total |   |   |   |   |   | 565.5 |   | 45402 |   |   |   |

**Sheet: Inspections**

| Tract | Date | Type | Inspector | Crop or cover | Finding | Action | Status |
|---|---|---|---|---|---|---|---|
| NS-01 | 2024-04-09 | Annual | D. Woods | Rye cover | No issues. Cover good. | None | Closed |
| NS-02 | 2024-04-09 | Annual | D. Woods | Rye cover | NW corner grown up in sumac and locust, not planted for years. | Note for next exhibit | Closed |
| NS-03 | 2024-04-10 | Annual | D. Woods | Corn stubble | Little residue. Short rills near the SE corner, under 3 in. deep. | Asked licensee to leave more residue | Closed |
| NS-04 | 2024-04-11 | Annual | L. Lawson | Soybean stubble | Wet swale in B left unplanted. Fine. | None | Closed |
| NS-05 | 2024-04-16 | Annual | D. Woods | Hay | Debris line from January high water across most of B. | None | Closed |
| NS-06 | 2024-04-16 | Annual | D. Woods | Hay | Good stand. Wet spot in A cut around. | None | Closed |
| NS-07 | 2024-04-17 | Annual | L. Lawson | Wheat | No issues. Thin, droughty spots on the knoll. | None | Closed |
| NS-08 | 2024-04-18 | Annual | L. Lawson | Rye cover | No issues. | None | Closed |
| NS-09 | 2024-04-18 | Annual | L. Lawson | Pasture | Good cover. Fence sound. | None | Closed |
| NS-10 | 2024-04-23 | Annual | D. Woods | Corn stubble | A fine. NE corner of B is pole-size poplar now. | Note for next exhibit | Closed |
| NS-11 | 2024-04-23 | Annual | D. Woods | Hay | Stand thinning on the shallow ground. | None | Closed |
| NS-12 | 2024-04-24 | Annual | L. Lawson | Bare, prepared | Tilled to within about 30 ft of Fox Hollow Branch. | Asked licensee to pull back | Closed |
| NS-01 | 2025-04-08 | Annual | D. Woods | Corn stubble | No issues. | None | Closed |
| NS-02 | 2025-04-08 | Annual | D. Woods | Rye cover | No issues. NW corner same as 2024. | None | Closed |
| NS-03 | 2025-04-08 | Annual | D. Woods | Corn stubble | Gully in the draw at the SE corner, about 110 ft long and 14 in. deep, running toward the reservoir. | Notice of deficiency 25-03 sent 4/14 | Open |
| NS-04 | 2025-04-10 | Annual | L. Lawson | Wheat | No issues. | None | Closed |
| NS-05 | 2025-04-15 | Annual | D. Woods | Hay | A and B both wet. B under water twice since January per licensee. | None | Closed |
| NS-06 | 2025-04-15 | Annual | D. Woods | Hay | Good stand. | None | Closed |
| NS-07 | 2025-04-16 | Annual | L. Lawson | Soybean stubble | No issues. | None | Closed |
| NS-08 | 2025-04-16 | Annual | L. Lawson | Corn stubble | Manure stacked at the W edge, about 60 ft from Tannery Run. | Notice of deficiency 25-05 sent 4/21 | Open |
| NS-09 | 2025-04-22 | Annual | L. Lawson | Pasture | No issues. | None | Closed |
| NS-10 | 2025-04-22 | Annual | D. Woods | Rye cover | No issues. Steep bank in B kept in sod. | None | Closed |
| NS-11 | 2025-04-23 | Annual | D. Woods | Hay | Reseeded last fall, fair catch. | None | Closed |
| NS-12 | 2025-04-23 | Annual | L. Lawson | Rye cover | Pulled back from the creek as asked. | None | Closed |
| NS-08 | 2025-06-18 | Follow-up | L. Lawson | Corn | Stack moved to the licensee's own farm. Area seeded. | 25-05 closed | Closed |
| NS-03 | 2025-06-19 | Follow-up | D. Woods | Corn | Gully disked in and planted through. No lasting repair. | 25-03 left open, recheck in spring | Open |
| NS-01 | 2026-04-07 | Annual | D. Woods | Soybean stubble | No issues. | None | Closed |
| NS-02 | 2026-04-07 | Annual | D. Woods | Rye cover | No issues. | None | Closed |
| NS-03 | 2026-04-07 | Annual | D. Woods | Corn stubble | Same draw at the SE corner has opened again, now about 160 ft long and 20 in. deep. Fresh sediment fan at the pool edge below it. | Notice of deficiency 26-02 sent 4/10 | Open |
| NS-04 | 2026-04-09 | Annual | L. Lawson | Corn stubble | No issues. | None | Closed |
| NS-05 | 2026-04-14 | Annual | D. Woods | Hay | B not cut in 2025. Mostly reed canarygrass. | None | Closed |
| NS-06 | 2026-04-14 | Annual | D. Woods | Hay | Good stand, both fields. | None | Closed |
| NS-07 | 2026-04-15 | Annual | L. Lawson | Rye cover | No issues. | None | Closed |
| NS-08 | 2026-04-15 | Annual | L. Lawson | Rye cover | No issues. No stacking seen. | None | Closed |
| NS-09 | 2026-04-21 | Annual | L. Lawson | Pasture | No issues. | None | Closed |
| NS-10 | 2026-04-21 | Annual | D. Woods | Corn stubble | No issues. Trees in NE corner of B about 4 acres. | None | Closed |
| NS-11 | 2026-04-22 | Annual | D. Woods | Hay | Good stand below, thin on the knob. | None | Closed |
| NS-12 | 2026-04-22 | Annual | L. Lawson | Bare, prepared | A few rills on the slope on the east side. First time seen. | Asked licensee to seed cover after harvest | Closed |
| NS-03 | 2026-09-22 | Follow-up | D. Woods | Silage corn, cut | No repair made. Licensee says he will get to it after harvest. | 26-02 stays open | Open |

**Sheet: Fee rates**

| License year | Starts | Cropland (\$/ac) | Hay and Pasture (\$/ac) | Source |
|---|---|---|---|---|
| 2024 | 2024-03-01 | 90 | 43 | Resolution 2023-31 |
| 2025 | 2025-03-01 | 90 | 43 | Resolution 2024-28 |
| 2026 | 2026-03-01 | 92 | 44 | Resolution 2025-30 |
| 2027 | 2027-03-01 | 95 | 46 | Resolution 2026-27 |

## NorthShore\_overview\_map\_11x17.pdf

[Open the file](inputs/NorthShore_overview_map_11x17.pdf) · PDF, 138 KB

```
NS-01A
NS-01B
NS-02A
NS-03A
NS-04ANS-04B
NS-06A
NS-06B
NS-07A
NS-08A
NS-09A
NS-10A
NS-10B
NS-11A
N
0
2,000
4,000
feet
North Shore agricultural license fields: overview
Patapsco Forks Water Authority  |  GIS  |  11/16/2026  AM
NAD83 Maryland State Plane, US survey feet (EPSG:2248). For locating fields only. Wetlands, soils, steep slopes and DNR review area are in the GeoPackage, not shown here.
Licensed field
Reservoir, normal pool (420 ft)
FEMA 1% floodplain
Tree cover 2024
Authority land
Perennial stream
Intermittent stream
County road
Authority access lane
```

## NorthShore\_review\_2026-11.gpkg

[Open the file](inputs/NorthShore_review_2026-11.gpkg) · map data, 628 KB

**Table: ag\_fields** (17 rows)

| fid | geom | field\_id | tract\_id | tract\_name |
|---|---|---|---|---|
| 1 | (binary) | NS-01A | NS-01 | Church Road |
| 2 | (binary) | NS-01B | NS-01 | Church Road |
| 3 | (binary) | NS-02A | NS-02 | Pier Field |
| 4 | (binary) | NS-03A | NS-03 | Long Point |
| 5 | (binary) | NS-04A | NS-04 | Schoolhouse |
| 6 | (binary) | NS-04B | NS-04 | Schoolhouse |
| 7 | (binary) | NS-05A | NS-05 | Cooks Bottom |
| 8 | (binary) | NS-05B | NS-05 | Cooks Bottom |
| 9 | (binary) | NS-06A | NS-06 | Fox Hollow East |
| 10 | (binary) | NS-06B | NS-06 | Fox Hollow East |
| 11 | (binary) | NS-07A | NS-07 | Cooks Point |
| 12 | (binary) | NS-08A | NS-08 | Tannery |
| 13 | (binary) | NS-09A | NS-09 | Upper Paddock |
| 14 | (binary) | NS-10A | NS-10 | Crossroads |
| 15 | (binary) | NS-10B | NS-10 | Crossroads |

… (2 more rows in the original file)

**Table: reservoir\_pool** (1 rows)

| fid | geom | name | pool\_elev\_ft |
|---|---|---|---|
| 1 | (binary) | Stansfield Reservoir | 420 |

**Table: streams** (12 rows)

| fid | geom | stream\_id | gnis\_name | flow\_type |
|---|---|---|---|---|
| 1 | (binary) | ST-01 | Tannery Run | Perennial |
| 2 | (binary) | ST-02 | Fox Hollow Branch | Perennial |
| 3 | (binary) | ST-03 | Cooks Branch | Perennial |
| 4 | (binary) | ST-04 |   | Intermittent |
| 5 | (binary) | ST-05 |   | Intermittent |
| 6 | (binary) | ST-06 |   | Intermittent |
| 7 | (binary) | ST-07 |   | Intermittent |
| 8 | (binary) | ST-08 |   | Intermittent |
| 9 | (binary) | ST-09 |   | Intermittent |
| 10 | (binary) | ST-10 |   | Intermittent |
| 11 | (binary) | ST-11 |   | Intermittent |
| 12 | (binary) | ST-12 |   | Intermittent |

**Table: wetlands** (17 rows)

| fid | geom | wetland\_id | nwi\_code |
|---|---|---|---|
| 1 | (binary) | W-001 | PEM1C |
| 2 | (binary) | W-002 | PFO1A |
| 3 | (binary) | W-003 | PFO1A |
| 4 | (binary) | W-004 | PFO1/SS1C |
| 5 | (binary) | W-005 | PFO1A |
| 6 | (binary) | W-006 | PUBHh |
| 7 | (binary) | W-007 | PEM1A |
| 8 | (binary) | W-008 | PFO1A |
| 9 | (binary) | W-009 | PSS1C |
| 10 | (binary) | W-010 | PFO1A |
| 11 | (binary) | W-011 | PFO1C |
| 12 | (binary) | W-012 | PEM1A |
| 13 | (binary) | W-013 | PFO1A |
| 14 | (binary) | W-014 | PFO1A |
| 15 | (binary) | W-015 | PUBHh |

… (2 more rows in the original file)

**Table: fema\_floodplain** (3 rows)

| fid | geom | fld\_zone | sfha\_tf |
|---|---|---|---|
| 1 | (binary) | AE | T |
| 2 | (binary) | A | T |
| 3 | (binary) | A | T |

**Table: soils\_ssurgo** (203 rows)

| fid | geom | areasymbol | musym | muname | slope\_r | farmlndcl | hydricrating | hydgrpdcd | kwfact | nirrcapcl | drclassdcd |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 2 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 3 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 4 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 5 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 6 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 7 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 8 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 9 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 10 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 11 | (binary) | MD005 | BaA | Baile silt loam, 0 to 3 percent slopes | 2 | Not prime farmland | Yes | C/D | 0.43 | 5w | Poorly drained |
| 12 | (binary) | MD005 | CeB | Chester silt loam, 3 to 8 percent slopes | 5 | All areas are prime farmland | No | B | 0.37 | 2e | Well drained |
| 13 | (binary) | MD005 | CeB | Chester silt loam, 3 to 8 percent slopes | 5 | All areas are prime farmland | No | B | 0.37 | 2e | Well drained |
| 14 | (binary) | MD005 | CeB | Chester silt loam, 3 to 8 percent slopes | 5 | All areas are prime farmland | No | B | 0.37 | 2e | Well drained |
| 15 | (binary) | MD005 | CeB | Chester silt loam, 3 to 8 percent slopes | 5 | All areas are prime farmland | No | B | 0.37 | 2e | Well drained |

… (188 more rows in the original file)

**Table: slope\_15plus** (49 rows)

| fid | geom | slope\_cls |
|---|---|---|
| 1 | (binary) | 15 pct and over |
| 2 | (binary) | 15 pct and over |
| 3 | (binary) | 15 pct and over |
| 4 | (binary) | 15 pct and over |
| 5 | (binary) | 15 pct and over |
| 6 | (binary) | 15 pct and over |
| 7 | (binary) | 15 pct and over |
| 8 | (binary) | 15 pct and over |
| 9 | (binary) | 15 pct and over |
| 10 | (binary) | 15 pct and over |
| 11 | (binary) | 15 pct and over |
| 12 | (binary) | 15 pct and over |
| 13 | (binary) | 15 pct and over |
| 14 | (binary) | 15 pct and over |
| 15 | (binary) | 15 pct and over |

… (34 more rows in the original file)

**Table: tree\_cover\_2024** (12 rows)

| fid | geom | src\_year |
|---|---|---|
| 1 | (binary) | 2024 |
| 2 | (binary) | 2024 |
| 3 | (binary) | 2024 |
| 4 | (binary) | 2024 |
| 5 | (binary) | 2024 |
| 6 | (binary) | 2024 |
| 7 | (binary) | 2024 |
| 8 | (binary) | 2024 |
| 9 | (binary) | 2024 |
| 10 | (binary) | 2024 |
| 11 | (binary) | 2024 |
| 12 | (binary) | 2024 |

**Table: dnr\_sspra** (1 rows)

| fid | geom | sspra\_id | grp |
|---|---|---|---|
| 1 | (binary) | SS-0417 | 2 |

**Table: roads** (9 rows)

| fid | geom | name | owner |
|---|---|---|---|
| 1 | (binary) | Stansfield Church Road | County |
| 2 | (binary) | Tannery Road | County |
| 3 | (binary) | Cooks Branch Road | County |
| 4 | (binary) | Fox Hollow Road | County |
| 5 | (binary) | Cooks Point Road | County |
| 6 | (binary) | Authority access lane | Authority |
| 7 | (binary) | Authority access lane | Authority |
| 8 | (binary) | Authority access lane | Authority |
| 9 | (binary) | Authority access lane | Authority |

**Table: authority\_land** (1 rows)

| fid | geom | owner |
|---|---|---|
| 1 | (binary) | Patapsco Forks Water Authority |

## WLS-3\_Watershed\_Land\_Use\_Standards\_rev2024-03.pdf

[Open the file](inputs/WLS-3_Watershed_Land_Use_Standards_rev2024-03.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Patapsco Forks Water Authority   WLS-3, rev. March 2024
Page 1
Watershed Land Use Standards
WLS-3. Adopted by Board Resolution 2017-22. Revised March 20, 2024 (Resolution 2024-09).
1. Scope
1.1   These standards apply to Authority-owned watershed land that is under an agricultural license or
proposed for one. They set the land use. They do not set farming practices, which are written
into each licensee's farm plan by the soil conservation district.
1.2   Every license is screened again before it is renewed. License acres in older agreements came from
deeds, tape and farm records. Screening uses GIS acres.
2. Land use designations
Designation
What it allows
Cropland
Annual row crops and small grains, with hay in rotation. Tillage and manure allowed
under the farm plan.
Hay and Pasture
Permanent grass or legume cover, cut or grazed. No annual crops, no tillage except to
reseed, no liquid manure.
Protection
No agricultural license. Held in, or allowed to return to, natural cover.
3. GIS screening
3.1   Protection land. The following is not available for agricultural license, whatever the tract's
designation. Where these overlap, count the land once.
(a) within 300 feet of the reservoir at normal pool
(b) within 100 feet of a perennial stream, measured from the mapped centerline
(c) within 50 feet of an intermittent stream, measured from the mapped centerline
(d) mapped wetlands and ponds, and land within 25 feet of them
(e) the FEMA 1 percent annual chance floodplain
(f) land already in tree cover
3.2   Usable land. What remains of each field after 3.1 is usable. A separate piece of usable land
smaller than 2 acres is not worth licensing and is added to Protection.
3.3   Grass-only and tillable land. Usable land is grass-only where the slope layer shows 15 percent or
more, or where the soil map unit is rated hydric. The rest is tillable. A separate piece of tillable
land smaller than 2 acres is counted as grass-only.

--- page 2 of 2 ---
Patapsco Forks Water Authority   WLS-3, rev. March 2024
Page 2
3.4   Tract result. Add up the fields in the tract, then apply the first line that fits:
Result
Test for the whole tract
Cropland
At least 10 acres tillable, and at least 60 percent of the tillable acres on soils classed as
prime farmland or farmland of statewide importance
Hay and Pasture
At least 5 acres usable
Protection
All other tracts. The whole tract comes out of license.
3.5   In a Cropland tract, the grass-only land is licensed as Hay and Pasture and billed at that rate.
4. From screening to recommendation
4.1   The screening result is the most intensive use allowed on the tract. Staff do not recommend a more
intensive use. That takes a variance from the Board.
4.2   Land now licensed for hay or pasture stays in that use unless the licensee has asked in writing to
change it.
4.3   Staff may recommend a more protective use than the screening result and must say why. An
erosion or runoff problem recorded at the same place in two annual inspections running, and
still open, is ordinarily enough reason to take a tract out of Cropland.
4.4   Where any part of a tract lies in a Sensitive Species Project Review Area, no change to a more
intensive use takes effect until the Maryland DNR Wildlife and Heritage Service has responded
in writing. Until then the license is renewed for the present use. Staff may still recommend the
change, marked as pending DNR.
5. What goes to the Lands Committee
5.1   The staff recommendation covers, for each tract: present use, acres of Protection, grass-only and
tillable land, recommended designation, the reason, and any condition. It includes one map
showing the recommended use of all tracts under review, and the effect on annual license fees.
5.2   Fees are figured on recommended GIS acres by use, rounded to a tenth of an acre, at the rates for
the coming license year. Protection land carries no fee.
5.3   Acres by field are kept in a workbook with the staff recommendation, so that license exhibits can
be prepared from it.
```
