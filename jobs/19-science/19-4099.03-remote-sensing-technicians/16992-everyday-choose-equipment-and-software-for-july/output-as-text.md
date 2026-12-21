# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RSS-F-12\_July\_2026.xlsx

[Open the file](output/RSS-F-12_July_2026.xlsx) · Excel workbook, 18 KB

**Sheet: 1 Selection**

| Equipment and Software Selection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Northern Lakes &amp; Pacific Railway, Remote Sensing Services. Form RSS-F-12, rev. 3. Procedure RSS-P-04. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | July 2026 |   | Work order | WO-58213 |   | Prepared by |   |   | Date |   |   |   |   |   |
| Request no. | Job | Date(s) | Product | Image or data type | Required resolution, density or accuracy | Governing value | Platform (ID) | Sensor and lens (ID) | Source (ours / rent / buy) | Flight software (ID) | Processing software (ID) | Analysis and delivery software (ID) | Files delivered | Why this one, and what was ruled out |
| RQ-26-041 | Pellet pile inventory, Two Harbors yard | Tue 06/30/26 | Yard surface, volume of each of 14 piles (cu yd), color orthophoto | Natural-color photos, straight down | Surface 0.10 ft RMSEz or better; orthophoto 1 in. (2.54 cm) pixels | 1.52 cm GSD (0.10 ft ÷ 2.0). Plan at 1.37 cm or finer | DJI Matrice 350 RTK (UA-03) | Zenmuse P1 (SN-01) with 35 mm lens (SN-01B) | Ours | DJI Pilot 2 (SW-01) | Agisoft Metashape Pro (SW-04); Trimble Business Center (SW-13) for control | Civil 3D (SW-10) for surface and volumes; Metashape (SW-04) for orthophoto | LandXML surface; volume table .xlsx; orthophoto GeoTIFF | Fine enough for 0.10 ft heights, and covers the yard in two flights. Ruled out: Wingtra (cannot fly slowly enough for sharp photos at this pixel size), 24 mm lens (flies lower, more lines), Mavic 3E (on loan), Pix4Dmapper (license ends 06/30/26). |
| RQ-26-043 | Carlton Bluff slide, ground under the trees | Wed 07/22/26 | Bare-earth ground model on 2 ft grid, 1 ft contours, classified point cloud | Lidar point cloud | 8 ground points per sq m under the trees; 0.33 ft RMSEz on open ground | 200 pulses per sq m (8 ÷ 4% reaching the ground, leaf on) | DJI Matrice 350 RTK (UA-03) | Zenmuse L2 lidar (SN-04), built-in optics | Ours | DJI Pilot 2 (SW-01), terrain following | DJI Terra Pro (SW-06), then LP360 Drone (SW-07); Trimble Business Center (SW-13) for control | LP360 (SW-07) for ground model and contours; Civil 3D (SW-10) for .dwg | LAS 1.4, ground classified; ground model GeoTIFF; contours and surface in Civil 3D .dwg | Lidar gets some pulses through gaps in the leaves; photos only show the treetops in July. Ours gives about 11 ground points per sq m, so no rental. Ruled out: any photo camera, our older RIEGL lidar (only fits the grounded M600), long-range rental lidar (not needed). |
| RQ-26-044 | Bridge 31.7 close-up imagery | Tue 07/14/26 and Wed 07/15/26 | Photos of every listed outside face; 3D photo mesh | Natural-color close-up photos, facing the steel | 1 mm per pixel or finer on the steel | 1.0 mm GSD. Plan at 0.9 mm or finer, at least 8 m from the steel | DJI Matrice 350 RTK (UA-05) | Zenmuse P1 (SN-01) with 50 mm lens (rental R-1104) | Camera ours; lens rent | UgCS Pro (SW-02) | iTwin Capture Modeler (SW-08) | iTwin Capture Modeler (SW-08) for the .3mx | Full-size geotagged JPG; mesh .3mx | The drone must stay 8 m or more from the steel. The 50 mm lens gives 0.9 mm from 10.2 m. Ruled out: our 35 mm (1.01 mm at 8 m, just misses) and 24 mm (1.47 mm) lenses; Metashape (cannot write .3mx). |
| RQ-26-046 | Hay Creek wetland, year 3 vegetation | Tue 07/28/26; backup Wed 07/29/26 | Five-band reflectance mosaic, NDVI, NDRE, plant class map with acres | Multispectral, 5 bands, with panel and light sensor | 4 in. (10.2 cm) pixels or smaller in all five bands; calibrated reflectance | 10.2 cm GSD. Plan at 9.1 cm or finer; the 120 m height limit makes it 7.5 cm | DJI Matrice 350 RTK (UA-03) | MicaSense RedEdge-P, 5.5 mm (SN-06), with DLS 2 light sensor (SG-11) | Ours | DJI Pilot 2 (SW-01) | Agisoft Metashape Pro (SW-04) | ArcGIS Pro with Image Analyst (SW-11) | GeoTIFF rasters (bands, NDVI, NDRE); class polygons in file geodatabase | Has the same five bands as your year 1 and 2 maps, calibrated to real reflectance, with 3 in. pixels. Ruled out: Parrot Sequoia (retired, no blue band), P1 (color only), satellite (pixels too coarse), ENVI and Pix4Dmapper (licenses expired). |
| RQ-26-047 | Car shop roof, wet insulation | Night of Wed 07/08/26; backup night of Thu 07/09/26 | Temperature mosaic of the whole roof (deg C); suspect wet areas with sq ft | Thermal, radiometric (temperature in every pixel) | 3 in. (7.6 cm) pixels on the roof; NETD 50 mK or better | 7.62 cm GSD at the lowest roof. Plan at 6.86 cm or finer | DJI Matrice 350 RTK (UA-05) | Zenmuse H20T, 13.5 mm thermal (rental R-1210) | Rent | DJI Pilot 2 (SW-01) | DJI Thermal Analysis Tool (SW-09), then Metashape Pro (SW-04) | ArcGIS Pro (SW-11) to outline wet areas; Civil 3D (SW-10) for .dwg | 32-bit temperature GeoTIFF; outlines in .dwg over the roof plan | Lowest-cost camera that records a temperature in every pixel; one flight covers the roof. Ours is the same model but at repair until the week of 07/27. Ruled out: R-1220 (video only, no temperatures), H30T (does the job, but \$1,150 against \$640). |
| RQ-26-049 | Beaver pond watch, Arrowhead Sub | One image in each window: 07/08 to 07/22, 08/08 to 08/22, 09/08 to 09/22/26 | Open-water map each month; list of new or growing ponds by milepost | Satellite image, surface reflectance | Ponds of 0.25 acre; green and near infrared; 10% cloud or less; \$3,000 for the season | 6.4 m pixel or finer (pond = 31.8 m square, ÷ 5) | Satellite, daily constellation (S-30) | 3.0 m pixels; green and near-infrared bands used | Buy | n/a, not flown | None needed; arrives as surface reflectance | ArcGIS Pro (SW-11) | Pond polygons, shapefile, with acres and date | A 0.25 acre pond is about 10 pixels wide, and the season costs \$1,790. Ruled out: free 10 m imagery and 20 m radar (too coarse), 1.5 m tasked imagery (\$7,161, over budget), our own aircraft (96 miles is too long). |

