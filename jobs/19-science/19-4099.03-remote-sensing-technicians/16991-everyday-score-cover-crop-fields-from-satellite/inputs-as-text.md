# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fall\_Cover\_Scoring\_Rules.docx

[Open the file](inputs/Fall_Cover_Scoring_Rules.docx) · Word document, 37 KB

*Hazel Fork Watershed Partnership \| PY2027 fall cover cost-share \| Adopted by the board 10/14/2026*

##### 1. What gets scored

Every Active line in the contract register, one score per field. Withdrawn fields are left out of the scores, the acres and the map.

##### 2. Acres

Net acres are the mapped field boundary less anything in the perennial cover layer (waterways and filter strips). We report net acres to one decimal. Contract acres are for our bookkeeping only.

##### 3. Pixels that count

- Take the net area and pull it in 15 m from every edge, including the edges along waterways and strips. A 10 m pixel counts if its centre falls inside what is left.

- A counted pixel is usable if the imagery desk's cloud and shadow mask keeps it. Percent usable is usable pixels over counted pixels.

##### 4. Which image

- Covers that overwinter: use the latest image where the field is at least 70 percent usable.

- Covers that winter-kill (oats, oilseed radish, or a mix of only those two): use only an image taken on or before November 20, and it must be at least 70 percent usable. Later images show frosted tops and score too low.

- A mix with any rye, wheat, ryegrass, rapeseed or clover in it counts as overwintering.

- If no allowed image reaches 70 percent usable, the field is No clear look.

##### 5. Cover test

A usable pixel is covered when its surface-reflectance NDVI is 0.30 or higher. Percent cover is covered pixels over usable pixels. The 0.30 cut comes from our 2024 and 2025 clip plots.

##### 6. Status

| **Code** | **Status**      | **Percent cover** | **Field visit** |
|----------|-----------------|-------------------|-----------------|
| E        | Established     | 75 or more        | No              |
| P        | Partial         | 40 up to 75       | Yes             |
| N        | Not established | Under 40          | Yes             |
| X        | No clear look   | Not scored        | Yes             |

##### 7. Roadside checks

Staff drive a sample of fields in late November. Good lines up with Established, Thin with Partial, Bare with Not established. A roadside look is a cross-check. It does not change a status and it does not stand in for a field visit.

##### 8. Columns in the scored field layer

| **Column** | **What goes in it**                                         |
|------------|-------------------------------------------------------------|
| field_id   | As in the enrolled_fields layer, e.g. HF27-014A             |
| net_ac     | Net acres                                                   |
| img_date   | Date of the image used (yyyy-mm-dd), blank for X            |
| pct_usable | Percent usable on that image; for X, the best allowed image |
| pct_cover  | Percent cover, blank for X                                  |
| status     | E, P, N or X                                                |
| visit      | Y or N                                                      |

The layer stays in Indiana State Plane West, US feet (EPSG:2966), same as the layer we send out.

## HazelFork\_Enrollment\_PY27.gpkg

[Open the file](inputs/HazelFork_Enrollment_PY27.gpkg) · map data, 116 KB

**Table: enrolled\_fields** (48 rows)

| fid | geom | field\_id | gis\_ac | edited |
|---|---|---|---|---|
| 1 | (binary) | HF27-001A | 77.5 | 2026-09-22 |
| 2 | (binary) | HF27-002A | 27.7 | 2026-07-22 |
| 3 | (binary) | HF27-002B | 27.7 | 2026-08-14 |
| 4 | (binary) | HF27-003A | 93.2 | 2026-08-08 |
| 5 | (binary) | HF27-004A | 53.8 | 2026-09-02 |
| 6 | (binary) | HF27-004B | 50.4 | 2026-07-11 |
| 7 | (binary) | HF27-004C | 54.2 | 2026-08-12 |
| 8 | (binary) | HF27-005A | 65.1 | 2026-07-02 |
| 9 | (binary) | HF27-005B | 33.9 | 2026-07-02 |
| 10 | (binary) | HF27-006A | 77.6 | 2026-07-27 |
| 11 | (binary) | HF27-006B | 75.7 | 2026-07-18 |
| 12 | (binary) | HF27-007A | 52.5 | 2026-09-07 |
| 13 | (binary) | HF27-007B | 83.7 | 2026-07-12 |
| 14 | (binary) | HF27-008A | 93.2 | 2026-07-27 |
| 15 | (binary) | HF27-009A | 47.4 | 2026-07-25 |

… (33 more rows in the original file)

**Table: perennial\_cover** (29 rows)

