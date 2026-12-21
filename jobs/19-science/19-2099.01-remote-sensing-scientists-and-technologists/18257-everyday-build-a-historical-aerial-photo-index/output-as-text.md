# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FL-26-0417\_data\_dictionary.docx

[Open the file](output/FL-26-0417_data_dictionary.docx) · Word document, 146 KB

Westchester Creek historical photo index, Bronx, NY. Ferris & Lott project 26-0417, PO 26-0417-03. Vandam job 2026-118. December 2026.

#### 1. What is in the file

All spatial layers are in NAD83 / New York Long Island, US survey feet (EPSG:2263). "ft" in this document means US survey feet.

| **Name**         | **Kind**      | **Rows** | **What it holds**                                                                                                |
|------------------|---------------|----------|------------------------------------------------------------------------------------------------------------------|
| frames_by_site   | View          | 313      | Every frame that touches each site, by site and then date.                                                       |
| best_frame       | View          | 56       | The best single frame for each site on each roll. One row per site per roll, 56 rows.                            |
| stereo_by_site   | View          | 56       | Stereo pairs for each site on each roll. One row per site per roll, 56 rows.                                     |
| sites            | Polygon layer | 7        | The seven project sites.                                                                                         |
| frames           | Point layer   | 113      | One row per exposure on the film log, as a photo center point. All frame attributes are here.                    |
| frame_footprints | Polygon layer | 113      | One row per exposure, as the ground footprint of the full film frame. Join to frames on frame_id for attributes. |
| scans            | Table         | 112      | One row per file on the scan log, superseded files included.                                                     |
| rolls            | Table         | 8        | One row per film roll.                                                                                           |
| cameras          | Table         | 8        | One row per camera on the film log.                                                                              |
| condition_codes  | Table         | 5        | Lookup for the condition codes on the film log.                                                                  |
| site_coverage    | Table         | 313      | One row for each frame whose footprint touches a site, usable or not.                                            |
| stereo_pairs     | Table         | 75       | One row per stereo pair per site.                                                                                |
| site_rolls       | Table         | 56       | One row per site per roll. Holds the best frame and stereo summary that the views read.                          |

##### Working on one site

1.  Open **frames_by_site**, filter on site_id, and read down: rows run oldest to newest. Filter on usable = Y and coverage = full for the frames that show the whole site. scan_file is the TIFF to open.

2.  Open **best_frame** for the single best frame on each roll.

3.  Open **stereo_by_site** for the frame numbers to view in stereo. stereo_pairs lists the same pairs by full frame ID.

#### 2. How the tables link

Each arrow runs from the table that owns a key to the table that uses it. Blue tables hold facts from the logs and the GeoJSON. Tan tables are calculated. Only key fields are shown.

(picture)

stereo_pairs and site_rolls also link straight to sites and frames; those arrows are left out for clarity.

Frame, roll, camera, site and file names are unique, and the file enforces that. The links are declared as foreign keys, and every one was checked to point to a row that exists. Every table also has a row number, fid, which ArcGIS Pro and QGIS use as the object ID.

#### 3. Tables

Types are GeoPackage types. TEXT(n) is text up to n characters. INTEGER, MEDIUMINT and SMALLINT are 64-, 32- and 16-bit whole numbers. DOUBLE is a decimal number. DATE is a date without time. A field is always filled unless its description says it can be empty.

##### sites

The seven project sites. Polygon layer, 7 rows. Source: westchester_creek_sites.geojson.

| **Field** | **Type** | **Unit** | **Description and codes**                                                        |
|-----------|----------|----------|----------------------------------------------------------------------------------|
| fid       | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins.            |
| geom      | POLYGON  | ft       | Site boundary, converted from the GeoJSON to EPSG:2263.                          |
| site_id   | TEXT(5)  | \-       | Site number, WC-01 to WC-07. Unique.                                             |
| site_name | TEXT(50) | \-       | Site name from the GeoJSON.                                                      |
| location  | TEXT(50) | \-       | Location from the GeoJSON.                                                       |
| acres     | DOUBLE   | acres    | Area from the GeoJSON. The converted polygons agree with it to within 0.05 acre. |

##### frames

One row per exposure on the film log, as a photo center point. All frame attributes are here. Point layer, 113 rows. Source: film log, roll sheets.

| **Field**       | **Type**  | **Unit**  | **Description and codes**                                                                                                                           |
|-----------------|-----------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| fid             | INTEGER   | \-        | Row number. Primary key for GIS software; use the named ID for joins.                                                                               |
| geom            | POINT     | ft        | Photo center, EPSG:2263. Calculated, see 5.1.                                                                                                       |
| frame_id        | TEXT(12)  | \-        | Roll plus four-digit frame number, e.g. VA66-04-0112. Unique.                                                                                       |
| roll_id         | TEXT(7)   | \-        | Roll. Key to rolls.                                                                                                                                 |
| frame_no        | MEDIUMINT | \-        | Frame number as on the log.                                                                                                                         |
| flight_line     | TEXT(4)   | \-        | Flight line within the roll: 1, 2, 3, or 2R (VA66-04 line 2 reflown on 10 Apr 1966).                                                                |
| flight_date     | DATE      | \-        | Date of exposure. VA66-04 has two dates; every other roll has one.                                                                                  |
| azimuth_deg     | DOUBLE    | deg       | Direction of flight, clockwise from grid north.                                                                                                     |
| altitude_logged | DOUBLE    | see rolls | Altitude exactly as logged. The unit and reference differ by roll: read it with rolls.altitude_unit and rolls.altitude_datum, or use height_agl_ft. |
| height_agl_ft   | DOUBLE    | ft        | Height above ground. Calculated, see 5.2.                                                                                                           |
| scale_denom     | MEDIUMINT | 1:n       | Scale denominator of this frame, e.g. 6031 for 1:6,031. Calculated, see 5.3.                                                                        |
| condition_code  | TEXT(1)   | \-        | G good; H haze or smoke; S scratches or emulsion wear; C cloud or cloud shadow; T torn, missing or not scannable. Key to condition_codes.           |
| remarks         | TEXT(80)  | \-        | Remarks from the film log. Empty if none.                                                                                                           |
| usable          | TEXT(1)   | \-        | Y = yes, N = no. Calculated, see 5.6.                                                                                                               |

