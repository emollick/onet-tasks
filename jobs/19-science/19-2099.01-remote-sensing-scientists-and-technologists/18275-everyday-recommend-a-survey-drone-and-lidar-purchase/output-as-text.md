# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FTWD\_Drone\_Evaluation\_Workbook.xlsx

[Open the file](output/FTWD_Drone_Evaluation_Workbook.xlsx) · Excel workbook, 66 KB

**Sheet: Summary**

| Survey drone evaluation: the answer on one page |   |   |   |   |   |
|---|---|---|---|---|---|
| Fillmore-Tortugas Watershed District. Supports the recommendation memo for the December 17, 2026 Board meeting. Soledad Canyon Remote Sensing LLC. |   |   |   |   |   |
| Buy the Highline HX-8 with the Ridgeback 120 lidar, one added battery set, and PointLathe Pro software with its class. It is the only one of the four that meets the District's requirements, the grant terms and the Board's yearly limit together. One item, orthophoto output, needs Highline's written … |   |   |   |   |   |
|   | Caprock VT-6 (camera) | Highline HX-8 (lidar) | Stratton SL-400 (lidar) | Llano M4E (lidar) | Basin &amp; Range (contract) |
| Typical error, open ground, ft (limit 0.20) | 0.0954 | 0.1116 | 0.0873 | 0.1322 | not tested |
| Typical error, grass and brush, ft (limit 0.33) | 1.1042 | 0.2129 | 0.1616 | 0.2439 | not tested |
| Accuracy in brush | FAIL | PASS | PASS | PASS | n/a |
| Biggest site in one morning | PASS | PASS | PASS | PASS | n/a |
| Allowed under the grant (origin) | PASS | PASS | PASS | FAIL | Not eligible |
| Yearly upkeep within \$12,000 | PASS | PASS | FAIL | PASS | n/a |
| What rules it out | Cannot see ground under brush | Nothing | Yearly subscription | Made in China | Costs the most |
| Package price | 53660 | 113300 | 118350 | 41720 | 0 |
| Grant pays | 40245 | 84975 | 88762.5 | 0 | 0 |
| District pays up front | 13415 | 28325 | 29587.5 | 41720 | 0 |
| Upkeep per year, 2028 on | 7435 | 6840 | 20110 | 3592.5 | 0 |
| District upkeep, 5 years | 31245 | 29620 | 82850 | 16382.5 | 0 |
| Crew time, 5 years (37 site visits) | 48100 | 48100 | 48100 | 48100 | 0 |
| Contractor, 5 years | 0 | 0 | 0 | 0 | 315143 |
| District pays, 5 years | 92760 | 106045 | 160538 | 106202 | 315143 |
| Total before grant, 5 years | 133005 | 191020 | 249300 | 106202 | 315143 |
| Sheets |   |   |   |   |   |
| Requirements | every requirement, each system, pass or fail |   |   |   |   |
| Demo results | accuracy from the FT-7 checkpoints |   |   |   |   |
| Demo points | the 77 checkpoints and each system's error |   |   |   |   |
| Flight time | density, photo size, flights and battery clock for every site |   |   |   |   |
| PO list | what to order, who pays, what to settle first |   |   |   |   |
| Quotes | every quoted line and option, take or skip |   |   |   |   |
| Software | the three classification programs |   |   |   |   |
| Five-year cost | first cost, yearly upkeep, year by year |   |   |   |   |
| Program | survey schedule, acres and contractor cost |   |   |   |   |
| What-if | tests of the answer |   |   |   |   |
| Inputs | limits, rates and assumptions (blue cells) |   |   |   |   |

(1 chart on this sheet)

**Sheet: Requirements**

| Each system against Duane's requirements and the grant and Board limits |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Systems shown as they would be bought: PointLathe Pro added where the dealer has no profile editing; Highline with the third battery set. |   |   |   |   |   |   |   |   |   |
| Requirement | Limit | Caprock VT-6 (camera) |   | Highline HX-8 (lidar) |   | Stratton SL-400 (lidar) |   | Llano M4E (lidar) |   |
|   |   | Value | Result | Value | Result | Value | Result | Value | Result |
| Duane's requirements |   |   |   |   |   |   |   |   |   |
| Vertical accuracy, open ground. RMSEz, ft, from the demo | ≤ 0.20 ft | 0.0954 | PASS | 0.1116 | PASS | 0.0873 | PASS | 0.1322 | PASS |
| Vertical accuracy, vegetated (grass + brush). RMSEz, ft, from the demo | ≤ 0.33 ft | 1.1042 | FAIL | 0.2129 | PASS | 0.1616 | PASS | 0.2439 | PASS |
| Point density, pulses per sq m, single pass | ≥ 20 | Not a lidar | n/a | 333.333 | PASS | 133.333 | PASS | 250 | PASS |
| Photo pixel size, inches | ≤ 1 inch | 0.3384 | PASS | 0.5758 | PASS | 0.7402 | PASS | 0.6338 | PASS |
| Orthophoto produced | Color orthophoto | Orthograph Pro makes it | PASS | Quote lists colorized point cloud, not orthophoto | CONFIRM | StrataCloud makes it | PASS | Quote lists colorized point cloud, not orthophoto | CONFIRM |
| Automatic ground routine | Yes | Orthograph Pro / PointLathe | PASS | PointLathe Pro (dealer has none) | PASS | StrataCloud | PASS | PointLathe Pro (dealer has none) | PASS |
| Hand editing in profile view | Yes | PointLathe Pro. Dealer software does polygons only | PASS | PointLathe Pro | PASS | StrataCloud | PASS | PointLathe Pro | PASS |
| Output: LAS/LAZ, GeoTIFF DEM, State Plane Central, NAVD88, US survey ft | For Civil 3D | Via PointLathe | PASS | Via PointLathe | PASS | DEM and ortho; formats and datum not spelled out | CONFIRM | Via PointLathe | PASS |
| Yearly calibration with certificate | Every year | \$650 per visit | PASS | Year 1 in warranty, then \$1,850 | PASS | Year 1 in warranty, then \$2,900 | PASS | \$1,300 per year, Houston | PASS |
| Largest site (FT-3, 415 ac) in one morning, as quoted, hours | ≤ 4.5 hours | 4 | PASS | 4.9833 | FAIL | 1 | PASS | 2.2 | PASS |
| Same, as it would be bought, hours | ≤ 4.5 hours | 4 | PASS | 3.5667 | PASS | 1 | PASS | 2.2 | PASS |
| First round flown by June 15, 2027. Days from latest delivery to June 15 | 8 site mornings | 138 | PASS | 110 | PASS | 68 | PASS | 159 | PASS |
| Grant and Board limits |   |   |   |   |   |   |   |   |   |
| No covered (Chinese) maker, aircraft through software (grant B-6) | None allowed | USA; camera Japan | PASS | USA, Austria, Canada, Japan | PASS | USA, Germany, Canada | PASS | Yunmai, Shenzhen, China. All parts and software | FAIL |
| Package price within the project limit (grant B-1) | ≤ \$125,000 | 53660 | PASS | 113300 | PASS | 118350 | PASS | 41720 | PASS |
| Delivered by (latest, PO December 31), accepted by April 30 (grant B-4) | 2027-04-30 | 2027-01-28 | PASS | 2027-02-25 | PASS | 2027-04-08 | PASS | 2027-01-07 | PASS |
| Yearly upkeep from 2028 (Board limit) | ≤ \$12,000 | 7435 | PASS | 6840 | PASS | 20110 | FAIL | 3592.5 | PASS |
| Fit with what the District has |   |   |   |   |   |   |   |   |   |
| Uses the District's 2023 GNSS base | RINEX 3, 1 to 10 Hz | Base station; format not stated | CONFIRM | RINEX 3, 1 Hz or faster, within 15 km | PASS | RINEX 3, 1 Hz | PASS | RINEX, 1 Hz | PASS |
| Takeoff altitude limit, ft (FT-7 is about 4,400) | ≥ 4,400 | 9800 | PASS | 10000 | PASS | 11500 | PASS | 13000 | PASS |
| Takeoff weight, lb (Part 107 limit) | under 55 | 19.8 | PASS | 46.5 | PASS | 31 | PASS | 20.4 | PASS |
| Dealer wind limit, mph (for planning, no requirement set) | - | 27 | - | 25 | - | 30 | - | 26 | - |
| Requirements failed, as it would be bought |   | Ground under brush | 1 | None. Orthophoto to be confirmed | 0 | Yearly cost | 1 | Country of origin | 1 |
| As quoted versus as bought: Highline's quote alone has two gaps, no ground classification software and one battery set short at Tortugas Main. Both are fixed in the package price (\$9,100 and \$1,950). The "as quoted" time row is shown for information and not counted in the bottom line. |   |   |   |   |   |   |   |   |   |
| Stratton had the best accuracy and fastest flying. It fails on yearly cost: the \$14,800 subscription is over the Board's \$12,000 limit before insurance and calibration, and the sensor's raw data cannot be read without it. Its latest delivery date also leaves only about three weeks to test and … |   |   |   |   |   |   |   |   |   |
| Season test: PASS if at least six weeks remain between latest delivery and June 15 for eight one-morning sites plus training and weather days. Six weeks is my allowance. |   |   |   |   |   |   |   |   |   |