| fid | geom | pc\_id | prac\_code | practice | width\_ft | yr\_built |
|---|---|---|---|---|---|---|
| 1 | (binary) | PC-01 | 412 | Grassed waterway | 40 | 2008 |
| 2 | (binary) | PC-02 | 412 | Grassed waterway | 40 | 2009 |
| 3 | (binary) | PC-03 | 412 | Grassed waterway | 45 | 2009 |
| 4 | (binary) | PC-04 | 412 | Grassed waterway | 50 | 2010 |
| 5 | (binary) | PC-05 | 412 | Grassed waterway | 60 | 2011 |
| 6 | (binary) | PC-06 | 412 | Grassed waterway | 45 | 2011 |
| 7 | (binary) | PC-07 | 412 | Grassed waterway | 40 | 2012 |
| 8 | (binary) | PC-08 | 412 | Grassed waterway | 40 | 2012 |
| 9 | (binary) | PC-09 | 412 | Grassed waterway | 50 | 2013 |
| 10 | (binary) | PC-10 | 393 | Filter strip | 66 | 2013 |
| 11 | (binary) | PC-11 | 412 | Grassed waterway | 50 | 2014 |
| 12 | (binary) | PC-12 | 412 | Grassed waterway | 55 | 2015 |
| 13 | (binary) | PC-13 | 412 | Grassed waterway | 40 | 2015 |
| 14 | (binary) | PC-14 | 412 | Grassed waterway | 50 | 2016 |
| 15 | (binary) | PC-15 | 412 | Grassed waterway | 40 | 2016 |

… (14 more rows in the original file)

**Table: huc12** (3 rows)

| fid | geom | huc12 | name | acres |
|---|---|---|---|---|
| 1 | (binary) | 051201081402 | Headwaters Hazel Fork | 9669 |
| 2 | (binary) | 051201081403 | Bledsoe Run | 6260 |
| 3 | (binary) | 051201081404 | Ross Ditch-Hazel Fork | 18792 |

## PY27\_Contract\_Register.xlsx

[Open the file](inputs/PY27_Contract_Register.xlsx) · Excel workbook, 9 KB

**Sheet: PY27 fall cover**