##### frame_footprints

One row per exposure, as the ground footprint of the full film frame. Join to frames on frame_id for attributes. Polygon layer, 113 rows. Source: calculated.

| **Field** | **Type** | **Unit** | **Description and codes**                                             |
|-----------|----------|----------|-----------------------------------------------------------------------|
| fid       | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins. |
| geom      | POLYGON  | ft       | Footprint, EPSG:2263. Calculated, see 5.4.                            |
| frame_id  | TEXT(12) | \-       | Frame. Key to frames, one to one.                                     |

##### scans

One row per file on the scan log, superseded files included. Table, 112 rows. Source: scan log.

| **Field**       | **Type**  | **Unit**     | **Description and codes**                                                                                                             |
|-----------------|-----------|--------------|---------------------------------------------------------------------------------------------------------------------------------------|
| fid             | INTEGER   | \-           | Row number. Primary key for GIS software; use the named ID for joins.                                                                 |
| file_name       | TEXT(30)  | \-           | TIFF file name. Unique.                                                                                                               |
| frame_id        | TEXT(12)  | \-           | Frame scanned. Key to frames.                                                                                                         |
| status          | TEXT(10)  | \-           | delivered = the current file for the frame. superseded = replaced by a rescan (\_r1). A frame never has more than one delivered file. |
| scanned_from    | TEXT(20)  | \-           | contact print, negative, or transparency.                                                                                             |
| scanner         | TEXT(30)  | \-           | Scanner make and model.                                                                                                               |
| resolution      | DOUBLE    | see res_unit | Scan resolution as logged.                                                                                                            |
| res_unit        | TEXT(3)   | \-           | Unit of resolution. dpi = pixels per inch, um = pixel size in micrometers.                                                            |
| bits            | SMALLINT  | bits         | Bits per band.                                                                                                                        |
| bands           | SMALLINT  | \-           | 1 = gray, 3 = color or color infrared.                                                                                                |
| width_px        | MEDIUMINT | pixels       | Image width.                                                                                                                          |
| height_px       | MEDIUMINT | pixels       | Image height.                                                                                                                         |
| size_mb         | DOUBLE    | MB           | File size.                                                                                                                            |
| scan_date       | DATE      | \-           | Date scanned.                                                                                                                         |
| operator        | TEXT(4)   | \-           | Operator initials.                                                                                                                    |
| remarks         | TEXT(80)  | \-           | Remarks from the scan log. Empty if none.                                                                                             |
| pixel_film_um   | DOUBLE    | µm           | Pixel size on the film. Calculated, see 5.5.                                                                                          |
| pixel_ground_ft | DOUBLE    | ft           | Pixel size on the ground. Calculated, see 5.5.                                                                                        |

##### rolls

One row per film roll. Table, 8 rows. Source: film log, Rolls sheet and roll sheet headings.

| **Field**           | **Type**  | **Unit** | **Description and codes**                                                                                                                      |
|---------------------|-----------|----------|------------------------------------------------------------------------------------------------------------------------------------------------|
| fid                 | INTEGER   | \-       | Row number. Primary key for GIS software; use the named ID for joins.                                                                          |
| roll_id             | TEXT(7)   | \-       | Roll number, e.g. VA66-04. Unique. Sorts in date order.                                                                                        |
| camera_id           | TEXT(4)   | \-       | Camera used. Key to cameras.                                                                                                                   |
| flown               | TEXT(30)  | \-       | Flight date or dates of the roll, as written on the log. Exact date by frame is in frames.flight_date.                                         |
| flown_by            | TEXT(40)  | \-       | Survey firm.                                                                                                                                   |
| film                | TEXT(20)  | \-       | Film type: Pan B&W, Color, or Color infrared.                                                                                                  |
| nominal_scale_denom | MEDIUMINT | 1:n      | Nominal scale denominator from the log. For reference only, not used in any calculation.                                                       |
| centers_recorded_in | TEXT(20)  | \-       | Coordinate system of the photo centers on the log, before conversion: NAD27 State Plane, NAD27 lat/long, NAD83 State Plane, or NAD83 lat/long. |
| altitude_unit       | TEXT(2)   | \-       | Unit of frames.altitude_logged on this roll. ft = feet, m = meters (VA96-15 only).                                                             |
| altitude_datum      | TEXT(3)   | \-       | What the logged altitude is measured from. MSL = above sea level, AGL = above ground (VA74-19 only).                                           |
| held_as             | TEXT(30)  | \-       | Negatives, Contact prints, or Positive transparencies.                                                                                         |
| source              | TEXT(40)  | \-       | Where the film or prints are held.                                                                                                             |

##### cameras

