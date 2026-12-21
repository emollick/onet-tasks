# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GS-14\_Reclamation\_Vegetation\_Cover\_Rev4.docx

[Open the file](inputs/GS-14_Reclamation_Vegetation_Cover_Rev4.docx) · Word document, 40 KB

**GS-14 Reclamation Vegetation Cover from Multispectral Flights**

| **Owner**                      | **Approved**         | **Revision** | **Effective** |
|--------------------------------|----------------------|--------------|---------------|
| Amy James, Geospatial Services | Cheryl Cook, Manager | 4            | 2 March 2026  |

#### 1 Purpose

Each mine is flown once a quarter with the multispectral drone. This procedure turns the red and near-infrared reflectance maps into vegetation cover figures for every seeded reclamation parcel, and a list of bare patches for the reseeding crew.

| **Site code** | **Mine**                              | **Flown in**       |
|---------------|---------------------------------------|--------------------|
| SVB           | Savage Branch Mine, Twiggs County     | Feb, May, Aug, Nov |
| BSM           | Big Sandy Mine, Wilkinson County      | Mar, Jun, Sep, Dec |
| DPS           | Deepstep Road Mine, Washington County | Jan, Apr, Jul, Oct |

#### 2 Files for a flight

##### 2.1 Reflectance maps

Two single-band GeoTIFFs exported from Metashape, named SITE_YYYYMMDD_red.tif and SITE_YYYYMMDD_nir.tif. The date in the name is the flight date. Both are unsigned 16-bit, 1 m pixels, NAD83 / UTM zone 17N (EPSG:26917), on one shared grid. The grid origin and size differ from flight to flight.

Panel calibration is done in Metashape before export. Stored values are reflectance × 32768. The value 65535 means no data.

##### 2.2 Parcel layer

SITE_reclamation_parcels.geojson, EPSG:26917, kept up to date by the Reclamation Department. One current layer is used for every flight.

| **Field**  | **Content**                                                                                       |
|------------|---------------------------------------------------------------------------------------------------|
| feat_id    | Parcel or feature number                                                                          |
| feat_type  | PARCEL or EXCLUSION (haul roads, ponds, stockpiles)                                               |
| seed_mix   | Mix used, for information                                                                         |
| seeded_dt  | Date of first seeding. Blank if the parcel has not been seeded                                    |
| reseed_dt  | Date of any later reseeding or overseeding, for information. Age is always counted from seeded_dt |
| release_dt | Date of bond release. Blank if the parcel is still under bond                                     |
| notes      | Free text                                                                                         |

#### 3 Procedure

##### 3.1 Check the pair

Both bands must be present and must have the same size, origin, pixel size and coordinate system, and the coordinate system must be EPSG:26917. If not, stop and return the flight to the processing queue.

##### 3.2 Index and classes

Convert both bands to reflectance and calculate NDVI = (NIR − Red) / (NIR + Red).

A pixel is Unclassified if either band is no data, or if NIR reflectance is below 0.08 (deep shadow or standing water). Every other pixel is Bare, Sparse or Established by the season of the flight date:

| **Season** | **Flight dates**       | **Bare**     | **Sparse**      | **Established** |
|------------|------------------------|--------------|-----------------|-----------------|
| Growing    | 1 April to 31 October  | NDVI \< 0.25 | 0.25 to \< 0.50 | NDVI ≥ 0.50     |
| Dormant    | 1 November to 31 March | NDVI \< 0.17 | 0.17 to \< 0.32 | NDVI ≥ 0.32     |

##### 3.3 Parcels to report

Report a parcel if its seeded_dt is on or before the flight date and it had not been released by the flight date (release_dt blank or later than the flight date).

A pixel belongs to a parcel when its center falls inside the polygon. Pixels whose center falls inside any EXCLUSION feature are taken out. What remains is the reportable area.

##### 3.4 Parcel figures

- Classified % = classified pixels (Bare + Sparse + Established) ÷ reportable pixels.

- Mean NDVI is taken over classified pixels.

- Cover % = (Established + ½ × Sparse) ÷ classified pixels.

