# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GS-07\_Trail\_Guide\_Map\_Compilation.docx

[Open the file](inputs/GS-07_Trail_Guide_Map_Compilation.docx) · Word document, 40 KB

**GS-07 Trail Guide Map Compilation**

Owner: Andrea Stevens, GIS Coordinator. Rev. 4, October 2024.

A compile is the clean, registered set of layers that Communications builds a printed trail guide from. The designer works in Illustrator and does not edit geometry, so what is in the compile is what prints.

#### 1. What goes to Communications

- One GeoPackage, SITE_YEAR_compile.gpkg, holding the layers in section 3 and nothing else.

- One check plot, SITE_YEAR_checkplot.pdf (section 6).

#### 2. Coordinate system and frame

NAD83 State Plane Ohio South, US survey feet, EPSG:3735. Elevations in feet, NAVD88. Treat WGS84 and NAD83 as the same; the difference does not show at our scales.

Each site has a fixed frame. Cut every line and polygon layer at the frame, and drop points outside it. The trail guide frame for Harker Run Preserve (HRP) is:

| **Site** | **Scale**               | **West**  | **South** | **East**  | **North** | **Size on paper** |
|----------|-------------------------|-----------|-----------|-----------|-----------|-------------------|
| HRP      | 1:7,200 (1 in = 600 ft) | 1,331,000 | 444,000   | 1,339,400 | 449,400   | 14 x 9 in         |

#### 3. Layers

| **Layer**   | **Geometry**       | **Fields**                                          | **What goes in**                                                                                                                                                            |
|-------------|--------------------|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| map_frame   | Polygon            | site, scale                                         | The frame above.                                                                                                                                                            |
| boundary    | Polygon            | name, acres                                         | One polygon for the preserve. Last compile plus land acquired since, from the county parcel layer. No slivers along the join. Acres to 0.1, from the finished polygon.      |
| trails      | MultiLineString    | name, blaze, difficulty, surface, use, miles        | Open trails only, one feature per named trail. See section 4.                                                                                                               |
| amenities   | Point              | asset_id, type, label, source                       | From the asset register. See section 5.                                                                                                                                     |
| roads       | MultiLineString    | name, road_class                                    | County centerlines, one feature per named road. road_class is Major (county classes 1 to 4), Local (5, 6) or Park Drive (8). Leave out private drives.                      |
| streams     | MultiLineString    | name, flow                                          | County streams. flow is Perennial or Intermittent. Leave out connectors through lakes and ponds, and unnamed reaches whose whole length is under 400 ft.                    |
| waterbodies | Polygon            | name, acres                                         | County lakes and ponds of 0.25 acre or more. Acres to 0.1.                                                                                                                  |
| contours    | LineString         | elev_ft, kind                                       | From the bare-earth DEM. 20 ft interval, kind is Index on every 100 ft and Intermediate on the rest. Leave out closed rings under 500 ft around. A light smoothing is fine. |
| sources     | Table, no geometry | layer, source, owner, source_date, source_crs, note | One row for each source used in each layer. note says what was done with it. Communications takes the credit lines from here.                                               |

Names are written as they should read on the map: Harker Ridge Rd, not HARKER RIDGE RD. Leave the name empty where the county has none.

#### 4. Trails

- Start from the last compile. Where the trail crew has walked a new alignment with GPS, the GPS line replaces the old one.

- Clean the GPS line before it goes in: take out stray fixes and stops, then thin it so no point moves more than 5 ft.

- Trails that meet on the ground meet in the data. Carry the end of a GPS line onto the trail it joins.

- miles is measured from the finished line and given to 0.1.

- Where one trail has two surfaces, give the one that covers more of its length.

Codes in the old compile, and the words to use in this one:

| **Field**  | **Codes**                                                                             |
|------------|---------------------------------------------------------------------------------------|
| blaze      | BLU Blue, GRN Green, GRY Gray, ORG Orange, PUR Purple, RED Red, WHT White, YEL Yellow |
| difficulty | E Easy, M Moderate, D Difficult                                                       |
| surface    | NAT Natural, GRV Gravel, PAV Paved                                                    |
| use        | H Hiking, HB Hiking and biking                                                        |

#### 5. Amenities

Show these types when the asset is In Service or Seasonal: Nature Center, Parking, Restroom, Drinking Water, Shelter, Playground, Trailhead Kiosk, Overlook, Footbridge. Nothing else from the register goes on a trail guide.

- type is the register’s asset type, as written above.

- label is the public name, for nature centers, parking, shelters and overlooks only. Drop capacities and remarks: Beech Shelter, not Beech Shelter (cap 60).

- source is Asset register or Trail crew GPS. An item that is not in the register yet has no asset_id; leave it empty.

#### 6. Check plot

An 11 x 17 landscape PDF at the exact frame scale, so it can be laid over the printed proof. It shows every layer inside the frame, with each trail and road named and the amenity types told apart. Outside the frame: site and date, scale bar, grid north arrow, a key, the credit lines, and the words COMPILATION CHECK PLOT. Plain line work is enough; Communications does the styling.

## HRP\_2023\_compile.gpkg

[Open the file](inputs/HRP_2023_compile.gpkg) · map data, 68 KB

**Table: map\_frame** (1 rows)

| fid | geom | SITE | SCALE |
|---|---|---|---|
| 1 | (binary) | HRP | 7200 |

**Table: boundary** (1 rows)

| fid | geom | NAME | ACRES |
|---|---|---|---|
| 1 | (binary) | Harker Run Preserve | 585.8 |

**Table: trails** (16 rows)

| fid | geom | SEG\_ID | TRAIL | BLAZE | DIFF | SURF | USE\_CD | LEN\_FT | EDIT\_DT |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | HR-01 | Harker Run Trail | BLU | M | NAT | H | 717 | 2023-01-10 |
| 2 | (binary) | HR-02 | Harker Run Trail | BLU | M | NAT | H | 2386 | 2023-01-20 |
| 3 | (binary) | HR-03 | Harker Run Trail | BLU | M | NAT | H | 971 | 2023-01-20 |
| 4 | (binary) | HR-04 | Harker Run Trail | BLU | M | NAT | H | 298 | 2023-01-09 |
| 5 | (binary) | HR-05 | Harker Run Trail | BLU | M | NAT | H | 196 | 2023-01-20 |
| 6 | (binary) | HR-06 | Harker Run Trail | BLU | M | NAT | H | 3925 | 2023-01-12 |
| 7 | (binary) | HR-07 | Harker Run Trail | BLU | M | NAT | H | 783 | 2023-01-11 |
| 8 | (binary) | HR-08 | Harker Run Trail | BLU | M | NAT | H | 1065 | 2023-01-23 |
| 9 | (binary) | OV-01 | Overlook Trail | RED | E | NAT | H | 1603 | 2023-01-10 |
| 10 | (binary) | QT-01 | Quarry Trail | ORG | D | NAT | H | 2190 | 2023-01-09 |
| 11 | (binary) | OM-01 | Old Mill Spur | GRY | M | NAT | H | 962 | 2023-01-13 |
| 12 | (binary) | SY-01 | Sycamore Loop | YEL | E | NAT | H | 2100 | 2023-01-23 |
| 13 | (binary) | SY-02 | Sycamore Loop | YEL | E | NAT | H | 2241 | 2023-01-13 |
| 14 | (binary) | BC-01 | Buckeye Connector | WHT | M | GRV | HB | 5408 | 2023-01-11 |
| 15 | (binary) | LL-01 | Lake Loop | GRN | E | PAV | H | 1700 | 2023-01-23 |

… (1 more rows in the original file)

## HRP\_asset\_export\_2026-02-06.xlsx

[Open the file](inputs/HRP_asset_export_2026-02-06.xlsx) · Excel workbook, 10 KB

**Sheet: Assets**

