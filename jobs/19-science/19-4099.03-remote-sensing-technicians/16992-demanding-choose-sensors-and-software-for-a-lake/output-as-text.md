# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hollister\_Lake\_calculations.xlsx

[Open the file](output/Hollister_Lake_calculations.xlsx) · Excel workbook, 108 KB

**Sheet: Summary**

| Hollister Lake survey package: calculations |   |   |   |   |
|---|---|---|---|---|
| Companion to the written recommendation of September 18, 2026. Every number in the recommendation is worked out here. Yellow cells with blue text are inputs typed from a source document; everything else is a formula. Change an input and the price and pass/fail results follow. |   |   |   |   |
| Price |   |   |   |   |
| Item |   | Amount (\$) | Where |   |
| Package price, R1 to R4 | Field work, processing, software, management and weather standby | 144262 | Cost, column J |   |
| Ceiling |   | 150000 | Requirements s.2 |   |
| Left under the ceiling |   | 5737.73 | Cost |   |
| All five requirements | Over the ceiling, so R5 is left out: it is last in the Board's ranking and not in the award | 156928 | Cost, column K |   |
| Option: take R5 photographs in August, process later | Package plus the P151 on the same flight | 145830 | Cost, column L |   |
| Requirements |   |   |   |   |
| Requirement | Instrument, carrier and window | Met as written? | Sheet | Reason |
| R1 Bottom and bank | TB-532 in PR-2 at 400 m, April 8 to 14, 2027. EV-200 by boat for the deep part of Block S | Except deep Block S | R1 | Muck and murkier water stop the laser short in Block S |
| R2 Plants | VN-1024 in PR-1 at 800 m, 2x binning, with EV-200 by boat, August 9 to 20, 2027 | No | R2 | No month has both grown stonewort and clear water |
| R3 Cyanobacteria | VN-1024 in PR-1 at 1,500 m, 2x binning, July, August and September 2027 | Yes | R3 | Five lines, inside 45 minutes |
| R4 Seeps | CL-640 with 13 mm lens in PR-2 at 400 m, before dawn, same flight as R1 | Yes, with loggers | R4 | Temperature accuracy depends on the moored loggers |
| R5 Docks | P151 with 90 mm lens on the August R2 flight | No, cost | R5, Cost | Technically possible in August, but not under the ceiling |
| Sheets |   |   |   |   |
| Inputs, Blocks | Typed numbers and their sources |   |   |   |
| R1 to R5 | Test of instrument, lens, height and season for each requirement |   |   |   |
| Flight time | Lines, hours and billed hours |   |   |   |
| Fall 2026 test | The Board's first question |   |   |   |
| Availability | Bookings and calibration dates against the proposed windows |   |   |   |
| Drone and satellite | The Board's second and third questions |   |   |   |
| Software | What is needed, held, renewed or bought |   |   |   |
| Cost | Price line by line, with four alternatives |   |   |   |
| Assumptions | What we assumed and who can confirm it |   |   |   |
| Data Secchi, Buoy, Wells | The Authority's own data, used by the formulas |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Typed numbers, with their sources. Lake data is on the Blocks, R2 and Data sheets. "Register", "data sheet", "rate card" and "aviation notes" are Pinnacle Range documents; "Requirements" is the Authority's version 3 of August 27, 2026. |   |   |   |
| Input | Value | Unit | Source or note |
| What the Authority requires |   |   |   |
| Ceiling for all charges | 150000 | \$ | Requirements s.2 |
| Summer pool | 243.8 | m NAVD88 | Requirements s.1; lake level notice 2026-04 |
| Winter pool | 243.1 | m NAVD88 | Lake level notice: held December 16 to April 14 |
| Drawdown rate from November 1 | 0.016 | m per day | Lake level notice: about 1.6 cm a day |
| R1 lowest lake bed elevation | 239 | m NAVD88 | Requirements R1 |
| R1 lake bed point density, least | 2 | per m² | Requirements R1 |
| R1 land density for USGS Quality Level 1, least | 8 | per m² | USGS Lidar Base Specification (public standard, not in the folder) |
| R1 land vertical error for Quality Level 1, most | 0.1 | m RMSE | USGS Lidar Base Specification (public standard) |
| R1 lake bed vertical error, most | 0.2 | m RMSE | Requirements R1 |
| R2 pixel, most | 0.5 | m | Requirements R2 |
| R2 depth limit at summer pool | 4.5 | m | Requirements R2 |
| R2 growth needed for stonewort, milfoil and natives | 75 | % of peak | Requirements R2 |
| R3 pixel, most | 2 | m | Requirements R3 |
| R3 time from first line start to last line end, most | 45 | min | Requirements R3 |
| R3 number of dates | 3 | dates | Requirements R3 |
| R4 pixel, most | 0.5 | m | Requirements R4 |
| R4 smallest seep contrast to find | 0.5 | °C | Requirements R4 |
| R4 surface temperature accuracy | 0.2 | ± °C | Requirements R4 |
| R4 narrowest seep | 1.5 | m | Requirements R4 |
| R5 pixel, most | 0.05 | m | Requirements R5 |
| R5 horizontal error, most | 0.1 | m RMSE | Requirements R5 |
| Shoreline length | 36.5 | km | Requirements s.1 |
| Docks on the permit roll | 1140 | docks | Lake level notice |
| Docks that are seasonal (out by October 18, back from May 20) | 1052 | docks | Lake level notice |
| Aircraft and flying rules |   |   |   |
| PR-1 survey speed | 52 | m/s | Register, Aircraft. Aviation notes: cannot fly slower on a straight line |
| PR-2 survey speed | 62 | m/s | Register, Aircraft |
| Drone speed | 12 | m/s | Register, Aircraft |
| Turn, line end to next line start | 4 | min | Aviation notes; same figure for moving between blocks |
| Transit per sortie, out and back | 0.6 | h | Aviation notes |
| Change of height within a sortie | 10 | min | Aviation notes |
| Side overlap, VN-1024 | 0.3 | ratio | Aviation notes |
| Side overlap, lidar | 0.2 | ratio | Aviation notes |
| Margin on laser eye-safe distance | 0.1 | ratio | Aviation notes |
| Usual height of summer haze and cloud before noon | 1800 | m | Aviation notes. Read as height above sea level, the stricter reading |
| PR-1 highest survey altitude | 3000 | m MSL | Register, Aircraft |
| Shortest billed sortie | 3 | h | Rate card 4.1 |
| Drone reach from the pilot, each way | 800 | m | Aviation notes |
| Drone battery set, longest (UAS-3) | 32 | min | Register, Aircraft |
| Drone height limit | 120 | m | Aviation notes |
| TB-532 topobathymetric lidar (data sheet p.6) |   |   |   |
| Pulse rate | 180000 | per s | Data sheet |
| Swath as a multiple of height | 0.728 | ratio | Data sheet |
| Eye-safe distance, unaided | 345 | m | Data sheet |
| Rated depth at 300 m | 1.7 | Secchi depths | Data sheet chart |
| Rated depth at 400 m | 1.5 | Secchi depths | Data sheet chart |
| Rated depth at 500 m | 1.3 | Secchi depths | Data sheet chart |
| Rated depth at 600 m | 1 | Secchi depths | Data sheet chart |
| Factor where bottom reflectance is under 10 percent | 0.7 | ratio | Data sheet. Block S muck measured 4.5 to 7.2 percent; all other blocks 18.9 percent or more |
| Vertical accuracy, lake bed | 0.15 | m RMSE | Data sheet |
| Vertical accuracy, land | 0.05 | m RMSE | Data sheet, hard open ground |
| Height chosen for R1 and R4 | 400 | m | Choice. See sheet R1 |
| CL-640 and UC-640 thermal cameras (data sheets p.7, 8) |   |   |   |
| CL-640 pixel pitch | 15 | µm | Data sheet |
| CL-640 lens 1 | 25 | mm | Register (fitted) |
| CL-640 lens 2 | 13 | mm | Register (held, calibrated) |