One row per camera on the film log. Table, 8 rows. Source: film log, Cameras sheet.

| **Field**          | **Type** | **Unit** | **Description and codes**                                                                   |
|--------------------|----------|----------|---------------------------------------------------------------------------------------------|
| fid                | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins.                       |
| camera_id          | TEXT(4)  | \-       | Camera number, C-01 to C-08. Unique.                                                        |
| make               | TEXT(30) | \-       | Camera make and model.                                                                      |
| lens_serial        | TEXT(20) | \-       | Lens serial number.                                                                         |
| focal_length_mm    | DOUBLE   | mm       | Calibrated focal length. C-03 is a nominal value (8.25 in); no calibration sheet was found. |
| frame_along_in     | DOUBLE   | in       | Film frame size along the flight direction. 7 for C-01, 9 for the rest.                     |
| frame_across_in    | DOUBLE   | in       | Film frame size across the flight direction.                                                |
| calibration_source | TEXT(60) | \-       | Where the focal length comes from.                                                          |

##### condition_codes

Lookup for the condition codes on the film log. Table, 5 rows. Source: film log, Read me sheet.

| **Field**      | **Type** | **Unit** | **Description and codes**                                             |
|----------------|----------|----------|-----------------------------------------------------------------------|
| fid            | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins. |
| condition_code | TEXT(1)  | \-       | G, H, S, C or T. Unique.                                              |
| meaning        | TEXT(50) | \-       | What the code means.                                                  |

Codes: G = good; H = haze or smoke; S = scratches or emulsion wear; C = cloud or cloud shadow on the frame; T = torn, missing or otherwise not scannable.

##### site_coverage

One row for each frame whose footprint touches a site, usable or not. Table, 313 rows. Source: calculated.

| **Field**         | **Type** | **Unit** | **Description and codes**                                                                         |
|-------------------|----------|----------|---------------------------------------------------------------------------------------------------|
| fid               | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins.                             |
| site_id           | TEXT(5)  | \-       | Site. Key to sites.                                                                               |
| frame_id          | TEXT(12) | \-       | Frame. Key to frames.                                                                             |
| coverage          | TEXT(7)  | \-       | full = the whole site is inside the footprint. partial = only part of it is. Calculated, see 5.7. |
| pct_in_footprint  | DOUBLE   | percent  | Percent of the site area inside the footprint. Calculated, see 5.7.                               |
| center_to_site_ft | DOUBLE   | ft       | Distance from photo center to site centroid. Calculated, see 5.7.                                 |

##### stereo_pairs

One row per stereo pair per site. Table, 75 rows. Source: calculated.

| **Field**  | **Type** | **Unit** | **Description and codes**                                             |
|------------|----------|----------|-----------------------------------------------------------------------|
| fid        | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins. |
| site_id    | TEXT(5)  | \-       | Site seen whole in both frames. Key to sites.                         |
| frame_id_1 | TEXT(12) | \-       | Lower-numbered frame. Key to frames.                                  |
| frame_id_2 | TEXT(12) | \-       | Next frame on the same line. Key to frames.                           |

##### site_rolls

One row per site per roll. Holds the best frame and stereo summary that the views read. Table, 56 rows. Source: calculated.

| **Field**         | **Type** | **Unit** | **Description and codes**                                                                         |
|-------------------|----------|----------|---------------------------------------------------------------------------------------------------|
| fid               | INTEGER  | \-       | Row number. Primary key for GIS software; use the named ID for joins.                             |
| site_id           | TEXT(5)  | \-       | Site. Key to sites.                                                                               |
| roll_id           | TEXT(7)  | \-       | Roll. Key to rolls.                                                                               |
| best_frame_id     | TEXT(12) | \-       | Best frame for the site on this roll. Key to frames. Empty if there is none. Calculated, see 5.8. |
| result            | TEXT(50) | \-       | Best frame found, or No usable frame holds the whole site.                                        |
| stereo_pair_count | SMALLINT | pairs    | Number of rows in stereo_pairs for the site and roll. 0 if none.                                  |
| stereo_frames     | TEXT(60) | \-       | Frame numbers in the pairs, e.g. 43-44, 44-45. Empty if none.                                     |

#### 4. Views

The views are registered in the file as tables and read live from the tables in section 3. They are read-only. ogc_fid is the row number that GIS software uses as the object ID.

##### frames_by_site

Every frame that touches each site, by site and then date. 313 rows.

| **Field**        | **Type**  | **Unit** | **Description and codes**                                                                                         | **From**                       |
|------------------|-----------|----------|-------------------------------------------------------------------------------------------------------------------|--------------------------------|
| ogc_fid          | INTEGER   | \-       | Row number, unique.                                                                                               | site_coverage.fid              |
| site_id          | TEXT(5)   | \-       | Site.                                                                                                             | site_coverage.site_id          |
| site_name        | TEXT(50)  | \-       | Site name from the GeoJSON.                                                                                       | sites.site_name                |
| frame_id         | TEXT(12)  | \-       | Frame.                                                                                                            | site_coverage.frame_id         |
| flight_date      | DATE      | \-       | Date of exposure. VA66-04 has two dates; every other roll has one.                                                | frames.flight_date             |
| film             | TEXT(20)  | \-       | Film type: Pan B&W, Color, or Color infrared.                                                                     | rolls.film                     |
| scale_denom      | MEDIUMINT | 1:n      | Scale denominator of this frame, e.g. 6031 for 1:6,031. Calculated, see 5.3.                                      | frames.scale_denom             |
| pixel_ground_ft  | DOUBLE    | ft       | Of the current scan. Empty if the frame has none.                                                                 | scans.pixel_ground_ft          |
| coverage         | TEXT(7)   | \-       | full = the whole site is inside the footprint. partial = only part of it is. Calculated, see 5.7.                 | site_coverage.coverage         |
| pct_in_footprint | DOUBLE    | percent  | Percent of the site area inside the footprint. Calculated, see 5.7.                                               | site_coverage.pct_in_footprint |
| condition_code   | TEXT(1)   | \-       | G good; H haze or smoke; S scratches or emulsion wear; C cloud or cloud shadow; T torn, missing or not scannable. | frames.condition_code          |
| usable           | TEXT(1)   | \-       | Y = yes, N = no. Calculated, see 5.6.                                                                             | frames.usable                  |
| scan_file        | TEXT(30)  | \-       | Current (delivered) scan. Empty if the frame has none.                                                            | scans.file_name                |
| remarks          | TEXT(80)  | \-       | Film log remarks. Added because they say where smoke, haze or cloud falls.                                        | frames.remarks                 |