| QCRPD Asset Register - site export |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Site: HRP  Harker Run Preserve |   |   | Run 02/06/2026 08:14 |   | L. Perkins |   |   |   |   |   |   |
| ASSET\_ID | ASSET\_TYPE | DESCRIPTION | STATUS | LAT | LON | SP\_X | SP\_Y | INSTALL\_YR | LAST\_INSP | COND | NOTES |
| BN-01 | Bench | Standard | In Service | 39.2026 | -84.7413 |   |   | 2002 | 2025-08-18 | Good |   |
| BN-02 | Bench | Standard | In Service | 39.205 | -84.7418 |   |   | 2000 | 2025-10-18 | Poor |   |
| BN-03 | Bench | Memorial | In Service | 39.2062 | -84.7339 |   |   | 2006 | 2025-07-21 | Fair |   |
| BN-04 | Bench | Standard | In Service | 39.2088 | -84.7293 |   |   | 2021 | 2025-08-21 | Good |   |
| BN-05 | Bench | Standard | In Service | 39.2046 | -84.7271 |   |   | 2012 | 2025-04-23 | Good |   |
| BN-06 | Bench | Memorial | In Service | 39.2007 | -84.7425 |   |   | 2017 | 2025-04-06 | Good |   |
| BN-07 | Bench | Standard | In Service | 39.2009 | -84.745 |   |   | 1999 | 2025-09-04 | Good |   |
| BN-08 | Bench | Standard | In Service | 39.2005 | -84.7383 |   |   | 2008 | 2025-09-02 | Fair |   |
| BN-09 | Bench | Memorial | In Service | 39.2009 | -84.733 |   |   | 2008 | 2025-05-20 | Poor |   |
| BN-10 | Bench | Standard | In Service | 39.2007 | -84.7265 |   |   | 1999 | 2025-11-02 | Good |   |
| BN-11 | Bench | Standard | In Service | 39.1991 | -84.7259 |   |   | 2002 | 2025-08-18 | Good |   |
| BN-12 | Bench | Memorial | In Service | 39.1981 | -84.7288 |   |   | 2015 | 2025-11-06 | Good |   |
| BN-13 | Bench | Standard | In Service | 39.1994 | -84.7308 |   |   | 2007 | 2025-09-01 | Fair |   |
| BN-14 | Bench | Standard | In Service | 39.2035 | -84.7313 |   |   | 2016 | 2025-05-11 | Good |   |
| BN-15 | Bench | Memorial | In Service | 39.2043 | -84.7292 |   |   | 2019 | 2025-11-14 | Poor |   |
| BN-16 | Bench | Standard | In Service | 39.2085 | -84.7357 |   |   | 2012 | 2025-09-05 | Poor |   |
| CV-01 | Culvert | 12in CMP | In Service | 39.2028 | -84.7421 |   |   | 2010 | 2025-04-12 | Fair |   |
| CV-02 | Culvert | 18in HDPE | In Service | 39.208 | -84.7319 |   |   | 2007 | 2025-04-19 | Good |   |
| CV-03 | Culvert | 24in HDPE | In Service | 39.2005 | -84.7363 |   |   | 2012 | 2025-06-02 | Good |   |
| CV-04 | Culvert | 12in CMP | In Service |   |   | 1335518 | 445335 | 1995 | 2025-09-09 | Good |   |
| CV-05 | Culvert | 18in HDPE | In Service | 39.1987 | -84.7279 |   |   | 2019 | 2025-06-05 | Fair |   |
| CV-06 | Culvert | 24in HDPE | In Service | 39.2038 | -84.7303 |   |   | 2017 | 2025-06-20 | Good |   |
| CV-07 | Culvert | 12in CMP | In Service | 39.2093 | -84.7357 |   |   | 2010 | 2025-06-18 | Good |   |
| DW-01 | Drinking Water | Bottle filler, nature center | In Service | 39.2004 | -84.7404 |   |   | 2017 | 2025-04-27 | Good |   |
| DW-02 | Drinking Water | Fountain, Lake Lot | Seasonal |   |   | 1336981 | 445265 | 1996 | 2025-08-12 | Fair | Water off Nov-Mar |
| DW-03 | Drinking Water | Hand pump, North Lot | Out of Service |   |   | 1335291 | 448833 | 1984 | 2025-06-04 | Fair | Failed bacteria 2019 |
| FB-01 | Footbridge | Steel, 24 ft | In Service | 39.2085 | -84.7291 |   |   | 2020 | 2025-05-13 | Fair |   |
| FB-02 | Footbridge | Timber, 16 ft | In Service | 39.2056 | -84.7351 |   |   | 2017 | 2025-07-26 | Good |   |
| FB-03 | Footbridge | Fiberglass, 12 ft | In Service | 39.2041 | -84.7427 |   |   | 2002 | 2025-10-20 | Fair |   |
| FB-04 | Footbridge | Timber, 16 ft | In Service | 39.2086 | -84.7302 |   |   | 2009 | 2025-05-27 | Fair |   |
| FB-05 | Footbridge | Steel, 32 ft | Removed | 39.2054 | -84.7376 |   |   | 2015 |   |   | Washed out May 2025 |
| FB-06 | Footbridge | Timber, 16 ft | In Service | 39.2056 | -84.7408 |   |   | 2013 | 2025-05-15 | Fair |   |
| FB-07 | Footbridge | Fiberglass, 32 ft | In Service | 39.2012 | -84.7334 |   |   | 2013 | 2025-04-14 | Fair |   |
| FB-08 | Footbridge | Timber, 16 ft | In Service | 39.1983 | -84.7313 |   |   | 2003 | 2025-05-15 | Good |   |
| FB-09 | Footbridge | Steel, 12 ft | In Service | 39.1994 | -84.7255 |   |   | 1998 | 2025-09-15 | Poor |   |
| FB-10 | Footbridge | Timber, 32 ft | In Service | 39.2007 | -84.7262 |   |   | 2017 | 2025-04-03 | Good |   |
| FB-11 | Footbridge | Fiberglass, 32 ft | In Service | 39.1981 | -84.7288 |   |   | 2000 | 2025-09-20 | Fair |   |
| FB-12 | Footbridge | Timber, 24 ft | Out of Service | 39.2057 | -84.7366 |   |   | 1999 | 2025-09-01 | Good | Barricaded with spur |
| FB-13 | Footbridge | Steel, 32 ft | Out of Service | 39.2049 | -84.7363 |   |   | 2019 | 2025-05-02 | Good | Barricaded with spur |
| GT-01 | Gate | Bollard | In Service | 39.2004 | -84.7401 |   |   | 2009 | 2025-07-21 | Good |   |
| GT-02 | Gate | Bollard | In Service | 39.2009 | -84.7285 |   |   | 2015 | 2025-06-15 | Good |   |
| GT-03 | Gate | Bollard | In Service | 39.2108 | -84.7348 |   |   | 2009 | 2025-05-20 | Good |   |
| GT-04 | Gate | Swing gate | In Service | 39.1979 | -84.7396 |   |   | 2016 | 2025-07-24 | Good |   |
| GT-05 | Gate | Swing gate | In Service | 39.2031 | -84.7223 |   |   | 2018 | 2025-10-26 | Fair |   |
| KI-01 | Trailhead Kiosk | Main Lot kiosk | In Service | 39.2004 | -84.7401 |   |   | 2012 | 2025-08-27 | Good |   |
| KI-02 | Trailhead Kiosk | Lake Lot kiosk | In Service | 39.2009 | -84.7286 |   |   | 2012 | 2025-05-12 | Good |   |
| KI-03 | Trailhead Kiosk | North Lot kiosk | In Service | 39.2107 | -84.7349 |   |   | 2012 | 2025-04-08 | Fair |   |
| KI-04 | Trailhead Kiosk | Old Mill kiosk | Removed | 39.2058 | -84.7364 |   |   | 1999 |   |   | Pulled with spur closure |
| NC-01 | Nature Center | Harker Run Nature Center | In Service |   |   | 1333615 | 445113 | 1991 | 2025-04-27 | Fair |   |
| OL-01 | Overlook | Harker Run Overlook | Removed |   |   | 1332300 | 445398 | 1994 |   |   | Deck out Nov 2025, replacement not entered yet |
| OL-02 | Overlook | Lake Dam Overlook | In Service | 39.1982 | -84.7311 |   |   | 2003 | 2025-06-04 | Good |   |
| PG-01 | Playground | Lake Lot playground | In Service | 39.2009 | -84.7291 |   |   | 2014 | 2025-04-04 | Good |   |
| PK-01 | Parking | Main Lot (84 sp) | In Service |   |   | 1333808 | 445019 | 1988 | 2025-08-23 | Good |   |
| PK-02 | Parking | Lake Lot (52 sp) | In Service |   |   | 1337067 | 445177 | 1996 | 2025-07-26 | Fair |   |
| PK-03 | Parking | North Lot (18 sp, gravel) | In Service | 39.2108 | -84.7347 |   |   | 2009 | 2025-07-03 | Fair |   |
| RR-01 | Restroom | Flush, at nature center | In Service |   |   | 1333657 | 444990 | 1991 | 2025-08-03 | Good |   |
| RR-02 | Restroom | Flush, Lake Lot | Seasonal |   |   | 1336938 | 445243 | 1996 | 2025-07-04 | Good | Water off Nov-Mar |

… (13 more rows in the original file)

**Sheet: Field notes**

| FIELD | MEANING |
|---|---|
| STATUS | In Service = open to public. Seasonal = open part of the year. Out of Service = there but closed. Removed = gone, record kept. Proposed = not built. |
| LAT / LON | WGS84 decimal degrees, collected since 2012 |
| SP\_X / SP\_Y | NAD83 State Plane Ohio South, US survey feet. Assets located before 2012 and not re-shot since. |
| LAST\_INSP | Last inspection, Facilities |

## HRP\_lidar\_dem.zip

[Open the file](inputs/HRP_lidar_dem.zip) · ZIP archive, 525 KB

```
hrp_bare_earth_5m.tif  (537,128 bytes)
hrp_bare_earth_5m_metadata.txt  (810 bytes)
```

## HRP\_trailcrew\_gps\_2026-01.gpx