… (71 more rows in the original file)

**Sheet: Blocks**

| Survey blocks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From HLWA\_survey\_blocks.csv. Area is checked as length times width. Bed area by depth is from the Authority's lake data (1987 contour sheet, good to about 10 percent). |   |   |   |   |   |   |
| Block | Use | Length (km) | Width (m) | Area (km²) | Length x width (km²) | Agrees? |
| A | R3 | 14.2 | 3200 | 45.44 | 45.44 | Yes |
| W | R2, R5 | 12.3 | 550 | 6.765 | 6.765 | Yes |
| E | R2, R5 | 12.3 | 450 | 5.535 | 5.535 | Yes |
| S | R2, R5 | 3.2 | 1300 | 4.16 | 4.16 | Yes |
| N | R2, R5 | 3.2 | 600 | 1.92 | 1.92 | Yes |
| LW | R1, R4 | 12.3 | 750 | 9.225 | 9.225 | Yes |
| LE | R1, R4 | 12.3 | 650 | 7.995 | 7.995 | Yes |
| LS | R1, R4 | 3.6 | 1500 | 5.4 | 5.4 | Yes |
| LN | R1, R4 | 3.6 | 800 | 2.88 | 2.88 | Yes |
| Littoral total, W E S N | R2, R5 |   |   | 18.38 |   |   |
| Land and lake bed total, LW LE LS LN | R1, R4 |   |   | 25.5 |   |   |
| Lake bed area by depth below summer pool (km²) |   |   |   |   |   |   |
| Block | 0 to 1 m | 1 to 2 m | 2 to 3 m | 3 to 4 m | 4 to 4.8 m | Total |
| W | 1.21 | 1.18 | 1.12 | 1.06 | 0.78 | 5.35 |
| E | 0.94 | 0.97 | 0.93 | 0.9 | 0.71 | 4.45 |
| S | 0.78 | 0.86 | 0.9 | 0.92 | 0.5 | 3.96 |
| N | 0.36 | 0.35 | 0.33 | 0.31 | 0.22 | 1.57 |

**Sheet: R1**