##### best_frame

The best single frame for each site on each roll. One row per site per roll, 56 rows.

| **Field**         | **Type**  | **Unit** | **Description and codes**                                                                                         | **From**                        |
|-------------------|-----------|----------|-------------------------------------------------------------------------------------------------------------------|---------------------------------|
| ogc_fid           | INTEGER   | \-       | Row number, unique.                                                                                               | site_rolls.fid                  |
| site_id           | TEXT(5)   | \-       | Site.                                                                                                             | site_rolls.site_id              |
| site_name         | TEXT(50)  | \-       | Site name from the GeoJSON.                                                                                       | sites.site_name                 |
| roll_id           | TEXT(7)   | \-       | Roll.                                                                                                             | site_rolls.roll_id              |
| flown             | TEXT(30)  | \-       | Flight date or dates of the roll, as written on the log. Exact date by frame is in frames.flight_date.            | rolls.flown                     |
| film              | TEXT(20)  | \-       | Film type: Pan B&W, Color, or Color infrared.                                                                     | rolls.film                      |
| best_frame_id     | TEXT(12)  | \-       | Empty where there is none; this and the frame fields below are then empty and result says why.                    | site_rolls.best_frame_id        |
| result            | TEXT(50)  | \-       | Best frame found, or No usable frame holds the whole site.                                                        | site_rolls.result               |
| flight_date       | DATE      | \-       | Date of the best frame.                                                                                           | frames.flight_date              |
| scale_denom       | MEDIUMINT | 1:n      | Scale denominator of this frame, e.g. 6031 for 1:6,031. Calculated, see 5.3.                                      | frames.scale_denom              |
| pixel_ground_ft   | DOUBLE    | ft       | Pixel size on the ground. Calculated, see 5.5.                                                                    | scans.pixel_ground_ft           |
| center_to_site_ft | DOUBLE    | ft       | Distance from photo center to site centroid. Calculated, see 5.7.                                                 | site_coverage.center_to_site_ft |
| condition_code    | TEXT(1)   | \-       | G good; H haze or smoke; S scratches or emulsion wear; C cloud or cloud shadow; T torn, missing or not scannable. | frames.condition_code           |
| scan_file         | TEXT(30)  | \-       | Current (delivered) scan.                                                                                         | scans.file_name                 |
| remarks           | TEXT(80)  | \-       | Remarks from the film log. Empty if none.                                                                         | frames.remarks                  |

##### stereo_by_site

Stereo pairs for each site on each roll. One row per site per roll, 56 rows.

| **Field**         | **Type** | **Unit** | **Description and codes**                                                                              | **From**                     |
|-------------------|----------|----------|--------------------------------------------------------------------------------------------------------|------------------------------|
| ogc_fid           | INTEGER  | \-       | Row number, unique.                                                                                    | site_rolls.fid               |
| site_id           | TEXT(5)  | \-       | Site.                                                                                                  | site_rolls.site_id           |
| site_name         | TEXT(50) | \-       | Site name from the GeoJSON.                                                                            | sites.site_name              |
| roll_id           | TEXT(7)  | \-       | Roll.                                                                                                  | site_rolls.roll_id           |
| flown             | TEXT(30) | \-       | Flight date or dates of the roll, as written on the log. Exact date by frame is in frames.flight_date. | rolls.flown                  |
| film              | TEXT(20) | \-       | Film type: Pan B&W, Color, or Color infrared.                                                          | rolls.film                   |
| stereo_pair_count | SMALLINT | pairs    | Number of rows in stereo_pairs for the site and roll. 0 if none.                                       | site_rolls.stereo_pair_count |
| stereo_frames     | TEXT(60) | \-       | Frame numbers in the pairs, e.g. 43-44, 44-45. Empty if none.                                          | site_rolls.stereo_frames     |

#### 5. How the calculated fields were worked out

All steps were run at full precision. Rounding was applied only when the value was stored. VA66-04-0112 is the worked example throughout.

##### 5.1 Photo center (frames.geom)

| **Centers on the log**        | **Rolls**                          | **Conversion to EPSG:2263**                                           |
|-------------------------------|------------------------------------|-----------------------------------------------------------------------|
| NAD27 State Plane (EPSG:4456) | VA41-06, VA51-02, VA59-11, VA66-04 | To NAD27 latitude and longitude, then the shift below, then projected |
| NAD27 lat/long                | VA74-19, VA80-07                   | The shift below, then projected                                       |
| NAD83 State Plane             | VA87-03                            | None. Already in EPSG:2263                                            |
| NAD83 lat/long                | VA96-15                            | Projected                                                             |

