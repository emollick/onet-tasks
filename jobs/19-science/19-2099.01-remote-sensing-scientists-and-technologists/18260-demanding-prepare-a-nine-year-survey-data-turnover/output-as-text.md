# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PB\_Catalogue.xlsx

[Open the file](output/PB_Catalogue.xlsx) · Excel workbook, 88 KB

**Sheet: Catalogue**

| Pickett Branch data catalogue, 2017 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each dataset on the turnover drive. Read "Can I use it?" first. Errors are in feet, measured in March 2026 against the 2025 survey control. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tile rows run A to C north to south, columns 1 to 4 west to east. Clay settling area CSA-2 lies in tiles B2, B3, C2 and C3. Corrections to apply are listed on the Corrections sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dataset ID | What it is | Date flown or imaged | Good version | Can I use it? | How far to trust it, and what to do | Coordinate system | Map units | Heights | Height units | Cell size and format | Horizontal error as delivered (RMSE, ft) | Height error as delivered (RMSE, ft) | Error after correction (RMSE, ft) | Meets the contract specification? | Files |
| PB-2017-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 21, 2017 | Rev 1 (T-17-01). Accepted 2017-07-11. | Use as it is | Good. The baseline survey. Heights use GEOID12B. Add 0.10 ft before comparing with 2021 and later. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID12B | US survey feet | DEM 2 ft cells, GeoTIFF. LAZ 1.4 | E 0.12 / N 0.07 (8 panels) | 0.07 (7 panels) | No correction needed | Yes | 24 |
| PB-2018-EL | Surface grid and points made from photographs, 12 tiles each. Sent as "bare-earth" but it shows the top of the vegetation | Mar 27, 2018 | Rev 1 (T-18-01). Accepted 2018-07-17. | Do not use for ground heights | Photographs cannot see ground through willow and cattail, and the points were never classified. Correct on open ground only. No correction will turn it into a ground surface. Leave 2018 out of any settlement comparison. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | NAVD88, GEOID12B | metres | DEM 0.5 m cells, GeoTIFF. LAZ 1.4 | E 0.11 / N 0.11 (8 panels) | 0.06 (7 panels) | No correction needed | No. Not bare earth, points not classified | 24 |
| PB-2019-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 19-20, 2019 | Rev 1 (T-19-01). Accepted 2019-07-09. | Use after correction | Heights are good. Positions are 1.26 ft too far east and 2.50 ft too far north, because the files were scaled in international feet but labelled US survey feet. Take 1.26 ft off easting and 2.50 ft off northing. Heights use GEOID12B. Add 0.10 ft before comparing with 2021 and later. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | International feet. The header says US survey feet | NAVD88, GEOID12B | US survey feet | DEM 1 ft cells, GeoTIFF. LAZ 1.4 | E 1.25 / N 2.40 (8 panels) | 0.06 (7 panels) | E 0.07 / N 0.14 / height 0.06 | No. Position | 24 |
| PB-2020-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 10-11, 2020 | LAZ: Rev 1, all 12 tiles (T-20-01). DEM: Rev 2 for B2 and B3 (T-20-04), Rev 1 for the other ten. Accepted. | Use as it is | Good. Heights use GEOID12B. Add 0.10 ft before comparing with 2021 and later. The points (LAZ) were not changed at Rev 2, so a grid remade from them will not have the pond fix in B2 and B3. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID12B | US survey feet | DEM 1 ft cells, GeoTIFF. LAZ 1.4 | E 0.11 / N 0.10 (7 panels) | 0.06 (6 panels) | No correction needed | Accuracy yes. Geoid model probably not: GEOID18 replaced GEOID12B early in 2020, before the flight | 24 |
| PB-2021-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 16-17, 2021 | Rev 1 (T-21-01). Accepted 2021-07-13. | Use after correction | Every height is 5.06 ft (1.543 m) too low, and positions are 2.1 ft west and 2.1 ft north of true. Add 0.632 m to easting and take 0.642 m off northing, then add 1.543 m to height. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | NAVD88, GEOID18 | metres | DEM 0.5 m cells, GeoTIFF. LAZ 1.4 | E 2.07 / N 2.11 (8 panels) | 5.05 (7 panels) | E 0.09 / N 0.13 / height 0.05 | No. Position and height | 24 |
| PB-2022-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 29-30, 2022 | Rev 1 (T-22-01). Accepted 2022-07-12. | Use after correction | Every height is 5.06 ft (1.543 m) too low, and positions are 2.1 ft west and 2.1 ft north of true. Add 0.632 m to easting and take 0.642 m off northing, then add 1.543 m to height. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | NAVD88, GEOID18 | metres | DEM 0.5 m cells, GeoTIFF. LAZ 1.4 | E 2.15 / N 2.18 (8 panels) | 5.09 (7 panels) | E 0.13 / N 0.13 / height 0.09 | No. Position and height | 24 |
| PB-2023-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 21-22, 2023 | Rev 1 (T-23-01). Accepted 2023-07-18. | Use after correction | Heights are good, because they were moved up 1.54 m to fit the control before gridding. Do not move them again. Positions are still 2.1 ft west and 2.1 ft north of true: add 0.632 m to easting and take 0.642 m off northing. LAZ tile A4 must be recovered (see the last line of the file list). | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | NAVD88, GEOID18 | metres | DEM 0.5 m cells, GeoTIFF. LAZ 1.4 | E 2.01 / N 2.07 (8 panels) | 0.07 (7 panels) | E 0.11 / N 0.13 / height 0.07 | No. Position | 24 |
| PB-2024-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 19-20, 2024 | Rev 2 (T-24-05). Accepted 2024-07-16. | Use after correction | Every height is 5.06 ft too low, and positions are 2.1 ft west and 2.1 ft north of true. Add 2.09 ft to easting, take 2.09 ft off northing, add 5.06 ft to height. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID18 | US survey feet | DEM 1 ft cells, GeoTIFF. LAZ 1.4 | E 2.06 / N 2.14 (8 panels) | 5.07 (7 panels) | E 0.13 / N 0.12 / height 0.05 | No. Position and height | 24 |
| PB-2025-EL | Ground surface grid (DEM) and classified lidar points (LAZ), 12 tiles each | Mar 18-19, 2025 | Rev 1 (T-25-01). Sent, not yet accepted. | Use as it is | Good, and the best of the lidar years. An earlier note calling it doubtful was mistaken. It stands 5 ft above 2021, 2022 and 2024 because those three are low. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID18 | US survey feet | DEM 1 ft cells, GeoTIFF. LAZ 1.4 | E 0.12 / N 0.10 (8 panels) | 0.07 (7 panels) | No correction needed | Yes | 24 |
| PB-2017-OR | Aerial photo map, colour and near infrared, 12 tiles | Mar 22, 2017 | Rev 1 (T-17-02). Accepted 2017-07-11. | Use as it is | Good. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | None | None | 0.5 ft pixels, GeoTIFF, JPEG compressed | E 0.06 / N 0.10 (8 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2018-OR | Aerial photo map, colour, 12 tiles | Mar 27, 2018 | Rev 1 (T-18-02). Accepted 2018-07-17. | Use as it is | Good. The panels were also used to make it, so the check is not independent. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | None | None | 6 cm pixels, GeoTIFF, JPEG compressed | E 0.07 / N 0.05 (7 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2019-OR | Aerial photo map, colour, 12 tiles | Mar 19-20, 2019 | Rev 1 (T-19-02). Accepted 2019-07-09. | Use as it is | Good. Panels were also used to make it, so the check is not fully independent. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | None | None | 0.1 ft pixels, GeoTIFF, JPEG compressed | E 0.07 / N 0.06 (8 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2020-OR | Aerial photo map, colour, 12 tiles | Mar 10-11, 2020 | Rev 1 (T-20-02). Accepted 2020-07-14. | Use as it is | Good. Panels were also used to make it, so the check is not fully independent. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | None | None | 0.1 ft pixels, GeoTIFF, JPEG compressed | E 0.09 / N 0.07 (8 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2021-OR | Aerial photo map, colour, 12 tiles | Mar 16-17, 2021 | Rev 1 (T-21-02). Accepted 2021-07-13. | Use after correction | Sits 2.1 ft west and 2.1 ft north of true. Add 0.632 m to easting and take 0.642 m off northing. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | None | None | 3 cm pixels, GeoTIFF, JPEG compressed | E 2.04 / N 2.09 (8 panels) | Not a height product | E 0.07 / N 0.06 | No. Position | 12 |
| PB-2022-OR | Aerial photo map, colour, 12 tiles | Mar 29-30, 2022 | Rev 1 (T-22-02). Accepted 2022-07-12. | Use after correction | Sits 2.1 ft west and 2.1 ft north of true. Add 0.632 m to easting and take 0.642 m off northing. Tile C2 comes from a scratch folder: that file, not the one in the final folder, matches the accepted MD5. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | None | None | 3 cm pixels, GeoTIFF, JPEG compressed | E 2.07 / N 2.08 (8 panels) | Not a height product | E 0.03 / N 0.05 | No. Position | 12 |
| PB-2023-OR | Aerial photo map, colour, 12 tiles | Mar 21-22, 2023 | Rev 1 (T-23-02). Accepted 2023-07-18. | Use after correction | Sits 2.1 ft west and 2.1 ft north of true. Add 0.632 m to easting and take 0.642 m off northing. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | None | None | 3 cm pixels, GeoTIFF, JPEG compressed | E 2.08 / N 2.08 (7 panels) | Not a height product | E 0.07 / N 0.06 | No. Position | 12 |
| PB-2024-OR | Aerial photo map, colour, 12 tiles | Mar 19-20, 2024 | Rev 1 (T-24-04). Accepted 2024-06-11. | Use as it is | Good. The panels were also used to make it, so the check is not independent. It does not line up with the 2024 surface until that is corrected. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | None | None | 0.1 ft pixels, GeoTIFF, JPEG compressed | E 0.08 / N 0.07 (8 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2025-OR | Aerial photo map, colour, 12 tiles | Mar 18-19, 2025 | Rev 1 (T-25-02). Accepted 2025-07-15. | Use as it is | Good. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | None | None | 0.1 ft pixels, GeoTIFF, JPEG compressed | E 0.06 / N 0.05 (8 panels) | Not a height product | No correction needed | Yes | 12 |
| PB-2017-CT | Contour lines, 2 ft interval | Mar 21, 2017 | Rev 1 (T-17-03). Accepted 2017-07-11. | Use as it is | Good, as the 2017 surface. Add 0.10 ft before comparing with 2021 and later. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID12B | US survey feet | Shapefile, lines | Not tested. Cut from PB-2017-EL | Not tested. Cut from PB-2017-EL | No correction needed | Yes | 4 |
| PB-2021-CT | Contour lines, 2 ft interval | Mar 16-17, 2021 | Rev 1 (T-21-03). Accepted 2021-07-13. | Use after correction | Three faults. No .prj file, so tell the software it is EPSG:6346. Labels are in feet although positions are in metres. Cut from the 2021 surface, so add 0.632 m to easting and take 0.642 m off northing, and add 5.06 ft to ELEV\_FT. Better to cut new contours from the corrected 2021 surface. | None in the file. It is NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | NAVD88, GEOID18 | US survey feet | Shapefile, lines | Not tested. Cut from PB-2021-EL | Not tested. Cut from PB-2021-EL | As PB-2021-EL | No. Position, height, no coordinate system | 3 |
| PB-2025-CT | Contour lines, 2 ft interval | Mar 18-19, 2025 | Rev 1 (T-25-03). Sent, not yet accepted. | Use as it is | Good, as the 2025 surface. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | NAVD88, GEOID18 | US survey feet | Shapefile, lines | Not tested. Cut from PB-2025-EL | Not tested. Cut from PB-2025-EL | No correction needed | Yes | 4 |
| PB-DIFF-2020-2021 | Height change, 2021 minus 2020, whole tract | Mar 10, 2020 to Mar 17, 2021 | Rev 1 (T-21-04). Accepted 2021-07-13. | Do not use as it is. Remake it | Shows a false drop of about 5 ft over the whole tract. It compares a correct 2020 with a 2021 that is 5.06 ft low, about 3 ft out of position, and on another geoid. Remake it from the corrected surfaces. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | Change in height, no datum | feet | 2 ft cells, GeoTIFF | Not tested. Made from two surfaces | Not tested. Made from two surfaces | Cannot be fixed by a shift | No. Height | 1 |
| PB-DIFF-2021-2022 | Height change, 2022 minus 2021, whole tract | Mar 16, 2021 to Mar 30, 2022 | Rev 1 (T-22-03). Accepted 2022-07-12. | Use after correction | The change values are good, because both years carry the same error and it cancels. The grid itself sits 2.1 ft west and 2.1 ft north of true: add 0.632 m to easting and take 0.642 m off northing. Values are in feet although the map is in metres. | NAD83(2011) / UTM zone 17N, EPSG:6346 | metres | Change in height, no datum | feet | 0.5 m cells, GeoTIFF | Not tested. Made from two surfaces | Not tested. Made from two surfaces | As PB-2022-EL | No. Position | 1 |
| PB-DIFF-2024-2025 | Height change, 2025 minus 2024, whole tract | Mar 19, 2024 to Mar 19, 2025 | Rev 1 (T-25-04). Sent, not yet accepted. | Do not use as it is. Remake it | Shows a false rise of about 5 ft over the whole tract. It compares a correct 2025 with a 2024 that is 5.06 ft low and about 3 ft out of position. Remake it from the corrected surfaces. | NAD83(2011) / Florida West (ftUS), EPSG:6443 | US survey feet | Change in height, no datum | feet | 2 ft cells, GeoTIFF | Not tested. Made from two surfaces | Not tested. Made from two surfaces | Cannot be fixed by a shift | No. Height | 1 |
| PB-2022-WL | Wetland and open-water limits after Hurricane Ian, 63 outlines drawn from a satellite image | Oct 6, 2022 | Rev 1 (T-22-05). Accepted 2022-12-13. | Use as it is | Good to about 2 m. A picture of 6 October 2022, eight days after the storm, so wetter than a normal season. WGS 84 and NAD83(2011) differ by about 3 ft here, inside the 2 m. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None | Shapefile, areas. Drawn at 1:1,500 | Within 2 m at all 11 points checked on the ground, 2022-11-03 | Not a height product | No correction needed | WGS 84, not NAD83(2011) | 4 |
| PB-2017-VI | Vegetation index (NDVI) image, April 2017 | Apr 9, 2017 | Rev 2 (T-24-01). Accepted 2024-03-05. | Do not use as it is. Remake it | Reads far too low: 0.255 over the planted uplands, should be 0.419. An offset of 1,000 that the space agency adds to each band was not taken off. The image cannot be fixed by a shift. Remake it from the source scene, formula on the Corrections sheet. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | Upland average 0.419 | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2018-VI | Vegetation index (NDVI) image, April 2018 | Apr 4, 2018 | Rev 2 (T-24-02). Accepted 2024-03-05. | Do not use as it is. Remake it | Reads far too low: 0.280 over the planted uplands, should be 0.456. An offset of 1,000 that the space agency adds to each band was not taken off. The image cannot be fixed by a shift. Remake it from the source scene, formula on the Corrections sheet. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | Upland average 0.456 | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2019-VI | Vegetation index (NDVI) image, April 2019 | Apr 9, 2019 | Rev 1 (T-19-05). Accepted 2019-07-09. | Use as it is | Good. Average over the planted uplands 0.504. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | No correction needed | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2020-VI | Vegetation index (NDVI) image, April 2020 | Apr 3, 2020 | Rev 1 (T-20-03). Accepted 2020-07-14. | Use as it is | Good. Average over the planted uplands 0.532. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | No correction needed | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2021-VI | Vegetation index (NDVI) image, April 2021 | Apr 8, 2021 | Rev 1 (T-21-05). Accepted 2021-07-13. | Use as it is | Good. Average over the planted uplands 0.559. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | No correction needed | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2022-VI | Vegetation index (NDVI) image, April 2022 | Apr 13, 2022 | Rev 1 (T-22-04). Accepted 2022-07-12. | Do not use as it is. Remake it | Reads far too low: 0.364 over the planted uplands, should be 0.581. An offset of 1,000 that the space agency adds to each band was not taken off. The image cannot be fixed by a shift. Remake it from the source scene, formula on the Corrections sheet. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | Upland average 0.581 | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2023-VI | Vegetation index (NDVI) image, April 2023 | Apr 8, 2023 | Rev 1 (T-23-03). Accepted 2023-07-18. | Do not use as it is. Remake it | Reads far too low: 0.373 over the planted uplands, should be 0.594. An offset of 1,000 that the space agency adds to each band was not taken off. The image cannot be fixed by a shift. Remake it from the source scene, formula on the Corrections sheet. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | Upland average 0.594 | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2024-VI | Vegetation index (NDVI) image, April 2024 | Apr 12, 2024 | Rev 1 (T-24-06). Accepted 2024-07-16. | Use as it is | Good. Average over the planted uplands 0.602. Made from the Google Earth Engine harmonised product, which already has the offset taken off. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | No correction needed | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-2025-VI | Vegetation index (NDVI) image, April 2025 | Apr 12, 2025 | Rev 1 (T-25-05). Accepted 2025-07-15. | Do not use as it is. Remake it | Reads far too low: 0.388 over the planted uplands, should be 0.613. An offset of 1,000 that the space agency adds to each band was not taken off. The image cannot be fixed by a shift. Remake it from the source scene, formula on the Corrections sheet. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None. Index, -1 to 1 | 10 m cells, GeoTIFF | Not tested. A 10 m satellite product | Not a height product | Upland average 0.613 | WGS 84, not NAD83(2011). No practical effect at 10 m | 1 |
| PB-S2-SCENES | Satellite scenes the index images were made from, nine Aprils, with the outline of the 211 upland acres and the run log | Apr 9, 2017 to Apr 12, 2025 | As downloaded. Not a deliverable, supplied with the index images (C.3). | Use as it is | Good. Take 1,000 off bands 4 and 8 in the 2017, 2018, 2022, 2023 and 2025 scenes before using them. Do not do it for 2019, 2020, 2021 or 2024. | WGS 84 / UTM zone 17N, EPSG:32617 | metres | None | None | 10 m bands used. Eight full scenes (.zip) and one clipped export (.tif, 2024) | Not tested by the project | Not a height product | No correction needed | Not covered | 14 |
| PB-CONTROL | Survey control: two Miller Geodetic reports, and the two position solutions for base mark PBB1 | Mar 2017 to Mar 2025 | 2025 report, dated 2025-04-14 | Use as it is | Hold the 2025 report. Do not hold the 2021 position for PBB1: it is in ITRF2014, not NAD83(2011). Do not hold PB-07 for height: it is on the CSA-2 dam crest and went down 0.41 ft from 2017 to 2025. | NAD83(2011) epoch 2010.00. State Plane Florida West and latitude/longitude | US survey feet, degrees | NAVD88, GEOID12B in the 2017 report, GEOID18 in the 2025 report | US survey feet, metres | PDF and text | 0.03 at 95 percent (surveyor) | 0.06 at 95 percent (surveyor) | No correction needed | Yes | 4 |
| PB-2018-RW | Raw GNSS base file and drone photographs | Mar 27, 2018 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use as it is | The only sensor record of 2018. Photographs only, no lidar that year, so no ground under vegetation. A base file exists although the flight log says no base was used. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 9 |
| PB-2019-RW | Raw lidar, GNSS and trajectory files and drone photographs | Mar 19-20, 2019 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use as it is | Complete. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 18 |
| PB-2020-RW | Raw lidar, GNSS and trajectory files | Mar 10-11, 2020 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use as it is | Complete for the lidar. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |
| PB-2021-RW | Raw lidar, GNSS and trajectory files | Mar 16-17, 2021 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use after correction | Good raw data. The trajectories (sbet files) were worked out from the wrong base position and carry the same error. Reprocess with PBB1 at its 2025 NAD83(2011) position. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |
| PB-2022-RW | Raw lidar, GNSS and trajectory files | Mar 29-30, 2022 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use after correction | Good raw data. The trajectories (sbet files) were worked out from the wrong base position and carry the same error. Reprocess with PBB1 at its 2025 NAD83(2011) position. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |
| PB-2023-RW | Raw lidar, GNSS and trajectory files | Mar 21-22, 2023 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use after correction | Good raw data. The trajectories (sbet files) were worked out from the wrong base position and carry the same error. Reprocess with PBB1 at its 2025 NAD83(2011) position. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |
| PB-2024-RW | Raw lidar, GNSS and trajectory files | Mar 19-20, 2024 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use after correction | Good raw data. The trajectories (sbet files) were worked out from the wrong base position and carry the same error. Reprocess with PBB1 at its 2025 NAD83(2011) position. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |
| PB-2025-RW | Raw lidar, GNSS and trajectory files | Mar 18-19, 2025 | As recorded. Property of Limestone Ridge, copy supplied on request (4.2). | Use as it is | Complete for the lidar. Trajectories use the right base position. Photographs for this year are kept by Limestone Ridge, copy on request. | Not a mapped product | As recorded | Not a mapped product | As recorded | Zip archives, .obs and .out files | Not tested | Not tested | Not tested | Not covered | 10 |

… (more columns in the original file)

**Sheet: File list**

| File list: every file in the project folder |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 618 files found on the server on April 3, 2026, and one accepted file that is missing from it (last line). 465 go on the drive. Filter on column A for the load list. |   |   |   |   |   |   |   |   |   |
| Sizes and MD5 values are from the server list of April 3, 2026. Renaming a file does not change its MD5. Section numbers in brackets refer to Agreement LR-1704. |   |   |   |   |   |   |   |   |   |
| Goes on the drive? | Dataset ID | Folder now | File name now | Folder on the drive | New file name | Why it stays, or what to know | What happens to the producer's copy | Bytes | MD5 |
| Yes | PB-2017-CT | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours | PickettBr\_contours\_2ft.dbf | 04\_Derived | PB\_2017\_CONTOUR\_r1.dbf |   | Remove once the Trust confirms checksums (9.2) | 3252628 | cd33c1f2a11e8acc827d57573003acc6 |
| Yes | PB-2017-CT | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours | PickettBr\_contours\_2ft.prj | 04\_Derived | PB\_2017\_CONTOUR\_r1.prj |   | Remove once the Trust confirms checksums (9.2) | 1040 | bc0fcff86f8d684c7bb521ce025adf30 |
| Yes | PB-2017-CT | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours | PickettBr\_contours\_2ft.shp | 04\_Derived | PB\_2017\_CONTOUR\_r1.shp |   | Remove once the Trust confirms checksums (9.2) | 54019042 | d1df66b8acce05f3497b349a992b4af2 |
| Yes | PB-2017-CT | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours | PickettBr\_contours\_2ft.shx | 04\_Derived | PB\_2017\_CONTOUR\_r1.shx |   | Remove once the Trust confirms checksums (9.2) | 365289 | 1c9902b750e37d4b5b6fa5e47673be8d |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_A1.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_A1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 24021462 | 1335065ce684493d877f176eef1cae8e |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_A2.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_A2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 23612567 | 5f581a97ea7668a02503ea050e96aae0 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_A3.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_A3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27739753 | 5e99b54c3dff544f9e32e415d4ab46ee |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_A4.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_A4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 25810935 | 59401f7e38fd2d374a857ec18be1c70b |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_B1.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_B1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 24076214 | f3c57f444e5f910e110dbf4da5f1019a |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_B2.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_B2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 28155967 | 916b0df7950bf249e875c87897685e9c |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_B3.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_B3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 26375498 | fa27f998e548ac51e2076cbd0270d336 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_B4.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_B4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 26595352 | 59862a0838ad1f1eb6aacce87befdcdb |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_C1.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_C1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 23356963 | 56173e4c5f81c9d8069978899e114d4b |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_C2.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_C2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27881488 | 8dd48365086623f0044efbcc48103e89 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_C3.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_C3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27496479 | 81f40a05682f87a596a147e6e8bba6dc |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM | PickettBr\_DEM\_C4.tif | 02\_Elevation/2017 | PB\_2017\_DEM\_C4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 24932276 | ee959902d37cd39e89c11ffecd38313b |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_A1.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_A1\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 385843900 | 5d08f301e8ba32f4b79f98b5b808b4d3 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_A2.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_A2\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 333848154 | f0bbc21cf016db2a9eabe5137715ee1c |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_A3.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_A3\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 387868944 | bc482d570bd602df147514a21d82893e |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_A4.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_A4\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 342057855 | 643c4fdf16d99c29e0ef59ff416d8d4f |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_B1.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_B1\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 365002730 | c5c804c5f016e22462715f6323703470 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_B2.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_B2\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 337347398 | 5c8f3f28f54c4e305f2376b89baa4865 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_B3.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_B3\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 371288722 | 2f913038743ad6480b83087f6d6d58c7 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_B4.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_B4\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 317009905 | 110787b5d524f0c1290aa54a282bd318 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_C1.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_C1\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 319250527 | ecacc639e379fb3afeed6cc12ee77e6e |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_C2.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_C2\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 359754576 | 9b817775a1c0ba54111ec780b6563336 |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_C3.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_C3\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 387074413 | b6c0a2e8b0cdfdfa84d14e7887b269de |
| Yes | PB-2017-EL | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ | PickettBr\_LAS\_C4.laz | 02\_Elevation/2017 | PB\_2017\_LAS\_C4\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 403003924 | 373be61e51c99b606600d742dc136934 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_A1.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_A1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 469447002 | 39f29cfa77eff863d097428c255da921 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_A2.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_A2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 560855685 | 27ce2bd71d826e7237b226281379222c |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_A3.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_A3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 555140269 | 9b7a857d868b11a4cffb1bdd53303f99 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_A4.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_A4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 579061352 | f2e19dcd13101f154e03fab4db082c1b |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_B1.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_B1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 513106628 | 34c8fffefef2622fe82dd78a0763ec17 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_B2.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_B2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 572382346 | 5da7e99e27fd1e7978a83a5b4eeb2a0e |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_B3.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_B3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 501456941 | 816ef78480f038120bcd82a7aa7cc10e |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_B4.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_B4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 464638800 | 472e8b09dac5e693f3bfcaadbc7a778b |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_C1.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_C1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 553917486 | 81c2557c166fd86be1b80896756ef637 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_C2.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_C2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 551333029 | 2e006d92f1432c5c0f867da7136ebb24 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_C3.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_C3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 533178143 | bb97fec65f7813141f24421caca98f53 |
| Yes | PB-2017-OR | /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho | PickettBr\_ORTHO\_C4.tif | 03\_Orthoimage/2017 | PB\_2017\_ORTHO\_C4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 484951550 | 64dae576f2c76852fc1a5ad7aaf64b37 |
| Yes | None | /srv/projects/LR-1704\_PickettBranch/2017/Raw | README\_raw\_held\_by\_flight\_subconsultant.txt | 06\_Raw/2017 | README\_raw\_held\_by\_flight\_subconsultant.txt | Note that the 2017 raw data is held by the flight subconsultant, not by Limestone Ridge. | Remove once the Trust confirms checksums (9.2) | 612 | 79c996e864afcbfaae4f2af8c296b8e3 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_A1.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_A1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27223465 | 65c411aeda5b700e5212a37eb1738376 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_A2.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_A2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 28565389 | 9e306391d726e19a88c505696dd31ba6 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_A3.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_A3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 26769152 | 5901ec0ae875898d8afb0334c9e5ac6b |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_A4.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_A4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27105162 | 1a44d5fda082e003f5fb6333be4712fa |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_B1.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_B1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 26173779 | 8eef209e845df7f613910af430258744 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_B2.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_B2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27376956 | 1527057b8c0fdc1aa5f34f19885ee7df |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_B3.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_B3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 23628854 | dea64a27669ff25a466378244d037260 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_B4.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_B4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 28016882 | ad96ab60efaab302057a729211667a9e |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_C1.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_C1\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27837370 | 42dfcf773be8c564d2cf9afb5f27b887 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_C2.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_C2\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 28926108 | 9d664134020e5a719c0cbc0c96b93637 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_C3.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_C3\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 27111100 | 78f3b888278ec7ec6a39aafcfb839aea |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_DEM\_C4.tif | 02\_Elevation/2018 | PB\_2018\_DEM\_C4\_r1.tif |   | Remove once the Trust confirms checksums (9.2) | 26774517 | a9618c0d764913dbaf0d8cf7733b4467 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_LAS\_A1.laz | 02\_Elevation/2018 | PB\_2018\_LAS\_A1\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 442641418 | b80e771800b403cf7b206027f977c125 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_LAS\_A2.laz | 02\_Elevation/2018 | PB\_2018\_LAS\_A2\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 417790484 | e8e8f4896e610dc767d88e56f4b725e4 |
| Yes | PB-2018-EL | /srv/projects/LR-1704\_PickettBranch/2018/DEM | PB2018\_LAS\_A3.laz | 02\_Elevation/2018 | PB\_2018\_LAS\_A3\_r1.laz |   | Remove once the Trust confirms checksums (9.2) | 446986230 | 14c66225a8afbb6f695de9b4d37e5e53 |

… (563 more rows in the original file)

**Sheet: Corrections**

| Corrections to apply before use |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Apply each one in the file's own coordinate system and units, before converting to anything else. A plus sign means add. No resampling is needed: for grids and images, move the origin. |   |   |   |   |   |   |
| Where they come from: the difference between the 2021 and 2025 positions of base mark PBB1 (2021 to 2024), and the ratio between 3.28084 and 3937/1200 feet per metre (2019). The panel readings agree with both to within 0.1 ft. |   |   |   |   |   |   |
| Dataset ID | Easting | Northing | Height | Units | Same shift in feet, same axes (E / N / height) | Note |
| PB-2017-EL | 0 | 0 | 0 | feet | 0 / 0 / 0 | Add 0.10 ft to height to compare with 2021 and later (GEOID12B to GEOID18). Skip this if your software already converts between the two geoid models. |
| PB-2018-EL | None | None | None | None | None | No correction exists. Not a ground surface. |
| PB-2019-EL | -1.26 | -2.50 | 0 | feet | -1.26 / -2.50 / 0 | Exact form: multiply easting and northing by 0.999997968. Add 0.10 ft to height to compare with 2021 and later (GEOID12B to GEOID18). Skip this if your software already converts between the two geoid models. |
| PB-2020-EL | 0 | 0 | 0 | feet | 0 / 0 / 0 | Add 0.10 ft to height to compare with 2021 and later (GEOID12B to GEOID18). Skip this if your software already converts between the two geoid models. |
| PB-2021-EL | +0.632 | -0.642 | +1.543 | metres | +2.07 / -2.11 / +5.06 |   |
| PB-2022-EL | +0.632 | -0.642 | +1.543 | metres | +2.07 / -2.11 / +5.06 |   |
| PB-2023-EL | +0.632 | -0.642 | 0 | metres | +2.07 / -2.11 / 0 | Height was already moved up 1.54 m before delivery. Do not move it again. |
| PB-2024-EL | +2.09 | -2.09 | +5.06 | feet | +2.09 / -2.09 / +5.06 |   |
| PB-2025-EL | 0 | 0 | 0 | feet | 0 / 0 / 0 | Use as it is. |
| PB-2017-OR | 0 | 0 | None | feet | 0 / 0 | Use as it is. |
| PB-2018-OR | 0 | 0 | None | metres | 0 / 0 | Use as it is. |
| PB-2019-OR | 0 | 0 | None | feet | 0 / 0 | Use as it is. |
| PB-2020-OR | 0 | 0 | None | feet | 0 / 0 | Use as it is. |
| PB-2021-OR | +0.632 | -0.642 | None | metres | +2.07 / -2.11 |   |
| PB-2022-OR | +0.632 | -0.642 | None | metres | +2.07 / -2.11 |   |
| PB-2023-OR | +0.632 | -0.642 | None | metres | +2.07 / -2.11 |   |
| PB-2024-OR | 0 | 0 | None | feet | 0 / 0 | Use as it is. |
| PB-2025-OR | 0 | 0 | None | feet | 0 / 0 | Use as it is. |
| PB-2017-CT | 0 | 0 | 0 | feet | 0 / 0 / 0 | Add 0.10 ft to height to compare with 2021 and later (GEOID12B to GEOID18). Skip this if your software already converts between the two geoid models. |
| PB-2021-CT | +0.632 | -0.642 | See note | metres | +2.07 / -2.11 / +5.06 (labels) | Assign EPSG:6346 first. Add 5.06 ft to ELEV\_FT, which is in feet although the map is in metres. |
| PB-2025-CT | 0 | 0 | 0 | feet | 0 / 0 / 0 | Use as it is. |
| PB-DIFF-2020-2021 | None | None | None | None | None | Remake from the corrected surfaces. |
| PB-DIFF-2021-2022 | +0.632 | -0.642 | 0 | metres | +2.07 / -2.11 / 0 | Values are in feet although the map is in metres. They need no change. |
| PB-DIFF-2024-2025 | None | None | None | None | None | Remake from the corrected surfaces. |
| Vegetation index |   |   |   |   |   |   |
| Remake the five marked years from the source scene: NDVI = (B8 - B4) / (B8 + B4 - 2000), with B4 and B8 as stored. Skip cells where either band is 0 (no data). Make the other four with NDVI = (B8 - B4) / (B8 + B4). |   |   |   |   |   |   |
| Averages are over the 211 planted acres and are worked out from the band averages in the run log. An average of remade cells may differ in the third decimal. |   |   |   |   |   |   |
| Dataset ID | B4 stored | B8 stored | Take off each | As reported | Corrected | Source scene |
| PB-2017-VI | 1903 | 3207 | 1000 | 0.255 | 0.419 | S2A\_MSIL2A\_20170409T160901\_N0500\_R097\_T17RLL\_20231018T041122 |
| PB-2018-VI | 1861 | 3306 | 1000 | 0.28 | 0.456 | S2A\_MSIL2A\_20180404T160901\_N0500\_R097\_T17RLL\_20230827T191542 |
| PB-2019-VI | 798 | 2421 | 0 | 0.504 | 0.504 | S2A\_MSIL2A\_20190409T160911\_N0211\_R097\_T17RLL\_20190409T203318 |
| PB-2020-VI | 763 | 2497 | 0 | 0.532 | 0.532 | S2A\_MSIL2A\_20200403T160901\_N0214\_R097\_T17RLL\_20200403T202457 |
| PB-2021-VI | 731 | 2584 | 0 | 0.559 | 0.559 | S2A\_MSIL2A\_20210408T160901\_N0300\_R097\_T17RLL\_20210408T205031 |
| PB-2022-VI | 1704 | 3653 | 1000 | 0.364 | 0.581 | S2A\_MSIL2A\_20220413T160911\_N0400\_R097\_T17RLL\_20220413T231806 |
| PB-2023-VI | 1689 | 3702 | 1000 | 0.373 | 0.594 | S2A\_MSIL2A\_20230408T160901\_N0509\_R097\_T17RLL\_20230408T220355 |
| PB-2024-VI | 682 | 2748 | 0 | 0.602 | 0.602 | S2A\_MSIL2A\_20240412T160901\_N0510\_R097\_T17RLL\_20240412T230913 (Earth Engine harmonised export) |
| PB-2025-VI | 1671 | 3793 | 1000 | 0.388 | 0.613 | S2B\_MSIL2A\_20250412T160849\_N0511\_R097\_T17RLL\_20250412T211740 |

**Sheet: Control checks**

| Checks at the control panels |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Panel centres were read in every survey and orthoimage in March 2026. Differences are file minus control, in US survey feet. |   |   |   |   |   |   |   |   |   |   |   |
| Positions are checked against the 2025 report. Heights are checked against the 2017 report for 2017 to 2020 (GEOID12B) and the 2025 report from 2021 (GEOID18). PB-07 is left out of the height figures: it is on the CSA-2 dam crest, which is settling. |   |   |   |   |   |   |   |   |   |   |   |
| Contract limits: 0.50 ft RMSE in each horizontal axis, 0.30 ft RMSE in height. Eight panels are too few for a formal ASPRS accuracy class (20 points under the 2014 edition, 30 under the 2023 edition). No panel stands on the CSA-2 floor, so heights there have not been checked directly. |   |   |   |   |   |   |   |   |   |   |   |
| Dataset ID | Panels read | Mean diff. E | Mean diff. N | Mean diff. height | RMSE E | RMSE N | RMSE height | Inside the limits? | After correction: RMSE E | After correction: RMSE N | After correction: RMSE height |
| PB-2017-EL | 8 | 0.03 | -0.01 | 0.02 | 0.12 | 0.07 | 0.07 | Yes |   |   |   |
| PB-2017-OR | 8 | 0.04 | -0.02 |   | 0.06 | 0.1 |   | Yes |   |   |   |
| PB-2018-EL | 8 | -0.01 | 0.08 | 0.02 | 0.11 | 0.11 | 0.06 | Yes |   |   |   |
| PB-2018-OR | 7 | -0.03 | -0.01 |   | 0.07 | 0.05 |   | Yes |   |   |   |
| PB-2019-EL | 8 | 1.25 | 2.4 | -0.03 | 1.25 | 2.4 | 0.06 | No | 0.07 | 0.14 | 0.06 |
| PB-2019-OR | 8 | 0 | 0 |   | 0.07 | 0.06 |   | Yes |   |   |   |
| PB-2020-EL | 7 | 0.03 | -0.02 | 0.04 | 0.11 | 0.1 | 0.06 | Yes |   |   |   |
| PB-2020-OR | 8 | 0.01 | 0 |   | 0.09 | 0.07 |   | Yes |   |   |   |
| PB-2021-EL | 8 | -2.07 | 2.11 | -5.05 | 2.07 | 2.11 | 5.05 | No | 0.09 | 0.13 | 0.05 |
| PB-2021-OR | 8 | -2.04 | 2.09 |   | 2.04 | 2.09 |   | No | 0.07 | 0.06 |   |
| PB-2022-EL | 8 | -2.15 | 2.17 | -5.09 | 2.15 | 2.18 | 5.09 | No | 0.13 | 0.13 | 0.09 |
| PB-2022-OR | 8 | -2.07 | 2.08 |   | 2.07 | 2.08 |   | No | 0.03 | 0.05 |   |
| PB-2023-EL | 8 | -2.01 | 2.06 | -0.02 | 2.01 | 2.07 | 0.07 | No | 0.11 | 0.13 | 0.07 |
| PB-2023-OR | 7 | -2.08 | 2.08 |   | 2.08 | 2.08 |   | No | 0.07 | 0.06 |   |
| PB-2024-EL | 8 | -2.05 | 2.14 | -5.07 | 2.06 | 2.14 | 5.07 | No | 0.13 | 0.12 | 0.05 |
| PB-2024-OR | 8 | 0.03 | -0.02 |   | 0.08 | 0.07 |   | Yes |   |   |   |
| PB-2025-EL | 8 | 0.07 | 0 | 0.03 | 0.12 | 0.1 | 0.07 | Yes |   |   |   |
| PB-2025-OR | 8 | -0.01 | -0.01 |   | 0.06 | 0.05 |   | Yes |   |   |   |
| Not fully independent: 2018 surface and image and the 2024 image were tied to these panels, the 2019 and 2020 images partly so, and 2023 heights were fitted to PB-02. The panels were surveyed again in 2025; positions repeated to 0.04 ft. |   |   |   |   |   |   |   |   |   |   |   |
| Every reading |   |   |   |   |   |   |   |   |   |   |   |
| Dataset ID | Panel | File units | Easting read | Northing read | Height read | Easting, control | Northing, control | Height, control (ft) | Diff. E (ft) | Diff. N (ft) | Diff. height (ft) |
| PB-2017-EL | PB-01 | ftUS | 618212 | 1,231,655.13 | 104.4 | 618212 | 1,231,655.14 | 104.27 | -0.08 | -0.01 | 0.13 |
| PB-2017-EL | PB-02 | ftUS | 621487 | 1,232,104.53 | 98.68 | 621487 | 1,232,104.62 | 98.72 | 0.2 | -0.09 | -0.04 |
| PB-2017-EL | PB-03 | ftUS | 626934 | 1,231,390.71 | 101.16 | 626934 | 1,231,390.71 | 101.06 | 0.08 | 0 | 0.1 |
| PB-2017-EL | PB-04 | ftUS | 618656 | 1,228,274.95 | 112.51 | 618656 | 1,228,274.87 | 112.54 | -0.11 | 0.08 | -0.03 |
| PB-2017-EL | PB-05 | ftUS | 626513 | 1,228,030.37 | 109.41 | 626513 | 1,228,030.34 | 109.38 | 0.12 | 0.03 | 0.03 |
| PB-2017-EL | PB-06 | ftUS | 618391 | 1,225,467.21 | 121.78 | 618391 | 1,225,467.15 | 121.81 | 0.03 | 0.06 | -0.03 |
| PB-2017-EL | PB-07 | ftUS | 622874 | 1,227,211.80 | 141.47 | 622875 | 1,227,211.83 | 141.52 | -0.13 | -0.03 | -0.05 |
| PB-2017-EL | PB-08 | ftUS | 626177 | 1,225,812.24 | 117.96 | 626177 | 1,225,812.38 | 117.97 | 0.13 | -0.14 | -0.01 |
| PB-2017-OR | PB-01 | ftUS | 618212 | 1231655 |   | 618212 | 1,231,655.14 |   | 0.03 | -0.14 |   |
| PB-2017-OR | PB-02 | ftUS | 621487 | 1,232,104.61 |   | 621487 | 1,232,104.62 |   | 0 | -0.01 |   |
| PB-2017-OR | PB-03 | ftUS | 626934 | 1,231,390.64 |   | 626934 | 1,231,390.71 |   | 0.06 | -0.07 |   |
| PB-2017-OR | PB-04 | ftUS | 618656 | 1,228,274.91 |   | 618656 | 1,228,274.87 |   | 0.09 | 0.04 |   |
| PB-2017-OR | PB-05 | ftUS | 626513 | 1,228,030.49 |   | 626513 | 1,228,030.34 |   | 0.12 | 0.15 |   |
| PB-2017-OR | PB-06 | ftUS | 618391 | 1,225,467.14 |   | 618391 | 1,225,467.15 |   | -0.02 | -0.01 |   |
| PB-2017-OR | PB-07 | ftUS | 622875 | 1,227,211.86 |   | 622875 | 1,227,211.83 |   | 0 | 0.03 |   |
| PB-2017-OR | PB-08 | ftUS | 626177 | 1,225,812.21 |   | 626177 | 1,225,812.38 |   | 0.07 | -0.17 |   |
| PB-2018-EL | PB-01 | m | 389858 | 3,066,907.28 | 31.792 | 389858 | 3,066,907.24 | 104.27 | 0.07 | 0.13 | 0.03 |
| PB-2018-EL | PB-02 | m | 390857 | 3,067,036.16 | 30.103 | 390857 | 3,067,036.11 | 98.72 | -0.11 | 0.16 | 0.04 |
| PB-2018-EL | PB-03 | m | 392515 | 3,066,805.09 | 30.789 | 392515 | 3,066,805.08 | 101.06 | -0.04 | 0.04 | -0.05 |
| PB-2018-EL | PB-04 | m | 389985 | 3,065,876.07 | 34.281 | 389985 | 3,065,876.07 | 112.54 | 0.04 | 0.02 | -0.07 |
| PB-2018-EL | PB-05 | m | 392378 | 3,065,782.17 | 33.372 | 392378 | 3,065,782.12 | 109.38 | 0.16 | 0.17 | 0.11 |
| PB-2018-EL | PB-06 | m | 389897 | 3,065,021.17 | 37.147 | 389897 | 3,065,021.12 | 121.81 | 0.07 | 0.14 | 0.06 |
| PB-2018-EL | PB-07 | m | 391267 | 3,065,541.66 | 43.129 | 391267 | 3,065,541.69 | 141.52 | -0.14 | -0.09 | -0.02 |
| PB-2018-EL | PB-08 | m | 392270 | 3,065,107.08 | 35.96 | 392270 | 3,065,107.07 | 117.97 | -0.14 | 0.04 | 0.01 |
| PB-2018-OR | PB-01 | m | 389858 | 3,066,907.25 |   | 389858 | 3,066,907.24 |   | -0.12 | 0.05 |   |
| PB-2018-OR | PB-02 | m | 390857 | 3,067,036.08 |   | 390857 | 3,067,036.11 |   | -0.1 | -0.07 |   |
| PB-2018-OR | PB-03 | m | 392515 | 3,066,805.08 |   | 392515 | 3,066,805.08 |   | -0.04 | 0.01 |   |
| PB-2018-OR | PB-04 | m | 389985 | 3,065,876.06 |   | 389985 | 3,065,876.07 |   | 0.08 | -0.04 |   |
| PB-2018-OR | PB-06 | m | 389897 | 3,065,021.14 |   | 389897 | 3,065,021.12 |   | -0.04 | 0.05 |   |
| PB-2018-OR | PB-07 | m | 391268 | 3,065,541.69 |   | 391267 | 3,065,541.69 |   | 0.02 | -0.02 |   |
| PB-2018-OR | PB-08 | m | 392270 | 3,065,107.04 |   | 392270 | 3,065,107.07 |   | -0.02 | -0.08 |   |
| PB-2019-EL | PB-01 | ftUS | 618214 | 1,231,657.36 | 104.26 | 618212 | 1,231,655.14 | 104.27 | 1.27 | 2.22 | -0.01 |
| PB-2019-EL | PB-02 | ftUS | 621488 | 1232107 | 98.67 | 621487 | 1,232,104.62 | 98.72 | 1.36 | 2.38 | -0.05 |
| PB-2019-EL | PB-03 | ftUS | 626935 | 1,231,393.09 | 101.04 | 626934 | 1,231,390.71 | 101.06 | 1.27 | 2.38 | -0.02 |

… (107 more rows in the original file)

**Sheet: Drive load**

| What goes on the drive, and what does not |   |   |   |
|---|---|---|---|
| The drive is 1 TB, which is 1,000 GB as drive makers count it. It must be formatted exFAT or NTFS, because many files are larger than 4 GB. |   |   |   |
| Folder | Contents | Files | GB |
| 00\_Catalogue | This workbook, the turnover letter and the checksum list | 3 | 0 |
| 01\_Control | Survey control and base mark positions | 4 | 0.01 |
| 02\_Elevation/2017 | LAZ and DEM, 12 tiles each | 24 | 4.62 |
| 02\_Elevation/2018 | LAZ and DEM, 12 tiles each | 24 | 5.43 |
| 02\_Elevation/2019 | LAZ and DEM, 12 tiles each | 24 | 11.41 |
| 02\_Elevation/2020 | LAZ and DEM, 12 tiles each | 24 | 11.32 |
| 02\_Elevation/2021 | LAZ and DEM, 12 tiles each | 24 | 11.43 |
| 02\_Elevation/2022 | LAZ and DEM, 12 tiles each | 24 | 11.55 |
| 02\_Elevation/2023 | LAZ and DEM, 12 tiles each, including LAZ A4 to be recovered | 24 | 11.07 |
| 02\_Elevation/2024 | LAZ and DEM, 12 tiles each | 24 | 11.21 |
| 02\_Elevation/2025 | LAZ and DEM, 12 tiles each | 24 | 11.36 |
| 03\_Orthoimage/2017 | Aerial photo map, 12 tiles | 12 | 6.34 |
| 03\_Orthoimage/2018 | Aerial photo map, 12 tiles | 12 | 23.18 |
| 03\_Orthoimage/2019 | Aerial photo map, 12 tiles | 12 | 24.06 |
| 03\_Orthoimage/2020 | Aerial photo map, 12 tiles | 12 | 23.91 |
| 03\_Orthoimage/2021 | Aerial photo map, 12 tiles | 12 | 23.56 |
| 03\_Orthoimage/2022 | Aerial photo map, 12 tiles | 12 | 23.13 |
| 03\_Orthoimage/2023 | Aerial photo map, 12 tiles | 12 | 22.98 |
| 03\_Orthoimage/2024 | Aerial photo map, 12 tiles | 12 | 23.13 |
| 03\_Orthoimage/2025 | Aerial photo map, 12 tiles | 12 | 23.56 |
| 04\_Derived | Contours, change grids, wetland limits | 18 | 1.18 |
| 05\_Vegetation | Index images, source scenes, outline of the planted acres, run log | 23 | 8.63 |
| 06\_Raw/2017 | Note only. Raw data is held by the flight subconsultant. | 1 | 0 |
| 06\_Raw/2018 | Photographs and base file | 9 | 126.82 |
| 06\_Raw/2019 | Lidar, GNSS and photographs | 18 | 179.15 |
| 06\_Raw/2020 | Lidar and GNSS | 10 | 46.83 |
| 06\_Raw/2021 | Lidar and GNSS | 10 | 50.89 |
| 06\_Raw/2022 | Lidar and GNSS | 10 | 46.32 |
| 06\_Raw/2023 | Lidar and GNSS | 10 | 46.99 |
| 06\_Raw/2024 | Lidar and GNSS | 10 | 48.62 |
| 06\_Raw/2025 | Lidar and GNSS | 10 | 52.2 |
| 07\_Metadata | One XML record for each dataset | 44 | 0 |
| 08\_Reports | Annual summaries 2017 to 2024 | 8 | 0.05 |
| Total |   | 512 | 890.95 |
| Space left on 1,000 GB |   |   | 109.05 |
| How the raw data was picked |   |   |   |
| All raw lidar and GNSS goes (344 GB). It is what anyone needs to process 2021 to 2024 again with the right base position. |   |   |   |
| Photographs come to 995 GB for eight years. Two years fit beside everything else. A third does not. |   |   |   |
| The two picked are 2018 and 2019. 2018 is the only sensor record of that year, and the producer's seven-year duty to keep it ended on July 17, 2025. The duty for the 2019 photographs ends on July 9, 2026. |   |   |   |
| The other six years (742 GB) are kept until 2027 to 2032 under section 9.1 and would fit on a second 1 TB drive. |   |   |   |
| What does not go |   |   |   |
| What | Why | Files | GB |
| Photographs, 2020 to 2025 | Photographs. Will not fit on this drive. Copy on request for the cost of media (4.2). | 48 | 741.55 |
| Duplicates | Exact duplicate (same MD5) of a file that is going over. | 36 | 34.98 |
| Licensed satellite images | Licensed satellite image. The licence does not let Limestone Ridge give it, or anything made from it that still shows the picture, to a client (4.4). | 4 | 25.94 |
| Another project | Not Pickett Branch. Belongs to another project and was filed here by mistake. | 3 | 21.97 |
| 2024 surface, Rev 1 | Superseded. Rev 1 was returned for gaps along the B/C seam; Rev 2 replaces it in full. | 24 | 11.22 |
| Working files | Working file, never sent. | 2 | 2.28 |
| Scenes for superseded index images | Source of a superseded index image (Rev 1). | 2 | 1.96 |
| 2022 image tile C2, altered copy | Changed on 2023-08-17 after acceptance, MD5 does not match. The accepted file is \_scratch/zz\_old/ortho\_c2\_export\_b.tif. | 1 | 1.92 |
| 2023 LAZ tile A4, damaged copy | Damaged. 412 MB against 831 MB accepted, changed 2023-11-02, MD5 does not match. See the last line of the file list for the good file. | 1 | 0.41 |
| 2020 DEM, folder FINAL\_USE\_THIS | Not the good version, whatever the folder is called. Never sent, never accepted, MD5 differs from every accepted file. Use LiDAR\_final, with B2 and B3 from rev2. | 12 | 0.3 |
| 2020 DEM B2 and B3, Rev 1 | Superseded by Rev 2 of this tile (accepted 2020-09-01). | 2 | 0.05 |
| Papers lent by the Trust | Confidential material lent by the Trust. Returned direct to the Trust, not on this drive (4.3). | 5 | 0.02 |
| 2025 annual summary, draft | Draft, never finalised. Drafts stay behind (C.1), and its elevation and vegetation findings are wrong. | 2 | 0.01 |
| Contract papers | Contract papers. The Trust holds its own. Transmittal numbers and MD5 values are carried into this workbook. | 4 | 0.01 |
| 2017 and 2018 index images, Rev 1 | Superseded by Rev 2 (accepted 2024-03-05). | 2 | 0 |

… (4 more rows in the original file)

**Sheet: Notes**

| Notes on this catalogue |   |
|---|---|
| Subject | Note |
| Good version | The last one the Trust accepted, file by file, matched by MD5 to the transmittal register (Agreement sections 5.1 and 5.2). Three 2025 datasets were sent but are not yet accepted: PB-2025-EL, PB-2025-CT and PB-DIFF-2024-2025. |
| File names | Names follow the contract pattern PB\_year\_type\_tile\_revision. Change grids carry the later of their two years: PB\_2021\_DIFF is 2020 to 2021. Raw files, source scenes, control and reports keep their own names, except the two base mark files, renamed so nobody holds the wrong one. |
| Dataset IDs | IDs come from the transmittal register. Three kinds were added here for things the register does not list: PB-CONTROL, PB-S2-SCENES and PB-year-RW (raw data). |
| What was checked | File names, sizes and MD5 values for every file. Headers for one tile (B2) in each tiled folder and for every untiled layer; the other tiles are taken to be the same. Positions and heights at up to eight control panels. The vegetation figures were recalculated from the band averages in the run log. |
| What was not checked | The images and surfaces were not viewed or processed again for this catalogue. Heights on the CSA-2 floor have never been checked against ground survey. |
| Base mark PBB1 | From 2021 to 2024 the base mark was held at 27 43 07.92615 N, 82 06 43.86590 W, 6.473 m, which is ITRF2014. The right NAD83(2011) epoch 2010.00 position is 27 43 07.90547 N, 82 06 43.84261 W, 8.016 m. The mark itself has not moved: solved in the same frame in 2021 and 2025, its height agrees to … |
| GEOID12B and GEOID18 | At this site GEOID12B gives heights 0.10 ft lower than GEOID18. Surveys from 2017 to 2020 use the first and later ones the second. The date GEOID18 came into force is from general knowledge, not from the project file. |
| Satellite offset | Sentinel-2 Level-2A files from processing baseline 04.00 (January 2022), and older scenes the space agency has since reprocessed, store reflectance with 1,000 added. The baseline is the N number in the scene name: N0400 and above, including N0500. Earth Engine's harmonised collection has it taken … |
| Public release | One set of papers the Trust lent in 2019 is confidential. It is counted in the file list without names, and goes back to the Trust separately. |
| Credits | Contains information from imagery (c) Kestrel Orbital Imaging 2022. Contains modified Copernicus Sentinel data 2017 to 2025. |

## PB\_Checksums.md5

[Open the file](output/PB_Checksums.md5) · MD5 file, 36 KB

```
cd33c1f2a11e8acc827d57573003acc6 *04_Derived/PB_2017_CONTOUR_r1.dbf
bc0fcff86f8d684c7bb521ce025adf30 *04_Derived/PB_2017_CONTOUR_r1.prj
d1df66b8acce05f3497b349a992b4af2 *04_Derived/PB_2017_CONTOUR_r1.shp
1c9902b750e37d4b5b6fa5e47673be8d *04_Derived/PB_2017_CONTOUR_r1.shx
1335065ce684493d877f176eef1cae8e *02_Elevation/2017/PB_2017_DEM_A1_r1.tif
5f581a97ea7668a02503ea050e96aae0 *02_Elevation/2017/PB_2017_DEM_A2_r1.tif
5e99b54c3dff544f9e32e415d4ab46ee *02_Elevation/2017/PB_2017_DEM_A3_r1.tif
59401f7e38fd2d374a857ec18be1c70b *02_Elevation/2017/PB_2017_DEM_A4_r1.tif
f3c57f444e5f910e110dbf4da5f1019a *02_Elevation/2017/PB_2017_DEM_B1_r1.tif
916b0df7950bf249e875c87897685e9c *02_Elevation/2017/PB_2017_DEM_B2_r1.tif
fa27f998e548ac51e2076cbd0270d336 *02_Elevation/2017/PB_2017_DEM_B3_r1.tif
59862a0838ad1f1eb6aacce87befdcdb *02_Elevation/2017/PB_2017_DEM_B4_r1.tif
56173e4c5f81c9d8069978899e114d4b *02_Elevation/2017/PB_2017_DEM_C1_r1.tif
8dd48365086623f0044efbcc48103e89 *02_Elevation/2017/PB_2017_DEM_C2_r1.tif
81f40a05682f87a596a147e6e8bba6dc *02_Elevation/2017/PB_2017_DEM_C3_r1.tif
ee959902d37cd39e89c11ffecd38313b *02_Elevation/2017/PB_2017_DEM_C4_r1.tif
5d08f301e8ba32f4b79f98b5b808b4d3 *02_Elevation/2017/PB_2017_LAS_A1_r1.laz
f0bbc21cf016db2a9eabe5137715ee1c *02_Elevation/2017/PB_2017_LAS_A2_r1.laz
bc482d570bd602df147514a21d82893e *02_Elevation/2017/PB_2017_LAS_A3_r1.laz
643c4fdf16d99c29e0ef59ff416d8d4f *02_Elevation/2017/PB_2017_LAS_A4_r1.laz
c5c804c5f016e22462715f6323703470 *02_Elevation/2017/PB_2017_LAS_B1_r1.laz
5c8f3f28f54c4e305f2376b89baa4865 *02_Elevation/2017/PB_2017_LAS_B2_r1.laz
2f913038743ad6480b83087f6d6d58c7 *02_Elevation/2017/PB_2017_LAS_B3_r1.laz
110787b5d524f0c1290aa54a282bd318 *02_Elevation/2017/PB_2017_LAS_B4_r1.laz
ecacc639e379fb3afeed6cc12ee77e6e *02_Elevation/2017/PB_2017_LAS_C1_r1.laz
9b817775a1c0ba54111ec780b6563336 *02_Elevation/2017/PB_2017_LAS_C2_r1.laz
b6c0a2e8b0cdfdfa84d14e7887b269de *02_Elevation/2017/PB_2017_LAS_C3_r1.laz
373be61e51c99b606600d742dc136934 *02_Elevation/2017/PB_2017_LAS_C4_r1.laz
39f29cfa77eff863d097428c255da921 *03_Orthoimage/2017/PB_2017_ORTHO_A1_r1.tif
27ce2bd71d826e7237b226281379222c *03_Orthoimage/2017/PB_2017_ORTHO_A2_r1.tif
9b7a857d868b11a4cffb1bdd53303f99 *03_Orthoimage/2017/PB_2017_ORTHO_A3_r1.tif
f2e19dcd13101f154e03fab4db082c1b *03_Orthoimage/2017/PB_2017_ORTHO_A4_r1.tif
34c8fffefef2622fe82dd78a0763ec17 *03_Orthoimage/2017/PB_2017_ORTHO_B1_r1.tif
5da7e99e27fd1e7978a83a5b4eeb2a0e *03_Orthoimage/2017/PB_2017_ORTHO_B2_r1.tif
816ef78480f038120bcd82a7aa7cc10e *03_Orthoimage/2017/PB_2017_ORTHO_B3_r1.tif
472e8b09dac5e693f3bfcaadbc7a778b *03_Orthoimage/2017/PB_2017_ORTHO_B4_r1.tif
81c2557c166fd86be1b80896756ef637 *03_Orthoimage/2017/PB_2017_ORTHO_C1_r1.tif
2e006d92f1432c5c0f867da7136ebb24 *03_Orthoimage/2017/PB_2017_ORTHO_C2_r1.tif
bb97fec65f7813141f24421caca98f53 *03_Orthoimage/2017/PB_2017_ORTHO_C3_r1.tif
64dae576f2c76852fc1a5ad7aaf64b37 *03_Orthoimage/2017/PB_2017_ORTHO_C4_r1.tif
79c996e864afcbfaae4f2af8c296b8e3 *06_Raw/2017/README_raw_held_by_flight_subconsultant.txt
65c411aeda5b700e5212a37eb1738376 *02_Elevation/2018/PB_2018_DEM_A1_r1.tif
9e306391d726e19a88c505696dd31ba6 *02_Elevation/2018/PB_2018_DEM_A2_r1.tif
5901ec0ae875898d8afb0334c9e5ac6b *02_Elevation/2018/PB_2018_DEM_A3_r1.tif
1a44d5fda082e003f5fb6333be4712fa *02_Elevation/2018/PB_2018_DEM_A4_r1.tif
8eef209e845df7f613910af430258744 *02_Elevation/2018/PB_2018_DEM_B1_r1.tif
1527057b8c0fdc1aa5f34f19885ee7df *02_Elevation/2018/PB_2018_DEM_B2_r1.tif
dea64a27669ff25a466378244d037260 *02_Elevation/2018/PB_2018_DEM_B3_r1.tif
ad96ab60efaab302057a729211667a9e *02_Elevation/2018/PB_2018_DEM_B4_r1.tif
42dfcf773be8c564d2cf9afb5f27b887 *02_Elevation/2018/PB_2018_DEM_C1_r1.tif
9d664134020e5a719c0cbc0c96b93637 *02_Elevation/2018/PB_2018_DEM_C2_r1.tif
78f3b888278ec7ec6a39aafcfb839aea *02_Elevation/2018/PB_2018_DEM_C3_r1.tif
a9618c0d764913dbaf0d8cf7733b4467 *02_Elevation/2018/PB_2018_DEM_C4_r1.tif
b80e771800b403cf7b206027f977c125 *02_Elevation/2018/PB_2018_LAS_A1_r1.laz
e8e8f4896e610dc767d88e56f4b725e4 *02_Elevation/2018/PB_2018_LAS_A2_r1.laz
14c66225a8afbb6f695de9b4d37e5e53 *02_Elevation/2018/PB_2018_LAS_A3_r1.laz
ae03c782e0bb3adaafe35bd99245795e *02_Elevation/2018/PB_2018_LAS_A4_r1.laz
32af575967a8b5f8d5a284b82a23d48f *02_Elevation/2018/PB_2018_LAS_B1_r1.laz
9092e2c0a2c9fc3a8f38d752b89846e8 *02_Elevation/2018/PB_2018_LAS_B2_r1.laz
ebbfe161abdc461b30910da42a7acddf *02_Elevation/2018/PB_2018_LAS_B3_r1.laz
3db0ff19b74c01470410f85139ecdc68 *02_Elevation/2018/PB_2018_LAS_B4_r1.laz
0936de04369cb93db165d079b52e0f93 *02_Elevation/2018/PB_2018_LAS_C1_r1.laz
17f034efe3c1c0b7c036f3ad27c2a3e0 *02_Elevation/2018/PB_2018_LAS_C2_r1.laz
6cb39057df76460c8c301b63e4b7e018 *02_Elevation/2018/PB_2018_LAS_C3_r1.laz
5df64d0c0139ce0c9a9a38bb54eeb3fb *02_Elevation/2018/PB_2018_LAS_C4_r1.laz
abbf61ddde3b5f01360e396e8031f067 *03_Orthoimage/2018/PB_2018_ORTHO_A1_r1.tif
a0731cd9ebf00b062b825bbb3d9d1803 *03_Orthoimage/2018/PB_2018_ORTHO_A2_r1.tif
e9d0a964018a8113869aace1d5d7f733 *03_Orthoimage/2018/PB_2018_ORTHO_A3_r1.tif
925e17065d5e2bcb93c17bcc4c5609ca *03_Orthoimage/2018/PB_2018_ORTHO_A4_r1.tif
c83d0ea4b0aa5a2dec33b07bd790010d *03_Orthoimage/2018/PB_2018_ORTHO_B1_r1.tif
5b21250833992b234593c727c8ca4b7c *03_Orthoimage/2018/PB_2018_ORTHO_B2_r1.tif
524b6f726411761dcfbbf20ef530829c *03_Orthoimage/2018/PB_2018_ORTHO_B3_r1.tif
32fc49e126c4941ded394d29e8ff0379 *03_Orthoimage/2018/PB_2018_ORTHO_B4_r1.tif
18962f64703695b69c0719a6271ac5dc *03_Orthoimage/2018/PB_2018_ORTHO_C1_r1.tif
c8a657d492d30b9bd3fc0864c66a46c8 *03_Orthoimage/2018/PB_2018_ORTHO_C2_r1.tif
b27e5973c0d87cf2ff8cb461e82066a9 *03_Orthoimage/2018/PB_2018_ORTHO_C3_r1.tif
3355f9e014bb4a2a6930aa16dbcc42d0 *03_Orthoimage/2018/PB_2018_ORTHO_C4_r1.tif
c77850fef95fad380edf59cd16045cb1 *06_Raw/2018/gnss/base_20180327.obs
cc7c274977ef70c8c5401c64e06536e7 *06_Raw/2018/images/F01_20180327.zip
254e18fdce6dbdbf3392b4f7d0cf0ff7 *06_Raw/2018/images/F02_20180327.zip
e4abdb96bec0d6963036c99a5569e7c9 *06_Raw/2018/images/F03_20180327.zip
eeb99aaef21017a045c4093aacd7a10d *06_Raw/2018/images/F04_20180327.zip
c67f813d52d569d510ceb3cc845eee9d *06_Raw/2018/images/F05_20180327.zip
f7c5e17272a65066c7d2b487d6454f44 *06_Raw/2018/images/F06_20180327.zip
cc687aba79a4e0699deb8f2aa72257f8 *06_Raw/2018/images/F07_20180327.zip
7f97290851033c7bcc009ffba6255644 *06_Raw/2018/images/F08_20180327.zip
5b210e064dc9daeff9381812d475106a *02_Elevation/2019/PB_2019_DEM_A1_r1.tif
7429c806cb3748a49a6007f25775e6f7 *02_Elevation/2019/PB_2019_DEM_A2_r1.tif
ebb4501a1ffbf306827f64e82488b91c *02_Elevation/2019/PB_2019_DEM_A3_r1.tif
998c0a7c22c371d77d188677808c8405 *02_Elevation/2019/PB_2019_DEM_A4_r1.tif
00d521dd0faa6a12aca7e9ee5f6d6c98 *02_Elevation/2019/PB_2019_DEM_B1_r1.tif
6f292e315bc74ca2d8c31fdf98b1e3a7 *02_Elevation/2019/PB_2019_DEM_B2_r1.tif
5f6817b6b87cff805aa25fb681a22a60 *02_Elevation/2019/PB_2019_DEM_B3_r1.tif
5fa770698db620f772a2c008db0b6b05 *02_Elevation/2019/PB_2019_DEM_B4_r1.tif
adbe5001c3e3ac72d40e18b6c7c853d8 *02_Elevation/2019/PB_2019_DEM_C1_r1.tif
9244bd54914a5591f61f3b7c1c8d3363 *02_Elevation/2019/PB_2019_DEM_C2_r1.tif
8b677e773f7bab1685d5428b299ed8ee *02_Elevation/2019/PB_2019_DEM_C3_r1.tif
fba659ded87da3f35f9b9986c54cb51e *02_Elevation/2019/PB_2019_DEM_C4_r1.tif
67ddada709ef1f32fb16f6997bf171f4 *02_Elevation/2019/PB_2019_LAS_A1_r1.laz
2c0b09fd4cd2c4590f17f21760aecece *02_Elevation/2019/PB_2019_LAS_A2_r1.laz
cc2931c336d26ac16dcc61b2b31ab066 *02_Elevation/2019/PB_2019_LAS_A3_r1.laz
d5a3211d55b0b5ed9a1cdda40b94c21d *02_Elevation/2019/PB_2019_LAS_A4_r1.laz
b5c3b5e2ba0889d733b60ebc2c475ce2 *02_Elevation/2019/PB_2019_LAS_B1_r1.laz
3d434d82ede571c39f8b4b5e702ba65d *02_Elevation/2019/PB_2019_LAS_B2_r1.laz
dbecd02d4d4d1e24882cec511f2ada04 *02_Elevation/2019/PB_2019_LAS_B3_r1.laz
1401c6d9064fd16c2604cffdc8a1a4cd *02_Elevation/2019/PB_2019_LAS_B4_r1.laz
d1e3e35f6decfa49868d45921bac8672 *02_Elevation/2019/PB_2019_LAS_C1_r1.laz
3a3c971e95392f83fd5bdccb0d26d219 *02_Elevation/2019/PB_2019_LAS_C2_r1.laz
7e4e759178b155478d5040b2a6c8bbc0 *02_Elevation/2019/PB_2019_LAS_C3_r1.laz
cdc4cd114fb1a32809deb6f110f3a246 *02_Elevation/2019/PB_2019_LAS_C4_r1.laz
64f9cddfd80d6ae487eaba8d2ef95c74 *03_Orthoimage/2019/PB_2019_ORTHO_A1_r1.tif
7f1bbca92c786e094b47e484cb4f7c72 *03_Orthoimage/2019/PB_2019_ORTHO_A2_r1.tif
a9f265d7c20e0aba2c726f08a16bc236 *03_Orthoimage/2019/PB_2019_ORTHO_A3_r1.tif
c893054a9dcae7ef3101d86c96717cfc *03_Orthoimage/2019/PB_2019_ORTHO_A4_r1.tif
722d8da94d164a5a7114887fea09ab59 *03_Orthoimage/2019/PB_2019_ORTHO_B1_r1.tif
ac70f7a37adafea3171fedc2fa76a08c *03_Orthoimage/2019/PB_2019_ORTHO_B2_r1.tif
2208382afbcc1e7dee6ab926479d92cf *03_Orthoimage/2019/PB_2019_ORTHO_B3_r1.tif
51e766cbf0aa35812f181b4686c3ca3a *03_Orthoimage/2019/PB_2019_ORTHO_B4_r1.tif
30445785e0aa0b10f66d090040add1d3 *03_Orthoimage/2019/PB_2019_ORTHO_C1_r1.tif
4d4dca6f6337fa085654a7ee4f34083b *03_Orthoimage/2019/PB_2019_ORTHO_C2_r1.tif
3474d1378bd99e373f1176fb5395fe80 *03_Orthoimage/2019/PB_2019_ORTHO_C3_r1.tif
8b802fba10b989feb82d3af66fbb50c2 *03_Orthoimage/2019/PB_2019_ORTHO_C4_r1.tif
94baee073a4b7595d6c6a330b3f3140f *06_Raw/2019/gnss/base_20190319.obs
cde29469eb4996f7f1da14bd745ac06b *06_Raw/2019/gnss/base_20190320.obs
df54e8dac8ad76f427fc81cd283db255 *06_Raw/2019/gnss/sbet_L1_20190319.out
ab4877d07c450a51bcd1c1e71fa951d8 *06_Raw/2019/gnss/sbet_L2_20190319.out
77be08169cc9bb7e18e111fe0a1bb821 *06_Raw/2019/gnss/sbet_L3_20190320.out
2d06913ba3eb30267256ee47734ce5ad *06_Raw/2019/gnss/sbet_L4_20190320.out
9a0a57cfe84fec3a8ea2a494ea19403b *06_Raw/2019/images/F01_20190319.zip
e20dc04a97ed6bf20e0ef097b7964858 *06_Raw/2019/images/F02_20190319.zip
376f9210b76a6d3f4b9a435157208987 *06_Raw/2019/images/F03_20190319.zip
9d51146b5a86bc75e216f989dcfe119c *06_Raw/2019/images/F04_20190319.zip
cc74df29bd62d5caacd79b393280c454 *06_Raw/2019/images/F05_20190320.zip
cd7d9b2e59925d77b48a80e24ff15d9d *06_Raw/2019/images/F06_20190320.zip
34e636cc8cc1632cc5043764721f8b82 *06_Raw/2019/images/F07_20190320.zip
5c7700ac78d88993d4c603b95acc1ea5 *06_Raw/2019/images/F08_20190320.zip
7959ce179d6a2206ccadb5614a75fe1c *06_Raw/2019/lidar/L1_20190319.zip
c37bff6c2d928d32499be44d44d2de8d *06_Raw/2019/lidar/L2_20190319.zip
110f0b8248a4766f656526947e5fde9b *06_Raw/2019/lidar/L3_20190320.zip
09e5489a20e14e87f47b9abe2a4b4e34 *06_Raw/2019/lidar/L4_20190320.zip
10bd795760e750b48b15730c38afb8a2 *02_Elevation/2020/PB_2020_DEM_A1_r1.tif
8c93521164663c8a9b9552c7ef40c699 *02_Elevation/2020/PB_2020_DEM_A2_r1.tif
f220dcfdd987e61a49fb9b0828b2e9e5 *02_Elevation/2020/PB_2020_DEM_A3_r1.tif
3725026b8948488fd0fdf82a7f817503 *02_Elevation/2020/PB_2020_DEM_A4_r1.tif
c44bf6bd8d2802cbd4f6771e3c7f462b *02_Elevation/2020/PB_2020_DEM_B1_r1.tif
52145e2a3745f10c3afb3dcda8e13b8c *02_Elevation/2020/PB_2020_DEM_B4_r1.tif
e6450fd08f7eb78bed42b548e2d13720 *02_Elevation/2020/PB_2020_DEM_C1_r1.tif
5da9478ad865297d04e1d87be152356c *02_Elevation/2020/PB_2020_DEM_C2_r1.tif
fc6296c924b4c6e717404ca9bbae95f4 *02_Elevation/2020/PB_2020_DEM_C3_r1.tif
58a5ae3d6dcce816dfa4545d36c456e3 *02_Elevation/2020/PB_2020_DEM_C4_r1.tif
b7f22b46b4ab4d7d5354117d771b270e *02_Elevation/2020/PB_2020_LAS_A1_r1.laz
b40eaf35f22c07767e84e70c4f62efbc *02_Elevation/2020/PB_2020_LAS_A2_r1.laz
644a766882ab78014daed884838dfdf7 *02_Elevation/2020/PB_2020_LAS_A3_r1.laz
1ee1af0d3bb29e006886496f83a221de *02_Elevation/2020/PB_2020_LAS_A4_r1.laz
19719139133847fa557cef450c929703 *02_Elevation/2020/PB_2020_LAS_B1_r1.laz
7b31e33528241391bb088e7ca04f40f0 *02_Elevation/2020/PB_2020_LAS_B2_r1.laz
62d2ce9c6dd477cf992ca8ff1f50d912 *02_Elevation/2020/PB_2020_LAS_B3_r1.laz
a727aaf6df495dc16e0319ff9795e123 *02_Elevation/2020/PB_2020_LAS_B4_r1.laz
73f3f5c70e3e010b46a856e5cd6185b9 *02_Elevation/2020/PB_2020_LAS_C1_r1.laz
a11ffdd171a0709f9c1683569bc332c5 *02_Elevation/2020/PB_2020_LAS_C2_r1.laz
e41055fd7a95b62caf1d289f26ddcde3 *02_Elevation/2020/PB_2020_LAS_C3_r1.laz
49f6976341f0b930d839ef52e99ebd07 *02_Elevation/2020/PB_2020_LAS_C4_r1.laz
2e757bbba95e9ffaa600caabf6a0cf8b *02_Elevation/2020/PB_2020_DEM_B2_r2.tif
02aa39edd99359a81e736f8666a7f986 *02_Elevation/2020/PB_2020_DEM_B3_r2.tif
c29883618fa88266dae31ab9c520d7ba *03_Orthoimage/2020/PB_2020_ORTHO_A1_r1.tif
af84bc40dd31aff5b36fd27136c94c61 *03_Orthoimage/2020/PB_2020_ORTHO_A2_r1.tif
ea58c87928ceb710a59c473f4c89de8b *03_Orthoimage/2020/PB_2020_ORTHO_A3_r1.tif
c75a0108f4384f54d8216a39bda9f9ae *03_Orthoimage/2020/PB_2020_ORTHO_A4_r1.tif
fecd7d36ebfc5504080a85a0805355f2 *03_Orthoimage/2020/PB_2020_ORTHO_B1_r1.tif
63c9b4029e89bfef1b457cf768f56364 *03_Orthoimage/2020/PB_2020_ORTHO_B2_r1.tif
7a8876c036e44bd0493c078da85d1ae6 *03_Orthoimage/2020/PB_2020_ORTHO_B3_r1.tif
6664dd4630a192f22fd8b1ebddbd8911 *03_Orthoimage/2020/PB_2020_ORTHO_B4_r1.tif
ad8a6e62303be1368ce03aa6be1da0c2 *03_Orthoimage/2020/PB_2020_ORTHO_C1_r1.tif
a0793d27adf00b4ac1c8467d29f60296 *03_Orthoimage/2020/PB_2020_ORTHO_C2_r1.tif
cb9f5fa256b6085e94fb3bd337d183aa *03_Orthoimage/2020/PB_2020_ORTHO_C3_r1.tif
1400217754fd8ba9b49d7ff29f659667 *03_Orthoimage/2020/PB_2020_ORTHO_C4_r1.tif
5a215c79b806f3bfe009581eb3c8655a *06_Raw/2020/gnss/base_20200310.obs
28cfc95cc5b8b07c6dc9b2d138c7aba9 *06_Raw/2020/gnss/base_20200311.obs
ac7fcc98031c28c72f8e15796c60c8a3 *06_Raw/2020/gnss/sbet_L1_20200310.out
323c62ac3e0785b5290989038bfd6233 *06_Raw/2020/gnss/sbet_L2_20200310.out
ce3a69c36ce2b54511569e410fa1b103 *06_Raw/2020/gnss/sbet_L3_20200311.out
a0c8e8335bd690cd36786cd0a59bc77d *06_Raw/2020/gnss/sbet_L4_20200311.out
16d2c82658c18b50b7f51d13d3161ce5 *06_Raw/2020/lidar/L1_20200310.zip
80df03e55f4298246252045bf0df4dc1 *06_Raw/2020/lidar/L2_20200310.zip
eaab63513468b4f64c86af6fb8ba2e65 *06_Raw/2020/lidar/L3_20200311.zip
cf384666e387e8585405406da752f14d *06_Raw/2020/lidar/L4_20200311.zip
8df50e0a195c30a1df1839b923c52a3d *02_Elevation/2021/PB_2021_DEM_A1_r1.tif
fb315cb1ff318bccc796b9d22cd3ceae *02_Elevation/2021/PB_2021_DEM_A2_r1.tif
bb0cab0d89a0dd0c4c334c50199ccfe4 *02_Elevation/2021/PB_2021_DEM_A3_r1.tif
187fd8d036ca0de1873a96f8ca7b4a2f *02_Elevation/2021/PB_2021_DEM_A4_r1.tif
d8c40e8c19216be87e48ffd875c55227 *02_Elevation/2021/PB_2021_DEM_B1_r1.tif
64468f602e1ab394666090ca64e9b447 *02_Elevation/2021/PB_2021_DEM_B2_r1.tif
563ec2747457c3ad56f52f37ee9bc587 *02_Elevation/2021/PB_2021_DEM_B3_r1.tif
f0087749e72345035407907b8a33e0ea *02_Elevation/2021/PB_2021_DEM_B4_r1.tif
08108be533da73830cc5e461f1a75e40 *02_Elevation/2021/PB_2021_DEM_C1_r1.tif
f61d76a25b34e7cac3c177dd277fe3be *02_Elevation/2021/PB_2021_DEM_C2_r1.tif
39ba1204387dfc807581fac4b2e5a322 *02_Elevation/2021/PB_2021_DEM_C3_r1.tif
4f6b521a8a908684b9a3f9cac0564280 *02_Elevation/2021/PB_2021_DEM_C4_r1.tif
118b2874c2f5b2292ae4a6f51b34a0a2 *02_Elevation/2021/PB_2021_LAS_A1_r1.laz
0649997af59b2aaddeeaceea2889e500 *02_Elevation/2021/PB_2021_LAS_A2_r1.laz
271d59a6df582706ded17c42ac7a0571 *02_Elevation/2021/PB_2021_LAS_A3_r1.laz
daa980727e3fab1977646b281ce6bcf3 *02_Elevation/2021/PB_2021_LAS_A4_r1.laz
e880e78853fea096b10c147d8871e65e *02_Elevation/2021/PB_2021_LAS_B1_r1.laz
6b2fc6f96a5199bf096a9804eebe3ba8 *02_Elevation/2021/PB_2021_LAS_B2_r1.laz
e732f8670d85e92735fb5cd90738b2e4 *02_Elevation/2021/PB_2021_LAS_B3_r1.laz
b9658bd06ee9f1ddbf17028d260cd9be *02_Elevation/2021/PB_2021_LAS_B4_r1.laz
9ea7bc7de199b90930cccf1c1deeedd6 *02_Elevation/2021/PB_2021_LAS_C1_r1.laz
67fd4b2c4b16d5983353e875cbb78576 *02_Elevation/2021/PB_2021_LAS_C2_r1.laz
bf488f80acd5819c57410869443a2210 *02_Elevation/2021/PB_2021_LAS_C3_r1.laz
595bc844ad46296ca6b5a4a8f3e3159a *02_Elevation/2021/PB_2021_LAS_C4_r1.laz
df438a61097b7aa1214b01d30c4c73a1 *03_Orthoimage/2021/PB_2021_ORTHO_A1_r1.tif
cca53c79795650810484b6fe033d79f6 *03_Orthoimage/2021/PB_2021_ORTHO_A2_r1.tif
06408c83be2a82eca7550ab3a90d4361 *03_Orthoimage/2021/PB_2021_ORTHO_A3_r1.tif
94ee049207945cd3cc33401f61a9c401 *03_Orthoimage/2021/PB_2021_ORTHO_A4_r1.tif
5296f4f85d6b25c7236dc4610586e902 *03_Orthoimage/2021/PB_2021_ORTHO_B1_r1.tif
77cf53d660c4e65886e5d0b2cba75fbe *03_Orthoimage/2021/PB_2021_ORTHO_B2_r1.tif
43ebd1b5cc144a6f90e982552da5cbc7 *03_Orthoimage/2021/PB_2021_ORTHO_B3_r1.tif
2d0e8040a73bc772675e677d1c0c74a7 *03_Orthoimage/2021/PB_2021_ORTHO_B4_r1.tif
de93edad7026c74abb8f9f42ade68a22 *03_Orthoimage/2021/PB_2021_ORTHO_C1_r1.tif
4dfaac388cd033e1e22f2442286bd595 *03_Orthoimage/2021/PB_2021_ORTHO_C2_r1.tif
610572e84af4fabfd5de89051e84aebc *03_Orthoimage/2021/PB_2021_ORTHO_C3_r1.tif
427da9e1bfb9924003c81b2c609f3e5b *03_Orthoimage/2021/PB_2021_ORTHO_C4_r1.tif
95e2e4873b4f1a5debf38f608cbb46aa *04_Derived/PB_2021_CONTOUR_r1.dbf
02606ff0c7c61523ad27cf3c05968d2e *04_Derived/PB_2021_CONTOUR_r1.shp
7f2715524e5e9951fa48ca2b2e10dec3 *04_Derived/PB_2021_CONTOUR_r1.shx
d5fc46b5b1ed333c0970db6279d555f9 *04_Derived/PB_2021_DIFF_r1.tif
c186b5b7a752d7a81a17e6f9e6842a80 *06_Raw/2021/gnss/base_20210316.obs
95ae5b951844812ba30c8dbd5799bf28 *06_Raw/2021/gnss/base_20210317.obs
615932eec94a3fd1ddeb95cd6b39abbb *06_Raw/2021/gnss/sbet_L1_20210316.out
92f5223626bbeb74eb3cdcfb5ce3e0f0 *06_Raw/2021/gnss/sbet_L2_20210316.out
2dfdd903b02c953ff4f689f355f2e917 *06_Raw/2021/gnss/sbet_L3_20210317.out
93a56c8eceaea8f7c9614e65a5997cbe *06_Raw/2021/gnss/sbet_L4_20210317.out
5263def880fc43f936260be32af2a1cb *06_Raw/2021/lidar/L1_20210316.zip
a229f95e91e72f17241539fbb388891c *06_Raw/2021/lidar/L2_20210316.zip
552c71532238828b5b5e5e969e01d2c9 *06_Raw/2021/lidar/L3_20210317.zip
482d3b6f786592dacffb252d09e96444 *06_Raw/2021/lidar/L4_20210317.zip
cc40e4520146ac5bcc58060d123d86b7 *02_Elevation/2022/PB_2022_DEM_A1_r1.tif
a83cdffad0ed48f4f490ba0597c7cea3 *02_Elevation/2022/PB_2022_DEM_A2_r1.tif
ffa58b81ba578cfe7665195ce6b5b64b *02_Elevation/2022/PB_2022_DEM_A3_r1.tif
f3a5a8966d188e0309a5994cb43b9972 *02_Elevation/2022/PB_2022_DEM_A4_r1.tif
024394a4f38ee4df50dddd243f5697f3 *02_Elevation/2022/PB_2022_DEM_B1_r1.tif
5fd025751944e300736aa00edf7f444d *02_Elevation/2022/PB_2022_DEM_B2_r1.tif
58fa4ab6be9fb95ab4924ebc03357105 *02_Elevation/2022/PB_2022_DEM_B3_r1.tif
3c076595c5d6fedd66d4259df74d4534 *02_Elevation/2022/PB_2022_DEM_B4_r1.tif
663fe23db56f9e387bd0c2b09315a4a1 *02_Elevation/2022/PB_2022_DEM_C1_r1.tif
6c1d8e32a345edb48da6d8b2301dc770 *02_Elevation/2022/PB_2022_DEM_C2_r1.tif
512a73fb58485c625a971dd59c3c1226 *02_Elevation/2022/PB_2022_DEM_C3_r1.tif
a52be9814244d6935bf8885ea700e345 *02_Elevation/2022/PB_2022_DEM_C4_r1.tif
0be258b763bd6cb3f4cb081f835e7f79 *02_Elevation/2022/PB_2022_LAS_A1_r1.laz
ccbdfe761838ce6362f3fb4382186245 *02_Elevation/2022/PB_2022_LAS_A2_r1.laz
3e5b7f96209b2efa6b87d466f09d24c9 *02_Elevation/2022/PB_2022_LAS_A3_r1.laz
1aeb645868807f736cc08b7ae2651b94 *02_Elevation/2022/PB_2022_LAS_A4_r1.laz
3948000030232eaac0907a6c530718b5 *02_Elevation/2022/PB_2022_LAS_B1_r1.laz
3c46ec93c08a8b38e9d6fb1ddcd119f9 *02_Elevation/2022/PB_2022_LAS_B2_r1.laz
5a479c575fed4e665d91818a6883a878 *02_Elevation/2022/PB_2022_LAS_B3_r1.laz
5d4ecb487a57fcbc1339d2a1dbdf4edb *02_Elevation/2022/PB_2022_LAS_B4_r1.laz
bbcdc38917cf501a69c974e9b9bc0517 *02_Elevation/2022/PB_2022_LAS_C1_r1.laz
559f307a5057152502606e277d56970f *02_Elevation/2022/PB_2022_LAS_C2_r1.laz
c400725a52a87ba43c1afc52fd358c85 *02_Elevation/2022/PB_2022_LAS_C3_r1.laz
12c0da3c1bc25d4becdc206dff2db833 *02_Elevation/2022/PB_2022_LAS_C4_r1.laz
1ed4f1d3b9dfa65a2a8518ad264201d8 *03_Orthoimage/2022/PB_2022_ORTHO_A1_r1.tif
44c016dfd61c1186342d71af89a8891e *03_Orthoimage/2022/PB_2022_ORTHO_A2_r1.tif
9b61206d3acacacdc3503f6a9e69d956 *03_Orthoimage/2022/PB_2022_ORTHO_A3_r1.tif
d161fd5cf2601313036f563589a2bd21 *03_Orthoimage/2022/PB_2022_ORTHO_A4_r1.tif
a5f9c932bf09428829c66432d54ca9bf *03_Orthoimage/2022/PB_2022_ORTHO_B1_r1.tif
1ce967cc649a3d63780e59d1a3df7d3c *03_Orthoimage/2022/PB_2022_ORTHO_B2_r1.tif
0c2147db453e02b7244c11311ae27e9d *03_Orthoimage/2022/PB_2022_ORTHO_B3_r1.tif
574420003ed6fdb568f2a52087fb122b *03_Orthoimage/2022/PB_2022_ORTHO_B4_r1.tif
13484656e60dc0b71b4567d30ab5aa0c *03_Orthoimage/2022/PB_2022_ORTHO_C1_r1.tif
eef9784e3c548899e5c85a7fd2c5c154 *03_Orthoimage/2022/PB_2022_ORTHO_C3_r1.tif
47a603e42928aa9281f71a77aa9d45b3 *03_Orthoimage/2022/PB_2022_ORTHO_C4_r1.tif
94a98fe3cb9d5b0683ae9e052e34536c *04_Derived/PB_2022_DIFF_r1.tif
ff541b4580051a3160827178dce45e38 *04_Derived/PB_2022_WETLAND_r1.dbf
9337651619cb80cc1e50a4469c351d07 *04_Derived/PB_2022_WETLAND_r1.prj
f2c6dd25d6294515425d570ba7ddd21c *04_Derived/PB_2022_WETLAND_r1.shp
6cfb0c1275413dfc4b2fd1e249551e21 *04_Derived/PB_2022_WETLAND_r1.shx
f88f4559235458fa2fd7c62ad89becd4 *06_Raw/2022/gnss/base_20220329.obs
8b5bf67dfee65ac22bbe06bff915461b *06_Raw/2022/gnss/base_20220330.obs
85a9a327da30b50f8e9e89820fd83404 *06_Raw/2022/gnss/sbet_L1_20220329.out
9b78d17e54e33f33f512edf446ae93a9 *06_Raw/2022/gnss/sbet_L2_20220329.out
ae300c1f51278fd876a00d2227c54566 *06_Raw/2022/gnss/sbet_L3_20220330.out
2c42c060cee818ed5991c047374bf942 *06_Raw/2022/gnss/sbet_L4_20220330.out
821c8808ede513c694c64cae0901d6bf *06_Raw/2022/lidar/L1_20220329.zip
f9a616006edfa7b18c802bb2efdf8f16 *06_Raw/2022/lidar/L2_20220329.zip
56ee0848a774348509be1add13f79f27 *06_Raw/2022/lidar/L3_20220330.zip
74620f54d2aba81cd73306d1adaa8c72 *06_Raw/2022/lidar/L4_20220330.zip
a9d77f3f8363da755d02bd10d82b1fe4 *02_Elevation/2023/PB_2023_DEM_A1_r1.tif
4f30267fd003b22e82a2441417478579 *02_Elevation/2023/PB_2023_DEM_A2_r1.tif
bafd1688c32793e8f2c1eeafbc8ec9d1 *02_Elevation/2023/PB_2023_DEM_A3_r1.tif
b6024fdde320fc7d5fadb73b9f802748 *02_Elevation/2023/PB_2023_DEM_A4_r1.tif
21a30965f9e0d3337f9880b012585738 *02_Elevation/2023/PB_2023_DEM_B1_r1.tif
8d2f6b4b6b166d84777ec5f4a06579fd *02_Elevation/2023/PB_2023_DEM_B2_r1.tif
9af493141eb21a6f2dd481c25fb7cb55 *02_Elevation/2023/PB_2023_DEM_B3_r1.tif
b925ce33cb4a295d131f677bf096c273 *02_Elevation/2023/PB_2023_DEM_B4_r1.tif
e72c077122bba3c1688ecb6329c54866 *02_Elevation/2023/PB_2023_DEM_C1_r1.tif
5c0f56e4f21b4bc96c9fced9dfb583c2 *02_Elevation/2023/PB_2023_DEM_C2_r1.tif
1498b0c2cedcf1715a2ffd3679ae1b0b *02_Elevation/2023/PB_2023_DEM_C3_r1.tif
7d52aeb72563432fdeab9c5c6a20df4d *02_Elevation/2023/PB_2023_DEM_C4_r1.tif
c2ca3146ae43cc9d00748654d384055f *02_Elevation/2023/PB_2023_LAS_A1_r1.laz
22dbcc95c29c7d07608d664644dc7e03 *02_Elevation/2023/PB_2023_LAS_A2_r1.laz
afcb559598b4a65fbb5f61b85573eeca *02_Elevation/2023/PB_2023_LAS_A3_r1.laz
ebc23f9871b3892c46557802c13e0f3e *02_Elevation/2023/PB_2023_LAS_B1_r1.laz
2c9c527b6916f6ff4152396303860b9f *02_Elevation/2023/PB_2023_LAS_B2_r1.laz
67d832c2cc0c48ccdb728808b6c58922 *02_Elevation/2023/PB_2023_LAS_B3_r1.laz
f722cc7fbcf6d43f8fd2ae838c113a2d *02_Elevation/2023/PB_2023_LAS_B4_r1.laz
c25b96e91cb3d7c8df7133d8ca31f36f *02_Elevation/2023/PB_2023_LAS_C1_r1.laz
0dcc8de30f9f52acc310ad77df3eb14c *02_Elevation/2023/PB_2023_LAS_C2_r1.laz
8ce49b0ef9eedb284e92ba2368152bdd *02_Elevation/2023/PB_2023_LAS_C3_r1.laz
b3be93f9d26acef6eddc6efd1afdf7d2 *02_Elevation/2023/PB_2023_LAS_C4_r1.laz
f48b5c0b4bc37e4414c0d692e597a1ab *03_Orthoimage/2023/PB_2023_ORTHO_A1_r1.tif
cd1789ac85ddd8e258558274f50704b0 *03_Orthoimage/2023/PB_2023_ORTHO_A2_r1.tif
04516af0819843b38b5323119ec8587c *03_Orthoimage/2023/PB_2023_ORTHO_A3_r1.tif
a86d0b86f458ddeb6df7a250df57e019 *03_Orthoimage/2023/PB_2023_ORTHO_A4_r1.tif
9c8ab3e210f4b4bb47a242cfa0d8dd84 *03_Orthoimage/2023/PB_2023_ORTHO_B1_r1.tif
f58f2467bbaed1624b3c167242bfc5f3 *03_Orthoimage/2023/PB_2023_ORTHO_B2_r1.tif
a22d655993d1aa8443370d4c712ac60a *03_Orthoimage/2023/PB_2023_ORTHO_B3_r1.tif
a3bbd6f7c2a83c855f7919ec9d3d4c04 *03_Orthoimage/2023/PB_2023_ORTHO_B4_r1.tif
49fbe9a43462f6ccb313e291afd43771 *03_Orthoimage/2023/PB_2023_ORTHO_C1_r1.tif
05b59e5e4a842e971a9d45024c3f604e *03_Orthoimage/2023/PB_2023_ORTHO_C2_r1.tif
a761c5897b5fde41a5a1194ac57f2091 *03_Orthoimage/2023/PB_2023_ORTHO_C3_r1.tif
859cd8c50ce47aa52a760e3b5204771c *03_Orthoimage/2023/PB_2023_ORTHO_C4_r1.tif
e2136a7ea84a5efb840c84ce60816bc1 *06_Raw/2023/gnss/base_20230321.obs
09d96e83ad864a38fb947d97ba751c73 *06_Raw/2023/gnss/base_20230322.obs
27a47bdd6f1ebbc54cfb8f5a05837dbc *06_Raw/2023/gnss/sbet_L1_20230321.out
50164e4dcee0643ac1d7269ac0efdab9 *06_Raw/2023/gnss/sbet_L2_20230321.out
b93919b1ad89cbf28bd1a4ee70c3cd6d *06_Raw/2023/gnss/sbet_L3_20230322.out
dc67da46379fa00f55cdcb48a1a4cdb8 *06_Raw/2023/gnss/sbet_L4_20230322.out
4d632542adc29832976a5abb8d6d6552 *06_Raw/2023/lidar/L1_20230321.zip
dfb4eda86a322d3b1d2d6e64daf22116 *06_Raw/2023/lidar/L2_20230321.zip
6cb4c6f62f854e4b643c5dd3a6961196 *06_Raw/2023/lidar/L3_20230322.zip
023c9780b535e6e3d7a01779f045d463 *06_Raw/2023/lidar/L4_20230322.zip
7094c0d2d469f0b23f3213009bb52172 *02_Elevation/2024/PB_2024_DEM_A1_r2.tif
74b95f42b3d09fbd18c063c27b21a292 *02_Elevation/2024/PB_2024_DEM_A2_r2.tif
e914a543ec5d0caff4314028ebb8763c *02_Elevation/2024/PB_2024_DEM_A3_r2.tif
5aa70935803eeec80c9288ad9c502746 *02_Elevation/2024/PB_2024_DEM_A4_r2.tif
14fdb5d2e38d8c54f33135f3bdc3402d *02_Elevation/2024/PB_2024_DEM_B1_r2.tif
c68650cfcc15935e1234c31b0edd779a *02_Elevation/2024/PB_2024_DEM_B2_r2.tif
798b2b7d47381280f72f75ea49c60458 *02_Elevation/2024/PB_2024_DEM_B3_r2.tif
624b7f1acf98e4d401caa6f4f22ec8f1 *02_Elevation/2024/PB_2024_DEM_B4_r2.tif
779016b1e7b90c3ade2f9c978416e0d7 *02_Elevation/2024/PB_2024_DEM_C1_r2.tif
abf9ffcfb25fd533a942c9c4a18b4ad9 *02_Elevation/2024/PB_2024_DEM_C2_r2.tif
0018601ab50c0a07a10aec63da8bda1e *02_Elevation/2024/PB_2024_DEM_C3_r2.tif
2243009adb552258eaa73af8c214f9f7 *02_Elevation/2024/PB_2024_DEM_C4_r2.tif
b965dc62b28f463c26cf7a6aac5ca0ac *02_Elevation/2024/PB_2024_LAS_A1_r2.laz
1506f4cf3d2a0c968822b9f0cce89973 *02_Elevation/2024/PB_2024_LAS_A2_r2.laz
74b02f0c3a1ed48bf01d82761b26fc9c *02_Elevation/2024/PB_2024_LAS_A3_r2.laz
91537a68658c62568b3c17976af66e2c *02_Elevation/2024/PB_2024_LAS_A4_r2.laz
a9b124126f40a170487dd7a031861626 *02_Elevation/2024/PB_2024_LAS_B1_r2.laz
4002bd1964fd6e098f3856a1fa07b689 *02_Elevation/2024/PB_2024_LAS_B2_r2.laz
f63f65023801fffee00a80500fe64d62 *02_Elevation/2024/PB_2024_LAS_B3_r2.laz
26604f70da8dbff27fac22ab245391b6 *02_Elevation/2024/PB_2024_LAS_B4_r2.laz
7c947e9f0af71f48203faae3ed5ae2ec *02_Elevation/2024/PB_2024_LAS_C1_r2.laz
bfa56f18d6db221bf87475ac3fb1a7cf *02_Elevation/2024/PB_2024_LAS_C2_r2.laz
2699e6af9251f2208a3e0cf7605f1e94 *02_Elevation/2024/PB_2024_LAS_C3_r2.laz
6a86ca8399b32f8568b3a74198fee79a *02_Elevation/2024/PB_2024_LAS_C4_r2.laz
7b4821d5c9dad79098322451bfc25b2d *03_Orthoimage/2024/PB_2024_ORTHO_A1_r1.tif
2793817127c12f8c86d3a6d0f7bb0b8e *03_Orthoimage/2024/PB_2024_ORTHO_A2_r1.tif
51679acbb826feb57433acdf66c389b5 *03_Orthoimage/2024/PB_2024_ORTHO_A3_r1.tif
1bbb9f2c22214e99c2d4b215848435cd *03_Orthoimage/2024/PB_2024_ORTHO_A4_r1.tif
976470b27b6ae7b23068aa3a58009d40 *03_Orthoimage/2024/PB_2024_ORTHO_B1_r1.tif
dcf95beca1a77ab596552cd01c975bc4 *03_Orthoimage/2024/PB_2024_ORTHO_B2_r1.tif
4f1bf9aaa8612919756df6a02bc4249e *03_Orthoimage/2024/PB_2024_ORTHO_B3_r1.tif
137b272fe38491f63dd6bb83fbdcf0cc *03_Orthoimage/2024/PB_2024_ORTHO_B4_r1.tif
7009092756d2e40544de58446acfc991 *03_Orthoimage/2024/PB_2024_ORTHO_C1_r1.tif
b269edeb6f0df6b584be1ae4edb5a877 *03_Orthoimage/2024/PB_2024_ORTHO_C2_r1.tif
124fe7f77382b19cbd7cf491a241dd67 *03_Orthoimage/2024/PB_2024_ORTHO_C3_r1.tif
594ffc38ecbd28fdc898778ffeefe977 *03_Orthoimage/2024/PB_2024_ORTHO_C4_r1.tif
a148ed63528c9058d6fd858299155bd5 *06_Raw/2024/gnss/base_20240319.obs
8ab917b7db6d965726bcae8fde24bd42 *06_Raw/2024/gnss/base_20240320.obs
f192289900aeee0f2f8ead22cee77a46 *06_Raw/2024/gnss/sbet_L1_20240319.out
97380c79946923e896507418981360b9 *06_Raw/2024/gnss/sbet_L2_20240319.out
cd843411de5c0972a135887972c79bc1 *06_Raw/2024/gnss/sbet_L3_20240320.out
6d64b9c46f5f50a808ef3d053d8e8ff4 *06_Raw/2024/gnss/sbet_L4_20240320.out
019f48ab052bacb7ef32c7a7b0d8b28f *06_Raw/2024/lidar/L1_20240319.zip
99cadbc617045d1504fcda3296541007 *06_Raw/2024/lidar/L2_20240319.zip
c8007dc030130937b488d04665d8193e *06_Raw/2024/lidar/L3_20240320.zip
3902d4667085de43519fdf8ce81d1ee6 *06_Raw/2024/lidar/L4_20240320.zip
8beddac9f92055fefeb9c796c4f4ccb6 *04_Derived/PB_2025_DIFF_r1.tif
f2251e831c8e316f004bccaf252892fd *04_Derived/PB_2025_CONTOUR_r1.dbf
afb740ca8234e4192bc2151a2c22f4df *04_Derived/PB_2025_CONTOUR_r1.prj
ea9788dc020e9aeebaa1e6cca28f48fc *04_Derived/PB_2025_CONTOUR_r1.shp
62faa247f2c29b75e2452b13324741a8 *04_Derived/PB_2025_CONTOUR_r1.shx
795620505182c615e9a84c115b764642 *02_Elevation/2025/PB_2025_DEM_A1_r1.tif
d0d5ee5602468979b68b872bd5df2ac9 *02_Elevation/2025/PB_2025_DEM_A2_r1.tif
efda94c4afa21315dd86ddbcffc91ca9 *02_Elevation/2025/PB_2025_DEM_A3_r1.tif
739330518a14deb3954dd3cdada4fd71 *02_Elevation/2025/PB_2025_DEM_A4_r1.tif
d2f6ff3394f79ef472a6981d834a9f44 *02_Elevation/2025/PB_2025_DEM_B1_r1.tif
ec88c00cbea2c1e640e74d17f527ff2e *02_Elevation/2025/PB_2025_DEM_B2_r1.tif
f004b67499caab93469f348000299645 *02_Elevation/2025/PB_2025_DEM_B3_r1.tif
5db3c1d726895489f40d5a0bb157f455 *02_Elevation/2025/PB_2025_DEM_B4_r1.tif
bffc99353d00b747b25eb02e44fa1eac *02_Elevation/2025/PB_2025_DEM_C1_r1.tif
8b395cfec5905689b4fde71647e18ea0 *02_Elevation/2025/PB_2025_DEM_C2_r1.tif
89c937d7fab7aeed2636b5c1a27d1905 *02_Elevation/2025/PB_2025_DEM_C3_r1.tif
0d6484290b6f72cf0c35e425e0d8397e *02_Elevation/2025/PB_2025_DEM_C4_r1.tif
0795d79aec3d1c43a0ce9cb8133f9074 *02_Elevation/2025/PB_2025_LAS_A1_r1.laz
6347219842bc2e8de38a5c4338c4bb78 *02_Elevation/2025/PB_2025_LAS_A2_r1.laz
7eb3b7342337a06be9d0c36f6ba8048d *02_Elevation/2025/PB_2025_LAS_A3_r1.laz
105a49598ba1e2de91c483a3929ce7eb *02_Elevation/2025/PB_2025_LAS_A4_r1.laz
7a4d05d170ef2f8f1d5ee133d4a9761e *02_Elevation/2025/PB_2025_LAS_B1_r1.laz
71de68053b7446094538c403a7059a80 *02_Elevation/2025/PB_2025_LAS_B2_r1.laz
9a4e0610362b51406a0573cff983e7db *02_Elevation/2025/PB_2025_LAS_B3_r1.laz
19f2148359bb5054d26829372297a85e *02_Elevation/2025/PB_2025_LAS_B4_r1.laz
7ea2767923c011cad5327d4672b02e84 *02_Elevation/2025/PB_2025_LAS_C1_r1.laz
25f0e4e421a8528a16bd215675b61945 *02_Elevation/2025/PB_2025_LAS_C2_r1.laz
02d503a1f3175250021a4b2156feb6c6 *02_Elevation/2025/PB_2025_LAS_C3_r1.laz
eb66d8b68c0c05f6991aead7d5d5aea2 *02_Elevation/2025/PB_2025_LAS_C4_r1.laz
c58c6fc400ca5c5c5e23c460a40542ce *03_Orthoimage/2025/PB_2025_ORTHO_A1_r1.tif
1e7d4ed591b4fb9900258df31a88a197 *03_Orthoimage/2025/PB_2025_ORTHO_A2_r1.tif
0670d8f89b0772f3e089d3fc9d1348d2 *03_Orthoimage/2025/PB_2025_ORTHO_A3_r1.tif
52cfba5bdd9dcb5c124d52d44b950246 *03_Orthoimage/2025/PB_2025_ORTHO_A4_r1.tif
8ba9ec55cedf9f66063fb69d2fe4ab32 *03_Orthoimage/2025/PB_2025_ORTHO_B1_r1.tif
d5f4a194f55aaf52cfc1d494942fc116 *03_Orthoimage/2025/PB_2025_ORTHO_B2_r1.tif
434df507a7b16fbdf802d9b577f78669 *03_Orthoimage/2025/PB_2025_ORTHO_B3_r1.tif
b121884346e1fdeff0578f5d334bd0b1 *03_Orthoimage/2025/PB_2025_ORTHO_B4_r1.tif
df49d6f041dc357b609953310103a792 *03_Orthoimage/2025/PB_2025_ORTHO_C1_r1.tif
26375dd28be408c9ae96aba0f2d51703 *03_Orthoimage/2025/PB_2025_ORTHO_C2_r1.tif
089f4cdd30c83b1c52ff4f1f4b5fb3be *03_Orthoimage/2025/PB_2025_ORTHO_C3_r1.tif
63b6e481a61a13a99c78eb3b78bdd04f *03_Orthoimage/2025/PB_2025_ORTHO_C4_r1.tif
5ab03698d5307a91fd6c0e0fc348687b *06_Raw/2025/gnss/base_20250318.obs
4a3cad4f9268fa454ed990a7599a38fa *06_Raw/2025/gnss/base_20250319.obs
065d619eb1a21dbdb978a4f8f8a6e84f *06_Raw/2025/gnss/sbet_L1_20250318.out
8b5b1d757cefcfbbaaa7c72fe64b5562 *06_Raw/2025/gnss/sbet_L2_20250318.out
0dadb0d8e7e7b9b66bbf74e101bf79ea *06_Raw/2025/gnss/sbet_L3_20250319.out
efcc8d6b6da3469679f680ad01bbc2fd *06_Raw/2025/gnss/sbet_L4_20250319.out
fd593f7b70459e0fcd7eb4f671c92f74 *06_Raw/2025/lidar/L1_20250318.zip
e2d874499d31ef82b8e19a57d59b0b0f *06_Raw/2025/lidar/L2_20250318.zip
44d36a543744d16bda0b9d7ac82ff1f3 *06_Raw/2025/lidar/L3_20250319.zip
00b1e39587b550df90dba4fb573f7f0e *06_Raw/2025/lidar/L4_20250319.zip
b4ffec0b2d905240938d869fb929da7a *03_Orthoimage/2022/PB_2022_ORTHO_C2_r1.tif
0f6f8372d74a2bcf256a9eeb966e508f *01_Control/2017_Miller_control_report.pdf
14068a42d4c647a918e251bd15ef211d *01_Control/2025_Miller_control_report.pdf
c238f2e148bf896c2574c322cb567c26 *01_Control/PBB1_2021_ITRF2014_DO_NOT_HOLD.txt
573baac2a355b43f83d2640282ef7290 *01_Control/PBB1_2025_NAD83-2011_USE_THIS.txt
1768bc4860d75e1de68c2bc08155a964 *08_Reports/PB_Annual_Summary_2017.pdf
ccd155ee5c6e9ee453dcaab2958b3deb *08_Reports/PB_Annual_Summary_2018.pdf
d03de6e30b2673d4555ba6ff7e6b48b7 *08_Reports/PB_Annual_Summary_2019.pdf
7ca5a7a7725f0930546f463f04212696 *08_Reports/PB_Annual_Summary_2020.pdf
34d08d6051f07b87dc6b5b53ae233b44 *08_Reports/PB_Annual_Summary_2021.pdf
f459a9f384d9ecf4fcf21f9620f04cf6 *08_Reports/PB_Annual_Summary_2022.pdf
92c0a8aea4d61ce1d230685c5e99671a *08_Reports/PB_Annual_Summary_2023.pdf
9a7436812755e662bfc87646e0ba6cec *08_Reports/PB_Annual_Summary_2024.pdf
dc695275d72c4e3f94f1ee84d7fc4f6d *05_Vegetation/ndvi_run_log.txt
f8539aa4f55a27313ac9027dc996336d *05_Vegetation/PB_2017_NDVI_r2.tif
b3d639d711dec978532a000b86c55226 *05_Vegetation/PB_2018_NDVI_r2.tif
3d7c1c1d7bebd6c38746fd9482093a65 *05_Vegetation/PB_2019_NDVI_r1.tif
2614203a6c20e2ca3a088a97fa83f675 *05_Vegetation/PB_2020_NDVI_r1.tif
709b7ef2692eb157d37a97f74b9fed1b *05_Vegetation/PB_2021_NDVI_r1.tif
06363136ad07e51fd019dd9fb9f69e5e *05_Vegetation/PB_2022_NDVI_r1.tif
db16cf1becf5aa0894a1ed24b17d7fb4 *05_Vegetation/PB_2023_NDVI_r1.tif
92b180f0907f59bc3a9aa747fea6e25b *05_Vegetation/PB_2024_NDVI_r1.tif
527146854292f1aa09e4c6de64839e95 *05_Vegetation/PB_2025_NDVI_r1.tif
7d9a95abe1dc46a15c1b983541506619 *05_Vegetation/roi_upland.dbf
003dc1c4b76d6c16d546681d01335387 *05_Vegetation/roi_upland.prj
95771f4f7ed082528d636bceb8173909 *05_Vegetation/roi_upland.shp
f2bb299beee96ec98e6fee9cf83e5d12 *05_Vegetation/roi_upland.shx
a355411a6fd19eeacdb7fd39923ce19a *05_Vegetation/Source_scenes/gee_export_S2SR_20240412_PB.tif
b60f865a1c8d593be9ca0d758db39bad *05_Vegetation/Source_scenes/S2A_MSIL2A_20170409T160901_N0500_R097_T17RLL_20231018T041122.zip
d4edce91bb279701cebeb9c5e7d3fbad *05_Vegetation/Source_scenes/S2A_MSIL2A_20180404T160901_N0500_R097_T17RLL_20230827T191542.zip
634a76bb11247a27ef4574cc103eaccf *05_Vegetation/Source_scenes/S2A_MSIL2A_20190409T160911_N0211_R097_T17RLL_20190409T203318.zip
6505f6fa3c9662d26fd93aaf0fb374d5 *05_Vegetation/Source_scenes/S2A_MSIL2A_20200403T160901_N0214_R097_T17RLL_20200403T202457.zip
362f773db74bd0f12c417d45a0a83c94 *05_Vegetation/Source_scenes/S2A_MSIL2A_20210408T160901_N0300_R097_T17RLL_20210408T205031.zip
b3a7aaf613eced7ab86c7c8c60875378 *05_Vegetation/Source_scenes/S2A_MSIL2A_20220413T160911_N0400_R097_T17RLL_20220413T231806.zip
f057056cd1d54a52bebe2f5a06150445 *05_Vegetation/Source_scenes/S2A_MSIL2A_20230408T160901_N0509_R097_T17RLL_20230408T220355.zip
10545e68526b7569f621c266639cd797 *05_Vegetation/Source_scenes/S2B_MSIL2A_20250412T160849_N0511_R097_T17RLL_20250412T211740.zip
9edf0672b8c44c193c00643b086ff81f *02_Elevation/2023/PB_2023_LAS_A4_r1.laz
7b892942dee80776a5c49ea7fa49c7a5 *07_Metadata/PB-2017-EL.xml
5b2f29f2f0d4e16c963d47a70dd55909 *07_Metadata/PB-2018-EL.xml
ef95a7820888de34afbeb40a28474ef6 *07_Metadata/PB-2019-EL.xml
667d6f97d12906d09523cf367a87369b *07_Metadata/PB-2020-EL.xml
8322a528784dd8b6c305f3160da9ad35 *07_Metadata/PB-2021-EL.xml
e0a1bd02f963c1f6fa84078d6bf41a8d *07_Metadata/PB-2022-EL.xml
c4f52cd1018e2eec326a1f07584da843 *07_Metadata/PB-2023-EL.xml
a1e5f44128f33d32cf7a6df08fb0c4bc *07_Metadata/PB-2024-EL.xml
12231532aa0a57b9a7c2b31ca0503643 *07_Metadata/PB-2025-EL.xml
4b8b355b95978bdf9547dca655861f68 *07_Metadata/PB-2017-OR.xml
550a71fad26024eb42cda5bfc7352a8d *07_Metadata/PB-2018-OR.xml
388a1d38541b9c076dbe0b66c21767aa *07_Metadata/PB-2019-OR.xml
39e9cf8e9d068f8ea4a20a3a7571e8c8 *07_Metadata/PB-2020-OR.xml
a4684b509367888a5aef84af4b506438 *07_Metadata/PB-2021-OR.xml
4018fc94a61714bdcfba33a0b7ed3530 *07_Metadata/PB-2022-OR.xml
a93e820a82bb39d6509b7d18e6322a51 *07_Metadata/PB-2023-OR.xml
4c9129b57a580e8f3b8c25ef36997605 *07_Metadata/PB-2024-OR.xml
bee62da2a716311ade14061322b51304 *07_Metadata/PB-2025-OR.xml
2a384f077ea1f49c862feb1d68e6b035 *07_Metadata/PB-2017-CT.xml
a23c01d0e76e5655f5a880fa15cf334f *07_Metadata/PB-2021-CT.xml
f44528193a0056a1a2675d945b4b5b5f *07_Metadata/PB-2025-CT.xml
4a7797cd2e5201c5711de2ee3d2ab155 *07_Metadata/PB-DIFF-2020-2021.xml
e80a8cd8c1622d066c01b9e385636823 *07_Metadata/PB-DIFF-2021-2022.xml
3ac6e02108ca0b15fc5957ce034df675 *07_Metadata/PB-DIFF-2024-2025.xml
92ea72ae87f2943ad6a6996a9516ae39 *07_Metadata/PB-2022-WL.xml
1d4dda7f9ab51fe2c0dbf2b5da9fc1fa *07_Metadata/PB-2017-VI.xml
ebd5f1587a5135818d24a2869f6f2195 *07_Metadata/PB-2018-VI.xml
d4fc0ef6516d99c8e2a42bc8ba9214f9 *07_Metadata/PB-2019-VI.xml
d7311b8d7e98adeb15360f99fb6f2f06 *07_Metadata/PB-2020-VI.xml
db012870753ba4e0266b349efdfd46f5 *07_Metadata/PB-2021-VI.xml
2380fc79c5e1e99758a2a12e7d8eff39 *07_Metadata/PB-2022-VI.xml
4ba79f4ad0a2a9a03b658a65c2a12165 *07_Metadata/PB-2023-VI.xml
cde8f94246779718edcd4ffbc1ec0085 *07_Metadata/PB-2024-VI.xml
7d9ea451402466a234623cedc517cc1b *07_Metadata/PB-2025-VI.xml
4f70b0066661e31d8cb0996f9d23ca86 *07_Metadata/PB-S2-SCENES.xml
61c2a1afa2c1d871664a2f8e0fe189f3 *07_Metadata/PB-CONTROL.xml
efd6cab5a3240f0c5a630dac24e0c270 *07_Metadata/PB-2018-RW.xml
d7e9b9e4e202ba890e2c86655517b828 *07_Metadata/PB-2019-RW.xml
37cdf9adb5eae218ae0b24e3d6a3fa44 *07_Metadata/PB-2020-RW.xml
7f0186cf178a614573ec0a94c77df29d *07_Metadata/PB-2021-RW.xml
e22cd192375907c7b40b0dfe65b0ce67 *07_Metadata/PB-2022-RW.xml
a7221cf31075578b92a6f4f2dcc68d7d *07_Metadata/PB-2023-RW.xml
72f42d4ffd4aa029abc199ec022853a2 *07_Metadata/PB-2024-RW.xml
57fbb47fa8dbd658d626f02aa0e5584d *07_Metadata/PB-2025-RW.xml
```

## PB\_Load\_list.csv

[Open the file](output/PB_Load_list.csv) · CSV table, 77 KB

| source | destination | bytes | md5 | note |
|---|---|---|---|---|
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours/PickettBr\_contours\_2ft.dbf | 04\_Derived/PB\_2017\_CONTOUR\_r1.dbf | 3252628 | cd33c1f2a11e8acc827d57573003acc6 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours/PickettBr\_contours\_2ft.prj | 04\_Derived/PB\_2017\_CONTOUR\_r1.prj | 1040 | bc0fcff86f8d684c7bb521ce025adf30 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours/PickettBr\_contours\_2ft.shp | 04\_Derived/PB\_2017\_CONTOUR\_r1.shp | 54019042 | d1df66b8acce05f3497b349a992b4af2 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Contours/PickettBr\_contours\_2ft.shx | 04\_Derived/PB\_2017\_CONTOUR\_r1.shx | 365289 | 1c9902b750e37d4b5b6fa5e47673be8d |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_A1.tif | 02\_Elevation/2017/PB\_2017\_DEM\_A1\_r1.tif | 24021462 | 1335065ce684493d877f176eef1cae8e |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_A2.tif | 02\_Elevation/2017/PB\_2017\_DEM\_A2\_r1.tif | 23612567 | 5f581a97ea7668a02503ea050e96aae0 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_A3.tif | 02\_Elevation/2017/PB\_2017\_DEM\_A3\_r1.tif | 27739753 | 5e99b54c3dff544f9e32e415d4ab46ee |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_A4.tif | 02\_Elevation/2017/PB\_2017\_DEM\_A4\_r1.tif | 25810935 | 59401f7e38fd2d374a857ec18be1c70b |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_B1.tif | 02\_Elevation/2017/PB\_2017\_DEM\_B1\_r1.tif | 24076214 | f3c57f444e5f910e110dbf4da5f1019a |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_B2.tif | 02\_Elevation/2017/PB\_2017\_DEM\_B2\_r1.tif | 28155967 | 916b0df7950bf249e875c87897685e9c |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_B3.tif | 02\_Elevation/2017/PB\_2017\_DEM\_B3\_r1.tif | 26375498 | fa27f998e548ac51e2076cbd0270d336 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_B4.tif | 02\_Elevation/2017/PB\_2017\_DEM\_B4\_r1.tif | 26595352 | 59862a0838ad1f1eb6aacce87befdcdb |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_C1.tif | 02\_Elevation/2017/PB\_2017\_DEM\_C1\_r1.tif | 23356963 | 56173e4c5f81c9d8069978899e114d4b |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_C2.tif | 02\_Elevation/2017/PB\_2017\_DEM\_C2\_r1.tif | 27881488 | 8dd48365086623f0044efbcc48103e89 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_C3.tif | 02\_Elevation/2017/PB\_2017\_DEM\_C3\_r1.tif | 27496479 | 81f40a05682f87a596a147e6e8bba6dc |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/DEM/PickettBr\_DEM\_C4.tif | 02\_Elevation/2017/PB\_2017\_DEM\_C4\_r1.tif | 24932276 | ee959902d37cd39e89c11ffecd38313b |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_A1.laz | 02\_Elevation/2017/PB\_2017\_LAS\_A1\_r1.laz | 385843900 | 5d08f301e8ba32f4b79f98b5b808b4d3 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_A2.laz | 02\_Elevation/2017/PB\_2017\_LAS\_A2\_r1.laz | 333848154 | f0bbc21cf016db2a9eabe5137715ee1c |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_A3.laz | 02\_Elevation/2017/PB\_2017\_LAS\_A3\_r1.laz | 387868944 | bc482d570bd602df147514a21d82893e |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_A4.laz | 02\_Elevation/2017/PB\_2017\_LAS\_A4\_r1.laz | 342057855 | 643c4fdf16d99c29e0ef59ff416d8d4f |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_B1.laz | 02\_Elevation/2017/PB\_2017\_LAS\_B1\_r1.laz | 365002730 | c5c804c5f016e22462715f6323703470 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_B2.laz | 02\_Elevation/2017/PB\_2017\_LAS\_B2\_r1.laz | 337347398 | 5c8f3f28f54c4e305f2376b89baa4865 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_B3.laz | 02\_Elevation/2017/PB\_2017\_LAS\_B3\_r1.laz | 371288722 | 2f913038743ad6480b83087f6d6d58c7 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_B4.laz | 02\_Elevation/2017/PB\_2017\_LAS\_B4\_r1.laz | 317009905 | 110787b5d524f0c1290aa54a282bd318 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_C1.laz | 02\_Elevation/2017/PB\_2017\_LAS\_C1\_r1.laz | 319250527 | ecacc639e379fb3afeed6cc12ee77e6e |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_C2.laz | 02\_Elevation/2017/PB\_2017\_LAS\_C2\_r1.laz | 359754576 | 9b817775a1c0ba54111ec780b6563336 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_C3.laz | 02\_Elevation/2017/PB\_2017\_LAS\_C3\_r1.laz | 387074413 | b6c0a2e8b0cdfdfa84d14e7887b269de |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Lidar/LAZ/PickettBr\_LAS\_C4.laz | 02\_Elevation/2017/PB\_2017\_LAS\_C4\_r1.laz | 403003924 | 373be61e51c99b606600d742dc136934 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_A1.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_A1\_r1.tif | 469447002 | 39f29cfa77eff863d097428c255da921 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_A2.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_A2\_r1.tif | 560855685 | 27ce2bd71d826e7237b226281379222c |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_A3.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_A3\_r1.tif | 555140269 | 9b7a857d868b11a4cffb1bdd53303f99 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_A4.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_A4\_r1.tif | 579061352 | f2e19dcd13101f154e03fab4db082c1b |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_B1.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_B1\_r1.tif | 513106628 | 34c8fffefef2622fe82dd78a0763ec17 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_B2.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_B2\_r1.tif | 572382346 | 5da7e99e27fd1e7978a83a5b4eeb2a0e |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_B3.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_B3\_r1.tif | 501456941 | 816ef78480f038120bcd82a7aa7cc10e |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_B4.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_B4\_r1.tif | 464638800 | 472e8b09dac5e693f3bfcaadbc7a778b |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_C1.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_C1\_r1.tif | 553917486 | 81c2557c166fd86be1b80896756ef637 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_C2.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_C2\_r1.tif | 551333029 | 2e006d92f1432c5c0f867da7136ebb24 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_C3.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_C3\_r1.tif | 533178143 | bb97fec65f7813141f24421caca98f53 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Deliverables/Ortho/PickettBr\_ORTHO\_C4.tif | 03\_Orthoimage/2017/PB\_2017\_ORTHO\_C4\_r1.tif | 484951550 | 64dae576f2c76852fc1a5ad7aaf64b37 |   |
| /srv/projects/LR-1704\_PickettBranch/2017/Raw/README\_raw\_held\_by\_flight\_subconsultant.txt | 06\_Raw/2017/README\_raw\_held\_by\_flight\_subconsultant.txt | 612 | 79c996e864afcbfaae4f2af8c296b8e3 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_A1.tif | 02\_Elevation/2018/PB\_2018\_DEM\_A1\_r1.tif | 27223465 | 65c411aeda5b700e5212a37eb1738376 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_A2.tif | 02\_Elevation/2018/PB\_2018\_DEM\_A2\_r1.tif | 28565389 | 9e306391d726e19a88c505696dd31ba6 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_A3.tif | 02\_Elevation/2018/PB\_2018\_DEM\_A3\_r1.tif | 26769152 | 5901ec0ae875898d8afb0334c9e5ac6b |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_A4.tif | 02\_Elevation/2018/PB\_2018\_DEM\_A4\_r1.tif | 27105162 | 1a44d5fda082e003f5fb6333be4712fa |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_B1.tif | 02\_Elevation/2018/PB\_2018\_DEM\_B1\_r1.tif | 26173779 | 8eef209e845df7f613910af430258744 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_B2.tif | 02\_Elevation/2018/PB\_2018\_DEM\_B2\_r1.tif | 27376956 | 1527057b8c0fdc1aa5f34f19885ee7df |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_B3.tif | 02\_Elevation/2018/PB\_2018\_DEM\_B3\_r1.tif | 23628854 | dea64a27669ff25a466378244d037260 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_B4.tif | 02\_Elevation/2018/PB\_2018\_DEM\_B4\_r1.tif | 28016882 | ad96ab60efaab302057a729211667a9e |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_C1.tif | 02\_Elevation/2018/PB\_2018\_DEM\_C1\_r1.tif | 27837370 | 42dfcf773be8c564d2cf9afb5f27b887 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_C2.tif | 02\_Elevation/2018/PB\_2018\_DEM\_C2\_r1.tif | 28926108 | 9d664134020e5a719c0cbc0c96b93637 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_C3.tif | 02\_Elevation/2018/PB\_2018\_DEM\_C3\_r1.tif | 27111100 | 78f3b888278ec7ec6a39aafcfb839aea |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_DEM\_C4.tif | 02\_Elevation/2018/PB\_2018\_DEM\_C4\_r1.tif | 26774517 | a9618c0d764913dbaf0d8cf7733b4467 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_A1.laz | 02\_Elevation/2018/PB\_2018\_LAS\_A1\_r1.laz | 442641418 | b80e771800b403cf7b206027f977c125 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_A2.laz | 02\_Elevation/2018/PB\_2018\_LAS\_A2\_r1.laz | 417790484 | e8e8f4896e610dc767d88e56f4b725e4 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_A3.laz | 02\_Elevation/2018/PB\_2018\_LAS\_A3\_r1.laz | 446986230 | 14c66225a8afbb6f695de9b4d37e5e53 |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_A4.laz | 02\_Elevation/2018/PB\_2018\_LAS\_A4\_r1.laz | 422461739 | ae03c782e0bb3adaafe35bd99245795e |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_B1.laz | 02\_Elevation/2018/PB\_2018\_LAS\_B1\_r1.laz | 423477297 | 32af575967a8b5f8d5a284b82a23d48f |   |
| /srv/projects/LR-1704\_PickettBranch/2018/DEM/PB2018\_LAS\_B2.laz | 02\_Elevation/2018/PB\_2018\_LAS\_B2\_r1.laz | 457147623 | 9092e2c0a2c9fc3a8f38d752b89846e8 |   |

… (450 more rows in the original file)

## PB\_Metadata\_FGDC.zip

[Open the file](output/PB_Metadata_FGDC.zip) · ZIP archive, 131 KB

```
PB-2017-EL.xml  (12,459 bytes)
PB-2018-EL.xml  (12,465 bytes)
PB-2019-EL.xml  (13,071 bytes)
PB-2020-EL.xml  (13,062 bytes)
PB-2021-EL.xml  (13,019 bytes)
PB-2022-EL.xml  (12,855 bytes)
PB-2023-EL.xml  (13,294 bytes)
PB-2024-EL.xml  (13,178 bytes)
PB-2025-EL.xml  (12,521 bytes)
PB-2017-OR.xml  (9,211 bytes)
PB-2018-OR.xml  (9,281 bytes)
PB-2019-OR.xml  (9,371 bytes)
PB-2020-OR.xml  (9,371 bytes)
PB-2021-OR.xml  (9,620 bytes)
PB-2022-OR.xml  (9,844 bytes)
PB-2023-OR.xml  (9,667 bytes)
PB-2024-OR.xml  (9,514 bytes)
PB-2025-OR.xml  (9,282 bytes)
PB-2017-CT.xml  (8,088 bytes)
PB-2021-CT.xml  (8,777 bytes)
PB-2025-CT.xml  (8,143 bytes)
PB-DIFF-2020-2021.xml  (8,496 bytes)
PB-DIFF-2021-2022.xml  (8,490 bytes)
PB-DIFF-2024-2025.xml  (8,388 bytes)
PB-2022-WL.xml  (8,848 bytes)
PB-2017-VI.xml  (8,834 bytes)
PB-2018-VI.xml  (8,834 bytes)
PB-2019-VI.xml  (8,114 bytes)
PB-2020-VI.xml  (8,114 bytes)
PB-2021-VI.xml  (8,114 bytes)
PB-2022-VI.xml  (8,833 bytes)
PB-2023-VI.xml  (8,833 bytes)
PB-2024-VI.xml  (8,290 bytes)
PB-2025-VI.xml  (8,833 bytes)
PB-S2-SCENES.xml  (6,724 bytes)
PB-CONTROL.xml  (7,638 bytes)
PB-2018-RW.xml  (5,483 bytes)
PB-2019-RW.xml  (5,569 bytes)
PB-2020-RW.xml  (5,668 bytes)
PB-2021-RW.xml  (5,909 bytes)
PB-2022-RW.xml  (5,909 bytes)
PB-2023-RW.xml  (5,909 bytes)
PB-2024-RW.xml  (5,909 bytes)
PB-2025-RW.xml  (5,710 bytes)
```

## PB\_Turnover\_letter.docx

[Open the file](output/PB_Turnover_letter.docx) · Word document, 131 KB

**Limestone Ridge Aerial Monitoring, Inc.**

Tampa, Florida

April 2026

Diane Kelley, Pickett Branch Reclamation Trust

**Agreement LR-1704: data turnover, and two corrections to what we told you**

Dear Diane,

Two findings we gave the Trust were wrong, and both were our mistakes.

**CSA-2 did not drop 5.25 ft in its first season with the drains. It dropped about 0.29 ft.** The rest came from a wrong position for our base station. Of the 750 acre-feet of storage in the Trust's 2021 report to the Department, only about 41 is real. That report needs correcting, and this letter is our written notice under section 11.1 of the Agreement.

**The upland vegetation has not declined.** Its index has risen every year since 2017. The low figures we reported for 2017, 2018, 2022, 2023 and 2025 came from a step missing in our processing. Our draft 2025 summary recommended the \$186,000 replanting because of the 2025 drop. We withdraw that recommendation, and we ask the Board not to rely on that draft on May 12.

##### The numbers we stand behind

| **Year** | **CSA-2 as reported, ft** | **CSA-2 corrected, ft** | **Change since last good survey, ft** | **Change since 2017, ft** | **Vegetation as reported** | **Vegetation corrected** |
|----------|---------------------------|-------------------------|---------------------------------------|---------------------------|----------------------------|--------------------------|
| **2017** | 128.40                    | **128.50**              |                                       | 0.00                      | 0.255                      | **0.419**                |
| **2018** | 131.77                    | **No figure**           |                                       |                           | 0.280                      | **0.456**                |
| **2019** | 127.45                    | **127.55**              | −0.95 (2 years)                       | −0.95                     | 0.504                      | **0.504**                |
| **2020** | 127.05                    | **127.15**              | −0.40                                 | −1.35                     | 0.532                      | **0.532**                |
| **2021** | 121.80                    | **126.86**              | −0.29                                 | −1.64                     | 0.559                      | **0.559**                |
| **2022** | 121.56                    | **126.62**              | −0.24                                 | −1.88                     | 0.364                      | **0.581**                |
| **2023** | 126.42                    | **126.42**              | −0.20                                 | −2.08                     | 0.373                      | **0.594**                |
| **2024** | 121.22                    | **126.28**              | −0.14                                 | −2.22                     | 0.602                      | **0.602**                |
| **2025** | 126.16                    | **126.16**              | −0.12                                 | −2.34                     | 0.388                      | **0.613**                |

*CSA-2 figures are the average surface height (NAVD88, GEOID18). Vegetation is the satellite index NDVI, averaged over the 211 planted acres each April.*

(picture: Two line charts, 2017 to 2025. CSA-2 surface: the reported line jumps by about five feet several times, the corrected line falls smoothly from 128.50 to 126.16 ft. Vegetation index: the reported line rises and falls, the corrected line rises every year from 0.419 to 0.613.)

**Settlement.** CSA-2 has settled 2.34 ft in eight years, about 335 acre-feet, and it settles more slowly each year. There is no sudden drop after the drains went in. Whether the drains are working is a question for the Trust's geotechnical engineer, using the corrected curve. Checks at the survey marks put each year within about 0.1 ft, so trust the trend more than any one year's change. The clay floor itself has never been checked by ground survey, and plants on it may hold the heights a little high. 2018 has no figure because that survey was made from photographs and shows the top of the willow and cattail. The rise we reported that year was plants, not swelling clay. For the dams we have one surveyed mark, on the CSA-2 crest. It went down 0.41 ft from 2017 to 2025.

**Vegetation.** Differences of 0.01 from one year to the next mean little. The rise from 0.42 to 0.61 is real. The index shows how green the land is on average. It does not show which plants are there, and it could hide a weak patch. If anyone is worried about blocks 2, 4 and 5, walk them before the vote.

##### For Nicholas: which surfaces you can use

Only 2025 loads exactly as it is. Two more need a small height change, five need correcting, and 2018 has to be left out.

| **Survey**     | **Can you use it?**            | **Add to easting** | **Add to northing** | **Add to height**  |
|----------------|--------------------------------|--------------------|---------------------|--------------------|
| **2025**       | Yes, as it is                  | 0                  | 0                   | 0                  |
| **2017, 2020** | Yes, with the height change    | 0                  | 0                   | +0.10 ft           |
| **2019**       | After correction               | −1.26 ft           | −2.50 ft            | +0.10 ft           |
| **2021, 2022** | After correction               | +0.632 m           | −0.642 m            | +1.543 m           |
| **2023**       | After correction               | +0.632 m           | −0.642 m            | 0 (already raised) |
| **2024**       | After correction               | +2.09 ft           | −2.09 ft            | +5.06 ft           |
| **2018**       | No. It is not a ground surface |                    |                     |                    |

- Correct each file in its own units before you load it. The headers of 2019 and 2021 to 2024 are wrong, so converting on the fly will carry the errors in without any warning. The 2018 and 2021 to 2023 heights are in metres.

- 2021, 2022 and 2024 agree with each other because they share one mistake. 2023 and 2025 have the right heights. Ignore our earlier notes calling those two doubtful.

- The dams need the sideways move as well as the height. On a 3-to-1 slope, 3 ft out of position looks like up to 1 ft of settlement or rise.

- The 0.10 ft brings the older surveys onto the geoid model the later ones use. Leave it out if your software already does this.

- Remake the 2020 to 2021 and 2024 to 2025 change grids. The 2021 contours need the 2021 correction, and they carry no coordinate system: it is UTM 17N, metres. The 2021 to 2023 aerial photos need the sideways move only.

- For vegetation, 2019, 2020, 2021 and 2024 are good. Remake 2017, 2018, 2022, 2023 and 2025 from the scenes on the drive. The formula is in the catalogue.

- We corrected the averages above by arithmetic. Work them out again from the corrected surfaces before you publish.

##### The drive, and our copies

The load is 891 GB: every current dataset, all the raw lidar and GNSS we hold, and the 2018 and 2019 photographs. We picked 2018 because the photographs are the only record of that survey, and 2019 because our duty to keep them runs out first, this July. The other six years (742 GB) do not fit. We keep them until at least 2027, and they would fill most of a second 1 TB drive. The satellite images behind the wetland map stay here because our licence does not let us pass them on. The 2017 raw data is with that year's flight contractor. One lidar file, 2023 tile A4, is damaged on our server. It is outside CSA-2. We expect a good copy on the download portal or among your own downloads but have not checked. Failing that, it has to be made again from the raw data.

We cannot wipe everything once the drive is copied. Section 9.1 has us keep raw data and processing records for seven years after acceptance, and only a signed amendment can shorten that. It costs the Trust nothing: the monthly charge is for the portal, and it stops on April 30. We will remove the delivered files when you confirm in writing that the drive matches the checksum list.

##### What we need from the Trust

1.  Correct the 5.25 ft and 750 acre-feet in the 2021 report to the Department.

2.  Accept the 2025 surface and contours, which we wrongly asked you to hold, and return the 2024 to 2025 change grid.

3.  Look for PB_2023_LAS_A4.laz in your downloads from June 2023, before the portal closes on April 30.

4.  Check the drive against the checksum list and confirm in writing.

Sincerely,

Delia Hart

Limestone Ridge Aerial Monitoring, Inc.
