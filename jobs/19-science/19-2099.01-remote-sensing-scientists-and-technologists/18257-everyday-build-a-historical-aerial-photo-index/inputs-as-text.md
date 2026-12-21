# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FL\_photo\_index\_requirements.docx

[Open the file](inputs/FL_photo_index_requirements.docx) · Word document, 38 KB

#### Photo index database: requirements

Ferris & Lott Environmental, project 26-0417, Westchester Creek historical photo review, Bronx, NY  
Duane Simpson, GIS, 4 December 2026

##### 1. Use

Fatima Mendoza starts the photo interpretation on 4 January. She works one site at a time, oldest year to newest, in stereo where she can. The database has to get her from a site to the right scans. After that it goes into the project GIS and is the source for the photo table in the remedial investigation report.

##### 2. Format

- One GeoPackage, FL-26-0417_photo_index.gpkg. It must open in ArcGIS Pro and QGIS as delivered.

- All spatial layers in NAD83 / New York Long Island, US survey feet (EPSG:2263).

- Lower-case table and field names, no spaces, 30 characters at most.

- Table design is yours. Keep it relational: camera and roll facts are stored once, not repeated on every frame, and the keys hold.

- A data dictionary in Word: every table and view, every field with type, unit and allowed codes, and how each calculated field was worked out.

##### 3. Contents

**Rolls and cameras.** Every roll and camera on the film log.

**Frames.** Every exposure on the film log, including those we cannot use, with a photo center point and a footprint polygon. Carry flight date, line, frame number, azimuth, altitude as logged, height above ground in feet, scale, condition, remarks, and whether the frame is usable. Frame ID is the roll plus a four-digit frame number, e.g. VA66-04-0112.

**Scans.** Every file on the scan log, superseded ones included, tied to its frame. Add pixel size on the film in micrometers and on the ground in feet.

**Sites.** The seven polygons in our GeoJSON, with their attributes.

**Site coverage.** One record for each frame whose footprint touches a site, usable or not: percent of the site inside the footprint, full or partial, and distance in feet from photo center to site centroid.

**Stereo pairs.** Each pair that shows a whole site in stereo (see section 4), by site.

##### 4. Rules for the calculated fields

- Treat the ground as flat at 15 ft above sea level and every photo as truly vertical.

- Calculate scale frame by frame from the focal length on the camera sheet and the height above ground. Do not use the nominal scale.

- The footprint is the full film frame, turned to the flight azimuth.

- A frame is usable if it has a delivered scan and its condition is not C or T.

- A stereo pair is two consecutive frame numbers on the same flight line, both usable, each containing the whole site.

- The best frame for a site on a given roll is the usable frame that contains the whole site and has its photo center closest to the site centroid.

##### 5. Ready-made views

These should open as tables with no SQL on our side.

| **View**       | **What it shows**                                                                                                                                                                             |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Frames by site | Every frame that touches each site, by site and then date: frame ID, flight date, film, scale, ground pixel size, full or partial, percent, condition, usable, name of the current scan file. |
| Best frame     | One row per site per roll, 56 rows. Where no usable frame holds the whole site, keep the row, leave the frame empty and say so.                                                               |
| Stereo by site | One row per site per roll, 56 rows: number of stereo pairs and the frame numbers in them. Zero where there are none.                                                                          |

## VAR\_2026-118\_film\_log.xlsx

[Open the file](inputs/VAR_2026-118_film_log.xlsx) · Excel workbook, 21 KB

**Sheet: Read me**