NAD27 to NAD83 shift, from the film log: add 0.37 seconds to latitude and move longitude 1.51 seconds east.

Example: E 2,042,220, N 212,810 (NAD27) becomes E 1,026,585, N 234,290 (EPSG:2263).

##### 5.2 Height above ground (frames.height_agl_ft)

MSL rolls: logged altitude minus 15 ft. VA96-15: meters times 3937/1200 to get feet, then minus 15 ft. VA74-19: logged altitude as is, because it was already measured above ground. Stored to 0.1 ft.

Example: 3,025 − 15 = 3,010 ft.

##### 5.3 Scale (frames.scale_denom)

Height above ground × 304.8 ÷ focal length in mm. Stored to the nearest whole number.

Example: 3,010 × 304.8 ÷ 152.11 = 6,031, so 1:6,031.

##### 5.4 Footprint (frame_footprints.geom)

A rectangle centered on the photo center. Length along flight = frame_along_in ÷ 12 × scale. Width across flight = frame_across_in ÷ 12 × scale. The rectangle is turned clockwise from grid north by the azimuth. VA41-06 is 7 in along flight by 9 in across; all other rolls are 9 by 9.

Example: 9 ÷ 12 × 6,031 = 4,524 ft on each side, azimuth 0.

##### 5.5 Pixel size (scans.pixel_film_um, scans.pixel_ground_ft)

On the film: the logged value where the unit is um; 25,400 ÷ dpi where it is dpi (1200 dpi = 21.167 µm, 1600 dpi = 15.875 µm). On the ground: film pixel in µm × scale ÷ 304,800. Both stored to 0.001. Contact prints (VA41-06) are taken as the same size as the negative.

Example: 14 × 6,031 ÷ 304,800 = 0.277 ft.

##### 5.6 Usable (frames.usable)

Y if the frame has a scan with status delivered and its condition is not C or T. Otherwise N. 103 of the 113 frames are usable. The ten that are not:

| **Reason**                            | **Frames**                                                           |
|---------------------------------------|----------------------------------------------------------------------|
| T, no scan                            | VA41-06-0050, VA74-19-0012                                           |
| C, scanned                            | VA51-02-0017, VA66-04-0124, VA66-04-0125, VA66-04-0126, VA87-03-0031 |
| Good, but no scan (not in scan order) | VA51-02-0020, VA66-04-0144, VA87-03-0033                             |

##### 5.7 Site coverage (site_coverage)

A row exists for every frame whose footprint overlaps the site polygon. **pct_in_footprint** is the overlap area ÷ site area × 100, to 0.01. **coverage** is full when the entire polygon is inside the footprint, otherwise partial. **center_to_site_ft** is the straight-line distance from the photo center to the area centroid of the site, to 0.1 ft.

##### 5.8 Best frame (site_rolls.best_frame_id, result)

Among the frames of the roll that are usable and have full coverage of the site, the one with the shortest center_to_site_ft.

##### 5.9 Stereo (stereo_pairs, site_rolls.stereo_pair_count, stereo_frames)

Two frames make a pair for a site when their frame numbers are consecutive, they have the same roll and flight_line, both are usable, and both have full coverage. Line 2 and line 2R of VA66-04 are separate lines. Three frames in a row make two pairs.

#### 6. Assumptions and limits

- **Calculated fields are stored, not live.** If you edit a frame, scan or site, the calculated fields and tan tables do not update. Recalculate them in the order of section 5.

- **GeoJSON datum.** The file does not name one. The coordinates were taken as NAD83. If they are WGS84 the difference is a few feet.

- **Photo centers are good to about 100 ft**, except VA96-15, which has airborne GPS centers. Footprints carry the same error. The table below lists the calls it could change.

- **VA59-11 scale is less certain.** Camera C-03 has no calibration sheet, so its focal length is the nominal 8.25 in. A 1% error would move each footprint edge about 45 ft.

- **Tilt and relief are ignored**, as the requirements direct. Real footprints will differ somewhat.

Full or partial calls on usable frames that a 100 ft shift in the photo center could reverse:

| **Site** | **Recorded as** | **Frame, and distance from the site to the footprint edge**                        |
|----------|-----------------|------------------------------------------------------------------------------------|
| WC-03    | full            | VA74-19-0011 (84 ft inside), VA74-19-0013 (96 ft inside)                           |
| WC-03    | partial         | VA66-04-0117 (98 ft short), VA80-07-0211 (82 ft short)                             |
| WC-04    | full            | VA80-07-0204 (87 ft inside), VA80-07-0205 (70 ft inside)                           |
| WC-04    | partial         | VA80-07-0206 (64 ft short)                                                         |
| WC-05    | full            | VA87-03-0025 (79 ft inside)                                                        |
| WC-05    | partial         | VA66-04-0132 (87 ft short), VA66-04-0134 (97 ft short)                             |
| WC-06    | full            | VA80-07-0219 (61 ft inside)                                                        |
| WC-06    | partial         | VA59-11-0109 (96 ft short), VA66-04-0134 (92 ft short)                             |
| WC-07    | partial         | VA51-02-0018 (73 ft short), VA51-02-0019 (80 ft short), VA66-04-0113 (89 ft short) |

None of these is a best frame. One stereo result depends on them alone: the only VA80-07 pair for WC-06 (219-220).