| Hazel Fork Watershed Partnership |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PY2027 fall cover cost-share: contract register |   |   |   |   |   |   |   |   |   |   |   |   |
| Through 12/08/2026. Operator names kept in the office file. Contract acres exclude waterways and strips. |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract | Fld | Oper no. | FSA farm | Tract | CLU | Contract ac | Cover | Method | Seeded | Prior crop | Status | Notes |
| HF27-001 | A | 128 | 5554 | 932 | 3 | 75.6 | Rye/rapeseed | Broadcast + VT | 2026-10-13 | Corn | Active |   |
| HF27-002 | A | 158 | 3163 | 6632 | 9 | 27.8 | Cereal rye | Drill | 2026-09-29 | Soybeans | Active | Split from B at the tile main |
| HF27-002 | B | 158 | 3163 | 6632 | 12 | 28 | Cereal rye | Aerial | 2026-09-08 | Soybeans | Active |   |
| HF27-003 | A | 164 | 6851 | 6414 | 8 | 88.5 | Cereal rye | Aerial | 2026-09-08 | Soybeans | Active |   |
| HF27-004 | A | 156 | 3537 | 4001 | 8 | 52.5 | Rye/crimson clover | Broadcast + VT | 2026-10-05 | Soybeans | Active |   |
| HF27-004 | B | 156 | 3537 | 4001 | 1 | 50.1 | Rye/crimson clover | Broadcast + VT | 2026-10-07 | Soybeans | Active |   |
| HF27-004 | C | 156 | 3537 | 4001 | 5 | 51.9 | Rye/crimson clover | Broadcast + VT | 2026-10-10 | Corn | Active |   |
| HF27-005 | A | 128 | 3656 | 4868 | 4 | 65.3 | Cereal rye | Aerial | 2026-09-06 | Soybeans | Active |   |
| HF27-005 | B | 128 | 3656 | 4868 | 13 | 32.7 | Cereal rye | Aerial | 2026-09-07 | Corn | Active |   |
| HF27-006 | A | 104 | 1133 | 7484 | 2 | 74.3 | Winter wheat (cover) | Drill | 2026-09-19 | Soybeans | Active |   |
| HF27-006 | B | 104 | 1133 | 7484 | 8 | 74.8 | Winter wheat (cover) | Drill | 2026-10-12 | Soybeans | Active |   |
| HF27-007 | A | 102 | 1334 | 3908 | 6 | 51.1 | Annual ryegrass | Drill | 2026-10-01 | Soybeans | Active |   |
| HF27-007 | B | 102 | 1334 | 3908 | 10 | 81.5 | Annual ryegrass | Drill | 2026-10-08 | Soybeans | Active |   |
| HF27-008 | A | 144 | 4365 | 6427 | 1 | 89.7 | Rye/crimson clover | Aerial | 2026-09-01 | Corn | Active |   |
| HF27-009 | A | 113 | 6742 | 951 | 12 | 44 | Cereal rye | Drill | 2026-10-08 | Corn | Active |   |
| HF27-009 | B | 113 | 6742 | 951 | 4 | 69.6 | Rye/radish | Aerial | 2026-09-04 | Corn | Active |   |
| HF27-010 | A | 118 | 3535 | 2633 | 6 | 87.4 | Winter wheat (cover) | Drill | 2026-10-10 | Corn | Active |   |
| HF27-010 | B | 118 | 3535 | 2633 | 13 | 56.9 | Winter wheat (cover) | Drill | 2026-09-23 | Soybeans | Active |   |
| HF27-011 | A | 127 | 5478 | 3004 | 9 | 63.2 | Rye/crimson clover | Broadcast + VT | 2026-10-02 | Soybeans | Active |   |
| HF27-011 | B | 127 | 5478 | 3004 | 12 | 61.3 | Oats/radish | Drill | 2026-08-20 | Corn silage | Active | After silage |
| HF27-012 | A | 103 | 2269 | 9422 | 1 | 54 | Cereal rye | Drill | 2026-10-12 | Corn | Active |   |
| HF27-013 | A | 129 | 5583 | 9160 | 11 | 65.2 | Cereal rye | Drill | 2026-11-06 | Soybeans | Active | Beans came off late |
| HF27-013 | B | 129 | 5583 | 9160 | 12 | 49.5 | Cereal rye | Drill | 2026-10-03 | Corn | Active |   |
| HF27-014 | A | 179 | 2543 | 7166 | 14 | 38 | Cereal rye | Broadcast + VT | 2026-10-06 | Soybeans | Active |   |
| HF27-014 | B | 179 | 2543 | 7166 | 2 | 74.7 | Cereal rye | Drill | 2026-11-04 | Soybeans | Active |   |
| HF27-015 | A | 139 | 5672 | 5699 | 15 | 70.1 | Cereal rye | Drill | 2026-09-21 | Soybeans | Active |   |
| HF27-015 | B | 139 | 5672 | 5699 | 10 | 26.2 | Oats | Drill | 2026-08-20 | Wheat | Active |   |
| HF27-016 | A | 120 | 2439 | 2064 | 5 | 54.8 | Oats/radish | Drill | 2026-08-19 | Wheat | Active |   |
| HF27-017 | A | 160 | 6640 | 1105 | 1 | 86.3 | Cereal rye | Drill | 2026-10-04 | Soybeans | Active |   |
| HF27-017 | B | 160 | 6640 | 1105 | 8 | 79 | Rye/crimson clover | Aerial | 2026-09-09 | Corn | Active |   |
| HF27-018 | A | 136 | 4460 | 9277 | 3 | 68.2 | Winter wheat (cover) | Drill | 2026-10-09 | Soybeans | Active |   |
| HF27-018 | B | 136 | 4460 | 9277 | 6 | 41.2 | Winter wheat (cover) | Drill | 2026-10-10 | Corn | Active | Filter strip on S side not in acres |
| HF27-019 | A | 150 | 5311 | 8153 | 10 | 75.7 | Rye/radish | Broadcast + VT | 2026-10-06 | Corn | Active | Wet spots in middle |
| HF27-020 | A | 163 | 2027 | 7161 | 1 | 80 | Rye/rapeseed | Drill | 2026-10-13 | Corn | Active | Boundary goes around woodlot |
| HF27-021 | A | 108 | 4177 | 9788 | 2 | 47 | Oilseed radish | Drill | 2026-08-16 | Wheat | Active | After wheat |
| HF27-021 | B | 108 | 4177 | 9788 | 13 | 38.6 | Cereal rye | Aerial | 2026-09-12 | Soybeans | Active |   |
| HF27-022 | A | 147 | 3124 | 6816 | 5 | 88.3 | Cereal rye | Aerial | 2026-09-05 | Soybeans | Active | Flown on same day as B |
| HF27-022 | B | 147 | 3124 | 6816 | 12 | 59.8 | Cereal rye | Aerial | 2026-09-05 | Soybeans | Active |   |
| HF27-023 | A | 138 | 2197 | 8171 | 13 | 64.4 | Annual ryegrass | Aerial | 2026-09-03 | Corn | Active |   |
| HF27-024 | A | 147 | 4411 | 3763 | 14 | 60.2 | Cereal rye | Drill |   | Corn | Withdrawn | Withdrew 10/19, went to wheat for grain |
| HF27-025 | A | 119 | 2797 | 5523 | 3 | 59.1 | Oats/radish | Drill | 2026-08-15 | Corn silage | Active |   |
| HF27-025 | B | 119 | 2797 | 5523 | 1 | 48.1 | Cereal rye | Drill | 2026-10-08 | Soybeans | Active |   |
| HF27-026 | A | 154 | 3140 | 3507 | 3 | 75.3 | Cereal rye | Drill |   | Soybeans | Withdrawn | Withdrew 10/02 |
| HF27-027 | A | 126 | 3990 | 5740 | 15 | 38.1 | Cereal rye | Drill | 2026-09-21 | Soybeans | Active |   |
| HF27-028 | A | 170 | 3243 | 5657 | 7 | 45.3 | Cereal rye | Broadcast | 2026-11-07 | Soybeans | Active | Waiting on seed ticket |
| HF27-029 | A | 165 | 4613 | 2820 | 13 | 74.6 | Oats/radish | Drill | 2026-08-25 | Corn silage | Active | Silage ground |
| HF27-030 | A | 130 | 1538 | 6824 | 12 | 96.5 | Cereal rye | Drill | 2026-09-23 | Soybeans | Active |   |
| HF27-031 | A | 126 | 3168 | 4578 | 7 | 83.5 | Winter wheat (cover) | Broadcast + VT | 2026-10-11 | Corn | Active |   |