**Sheet: Demo results**

| Demo accuracy at FT-7, against the District's own checkpoints |   |   |   |   |   |
|---|---|---|---|---|---|
| RMSEz is the typical size of the elevation error. Calculated from the Demo points sheet, leaving out CK41A. |   |   |   |   |   |
| Measure | Points used | Caprock VT-6 (camera) | Highline HX-8 (lidar) | Stratton SL-400 (lidar) | Llano M4E (lidar) |
| TYPICAL ERROR (RMSEz), FEET |   |   |   |   |   |
| Open ground | 36 | 0.0954 | 0.1116 | 0.0873 | 0.1322 |
| Vegetated (grass + brush, as Duane specified) | 40 | 1.1042 | 0.2129 | 0.1616 | 0.2439 |
| Grass and low shrub only | 18 | 0.3103 | 0.1656 | 0.1276 | 0.1889 |
| Brush and trees only | 22 | 1.4622 | 0.2449 | 0.1849 | 0.281 |
| Open ground against limit | 0.2 | PASS | PASS | PASS | PASS |
| Vegetated against limit | 0.33 | FAIL | PASS | PASS | PASS |
| AVERAGE ERROR (BIAS), FEET. Plus = reads high |   |   |   |   |   |
| Open ground | 36 | 0.0114 | 0.0219 | -0.0092 | 0.0317 |
| Vegetated (grass + brush, as Duane specified) | 40 | 0.7442 | 0.0825 | 0.052 | 0.098 |
| Grass and low shrub only | 18 | 0.21 | 0.0489 | 0.0294 | 0.0589 |
| Brush and trees only | 22 | 1.1814 | 0.11 | 0.0705 | 0.13 |
| Largest single error, vegetated points (ft, either way) | 40 | 2.65 | 0.52 | 0.36 | 0.69 |
| Dealer's stated open-ground accuracy (ft) | quotes | 0.1 | 0.13 | 0.1 | 0.15 |
| What the brush error means in acre-feet (illustration, not a forecast) |   |   |   |   |   |
| Tortugas Main (FT-3) | Brush acres | Caprock VT-6 (camera) | Highline HX-8 (lidar) | Stratton SL-400 (lidar) | Llano M4E (lidar) |
| False sediment if the FT-7 brush bias held over FT-3's brush (ac-ft) | 228.25 | 269.646 | 25.1075 | 16.0813 | 29.6725 |
| How to read it. All four systems, including the camera, pass on open ground. The camera fails by more than three times the limit once plants are in the way, because a photo shows the top of the salt cedar, not the dirt. The three lidar systems all pass. |   |   |   |   |   |
| Llano passes the field test. What stops it is the grant condition on country of origin, not accuracy. |   |   |   |   |   |
| Even the lidar systems read slightly high in brush (about 0.1 ft for Highline). That is inside Duane's limit, but it is why hand clean-up in profile view matters and why the sediment figures in solid salt cedar should carry a stated uncertainty. |   |   |   |   |   |
| Limits of the test. One site, one day per system, early November. The files do not say who cleaned up each lidar point cloud or with what software, so the District's own results will depend on operator skill. Salt cedar is fuller in May and June. Repeat this same test at FT-7 as the acceptance … |   |   |   |   |   |

**Sheet: Flight time**

| Can each system finish any one site in one morning? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dealer mission settings, less 20% for turns and transit, 12 minutes on the ground between flights, one battery charger at a time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mission settings and coverage | Caprock, as quoted (4 sets) | Highline, as quoted (2 sets) | Highline, with one added set (3 sets) | Stratton, as quoted (2 sets) | Llano, as quoted (3 sets) |   |   |   |   |   |   |   |   |   |   |
| Height above ground (m) | 80 | 60 | 60 | 100 | 60 |   |   |   |   |   |   |   |   |   |   |
| Ground speed (m/s) | 10 | 6 | 6 | 15 | 8 |   |   |   |   |   |   |   |   |   |   |
| Line spacing (m) | 20 | 60 | 60 | 100 | 60 |   |   |   |   |   |   |   |   |   |   |
| Usable swath (m) | n/a | 120 | 120 | 200 | 120 |   |   |   |   |   |   |   |   |   |   |
| Laser pulses per second | n/a | 240000 | 240000 | 400000 | 240000 |   |   |   |   |   |   |   |   |   |   |
| Mission minutes per battery set | 30 | 22 | 22 | 60 | 24 |   |   |   |   |   |   |   |   |   |   |
| Battery sets | 4 | 2 | 3 | 2 | 3 |   |   |   |   |   |   |   |   |   |   |
| Charge minutes per set | 55 | 85 | 85 | 75 | 60 |   |   |   |   |   |   |   |   |   |   |
| Camera pixel pitch (micron) | 3.76 | 3.9 | 3.9 | 3.76 | 3.3 |   |   |   |   |   |   |   |   |   |   |
| Lens (mm) | 35 | 16 | 16 | 20 | 12.3 |   |   |   |   |   |   |   |   |   |   |
| Image width (pixels) | 9504 | 6000 | 6000 | not stated | not stated |   |   |   |   |   |   |   |   |   |   |
| Useful minutes per flight | 24 | 17.6 | 17.6 | 48 | 19.2 |   |   |   |   |   |   |   |   |   |   |
| Acres per flight = speed x spacing x time | 71.1663 | 93.9395 | 93.9395 | 1067.49 | 136.639 |   |   |   |   |   |   |   |   |   |   |
| Pulses per sq m, single pass = pulses / (speed x swath) | n/a | 333.333 | 333.333 | 133.333 | 250 |   |   |   |   |   |   |   |   |   |   |
| Photo pixel on the ground (inches) = pitch x height / lens | 0.3384 | 0.5758 | 0.5758 | 0.7402 | 0.6338 |   |   |   |   |   |   |   |   |   |   |
| Photo side overlap | 0.7551 | 0.3162 | 0.3162 | not stated | not stated |   |   |   |   |   |   |   |   |   |   |
| Flights for the largest site (FT-3) | 6 | 5 | 5 | 1 | 4 |   |   |   |   |   |   |   |   |   |   |
| Finish time at FT-3 (hours) | 4 | 4.9833 | 3.5667 | 1 | 2.2 |   |   |   |   |   |   |   |   |   |   |
| Within the 4.5-hour morning? | PASS | FAIL | PASS | PASS | PASS |   |   |   |   |   |   |   |   |   |   |
| Battery clock: minutes from first launch. A set goes on the charger when it lands; the next launch waits for a charged set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight no. | Caprock<br>launch | land | charged again | Highline 2 sets<br>launch | land | charged again | Highline 3 sets<br>launch | land | charged again | Stratton<br>launch | land | charged again | Llano<br>launch | land | charged again |
| 1 | 0 | 30 | 85 | 0 | 22 | 107 | 0 | 22 | 107 | 0 | 60 | 135 | 0 | 24 | 84 |
| 2 | 42 | 72 | 140 | 34 | 56 | 192 | 34 | 56 | 192 | 72 | 132 | 207 | 36 | 60 | 144 |
| 3 | 84 | 114 | 195 | 107 | 129 | 277 | 68 | 90 | 277 | 144 | 204 | 279 | 72 | 96 | 204 |
| 4 | 126 | 156 | 250 | 192 | 214 | 362 | 107 | 129 | 362 | 216 | 276 | 351 | 108 | 132 | 264 |
| 5 | 168 | 198 | 305 | 277 | 299 | 447 | 192 | 214 | 447 | 288 | 348 | 423 | 144 | 168 | 324 |
| 6 | 210 | 240 | 360 | 362 | 384 | 532 | 277 | 299 | 532 | 360 | 420 | 495 | 204 | 228 | 384 |
| 7 | 252 | 282 | 415 | 447 | 469 | 617 | 362 | 384 | 617 | 432 | 492 | 567 | 264 | 288 | 444 |
| 8 | 294 | 324 | 470 | 532 | 554 | 702 | 447 | 469 | 702 | 504 | 564 | 639 | 324 | 348 | 504 |
| Grey = flights not needed for FT-3. Stratton's dual charger does two sets at once; it needs only one flight anyway. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every site: flights needed and hours from first launch to last landing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Caprock<br>flights | hours | OK? | Highline 2 sets<br>flights | hours | OK? | Highline 3 sets<br>flights | hours | OK? | Stratton<br>flights | hours | OK? | Llano<br>flights | hours | OK? |
| FT-1  Fillmore No. 1  (188 ac) | 3 | 1.9 | PASS | 3 | 2.15 | PASS | 3 | 1.5 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-2  Fillmore No. 2  (142 ac) | 2 | 1.2 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-2A  Fillmore No. 2A (detention)  (46 ac) | 1 | 0.5 | PASS | 1 | 0.3667 | PASS | 1 | 0.3667 | PASS | 1 | 1 | PASS | 1 | 0.4 | PASS |
| FT-3  Tortugas Main  (415 ac) | 6 | 4 | PASS | 5 | 4.9833 | FAIL | 5 | 3.5667 | PASS | 1 | 1 | PASS | 4 | 2.2 | PASS |
| FT-4  Tortugas North  (176 ac) | 3 | 1.9 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-5  Tortugas South  (231 ac) | 4 | 2.6 | PASS | 3 | 2.15 | PASS | 3 | 1.5 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-6  Baylor Draw  (158 ac) | 3 | 1.9 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-7  Soledad Lower  (204 ac) | 3 | 1.9 | PASS | 3 | 2.15 | PASS | 3 | 1.5 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-8  Soledad Upper  (97 ac) | 2 | 1.2 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 1 | 0.4 | PASS |
| FT-9  Achenbach  (73 ac) | 2 | 1.2 | PASS | 1 | 0.3667 | PASS | 1 | 0.3667 | PASS | 1 | 1 | PASS | 1 | 0.4 | PASS |
| FT-10  Pena Blanca  (264 ac) | 4 | 2.6 | PASS | 3 | 2.15 | PASS | 3 | 1.5 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| FT-11  Bishop Cap  (118 ac) | 2 | 1.2 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 1 | 0.4 | PASS |
| FT-12  Old Mesa Debris Basin  (31 ac) | 1 | 0.5 | PASS | 1 | 0.3667 | PASS | 1 | 0.3667 | PASS | 1 | 1 | PASS | 1 | 0.4 | PASS |
| FT-14  Talavera  (167 ac) | 3 | 1.9 | PASS | 2 | 0.9333 | PASS | 2 | 0.9333 | PASS | 1 | 1 | PASS | 2 | 1 | PASS |
| Check: Highline 2 sets at FT-3, last flight cut short to the acres left (hours) | 4.7698 | FAIL |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: Highline 3 sets, one set dies at FT-3 = same as 2 sets (hours) | 4.9833 | FAIL |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highline as quoted misses the morning at one site only, Tortugas Main. The flying is not the problem (5 flights, about 2.6 hours if batteries were unlimited). The wait is for batteries: 85 minutes per set, one at a time. One added set (option O-1, \$1,950) brings it to about 3.6 hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Density assumes every pulse falls inside the usable swath. If the scanner sweeps a full circle and only a quarter lands in the 90-degree swath, Highline is still about 83 per sq m, four times the requirement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Photo overlap at Highline's settings is about 32% side to side. That is enough to drape photos on a lidar surface, but not enough for a photo-only model, so the orthophoto must be built on the lidar ground surface. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: PO list**