The stereo rule needs the whole site in both frames, so stereo_by_site shows 0 for WC-06 on VA66-04. Frames 0139, 0140 and 0141 are consecutive and usable, and their two overlaps together cover all of WC-06 in stereo.

Two best-frame choices are near ties, with the runner-up less than 100 ft farther away: WC-04 on VA66-04 (0131, then 0123) and WC-04 on VA80-07 (0222, then 0212). Either frame will serve.

## FL-26-0417\_photo\_index.gpkg

[Open the file](output/FL-26-0417_photo_index.gpkg) · map data, 316 KB

**Table: cameras** (8 rows)

| fid | camera\_id | make | lens\_serial | focal\_length\_mm | frame\_along\_in | frame\_across\_in | calibration\_source |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | Fairchild K-3B | 40-2217 | 209.8 | 7 | 9 | Contractor sheet, 1940 |
| 2 | C-02 | Fairchild T-5 | VM-1094 | 153.28 | 9 | 9 | Contractor sheet, 1950 |
| 3 | C-03 | Fairchild K-17 | F-6630 | 209.55 | 9 | 9 | None found. 8.25 in lens, nominal |
| 4 | C-04 | Wild RC5 | AG-118 | 152.11 | 9 | 9 | Report of calibration, 1964 |
| 5 | C-05 | Wild RC8 | UAg-431 | 152.67 | 9 | 9 | Report of calibration, 1972 |
| 6 | C-06 | Wild RC8 | UAg-1120 | 152.87 | 9 | 9 | Report of calibration, 1978 |
| 7 | C-07 | Zeiss RMK A 15/23 | 118 402 | 153.02 | 9 | 9 | Report of calibration, 1985 |
| 8 | C-08 | Wild RC30 | 13 226 | 153.31 | 9 | 9 | Report of calibration, 1994 |

**Table: rolls** (8 rows)

| fid | roll\_id | camera\_id | flown | flown\_by | film | nominal\_scale\_denom | centers\_recorded\_in | altitude\_unit | altitude\_datum | held\_as | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VA41-06 | C-01 | 19 Apr 1941 | Colonial Air Survey Corp. | Pan B&amp;W | 20000 | NAD27 State Plane | ft | MSL | Contact prints | County engineer's binder 14 |
| 2 | VA51-02 | C-02 | 3 Nov 1951 | Colonial Air Survey Corp. | Pan B&amp;W | 12000 | NAD27 State Plane | ft | MSL | Negatives | Vandam vault |
| 3 | VA59-11 | C-03 | 12 Apr 1959 | Hallett Aero Mapping | Pan B&amp;W | 12000 | NAD27 State Plane | ft | MSL | Negatives | Vandam vault |
| 4 | VA66-04 | C-04 | 27 Mar and 10 Apr 1966 | Hallett Aero Mapping | Pan B&amp;W | 6000 | NAD27 State Plane | ft | MSL | Negatives | Vandam vault |
| 5 | VA74-19 | C-05 | 5 Oct 1974 | Hallett Aero Mapping | Color infrared | 9600 | NAD27 lat/long | ft | AGL | Positive transparencies | Vandam vault |
| 6 | VA80-07 | C-06 | 6 Apr 1980 | Tri-Harbor Photogrammetric | Pan B&amp;W | 7200 | NAD27 lat/long | ft | MSL | Negatives | Vandam vault |
| 7 | VA87-03 | C-07 | 18 Apr 1987 | Tri-Harbor Photogrammetric | Color | 12000 | NAD83 State Plane | ft | MSL | Negatives | Vandam vault |
| 8 | VA96-15 | C-08 | 7 Apr 1996 | Tri-Harbor Photogrammetric | Color | 7200 | NAD83 lat/long | m | MSL | Negatives | Vandam vault |

**Table: condition\_codes** (5 rows)

| fid | condition\_code | meaning |
|---|---|---|
| 1 | G | good |
| 2 | H | haze or smoke |
| 3 | S | scratches or emulsion wear |
| 4 | C | cloud or cloud shadow on the frame |
| 5 | T | torn, missing or otherwise not scannable |

**Table: frames** (113 rows)