## S2\_clips\_T16TEK.zip

[Open the file](inputs/S2_clips_T16TEK.zip) · ZIP archive, 2.6 MB

```
README.txt  (1,533 bytes)
T16TEK_20261112_B04_10m.tif  (537,559 bytes)
T16TEK_20261112_B08_10m.tif  (558,117 bytes)
T16TEK_20261112_SCL_20m.tif  (7,659 bytes)
T16TEK_20261202_B03_10m.tif  (534,577 bytes)
T16TEK_20261202_B04_10m.tif  (545,005 bytes)
T16TEK_20261202_B08_10m.tif  (562,789 bytes)
T16TEK_20261202_SCL_20m.tif  (7,097 bytes)
```

## roadside\_checks\_Nov2026.csv

[Open the file](inputs/roadside_checks_Nov2026.csv) · CSV table, 1 KB

| stop | date | time | observer | lat | lon | looking | field | cover | height\_in | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11/23/2026 | 9:12 | CT | 39.94000 | -86.73410 | E | 16A | Good | 16 | radish smell! |
| 2 | 11/23/2026 | 9:29 | CT | 39.94596 | -86.72947 | S | 2B | Thin | 3 | streaky, plane missed some |
| 3 | 11/23/2026 | 9:45 | CT | 39.95109 | -86.73393 | E | 7B | Thin | 4 | thin along road, ground rises, can't see the back |
| 4 | 11/23/2026 | 10:03 | CT | 39.92463 | -86.71551 | E | 19A | Thin | 4 | ponded middle |
| 5 | 11/23/2026 | 10:18 | CT | 39.93704 | -86.71531 | E | 6A | Good | 8 | nice |
| 6 | 11/23/2026 | 10:33 | CT | 39.94307 | -86.71522 | E | 12A | Good | 5 |   |
| 7 | 11/23/2026 | 10:41 | CT | 39.95487 | -86.71504 | W | 13B | Good | 5 |   |
| 8 | 11/23/2026 | 10:58 | CT | 39.93109 | -86.68911 | S | 4B | Good | 4 |   |
| 9 | 11/23/2026 | 11:16 | CT | 39.93301 | -86.69655 | E | 14B | Bare |   | drill rows just spiking |
| 10 | 11/23/2026 | 11:34 | CT | 39.95105 | -86.69626 | W | 1A | Good | 5 |   |
| 11 | 11/23/2026 | 11:48 | CT | 39.93606 | -86.67767 | E | 22A | Thin | 3 | bare strips, plane again |
| 12 | 11/24/2026 | 9:12 | BR | 39.90244 | -86.72622 | N | 3A | Bare |   | nothing but stubble and waterway |
| 13 | 11/24/2026 | 9:26 | BR | 39.91676 | -86.70690 | N | 9B | Good | 6 | good by the road |
| 14 | 11/24/2026 | 9:42 | BR | 39.90224 | -86.70366 | N | 23A | Thin | 2 | some ryegrass near the waterway |
| 15 | 11/24/2026 | 9:52 | BR | 39.90450 | -86.69700 | E | 17A | Good | 5 |   |
| 16 | 11/24/2026 | 10:01 | BR | 39.91642 | -86.67092 | S | 11B | Good | 14 | tops burnt by frost, still thick |