- VANDAM AERIAL RESEARCH LLC, NEW YORK, NY - FILM LOG
- Job 2026-118, Westchester Creek, Bronx. Issued with the scan delivery of 20 Nov 2026. Compiled by G. Hoffman.
- Roll sheets
- One sheet per roll, one row per exposure we hold. Frame numbers run in flying order. Numbers that do not appear are exposures over the turns or outside the job area and were not kept.
- Azimuth is the direction of flight, degrees clockwise from north. Take it as grid north; the difference is about a tenth of a degree here.
- Altitude is as written on the flight report or in the camera data strip. Each sheet heading says whether it is above sea level or above ground, and the unit.
- Photo centers
- Except for roll VA96-15, centers were plotted by us from the index maps onto the 1:24,000 quadrangle and read off there. Good to about 100 ft.
- VA96-15 centers are airborne GPS exposure stations.
- NAD27 State Plane = New York Long Island zone, US survey feet, as on the quad: origin 40°30' N, 74°00' W; false easting 2,000,000, false northing 100,000 (EPSG:4456).
- NAD27 to NAD83 in this area we add 0.37" to latitude and move longitude 1.51" east (NADCON, good to 0.02" over the whole job).
- Condition codes
- G   good
- H   haze or smoke
- S   scratches or emulsion wear
- C   cloud or cloud shadow on the frame
- T   torn, missing or otherwise not scannable

**Sheet: Rolls**

| Roll | Flown | Flown by | Film | Camera | Nominal scale | Centers recorded in | Held as | Source |
|---|---|---|---|---|---|---|---|---|
| VA41-06 | 19 Apr 1941 | Colonial Air Survey Corp. | Pan B&amp;W | C-01 | 1:20,000 | NAD27 State Plane | Contact prints | County engineer's binder 14 |
| VA51-02 | 3 Nov 1951 | Colonial Air Survey Corp. | Pan B&amp;W | C-02 | 1:12,000 | NAD27 State Plane | Negatives | Vandam vault |
| VA59-11 | 12 Apr 1959 | Hallett Aero Mapping | Pan B&amp;W | C-03 | 1:12,000 | NAD27 State Plane | Negatives | Vandam vault |
| VA66-04 | 27 Mar and 10 Apr 1966 | Hallett Aero Mapping | Pan B&amp;W | C-04 | 1:6,000 | NAD27 State Plane | Negatives | Vandam vault |
| VA74-19 | 5 Oct 1974 | Hallett Aero Mapping | Color infrared | C-05 | 1:9,600 | NAD27 lat/long | Positive transparencies | Vandam vault |
| VA80-07 | 6 Apr 1980 | Tri-Harbor Photogrammetric | Pan B&amp;W | C-06 | 1:7,200 | NAD27 lat/long | Negatives | Vandam vault |
| VA87-03 | 18 Apr 1987 | Tri-Harbor Photogrammetric | Color | C-07 | 1:12,000 | NAD83 State Plane | Negatives | Vandam vault |
| VA96-15 | 7 Apr 1996 | Tri-Harbor Photogrammetric | Color | C-08 | 1:7,200 | NAD83 lat/long | Negatives | Vandam vault |

**Sheet: Cameras**

| Camera | Make | Lens serial | Calibrated focal length (mm) | Frame, along flight (in) | Frame, across flight (in) | Calibration source |
|---|---|---|---|---|---|---|
| C-01 | Fairchild K-3B | 40-2217 | 209.8 | 7 | 9 | Contractor sheet, 1940 |
| C-02 | Fairchild T-5 | VM-1094 | 153.28 | 9 | 9 | Contractor sheet, 1950 |
| C-03 | Fairchild K-17 | F-6630 | 209.55 | 9 | 9 | None found. 8.25 in lens, nominal |
| C-04 | Wild RC5 | AG-118 | 152.11 | 9 | 9 | Report of calibration, 1964 |
| C-05 | Wild RC8 | UAg-431 | 152.67 | 9 | 9 | Report of calibration, 1972 |
| C-06 | Wild RC8 | UAg-1120 | 152.87 | 9 | 9 | Report of calibration, 1978 |
| C-07 | Zeiss RMK A 15/23 | 118 402 | 153.02 | 9 | 9 | Report of calibration, 1985 |
| C-08 | Wild RC30 | 13 226 | 153.31 | 9 | 9 | Report of calibration, 1994 |

**Sheet: VA41-06**

| Roll VA41-06   Colonial Air Survey Corp.   19 Apr 1941 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD27 State Plane. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Easting (ft) | Northing (ft) | Cond. | Remarks |
| 1 | 41 | 2 | 13800 | 2040930 | 209490 | G |   |
| 1 | 42 | 2 | 13800 | 2041200 | 214000 | G |   |
| 1 | 43 | 2 | 13800 | 2041380 | 218940 | G |   |
| 1 | 44 | 2 | 13800 | 2041300 | 223600 | S | long scratches both edges |
| 1 | 45 | 2 | 13800 | 2041600 | 228410 | G |   |
| 2 | 48 | 182 | 13800 | 2049560 | 228500 | G |   |
| 2 | 49 | 182 | 13800 | 2049400 | 223820 | G |   |
| 2 | 50 | 182 | 13800 | 2049180 | 219150 | T | print missing from binder |
| 2 | 51 | 182 | 13800 | 2049090 | 214460 | G |   |
| 2 | 52 | 182 | 13800 | 2048960 | 209850 | G |   |

**Sheet: VA51-02**

| Roll VA51-02   Colonial Air Survey Corp.   3 Nov 1951 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD27 State Plane. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Easting (ft) | Northing (ft) | Cond. | Remarks |
| 1 | 7 | 355 | 6100 | 2042440 | 210090 | G |   |
| 1 | 8 | 355 | 6100 | 2042390 | 213500 | G |   |
| 1 | 9 | 355 | 6100 | 2041890 | 217370 | H | smoke drifting across N half |
| 1 | 10 | 355 | 6100 | 2041600 | 220810 | G |   |
| 1 | 11 | 355 | 6100 | 2041310 | 224430 | G |   |
| 1 | 12 | 355 | 6100 | 2040920 | 228160 | G |   |
| 2 | 15 | 175 | 6100 | 2047290 | 227480 | G |   |
| 2 | 16 | 175 | 6100 | 2047780 | 223880 | G |   |
| 2 | 17 | 175 | 6100 | 2047980 | 220280 | C | cloud and shadow over center |
| 2 | 18 | 175 | 6100 | 2048310 | 216680 | G |   |
| 2 | 19 | 175 | 6100 | 2048630 | 213100 | G |   |
| 2 | 20 | 175 | 6100 | 2048760 | 209490 | G | not in scan order |

**Sheet: VA59-11**

| Roll VA59-11   Hallett Aero Mapping   12 Apr 1959 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD27 State Plane. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Easting (ft) | Northing (ft) | Cond. | Remarks |
| 1 | 101 | 90 | 8250 | 2038830 | 224880 | G |   |
| 1 | 102 | 90 | 8250 | 2042790 | 224880 | G |   |
| 1 | 103 | 90 | 8250 | 2046040 | 224850 | G |   |
| 1 | 104 | 90 | 8250 | 2049930 | 224750 | G |   |
| 2 | 107 | 270 | 8300 | 2049690 | 218380 | G |   |
| 2 | 108 | 270 | 8300 | 2045850 | 218500 | G |   |
| 2 | 109 | 270 | 8300 | 2042260 | 218390 | S | emulsion scratch, full length |
| 2 | 110 | 270 | 8300 | 2038710 | 218290 | G |   |
| 3 | 113 | 90 | 8250 | 2039250 | 212610 | G |   |
| 3 | 114 | 90 | 8250 | 2042930 | 212720 | G |   |
| 3 | 115 | 90 | 8250 | 2046640 | 212410 | G |   |
| 3 | 116 | 90 | 8250 | 2050120 | 212390 | G |   |

**Sheet: VA66-04**

| Roll VA66-04   Hallett Aero Mapping   27 Mar and 10 Apr 1966 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD27 State Plane. |   |   |   |   |   |   |   |   |
| Line | Frame | Flown | Azimuth | Altitude (ft) | Easting (ft) | Northing (ft) | Cond. | Remarks |
| 1 | 112 | 1966-03-27 | 0 | 3025 | 2042220 | 212810 | G |   |
| 1 | 113 | 1966-03-27 | 0 | 3025 | 2042250 | 214700 | G |   |
| 1 | 114 | 1966-03-27 | 0 | 3025 | 2042380 | 216380 | G |   |
| 1 | 115 | 1966-03-27 | 0 | 3025 | 2042290 | 218310 | G |   |
| 1 | 116 | 1966-03-27 | 0 | 3025 | 2042310 | 219930 | G |   |
| 1 | 117 | 1966-03-27 | 0 | 3025 | 2042370 | 221860 | G |   |
| 1 | 118 | 1966-03-27 | 0 | 3025 | 2042290 | 223620 | G |   |
| 2 | 121 | 1966-03-27 | 180 | 3050 | 2044590 | 224790 | G |   |
| 2 | 122 | 1966-03-27 | 180 | 3050 | 2044590 | 222920 | G |   |
| 2 | 123 | 1966-03-27 | 180 | 3050 | 2044430 | 221170 | G |   |
| 2 | 124 | 1966-03-27 | 180 | 3050 | 2044530 | 219450 | C | cloud |
| 2 | 125 | 1966-03-27 | 180 | 3050 | 2044510 | 217480 | C | cloud, most of frame |
| 2 | 126 | 1966-03-27 | 180 | 3050 | 2044450 | 215620 | C | cloud |
| 2 | 127 | 1966-03-27 | 180 | 3050 | 2044560 | 213850 | G |   |
| 2 | 128 | 1966-03-27 | 180 | 3050 | 2044600 | 211990 | G |   |
| 2R | 131 | 1966-04-10 | 180 | 3000 | 2044540 | 221150 | G | line 2 reflown, clouds on 27 Mar |
| 2R | 132 | 1966-04-10 | 180 | 3000 | 2044580 | 219370 | G |   |
| 2R | 133 | 1966-04-10 | 180 | 3000 | 2044540 | 217670 | G |   |
| 2R | 134 | 1966-04-10 | 180 | 3000 | 2044540 | 215660 | G |   |
| 2R | 135 | 1966-04-10 | 180 | 3000 | 2044400 | 214000 | G |   |
| 3 | 138 | 1966-04-10 | 0 | 3000 | 2046570 | 212150 | G |   |
| 3 | 139 | 1966-04-10 | 0 | 3000 | 2046650 | 213970 | G |   |
| 3 | 140 | 1966-04-10 | 0 | 3000 | 2046770 | 215710 | G |   |
| 3 | 141 | 1966-04-10 | 0 | 3000 | 2046710 | 217470 | G |   |
| 3 | 142 | 1966-04-10 | 0 | 3000 | 2046740 | 219330 | H | light haze |
| 3 | 143 | 1966-04-10 | 0 | 3000 | 2046670 | 221200 | G |   |
| 3 | 144 | 1966-04-10 | 0 | 3000 | 2046550 | 222850 | G | not in scan order |

**Sheet: VA74-19**

| Roll VA74-19   Hallett Aero Mapping   5 Oct 1974 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above ground. Centers in NAD27 lat/long. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Latitude N (d-m-s) | Longitude W (d-m-s) | Cond. | Remarks |
| 1 | 3 | 351 | 4800 | 40-49-06.3 | 73-50-32.1 | G |   |
| 1 | 4 | 351 | 4800 | 40-49-34.9 | 73-50-39.4 | G |   |
| 1 | 5 | 351 | 4800 | 40-50-02.5 | 73-50-43.7 | G |   |
| 1 | 6 | 351 | 4800 | 40-50-31.8 | 73-50-51.4 | G |   |
| 1 | 7 | 351 | 4800 | 40-50-58.3 | 73-50-56.7 | G |   |
| 2 | 10 | 171 | 4750 | 40-50-44.3 | 73-50-00.9 | G |   |
| 2 | 11 | 171 | 4750 | 40-50-15.6 | 73-49-57.5 | G |   |
| 2 | 12 | 171 | 4750 | 40-49-48.7 | 73-49-52.4 | T | torn at splice |
| 2 | 13 | 171 | 4750 | 40-49-21.9 | 73-49-46.6 | G |   |
| 2 | 14 | 171 | 4750 | 40-48-51.9 | 73-49-39.6 | G |   |

**Sheet: VA80-07**

| Roll VA80-07   Tri-Harbor Photogrammetric   6 Apr 1980 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD27 lat/long. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Latitude N (d-m-s) | Longitude W (d-m-s) | Cond. | Remarks |
| 1 | 201 | 345 | 3600 | 40-48-23.1 | 73-50-11.1 | G |   |
| 1 | 202 | 345 | 3600 | 40-48-43.7 | 73-50-20.3 | G |   |
| 1 | 203 | 345 | 3600 | 40-49-04.2 | 73-50-27.5 | G |   |
| 1 | 204 | 345 | 3600 | 40-49-24.3 | 73-50-32.7 | G |   |
| 1 | 205 | 345 | 3600 | 40-49-46.2 | 73-50-40.6 | G |   |
| 1 | 206 | 345 | 3600 | 40-50-06.6 | 73-50-47.6 | G |   |
| 2 | 209 | 165 | 3600 | 40-50-47.9 | 73-50-20.7 | G |   |
| 2 | 210 | 165 | 3600 | 40-50-27.2 | 73-50-12.7 | G |   |
| 2 | 211 | 165 | 3600 | 40-50-05.7 | 73-50-07.6 | G |   |
| 2 | 212 | 165 | 3600 | 40-49-46.8 | 73-49-58.9 | G |   |
| 2 | 213 | 165 | 3600 | 40-49-25.1 | 73-49-52.4 | S | fine scratches |
| 2 | 214 | 165 | 3600 | 40-49-05.2 | 73-49-45.0 | G |   |
| 2 | 215 | 165 | 3600 | 40-48-45.3 | 73-49-37.8 | G |   |
| 3 | 218 | 345 | 3650 | 40-48-30.5 | 73-49-30.9 | G |   |
| 3 | 219 | 345 | 3650 | 40-48-51.1 | 73-49-40.2 | G |   |
| 3 | 220 | 345 | 3650 | 40-49-11.9 | 73-49-45.9 | G |   |
| 3 | 221 | 345 | 3650 | 40-49-32.3 | 73-49-53.0 | G |   |
| 3 | 222 | 345 | 3650 | 40-49-53.2 | 73-50-00.2 | G |   |

**Sheet: VA87-03**

| Roll VA87-03   Tri-Harbor Photogrammetric   18 Apr 1987 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in feet above sea level. Centers in NAD83 State Plane. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (ft) | Easting (ft) | Northing (ft) | Cond. | Remarks |
| 1 | 22 | 0 | 6025 | 1027290 | 232170 | G |   |
| 1 | 23 | 0 | 6025 | 1027310 | 235840 | G |   |
| 1 | 24 | 0 | 6025 | 1027400 | 239200 | G |   |
| 1 | 25 | 0 | 6025 | 1027320 | 242930 | G |   |
| 1 | 26 | 0 | 6025 | 1027320 | 246600 | G |   |
| 2 | 29 | 180 | 6025 | 1031870 | 247460 | G |   |
| 2 | 30 | 180 | 6025 | 1031910 | 243880 | G |   |
| 2 | 31 | 180 | 6025 | 1031940 | 240390 | C | scattered cloud |
| 2 | 32 | 180 | 6025 | 1031920 | 236790 | G |   |
| 2 | 33 | 180 | 6025 | 1031910 | 233300 | G | not in scan order |

**Sheet: VA96-15**

| Roll VA96-15   Tri-Harbor Photogrammetric   7 Apr 1996 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Altitudes in meters above sea level. Centers in NAD83 lat/long. |   |   |   |   |   |   |   |
| Line | Frame | Azimuth | Altitude (m) | Latitude | Longitude | Cond. | Remarks |
| 1 | 1 | 3 | 1099.5 | 40.8075 | -73.8463 | G |   |
| 1 | 2 | 3 | 1101.2 | 40.8133 | -73.8457 | G |   |
| 1 | 3 | 3 | 1104.2 | 40.8193 | -73.8448 | G |   |
| 1 | 4 | 3 | 1101.4 | 40.8254 | -73.8445 | G |   |
| 1 | 5 | 3 | 1100.5 | 40.8309 | -73.8441 | G |   |
| 1 | 6 | 3 | 1105.6 | 40.8367 | -73.8438 | G |   |
| 1 | 7 | 3 | 1097.4 | 40.8427 | -73.8435 | G |   |
| 2 | 8 | 183 | 1095.9 | 40.843 | -73.833 | G |   |
| 2 | 9 | 183 | 1106.3 | 40.8374 | -73.8338 | G |   |
| 2 | 10 | 183 | 1101.2 | 40.8313 | -73.8342 | G |   |
| 2 | 11 | 183 | 1101.8 | 40.8252 | -73.8344 | G |   |
| 2 | 12 | 183 | 1104.8 | 40.8198 | -73.8348 | H | haze S half |
| 2 | 13 | 183 | 1107.7 | 40.814 | -73.8353 | G |   |
| 2 | 14 | 183 | 1100.5 | 40.8081 | -73.8362 | G |   |

## VAR\_2026-118\_scan\_log.csv

[Open the file](inputs/VAR_2026-118_scan_log.csv) · CSV table, 13 KB

| file\_name | roll | frame | scanned\_from | scanner | resolution | res\_unit | bits | bands | width\_px | height\_px | size\_mb | scan\_date | operator | status | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VA41\_06\_0041.tif | VA41-06 | 41 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11245 | 8855 | 95.0 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0042.tif | VA41-06 | 42 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11229 | 8842 | 94.7 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0043.tif | VA41-06 | 43 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11205 | 8824 | 94.3 | 2026-10-26 | GH | superseded | tone clipped in the shadows |
| VA41\_06\_0044.tif | VA41-06 | 44 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11253 | 8815 | 94.6 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0045.tif | VA41-06 | 45 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11258 | 8850 | 95.0 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0048.tif | VA41-06 | 48 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11234 | 8855 | 94.9 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0049.tif | VA41-06 | 49 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11249 | 8846 | 94.9 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0051.tif | VA41-06 | 51 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11191 | 8826 | 94.2 | 2026-10-26 | GH | delivered |   |
| VA41\_06\_0052.tif | VA41-06 | 52 | contact print | Epson 12000XL | 1200 | dpi | 8 | 1 | 11263 | 8803 | 94.6 | 2026-10-26 | GH | delivered |   |
| VA51\_02\_0007.tif | VA51-02 | 7 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11290 | 11309 | 121.8 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0008.tif | VA51-02 | 8 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11323 | 11332 | 122.4 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0009.tif | VA51-02 | 9 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11344 | 11336 | 122.6 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0010.tif | VA51-02 | 10 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11317 | 11313 | 122.1 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0011.tif | VA51-02 | 11 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11293 | 11279 | 121.5 | 2026-10-28 | GH | superseded | Newton rings |
| VA51\_02\_0012.tif | VA51-02 | 12 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11274 | 11310 | 121.6 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0015.tif | VA51-02 | 15 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11311 | 11297 | 121.9 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0016.tif | VA51-02 | 16 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11305 | 11341 | 122.3 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0017.tif | VA51-02 | 17 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11277 | 11316 | 121.7 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0018.tif | VA51-02 | 18 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11302 | 11294 | 121.7 | 2026-10-28 | GH | delivered |   |
| VA51\_02\_0019.tif | VA51-02 | 19 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11281 | 11319 | 121.8 | 2026-10-28 | GH | delivered |   |
| VA59\_11\_0101.tif | VA59-11 | 101 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11293 | 11298 | 121.7 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0102.tif | VA59-11 | 102 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11339 | 11278 | 122.0 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0103.tif | VA59-11 | 103 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11308 | 11284 | 121.7 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0104.tif | VA59-11 | 104 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11308 | 11348 | 122.4 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0107.tif | VA59-11 | 107 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11285 | 11286 | 121.5 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0108.tif | VA59-11 | 108 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11331 | 11338 | 122.5 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0109.tif | VA59-11 | 109 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11277 | 11326 | 121.8 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0110.tif | VA59-11 | 110 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11304 | 11346 | 122.3 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0113.tif | VA59-11 | 113 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11349 | 11344 | 122.8 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0114.tif | VA59-11 | 114 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11306 | 11321 | 122.1 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0115.tif | VA59-11 | 115 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11306 | 11299 | 121.8 | 2026-10-29 | JL | delivered |   |
| VA59\_11\_0116.tif | VA59-11 | 116 | negative | Vexcel UltraScan 5000 | 21 | um | 8 | 1 | 11290 | 11285 | 121.5 | 2026-10-29 | JL | delivered |   |
| VA66\_04\_0112.tif | VA66-04 | 112 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16999 | 16968 | 275.1 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0113.tif | VA66-04 | 113 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16971 | 16946 | 274.3 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0114.tif | VA66-04 | 114 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16966 | 16952 | 274.3 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0115.tif | VA66-04 | 115 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16974 | 16985 | 274.9 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0116.tif | VA66-04 | 116 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 17011 | 16971 | 275.3 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0117.tif | VA66-04 | 117 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16956 | 16967 | 274.4 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0118.tif | VA66-04 | 118 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16995 | 16999 | 275.5 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0121.tif | VA66-04 | 121 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16940 | 16984 | 274.4 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0122.tif | VA66-04 | 122 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 17009 | 16980 | 275.4 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0123.tif | VA66-04 | 123 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 17004 | 16986 | 275.4 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0124.tif | VA66-04 | 124 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16994 | 17005 | 275.6 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0125.tif | VA66-04 | 125 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16974 | 16983 | 274.9 | 2026-11-02 | JL | delivered |   |
| VA66\_04\_0126.tif | VA66-04 | 126 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 17004 | 16993 | 275.6 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0127.tif | VA66-04 | 127 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16941 | 16957 | 274.0 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0128.tif | VA66-04 | 128 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16958 | 16980 | 274.6 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0131.tif | VA66-04 | 131 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16938 | 16997 | 274.6 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0132.tif | VA66-04 | 132 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16939 | 16980 | 274.3 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0133.tif | VA66-04 | 133 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16933 | 16938 | 273.5 | 2026-11-03 | JL | superseded | out of focus on left side |
| VA66\_04\_0134.tif | VA66-04 | 134 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16983 | 16962 | 274.7 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0135.tif | VA66-04 | 135 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16999 | 16978 | 275.2 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0138.tif | VA66-04 | 138 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16970 | 16942 | 274.2 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0139.tif | VA66-04 | 139 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16987 | 16999 | 275.4 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0140.tif | VA66-04 | 140 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16995 | 17002 | 275.6 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0141.tif | VA66-04 | 141 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 17006 | 16952 | 274.9 | 2026-11-03 | JL | delivered |   |
| VA66\_04\_0142.tif | VA66-04 | 142 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16955 | 16961 | 274.3 | 2026-11-04 | JL | delivered |   |
| VA66\_04\_0143.tif | VA66-04 | 143 | negative | Vexcel UltraScan 5000 | 14 | um | 8 | 1 | 16983 | 16936 | 274.3 | 2026-11-04 | JL | delivered |   |
| VA74\_19\_0003.tif | VA74-19 | 3 | transparency | Vexcel UltraScan 5000 | 14 | um | 8 | 3 | 16965 | 16963 | 823.3 | 2026-11-05 | GH | delivered |   |

… (53 more rows in the original file)

## westchester\_creek\_sites.geojson

[Open the file](inputs/westchester_creek_sites.geojson) · map data, 4 KB

```
{
 "type": "FeatureCollection",
 "name": "westchester_creek_sites_2026-12",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-01",
    "site_name": "Former coal and fuel oil terminal",
    "location": "West bank, head of creek",
    "acres": 9.0
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8425005,
       40.8397772
      ],
      [
       -73.8405855,
       40.8396098
      ],
      [
       -73.8403663,
       40.8405702
      ],
      [
       -73.840689,
       40.8416685
      ],
      [
       -73.8423513,
       40.8417531
      ],
      [
       -73.8425005,
       40.8397772
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-02",
    "site_name": "Former roofing materials plant",
    "location": "West bank, upland",
    "acres": 15.8
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8454784,
       40.8336056
      ],
      [
       -73.8421542,
       40.8334364
      ],
      [
       -73.8419693,
       40.8351928
      ],
      [
       -73.8436314,
       40.8353048
      ],
      [
       -73.8435941,
       40.8357988
      ],
      [
       -73.8452924,
       40.8358834
      ],
      [
       -73.8454784,
       40.8336056
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-03",
    "site_name": "Former auto salvage yard",
    "location": "West bank",
    "acres": 5.5
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8429257,
       40.8280852
      ],
      [
       -73.8415166,
       40.828001
      ],
      [
       -73.8413681,
       40.8296751
      ],
      [
       -73.8427772,
       40.8297593
      ],
      [
       -73.8429257,
       40.8280852
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-04",
    "site_name": "Former asphalt batch plant",
    "location": "East bank",
    "acres": 7.2
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8372483,
       40.8298614
      ],
      [
       -73.8351529,
       40.8296938
      ],
      [
       -73.8349327,
       40.8310384
      ],
      [
       -73.8361245,
       40.8313146
      ],
      [
       -73.8371004,
       40.8312336
      ],
      [
       -73.8372483,
       40.8298614
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-05",
    "site_name": "Barge slip and lumber yard",
    "location": "West bank",
    "acres": 6.9
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8408099,
       40.8213578
      ],
      [
       -73.8396178,
       40.8212463
      ],
      [
       -73.8392866,
       40.823771
      ],
      [
       -73.8404064,
       40.8238824
      ],
      [
       -73.8408099,
       40.8213578
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-06",
    "site_name": "Filled marsh parcel",
    "location": "East bank, lower creek",
    "acres": 74.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8368153,
       40.8148746
      ],
      [
       -73.8323727,
       40.8144566
      ],
      [
       -73.8304554,
       40.8154693
      ],
      [
       -73.8302297,
       40.8189822
      ],
      [
       -73.8321771,
       40.8204123
      ],
      [
       -73.8354292,
       40.8202249
      ],
      [
       -73.8364827,
       40.8178934
      ],
      [
       -73.8368153,
       40.8148746
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "WC-07",
    "site_name": "Former boat yard and fuel dock",
    "location": "West bank, near mouth",
    "acres": 5.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -73.8404432,
       40.8085394
      ],
      [
       -73.8387458,
       40.8083724
      ],
      [
       -73.8384899,
       40.8096071
      ],
      [
       -73.8394284,
       40.8099104
      ],
      [
       -73.8403318,
       40.8098018
      ],
      [
       -73.8404432,
       40.8085394
      ]
     ]
    ]
   }
  }
 ]
}
```