| fid | geom | frame\_id | roll\_id | frame\_no | flight\_line | flight\_date | azimuth\_deg | altitude\_logged | height\_agl\_ft | scale\_denom | condition\_code | remarks | usable |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | VA41-06-0041 | VA41-06 | 41 | 1 | 1941-04-19 | 2 | 13800 | 13785 | 20027 | G |   | Y |
| 2 | (binary) | VA41-06-0042 | VA41-06 | 42 | 1 | 1941-04-19 | 2 | 13800 | 13785 | 20027 | G |   | Y |
| 3 | (binary) | VA41-06-0043 | VA41-06 | 43 | 1 | 1941-04-19 | 2 | 13800 | 13785 | 20027 | G |   | Y |
| 4 | (binary) | VA41-06-0044 | VA41-06 | 44 | 1 | 1941-04-19 | 2 | 13800 | 13785 | 20027 | S | long scratches both edges | Y |
| 5 | (binary) | VA41-06-0045 | VA41-06 | 45 | 1 | 1941-04-19 | 2 | 13800 | 13785 | 20027 | G |   | Y |
| 6 | (binary) | VA41-06-0048 | VA41-06 | 48 | 2 | 1941-04-19 | 182 | 13800 | 13785 | 20027 | G |   | Y |
| 7 | (binary) | VA41-06-0049 | VA41-06 | 49 | 2 | 1941-04-19 | 182 | 13800 | 13785 | 20027 | G |   | Y |
| 8 | (binary) | VA41-06-0050 | VA41-06 | 50 | 2 | 1941-04-19 | 182 | 13800 | 13785 | 20027 | T | print missing from binder | N |
| 9 | (binary) | VA41-06-0051 | VA41-06 | 51 | 2 | 1941-04-19 | 182 | 13800 | 13785 | 20027 | G |   | Y |
| 10 | (binary) | VA41-06-0052 | VA41-06 | 52 | 2 | 1941-04-19 | 182 | 13800 | 13785 | 20027 | G |   | Y |
| 11 | (binary) | VA51-02-0007 | VA51-02 | 7 | 1 | 1951-11-03 | 355 | 6100 | 6085 | 12100 | G |   | Y |
| 12 | (binary) | VA51-02-0008 | VA51-02 | 8 | 1 | 1951-11-03 | 355 | 6100 | 6085 | 12100 | G |   | Y |
| 13 | (binary) | VA51-02-0009 | VA51-02 | 9 | 1 | 1951-11-03 | 355 | 6100 | 6085 | 12100 | H | smoke drifting across N half | Y |
| 14 | (binary) | VA51-02-0010 | VA51-02 | 10 | 1 | 1951-11-03 | 355 | 6100 | 6085 | 12100 | G |   | Y |
| 15 | (binary) | VA51-02-0011 | VA51-02 | 11 | 1 | 1951-11-03 | 355 | 6100 | 6085 | 12100 | G |   | Y |

… (98 more rows in the original file)

**Table: frame\_footprints** (113 rows)

| fid | geom | frame\_id |
|---|---|---|
| 1 | (binary) | VA41-06-0041 |
| 2 | (binary) | VA41-06-0042 |
| 3 | (binary) | VA41-06-0043 |
| 4 | (binary) | VA41-06-0044 |
| 5 | (binary) | VA41-06-0045 |
| 6 | (binary) | VA41-06-0048 |
| 7 | (binary) | VA41-06-0049 |
| 8 | (binary) | VA41-06-0050 |
| 9 | (binary) | VA41-06-0051 |
| 10 | (binary) | VA41-06-0052 |
| 11 | (binary) | VA51-02-0007 |
| 12 | (binary) | VA51-02-0008 |
| 13 | (binary) | VA51-02-0009 |
| 14 | (binary) | VA51-02-0010 |
| 15 | (binary) | VA51-02-0011 |

… (98 more rows in the original file)

**Table: scans** (112 rows)

| fid | file\_name | frame\_id | status | scanned\_from | scanner | resolution | res\_unit | bits | bands | width\_px | height\_px | size\_mb | scan\_date | operator | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VA41\_06\_0041.tif | VA41-06-0041 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11245 | 8855 | 95 | 2026-10-26 | GH |   |
| 2 | VA41\_06\_0042.tif | VA41-06-0042 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11229 | 8842 | 94.7 | 2026-10-26 | GH |   |
| 3 | VA41\_06\_0043.tif | VA41-06-0043 | superseded | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11205 | 8824 | 94.3 | 2026-10-26 | GH | tone clipped in the shadows |
| 4 | VA41\_06\_0043\_r1.tif | VA41-06-0043 | delivered | contact print | Epson 12000XL | 1600 | dpi | 8 | 1 | 14993 | 11800 | 168.7 | 2026-11-18 | GH | rescan |
| 5 | VA41\_06\_0044.tif | VA41-06-0044 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11253 | 8815 | 94.6 | 2026-10-26 | GH |   |
| 6 | VA41\_06\_0045.tif | VA41-06-0045 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11258 | 8850 | 95 | 2026-10-26 | GH |   |
| 7 | VA41\_06\_0048.tif | VA41-06-0048 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11234 | 8855 | 94.9 | 2026-10-26 | GH |   |
| 8 | VA41\_06\_0049.tif | VA41-06-0049 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11249 | 8846 | 94.9 | 2026-10-26 | GH |   |
| 9 | VA41\_06\_0051.tif | VA41-06-0051 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11191 | 8826 | 94.2 | 2026-10-26 | GH |   |
| 10 | VA41\_06\_0052.tif | VA41-06-0052 | delivered | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11263 | 8803 | 94.6 | 2026-10-26 | GH |   |
| 11 | VA51\_02\_0007.tif | VA51-02-0007 | delivered | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11290 | 11309 | 121.8 | 2026-10-28 | GH |   |
| 12 | VA51\_02\_0008.tif | VA51-02-0008 | delivered | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11323 | 11332 | 122.4 | 2026-10-28 | GH |   |
| 13 | VA51\_02\_0009.tif | VA51-02-0009 | delivered | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11344 | 11336 | 122.6 | 2026-10-28 | GH |   |
| 14 | VA51\_02\_0010.tif | VA51-02-0010 | delivered | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11317 | 11313 | 122.1 | 2026-10-28 | GH |   |
| 15 | VA51\_02\_0011.tif | VA51-02-0011 | superseded | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11293 | 11279 | 121.5 | 2026-10-28 | GH | Newton rings |

… (97 more rows and more columns in the original file)

**Table: sites** (7 rows)