[Open the file](inputs/HRP_trailcrew_gps_2026-01.gpx) · GPX file, 74 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="Garmin GPSMAP 67" xmlns="http://www.topografix.com/GPX/1/1">
<metadata><name>HRP trail crew Jan 2026</name><desc>QCRPD Trails, unit 3</desc><time>2026-01-22T13:05:00Z</time></metadata>
<wpt lat="39.2063125" lon="-84.7393851"><ele>243.8</ele><time>2026-01-14T15:27:20Z</time><name>WP031</name><cmt>Bench pad</cmt><desc>old bench pad, pulled</desc></wpt>
<wpt lat="39.2061988" lon="-84.7386407"><ele>228.5</ele><time>2026-01-14T15:31:05Z</time><name>WP032</name><cmt>Tree down</cmt><desc>14in ash across tread, cut 1/15</desc></wpt>
<wpt lat="39.2006735" lon="-84.7469914"><ele>218.2</ele><time>2026-01-14T18:46:30Z</time><name>WP033</name><cmt>Overlook deck</cmt><desc>new deck, N end</desc></wpt>
<wpt lat="39.2089069" lon="-84.7287573"><ele>218.4</ele><time>2026-01-21T15:07:10Z</time><name>WP034</name><cmt>Footbridge</cmt><desc>24 ft fiberglass, new</desc></wpt>
<wpt lat="39.2084902" lon="-84.7290604"><ele>217.7</ele><time>2026-01-21T15:03:00Z</time><name>WP035</name><cmt>Kiosk</cmt><desc>Pawpaw kiosk at lower jct</desc></wpt>
<wpt lat="39.2007293" lon="-84.7284872"><ele>267.1</ele><time>2026-01-21T17:40:00Z</time><name>WP036</name><cmt>Truck</cmt><desc></desc></wpt>
<trk><name>TRK012</name><cmt>HR reroute</cmt><trkseg>
<trkpt lat="39.2054269" lon="-84.7400337"><ele>218.9</ele><time>2026-01-14T15:22:10Z</time></trkpt>
<trkpt lat="39.2054535" lon="-84.7400284"><ele>219.6</ele><time>2026-01-14T15:22:15Z</time></trkpt>
<trkpt lat="39.2054818" lon="-84.7400190"><ele>220.4</ele><time>2026-01-14T15:22:20Z</time></trkpt>
<trkpt lat="39.2055083" lon="-84.7400089"><ele>221.9</ele><time>2026-01-14T15:22:25Z</time></trkpt>
<trkpt lat="39.2055342" lon="-84.7399997"><ele>222.1</ele><time>2026-01-14T15:22:30Z</time></trkpt>
<trkpt lat="39.2055649" lon="-84.7399954"><ele>221.8</ele><time>2026-01-14T15:22:35Z</time></trkpt>
<trkpt lat="39.2055920" lon="-84.7399905"><ele>221.9</ele><time>2026-01-14T15:22:40Z</time></trkpt>
<trkpt lat="39.2056191" lon="-84.7399855"><ele>222.6</ele><time>2026-01-14T15:22:45Z</time></trkpt>
<trkpt lat="39.2056478" lon="-84.7399882"><ele>223.1</ele><time>2026-01-14T15:22:50Z</time></trkpt>
<trkpt lat="39.2056766" lon="-84.7399889"><ele>222.3</ele><time>2026-01-14T15:22:55Z</time></trkpt>
<trkpt lat="39.2057074" lon="-84.7399870"><ele>222.5</ele><time>2026-01-14T15:23:00Z</time></trkpt>
<trkpt lat="39.2057344" lon="-84.7399867"><ele>221.2</ele><time>2026-01-14T15:23:05Z</time></trkpt>
<trkpt lat="39.2057629" lon="-84.7399888"><ele>221.1</ele><time>2026-01-14T15:23:10Z</time></trkpt>
<trkpt lat="39.2057922" lon="-84.7399905"><ele>219.9</ele><time>2026-01-14T15:23:15Z</time></trkpt>
<trkpt lat="39.2058208" lon="-84.7399914"><ele>220.1</ele><time>2026-01-14T15:23:20Z</time></trkpt>
<trkpt lat="39.2058496" lon="-84.7399930"><ele>219.6</ele><time>2026-01-14T15:23:25Z</time></trkpt>
<trkpt lat="39.2058779" lon="-84.7399915"><ele>220.1</ele><time>2026-01-14T15:23:30Z</time></trkpt>
<trkpt lat="39.2059045" lon="-84.7399926"><ele>219.7</ele><time>2026-01-14T15:23:35Z</time></trkpt>
<trkpt lat="39.2059325" lon="-84.7400007"><ele>220.9</ele><time>2026-01-14T15:23:40Z</time></trkpt>
<trkpt lat="39.2059601" lon="-84.7400062"><ele>221.2</ele><time>2026-01-14T15:23:45Z</time></trkpt>
<trkpt lat="39.2059893" lon="-84.7400161"><ele>222.0</ele><time>2026-01-14T15:23:50Z</time></trkpt>
<trkpt lat="39.2060142" lon="-84.7400293"><ele>222.9</ele><time>2026-01-14T15:23:55Z</time></trkpt>
<trkpt lat="39.2060332" lon="-84.7400539"><ele>224.2</ele><time>2026-01-14T15:24:00Z</time></trkpt>
<trkpt lat="39.2060164" lon="-84.7400791"><ele>224.2</ele><time>2026-01-14T15:24:05Z</time></trkpt>
<trkpt lat="39.2059947" lon="-84.7401005"><ele>224.9</ele><time>2026-01-14T15:24:10Z</time></trkpt>
<trkpt lat="39.2059770" lon="-84.7401221"><ele>225.2</ele><time>2026-01-14T15:24:15Z</time></trkpt>
<trkpt lat="39.2059760" lon="-84.7401495"><ele>226.9</ele><time>2026-01-14T15:24:20Z</time></trkpt>
<trkpt lat="39.2060013" lon="-84.7401672"><ele>227.2</ele><time>2026-01-14T15:24:25Z</time></trkpt>
<trkpt lat="39.2060297" lon="-84.7401757"><ele>226.7</ele><time>2026-01-14T15:24:30Z</time></trkpt>
<trkpt lat="39.2060583" lon="-84.7401832"><ele>227.3</ele><time>2026-01-14T15:24:35Z</time></trkpt>
<trkpt lat="39.2060867" lon="-84.7401831"><ele>227.1</ele><time>2026-01-14T15:24:40Z</time></trkpt>
<trkpt lat="39.2061159" lon="-84.7401839"><ele>227.4</ele><time>2026-01-14T15:24:45Z</time></trkpt>
<trkpt lat="39.2061423" lon="-84.7401843"><ele>227.6</ele><time>2026-01-14T15:24:50Z</time></trkpt>
<trkpt lat="39.2061714" lon="-84.7401859"><ele>228.3</ele><time>2026-01-14T15:24:55Z</time></trkpt>
<trkpt lat="39.2062007" lon="-84.7401829"><ele>229.7</ele><time>2026-01-14T15:25:00Z</time></trkpt>
<trkpt lat="39.2062285" lon="-84.7401823"><ele>231.4</ele><time>2026-01-14T15:25:05Z</time></trkpt>
<trkpt lat="39.2062564" lon="-84.7401800"><ele>232.6</ele><time>2026-01-14T15:25:10Z</time></trkpt>
<trkpt lat="39.2062849" lon="-84.7401770"><ele>233.7</ele><time>2026-01-14T15:25:15Z</time></trkpt>
<trkpt lat="39.2063117" lon="-84.7401659"><ele>234.9</ele><time>2026-01-14T15:25:20Z</time></trkpt>
<trkpt lat="39.2063291" lon="-84.7401386"><ele>236.9</ele><time>2026-01-14T15:25:25Z</time></trkpt>
<trkpt lat="39.2063234" lon="-84.7401041"><ele>237.7</ele><time>2026-01-14T15:25:30Z</time></trkpt>
<trkpt lat="39.2063142" lon="-84.7400692"><ele>238.2</ele><time>2026-01-14T15:25:35Z</time></trkpt>
<trkpt lat="39.2063061" lon="-84.7400349"><ele>239.8</ele><time>2026-01-14T15:25:40Z</time></trkpt>
<trkpt lat="39.2062973" lon="-84.7400033"><ele>240.9</ele><time>2026-01-14T15:25:45Z</time></trkpt>
<trkpt lat="39.2062888" lon="-84.7399696"><ele>240.9</ele><time>2026-01-14T15:25:50Z</time></trkpt>
<trkpt lat="39.2062788" lon="-84.7399375"><ele>241.3</ele><time>2026-01-14T15:25:55Z</time></trkpt>
<trkpt lat="39.2062679" lon="-84.7399022"><ele>241.4</ele><time>2026-01-14T15:26:00Z</time></trkpt>
<trkpt lat="39.2062621" lon="-84.7398687"><ele>242.4</ele><time>2026-01-14T15:26:05Z</time></trkpt>
<trkpt lat="39.2062575" lon="-84.7398356"><ele>243.0</ele><time>2026-01-14T15:26:10Z</time></trkpt>
<trkpt lat="39.2062523" lon="-84.7397985"><ele>242.7</ele><time>2026-01-14T15:26:15Z</time></trkpt>
<trkpt lat="39.2062476" lon="-84.7397643"><ele>243.4</ele><time>2026-01-14T15:26:20Z</time></trkpt>
<trkpt lat="39.2062482" lon="-84.7397300"><ele>243.9</ele><time>2026-01-14T15:26:25Z</time></trkpt>
<trkpt lat="39.2062446" lon="-84.7396979"><ele>243.6</ele><time>2026-01-14T15:26:30Z</time></trkpt>
<trkpt lat="39.2062455" lon="-84.7396608"><ele>243.7</ele><time>2026-01-14T15:26:35Z</time></trkpt>
<trkpt lat="39.2062476" lon="-84.7396253"><ele>243.8</ele><time>2026-01-14T15:26:40Z</time></trkpt>
<trkpt lat="39.2062535" lon="-84.7395919"><ele>243.5</ele><time>2026-01-14T15:26:45Z</time></trkpt>
<trkpt lat="39.2062585" lon="-84.7395588"><ele>243.6</ele><time>2026-01-14T15:26:50Z</time></trkpt>
<trkpt lat="39.2062650" lon="-84.7395249"><ele>244.2</ele><time>2026-01-14T15:26:55Z</time></trkpt>
<trkpt lat="39.2064677" lon="-84.7390519"><ele>231.2</ele><time>2026-01-14T15:27:00Z</time></trkpt>
<trkpt lat="39.2063883" lon="-84.7390358"><ele>229.6</ele><time>2026-01-14T15:27:05Z</time></trkpt>
<trkpt lat="39.2062979" lon="-84.7394313"><ele>244.2</ele><time>2026-01-14T15:27:10Z</time></trkpt>
<trkpt lat="39.2063094" lon="-84.7393988"><ele>242.4</ele><time>2026-01-14T15:27:15Z</time></trkpt>
<trkpt lat="39.2063268" lon="-84.7393705"><ele>242.4</ele><time>2026-01-14T15:27:20Z</time></trkpt>
<trkpt lat="39.2063414" lon="-84.7393435"><ele>241.9</ele><time>2026-01-14T15:27:25Z</time></trkpt>
<trkpt lat="39.2063591" lon="-84.7393165"><ele>241.9</ele><time>2026-01-14T15:27:30Z</time></trkpt>
<trkpt lat="39.2063757" lon="-84.7392923"><ele>240.9</ele><time>2026-01-14T15:27:35Z</time></trkpt>
<trkpt lat="39.2063956" lon="-84.7392660"><ele>241.1</ele><time>2026-01-14T15:27:40Z</time></trkpt>
<trkpt lat="39.2064151" lon="-84.7392423"><ele>240.9</ele><time>2026-01-14T15:27:45Z</time></trkpt>
<trkpt lat="39.2064347" lon="-84.7392217"><ele>240.3</ele><time>2026-01-14T15:27:50Z</time></trkpt>
<trkpt lat="39.2064563" lon="-84.7392001"><ele>239.6</ele><time>2026-01-14T15:27:55Z</time></trkpt>
<trkpt lat="39.2064795" lon="-84.7391764"><ele>238.8</ele><time>2026-01-14T15:28:00Z</time></trkpt>
<trkpt lat="39.2065016" lon="-84.7391581"><ele>238.5</ele><time>2026-01-14T15:28:05Z</time></trkpt>
<trkpt lat="39.2065238" lon="-84.7391397"><ele>237.8</ele><time>2026-01-14T15:28:10Z</time></trkpt>
<trkpt lat="39.2065445" lon="-84.7391147"><ele>236.5</ele><time>2026-01-14T15:28:15Z</time></trkpt>
<trkpt lat="39.2065668" lon="-84.7390975"><ele>235.8</ele><time>2026-01-14T15:28:20Z</time></trkpt>
<trkpt lat="39.2065879" lon="-84.7390753"><ele>235.1</ele><time>2026-01-14T15:28:25Z</time></trkpt>
<trkpt lat="39.2066083" lon="-84.7390525"><ele>234.7</ele><time>2026-01-14T15:28:30Z</time></trkpt>
<trkpt lat="39.2066309" lon="-84.7390266"><ele>232.4</ele><time>2026-01-14T15:28:35Z</time></trkpt>
<trkpt lat="39.2066477" lon="-84.7389999"><ele>231.5</ele><time>2026-01-14T15:28:40Z</time></trkpt>
<trkpt lat="39.2066593" lon="-84.7389691"><ele>230.1</ele><time>2026-01-14T15:28:45Z</time></trkpt>
<trkpt lat="39.2066631" lon="-84.7389364"><ele>228.7</ele><time>2026-01-14T15:28:50Z</time></trkpt>
<trkpt lat="39.2066616" lon="-84.7388999"><ele>226.9</ele><time>2026-01-14T15:28:55Z</time></trkpt>
<trkpt lat="39.2066505" lon="-84.7388674"><ele>227.1</ele><time>2026-01-14T15:29:00Z</time></trkpt>
<trkpt lat="39.2066340" lon="-84.7388401"><ele>227.8</ele><time>2026-01-14T15:29:05Z</time></trkpt>
<trkpt lat="39.2066130" lon="-84.7388153"><ele>228.5</ele><time>2026-01-14T15:29:10Z</time></trkpt>
<trkpt lat="39.2065919" lon="-84.7387933"><ele>229.8</ele><time>2026-01-14T15:29:15Z</time></trkpt>
<trkpt lat="39.2065719" lon="-84.7387706"><ele>230.2</ele><time>2026-01-14T15:29:20Z</time></trkpt>
<trkpt lat="39.2065466" lon="-84.7387539"><ele>230.5</ele><time>2026-01-14T15:29:25Z</time></trkpt>
<trkpt lat="39.2065194" lon="-84.7387371"><ele>231.4</ele><time>2026-01-14T15:29:30Z</time></trkpt>
<trkpt lat="39.2064941" lon="-84.7387219"><ele>231.6</ele><time>2026-01-14T15:29:35Z</time></trkpt>
<trkpt lat="39.2064686" lon="-84.7387079"><ele>231.7</ele><time>2026-01-14T15:29:40Z</time></trkpt>
<trkpt lat="39.2064415" lon="-84.7386955"><ele>231.3</ele><time>2026-01-14T15:29:45Z</time></trkpt>
<trkpt lat="39.2064160" lon="-84.7386840"><ele>230.2</ele><time>2026-01-14T15:29:50Z</time></trkpt>
<trkpt lat="39.2063877" lon="-84.7386732"><ele>230.0</ele><time>2026-01-14T15:29:55Z</time></trkpt>
<trkpt lat="39.2063607" lon="-84.7386676"><ele>229.4</ele><time>2026-01-14T15:30:00Z</time></trkpt>
<trkpt lat="39.2063330" lon="-84.7386600"><ele>227.7</ele><time>2026-01-14T15:30:05Z</time></trkpt>
<trkpt lat="39.2063033" lon="-84.7386522"><ele>227.0</ele><time>2026-01-14T15:30:10Z</time></trkpt>
<trkpt lat="39.2064075" lon="-84.7382823"><ele>242.2</ele><time>2026-01-14T15:30:15Z</time></trkpt>
<trkpt lat="39.2062468" lon="-84.7386494"><ele>226.0</ele><time>2026-01-14T15:30:20Z</time></trkpt>
<trkpt lat="39.2062192" lon="-84.7386446"><ele>226.4</ele><time>2026-01-14T15:30:25Z</time></trkpt>
<trkpt lat="39.2061894" lon="-84.7386430"><ele>226.7</ele><time>2026-01-14T15:30:30Z</time></trkpt>
<trkpt lat="39.2061614" lon="-84.7386435"><ele>226.7</ele><time>2026-01-14T15:30:35Z</time></trkpt>
<trkpt lat="39.2061322" lon="-84.7386449"><ele>227.1</ele><time>2026-01-14T15:30:40Z</time></trkpt>
<trkpt lat="39.2061054" lon="-84.7386451"><ele>227.8</ele><time>2026-01-14T15:30:45Z</time></trkpt>
<trkpt lat="39.2060775" lon="-84.7386487"><ele>227.0</ele><time>2026-01-14T15:30:50Z</time></trkpt>
<trkpt lat="39.2060476" lon="-84.7386502"><ele>228.1</ele><time>2026-01-14T15:30:55Z</time></trkpt>
<trkpt lat="39.2060195" lon="-84.7386526"><ele>227.9</ele><time>2026-01-14T15:31:00Z</time></trkpt>
<trkpt lat="39.2059927" lon="-84.7386580"><ele>227.5</ele><time>2026-01-14T15:31:05Z</time></trkpt>
<trkpt lat="39.2059670" lon="-84.7386618"><ele>227.7</ele><time>2026-01-14T15:31:10Z</time></trkpt>
<trkpt lat="39.2059355" lon="-84.7386645"><ele>227.8</ele><time>2026-01-14T15:31:15Z</time></trkpt>
<trkpt lat="39.2059086" lon="-84.7386690"><ele>227.5</ele><time>2026-01-14T15:31:20Z</time></trkpt>
<trkpt lat="39.2058810" lon="-84.7386736"><ele>226.4</ele><time>2026-01-14T15:31:25Z</time></trkpt>
<trkpt lat="39.2058534" lon="-84.7386737"><ele>227.3</ele><time>2026-01-14T15:31:30Z</time></trkpt>
<trkpt lat="39.2058248" lon="-84.7386781"><ele>227.9</ele><time>2026-01-14T15:31:35Z</time></trkpt>
<trkpt lat="39.2057973" lon="-84.7386793"><ele>228.3</ele><time>2026-01-14T15:31:40Z</time></trkpt>
<trkpt lat="39.2057714" lon="-84.7386811"><ele>228.2</ele><time>2026-01-14T15:31:45Z</time></trkpt>
<trkpt lat="39.2057426" lon="-84.7386823"><ele>228.5</ele><time>2026-01-14T15:31:50Z</time></trkpt>
<trkpt lat="39.2057141" lon="-84.7386781"><ele>228.9</ele><time>2026-01-14T15:31:55Z</time></trkpt>
<trkpt lat="39.2056883" lon="-84.7386722"><ele>228.8</ele><time>2026-01-14T15:32:00Z</time></trkpt>
<trkpt lat="39.2056613" lon="-84.7386680"><ele>228.9</ele><time>2026-01-14T15:32:05Z</time></trkpt>
<trkpt lat="39.2056319" lon="-84.7386614"><ele>229.2</ele><time>2026-01-14T15:32:10Z</time></trkpt>
<trkpt lat="39.2056090" lon="-84.7386517"><ele>228.6</ele><time>2026-01-14T15:32:15Z</time></trkpt>
<trkpt lat="39.2055831" lon="-84.7386390"><ele>228.9</ele><time>2026-01-14T15:32:20Z</time></trkpt>
<trkpt lat="39.2055609" lon="-84.7386181"><ele>228.6</ele><time>2026-01-14T15:32:25Z</time></trkpt>
<trkpt lat="39.2055365" lon="-84.7386030"><ele>227.8</ele><time>2026-01-14T15:32:30Z</time></trkpt>
<trkpt lat="39.2055154" lon="-84.7385793"><ele>227.0</ele><time>2026-01-14T15:32:35Z</time></trkpt>
<trkpt lat="39.2054960" lon="-84.7385534"><ele>226.5</ele><time>2026-01-14T15:32:40Z</time></trkpt>
<trkpt lat="39.2054797" lon="-84.7385268"><ele>226.6</ele><time>2026-01-14T15:32:45Z</time></trkpt>
<trkpt lat="39.2054647" lon="-84.7384971"><ele>225.6</ele><time>2026-01-14T15:32:50Z</time></trkpt>
<trkpt lat="39.2054560" lon="-84.7384645"><ele>225.3</ele><time>2026-01-14T15:32:55Z</time></trkpt>
<trkpt lat="39.2054465" lon="-84.7384303"><ele>224.2</ele><time>2026-01-14T15:33:00Z</time></trkpt>
<trkpt lat="39.2054361" lon="-84.7383978"><ele>224.4</ele><time>2026-01-14T15:33:05Z</time></trkpt>
<trkpt lat="39.2054316" lon="-84.7383650"><ele>223.4</ele><time>2026-01-14T15:33:10Z</time></trkpt>
<trkpt lat="39.2054276" lon="-84.7383285"><ele>223.1</ele><time>2026-01-14T15:33:15Z</time></trkpt>
<trkpt lat="39.2054248" lon="-84.7382931"><ele>222.8</ele><time>2026-01-14T15:33:20Z</time></trkpt>
<trkpt lat="39.2054280" lon="-84.7382563"><ele>222.3</ele><time>2026-01-14T15:33:25Z</time></trkpt>
<trkpt lat="39.2054283" lon="-84.7382195"><ele>222.6</ele><time>2026-01-14T15:33:30Z</time></trkpt>
<trkpt lat="39.2054319" lon="-84.7381833"><ele>221.8</ele><time>2026-01-14T15:33:35Z</time></trkpt>
<trkpt lat="39.2054370" lon="-84.7381490"><ele>222.0</ele><time>2026-01-14T15:33:40Z</time></trkpt>
<trkpt lat="39.2054412" lon="-84.7381113"><ele>220.9</ele><time>2026-01-14T15:33:45Z</time></trkpt>
<trkpt lat="39.2054515" lon="-84.7380775"><ele>221.2</ele><time>2026-01-14T15:33:50Z</time></trkpt>
<trkpt lat="39.2054592" lon="-84.7380424"><ele>219.9</ele><time>2026-01-14T15:33:55Z</time></trkpt>
<trkpt lat="39.2054701" lon="-84.7380083"><ele>220.2</ele><time>2026-01-14T15:34:00Z</time></trkpt>
<trkpt lat="39.2054825" lon="-84.7379732"><ele>219.0</ele><time>2026-01-14T15:34:05Z</time></trkpt>
<trkpt lat="39.2054931" lon="-84.7379427"><ele>218.3</ele><time>2026-01-14T15:34:10Z</time></trkpt>
<trkpt lat="39.2055054" lon="-84.7379097"><ele>217.5</ele><time>2026-01-14T15:34:15Z</time></trkpt>
<trkpt lat="39.2055175" lon="-84.7378761"><ele>215.9</ele><time>2026-01-14T15:34:20Z</time></trkpt>
<trkpt lat="39.2055232" lon="-84.7378402"><ele>213.9</ele><time>2026-01-14T15:34:25Z</time></trkpt>
<trkpt lat="39.2055255" lon="-84.7378109"><ele>212.5</ele><time>2026-01-14T15:34:30Z</time></trkpt>
<trkpt lat="39.2055461" lon="-84.7377819"><ele>211.0</ele><time>2026-01-14T15:34:35Z</time></trkpt>
<trkpt lat="39.2055645" lon="-84.7377562"><ele>209.5</ele><time>2026-01-14T15:34:40Z</time></trkpt>
<trkpt lat="39.2055798" lon="-84.7377290"><ele>207.5</ele><time>2026-01-14T15:34:45Z</time></trkpt>
<trkpt lat="39.2055959" lon="-84.7376978"><ele>204.9</ele><time>2026-01-14T15:34:50Z</time></trkpt>
<trkpt lat="39.2056068" lon="-84.7376629"><ele>202.5</ele><time>2026-01-14T15:34:55Z</time></trkpt>
<trkpt lat="39.2056084" lon="-84.7376253"><ele>199.5</ele><time>2026-01-14T15:35:00Z</time></trkpt>
<trkpt lat="39.2056045" lon="-84.7375904"><ele>197.6</ele><time>2026-01-14T15:35:05Z</time></trkpt>
<trkpt lat="39.2056023" lon="-84.7375594"><ele>198.5</ele><time>2026-01-14T15:35:10Z</time></trkpt>
<trkpt lat="39.2055964" lon="-84.7375297"><ele>199.0</ele><time>2026-01-14T15:35:15Z</time></trkpt>
<trkpt lat="39.2055873" lon="-84.7374999"><ele>199.9</ele><time>2026-01-14T15:35:20Z</time></trkpt>
<trkpt lat="39.2055793" lon="-84.7374725"><ele>200.7</ele><time>2026-01-14T15:35:25Z</time></trkpt>
<trkpt lat="39.2055685" lon="-84.7374439"><ele>201.6</ele><time>2026-01-14T15:35:30Z</time></trkpt>
<trkpt lat="39.2055615" lon="-84.7374152"><ele>202.0</ele><time>2026-01-14T15:35:35Z</time></trkpt>
<trkpt lat="39.2055514" lon="-84.7373899"><ele>202.8</ele><time>2026-01-14T15:35:40Z</time></trkpt>
<trkpt lat="39.2055450" lon="-84.7373612"><ele>203.0</ele><time>2026-01-14T15:35:45Z</time></trkpt>
<trkpt lat="39.2055330" lon="-84.7373322"><ele>202.9</ele><time>2026-01-14T15:35:50Z</time></trkpt>
<trkpt lat="39.2055249" lon="-84.7373047"><ele>203.0</ele><time>2026-01-14T15:35:55Z</time></trkpt>
<trkpt lat="39.2055147" lon="-84.7372777"><ele>202.1</ele><time>2026-01-14T15:36:00Z</time></trkpt>
</trkseg></trk>
<trk><name>TRK013</name><cmt>Overlook ext</cmt><trkseg>
<trkpt lat="39.2012008" lon="-84.7452271"><ele>232.0</ele><time>2026-01-14T18:40:05Z</time></trkpt>
<trkpt lat="39.2012082" lon="-84.7452658"><ele>233.2</ele><time>2026-01-14T18:40:10Z</time></trkpt>
<trkpt lat="39.2012137" lon="-84.7452975"><ele>234.0</ele><time>2026-01-14T18:40:15Z</time></trkpt>
<trkpt lat="39.2012187" lon="-84.7453340"><ele>235.7</ele><time>2026-01-14T18:40:20Z</time></trkpt>
<trkpt lat="39.2012272" lon="-84.7453703"><ele>235.8</ele><time>2026-01-14T18:40:25Z</time></trkpt>
<trkpt lat="39.2012282" lon="-84.7454052"><ele>237.2</ele><time>2026-01-14T18:40:30Z</time></trkpt>
<trkpt lat="39.2012293" lon="-84.7454462"><ele>238.0</ele><time>2026-01-14T18:40:35Z</time></trkpt>
<trkpt lat="39.2012291" lon="-84.7454795"><ele>238.3</ele><time>2026-01-14T18:40:40Z</time></trkpt>
<trkpt lat="39.2012250" lon="-84.7455168"><ele>238.2</ele><time>2026-01-14T18:40:45Z</time></trkpt>
<trkpt lat="39.2012172" lon="-84.7455514"><ele>239.2</ele><time>2026-01-14T18:40:50Z</time></trkpt>
<trkpt lat="39.2012058" lon="-84.7455867"><ele>239.2</ele><time>2026-01-14T18:40:55Z</time></trkpt>
<trkpt lat="39.2011909" lon="-84.7456187"><ele>239.5</ele><time>2026-01-14T18:41:00Z</time></trkpt>
<trkpt lat="39.2011779" lon="-84.7456534"><ele>239.3</ele><time>2026-01-14T18:41:05Z</time></trkpt>
<trkpt lat="39.2011593" lon="-84.7456809"><ele>239.5</ele><time>2026-01-14T18:41:10Z</time></trkpt>
<trkpt lat="39.2011408" lon="-84.7457063"><ele>239.7</ele><time>2026-01-14T18:41:15Z</time></trkpt>
<trkpt lat="39.2011212" lon="-84.7457340"><ele>239.7</ele><time>2026-01-14T18:41:20Z</time></trkpt>
<trkpt lat="39.2010981" lon="-84.7457575"><ele>239.6</ele><time>2026-01-14T18:41:25Z</time></trkpt>
<trkpt lat="39.2010739" lon="-84.7457822"><ele>239.7</ele><time>2026-01-14T18:41:30Z</time></trkpt>
<trkpt lat="39.2010497" lon="-84.7458022"><ele>239.0</ele><time>2026-01-14T18:41:35Z</time></trkpt>
<trkpt lat="39.2010264" lon="-84.7458232"><ele>238.6</ele><time>2026-01-14T18:41:40Z</time></trkpt>
<trkpt lat="39.2010007" lon="-84.7458402"><ele>238.7</ele><time>2026-01-14T18:41:45Z</time></trkpt>
<trkpt lat="39.2009785" lon="-84.7458605"><ele>237.4</ele><time>2026-01-14T18:41:50Z</time></trkpt>
<trkpt lat="39.2009525" lon="-84.7458791"><ele>237.6</ele><time>2026-01-14T18:41:55Z</time></trkpt>
<trkpt lat="39.2009286" lon="-84.7458993"><ele>236.8</ele><time>2026-01-14T18:42:00Z</time></trkpt>
<trkpt lat="39.2009051" lon="-84.7459184"><ele>236.0</ele><time>2026-01-14T18:42:05Z</time></trkpt>
<trkpt lat="39.2008819" lon="-84.7459379"><ele>234.6</ele><time>2026-01-14T18:42:10Z</time></trkpt>
<trkpt lat="39.2008580" lon="-84.7459600"><ele>234.0</ele><time>2026-01-14T18:42:15Z</time></trkpt>
<trkpt lat="39.2008365" lon="-84.7459831"><ele>232.7</ele><time>2026-01-14T18:42:20Z</time></trkpt>
<trkpt lat="39.2008148" lon="-84.7460085"><ele>231.6</ele><time>2026-01-14T18:42:25Z</time></trkpt>
<trkpt lat="39.2007947" lon="-84.7460316"><ele>230.6</ele><time>2026-01-14T18:42:30Z</time></trkpt>
<trkpt lat="39.2007732" lon="-84.7460599"><ele>230.6</ele><time>2026-01-14T18:42:35Z</time></trkpt>
<trkpt lat="39.2007558" lon="-84.7460900"><ele>231.6</ele><time>2026-01-14T18:42:40Z</time></trkpt>
<trkpt lat="39.2007387" lon="-84.7461150"><ele>232.4</ele><time>2026-01-14T18:42:45Z</time></trkpt>
<trkpt lat="39.2007211" lon="-84.7461407"><ele>233.5</ele><time>2026-01-14T18:42:50Z</time></trkpt>
<trkpt lat="39.2007033" lon="-84.7461705"><ele>234.1</ele><time>2026-01-14T18:42:55Z</time></trkpt>
<trkpt lat="39.2006893" lon="-84.7462001"><ele>234.2</ele><time>2026-01-14T18:43:00Z</time></trkpt>
<trkpt lat="39.2006725" lon="-84.7462290"><ele>235.0</ele><time>2026-01-14T18:43:05Z</time></trkpt>
<trkpt lat="39.2006582" lon="-84.7462604"><ele>235.1</ele><time>2026-01-14T18:43:10Z</time></trkpt>
<trkpt lat="39.2006421" lon="-84.7462906"><ele>234.9</ele><time>2026-01-14T18:43:15Z</time></trkpt>
<trkpt lat="39.2006260" lon="-84.7463187"><ele>234.8</ele><time>2026-01-14T18:43:20Z</time></trkpt>
<trkpt lat="39.2006093" lon="-84.7463481"><ele>235.4</ele><time>2026-01-14T18:43:25Z</time></trkpt>
<trkpt lat="39.2005953" lon="-84.7463759"><ele>234.2</ele><time>2026-01-14T18:43:30Z</time></trkpt>
<trkpt lat="39.2005800" lon="-84.7464086"><ele>233.2</ele><time>2026-01-14T18:43:35Z</time></trkpt>
<trkpt lat="39.2005626" lon="-84.7464370"><ele>232.3</ele><time>2026-01-14T18:43:40Z</time></trkpt>
<trkpt lat="39.2005456" lon="-84.7464627"><ele>231.7</ele><time>2026-01-14T18:43:45Z</time></trkpt>
<trkpt lat="39.2005288" lon="-84.7464895"><ele>230.6</ele><time>2026-01-14T18:43:50Z</time></trkpt>
<trkpt lat="39.2005449" lon="-84.7465188"><ele>230.6</ele><time>2026-01-14T18:43:55Z</time></trkpt>
<trkpt lat="39.2005669" lon="-84.7465422"><ele>229.5</ele><time>2026-01-14T18:44:00Z</time></trkpt>
<trkpt lat="39.2005875" lon="-84.7465676"><ele>229.5</ele><time>2026-01-14T18:44:05Z</time></trkpt>
<trkpt lat="39.2006093" lon="-84.7465890"><ele>230.0</ele><time>2026-01-14T18:44:10Z</time></trkpt>
<trkpt lat="39.2006266" lon="-84.7466161"><ele>228.9</ele><time>2026-01-14T18:44:15Z</time></trkpt>
<trkpt lat="39.2006460" lon="-84.7466433"><ele>228.3</ele><time>2026-01-14T18:44:20Z</time></trkpt>
<trkpt lat="39.2006641" lon="-84.7466694"><ele>227.7</ele><time>2026-01-14T18:44:25Z</time></trkpt>
<trkpt lat="39.2006773" lon="-84.7467032"><ele>226.9</ele><time>2026-01-14T18:44:30Z</time></trkpt>
<trkpt lat="39.2006902" lon="-84.7467362"><ele>226.8</ele><time>2026-01-14T18:44:35Z</time></trkpt>
<trkpt lat="39.2007032" lon="-84.7467679"><ele>226.0</ele><time>2026-01-14T18:44:40Z</time></trkpt>
<trkpt lat="39.2007158" lon="-84.7468008"><ele>225.2</ele><time>2026-01-14T18:44:45Z</time></trkpt>
<trkpt lat="39.2007278" lon="-84.7468346"><ele>224.3</ele><time>2026-01-14T18:44:50Z</time></trkpt>
<trkpt lat="39.2007316" lon="-84.7468680"><ele>223.6</ele><time>2026-01-14T18:44:55Z</time></trkpt>
<trkpt lat="39.2007288" lon="-84.7469062"><ele>222.8</ele><time>2026-01-14T18:45:00Z</time></trkpt>
<trkpt lat="39.2007187" lon="-84.7469364"><ele>222.2</ele><time>2026-01-14T18:45:05Z</time></trkpt>
<trkpt lat="39.2007056" lon="-84.7469652"><ele>221.0</ele><time>2026-01-14T18:45:10Z</time></trkpt>
<trkpt lat="39.2006887" lon="-84.7469947"><ele>219.8</ele><time>2026-01-14T18:45:15Z</time></trkpt>
</trkseg></trk>
<trk><name>TRK015</name><cmt>Pawpaw</cmt><trkseg>
<trkpt lat="39.2085357" lon="-84.7290854"><ele>220.7</ele><time>2026-01-21T15:05:44Z</time></trkpt>
<trkpt lat="39.2085563" lon="-84.7290706"><ele>220.9</ele><time>2026-01-21T15:05:49Z</time></trkpt>
<trkpt lat="39.2085785" lon="-84.7290537"><ele>222.0</ele><time>2026-01-21T15:05:54Z</time></trkpt>
<trkpt lat="39.2086005" lon="-84.7290402"><ele>222.5</ele><time>2026-01-21T15:05:59Z</time></trkpt>
<trkpt lat="39.2086240" lon="-84.7290242"><ele>221.9</ele><time>2026-01-21T15:06:04Z</time></trkpt>
<trkpt lat="39.2086463" lon="-84.7290102"><ele>222.9</ele><time>2026-01-21T15:06:09Z</time></trkpt>
<trkpt lat="39.2086677" lon="-84.7289947"><ele>223.5</ele><time>2026-01-21T15:06:14Z</time></trkpt>
<trkpt lat="39.2086906" lon="-84.7289766"><ele>223.5</ele><time>2026-01-21T15:06:19Z</time></trkpt>
<trkpt lat="39.2087102" lon="-84.7289560"><ele>223.5</ele><time>2026-01-21T15:06:24Z</time></trkpt>
<trkpt lat="39.2087313" lon="-84.7289423"><ele>223.3</ele><time>2026-01-21T15:06:29Z</time></trkpt>
<trkpt lat="39.2087519" lon="-84.7289237"><ele>222.9</ele><time>2026-01-21T15:06:34Z</time></trkpt>
<trkpt lat="39.2087739" lon="-84.7289052"><ele>223.7</ele><time>2026-01-21T15:06:39Z</time></trkpt>
<trkpt lat="39.2087939" lon="-84.7288817"><ele>223.3</ele><time>2026-01-21T15:06:44Z</time></trkpt>
<trkpt lat="39.2088146" lon="-84.7288579"><ele>221.3</ele><time>2026-01-21T15:06:49Z</time></trkpt>
<trkpt lat="39.2088335" lon="-84.7288344"><ele>220.8</ele><time>2026-01-21T15:06:54Z</time></trkpt>
<trkpt lat="39.2088534" lon="-84.7288070"><ele>219.3</ele><time>2026-01-21T15:06:59Z</time></trkpt>
<trkpt lat="39.2088725" lon="-84.7287839"><ele>219.3</ele><time>2026-01-21T15:07:04Z</time></trkpt>
<trkpt lat="39.2088920" lon="-84.7287596"><ele>218.7</ele><time>2026-01-21T15:07:09Z</time></trkpt>
<trkpt lat="39.2089109" lon="-84.7287329"><ele>218.7</ele><time>2026-01-21T15:07:14Z</time></trkpt>
<trkpt lat="39.2089318" lon="-84.7287101"><ele>218.5</ele><time>2026-01-21T15:07:19Z</time></trkpt>
<trkpt lat="39.2089500" lon="-84.7286849"><ele>220.2</ele><time>2026-01-21T15:07:24Z</time></trkpt>
<trkpt lat="39.2089689" lon="-84.7286592"><ele>221.7</ele><time>2026-01-21T15:07:29Z</time></trkpt>
<trkpt lat="39.2089906" lon="-84.7286327"><ele>222.4</ele><time>2026-01-21T15:07:34Z</time></trkpt>
<trkpt lat="39.2090088" lon="-84.7286070"><ele>224.4</ele><time>2026-01-21T15:07:39Z</time></trkpt>
<trkpt lat="39.2090277" lon="-84.7285858"><ele>225.1</ele><time>2026-01-21T15:07:44Z</time></trkpt>
<trkpt lat="39.2090487" lon="-84.7285627"><ele>225.5</ele><time>2026-01-21T15:07:49Z</time></trkpt>
<trkpt lat="39.2090694" lon="-84.7285394"><ele>226.5</ele><time>2026-01-21T15:07:54Z</time></trkpt>
<trkpt lat="39.2090877" lon="-84.7285160"><ele>227.5</ele><time>2026-01-21T15:07:59Z</time></trkpt>
<trkpt lat="39.2091091" lon="-84.7284894"><ele>227.7</ele><time>2026-01-21T15:08:04Z</time></trkpt>
<trkpt lat="39.2091280" lon="-84.7284667"><ele>228.6</ele><time>2026-01-21T15:08:09Z</time></trkpt>
<trkpt lat="39.2091464" lon="-84.7284405"><ele>229.3</ele><time>2026-01-21T15:08:14Z</time></trkpt>
<trkpt lat="39.2091656" lon="-84.7284133"><ele>230.5</ele><time>2026-01-21T15:08:19Z</time></trkpt>
<trkpt lat="39.2091837" lon="-84.7283881"><ele>230.2</ele><time>2026-01-21T15:08:24Z</time></trkpt>
<trkpt lat="39.2092009" lon="-84.7283598"><ele>230.1</ele><time>2026-01-21T15:08:29Z</time></trkpt>
<trkpt lat="39.2092188" lon="-84.7283324"><ele>230.1</ele><time>2026-01-21T15:08:34Z</time></trkpt>
<trkpt lat="39.2092333" lon="-84.7283047"><ele>231.2</ele><time>2026-01-21T15:08:39Z</time></trkpt>
<trkpt lat="39.2092471" lon="-84.7282744"><ele>231.1</ele><time>2026-01-21T15:08:44Z</time></trkpt>
<trkpt lat="39.2092618" lon="-84.7282425"><ele>230.9</ele><time>2026-01-21T15:08:49Z</time></trkpt>
<trkpt lat="39.2092709" lon="-84.7282094"><ele>232.2</ele><time>2026-01-21T15:08:54Z</time></trkpt>
<trkpt lat="39.2092806" lon="-84.7281783"><ele>232.2</ele><time>2026-01-21T15:08:59Z</time></trkpt>
<trkpt lat="39.2092929" lon="-84.7281458"><ele>231.9</ele><time>2026-01-21T15:09:04Z</time></trkpt>
<trkpt lat="39.2092966" lon="-84.7281081"><ele>232.8</ele><time>2026-01-21T15:09:09Z</time></trkpt>
<trkpt lat="39.2093026" lon="-84.7280751"><ele>232.8</ele><time>2026-01-21T15:09:14Z</time></trkpt>
<trkpt lat="39.2093086" lon="-84.7280405"><ele>232.0</ele><time>2026-01-21T15:09:19Z</time></trkpt>
<trkpt lat="39.2093101" lon="-84.7280028"><ele>231.8</ele><time>2026-01-21T15:09:24Z</time></trkpt>
<trkpt lat="39.2093115" lon="-84.7279695"><ele>232.2</ele><time>2026-01-21T15:09:29Z</time></trkpt>
<trkpt lat="39.2093086" lon="-84.7279313"><ele>232.6</ele><time>2026-01-21T15:09:34Z</time></trkpt>
<trkpt lat="39.2093060" lon="-84.7278969"><ele>232.5</ele><time>2026-01-21T15:09:39Z</time></trkpt>
<trkpt lat="39.2093042" lon="-84.7278618"><ele>232.8</ele><time>2026-01-21T15:09:44Z</time></trkpt>
<trkpt lat="39.2092999" lon="-84.7278290"><ele>232.2</ele><time>2026-01-21T15:09:49Z</time></trkpt>
<trkpt lat="39.2092910" lon="-84.7277935"><ele>233.1</ele><time>2026-01-21T15:09:54Z</time></trkpt>
<trkpt lat="39.2092840" lon="-84.7277621"><ele>232.5</ele><time>2026-01-21T15:09:59Z</time></trkpt>
<trkpt lat="39.2092751" lon="-84.7277232"><ele>231.7</ele><time>2026-01-21T15:10:04Z</time></trkpt>
<trkpt lat="39.2092662" lon="-84.7276918"><ele>232.2</ele><time>2026-01-21T15:10:09Z</time></trkpt>
<trkpt lat="39.2092562" lon="-84.7276595"><ele>231.9</ele><time>2026-01-21T15:10:14Z</time></trkpt>
<trkpt lat="39.2092474" lon="-84.7276273"><ele>231.3</ele><time>2026-01-21T15:10:19Z</time></trkpt>
<trkpt lat="39.2092375" lon="-84.7275924"><ele>230.5</ele><time>2026-01-21T15:10:24Z</time></trkpt>
<trkpt lat="39.2092294" lon="-84.7275593"><ele>230.3</ele><time>2026-01-21T15:10:29Z</time></trkpt>
<trkpt lat="39.2092204" lon="-84.7275219"><ele>229.6</ele><time>2026-01-21T15:10:34Z</time></trkpt>
<trkpt lat="39.2092122" lon="-84.7274913"><ele>229.2</ele><time>2026-01-21T15:10:39Z</time></trkpt>
<trkpt lat="39.2092056" lon="-84.7274584"><ele>228.7</ele><time>2026-01-21T15:10:44Z</time></trkpt>
<trkpt lat="39.2091980" lon="-84.7274237"><ele>227.9</ele><time>2026-01-21T15:10:49Z</time></trkpt>
<trkpt lat="39.2091908" lon="-84.7273868"><ele>227.9</ele><time>2026-01-21T15:10:54Z</time></trkpt>
<trkpt lat="39.2091876" lon="-84.7273516"><ele>227.6</ele><time>2026-01-21T15:10:59Z</time></trkpt>
<trkpt lat="39.2091819" lon="-84.7273206"><ele>226.8</ele><time>2026-01-21T15:11:04Z</time></trkpt>
<trkpt lat="39.2091782" lon="-84.7272836"><ele>228.2</ele><time>2026-01-21T15:11:09Z</time></trkpt>
<trkpt lat="39.2091739" lon="-84.7272508"><ele>228.9</ele><time>2026-01-21T15:11:14Z</time></trkpt>
<trkpt lat="39.2091708" lon="-84.7272149"><ele>228.8</ele><time>2026-01-21T15:11:19Z</time></trkpt>
<trkpt lat="39.2091677" lon="-84.7271787"><ele>229.6</ele><time>2026-01-21T15:11:24Z</time></trkpt>
<trkpt lat="39.2091639" lon="-84.7271458"><ele>231.1</ele><time>2026-01-21T15:11:29Z</time></trkpt>
<trkpt lat="39.2091616" lon="-84.7271099"><ele>231.9</ele><time>2026-01-21T15:11:34Z</time></trkpt>
<trkpt lat="39.2091573" lon="-84.7270751"><ele>233.0</ele><time>2026-01-21T15:11:39Z</time></trkpt>
<trkpt lat="39.2091527" lon="-84.7270420"><ele>233.6</ele><time>2026-01-21T15:11:44Z</time></trkpt>
<trkpt lat="39.2091491" lon="-84.7270045"><ele>234.7</ele><time>2026-01-21T15:11:49Z</time></trkpt>
<trkpt lat="39.2091444" lon="-84.7269697"><ele>235.7</ele><time>2026-01-21T15:11:54Z</time></trkpt>
<trkpt lat="39.2091398" lon="-84.7269329"><ele>236.7</ele><time>2026-01-21T15:11:59Z</time></trkpt>
<trkpt lat="39.2091336" lon="-84.7269031"><ele>236.6</ele><time>2026-01-21T15:12:04Z</time></trkpt>
<trkpt lat="39.2091263" lon="-84.7268671"><ele>237.0</ele><time>2026-01-21T15:12:09Z</time></trkpt>
<trkpt lat="39.2091235" lon="-84.7268283"><ele>237.2</ele><time>2026-01-21T15:12:14Z</time></trkpt>
<trkpt lat="39.2091183" lon="-84.7267970"><ele>237.6</ele><time>2026-01-21T15:12:19Z</time></trkpt>
<trkpt lat="39.2091096" lon="-84.7267574"><ele>237.5</ele><time>2026-01-21T15:12:24Z</time></trkpt>
<trkpt lat="39.2091080" lon="-84.7267269"><ele>237.3</ele><time>2026-01-21T15:12:29Z</time></trkpt>
<trkpt lat="39.2091032" lon="-84.7266912"><ele>237.6</ele><time>2026-01-21T15:12:34Z</time></trkpt>
<trkpt lat="39.2090980" lon="-84.7266533"><ele>237.8</ele><time>2026-01-21T15:12:39Z</time></trkpt>
<trkpt lat="39.2090934" lon="-84.7266186"><ele>238.0</ele><time>2026-01-21T15:12:44Z</time></trkpt>
<trkpt lat="39.2090900" lon="-84.7265846"><ele>237.9</ele><time>2026-01-21T15:12:49Z</time></trkpt>
<trkpt lat="39.2090862" lon="-84.7265475"><ele>238.0</ele><time>2026-01-21T15:12:54Z</time></trkpt>
<trkpt lat="39.2090816" lon="-84.7265140"><ele>238.1</ele><time>2026-01-21T15:12:59Z</time></trkpt>
<trkpt lat="39.2090820" lon="-84.7264768"><ele>237.8</ele><time>2026-01-21T15:13:04Z</time></trkpt>
<trkpt lat="39.2090802" lon="-84.7264389"><ele>238.2</ele><time>2026-01-21T15:13:09Z</time></trkpt>
<trkpt lat="39.2090760" lon="-84.7264082"><ele>238.2</ele><time>2026-01-21T15:13:14Z</time></trkpt>
<trkpt lat="39.2090754" lon="-84.7263702"><ele>238.0</ele><time>2026-01-21T15:13:19Z</time></trkpt>
<trkpt lat="39.2090752" lon="-84.7263359"><ele>238.6</ele><time>2026-01-21T15:13:24Z</time></trkpt>
<trkpt lat="39.2090743" lon="-84.7263000"><ele>238.7</ele><time>2026-01-21T15:13:29Z</time></trkpt>
<trkpt lat="39.2090701" lon="-84.7262643"><ele>238.6</ele><time>2026-01-21T15:13:34Z</time></trkpt>
<trkpt lat="39.2090735" lon="-84.7262283"><ele>239.3</ele><time>2026-01-21T15:13:39Z</time></trkpt>
<trkpt lat="39.2090718" lon="-84.7261928"><ele>239.3</ele><time>2026-01-21T15:13:44Z</time></trkpt>
<trkpt lat="39.2090720" lon="-84.7261584"><ele>240.0</ele><time>2026-01-21T15:13:49Z</time></trkpt>
<trkpt lat="39.2090747" lon="-84.7261230"><ele>239.6</ele><time>2026-01-21T15:13:54Z</time></trkpt>
<trkpt lat="39.2090739" lon="-84.7260850"><ele>239.9</ele><time>2026-01-21T15:13:59Z</time></trkpt>
<trkpt lat="39.2090736" lon="-84.7260495"><ele>240.2</ele><time>2026-01-21T15:14:04Z</time></trkpt>
<trkpt lat="39.2090734" lon="-84.7260171"><ele>240.9</ele><time>2026-01-21T15:14:09Z</time></trkpt>
<trkpt lat="39.2090757" lon="-84.7259793"><ele>240.8</ele><time>2026-01-21T15:14:14Z</time></trkpt>
<trkpt lat="39.2090758" lon="-84.7259432"><ele>240.8</ele><time>2026-01-21T15:14:19Z</time></trkpt>
<trkpt lat="39.2090743" lon="-84.7259063"><ele>241.5</ele><time>2026-01-21T15:14:24Z</time></trkpt>
<trkpt lat="39.2090770" lon="-84.7258729"><ele>241.9</ele><time>2026-01-21T15:14:29Z</time></trkpt>
<trkpt lat="39.2090741" lon="-84.7258383"><ele>241.6</ele><time>2026-01-21T15:14:34Z</time></trkpt>
<trkpt lat="39.2090753" lon="-84.7258027"><ele>242.2</ele><time>2026-01-21T15:14:39Z</time></trkpt>
<trkpt lat="39.2090768" lon="-84.7257674"><ele>242.8</ele><time>2026-01-21T15:14:44Z</time></trkpt>
<trkpt lat="39.2090765" lon="-84.7257327"><ele>242.2</ele><time>2026-01-21T15:14:49Z</time></trkpt>
<trkpt lat="39.2090778" lon="-84.7256943"><ele>242.8</ele><time>2026-01-21T15:14:54Z</time></trkpt>
<trkpt lat="39.2090795" lon="-84.7256628"><ele>242.4</ele><time>2026-01-21T15:14:59Z</time></trkpt>
<trkpt lat="39.2090785" lon="-84.7256260"><ele>242.9</ele><time>2026-01-21T15:15:04Z</time></trkpt>
<trkpt lat="39.2090781" lon="-84.7255902"><ele>243.0</ele><time>2026-01-21T15:15:09Z</time></trkpt>
<trkpt lat="39.2090768" lon="-84.7255560"><ele>243.3</ele><time>2026-01-21T15:15:14Z</time></trkpt>
<trkpt lat="39.2090795" lon="-84.7255204"><ele>243.0</ele><time>2026-01-21T15:15:19Z</time></trkpt>
<trkpt lat="39.2090780" lon="-84.7254822"><ele>243.3</ele><time>2026-01-21T15:15:24Z</time></trkpt>
<trkpt lat="39.2090760" lon="-84.7254515"><ele>243.8</ele><time>2026-01-21T15:15:29Z</time></trkpt>
<trkpt lat="39.2090753" lon="-84.7254139"><ele>244.0</ele><time>2026-01-21T15:15:34Z</time></trkpt>
<trkpt lat="39.2090742" lon="-84.7253769"><ele>244.5</ele><time>2026-01-21T15:15:39Z</time></trkpt>
<trkpt lat="39.2090754" lon="-84.7253432"><ele>243.6</ele><time>2026-01-21T15:15:44Z</time></trkpt>
<trkpt lat="39.2090725" lon="-84.7253074"><ele>244.7</ele><time>2026-01-21T15:15:49Z</time></trkpt>
<trkpt lat="39.2090694" lon="-84.7252719"><ele>244.5</ele><time>2026-01-21T15:15:54Z</time></trkpt>
<trkpt lat="39.2090693" lon="-84.7252388"><ele>244.6</ele><time>2026-01-21T15:15:59Z</time></trkpt>
<trkpt lat="39.2090654" lon="-84.7252044"><ele>245.0</ele><time>2026-01-21T15:16:04Z</time></trkpt>
<trkpt lat="39.2090608" lon="-84.7251652"><ele>244.8</ele><time>2026-01-21T15:16:09Z</time></trkpt>
<trkpt lat="39.2090593" lon="-84.7251335"><ele>245.3</ele><time>2026-01-21T15:16:14Z</time></trkpt>
<trkpt lat="39.2090541" lon="-84.7250944"><ele>245.9</ele><time>2026-01-21T15:16:19Z</time></trkpt>
<trkpt lat="39.2090479" lon="-84.7250619"><ele>246.7</ele><time>2026-01-21T15:16:24Z</time></trkpt>
<trkpt lat="39.2090412" lon="-84.7250284"><ele>246.9</ele><time>2026-01-21T15:16:29Z</time></trkpt>
<trkpt lat="39.2090299" lon="-84.7249968"><ele>246.3</ele><time>2026-01-21T15:16:34Z</time></trkpt>
<trkpt lat="39.2090142" lon="-84.7249672"><ele>247.7</ele><time>2026-01-21T15:16:39Z</time></trkpt>
<trkpt lat="39.2089982" lon="-84.7249433"><ele>247.6</ele><time>2026-01-21T15:16:44Z</time></trkpt>
<trkpt lat="39.2089787" lon="-84.7249170"><ele>248.0</ele><time>2026-01-21T15:16:49Z</time></trkpt>
<trkpt lat="39.2089578" lon="-84.7248956"><ele>248.2</ele><time>2026-01-21T15:16:54Z</time></trkpt>
<trkpt lat="39.2089376" lon="-84.7248723"><ele>248.8</ele><time>2026-01-21T15:16:59Z</time></trkpt>
<trkpt lat="39.2089179" lon="-84.7248505"><ele>249.0</ele><time>2026-01-21T15:17:04Z</time></trkpt>
<trkpt lat="39.2088934" lon="-84.7248289"><ele>250.4</ele><time>2026-01-21T15:17:09Z</time></trkpt>
<trkpt lat="39.2088718" lon="-84.7248104"><ele>251.7</ele><time>2026-01-21T15:17:14Z</time></trkpt>
<trkpt lat="39.2088458" lon="-84.7248007"><ele>251.5</ele><time>2026-01-21T15:17:19Z</time></trkpt>
<trkpt lat="39.2088188" lon="-84.7247933"><ele>252.7</ele><time>2026-01-21T15:17:24Z</time></trkpt>
<trkpt lat="39.2087924" lon="-84.7247935"><ele>252.8</ele><time>2026-01-21T15:17:29Z</time></trkpt>
<trkpt lat="39.2087639" lon="-84.7247965"><ele>252.6</ele><time>2026-01-21T15:17:34Z</time></trkpt>
<trkpt lat="39.2087357" lon="-84.7248001"><ele>253.8</ele><time>2026-01-21T15:17:39Z</time></trkpt>
<trkpt lat="39.2087096" lon="-84.7248086"><ele>253.5</ele><time>2026-01-21T15:17:44Z</time></trkpt>
<trkpt lat="39.2086830" lon="-84.7248133"><ele>254.1</ele><time>2026-01-21T15:17:49Z</time></trkpt>
<trkpt lat="39.2086552" lon="-84.7248199"><ele>253.9</ele><time>2026-01-21T15:17:54Z</time></trkpt>
<trkpt lat="39.2086286" lon="-84.7248278"><ele>254.0</ele><time>2026-01-21T15:17:59Z</time></trkpt>
<trkpt lat="39.2086006" lon="-84.7248386"><ele>254.7</ele><time>2026-01-21T15:18:04Z</time></trkpt>
<trkpt lat="39.2085754" lon="-84.7248429"><ele>254.1</ele><time>2026-01-21T15:18:09Z</time></trkpt>
<trkpt lat="39.2085466" lon="-84.7248495"><ele>255.1</ele><time>2026-01-21T15:18:14Z</time></trkpt>
<trkpt lat="39.2085221" lon="-84.7248560"><ele>255.3</ele><time>2026-01-21T15:18:19Z</time></trkpt>
<trkpt lat="39.2084943" lon="-84.7248634"><ele>256.6</ele><time>2026-01-21T15:18:24Z</time></trkpt>
<trkpt lat="39.2084646" lon="-84.7248672"><ele>257.4</ele><time>2026-01-21T15:18:29Z</time></trkpt>
<trkpt lat="39.2084377" lon="-84.7248717"><ele>257.5</ele><time>2026-01-21T15:18:34Z</time></trkpt>