| What goes on the purchase orders |   |   |   |   |   |
|---|---|---|---|---|---|
| Two purchase orders. Issue neither until the "before you sign" items are in the file. |   |   |   |   |   |
| PO 1.  Highline UAS Integrators, Grand Junction, CO.  Quotation Q-5527 rev B |   |   |   |   |   |
| Line | Description | Qty | Unit \$ | Extended \$ | Grant clause |
| 10 | HX-8 coaxial multirotor, controller, transit cases, charger, 2 battery sets | 1 | 31500 | 31500 | B-2(a) |
| 20 | Ridgeback 120 lidar payload: scanner, tactical IMU, dual-antenna GNSS, built-in 24 MP camera | 1 | 58900 | 58900 | B-2(a) |
| 30 | TrackLine trajectory software, perpetual, 1 seat, 12 months of maintenance | 1 | 6400 | 6400 | B-2(b), (e) |
| 40 | Training on site, 1 day classroom, 2 days flying and processing, 2 students | 1 | 4800 | 4800 | B-2(c) |
| 50 | Insured freight | 1 | 650 | 650 | B-2(d) |
| O-1 | HX-8 battery set (third set) | 1 | 1950 | 1950 | B-2(a) |
|   | PO 1 total |   |   | 104200 |   |
| PO 2.  Rio Abajo Geospatial Software, Albuquerque, NM.  Quotation RA-8841 |   |   |   |   |   |
| Line | Description | Qty | Unit \$ | Extended \$ | Grant clause |
| PLP | PointLathe Pro, perpetual, 1 seat, floating license, 12 months maintenance | 1 | 7900 | 7900 | B-2(b), (e) |
| CLS | PointLathe Pro live online class, 2 days, up to 2 people | 1 | 1200 | 1200 | B-2(c) |
|   | PO 2 total |   |   | 9100 |   |
| Who pays |   |   |   |   |   |
|   | Both purchase orders |   |   | 113300 |   |
|   | Grant reimburses (75%) |   |   | 84975 |   |
|   | District pays (25%, cash) |   |   | 28325 |   |
|   | Room left under the \$125,000 project limit |   |   | 11700 |   |
|   | Cash the District must front until the Fund reimburses |   |   | 113300 |   |
| Before you sign |   |   |   |   |   |
| 1.  Origin statement. Get Highline's notarized statement of origin in the file first; B-6 requires it before the PO. Ask that it name the TrackLine software as well as the aircraft, radio, controller, sensor and camera. |   |   |   |   |   |
| 2.  Orthophoto. The quote does not say which program assembles the color orthophoto. TrackLine is listed as making a colorized point cloud only. Get Highline to confirm in writing that the price includes orthophoto GeoTIFF at 1 inch or finer. If not, add software before the PO goes out (B-8 makes … |   |   |   |   |   |
| 3.  Payment terms. The quote asks 30% with order. Ask for no deposit, net 30 after the acceptance flight; the quote says other terms are available to public agencies. |   |   |   |   |   |
| 4.  Purchasing rules. Confirm the District's written procedures allow a purchase this size on written quotes (B-5 and 2 CFR 200.317-327). File the reason for not taking the lowest price; the memo states it. |   |   |   |   |   |
| 5.  Revised quote. Ask Highline to reissue with the third battery set on it, freight unchanged. |   |   |   |   |   |
| 6.  Acceptance. Write into PO 1: re-fly FT-7 over the same checkpoints, District crew processing, 0.20 ft open and 0.33 ft vegetated or better, all done by April 30, 2027. |   |   |   |   |   |

**Sheet: Quotes**

| Every quoted line and option |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prices as quoted. "Buy" is what goes on the purchase orders. "Skip" lines are not bought. |   |   |   |   |   |   |   |   |
| Supplier | Line | Description | Qty | Unit \$ | Extended \$ | Buy qty | Buy \$ | Decision and reason |
| Caprock | 1 | VT-6 Surveyor quadcopter, PPK, controller, case, charger, 2 battery sets | 1 | 20350 | 20350 | 0 | 0 | Not selected |
| Caprock | 2 | SX61 61 MP mapping camera, 35 mm lens, gimbal | 1 | 13850 | 13850 | 0 | 0 | Not selected |
| Caprock | 3 | Additional VT-6 battery set | 2 | 1180 | 2360 | 0 | 0 | Not selected |
| Caprock | 4 | Orthograph Pro photogrammetry software, 12 months | 1 | 4350 | 4350 | 0 | 0 | Not selected. Fallback only if Highline cannot confirm orthophoto output (see PO list) |
| Caprock | 5 | Operator training, 2 days | 1 | 3200 | 3200 | 0 | 0 | Not selected |
| Caprock | 6 | Freight | 1 | 450 | 450 | 0 | 0 | Not selected |
| Highline | 10 | HX-8 multirotor, controller, transit cases, charger, 2 battery sets | 1 | 31500 | 31500 | 1 | 31500 | BUY |
| Highline | 20 | Ridgeback 120 lidar payload with IMU, GNSS, built-in 24 MP camera | 1 | 58900 | 58900 | 1 | 58900 | BUY |
| Highline | 30 | TrackLine trajectory software, perpetual, 1 seat, 12 months maintenance | 1 | 6400 | 6400 | 1 | 6400 | BUY. District has no trajectory / PPK software. Also does the strip adjustment PointLathe lacks |
| Highline | 40 | Training on site, 3 days, 2 students | 1 | 4800 | 4800 | 1 | 4800 | BUY. Neither pilot has run lidar |
| Highline | 50 | Insured freight | 1 | 650 | 650 | 1 | 650 | BUY |
| Highline | O-1 | HX-8 battery set (option) | 0 | 1950 | 0 | 1 | 1950 | BUY ONE. Needed to finish Tortugas Main in a morning |
| Highline | O-2 | GB-3 GNSS base receiver (option) | 0 | 9800 | 0 | 0 | 0 | SKIP. The 2023 base already logs what Highline needs. A duplicate is not grant-eligible (B-3) |
| Highline | O-3 | Annual calibration with certificate (option) | 0 | 1850 | 0 | 0 | 0 | NOT NOW. Year 1 is under warranty. Budget it yearly from 2028; not grant-eligible |
| Highline | O-4 | Shield care plan (option) | 0 | 3900 | 0 | 0 | 0 | SKIP. \$2,050 a year more than O-3. Affordable under the cap; can be reconsidered before 2028 |
| Highline | O-5 | MC45 stand-alone 45 MP camera (option) | 0 | 7900 | 0 | 0 | 0 | SKIP. Built-in camera gives 0.58-inch pixels; requirement is 1 inch |
| Highline | O-6 | TrackLine maintenance renewal (option) | 0 | 1150 | 0 | 0 | 0 | NOT NOW. First 12 months included. Budget it yearly from 2028; not grant-eligible |
| Stratton | 1 | Kestrel VTOL, ground station, 2 battery sets, dual charger | 1 | 43800 | 43800 | 0 | 0 | Not selected |
| Stratton | 2 | SL-400 lidar sensor, IMU/GNSS, 26 MP camera | 1 | 52600 | 52600 | 0 | 0 | Not selected |
| Stratton | 3 | StrataCloud Desktop, 12-month subscription | 1 | 14800 | 14800 | 0 | 0 | Not selected |
| Stratton | 4 | Operator course, 4 days, 2 students | 1 | 6200 | 6200 | 0 | 0 | Not selected |
| Stratton | 5 | Shipping and insurance | 1 | 950 | 950 | 0 | 0 | Not selected |
| Stratton | A | StrataCloud renewal, per year from month 13 (option) | 0 | 14800 | 0 | 0 | 0 | Required to read the sensor's data. By itself over the \$12,000 cap |
| Stratton | B | Annual calibration, from year 2 (option) | 0 | 2900 | 0 | 0 | 0 | Not selected |
| Stratton | C | Stratton Care, from year 2 (option) | 0 | 5600 | 0 | 0 | 0 | Not selected |
| Stratton | D | Spare Kestrel battery set (option) | 0 | 2400 | 0 | 0 | 0 | Not selected |
| Llano | 1 | Yunmai M4E quadcopter, RC, case, charging station, 2 battery sets | 1 | 14600 | 14600 | 0 | 0 | Barred by grant term B-6 |
| Llano | 2 | Yunmai L2R lidar payload, 20 MP camera | 1 | 13900 | 13900 | 0 | 0 | Barred by grant term B-6 |
| Llano | 3 | Extra M4E battery set | 1 | 720 | 720 | 0 | 0 | Barred by grant term B-6 |
| Llano | 4 | Yunmai TerraWorks software, perpetual | 1 | 1900 | 1900 | 0 | 0 | Barred by grant term B-6 (operating software is covered too) |
| Llano | 5 | Training, 1 day | 1 | 1500 | 1500 | 0 | 0 | Not selected |
| Llano | - | Calibration check with certificate, per year (option) | 0 | 1300 | 0 | 0 | 0 | Not selected |
| Llano | - | Yunmai Care, per year (option) | 0 | 1150 | 0 | 0 | 0 | Not selected |
| Rio Abajo | PLP | PointLathe Pro, perpetual, 1 seat, 12 months maintenance | 0 | 7900 | 0 | 1 | 7900 | BUY. See Software sheet |
| Rio Abajo | CLS | PointLathe Pro live online class, 2 days, up to 2 people | 0 | 1200 | 0 | 1 | 1200 | BUY ONE. Covers both people. Neither has classified a point cloud |
| Rio Abajo | VOL | PointLathe Volumes module | 0 | 1200 | 0 | 0 | 0 | SKIP. Duane does stage-storage in Civil 3D |
| Rio Abajo | MNT | PointLathe maintenance, per year from year 2 | 0 | 1580 | 0 | 0 | 0 | NOT NOW. First 12 months included. Budget from 2028 |
| Rio Abajo | TFS | TerraForge Suite, perpetual | 0 | 13500 | 0 | 0 | 0 | SKIP. Costs more and needs a CAD license the District does not have |
| Rio Abajo | CG | CloudGrade, per year | 0 | 4900 | 0 | 0 | 0 | SKIP. No hand editing |
| Check: my line totals against the total printed on each quote |   |   |   |   |   |   |   |   |
| Supplier |   |   |   | Printed total | Line total |   | Match? |   |
| Caprock |   |   |   | 44560 | 44560 |   | Yes |   |
| Highline |   |   |   | 102250 | 102250 |   | Yes |   |
| Stratton |   |   |   | 118350 | 118350 |   | Yes |   |
| Llano |   |   |   | 32620 | 32620 |   | Yes |   |

**Sheet: Software**

| Point cloud classification software (Rio Abajo RA-8841) |   |   |   |
|---|---|---|---|
| One seat. Five years of cost, 2027-2031. |   |   |   |
|   | TerraForge Suite | PointLathe Pro  (BUY) | CloudGrade |
| Automatic ground routine | Yes | Yes, with saved presets per site | Yes, 3 presets |
| Hand editing in profile view (required) | PASS | PASS | FAIL. Corrections by request, 3 business days |
| Runs with what the District owns | No. Needs a host CAD license; does not run inside Civil 3D | Yes. Workstation has 64 GB RAM, 12 GB graphics (needs 32 / 8) | Yes, but every point cloud must be uploaded |
| Strip adjustment | Yes | No. TrackLine does it | No. TrackLine does it |
| Output: LAS/LAZ and GeoTIFF for Civil 3D | Yes, plus DXF and LandXML | Yes, plus DXF and LandXML | LAZ and GeoTIFF only |
| Typical learning time | 2 to 3 weeks | 3 to 4 days | Half a day |
| License, first year | 13500 | 7900 | 4900 |
| Class for two people | 3900 | 1200 | 0 |
| Host CAD license, per year from year 1 | 2100 | 0 | 0 |
| Maintenance or subscription, per year from year 2 | 2700 | 1580 | 4900 |
| Five-year cost | 38700 | 15420 | 24500 |
| PointLathe Pro meets the requirement, costs the least of the three over five years, and is the quicker to learn of the two that allow hand editing. If maintenance lapses the program keeps running. The quote offers fixed or floating at the same price; take floating so Duane and the tech can trade … |   |   |   |

**Sheet: Five-year cost**

| Five-year cost, 2027-2031 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Flat dollars, no resale value. All systems priced as a working package, including software to clean up the ground surface. |   |   |   |   |   |   |
| A.  First cost |   |   |   |   |   |   |
|   | Caprock VT-6 (camera) | Highline HX-8 (lidar) | Stratton SL-400 (lidar) | Llano M4E (lidar) |   |   |
| System as quoted | 44560 | 102250 | 118350 | 32620 |   |   |
| Added battery set (Highline O-1) | 0 | 1950 | 0 | 0 |   |   |
| PointLathe Pro | 7900 | 7900 | 0 | 7900 |   |   |
| PointLathe class | 1200 | 1200 | 0 | 1200 |   |   |
| Package price | 53660 | 113300 | 118350 | 41720 |   |   |
| Grant-eligible? | Yes | Yes | Yes | No |   |   |
| Grant pays | 40245 | 84975 | 88762.5 | 0 |   |   |
| District pays up front | 13415 | 28325 | 29587.5 | 41720 |   |   |
| B.  Yearly upkeep (counts against the \$12,000 Board limit) |   |   |   |   |   |   |
|   | Caprock VT-6 (camera) | Highline HX-8 (lidar) | Stratton SL-400 (lidar) | Llano M4E (lidar) |   |   |
| Hull insurance, every year | 855 | 2260 | 2410 | 712.5 |   |   |
| Yearly calibration with certificate | 650 | 1850 | 2900 | 1300 |   |   |
| Dealer software renewal or maintenance, from year 2 | 4350 | 1150 | 14800 | 0 |   |   |
| PointLathe maintenance, from year 2 | 1580 | 1580 | 0 | 1580 |   |   |
| Full yearly upkeep, 2028 on | 7435 | 6840 | 20110 | 3592.5 |   |   |
| Within \$12,000? | PASS | PASS | FAIL | PASS |   |   |
| First year calibration is charged (1 = 2027, 2 = 2028) | 1 | 2 | 2 | 1 |   |   |
| C.  Year by year |   |   |   |   |   |   |
| Caprock VT-6 (camera) | 2027 | 2028 | 2029 | 2030 | 2031 | 5 years |
| Purchase | 53660 | 0 | 0 | 0 | 0 | 53660 |
| Less grant | -40245 | 0 | 0 | 0 | 0 | -40245 |
| Hull insurance | 855 | 855 | 855 | 855 | 855 | 4275 |
| Calibration | 650 | 650 | 650 | 650 | 650 | 3250 |
| Dealer software | 0 | 4350 | 4350 | 4350 | 4350 | 17400 |
| PointLathe maintenance | 0 | 1580 | 1580 | 1580 | 1580 | 6320 |
| Field crew | 7040 | 6160 | 6160 | 8800 | 4400 | 32560 |
| Office processing | 3360 | 2940 | 2940 | 4200 | 2100 | 15540 |
| District pays, total | 25320 | 16535 | 16535 | 20435 | 13935 | 92760 |
| Total cost before grant | 65565 | 16535 | 16535 | 20435 | 13935 | 133005 |
| Highline HX-8 (lidar) | 2027 | 2028 | 2029 | 2030 | 2031 | 5 years |
| Purchase | 113300 | 0 | 0 | 0 | 0 | 113300 |
| Less grant | -84975 | 0 | 0 | 0 | 0 | -84975 |
| Hull insurance | 2260 | 2260 | 2260 | 2260 | 2260 | 11300 |
| Calibration | 0 | 1850 | 1850 | 1850 | 1850 | 7400 |
| Dealer software | 0 | 1150 | 1150 | 1150 | 1150 | 4600 |
| PointLathe maintenance | 0 | 1580 | 1580 | 1580 | 1580 | 6320 |
| Field crew | 7040 | 6160 | 6160 | 8800 | 4400 | 32560 |
| Office processing | 3360 | 2940 | 2940 | 4200 | 2100 | 15540 |
| District pays, total | 40985 | 15940 | 15940 | 19840 | 13340 | 106045 |
| Total cost before grant | 125960 | 15940 | 15940 | 19840 | 13340 | 191020 |
| Stratton SL-400 (lidar) | 2027 | 2028 | 2029 | 2030 | 2031 | 5 years |
| Purchase | 118350 | 0 | 0 | 0 | 0 | 118350 |
| Less grant | -88762.5 | 0 | 0 | 0 | 0 | -88762.5 |
| Hull insurance | 2410 | 2410 | 2410 | 2410 | 2410 | 12050 |
| Calibration | 0 | 2900 | 2900 | 2900 | 2900 | 11600 |
| Dealer software | 0 | 14800 | 14800 | 14800 | 14800 | 59200 |
| PointLathe maintenance | 0 | 0 | 0 | 0 | 0 | 0 |
| Field crew | 7040 | 6160 | 6160 | 8800 | 4400 | 32560 |
| Office processing | 3360 | 2940 | 2940 | 4200 | 2100 | 15540 |
| District pays, total | 42397.5 | 29210 | 29210 | 33110 | 26610 | 160538 |
| Total cost before grant | 131160 | 29210 | 29210 | 33110 | 26610 | 249300 |
| Llano M4E (lidar) | 2027 | 2028 | 2029 | 2030 | 2031 | 5 years |
| Purchase | 41720 | 0 | 0 | 0 | 0 | 41720 |
| Less grant | 0 | 0 | 0 | 0 | 0 | 0 |
| Hull insurance | 712.5 | 712.5 | 712.5 | 712.5 | 712.5 | 3562.5 |
| Calibration | 1300 | 1300 | 1300 | 1300 | 1300 | 6500 |

… (9 more rows in the original file)

**Sheet: Program**

| Survey program 2027-2031 and what Basin &amp; Range would cost |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sites, acres and schedule from Duane's program workbook. 1 = survey due that year. |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Built | Hazard | Survey acres | Brush / tree cover | 2027 | 2028 | 2029 | 2030 | 2031 | Visits |
| FT-1 | Fillmore No. 1 | 1961 | High | 188 | 0.35 | 1 | 1 | 1 | 1 | 1 | 5 |
| FT-2 | Fillmore No. 2 | 1961 | High | 142 | 0.3 | 1 |   | 1 |   | 1 | 3 |
| FT-2A | Fillmore No. 2A (detention) | 1974 | Low | 46 | 0.15 | 1 |   |   | 1 |   | 2 |
| FT-3 | Tortugas Main | 1963 | High | 415 | 0.55 | 1 | 1 | 1 | 1 | 1 | 5 |
| FT-4 | Tortugas North | 1963 | Significant | 176 | 0.4 |   | 1 |   | 1 |   | 2 |
| FT-5 | Tortugas South | 1964 | High | 231 | 0.45 | 1 |   | 1 |   | 1 | 3 |
| FT-6 | Baylor Draw | 1966 | Significant | 158 | 0.25 |   | 1 |   | 1 |   | 2 |
| FT-7 | Soledad Lower | 1966 | High | 204 | 0.5 | 1 | 1 | 1 | 1 | 1 | 5 |
| FT-8 | Soledad Upper | 1967 | Significant | 97 | 0.2 | 1 |   |   | 1 |   | 2 |
| FT-9 | Achenbach | 1968 | Low | 73 | 0.15 |   |   | 1 |   |   | 1 |
| FT-10 | Pena Blanca | 1970 | Significant | 264 | 0.3 |   | 1 |   | 1 |   | 2 |
| FT-11 | Bishop Cap | 1971 | Low | 118 | 0.2 |   |   | 1 |   |   | 1 |
| FT-12 | Old Mesa Debris Basin | 1958 | Low | 31 | 0.1 | 1 |   |   | 1 |   | 2 |
| FT-14 | Talavera | 1982 | High | 167 | 0.4 |   | 1 |   | 1 |   | 2 |
| All sites |   |   |   | 2310 |   | 8 | 7 | 7 | 10 | 5 | 37 |
| Acres due |   |   |   |   |   | 1354 | 1572 | 1371 | 1746 | 1180 | 7223 |
| Keep contracting with Basin &amp; Range |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | 2027 | 2028 | 2029 | 2030 | 2031 | 5 years |
| Mobilization |   |   |   |   |   | 3800 | 3800 | 3800 | 3800 | 3800 | 19000 |
| Acres x rate |   |   |   |   |   | 55514 | 64452 | 56211 | 71586 | 48380 | 296143 |
| Total |   |   |   |   |   | 59314 | 68252 | 60011 | 75386 | 52180 | 315143 |
| What Basin &amp; Range has billed (paid invoices, re-added as a check) |   |   |   |   |   |   |   |   |   |   |   |
| Year | Sites flown |   | Invoice | Acres | Mobiliz. | Rate | Invoice |   | Recalc. |   | Match? |
| 2022 | FT-1, 3, 5, 7 |   | BR-2207 | 1038 | 3200 | 34 | 38492 |   | 38492 |   | Yes |
| 2023 | FT-1, 2, 3, 4, 7, 14 |   | BR-2319 | 1292 | 3200 | 36 | 49712 |   | 49712 |   | Yes |
| 2024 | FT-1, 3, 5, 6, 7 |   | BR-2411 | 1196 | 3500 | 38 | 48948 |   | 48948 |   | Yes |
| 2025 | FT-1, 3, 7, 10, 11 |   | BR-2508 | 1189 | 3500 | 39.5 | 50465.5 |   | 50465.5 |   | Yes |
| 2026 | FT-1, 2, 3, 7, 8 |   | BR-2615 | 1046 | 3800 | 41 | 46686 |   | 46686 |   | Yes |
| Why the contract figure is higher than past bills: the 2027-2031 program calls for 5 to 10 sites a year (1,180 to 1,746 acres), against 4 to 6 sites in 2022-2026. Contracted surveys cannot be charged to the grant (B-3). Duane's notes say the 2023 contractor left salt cedar in the surface (31 ac-ft … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What-if**

| Does the answer hold if something changes? |   |   |   |   |   |
|---|---|---|---|---|---|
| Highline package compared with contracting, five years, District dollars after the grant. |   |   |   |   |   |
| Case | District up front | Upkeep per year, 2028 on | District, 5 years | Saved against contracting | Remark |
| Recommended package | 28325 | 6840 | 106045 | 209098 | Base case |
| Add orthophoto software (Orthograph Pro, \$4,350 a year) | 29412.5 | 11190 | 124532 | 190610 | Only if Highline cannot confirm orthophoto output. Project total \$117,650, still under the grant limit |
| Shield care plan in place of plain calibration | 28325 | 8890 | 114245 | 200898 | Adds repair labor and a 3-day loaner |
| Both of the above | 29412.5 | 13240 | 132732 | 182410 | Over the \$12,000 limit. Cannot have both |
| A second added battery set (four in all) | 28812.5 | 6840 | 106532 | 208610 | Cover if one set fails. Not required |
| Office work takes three days per site, not one | 28325 | 6840 | 137125 | 178018 | Crew is new to lidar; likely for the first season, not all five years |
| No grant at all | 113300 | 6840 | 191020 | 124123 | Still less than contracting |
| How cheap would Basin &amp; Range have to be? |   |   |   |   |   |
| Rate per acre at which contracting equals buying (2026 rate is \$41.00) | 12.0511 |   |   |   |   |
| Cost to have Basin &amp; Range fly Tortugas Main alone, if the drone were down | 20815 |   |   |   |   |

**Sheet: Demo points**

| FT-7 demo checkpoints, November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Error = system elevation minus GNSS elevation, in feet. Positive means the system read too high (plants left in the surface). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Northing ft | Easting ft | GNSS elev ft | Cover | Caprock z | Highline z | Stratton z | Llano z | Use? | Caprock error | Highline error | Stratton error | Llano error | Field remark |
| CK01 | 462663 | 1,515,736.13 | 4389.41 | OPEN | 4389.34 | 4389.36 | 4389.38 | 4389.29 | Yes | -0.07 | -0.05 | -0.03 | -0.12 | caliche |
| CK02 | 464176 | 1,514,604.57 | 4381.96 | OPEN | 4382.2 | 4382.1 | 4382.1 | 4382.11 | Yes | 0.24 | 0.14 | 0.14 | 0.15 | bare |
| CK03 | 462369 | 1,513,157.17 | 4374.56 | BRUSH | 4376.76 | 4374.77 | 4374.54 | 4374.8 | Yes | 2.2 | 0.21 | -0.02 | 0.24 | salt cedar |
| CK04 | 462844 | 1,512,544.94 | 4367.76 | GRASS | 4368.25 | 4367.99 | 4367.77 | 4367.68 | Yes | 0.49 | 0.23 | 0.01 | -0.08 | low creosote |
| CK05 | 462389 | 1,515,237.39 | 4395.85 | OPEN | 4395.89 | 4395.87 | 4395.87 | 4395.79 | Yes | 0.04 | 0.02 | 0.02 | -0.06 | borrow area |
| CK06 | 463969 | 1,513,129.84 | 4378.38 | OPEN | 4378.3 | 4378.34 | 4378.42 | 4378.53 | Yes | -0.08 | -0.04 | 0.04 | 0.15 | caliche |
| CK07 | 462347 | 1,513,797.63 | 4372.25 | GRASS | 4372.56 | 4372.44 | 4372.32 | 4372.57 | Yes | 0.31 | 0.19 | 0.07 | 0.32 | tobosa |
| CK08 | 462822 | 1,515,977.72 | 4391.59 | OPEN | 4391.73 | 4391.57 | 4391.63 | 4391.72 | Yes | 0.14 | -0.02 | 0.04 | 0.13 | crest road |
| CK09 | 462791 | 1,514,295.04 | 4390.68 | OPEN | 4390.85 | 4390.75 | 4390.62 | 4390.94 | Yes | 0.17 | 0.07 | -0.06 | 0.26 | crest road |
| CK10 | 462592 | 1,513,432.38 | 4374.36 | GRASS | 4374.69 | 4374.26 | 4374.48 | 4374.42 | Yes | 0.33 | -0.1 | 0.12 | 0.06 | low creosote |
| CK11 | 463660 | 1,513,464.77 | 4373.45 | BRUSH | 4374.24 | 4373.32 | 4373.32 | 4373.75 | Yes | 0.79 | -0.13 | -0.13 | 0.3 |   |
| CK12 | 463720 | 1,513,390.58 | 4388.76 | OPEN | 4388.82 | 4388.92 | 4388.71 | 4388.68 | Yes | 0.06 | 0.16 | -0.05 | -0.08 | bare |
| CK13 | 462314 | 1,513,227.16 | 4388.71 | OPEN | 4388.55 | 4388.68 | 4388.61 | 4388.9 | Yes | -0.16 | -0.03 | -0.1 | 0.19 |   |
| CK14 | 463286 | 1,513,073.46 | 4371.07 | BRUSH | 4372.07 | 4371.28 | 4370.86 | 4371.14 | Yes | 1 | 0.21 | -0.21 | 0.07 | salt cedar |
| CK15 | 464215 | 1,514,945.30 | 4383.37 | BRUSH | 4384.88 | 4383.46 | 4383.54 | 4383.42 | Yes | 1.51 | 0.09 | 0.17 | 0.05 | mesquite |
| CK16 | 462764 | 1,512,717.18 | 4380.17 | OPEN | 4380.15 | 4380.21 | 4380.07 | 4380.33 | Yes | -0.02 | 0.04 | -0.1 | 0.16 | spillway apron |
| CK17 | 462986 | 1,512,611.77 | 4366.82 | BRUSH | 4368.42 | 4366.85 | 4367.09 | 4366.63 | Yes | 1.6 | 0.03 | 0.27 | -0.19 |   |
| CK18 | 464071 | 1,513,248.45 | 4372.46 | OPEN | 4372.47 | 4372.41 | 4372.53 | 4372.3 | Yes | 0.01 | -0.05 | 0.07 | -0.16 | bare |
| CK19 | 462885 | 1,513,662.73 | 4378.94 | OPEN | 4378.87 | 4379.02 | 4378.82 | 4379 | Yes | -0.07 | 0.08 | -0.12 | 0.06 | bare |
| CK20 | 464318 | 1,513,878.66 | 4386.2 | OPEN | 4386.06 | 4386.19 | 4386.44 | 4386.37 | Yes | -0.14 | -0.01 | 0.24 | 0.17 |   |
| CK21 | 462471 | 1,514,537.81 | 4378.02 | BRUSH | 4378.54 | 4378.02 | 4378.35 | 4377.91 | Yes | 0.52 | 0 | 0.33 | -0.11 | mesquite |
| CK22 | 463101 | 1,516,000.58 | 4386.95 | OPEN | 4387.02 | 4386.85 | 4387.09 | 4386.9 | Yes | 0.07 | -0.1 | 0.14 | -0.05 |   |
| CK23 | 464072 | 1,515,218.24 | 4382.37 | GRASS | 4382.81 | 4382.45 | 4382.13 | 4382.35 | Yes | 0.44 | 0.08 | -0.24 | -0.02 | tobosa |
| CK24 | 463053 | 1,514,868.86 | 4379.43 | BRUSH | 4380.3 | 4378.91 | 4379.47 | 4379.54 | Yes | 0.87 | -0.52 | 0.04 | 0.11 | salt cedar, dense |
| CK25 | 463480 | 1,515,434.66 | 4382.99 | GRASS | 4383.09 | 4382.78 | 4383.03 | 4382.83 | Yes | 0.1 | -0.21 | 0.04 | -0.16 | snakeweed |
| CK26 | 464165 | 1,515,950.70 | 4386.06 | BRUSH | 4388.22 | 4385.91 | 4385.94 | 4386.4 | Yes | 2.16 | -0.15 | -0.12 | 0.34 | salt cedar |
| CK27 | 464201 | 1,514,687.44 | 4382.71 | GRASS | 4382.53 | 4382.74 | 4382.79 | 4382.84 | Yes | -0.18 | 0.03 | 0.08 | 0.13 | grama |
| CK28 | 462961 | 1,513,266.33 | 4374.85 | GRASS | 4374.62 | 4374.6 | 4374.76 | 4375.09 | Yes | -0.23 | -0.25 | -0.09 | 0.24 | grama |
| CK29 | 463219 | 1,513,055.50 | 4370.58 | GRASS | 4371.1 | 4370.81 | 4370.55 | 4371.03 | Yes | 0.52 | 0.23 | -0.03 | 0.45 | snakeweed |
| CK30 | 464204 | 1,516,096.79 | 4393.19 | GRASS | 4393.1 | 4392.98 | 4393.36 | 4393.11 | Yes | -0.09 | -0.21 | 0.17 | -0.08 | snakeweed |
| CK31 | 463076 | 1,513,445.73 | 4385.13 | OPEN | 4385.14 | 4385.13 | 4385.19 | 4385.19 | Yes | 0.01 | 0 | 0.06 | 0.06 | bare |
| CK32 | 462307 | 1,516,079.59 | 4386.34 | BRUSH | 4388.26 | 4386.39 | 4386.09 | 4386.07 | Yes | 1.92 | 0.05 | -0.25 | -0.27 | salt cedar, dense |
| CK33 | 463883 | 1,514,224.86 | 4378.87 | BRUSH | 4381.52 | 4378.9 | 4379.23 | 4379.3 | Yes | 2.65 | 0.03 | 0.36 | 0.43 | salt cedar, dense |
| CK34 | 463026 | 1,515,994.23 | 4384.14 | OPEN | 4384.14 | 4383.88 | 4384.17 | 4384.26 | Yes | 0 | -0.26 | 0.03 | 0.12 | crest road |
| CK35 | 462774 | 1,513,659.38 | 4382.13 | OPEN | 4382.08 | 4382.35 | 4382 | 4382.12 | Yes | -0.05 | 0.22 | -0.13 | -0.01 |   |
| CK36 | 464151 | 1,515,648.66 | 4384.58 | OPEN | 4384.6 | 4384.65 | 4384.64 | 4384.8 | Yes | 0.02 | 0.07 | 0.06 | 0.22 | spillway apron |
| CK37 | 463506 | 1,514,020.44 | 4378.36 | GRASS | 4378.44 | 4378.37 | 4378.12 | 4378.42 | Yes | 0.08 | 0.01 | -0.24 | 0.06 | grama |
| CK38 | 464483 | 1,513,104.90 | 4371 | BRUSH | 4370.99 | 4371.08 | 4370.85 | 4371.31 | Yes | -0.01 | 0.08 | -0.15 | 0.31 | mesquite hummock |
| CK39 | 463125 | 1,515,615.90 | 4399.65 | OPEN | 4399.64 | 4399.82 | 4399.54 | 4399.61 | Yes | -0.01 | 0.17 | -0.11 | -0.04 | spillway apron |
| CK40 | 463136 | 1,515,851.33 | 4386.12 | BRUSH | 4388.38 | 4386.23 | 4386.38 | 4386.1 | Yes | 2.26 | 0.11 | 0.26 | -0.02 | mesquite |
| CK41 | 462952 | 1,515,387.33 | 4383.41 | GRASS | 4383.52 | 4383.6 | 4383.57 | 4383.21 | Yes | 0.11 | 0.19 | 0.16 | -0.2 | snakeweed |
| CK41A | 463118 | 1,514,022.81 | 4379.46 | OPEN | 4378.75 | 4378.8 | 4378.77 | 4378.82 | No | -0.71 | -0.66 | -0.69 | -0.64 | hub kicked out by cattle before flights, do not use |
| CK42 | 464102 | 1,514,807.05 | 4381.15 | OPEN | 4381.14 | 4381.1 | 4381.24 | 4381.14 | Yes | -0.01 | -0.05 | 0.09 | -0.01 | caliche |
| CK43 | 464305 | 1,515,186.53 | 4398.25 | OPEN | 4398.29 | 4398.15 | 4398.18 | 4398.32 | Yes | 0.04 | -0.1 | -0.07 | 0.07 | borrow area |
| CK44 | 462550 | 1,513,777.78 | 4374.33 | OPEN | 4374.35 | 4374.46 | 4374.41 | 4374.33 | Yes | 0.02 | 0.13 | 0.08 | 0 | bare |
| CK45 | 464037 | 1,515,215.62 | 4375.02 | BRUSH | 4373.92 | 4374.89 | 4375.09 | 4375.24 | Yes | -1.1 | -0.13 | 0.07 | 0.22 | salt cedar |
| CK46 | 463284 | 1,515,795.07 | 4390.7 | OPEN | 4390.74 | 4390.76 | 4390.65 | 4390.59 | Yes | 0.04 | 0.06 | -0.05 | -0.11 |   |
| CK47 | 463442 | 1,513,915.02 | 4375.3 | BRUSH | 4376.21 | 4375.63 | 4375.44 | 4375.38 | Yes | 0.91 | 0.33 | 0.14 | 0.08 |   |
| CK48 | 463724 | 1,513,806.69 | 4377.23 | BRUSH | 4377.67 | 4377.45 | 4377.3 | 4377.12 | Yes | 0.44 | 0.22 | 0.07 | -0.11 | salt cedar, dense |
| CK49 | 463269 | 1,515,775.94 | 4386.98 | GRASS | 4387.17 | 4387.02 | 4387.08 | 4386.93 | Yes | 0.19 | 0.04 | 0.1 | -0.05 | tobosa |
| CK50 | 463355 | 1,514,707.35 | 4376.84 | GRASS | 4377.21 | 4376.94 | 4376.87 | 4377.14 | Yes | 0.37 | 0.1 | 0.03 | 0.3 | grama |
| CK51 | 462725 | 1,515,328.34 | 4395.18 | OPEN | 4395.21 | 4395.36 | 4395.21 | 4395.38 | Yes | 0.03 | 0.18 | 0.03 | 0.2 | spillway apron |
| CK52 | 463739 | 1,514,082.59 | 4379.73 | GRASS | 4380 | 4379.69 | 4379.71 | 4379.63 | Yes | 0.27 | -0.04 | -0.02 | -0.1 | grama |
| CK53 | 462975 | 1,514,730.14 | 4399.18 | OPEN | 4399.22 | 4399.09 | 4399.19 | 4399.2 | Yes | 0.04 | -0.09 | 0.01 | 0.02 |   |
| CK54 | 463791 | 1,516,085.63 | 4395.02 | OPEN | 4395.06 | 4395.07 | 4395.03 | 4394.98 | Yes | 0.04 | 0.05 | 0.01 | -0.04 |   |
| CK55 | 463817 | 1,516,194.73 | 4385.9 | BRUSH | 4387.66 | 4386.17 | 4386.02 | 4386.12 | Yes | 1.76 | 0.27 | 0.12 | 0.22 |   |
| CK56 | 463823 | 1,513,020.02 | 4375.82 | GRASS | 4376.1 | 4376.09 | 4375.86 | 4375.97 | Yes | 0.28 | 0.27 | 0.04 | 0.15 | snakeweed |

… (20 more rows in the original file)

**Sheet: Inputs**

| Inputs and assumptions |   |   |
|---|---|---|
| Blue = typed in from the source named beside it. Everything black on the other sheets calculates from these. Change a blue cell and the answer moves. |   |   |
| Item | Value | Source / remark |
| Vertical accuracy limit, open ground (RMSEz, ft) | 0.2 | Program workbook, "What we need" |
| Vertical accuracy limit, vegetated, grass + brush together (RMSEz, ft) | 0.33 | Same |
| Point density minimum (pulses per sq m, single pass) | 20 | Same. Lidar systems only |
| Photo pixel maximum (inches) | 1 | Same |
| Usable morning, first launch to last landing (hours) | 4.5 | Same |
| First round flown by | 2027-06-15 | Same |
| Mission time lost to turns and transit | 0.2 | "Costing notes" |
| Minutes on the ground between flights | 12 | "Costing notes" |
| Grant: most the whole project may cost | 125000 | Attachment B, B-1 |
| Grant: share reimbursed | 0.75 | Attachment B, B-1 |
| Grant: most it will reimburse | 93750 | Attachment B, B-1 |
| Grant: delivered, tested and accepted by | 2027-04-30 | Attachment B, B-4 |
| Purchase orders issued | 2026-12-31 | "Costing notes"; latest date if the Board votes Dec 17 |
| Board limit on yearly upkeep | 12000 | "Costing notes". Licenses, maintenance, subscriptions, calibration, insurance. Crew time separate |
| Hull insurance, % of aircraft + sensor price per year | 0.025 | "Costing notes". Starts year 1. Not grant-eligible (B-3) |
| Field crew per site visit | 880 | "Costing notes" |
| Office processing per site visit | 420 | "Costing notes" |
| Basin &amp; Range mobilization, per year | 3800 | 2026 invoice BR-2615; vendor said to use 2026 rates, one mobilization a year |
| Basin &amp; Range rate per acre | 41 | 2026 invoice BR-2615 |
| Square meters per acre | 4046.86 | Conversion |
| Judgment calls made where the files were silent |   |   |
| •  Software is added to the three systems that cannot hand-edit ground in profile view (Caprock, Highline, Llano): PointLathe Pro plus its class, \$9,100. That puts all four on the same footing. Stratton includes its own. |   |   |
| •  Yearly calibration: Highline and Stratton state year 1 is under warranty, so it is charged from year 2. Caprock and Llano do not say year 1 is included, so it is charged in all five years and paid by the District. Moving it to year 2 changes those totals by \$650 and \$1,300 and changes no ranking … |   |   |
| •  Year 1 = 2027. "From year 2" and "from month 13" items are charged in full in 2028 through 2031 (four times). |   |   |
| •  Highline is carried with the basic yearly calibration (O-3), not the Shield care plan. See What-if for Shield. |   |   |
| •  Llano is priced with no grant money at all, because B-6 bars both the grant and the District match from buying or operating it. |   |   |
| •  Checkpoint CK41A is left out of all accuracy figures: the field remark says the hub was kicked out by cattle before the flights. All four systems read about 0.7 ft below it, which fits a disturbed mark. CK41 (a different point) is used. |   |   |
| •  Batteries: all sets start the morning charged; each goes on the charger when it lands; only one charger runs at a time because the generator carries only one. Last flight is counted as a full flight; a partial-flight check is on the Flight time sheet. |   |   |
| •  Other: no resale value, no inflation, and liability insurance is already covered, all per the Costing notes. |   |   |
| Source files |   |   |
| Program workbook: FTWD\_survey\_program\_2027-2031.xlsx (D. Simmons, rev. 12/2/2026) |   |   |
| Demo data: FT-7\_demo\_checkpoints\_Nov2026.csv |   |   |
| Grant: SRG-WRF-26-014 Attachment B |   |   |
| Caprock CGS-26-1184 (Nov 16, valid 90 days)  \|  Highline Q-5527 rev B (valid to Feb 16, 2027)  \|  Stratton SAS-2611-07 (Nov 20, firm 90 days) |   |   |
| Llano 30518 (Nov 17, good 60 days)  \|  Rio Abajo RA-8841 (Dec 1, good 60 days) |   |   |

## FTWD\_Drone\_Recommendation\_Memo.docx

[Open the file](output/FTWD_Drone_Recommendation_Memo.docx) · Word document, 77 KB

Soledad Canyon Remote Sensing LLC

**Memorandum: Which survey drone to buy**

**To** Maxine Thompson, Chair, and the Board, Fillmore-Tortugas Watershed District

**Through** Teresa Luna, General Manager

**From** Jamal Hansen, Soledad Canyon Remote Sensing LLC

**Copy** Duane Simmons, PE

**Date** December 11, 2026, for the December 17 Board meeting

#### Recommendation

**Buy the Highline HX-8 drone with the Ridgeback 120 laser scanner, one extra battery set, and the PointLathe Pro software with its class.** It is the only one of the four that finds the ground under brush, is allowed by the grant, and stays under the Board's \$12,000 yearly limit.

- **Price: \$113,300.** The grant pays \$84,975. The District pays \$28,325.

- **After that: \$6,840 a year** for insurance, calibration and software, starting in 2028. In 2027 it is \$2,260, insurance only.

- **Five years, counting crew time: \$106,045,** against \$315,143 to keep hiring Basin & Range.

One item must be settled before the order goes out: Highline has to confirm in writing which software makes the color photo map. If it is not included, allow another \$4,350 a year (see page 3).

#### How they compare

|                                          | **Highline**  | **Llano**         | **Stratton**    | **Caprock**                  | **Basin & Range** |
|------------------------------------------|---------------|-------------------|-----------------|------------------------------|-------------------|
| What it is                               | Laser         | Laser             | Laser           | Camera                       | Contractor, laser |
| Finds the ground under brush?            | Yes           | Yes               | Yes, best       | **No**                       | Not tested        |
| Allowed by the grant?                    | Yes           | **No**            | Yes             | Yes                          | No                |
| Yearly upkeep from 2028 (limit \$12,000) | \$6,840       | \$3,593           | **\$20,110**    | \$7,435                      | \-                |
| Complete price                           | \$113,300     | \$41,720          | \$118,350       | \$53,660                     | \-                |
| District pays up front                   | \$28,325      | \$41,720          | \$29,588        | \$13,415                     | \-                |
| **District pays over five years**        | **\$106,045** | **\$106,203**     | **\$160,538**   | **\$92,760**                 | **\$315,143**     |
| **What rules it out**                    | **Nothing**   | **Made in China** | **Yearly cost** | **Cannot see through brush** | **Cost**          |

"Complete price" adds what each quote left out. Highline, Llano and Caprock need \$9,100 of software and training so the crew can clean plants out of the ground surface by hand, which Duane requires. Highline also needs the \$1,950 battery set.

**What the November demo showed.** A laser scanner, or lidar, sends down hundreds of thousands of light pulses a second, and some slip between the leaves to the dirt. I compared each system with the District's own surveyed points at FT-7. All four were good on bare ground. In grass and brush, only the camera failed:

(picture: Bar chart of typical elevation error in grass and brush: Stratton 0.16 ft, Highline 0.21, Llano 0.24, Caprock 1.10; limit 0.33 ft)

*Typical elevation error in grass and brush, 40 points at FT-7, November 2026. Shorter is better.*

#### The Board's questions

##### The crew liked the Llano, and it is the cheapest laser. Can we buy it?

**Not with this grant.** It did well in the field and passed the accuracy test. But the drone, the scanner and the software are all made by a company in Shenzhen, China. The grant forbids using its money, or the District's matching share, to buy or operate one.

The District could only buy it entirely with its own money, and that costs more: \$41,720, against \$28,325 for the Highline after the grant. Over five years the two come out about even, and \$84,975 of grant money would go unused.

##### Why not just the camera system?

**It maps the top of the salt cedar, not the dirt.** In grass and brush it was typically off by 1.1 feet, more than three times the limit. At 20 of the 22 brush points it read high, so plants would be counted as sediment. The District has been through that: the 2023 contract survey left salt cedar in, and the books carried 31 acre-feet of sediment that was not there. Software cannot fix it, because the ground is not in the picture. On bare embankments the camera is fine, but most of the sediment is under brush.

##### Why not keep paying Basin & Range? What does buying cost us each year?

| **What the District itself pays**    | **2027**     | **2028**     | **2029**     | **2030**     | **2031**     | **5 years**   |
|--------------------------------------|--------------|--------------|--------------|--------------|--------------|---------------|
| District share of the purchase       | \$28,325     | \-           | \-           | \-           | \-           | \$28,325      |
| Upkeep (counts against the \$12,000) | \$2,260      | \$6,840      | \$6,840      | \$6,840      | \$6,840      | \$29,620      |
| Crew time, \$1,300 a site visit      | \$10,400     | \$9,100      | \$9,100      | \$13,000     | \$6,500      | \$48,100      |
| **Buy Highline, total**              | **\$40,985** | **\$15,940** | **\$15,940** | **\$19,840** | **\$13,340** | **\$106,045** |
| **Keep Basin & Range**               | **\$59,314** | **\$68,252** | **\$60,011** | **\$75,386** | **\$52,180** | **\$315,143** |
| Saved by buying                      | \$18,329     | \$52,312     | \$44,071     | \$55,546     | \$38,840     | \$209,098     |

**Buying costs about a third as much, and it is ahead in the first year.** The contractor total is higher than past bills because the 2027-2031 schedule has more sites: 37 site visits in five years. The grant will not pay for contracted surveys. Basin & Range would have to drop from \$41 an acre to about \$12 to match.

What the District takes on is the work. Each visit is a morning for two people and a day in the office, and neither pilot has run one of these before. If the office work took three days a visit instead of one, buying would still save about \$178,000. If the drone broke down in survey season, hiring Basin & Range for Tortugas Main alone would run about \$20,800.

**Cash flow:** the grant is a reimbursement. The District pays the \$113,300 first and claims \$84,975 back.

##### Why not Stratton, if it tested best?

**The yearly cost.** Its software is rented at \$14,800 a year, and without it the sensor's data cannot be opened. With insurance and calibration, upkeep is \$20,110 a year, far over the Board's limit. Highline is accurate enough and the District owns its software outright.

#### What to put on the purchase orders

| **Line**                                                   | **Item**                                                                | **Qty** | **Unit price** | **Amount**       |
|------------------------------------------------------------|-------------------------------------------------------------------------|---------|----------------|------------------|
| **PO 1: Highline UAS Integrators, quotation Q-5527 rev B** |                                                                         |         |                |                  |
| 10                                                         | HX-8 drone, controller, transit cases, charger, 2 battery sets          | 1       | \$31,500.00    | \$31,500.00      |
| 20                                                         | Ridgeback 120 laser scanner payload with built-in 24 MP camera          | 1       | \$58,900.00    | \$58,900.00      |
| 30                                                         | TrackLine trajectory software, perpetual, 1 seat, 12 months maintenance | 1       | \$6,400.00     | \$6,400.00       |
| 40                                                         | Training on site, 3 days, 2 students                                    | 1       | \$4,800.00     | \$4,800.00       |
| 50                                                         | Insured freight                                                         | 1       | \$650.00       | \$650.00         |
| O-1                                                        | HX-8 battery set (option)                                               | 1       | \$1,950.00     | \$1,950.00       |
|                                                            | **PO 1 total**                                                          |         |                | **\$104,200.00** |
| **PO 2: Rio Abajo Geospatial Software, quotation RA-8841** |                                                                         |         |                |                  |
|                                                            | PointLathe Pro, perpetual, 1 seat (floating), 12 months maintenance     | 1       | \$7,900.00     | \$7,900.00       |
|                                                            | PointLathe Pro live online class, 2 days, up to 2 people                | 1       | \$1,200.00     | \$1,200.00       |
|                                                            | **PO 2 total**                                                          |         |                | **\$9,100.00**   |
|                                                            | **Both purchase orders**                                                |         |                | **\$113,300.00** |

**Options to take:** one battery set. With the two sets quoted, the crew would wait on the charger at Tortugas Main and need about 5 hours. The calm morning is 4.5. A third set brings it to about 3.6. Every other site fits with two.

**Options to skip:**

- **Base receiver, \$9,800.** The District's 2023 unit does the job, and the grant will not pay for a duplicate.

- **Separate mapping camera, \$7,900.** The built-in one gives 0.58-inch detail. Duane asked for 1 inch.

- **Shield care plan, \$3,900 a year.** The plain calibration at \$1,850 a year meets the requirement. Shield adds repair labor and a loaner, and can be bought later.

- **Yearly calibration and software maintenance, for now.** The first year is included with the purchase, and the grant will not pay for later years. Budget for them from 2028.

- **PointLathe Volumes module, \$1,200.** Duane figures volumes in Civil 3D already.

**Why PointLathe Pro:** of the three programs quoted, it costs least over five years (\$15,420) and does what Duane needs. CloudGrade (\$24,500) does not let the crew fix the ground by hand. TerraForge (\$38,700) needs a second drafting program the District does not own.

#### Before the purchase orders go out

1.  **Statement of origin.** The grant requires Highline's written statement in the file first. Ask that it cover the TrackLine software too.

2.  **Color photo map.** Highline's quote does not say what software makes it. Get written confirmation that it is included, at 1 inch or finer. If not, add software to the order now, because later changes need the Fund's approval. The price to plan on is \$4,350 a year, from Caprock's quote (Orthograph Pro); check that it is sold alone and works with Highline's photos. That would make the project \$117,650, the District's share \$29,413 and upkeep \$11,190 a year, all still within the limits.

3.  **Deposit.** Highline asks 30% with the order. Ask for payment after the acceptance flight instead; its quote offers other terms to public agencies.

4.  **Purchasing rules.** Confirm the District's own rules allow a purchase this size on written quotes rather than sealed bids.

5.  **Acceptance test.** Put it in the order: the District's crew re-flies FT-7 and processes it, and must be within 0.20 feet on open ground and 0.33 in grass and brush. The demo was one day in November, and the files do not say who cleaned up the laser results. Salt cedar is fuller in late spring, so fly the brushiest sites first.

#### Key dates

| **Date**                | **What has to happen**                         |
|-------------------------|------------------------------------------------|
| December 31, 2026       | Purchase orders out                            |
| About February 25, 2027 | Highline delivers (8 weeks)                    |
| April 30                | Grant deadline: delivered, tested and accepted |
| June 15                 | First round of 8 sites flown, ahead of monsoon |
| June 30                 | Final grant claim due                          |

#### Action requested

Approve the purchase of the Highline system and PointLathe Pro software for \$113,300, and authorize the General Manager to spend up to \$117,650 if photo map software must be added.

**Reason for the file, since this is not the lowest price (grant term B-5):** the two lower-priced systems do not qualify. Caprock missed the District's accuracy requirement in brush, 1.10 feet against a limit of 0.33. Llano is made by a Chinese company and is barred by grant term B-6.

*The accompanying workbook, FTWD_Drone_Evaluation_Workbook.xlsx, has the full comparison, demo data and cost figures.*