- Age is in completed months from seeded_dt to the flight date.

- 1 acre = 4,046.86 m².

##### 3.5 Bare patches

Within each parcel, group Bare pixels that touch along a side or at a corner. Groups of 100 m² or more are listed as bare patches. Patches do not carry across parcel lines. Number them within the parcel from largest to smallest (R07-B01, R07-B02 …) and give the mean easting and northing of the pixel centers; crews carry UTM receivers.

##### 3.6 Cover target and status

| **Age at flight, completed months** | **Target cover %** |
|-------------------------------------|--------------------|
| Under 6                             | None               |
| 6 to 17                             | 50                 |
| 18 to 35                            | 70                 |
| 36 and over                         | 85                 |

Take the first status that applies. Test against unrounded figures.

| **Order** | **Status**  | **When**                          |
|-----------|-------------|-----------------------------------|
| 1         | RE-FLY      | Classified % is below 85          |
| 2         | NEW         | No target at this age             |
| 3         | BELOW       | Cover % is below target           |
| 4         | SPOT REPAIR | Any bare patch of 0.10 ac or more |
| 5         | MEETS       | Everything else                   |

#### 4 Products

Workbook, SITE_YYYYMMDD_cover.xlsx. Sheet “Parcels” has one row per reported parcel in parcel order, then a SITE row worked from all reportable pixels together (no age, target or status). Sheet “Bare patches” has one row per patch. Headings and column order are as in previous workbooks. Acres to two decimals, percentages to one, NDVI to three, coordinates to 0.1 m.

Class raster, SITE_YYYYMMDD_class.tif. Unsigned 8-bit GeoTIFF on the grid and coordinate system of the flight: 1 Bare, 2 Sparse, 3 Established, 4 Unclassified, 0 outside the reportable area (set as no data).

#### 5 Agreement between runs

Two runs of the same flight agree when, for every parcel, acreages are within 0.05 ac, percentages within 0.5 point and mean NDVI within 0.005, the status is the same, and the same patches are listed with areas within 5 m².

#### 6 Revisions

| **Rev** | **Date**         | **Change**                                                                     |
|---------|------------------|--------------------------------------------------------------------------------|
| 1       | 14 May 2023      | First issue                                                                    |
| 2       | 9 January 2024   | Unclassified rule added for winter shadow                                      |
| 3       | 20 November 2024 | Bare patch list added at request of H. Mensah                                  |
| 4       | 2 March 2026     | Dormant season thresholds reset from January and February line-point transects |

## SVB\_20260813\_cover.xlsx