**Sheet: 2 Flight settings**

| Flight Settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Northern Lakes &amp; Pacific Railway, Remote Sensing Services. Form RSS-F-12, rev. 3. Procedure RSS-P-04. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | July 2026 |   | Work order | WO-58213 |   | Prepared by |   |   | Date |   |   |   |   |   |   |
| Request no. | Planned GSD (cm) | Lidar: pulses / ground points per sq m | Height above lowest surface, or standoff (m) | Height above ground (ft) | Front / side overlap (%) | Line spacing (m) | Exposure spacing (m) | Speed (m/s) | Exposure interval (s) | Line length (km) | Flying time (min) | Flights | Photos (approx.) | Launch points | Control and checks |
| RQ-26-041 | 1.3703 | n/a | 109 | 357.611 | 80 / 70 | 28 | 12.4 | 6.8 | 1.8235 | 14.1279 | 34.6271 | 2 | 1140 | 1 | RTK. 5 control + 4 check targets; the 4 yard monuments can serve as control. |
| RQ-26-043 | n/a | 268 / 10.7 | 80 | 262.467 | 50 side | 56 | n/a | 8 | n/a | 7.895 | 16.4479 | 2 | n/a | 2 | RTK base on monument MP 17.5 or MP 18.4. 5 open-ground check shots. |
| RQ-26-044 | 0.0898 | n/a | 10.2 | n/a, standoff from face | 80 / 60 | 2.94 | 0.98 | Hover | 3 s per photo | 1.9674 | 100.5 | 4 | 2010 | 1 | RTK only. No survey control requested. |
| RQ-26-046 | 7.5273 | n/a | 120 | 393.701 | 80 / 75 | 27.4 | 16.3 | 10 | 1.63 | 23.779 | 39.6316 | 2 | 1460 | 1 | RTK. 4 targets on the berm. Panel shots before and after every flight; DLS 2 on. |
| RQ-26-047 | 6.8444 | n/a | 77 | 280.625 | 80 / 70 | 11.8 | 6.3 | 2.8 | 2.25 | 2.8068 | 16.707 | 1 | 450 | 1 | RTK. 4 thermal targets. Fit to the CAD roof plan at parapet corners. |
| RQ-26-049 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| Height, spacing and speed are rounded to values the crew can key in. GSD, height in feet, interval, line length, time, flights and photos calculate from them by RSS-P-04 rev. 6. Flying time excludes climb and transit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 3 Kit and orders**