| R1 Nearshore bottom and bank elevations: TB-532 in PR-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Question: is there a height that is eye-safe, dense enough for Quality Level 1 on land, and reaches bottom elevation 239.0 m? And in which blocks and weeks? |   |   |   |   |   |   |   |
| 1. Water clarity and depth to reach, April 8 to 14 (winter pool) |   |   |   |   |   |   |   |
| Block | Secchi station used | Lowest Secchi (m) | Lake level (m) | Depth to reach (m) | Bottom factor |   |   |
| Block W | HL-2 | 3.35 | 243.1 | 4.1 | 1 | Mid-lake station |   |
| Block E | HL-4 | 3.2 | 243.1 | 4.1 | 1 | Lower of the two stations on this shore |   |
| Block N | HL-1 | 3.25 | 243.1 | 4.1 | 1 | North station |   |
| Block S | HL-3 | 2.75 | 243.1 | 4.1 | 0.7 | Muck bottom, 4.5 to 7.2 percent reflectance |   |
| 2. Choosing the height (PR-2 at survey speed) |   |   |   |   |   |   |   |
| Test | 380 m | 400 m | 430 m | 450 m | 500 m | 600 m | Limit |
| Height above ground or water (m) | 380 | 400 | 430 | 450 | 500 | 600 | 400 m is the height chosen |
| Swath (m) | 276.64 | 291.2 | 313.04 | 327.6 | 364 | 436.8 | height x 0.728 |
| Closest height allowed for eye safety (m) | 379.5 | 379.5 | 379.5 | 379.5 | 379.5 | 379.5 | 345 m plus 10 percent |
| Eye-safe? | Yes | Yes | Yes | Yes | Yes | Yes | At or above the line before |
| Pulses per m², one pass | 10.4946 | 9.9699 | 9.2743 | 8.8621 | 7.9759 | 6.6466 | pulse rate / (speed x swath) |
| Land: Quality Level 1 density? | Yes | Yes | Yes | Yes | No | No | 8 per m² or more |
| Lake bed: 2 points per m²? | Yes | Yes | Yes | Yes | Yes | Yes | 2 per m² or more, where the bottom is reached |
| Rated depth, in Secchi depths | 1.54 | 1.5 | 1.44 | 1.4 | 1.3 | 1 | Straight lines between chart points |
| Block W: depth reached (m) | 5.159 | 5.025 | 4.824 | 4.69 | 4.355 | 3.35 | factor x Secchi x bottom factor |
| Block W: reaches elevation 239.0 m? | Yes | Yes | Yes | Yes | Yes | No | Depth to reach is 4.10 m at winter pool |
| Block E: depth reached (m) | 4.928 | 4.8 | 4.608 | 4.48 | 4.16 | 3.2 | factor x Secchi x bottom factor |
| Block E: reaches elevation 239.0 m? | Yes | Yes | Yes | Yes | Yes | No | Depth to reach is 4.10 m at winter pool |
| Block N: depth reached (m) | 5.005 | 4.875 | 4.68 | 4.55 | 4.225 | 3.25 | factor x Secchi x bottom factor |
| Block N: reaches elevation 239.0 m? | Yes | Yes | Yes | Yes | Yes | No | Depth to reach is 4.10 m at winter pool |
| Block S: depth reached (m) | 2.9645 | 2.8875 | 2.772 | 2.695 | 2.5025 | 1.925 | factor x Secchi x bottom factor |
| Block S: reaches elevation 239.0 m? | No | No | No | No | No | No | Depth to reach is 4.10 m at winter pool |
| CL-640 pixel with 13 mm lens (m) | 0.4385 | 0.4615 | 0.4962 | 0.5192 | 0.5769 | 0.6923 | R4 shares these lines |
| R4 pixel 0.5 m or less? | Yes | Yes | Yes | No | No | No |   |
| Result: 400 m passes every test except the depth in Block S. 500 m just misses Quality Level 1 density. Anything under 380 m is not eye-safe. 400 m above the lake is eye-safe over ground up to 20 m above the water; a line over higher ground is flown higher, and up to 490 m still passes density and … |   |   |   |   |   |   |   |
| 3. Accuracy at 400 m |   |   |   |   |   |   |   |
| Test | Value | Limit | Met? |   |   |   |   |
| Lake bed vertical error (m RMSE) | 0.15 | 0.2 | Yes |   |   |   |   |
| Land vertical error (m RMSE) | 0.05 | 0.1 | Yes |   |   |   |   |
| 4. Block S: what the laser reaches and what the boat fills |   |   |   |   |   |   |   |
| Step | Value | Unit | How |   |   |   |   |
| Depth reached on the day | 2.8875 | m | From table 2 |   |   |   |   |
| Lowest bottom elevation reached | 240.213 | m NAVD88 | Winter pool less depth |   |   |   |   |
| Same, as depth below summer pool | 3.5875 | m |   |   |   |   |   |
| Bed area from there down to 239.0 m | 0.8795 | km² | From bed area by depth, Blocks sheet |   |   |   |   |
| Share of Block S bed area | 0.2221 |   |   |   |   |   |   |
| Best other date: early June, S reached | 3.885 | m | Best June Secchi, muck factor, summer pool. Needs 4.80 m, so June fails too |   |   |   |   |
| Same, as bottom elevation | 239.915 | m NAVD88 | A little deeper than April, but leaves and plants are out by then, and R4 cannot be done |   |   |   |   |
| Echosounder soundings per m² of lake bed | 0.0667 | per m² | pings per metre of track / transect spacing. Award asks for 2 |   |   |   |   |
| Echosounder depth error | 0.08 | m | Within 0.20 m on the transects; interpolated between them |   |   |   |   |
| The boat fills Block S below about 240.2 m with transects 75 m apart. Accuracy is fine, density is not, so this part is below the award schedule and needs the grant officer's written consent first. |   |   |   |   |   |   |   |

**Sheet: R2**

| R2 Rooted aquatic plants: VN-1024 in PR-1, with EV-200 by boat |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Question: is there a month when the plants are grown and the water is clear enough to see them down to 4.5 m? |   |   |   |   |   |   |
| 1. Plants and clarity by month |   |   |   |   |   |   |
| Measure | June | July | August | September | October | Source |
| Starry stonewort (% of peak) | 14 | 52 | 91 | 100 | 63 | Plant surveys, mean 2023 to 2025 |
| Eurasian watermilfoil (% of peak) | 58 | 92 | 100 | 86 | 41 | Same |
| Eelgrass and native pondweeds (% of peak) | 37 | 84 | 100 | 79 | 22 | Same |
| All three at 75 percent or more? | No | No | Yes | Yes | No | Requirement R2 |
| Mean Secchi, mid-lake (m) | 4.65 | 2.7667 | 1.91 | 1.94 | 2.2583 | Stands for Blocks W and E |
| Mean Secchi, south (m) | 3.63 | 2.0444 | 1.425 | 1.4333 | 1.63 | Block S |
| Mean Secchi, north (m) | 4.5583 | 2.7056 | 1.8583 | 1.85 | 2.1667 | Block N |
| Camera sees plants down to 4.5 m, Blocks W and E? | Yes | No | No | No | No | At one Secchi depth |
| Same, if it could see 1.5 Secchi depths? | Yes | No | No | No | No | Generous case |
| Plants grown and bottom visible in the same month? | No | No | No | No | No | Even in the generous case |
| Result: no month works. The water is clear in June, before stonewort has grown. When stonewort has grown, in August and September, the water is at its murkiest. August is the better of the two: natives and water chestnut are near peak. |   |   |   |   |   |   |
| 2. What the camera sees in August |   |   |   |   |   |   |
| Block | Depth seen (m) | Bed area to 4.5 m (km²) | Bed area seen (km²) | Share seen | Share of the 1 to 4.5 m stonewort band seen | Note |
| Block W | 1.91 | 5.0575 | 2.2838 | 0.4516 | 0.2791 |   |
| Block E | 1.91 | 4.1837 | 1.8227 | 0.4357 | 0.2721 |   |
| Block S | 1.425 | 3.7725 | 1.1455 | 0.3036 | 0.1221 |   |
| Block N | 1.8583 | 1.4875 | 0.6604 | 0.444 | 0.2664 |   |
| All four |   | 14.5013 | 5.9124 | 0.4077 | 0.2339 | Plants that reach the surface (milfoil to 3.5 m, water chestnut) are seen in deeper water too |
| 3. Pixel size, VN-1024 in PR-1 |   |   |   |   |   |   |
| Setting | 1x | 2x | 4x | Chosen: 2x | Note |   |
| Line rate (per s) | 80 | 150 | 260 | 110 | Highest rates for 1x, 2x, 4x |   |
| Pixel along track (m) | 0.65 | 0.3467 | 0.2 | 0.4727 | speed / line rate |   |
| Pixel across track (m) | 0.4773 | 0.4773 | 0.4773 | 0.4773 | 0.611 x 800 m / 1,024 |   |
| Both 0.5 m or less? | No | Yes | Yes | Yes | 1x is too slow for this aircraft |   |
| Longest exposure (ms) | 12.5 | 6.6667 | 3.8462 | 9.0909 | One line period |   |
| Highest flying height for a 0.5 m pixel (m) | 837.971 | 800 m chosen |   |   |   |   |
| 4. Echosounder for the deeper water |   |   |   |   |   |   |
| Step | Value | Unit | Note |   |   |   |
| Transect length at 75 m spacing | 204.4 | km | Bed area / spacing |   |   |   |
| Time on transects per field day | 7.0972 | h | Full days. Leaves little time for plant samples, so species points must come mainly from the divers' 168-point survey |   |   |   |
| One more boat day, with processing and fee | 3360 | \$ | Needed only if the divers do not survey in August 2027 |   |   |   |