[Open the file](inputs/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB

**Sheet: Parcels**

| Savage Branch Mine: reclamation vegetation cover |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flight SVB\_20260813   Season: Growing   Processed by R. Silva, 2026-08-19, GS-14 Rev 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parcel | Seeded | Age (mo) | Target cover % | Reportable ac | Classified % | Mean NDVI | Bare ac | Sparse ac | Established ac | Cover % | Bare patches | Largest patch ac | Status |
| R01 | 2021-10-18 | 57 | 85 | 3.41 | 100 | 0.719 | 0 | 0.01 | 3.4 | 99.9 | 0 | 0 | MEETS |
| R02 | 2022-03-09 | 53 | 85 | 4.16 | 100 | 0.652 | 0.03 | 0.18 | 3.95 | 97.2 | 1 | 0.03 | MEETS |
| R03 | 2022-11-02 | 45 | 85 | 3.04 | 100 | 0.583 | 0.16 | 0.66 | 2.22 | 83.9 | 1 | 0.12 | BELOW |
| R04 | 2023-10-24 | 33 | 70 | 2.76 | 100 | 0.512 | 0.01 | 1.05 | 1.7 | 80.7 | 0 | 0 | MEETS |
| R05 | 2024-03-20 | 28 | 70 | 3.05 | 100 | 0.54 | 0.25 | 0.73 | 2.07 | 79.9 | 2 | 0.17 | SPOT REPAIR |
| R06 | 2024-10-15 | 21 | 70 | 3.3 | 97.8 | 0.492 | 0.06 | 1.4 | 1.76 | 76.3 | 1 | 0.04 | MEETS |
| R07 | 2025-03-11 | 17 | 50 | 5.22 | 100 | 0.396 | 0.59 | 3.4 | 1.23 | 56.2 | 5 | 0.18 | SPOT REPAIR |
| R08 | 2025-04-02 | 16 | 50 | 4.15 | 100 | 0.483 | 0.21 | 2.03 | 1.91 | 70.6 | 3 | 0.08 | MEETS |
| R09 | 2025-10-21 | 9 | 50 | 4.05 | 100 | 0.36 | 0.82 | 2.67 | 0.56 | 46.8 | 4 | 0.3 | BELOW |
| R10 | 2025-10-29 | 9 | 50 | 3.88 | 100 | 0.398 | 0.46 | 2.49 | 0.93 | 56 | 5 | 0.12 | SPOT REPAIR |
| R11 | 2026-03-17 | 4 |   | 5.01 | 100 | 0.244 | 2.81 | 2.19 | 0.01 | 22.1 | 5 | 2.22 | NEW |
| R13 | 2025-09-30 | 10 | 50 | 5.24 | 100 | 0.417 | 0.36 | 3.61 | 1.27 | 58.7 | 5 | 0.1 | SPOT REPAIR |
| SITE |   |   |   | 47.26 | 99.8 | 0.467 | 5.74 | 20.42 | 21.03 | 66.2 | 32 | 2.22 |   |

**Sheet: Bare patches**

| Savage Branch Mine: reclamation vegetation cover, bare patches |   |   |   |   |   |
|---|---|---|---|---|---|
| Flight SVB\_20260813   Season: Growing   Processed by R. Silva, 2026-08-19, GS-14 Rev 4 |   |   |   |   |   |
| Patch | Parcel | Area m2 | Area ac | Easting | Northing |
| R02-B01 | R02 | 118 | 0.03 | 273612 | 3,623,189.80 |
| R03-B01 | R03 | 504 | 0.12 | 273686 | 3,623,198.20 |
| R05-B01 | R05 | 701 | 0.17 | 273944 | 3623217 |
| R05-B02 | R05 | 261 | 0.06 | 273911 | 3,623,142.10 |
| R06-B01 | R06 | 163 | 0.04 | 273418 | 3,623,061.30 |
| R07-B01 | R07 | 732 | 0.18 | 273679 | 3,623,093.10 |
| R07-B02 | R07 | 567 | 0.14 | 273528 | 3,623,117.70 |
| R07-B03 | R07 | 473 | 0.12 | 273591 | 3,623,035.40 |
| R07-B04 | R07 | 161 | 0.04 | 273533 | 3623036 |
| R07-B05 | R07 | 153 | 0.04 | 273665 | 3,623,036.40 |
| R08-B01 | R08 | 331 | 0.08 | 273732 | 3,623,013.40 |
| R08-B02 | R08 | 317 | 0.08 | 273824 | 3,623,087.10 |
| R08-B03 | R08 | 148 | 0.04 | 273760 | 3,623,099.50 |
| R09-B01 | R09 | 1212 | 0.3 | 273938 | 3,623,026.20 |
| R09-B02 | R09 | 1006 | 0.25 | 273886 | 3623075 |
| R09-B03 | R09 | 817 | 0.2 | 273904 | 3,622,991.50 |
| R09-B04 | R09 | 226 | 0.06 | 273859 | 3622974 |
| R10-B01 | R10 | 493 | 0.12 | 273450 | 3,622,977.30 |
| R10-B02 | R10 | 469 | 0.12 | 273390 | 3,622,999.20 |
| R10-B03 | R10 | 416 | 0.1 | 273398 | 3,622,917.60 |
| R10-B04 | R10 | 200 | 0.05 | 273430 | 3,622,881.10 |
| R10-B05 | R10 | 134 | 0.03 | 273417 | 3,623,011.40 |
| R11-B01 | R11 | 8981 | 2.22 | 273588 | 3,622,911.30 |
| R11-B02 | R11 | 1371 | 0.34 | 273540 | 3,622,957.40 |
| R11-B03 | R11 | 466 | 0.12 | 273531 | 3,622,992.70 |
| R11-B04 | R11 | 159 | 0.04 | 273612 | 3,622,978.30 |
| R11-B05 | R11 | 150 | 0.04 | 273509 | 3,622,979.20 |
| R13-B01 | R13 | 424 | 0.1 | 273868 | 3,622,921.20 |
| R13-B02 | R13 | 302 | 0.07 | 273840 | 3,622,860.50 |
| R13-B03 | R13 | 226 | 0.06 | 273848 | 3,622,954.70 |
| R13-B04 | R13 | 181 | 0.04 | 273885 | 3,622,831.50 |
| R13-B05 | R13 | 131 | 0.03 | 273876 | 3,622,865.60 |

## SVB\_20260813\_nir.tif

[Open the file](inputs/SVB_20260813_nir.tif) · picture, 477 KB

Picture, 684 x 526 pixels (477 KB).

## SVB\_20260813\_red.tif

[Open the file](inputs/SVB_20260813_red.tif) · picture, 468 KB

Picture, 684 x 526 pixels (468 KB).

## SVB\_20261112\_nir.tif

[Open the file](inputs/SVB_20261112_nir.tif) · picture, 464 KB

Picture, 694 x 538 pixels (464 KB).

## SVB\_20261112\_red.tif

[Open the file](inputs/SVB_20261112_red.tif) · picture, 460 KB

Picture, 694 x 538 pixels (460 KB).

## SVB\_reclamation\_parcels.geojson

[Open the file](inputs/SVB_reclamation_parcels.geojson) · map data, 16 KB

```
{"type":"FeatureCollection","name":"SVB_reclamation_parcels","crs":{"type":"name","properties":{"name":"urn:ogc:def:crs:EPSG::26917"}},"features":[
{"type": "Feature", "id": 1, "properties": {"feat_id": "R01", "feat_type": "PARCEL", "seed_mix": "Loblolly / bermuda", "seeded_dt": "2021-10-18", "reseed_dt": null, "release_dt": "2026-10-06", "notes": "Bond release approved, EPD letter 10/6/26"}, "geometry": {"type": "Polygon", "coordinates": [[[273393.73, 3623193.25], [273418.59, 3623188.33], [273440.47, 3623183.24], [273462.68, 3623180.86], [273484.56, 3623174.82], [273499.3, 3623172.94], [273499.27, 3623180.59], [273503.37, 3623203.17], [273507.43, 3623223.17], [273513.42, 3623246.64], [273517.59, 3623268.49], [273521.45, 3623291.31], [273523.16, 3623301.3], [273511.75, 3623303.01], [273489.61, 3623309.06], [273467.57, 3623311.54], [273445.86, 3623315.41], [273417.24, 3623320.12], [273415.02, 3623302.49], [273410.7, 3623280.87], [273407.57, 3623258.07], [273403.79, 3623237.27], [273398.53, 3623215.02], [273393.73, 3623193.25]]]}},
{"type": "Feature", "id": 2, "properties": {"feat_id": "R02", "feat_type": "PARCEL", "seed_mix": "Loblolly / bermuda", "seeded_dt": "2022-03-09", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273507.02, 3623170.81], [273530.39, 3623169.57], [273552.1, 3623166.1], [273576.89, 3623164.15], [273598.79, 3623161.76], [273619.79, 3623159.94], [273641.44, 3623157.64], [273644.33, 3623179.59], [273647.09, 3623203.83], [273649.92, 3623225.27], [273649.15, 3623246.8], [273653.18, 3623270.51], [273655.04, 3623283.12], [273644.52, 3623285.11], [273623.04, 3623287.67], [273602.04, 3623292.36], [273577.67, 3623297.31], [273556.89, 3623299.21], [273532.71, 3623304.35], [273530.08, 3623281.23], [273524.33, 3623260.91], [273520.33, 3623238.15], [273515.95, 3623214.98], [273513.07, 3623194.54], [273507.02, 3623170.81]]]}},
{"type": "Feature", "id": 3, "properties": {"feat_id": "R03", "feat_type": "PARCEL", "seed_mix": "Bermuda / clover", "seeded_dt": "2022-11-02", "reseed_dt": "2024-03-12", "release_dt": null, "notes": "Lower bench reseeded"}, "geometry": {"type": "Polygon", "coordinates": [[[273652.36, 3623156.94], [273675.49, 3623152.92], [273696.44, 3623149.05], [273719.84, 3623143.17], [273745.28, 3623138.74], [273749.15, 3623158.55], [273751.95, 3623183.66], [273756.81, 3623203.78], [273759.82, 3623228.18], [273763.56, 3623254.6], [273745.65, 3623262.2], [273727.39, 3623272.99], [273717.23, 3623275.77], [273704.7, 3623278.41], [273680.81, 3623279.62], [273666.23, 3623280.37], [273663.27, 3623273.54], [273663.06, 3623250.17], [273658.17, 3623228.06], [273658.28, 3623204.48], [273654.15, 3623180.52], [273652.36, 3623156.94]]]}},
{"type": "Feature", "id": 4, "properties": {"feat_id": "R04", "feat_type": "PARCEL", "seed_mix": "Loblolly / bermuda", "seeded_dt": "2023-10-24", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273756.77, 3623138.11], [273778.83, 3623136.85], [273799.09, 3623134.55], [273823.58, 3623132.65], [273844.83, 3623132.03], [273860.1, 3623129.72], [273862.5, 3623136.02], [273866.99, 3623160.81], [273871.3, 3623183.11], [273874.52, 3623203.07], [273878.57, 3623226.35], [273881.76, 3623252.87], [273861.25, 3623251.02], [273840.36, 3623252.03], [273817.38, 3623252.69], [273795.79, 3623254.76], [273775.03, 3623255.23], [273771.87, 3623226.66], [273767.2, 3623205.48], [273764.4, 3623183.02], [273759.17, 3623161.76], [273756.77, 3623138.11]]]}},
{"type": "Feature", "id": 5, "properties": {"feat_id": "R05", "feat_type": "PARCEL", "seed_mix": "Bermuda / clover", "seeded_dt": "2024-03-20", "reseed_dt": null, "release_dt": null, "notes": "Two parts, split by HR-3"}, "geometry": {"type": "MultiPolygon", "coordinates": [[[[273882.59, 3623192.06], [273904.94, 3623190.2], [273926.37, 3623188.13], [273948.52, 3623186.27], [273971.86, 3623184.23], [273993.84, 3623181.74], [273995.12, 3623204.87], [273996.04, 3623226.55], [273997.05, 3623242.41], [273987.44, 3623244.17], [273967.47, 3623244.31], [273943.75, 3623248.37], [273923.13, 3623248.96], [273895.68, 3623252.99], [273889.76, 3623236.75], [273885.48, 3623214.61], [273882.59, 3623192.06]]], [[[273872.01, 3623124.39], [273894.63, 3623121.78], [273917.41, 3623120.39], [273941.3, 3623117.2], [273964.58, 3623113.08], [273987.17, 3623112.45], [273989.13, 3623137.56], [273991.51, 3623163.59], [273968.83, 3623163.0], [273946.99, 3623167.66], [273923.73, 3623167.5], [273900.02, 3623172.39], [273878.11, 3623174.77], [273874.52, 3623145.62], [273872.01, 3623124.39]]]]}},
{"type": "Feature", "id": 6, "properties": {"feat_id": "R06", "feat_type": "PARCEL", "seed_mix": "Loblolly / rye", "seeded_dt": "2024-10-15", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273373.35, 3623034.7], [273397.26, 3623030.99], [273421.01, 3623026.28], [273443.22, 3623023.23], [273467.66, 3623019.2], [273471.55, 3623041.24], [273476.48, 3623061.44], [273479.48, 3623086.67], [273484.58, 3623108.37], [273487.59, 3623130.44], [273491.56, 3623155.19], [273495.01, 3623163.57], [273480.14, 3623167.06], [273457.46, 3623168.86], [273433.93, 3623174.15], [273411.27, 3623178.33], [273396.02, 3623181.05], [273394.27, 3623172.37], [273391.84, 3623150.17], [273389.69, 3623127.67], [273384.63, 3623104.31], [273379.93, 3623082.0], [273376.99, 3623058.22], [273373.35, 3623034.7]]]}},
{"type": "Feature", "id": 7, "properties": {"feat_id": "R07", "feat_type": "PARCEL", "seed_mix": "Bermuda / clover", "seeded_dt": "2025-03-11", "reseed_dt": null, "release_dt": null, "notes": "Wraps SP-2"}, "geometry": {"type": "Polygon", "coordinates": [[[273481.37, 3623018.84], [273504.07, 3623016.74], [273524.58, 3623011.82], [273547.02, 3623007.76], [273569.43, 3623004.3], [273591.72, 3623000.03], [273615.94, 3622996.07], [273633.52, 3622993.07], [273661.27, 3622993.0], [273684.47, 3622996.0], [273690.98, 3622996.35], [273693.05, 3623008.65], [273697.54, 3623031.47], [273699.76, 3623055.98], [273703.72, 3623076.35], [273707.41, 3623100.76], [273711.28, 3623121.43], [273712.07, 3623131.83], [273701.36, 3623136.11], [273680.21, 3623138.05], [273662.39, 3623141.7], [273663.26, 3623135.27], [273659.57, 3623112.99], [273656.16, 3623090.93], [273650.82, 3623065.81], [273629.9, 3623066.63], [273607.69, 3623068.1], [273583.71, 3623068.9], [273562.86, 3623071.16], [273554.31, 3623070.52], [273555.18, 3623087.63], [273556.55, 3623109.26], [273559.28, 3623131.09], [273560.08, 3623157.19], [273538.9, 3623160.06], [273518.37, 3623160.29], [273502.84, 3623162.05], [273502.52, 3623154.97], [273499.58, 3623132.9], [273495.29, 3623108.96], [273490.96, 3623086.67], [273486.61, 3623064.7], [273485.5, 3623042.58], [273481.37, 3623018.84]]]}},
{"type": "Feature", "id": 8, "properties": {"feat_id": "R08", "feat_type": "PARCEL", "seed_mix": "Bermuda / bahia", "seeded_dt": "2025-04-02", "reseed_dt": null, "release_dt": null, "notes": "Pump station pad cut out"}, "geometry": {"type": "Polygon", "coordinates": [[[273706.14, 3622990.72], [273729.14, 3622988.86], [273749.64, 3622985.39], [273771.89, 3622979.99], [273796.66, 3622976.54], [273817.35, 3622973.95], [273831.14, 3622970.03], [273831.89, 3622979.05], [273835.91, 3623003.15], [273839.98, 3623025.51], [273845.05, 3623048.26], [273848.52, 3623070.13], [273850.54, 3623092.84], [273856.63, 3623114.61], [273834.06, 3623117.07], [273811.28, 3623119.69], [273789.85, 3623122.5], [273767.8, 3623126.63], [273745.48, 3623127.75], [273726.01, 3623129.6], [273720.99, 3623103.14], [273720.1, 3623079.98], [273714.98, 3623058.02], [273711.23, 3623037.61], [273710.37, 3623014.47], [273706.14, 3622990.72]], [[273767.93, 3623043.02], [273778.5, 3623041.24], [273790.54, 3623038.13], [273793.17, 3623048.86], [273798.72, 3623064.02], [273792.34, 3623064.72], [273780.87, 3623066.72], [273772.84, 3623069.67], [273768.95, 3623055.1], [273767.93, 3623043.02]]]}},
{"type": "Feature", "id": 9, "properties": {"feat_id": "R09", "feat_type": "PARCEL", "seed_mix": "Rye / clover", "seeded_dt": "2025-10-21", "reseed_dt": "2026-09-15", "release_dt": null, "notes": "Overseeded at R. Silva request"}, "geometry": {"type": "Polygon", "coordinates": [[[273845.7, 3622970.39], [273868.49, 3622969.41], [273892.04, 3622966.46], [273913.37, 3622965.37], [273937.56, 3622961.41], [273958.01, 3622960.22], [273968.31, 3622958.15], [273968.41, 3622971.81], [273970.96, 3622994.19], [273975.11, 3623019.16], [273977.05, 3623041.72], [273978.47, 3623063.48], [273978.61, 3623085.93], [273982.3, 3623101.12], [273974.22, 3623103.38], [273950.87, 3623104.68], [273927.69, 3623106.26], [273905.17, 3623108.24], [273882.5, 3623110.87], [273865.03, 3623112.34], [273861.4, 3623083.86], [273857.79, 3623060.99], [273855.24, 3623039.88], [273852.08, 3623015.38], [273848.36, 3622993.93], [273845.7, 3622970.39]]]}},
{"type": "Feature", "id": 10, "properties": {"feat_id": "R10", "feat_type": "PARCEL", "seed_mix": "Rye / clover", "seeded_dt": "2025-10-29", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273352.38, 3622886.34], [273376.08, 3622880.82], [273398.28, 3622877.37], [273419.79, 3622874.04], [273443.47, 3622869.83], [273471.06, 3622863.21], [273473.35, 3622878.64], [273479.2, 3622900.84], [273480.95, 3622924.08], [273487.18, 3622946.08], [273491.2, 3622969.82], [273494.02, 3622992.87], [273494.55, 3623005.28], [273486.04, 3623008.48], [273464.18, 3623011.3], [273440.79, 3623014.09], [273418.37, 3623017.79], [273395.42, 3623019.32], [273373.65, 3623025.1], [273369.35, 3623000.28], [273368.03, 3622975.28], [273362.94, 3622954.32], [273360.24, 3622932.21], [273354.87, 3622908.08], [273352.38, 3622886.34]]]}},
{"type": "Feature", "id": 11, "properties": {"feat_id": "R11", "feat_type": "PARCEL", "seed_mix": "Bermuda / bahia", "seeded_dt": "2026-03-17", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273485.32, 3622862.73], [273509.07, 3622859.27], [273529.78, 3622859.44], [273552.73, 3622856.29], [273574.78, 3622852.7], [273596.54, 3622850.83], [273618.52, 3622847.94], [273633.85, 3622846.97], [273636.27, 3622855.8], [273639.94, 3622877.89], [273642.48, 3622899.27], [273647.36, 3622920.33], [273648.76, 3622943.22], [273654.39, 3622965.0], [273657.01, 3622982.29], [273628.47, 3622986.89], [273604.76, 3622987.76], [273582.33, 3622991.54], [273560.57, 3622995.64], [273538.87, 3622998.73], [273515.68, 3623003.23], [273504.44, 3623006.08], [273501.2, 3622995.35], [273500.05, 3622973.09], [273495.53, 3622951.58], [273493.43, 3622929.71], [273490.9, 3622906.2], [273487.77, 3622884.06], [273485.32, 3622862.73]]]}},
{"type": "Feature", "id": 12, "properties": {"feat_id": "R12", "feat_type": "PARCEL", "seed_mix": "Rye / clover", "seeded_dt": "2026-09-23", "reseed_dt": null, "release_dt": null, "notes": null}, "geometry": {"type": "Polygon", "coordinates": [[[273648.22, 3622845.18], [273673.07, 3622841.92], [273693.64, 3622837.34], [273716.78, 3622834.54], [273732.34, 3622830.98], [273739.27, 3622859.27], [273741.88, 3622882.52], [273746.12, 3622904.64], [273749.94, 3622927.1], [273753.87, 3622950.31], [273755.79, 3622972.79], [273735.54, 3622975.18], [273713.0, 3622977.38], [273689.03, 3622979.64], [273670.45, 3622983.16], [273666.43, 3622959.54], [273661.09, 3622935.61], [273659.34, 3622912.38], [273655.66, 3622890.24], [273652.46, 3622866.72], [273648.22, 3622845.18]]]}},

… (the rest is in the original file)
```