… (the rest is in the original file)
```

## HamCoGIS\_extract\_DX-26-0187.zip

[Open the file](inputs/HamCoGIS_extract_DX-26-0187.zip) · ZIP archive, 51 KB

```
README.txt  (1,018 bytes)
parcels.shp  (14,676 bytes)
parcels.shx  (916 bytes)
parcels.dbf  (7,334 bytes)
parcels.prj  (544 bytes)
parcels.cpg  (5 bytes)
roads_cl.shp  (22,980 bytes)
roads_cl.shx  (340 bytes)
roads_cl.dbf  (2,206 bytes)
roads_cl.prj  (544 bytes)
roads_cl.cpg  (5 bytes)
streams.shp  (57,948 bytes)
streams.shx  (876 bytes)
streams.dbf  (7,081 bytes)
streams.prj  (544 bytes)
streams.cpg  (5 bytes)
waterbodies.shp  (5,276 bytes)
waterbodies.shx  (156 bytes)
waterbodies.dbf  (575 bytes)
waterbodies.prj  (544 bytes)
waterbodies.cpg  (5 bytes)
```

## Watkins\_email\_2026-01-22\_GPS\_notes.eml

[Open the file](inputs/Watkins_email_2026-01-22_GPS_notes.eml) · email, 1 KB

```
From: Omar Watkins <owatkins@qcrparks.org>
To: Lori Richards <lrichards@qcrparks.org>
Cc: GIS Services <gis@qcrparks.org>
Date: Thu, 22 Jan 2026 08:41:17 -0500
Subject: Harker Run GPS for the new map

Lori,

GPX from the two days we walked Harker Run is going to GIS this morning (HRP_trailcrew_gps_2026-01.gpx). What is what:

TRK012  Harker Run Trail reroute. Replaces HR-03, the piece that washed out last May. Old tread is roped off and seeded, so take it off the map. The bridge on it is gone too. New tread hops the side run on stepping stones, no bridge. Unit jumped a few times under the bluff, ignore those.

TRK013  Overlook Trail extension. Picks up where the old trail ended and runs out to the new deck. Same trail, same red blaze. Deck is WP033 and it keeps the name Harker Run Overlook.

TRK015  Pawpaw Trail, all new. Starts and ends on the Harker Run Trail. Purple blaze, moderate, natural surface, hiking only. We took a break about halfway with the unit still on.

TRK016  just me walking back to the truck. Not a new trail.

Waypoints you want: WP033 deck, WP034 new footbridge on Pawpaw, WP035 new Pawpaw kiosk. None of those three are in the asset register yet, Lisa has the paperwork. The other waypoints are our own notes.

Old Mill Spur is closed for good, signs and kiosk are pulled.

Omar

Omar Watkins
Trails Supervisor, Queen City Regional Park District
```