**Sheet: R3**

| R3 Cyanobacteria: VN-1024 in PR-1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Question: can Block A be covered in 45 minutes at a pixel of 2.0 m or less, below the haze? |   |   |   |   |   |   |   |
| 1. How many lines fit in 45 minutes |   |   |   |   |   |   |   |
| Lines | 3 | 4 | 5 | 6 | 7 | Note |   |
| Number of lines | 3 | 4 | 5 | 6 | 7 | Block A is flown along its 14.2 km length |   |
| PR-1: first line start to last line end (min) | 21.6538 | 30.2051 | 38.7564 | 47.3077 | 55.859 | lines x length / speed + turns |   |
| 45 minutes or less? | Yes | Yes | Yes | No | No |   |   |
| Lowest height that covers 3,200 m (m above lake) | 2493.96 | 1870.47 | 1496.38 | 1246.98 | 1068.84 | width / lines / 0.70 / 0.611 |   |
| Below the 1,800 m haze? | No | No | Yes | Yes | Yes | Height plus lake elevation |   |
| Both? | No | No | Yes | No | No | Only five lines work |   |
| 2. Check at the chosen height, 1,500 m above the lake |   |   |   |   |   |   |   |
| Check | Value | Limit | Met? | Note |   |   |   |
| Lines needed | 5 | 5 | Yes | swath 917 m, spacing 642 m |   |   |   |
| Height above sea level (m) | 1743.8 | 1800 | Yes |   |   |   |   |
| Pixel across track (m) | 0.895 | 2 | Yes |   |   |   |   |
| Pixel along track (m) | 0.8667 | 2 | Yes | 2x binning, 60 lines per second |   |   |   |
| Time for five lines (min) | 38.7564 | 45 | Yes |   |   |   |   |
| Signal to noise at 620 nm, about | 200.104 | Data sheet value scaled by square root of exposure (16.7 ms against 10 ms) |   |   |   |   |   |
| 3. Morning hours with the sun between 30° and 55° (maker's advice for water) |   |   |   |   |   |   |   |
| Date | Day of year | Sun declination (°) | Noon height (°) | Reaches 30° at (EDT) | Reaches 55° at (EDT) | Hours available | Note |
| 2027-07-22 | 203 | 20.2321 | 67.4321 | 08:40 | 11:02 | 2.3608 | Clock times good to about 10 minutes. Latitude 42.8° N, longitude 77.5° W |
| 2027-08-11 | 223 | 15.0498 | 62.2498 | 08:58 | 11:30 | 2.5289 | Clock times good to about 10 minutes. Latitude 42.8° N, longitude 77.5° W |
| 2027-09-14 | 257 | 2.6173 | 49.8173 | 09:49 | not reached | 6.6961 | Clock times good to about 10 minutes. Latitude 42.8° N, longitude 77.5° W |
| The August visit needs about 1.8 hours on site for R3 and R2 together (Flight time sheet), so it fits in one morning. |   |   |   |   |   |   |   |

**Sheet: R4**

| R4 Groundwater seeps: CL-640 in PR-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Question: when do seeps show at the surface, which lens and camera resolve them, and can the temperature be accurate to 0.2 °C? |   |   |   |   |   |   |   |
| 1. Do seeps show at the surface? They must differ by 0.5 °C and float. |   |   |   |   |   |   |   |
| Period | Groundwater (°C) | Lake, coldest 06:00 (°C) | Lake, warmest 06:00 (°C) | Lake, mean 06:00 (°C) | Contrast, mean (°C) | Seep lighter by (kg/m³) | Does it show? |
| April 8 to 14 (proposed) | 9.6312 | 4.2 | 5.3 | 4.6429 | 4.9884 | 0.209 | Yes, warm and floating |
| July 15 to 26 | 10.1062 | 24.3 | 25.4 | 24.8514 | -14.7452 | -2.6398 | No, it sinks |
| October 19 to 25 | 10.55 | 11.6 | 13.4 | 12.4095 | -1.8595 | -0.2267 | No, it sinks |
| October 26 to 31 | 10.55 | 10.7 | 12 | 11.3722 | -0.8222 | -0.1097 | No, it sinks |
| November 1 to 6 | 10.55 | 9.8 | 11 | 10.45 | 0.1 | -0.0174 | No, too little contrast |
| November 26 to 29 | 10.1625 | 6.7 | 7.1 | 6.8917 | 3.2708 | 0.1892 | Yes, warm and floating |
| Density is from the standard fresh-water equation (UNESCO) plus dissolved solids taken as 0.65 x conductance. Lake conductance 342 µS/cm. In summer the contrast is large but cold groundwater sinks, so a camera sees nothing. November 26 to 29 would show seeps, but it is a four-day gap over … |   |   |   |   |   |   |   |
| 2. Camera and lens at 400 m |   |   |   |   |   |   |   |
| Test | CL-640, 25 mm | CL-640, 13 mm | UC-640, 19 mm | Limit | Note |   |   |
| Pixel (m) | 0.24 | 0.4615 | 0.3579 | 0.5 | pitch / focal length x height |   |   |
| Swath (m) | 153.6 | 295.385 | 229.053 | 291.2 | Must match the lidar swath to share its lines |   |   |
| Blur from forward motion (m) | 0.124 | 0.124 | 0.744 | 0.5 | speed x integration time or time constant |   |   |
| Pixel and blur both within 0.5 m? | Yes | Yes | No | UC-640 smears |   |   |   |
| Covers the shared lidar lines? | No | Yes | No | 25 mm would need its own lines |   |   |   |
| Pixels across a 1.5 m seep | 6.25 | 3.25 | 4.1912 |   |   |   |   |
| Contrast of 0.5 °C over camera noise | 14.2857 | 14.2857 | times the noise at 5 °C |   |   |   |   |
| Highest height for a 0.5 m pixel (m) | 833.333 | 433.333 | 558.823 |   |   |   |   |
| 3. Temperature accuracy |   |   |   |   |   |   |   |
| Case | Value (± °C) | Limit | Met? | Note |   |   |   |
| CL-640 as supplied | 1 | 0.2 | No |   |   |   |   |
| CL-640 corrected to moored loggers | 0.1457 | 0.2 | Yes | Root sum of squares: logger, noise, leftover error (assumed). 16 loggers to correct, 8 held back to check |   |   |   |

**Sheet: R5**

| R5 Docks and shoreline structures: P151 with the 90 mm lens |   |   |   |   |
|---|---|---|---|---|
| Question: can the photographs share the R2 flight, and which season shows the docks? |   |   |   |   |
| 1. Lens, sharing the R2 lines at 800 m |   |   |   |   |
| Test | 50 mm | 90 mm | Limit | Note |
| Pixel (m) | 0.0602 | 0.0334 | 0.05 | pitch / focal length x height |
| 5 cm or smaller? | No | Yes | Only the 90 mm lens shares the R2 flight |   |
| Photo width on the ground (m) | 854.513 | 474.729 |   |   |
| Side overlap on R2 line spacing | 0.5996 | 0.2793 | Spacing is set by the VN-1024 |   |
| Blur at 1/2,500 s (m) | 0.0208 | 0.0208 | less than one pixel |   |
| Time between photos at 60 percent overlap (s) | 4.9294 | 2.7386 | 1.1 | Must be longer than the camera's 1.1 s cycle |
| Ground error from IMU-B alone (m) | 0.0698 | 0.0698 | 0.1 | One axis, before ground control. Aerial triangulation with the county surveyor's control brings the total within 0.10 m |
| 2. Season |   |   |   |   |
| Season | Docks in place | Share of roll | Leaves | Note |
| Leaf-off, April or November | 88 | 0.0772 | Off | Seasonal docks are out October 18 to May 20 |
| August | 1140 | 1 | On | All docks in. Walls under trees come from the April lidar terrain model |

**Sheet: Flight time**

| Flight lines and flight hours |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Lines = block width divided by line spacing, rounded up. Spacing = swath x (1 - side overlap). A turn is counted between every two lines and between blocks. |   |   |   |   |   |   |   |   |
| 1. R1 and R4, PR-2 with TB-532 and CL-640 |   |   |   |   |   |   |   |   |
| Block | Height (m) | Swath (m) | Spacing (m) | Width (m) | Lines | Length (km) | Line km | Minutes on line |
| LW | 400 | 291.2 | 232.96 | 750 | 4 | 12.3 | 49.2 | 13.2258 |
| LE | 400 | 291.2 | 232.96 | 650 | 3 | 12.3 | 36.9 | 9.9194 |
| LS | 400 | 291.2 | 232.96 | 1500 | 7 | 3.6 | 25.2 | 6.7742 |
| LN | 400 | 291.2 | 232.96 | 800 | 4 | 3.6 | 14.4 | 3.871 |
| Total |   |   |   |   | 18 |   | 125.7 | 33.7903 |
| 2. R2 (and R5 if added), PR-1 with VN-1024 |   |   |   |   |   |   |   |   |
| Block | Height (m) | Swath (m) | Spacing (m) | Width (m) | Lines | Length (km) | Line km | Minutes on line |
| W | 800 | 488.8 | 342.16 | 550 | 2 | 12.3 | 24.6 | 7.8846 |
| E | 800 | 488.8 | 342.16 | 450 | 2 | 12.3 | 24.6 | 7.8846 |
| S | 800 | 488.8 | 342.16 | 1300 | 4 | 3.2 | 12.8 | 4.1026 |
| N | 800 | 488.8 | 342.16 | 600 | 2 | 3.2 | 6.4 | 2.0513 |
| Total |   |   |   |   | 10 |   | 68.4 | 21.9231 |
| 3. R3, PR-1 with VN-1024 |   |   |   |   |   |   |   |   |
| Block | Height (m) | Swath (m) | Spacing (m) | Width (m) | Lines | Length (km) | Line km | Minutes on line |
| A | 1500 | 916.5 | 641.55 | 3200 | 5 | 14.2 | 71 | 22.7564 |
| Total |   |   |   |   | 5 |   | 71 | 22.7564 |
| 4. Sorties and billed hours |   |   |   |   |   |   |   |   |
| Sortie | Lines | Minutes on line | Turns (min) | Change of height (min) | On site (h) | Transit (h) | Flight time (h) | Billed (h) |
| April, PR-2: R1 + R4 | 18 | 33.7903 | 68 | 0 | 1.6965 | 0.6 | 2.2965 | 3 |
| July and September, PR-1: R3 only | 5 | 22.7564 | 16 | 0 | 0.6459 | 0.6 | 1.2459 | 3 |
| August, PR-1: R3 + R2 | 15 | 44.6795 | 52 | 10 | 1.778 | 0.6 | 2.378 | 3 |
| Every sortie is shorter than 3.0 hours, so each is billed at the 3.0-hour minimum. |   |   |   |   |   |   |   |   |

**Sheet: Fall 2026 test**

| Could one deployment between October 19 and November 6, 2026 do it all? |   |   |   |   |   |
|---|---|---|---|---|---|
| Each requirement is tested on its own best chance in that window. |   |   |   |   |   |
| Requirement | Test | Found | Needed | Met? | Source |
| R1 and R4 | PR-2 is the only ship approved for the TB-532 and the thermal cameras | Engine overhaul October 5 to November 25 | Available | No | Register, Bookings and Install approvals |
| R1 | Best depth reached in Blocks W and E: clearest reading, lowest safe height (m) | 3.773 | 4.704 | No | Needed depth is for November 6, when drawdown has run six days |
| R2 | Native plants in October (% of peak) | 22 | 75 | No | Stonewort is at 63 percent and water chestnut is gone |
| R3 | Dates set by the award | 2026-11-06 | 2027-07-15 | No | Requirements R3: July 15 to September 30, 2027, three dates |
| R4, first week | Seep floats? Lighter than the lake by (kg/m³) | -0.2267 | 0 | No | Seeps are colder than the lake and sink |
| R4, last week | Seep contrast (°C) | 0.1 | 0.5 | No | Lake and groundwater are at nearly the same temperature |
| R5 | Docks still in the water | 88 | 1140 | No | Lake level notice: seasonal docks out by October 18 |
| Result: nothing on the list can be done to its requirement in that window. |   |   |   |   |   |

**Sheet: Availability**

| Aircraft and instruments on the proposed windows |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Windows are proposals, not booked dates. The aviation manager has to confirm them. Bookings are as of September 1, 2026. |   |   |   |   |   |   |   |   |   |
| 1. Commitments that touch 2026-27 (as of September 1, 2026) |   |   |   |   |   |   |   |   |   |
| Item | From | To | Reason |   |   |   |   |   |   |
| PR-1 | 2026-09-14 | 2026-10-09 | Other work |   |   |   |   |   |   |
| PR-1 | 2027-02-01 | 2027-02-19 | Inspection |   |   |   |   |   |   |
| PR-1 | 2027-04-12 | 2027-05-14 | Other work |   |   |   |   |   |   |
| PR-1 | 2027-08-02 | 2027-08-06 | Other work |   |   |   |   |   |   |
| PR-2 | 2026-09-09 | 2026-09-30 | Other work |   |   |   |   |   |   |
| PR-2 | 2026-10-05 | 2026-11-25 | Overhaul |   |   |   |   |   |   |
| PR-2 | 2026-11-30 | 2027-04-03 | Other work |   |   |   |   |   |   |
| PR-2 | 2027-04-19 | 2027-05-14 | Other work |   |   |   |   |   |   |
| PR-2 | 2027-07-12 | 2027-07-30 | Other work |   |   |   |   |   |   |
| TB-532 | 2026-11-30 | 2027-04-03 | Other work |   |   |   |   |   |   |
| CL-640 | 2027-01-11 | 2027-02-26 | Other work |   |   |   |   |   |   |
| CL-640 | 2027-05-24 | 2027-06-08 | Calibration |   |   |   |   |   |   |
| VN-1024 | 2026-08-24 | 2026-09-25 | Calibration |   |   |   |   |   |   |
| VN-1024 | 2026-09-28 | 2026-10-09 | Other work |   |   |   |   |   |   |
| VN-1024 | 2027-06-07 | 2027-06-25 | Other work |   |   |   |   |   |   |
| P151 | 2027-04-12 | 2027-05-14 | Other work |   |   |   |   |   |   |
| Boat and EV-200 | 2027-07-05 | 2027-07-23 | Other work |   |   |   |   |   |   |
| 2. Calibration expiry |   |   |   |   |   |   |   |   |   |
| Item | Valid to |   | Note |   |   |   |   |   |   |
| TB-532 | 2028-03-12 |   |   |   |   |   |   |   |   |
| CL-640 | 2027-06-08 |   |   |   |   |   |   |   |   |
| VN-1024 | 2027-09-25 |   | New certificate runs 12 months from September 25, 2026 |   |   |   |   |   |   |
| P151 | 2028-03-17 |   |   |   |   |   |   |   |   |
| IMU-B | 2028-01-20 |   |   |   |   |   |   |   |   |
| 3. Is each item free and in calibration for the whole window? |   |   |   |   |   |   |   |   |   |
| A dash means the item is not used on that visit. |   |   |   |   |   |   |   |   |   |
| Proposed window | First day | Last day | PR-1 | PR-2 | TB-532 | CL-640 | VN-1024 | P151 (option) | Boat |
| 1. April: R1 + R4 | 2027-04-08 | 2027-04-14 | - | Yes | Yes | Yes | - | - | - |
| 2. July: R3 first date | 2027-07-15 | 2027-07-26 | Yes | - | - | - | Yes | - | - |
| 3. August: R3 second date + R2 | 2027-08-09 | 2027-08-20 | Yes | - | - | - | Yes | Yes | - |
| 4. August boat: R2 + R1 Block S | 2027-08-09 | 2027-08-20 | - | - | - | - | - | - | Yes |
| 5. September: R3 third date | 2027-09-07 | 2027-09-24 | Yes | - | - | - | Yes | - | - |
| Days between R3 windows, last to first | 14 | 18 | Shortest gap the windows allow. The award needs 14 days or more |   |   |   |   |   |   |
| IMU-B has no booking against it, but there is only one and PR-1 starts another photo job on April 12. It must be reserved for PR-2 through April 14. PR-2 is open April 4 to 18 only, so there is no second chance before R1 and R4 conditions end. |   |   |   |   |   |   |   |   |   |

**Sheet: Drone and satellite**

| Ten-band drone camera and free satellites |   |   |   |
|---|---|---|---|
| Tests for the Board's second and third questions. |   |   |   |
| 1. MX10 for R3 |   |   |   |
| Test | Found | Needed | Note |
| Bands that touch 620 nm, where phycocyanin absorbs | 0 | 1 or more | Nearest bands are 560 nm (547 to 574) and 650 nm (642 to 658). Chlorophyll only |
| Line spacing (m) | 33 | 110 m footprint, 70 percent side overlap |   |
| Hours on line to cover Block A, no turns | 31.8743 | 0.75 | One drone. Area / spacing / speed |
| 2. MX10 for R2 |   |   |   |
| Test | Found | Needed | Note |
| Pixel (m) | 0.075 | 0.5 | Passes |
| Hours on line to cover the littoral blocks, no turns | 12.8928 |   |   |
| Battery sets, at least | 25 | Before turns, take-off and landing |   |
| Pilot positions, at least | 20 | 800 m each way along each shore. The drone must stay in sight; Block S is 1.3 km deep |   |
| Field days, about | 6 | Judgment: 4 to 5 battery sets and 3 to 4 moves a day |   |
| Field cost with fee, before processing | 16128 | 11116.2 | Right-hand figure is all that R2 adds to the August VN-1024 flight |
| Depth seen in August (m) | 1.91 | 4.5 | Murky water limits every camera equally |
| Stitching software | BlockMetric | Matches detail between photos. Open water has none to match |   |
| 3. Free satellites for R3 |   |   |   |
| Satellite | Pixel (m) | Band at 620 nm? | Note |
| Sentinel-2 | 10 to 60 | No | Bands at 560 and 665 nm. Chlorophyll and turbidity only |
| Landsat 8 and 9 | 30 | No | Chlorophyll and turbidity only |
| Free imaging spectrometers (EnMAP, PRISMA, EMIT) | 30 to 60 | Yes | Irregular passes or on request. Cannot be relied on for three dates |
| Sentinel-3 OLCI | 300 | Yes | Near-daily. About ten pixels across the lake; shore pixels are mixed with land |
| Needed | 2.0 or less | Yes | Requirements R3 |
| Sentinel-3 pixels are coarser than R3 allows by | 150 | times |   |
| Satellite figures are public specifications, not from the folder. |   |   |   |

… (6 more sheets in the original file: Software, Cost, Assumptions, Data Secchi, Data Buoy, Data Wells)

## Hollister\_Lake\_recommendation.docx

[Open the file](output/Hollister_Lake_recommendation.docx) · Word document, 104 KB

**To:** Adaeze Snyder, Program Manager, Hollister Lake Watershed Authority. **Copy:** Monique Stephens  
**From:** Airborne Sensing Desk, Pinnacle Range Environmental, Inc. **Date:** September 18, 2026  
**With:** Hollister_Lake_calculations.xlsx

#### Recommendation

**Sign for R1 to R4 at \$144,262.** That is \$5,738 under your ceiling. All five requirements would cost \$156,928, which is \$6,928 over, so R5 is not in the price. It is last in the Board's ranking and is not part of the award.

The work takes five visits between April and September 2027: one flight by our twin-engine aircraft (PR-2), three by our single-engine aircraft (PR-1), and four days by boat.

**Two results will fall short of the award wording:** R1 in the deep part of Block S, and R2 in water deeper than about 2 m. Both need Beverly Ferguson's written consent before that work is done. Please ask her now, and make the agreement conditional on her answer.

| **Need**               | **Instrument and settings**                                                                    | **Carrier**             | **When, 2027**                                     | **Software**                                                                               | **As written?**                              |
|------------------------|------------------------------------------------------------------------------------------------|-------------------------|----------------------------------------------------|--------------------------------------------------------------------------------------------|----------------------------------------------|
| **R1** Bottom and bank | TB-532 green lidar, 400 m above ground. EV-200 echosounder in the deep part of Block S         | PR-2; boat              | April 8 to 14, at winter pool. Boat August 9 to 20 | TrajPoint, HaldenScan, TileLas, EchoVeg. **Renew HydroRefract, \$5,600**                   | Yes, except the deep part of Block S         |
| **R2** Plants          | VN-1024 imaging spectrometer, 800 m, 2x binning, 110 lines per second. EV-200 for deeper water | PR-1; boat              | August 9 to 20                                     | TrajPoint, HyRect, SpectraBench, EchoVeg, ArcGIS Pro. **Buy AirCor Water option, \$4,200** | **No**                                       |
| **R3** Cyano-bacteria  | VN-1024, 1,500 m, 2x binning, 60 lines per second                                              | PR-1                    | July 15 to 26, August 9 to 20, September 7 to 24   | As R2, with the same AirCor option; no EchoVeg                                             | Yes                                          |
| **R4** Seeps           | CL-640 cooled thermal camera, 13 mm lens, 400 m, before dawn                                   | PR-2, same flight as R1 | April 8 to 14                                      | TrajPoint, ThermRad, FrameRect, ArcGIS Pro                                                 | Yes, with loggers moored in the lake         |
| **R5** Docks           | P151 metric camera, 90 mm lens, 800 m                                                          | PR-1, same flight as R2 | August 9 to 20                                     | TrajPoint, AeroTie Metric, ArcGIS Pro                                                      | Not in the price. Photo option: see R5 below |

We hold everything else on this list. The Authority has nothing to buy: your ArcGIS Pro seats open every product. The dates are windows that were open in our bookings on September 1, not promises. Our aviation manager must confirm them before either of us relies on them.

#### The Board's three questions

##### 1. Can one instrument or one deployment cover everything, between October 19 and November 6?

**No.** No single instrument can measure lake bed depth, plant and algae color, water temperature and dock outlines. No single visit works either, because the needs fall in different seasons and R3 alone requires three dates. In the Board's window, none of the five can be done:

- **R1 and R4:** PR-2 is the only aircraft approved for these instruments, and it is in an engine overhaul from October 5 to November 25.

- **R1:** the water is also too murky. The lidar would reach 3.8 m at best and needs 4.7 m.

- **R2:** native plants are down to 22 percent of peak and stonewort to 63 percent. You asked for 75.

- **R3:** the award sets the dates as July 15 to September 30, 2027.

- **R4:** the lake cools through groundwater temperature (about 10.5 °C) in these weeks. Seeps first sink, then have almost no contrast.

- **R5:** seasonal docks must be out by October 18. Only 88 of 1,140 would be there.

(picture: Timeline from October 2026 to October 2027. No requirement has suitable conditions in the October 19 to November 6 window. R1 and R4 share April. R2 and R3 share August.)

When each requirement can be done, October 2026 to October 2027. April serves R1 and R4; August serves R2 and R3.

##### 2. Would the ten-band drone camera do for R2 and R3?

**No for R3, and not for R2 as a whole.** Mr. Spencer is right that we own one, the MX10, and it is a good camera for crops and wetlands.

- **R3:** phycocyanin is recognized by the light it absorbs at 620 nm. The MX10 has bands at 560 and 650 nm and nothing between, so it can show only chlorophyll, and your requirement says that is not enough. One drone would also need about 32 hours of flying to cover Block A. You allow 45 minutes.

- **R2:** the pixel is fine, but the camera sees no deeper into murky water than ours does. The shallow blocks would take at least 20 pilot positions and about six field days, because the drone must stay within 800 m of its pilot. That is about \$16,100 before processing. Adding R2 to the August flight costs \$11,116 in all. The drone could map floating plants in one small bay, but the flight already covers them.

##### 3. Could free satellite images replace the flights for R3?

**No.** You need a 2 m pixel and a band at 620 nm, and no free satellite has both. Sentinel-2 and Landsat have pixels of 10 to 60 m and no 620 nm band. A few free research satellites have the band at 30 to 60 m, but pass irregularly. Sentinel-3 has it with 300 m pixels: about ten across the whole lake, with the beaches and the intake shore blurred into land. Sentinel-3 is useful as a free early warning of a bloom, and worth checking when we choose flight days.

#### What you get for each requirement

##### R1. Bottom and bank: met, except in the deep part of Block S

Timing decides this one. At winter pool the laser has 4.1 m of water to get through, against 4.8 m in summer. Trees are bare and plants are down, and from about April 8 the spring inlet plume has cleared. At 400 m the lidar reaches at least 4.8 m in Blocks W, E and N. It gives 10 points per square metre on land (Quality Level 1 needs 8) and stays above the eye-safe limit of 380 m. At 500 m it would miss Quality Level 1.

**Block S falls short.** The bottom is black muck that returns little light, and the water is murkier. The laser stops at about 2.9 m, or elevation 240.2 m. That leaves about 0.9 km², some 22 percent of the Block S bed. No month reaches 239.0 m there. Early June, the clearest time, would get to about 239.9 m, but the leaves and plants are out by then. **Instead,** the August boat work measures that area by echosounder to within 0.08 m, on lines 75 m apart. The depths are good, but the map between lines is interpolated, not 2 points per square metre.

**Software:** HydroRefract corrects the laser for bending in water. Our copy lapsed in 2025 and cannot read files from the lidar's current firmware. The \$5,600 renewal fixes that, and a new seat at \$11,800 is not needed.

##### R2. Plants: cannot be met as written by any instrument

You need the plants grown and the water clear down to 4.5 m. That never happens in the same month:

|                                          | **June** | **July** | **August** | **September** | **October** | **Needed** |
|------------------------------------------|----------|----------|------------|---------------|-------------|------------|
| Starry stonewort, % of peak              | 14       | 52       | 91         | 100           | 63          | 75         |
| Eurasian watermilfoil, % of peak         | 58       | 92       | 100        | 86            | 41          | 75         |
| Eelgrass and native pondweeds, % of peak | 37       | 84       | 100        | 79            | 22          | 75         |
| Depth a camera can see, mid-lake (m)     | 4.7      | 2.8      | 1.9        | 1.9           | 2.3         | 4.5        |

**Instead, in August, you get two layers:**

- **From the air, to about 1.9 m deep (1.4 m in Block S):** all five classes at a 0.5 m pixel, aimed at 80 percent accuracy. Milfoil and water chestnut that reach the surface are mapped in deeper water too. This covers about 41 percent of the bed down to 4.5 m, but only 23 percent of the depths where stonewort grows.

- **By boat, for the rest:** bottom depth, plant height and plant density on lines 75 m apart, across all four blocks. The echosounder cannot name a species. Stonewort is identified from rake and drop-camera samples and your divers' 168-point survey, so its deep limits will be drawn between points. We cannot promise 80 percent accuracy there.

The aircraft cannot fly slowly enough for a 0.5 m pixel at the spectrometer's finest setting, so 2x binning is required, not a preference. The AirCor Water option removes sun glint and surface reflection. Our present AirCor options are for land.

##### R3. Cyanobacteria: met

Five lines at 1,500 m cover Block A in 39 minutes, with a 0.9 m pixel, below the usual haze. Six lines would take 47 minutes. The VN-1024 records the 620 nm feature directly, and your lab samples calibrate each map. The last flight must be done by **September 24**, not September 30, because the instrument's calibration certificate runs out on September 25.

##### R4. Seeps: met, with your volunteers' help

In early April, groundwater is about 9.6 °C and the lake about 4.6 °C, so seeps are warmer and float. In summer they differ even more but sink out of sight. The 13 mm lens gives a 0.46 m pixel and matches the lidar's width, so one flight does both jobs. The camera alone is accurate only to ±1.0 °C. We correct it with 24 loggers moored at the surface, which we expect to bring it to about ±0.15 °C. We will hold back eight loggers to check this. Your two volunteers and kayak would need to set them out the day before. Our smaller UC-640 thermal camera would smear a seep at aircraft speed.

##### R5. Docks: possible in August, but not within the ceiling

The P151 can share the August R2 flight and give a 3.3 cm pixel. It needs the 90 mm lens; the 50 mm lens gives 6 cm at that height. Leaf-off would not work for you, because the seasonal docks are out of the water. The April lidar will help show walls under the trees.

**A way to keep R5 open:** take the photographs in August for \$1,568, bringing the total to \$145,830, and leave them unprocessed. The price includes \$11,760 for weather standby, and unused days are credited back. If at least \$6,928 comes back after the September flight, processing R5 for \$11,097 fits under the ceiling. Flown later on its own, R5 would cost about \$21,737. If the Board still wants R5, we recommend adding the photographs.

#### Price

| **Visit**             | **What it delivers**                                                              | **Price**     |
|-----------------------|-----------------------------------------------------------------------------------|---------------|
| April, PR-2           | R1 in all blocks; R4                                                              | \$56,426      |
| July, PR-1            | R3, first date                                                                    | \$17,491      |
| August, PR-1          | R3, second date; R2 from the air                                                  | \$28,607      |
| August, boat          | R2 in deeper water; R1 in the deep part of Block S                                | \$14,448      |
| September, PR-1       | R3, third date                                                                    | \$17,491      |
| Software              | HydroRefract renewal \$5,600; AirCor Water option \$4,200                         | \$9,800       |
| **Package, R1 to R4** | **Everything we charge: field work, processing, software, 12 percent management** | **\$144,262** |

The price carries three standby days for PR-2 and two for each PR-1 visit. Beyond those, each day costs \$2,128 for PR-2 or \$896 for PR-1. The \$5,738 left under the ceiling is the only cushion for that, so the agreement should say that no extra day is worked without your approval.

**Software.** Only HydroRefract and the AirCor Water option are charged to you, at cost and without our fee. Each runs for 12 months from the day it is switched on, so we will start HydroRefract in April and AirCor in July. Yearly maintenance on our other packages also falls due before or during the work: TileLas on January 31, HaldenScan on March 12, HyRect on March 31, AirCor itself on April 30, FrameRect on May 31, TrajPoint, ArcGIS Pro and AeroTie Metric on June 30, EchoVeg on July 31 and SpectraBench on August 31. ThermRad renews free on December 31, 2026. We have treated these as our cost.

#### Before you sign

- **Grant officer:** written consent for the echosounder in Block S (R1) and for the two-layer method in R2.

- **Pinnacle Range aviation manager:** confirm all four flight windows. April matters most. PR-2 is open only April 4 to 18, the lake starts to rise on April 15, and there is no second chance before the October 15 field deadline. Our one stand-alone positioning unit (IMU-B) must also be held for this flight, because another job may want it from April 12.

- **Pinnacle Range contracts and software managers:** confirm that the temperature loggers are free of charge (our rate card does not list them) and that yearly maintenance on software we already hold is our cost. The price assumes both.

- **Monique Stephens:** confirm that the divers' plant survey will run August 8 to 14, 2027, and that we may use it. Without it we would add a boat day at \$3,360.

- **The Board:** decide whether to add the R5 photographs.