| fid | geom | site\_id | site\_name | location | acres |
|---|---|---|---|---|---|
| 1 | (binary) | WC-01 | Former coal and fuel oil terminal | West bank, head of creek | 9 |
| 2 | (binary) | WC-02 | Former roofing materials plant | West bank, upland | 15.8 |
| 3 | (binary) | WC-03 | Former auto salvage yard | West bank | 5.5 |
| 4 | (binary) | WC-04 | Former asphalt batch plant | East bank | 7.2 |
| 5 | (binary) | WC-05 | Barge slip and lumber yard | West bank | 6.9 |
| 6 | (binary) | WC-06 | Filled marsh parcel | East bank, lower creek | 74.6 |
| 7 | (binary) | WC-07 | Former boat yard and fuel dock | West bank, near mouth | 5.6 |

**Table: site\_coverage** (313 rows)

| fid | site\_id | frame\_id | coverage | pct\_in\_footprint | center\_to\_site\_ft |
|---|---|---|---|---|---|
| 1 | WC-01 | VA41-06-0043 | full | 100 | 5695.3 |
| 2 | WC-01 | VA41-06-0044 | full | 100 | 2507 |
| 3 | WC-01 | VA41-06-0045 | full | 100 | 4802.5 |
| 4 | WC-01 | VA41-06-0048 | full | 100 | 7275.1 |
| 5 | WC-01 | VA41-06-0049 | full | 100 | 5654.5 |
| 6 | WC-01 | VA41-06-0050 | full | 100 | 7356.9 |
| 7 | WC-01 | VA51-02-0010 | full | 100 | 3946.4 |
| 8 | WC-01 | VA51-02-0011 | full | 100 | 2463 |
| 9 | WC-01 | VA51-02-0012 | partial | 87.25 | 4936.7 |
| 10 | WC-01 | VA51-02-0015 | full | 100 | 4880.3 |
| 11 | WC-01 | VA51-02-0016 | full | 100 | 4033.7 |
| 12 | WC-01 | VA51-02-0017 | partial | 96.24 | 5708.8 |
| 13 | WC-01 | VA59-11-0102 | full | 100 | 1228.6 |
| 14 | WC-01 | VA59-11-0103 | full | 100 | 2401.3 |
| 15 | WC-01 | VA66-04-0117 | partial | 51.41 | 2647.3 |

… (298 more rows in the original file)

**Table: stereo\_pairs** (75 rows)

| fid | site\_id | frame\_id\_1 | frame\_id\_2 |
|---|---|---|---|
| 1 | WC-01 | VA41-06-0043 | VA41-06-0044 |
| 2 | WC-01 | VA41-06-0044 | VA41-06-0045 |
| 3 | WC-01 | VA41-06-0048 | VA41-06-0049 |
| 4 | WC-01 | VA51-02-0010 | VA51-02-0011 |
| 5 | WC-01 | VA51-02-0015 | VA51-02-0016 |
| 6 | WC-01 | VA59-11-0102 | VA59-11-0103 |
| 7 | WC-01 | VA66-04-0121 | VA66-04-0122 |
| 8 | WC-01 | VA74-19-0005 | VA74-19-0006 |
| 9 | WC-01 | VA74-19-0010 | VA74-19-0011 |
| 10 | WC-01 | VA80-07-0209 | VA80-07-0210 |
| 11 | WC-01 | VA87-03-0025 | VA87-03-0026 |
| 12 | WC-01 | VA87-03-0029 | VA87-03-0030 |
| 13 | WC-01 | VA96-15-0006 | VA96-15-0007 |
| 14 | WC-01 | VA96-15-0008 | VA96-15-0009 |
| 15 | WC-02 | VA41-06-0043 | VA41-06-0044 |

… (60 more rows in the original file)

**Table: site\_rolls** (56 rows)

| fid | site\_id | roll\_id | best\_frame\_id | result | stereo\_pair\_count | stereo\_frames |
|---|---|---|---|---|---|---|
| 1 | WC-01 | VA41-06 | VA41-06-0044 | Best frame found | 3 | 43-44, 44-45, 48-49 |
| 2 | WC-01 | VA51-02 | VA51-02-0011 | Best frame found | 2 | 10-11, 15-16 |
| 3 | WC-01 | VA59-11 | VA59-11-0102 | Best frame found | 1 | 102-103 |
| 4 | WC-01 | VA66-04 | VA66-04-0121 | Best frame found | 1 | 121-122 |
| 5 | WC-01 | VA74-19 | VA74-19-0006 | Best frame found | 2 | 5-6, 10-11 |
| 6 | WC-01 | VA80-07 | VA80-07-0210 | Best frame found | 1 | 209-210 |
| 7 | WC-01 | VA87-03 | VA87-03-0026 | Best frame found | 2 | 25-26, 29-30 |
| 8 | WC-01 | VA96-15 | VA96-15-0007 | Best frame found | 2 | 6-7, 8-9 |
| 9 | WC-02 | VA41-06 | VA41-06-0044 | Best frame found | 1 | 43-44 |
| 10 | WC-02 | VA51-02 | VA51-02-0010 | Best frame found | 1 | 10-11 |
| 11 | WC-02 | VA59-11 | VA59-11-0102 | Best frame found | 2 | 102-103, 108-109 |
| 12 | WC-02 | VA66-04 | VA66-04-0117 | Best frame found | 2 | 117-118, 122-123 |
| 13 | WC-02 | VA74-19 | VA74-19-0005 | Best frame found | 2 | 4-5, 5-6 |
| 14 | WC-02 | VA80-07 | VA80-07-0206 | Best frame found | 1 | 205-206 |
| 15 | WC-02 | VA87-03 | VA87-03-0025 | Best frame found | 1 | 25-26 |

… (41 more rows in the original file)