| Kit List, Rentals and Orders |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Northern Lakes &amp; Pacific Railway, Remote Sensing Services. Form RSS-F-12, rev. 3. Procedure RSS-P-04. |   |   |   |   |   |   |   |   |   |
| Block | July 2026 |   | Work order | WO-58213 |   | Prepared by |   |   | Date |
| A. Kit to load, by job |   | Jobs are in flying order. Out = day it goes on the job; Back = last booked day, backup included. Yellow lines are rentals and show North Shore pickup and return dates. |   |   |   |   |   |   |   |
| Request no. | Item ID | Item | Qty | Out | Back | Notes |   |   |   |
| RQ-26-041 | Pellet piles, Two Harbors. Flies Tue 06/30/26 |   |   |   |   |   |   |   |   |
| RQ-26-041 | UA-03 | DJI Matrice 350 RTK | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SN-01 | Zenmuse P1, body | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SN-01B | P1 lens, DL 35 mm | 1 | 2026-06-30 | 2026-06-30 | On the P1 body |   |   |   |
| RQ-26-041 | SG-01 | TB65 battery, pair | 3 | 2026-06-30 | 2026-06-30 | 2 flights + 1 spare |   |   |   |
| RQ-26-041 | SG-05 | RC Plus controller | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SG-06 | D-RTK 2 base station, tripod | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SG-07 | GNSS rover, pole and data collector | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SG-08 | Aerial targets, 24 x 24 in | 9 | 2026-06-30 | 2026-06-30 | 5 control + 4 check |   |   |   |
| RQ-26-041 | SG-12 | Memory cards, SD V60 128 GB | 3 | 2026-06-30 | 2026-06-30 | 1 per flight + 1 spare |   |   |   |
| RQ-26-041 | SG-13 | Field laptop | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-041 | SG-14 | Weather meter and thermometer | 1 | 2026-06-30 | 2026-06-30 |   |   |   |   |
| RQ-26-047 | Car shop roof, Duluth. Flies night of Wed 07/08/26, backup night of Thu 07/09/26 |   |   |   |   |   |   |   |   |
| RQ-26-047 | UA-05 | DJI Matrice 350 RTK, with strobes | 1 | 2026-07-08 | 2026-07-10 | UA-03 is at the shop |   |   |   |
| RQ-26-047 | R-1210 | RENTAL Zenmuse H20T, 13.5 mm thermal | 1 | 2026-07-07 | 2026-07-13 | North Shore dates, see part B |   |   |   |
| RQ-26-047 | SG-01 | TB65 battery, pair | 2 | 2026-07-08 | 2026-07-10 | 1 flight + 1 spare |   |   |   |
| RQ-26-047 | SG-05 | RC Plus controller | 1 | 2026-07-08 | 2026-07-10 |   |   |   |   |
| RQ-26-047 | SG-06 | D-RTK 2 base station, tripod | 1 | 2026-07-08 | 2026-07-10 |   |   |   |   |
| RQ-26-047 | SG-07 | GNSS rover, pole and data collector | 1 | 2026-07-08 | 2026-07-10 | For the thermal targets |   |   |   |
| RQ-26-047 | SG-09 | Thermal targets, aluminum on foam | 4 | 2026-07-08 | 2026-07-10 |   |   |   |   |
| RQ-26-047 | SG-12 | Memory cards, SD V60 128 GB | 2 | 2026-07-08 | 2026-07-10 | 1 per flight + 1 spare |   |   |   |
| RQ-26-047 | SG-13 | Field laptop | 1 | 2026-07-08 | 2026-07-10 |   |   |   |   |
| RQ-26-047 | SG-14 | Weather meter and thermometer | 1 | 2026-07-08 | 2026-07-10 |   |   |   |   |
| RQ-26-047 | SG-15 | Night kit: headlamps, vests, landing lights | 3 | 2026-07-08 | 2026-07-10 | All three sets |   |   |   |
| RQ-26-044 | Bridge 31.7, Carlton County. Flies Tue 07/14/26 and Wed 07/15/26 |   |   |   |   |   |   |   |   |
| RQ-26-044 | UA-05 | DJI Matrice 350 RTK | 1 | 2026-07-14 | 2026-07-15 |   |   |   |   |
| RQ-26-044 | SN-01 | Zenmuse P1, body | 1 | 2026-07-14 | 2026-07-15 | Leave the 35 mm off |   |   |   |
| RQ-26-044 | R-1104 | RENTAL P1 lens, DL 50 mm F2.8 | 1 | 2026-07-13 | 2026-07-16 | North Shore dates, see part B |   |   |   |
| RQ-26-044 | SG-01 | TB65 battery, pair | 5 | 2026-07-14 | 2026-07-15 | 4 flights + 1 spare |   |   |   |
| RQ-26-044 | SG-02 | BS65 charging station | 1 | 2026-07-14 | 2026-07-15 | Recharge between days |   |   |   |
| RQ-26-044 | SG-04 | Generator, 2 kW | 1 | 2026-07-14 | 2026-07-15 | For the charger |   |   |   |
| RQ-26-044 | SG-05 | RC Plus controller | 1 | 2026-07-14 | 2026-07-15 |   |   |   |   |
| RQ-26-044 | SG-06 | D-RTK 2 base station, tripod | 1 | 2026-07-14 | 2026-07-15 | No targets needed |   |   |   |
| RQ-26-044 | SG-12 | Memory cards, SD V60 128 GB | 5 | 2026-07-14 | 2026-07-15 | 1 per flight + 1 spare |   |   |   |
| RQ-26-044 | SG-13 | Field laptop, with UgCS | 1 | 2026-07-14 | 2026-07-15 |   |   |   |   |
| RQ-26-044 | SG-14 | Weather meter and thermometer | 1 | 2026-07-14 | 2026-07-15 |   |   |   |   |
| RQ-26-043 | Carlton Bluff lidar, MP 17.3 to 18.6. Flies Wed 07/22/26 |   |   |   |   |   |   |   |   |
| RQ-26-043 | UA-03 | DJI Matrice 350 RTK | 1 | 2026-07-22 | 2026-07-22 |   |   |   |   |
| RQ-26-043 | SN-04 | Zenmuse L2 lidar | 1 | 2026-07-22 | 2026-07-22 |   |   |   |   |
| RQ-26-043 | SG-01 | TB65 battery, pair | 3 | 2026-07-22 | 2026-07-22 | 2 flights + 1 spare |   |   |   |
| RQ-26-043 | SG-05 | RC Plus controller | 1 | 2026-07-22 | 2026-07-22 | County ground model loaded |   |   |   |
| RQ-26-043 | SG-06 | D-RTK 2 base station, tripod | 1 | 2026-07-22 | 2026-07-22 | Set on a railway monument |   |   |   |
| RQ-26-043 | SG-07 | GNSS rover, pole and data collector | 1 | 2026-07-22 | 2026-07-22 | 5 check shots, no targets |   |   |   |
| RQ-26-043 | SG-12 | Memory cards, SD V60 128 GB | 3 | 2026-07-22 | 2026-07-22 | 1 per flight + 1 spare |   |   |   |
| RQ-26-043 | SG-13 | Field laptop | 1 | 2026-07-22 | 2026-07-22 |   |   |   |   |
| RQ-26-043 | SG-14 | Weather meter and thermometer | 1 | 2026-07-22 | 2026-07-22 |   |   |   |   |
| RQ-26-046 | Hay Creek wetland, St. Louis County. Flies Tue 07/28/26, backup Wed 07/29/26 |   |   |   |   |   |   |   |   |
| RQ-26-046 | UA-03 | DJI Matrice 350 RTK | 1 | 2026-07-28 | 2026-07-29 | 300 ft walk-in from gate |   |   |   |
| RQ-26-046 | SN-06 | MicaSense RedEdge-P | 1 | 2026-07-28 | 2026-07-29 |   |   |   |   |
| RQ-26-046 | SG-11 | DLS 2 light sensor | 1 | 2026-07-28 | 2026-07-29 | Stays with SN-06 |   |   |   |
| RQ-26-046 | SG-10 | MicaSense reflectance panel RP06 | 1 | 2026-07-28 | 2026-07-29 |   |   |   |   |
| RQ-26-046 | SG-01 | TB65 battery, pair | 3 | 2026-07-28 | 2026-07-29 | 2 flights + 1 spare |   |   |   |
| RQ-26-046 | SG-05 | RC Plus controller | 1 | 2026-07-28 | 2026-07-29 |   |   |   |   |
| RQ-26-046 | SG-06 | D-RTK 2 base station, tripod | 1 | 2026-07-28 | 2026-07-29 |   |   |   |   |
| RQ-26-046 | SG-07 | GNSS rover, pole and data collector | 1 | 2026-07-28 | 2026-07-29 |   |   |   |   |

… (15 more rows in the original file)
