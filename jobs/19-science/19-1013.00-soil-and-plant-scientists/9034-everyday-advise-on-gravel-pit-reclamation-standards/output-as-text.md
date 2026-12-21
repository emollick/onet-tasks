# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rule9\_SubpartD\_calculations.xlsx

[Open the file](output/Rule9_SubpartD_calculations.xlsx) · Excel workbook, 125 KB

**Sheet: Guide**

| Rule 9, Subpart D: calculations behind the letter report (Task Order 6, contract ASRB-25-014) |   |   |   |
|---|---|---|---|
| Supports the letter report to the Arkansas Surface Reclamation Board, July 2026. The last six tabs are the Board's data as received, unchanged. Everything else is calculated from them with live formulas. |   |   |   |
| Tab | Finding | Value | Where it is used in the letter |
| Settings | Limits, factors and cost used throughout |   | All |
| Depth\_fit | Depth where yield levels off (in.) | 19.2 | Question 1 |
| Depth\_fit | 95% range, low end (in.) | 18.3 | Question 1 |
| Depth\_fit | 95% range, high end (in.) | 20.2 | Question 1 |
| Depth\_fit | Yield at 6 in. (% of reference) | 48.3784 | Question 1 |
| Depth\_fit | Yield at 20 in. (% of reference) | 94.463 | Question 1 |
| Cost\_by\_depth | Added cost of 20 in. over 6 in. (\$/ac) | 5834.89 | Question 1 |
| Placement | Mean yield lost to tight placement (points) | 23.6578 | Question 1 |
| Table1\_check, Supply | Topsoils meeting all of Draft 2 Table 1, of 16 | 0 | Question 2 |
| Table1\_check, Supply | Loess subsoil layers meeting Draft 2 Table 1 | 0 | Question 2 |
| Table1\_check, Supply | Sodic layers meeting Draft 2 Table 1, of 2 | 2 | Question 2 |
| Supply | Borings with at least 20 in. to salvage, of 16 | 13 | Question 2 |
| Slope\_calc | Draft 2 at its own limits (tons/ac/yr) | 37.4247 | Question 3 |
| Slope\_calc | Longest 3:1 slope at 90% cover (ft) | 43.2164 | Question 3 |
| Slope\_calc | Longest 4:1 slope at 90% cover (ft) | 67.3131 | Question 3 |
| Site\_tests | Sites released under Draft 2, of 12 | 10 | Question 4 |
| Site\_tests | Of those, sites still short of the recommended test in 2025 | 5 | Question 4 |
| Site\_tests | Sites released in season 3, recommended test | 5 | Question 4 |
| Site\_tests | Sites released by season 4, recommended test | 6 | Question 4 |
| Sampling | Range on a 10-transect average, typical site (points) | 5.8186 | Question 4 |
| Cautions on the data |   |   |   |
| •  Yield comes from one clipping in one year (June 2025). |   |   |   |
| •  Subsoil pH on the plots, rill depths before 2025, slope lengths at the sites and the spread of total cover among transects were not in the data. |   |   |   |
| •  No site or boring is in St. Francis County, which the draft rule covers. |   |   |   |
| •  No monitored slope steeper than 25% had adequate soil, and no site had a typical depth between 10 and 20 in. (The plots fill that gap in depth.) |   |   |   |
| •  No penetrometer readings were in the data. The 300 psi screening value in the draft rule text is a commonly used root-growth limit, not a result of these calculations. |   |   |   |

**Sheet: Settings**

| Settings used by every calculation tab |   |   |   |
|---|---|---|---|
| Change a shaded cell and the other tabs recalculate. "Source" says whether the value was given to us or is our recommendation. |   |   |   |
| Setting | Value | Unit | Source |
| Soil loss limit with established cover | 3 | tons/ac/yr | Board vote, May 14, 2026 |
| R factor | 300 |   | RUSLE tab |
| K factor, loess topsoil at surface | 0.49 |   | RUSLE tab. Topsoil is the surface layer under the recommended rule |
| P factor | 1 |   | RUSLE tab |
| Recommended total soil depth | 20 | in. | Recommended. See Depth\_fit |
| Recommended minimum at any probe point | 16 | in. | Recommended (judgment). Yield at this depth is shown on Cost\_by\_depth |
| Recommended bulk density limit, 6 to 18 in. | 1.55 | g/cm3 | Recommended (judgment). Sits between the loosest tight plot and the densest loose plot, both cored at 6 to 12 in. See Placement |
| Recommended lower pH limit | 4.5 |   | Recommended. See Table1\_check |
| Upper pH limit (unchanged from Draft 2) | 8.5 |   | Draft 2 |
| Recommended SAR limit | 8 |   | Recommended. USDA calls soil sodic at 13; borings show nothing between 3.1 and 15.5 |
| Recommended organic matter limit, topsoil | 1 | % | Recommended. See Table1\_check |
| Rock fragment limit (unchanged from Draft 2) | 20 | % vol. | Draft 2 |
| EC limit (unchanged from Draft 2) | 4 | dS/m | Draft 2 |
| Recommended total ground cover | 90 | % | Recommended. The slope limits are calculated at this cover |
| Recommended perennial cover, share of reference area | 80 | % | Recommended. See Site\_tests |
| Recommended earliest growing season for the test | 3 |   | Recommended. See Site\_tests |
| Total cover where the thin-soil exception applies | 70 | % | Recommended (judgment). S-08, with 10 in. of soil, held 71 to 74% |
| Draft 2 ground cover standard | 70 | % | Draft 2, 9.408(a) |
| Draft 2 lower pH limit | 5.5 |   | Draft 2, Table 1 |
| Draft 2 organic matter limit, topsoil | 2 | % | Draft 2, Table 1 |
| Draft 2 slope length | 150 | ft | Draft 2, 9.404(b) |
| Draft 2 topsoil depth | 6 | in. | Draft 2, 9.405(a) |
| Cost to strip, haul and place soil | 3.1 | \$/cu yd | J. Peters, listening session, June 17, 2026. Not checked independently |

**Sheet: Depth\_calc**

| Plot yields as a percent of the reference area at the same site |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: Depth\_plots and Sites tabs. All 43 plots; 37 loose, 6 scraper-placed. Fitted value is the line-and-plateau curve from Depth\_fit. |   |   |   |   |   |   |   |   |   |   |
| Plot | Site | Total soil depth (in.) | Topsoil (in.) | Placement | Bulk density 6-12 in. (g/cm3) | Yield (lb DM/ac) | Reference yield (lb DM/ac) | Yield, % of reference | Fitted for loose soil (%) | Plot minus fitted (points) |
| 01-1 | S-01 | 4.5 | 4.5 | Loose | 1.41 | 2690 | 6150 | 43.7398 | 43.1415 | 0.5983 |
| 01-2 | S-01 | 6.5 | 6 | Loose | 1.48 | 3020 | 6150 | 49.1057 | 50.124 | -1.0183 |
| 01-3 | S-01 | 10 | 6 | Loose | 1.36 | 4320 | 6150 | 70.2439 | 62.3434 | 7.9005 |
| 02-1 | S-02 | 11.5 | 5 | Loose | 1.46 | 4180 | 6400 | 65.3125 | 67.5803 | -2.2678 |
| 02-2 | S-02 | 18.5 | 4 | Loose | 1.46 | 6140 | 6400 | 95.9375 | 92.0191 | 3.9184 |
| 02-3 | S-02 | 24.5 | 5 | Loose | 1.42 | 6150 | 6400 | 96.0938 | 94.463 | 1.6307 |
| 02-4 | S-02 | 30 | 6 | Loose | 1.33 | 5930 | 6400 | 92.6562 | 94.463 | -1.8068 |
| 03-1 | S-03 | 5 | 5 | Loose | 1.39 | 2790 | 5900 | 47.2881 | 44.8871 | 2.401 |
| 03-2 | S-03 | 8 | 4 | Loose | 1.42 | 2940 | 5900 | 49.8305 | 55.3609 | -5.5304 |
| 03-3 | S-03 | 12.5 | 4 | Loose | 1.36 | 4260 | 5900 | 72.2034 | 71.0716 | 1.1318 |
| 04-1 | S-04 | 9.5 | 6 | Loose | 1.37 | 3440 | 6050 | 56.8595 | 60.5978 | -3.7383 |
| 04-2 | S-04 | 15.5 | 4 | Loose | 1.39 | 5070 | 6050 | 83.8017 | 81.5454 | 2.2563 |
| 04-3 | S-04 | 19.5 | 7 | Loose | 1.35 | 5680 | 6050 | 93.8843 | 94.463 | -0.5787 |
| 04-4 | S-04 | 26 | 6 | Loose | 1.42 | 5640 | 6050 | 93.2231 | 94.463 | -1.2399 |
| 05-1 | S-05 | 16 | 4 | Loose | 1.49 | 5500 | 6700 | 82.0896 | 83.291 | -1.2014 |
| 05-2 | S-05 | 22.5 | 5 | Loose | 1.37 | 6010 | 6700 | 89.7015 | 94.463 | -4.7615 |
| 05-3 | S-05 | 27.5 | 4 | Loose | 1.35 | 6240 | 6700 | 93.1343 | 94.463 | -1.3287 |
| 05-4 | S-05 | 36 | 7 | Scraper | 1.66 | 5190 | 6700 | 77.4627 | 94.463 | -17.0003 |
| 06-1 | S-06 | 4 | 4 | Loose | 1.41 | 2580 | 5800 | 44.4828 | 41.3959 | 3.0869 |
| 06-2 | S-06 | 6 | 5 | Loose | 1.38 | 2680 | 5800 | 46.2069 | 48.3784 | -2.1715 |
| 06-3 | S-06 | 9 | 7 | Loose | 1.48 | 3220 | 5800 | 55.5172 | 58.8522 | -3.3349 |
| 07-1 | S-07 | 12 | 7 | Loose | 1.45 | 4500 | 6250 | 72 | 69.326 | 2.674 |
| 07-2 | S-07 | 18 | 7 | Loose | 1.42 | 5690 | 6250 | 91.04 | 90.2735 | 0.7665 |
| 07-3 | S-07 | 22.5 | 7 | Loose | 1.37 | 6110 | 6250 | 97.76 | 94.463 | 3.297 |
| 07-4 | S-07 | 28.5 | 6 | Scraper | 1.7 | 4620 | 6250 | 73.92 | 94.463 | -20.543 |
| 08-1 | S-08 | 7 | 7 | Loose | 1.44 | 3200 | 6000 | 53.3333 | 51.8697 | 1.4637 |
| 08-2 | S-08 | 10 | 6 | Loose | 1.38 | 3650 | 6000 | 60.8333 | 62.3434 | -1.5101 |
| 08-3 | S-08 | 14 | 7 | Loose | 1.44 | 4520 | 6000 | 75.3333 | 76.3085 | -0.9751 |
| 09-1 | S-09 | 12 | 5 | Scraper | 1.72 | 2500 | 6550 | 38.1679 | 69.326 | -31.158 |
| 09-2 | S-09 | 18 | 5 | Scraper | 1.71 | 3460 | 6550 | 52.8244 | 90.2735 | -37.4491 |
| 09-3 | S-09 | 24 | 5 | Scraper | 1.74 | 4840 | 6550 | 73.8931 | 94.463 | -20.5699 |
| 09-4 | S-09 | 29.5 | 7 | Scraper | 1.72 | 5190 | 6550 | 79.2366 | 94.463 | -15.2264 |
| 10-1 | S-10 | 14 | 5 | Loose | 1.36 | 4120 | 5650 | 72.9204 | 76.3085 | -3.3881 |
| 10-2 | S-10 | 20 | 5 | Loose | 1.4 | 5440 | 5650 | 96.2832 | 94.463 | 1.8202 |
| 10-3 | S-10 | 30.5 | 5 | Loose | 1.36 | 5620 | 5650 | 99.469 | 94.463 | 5.006 |
| 10-4 | S-10 | 36.5 | 7 | Loose | 1.42 | 5340 | 5650 | 94.5133 | 94.463 | 0.0503 |
| 11-1 | S-11 | 3.5 | 3.5 | Loose | 1.39 | 2210 | 5950 | 37.1429 | 39.6503 | -2.5074 |
| 11-2 | S-11 | 6.5 | 6 | Loose | 1.36 | 3250 | 5950 | 54.6218 | 50.124 | 4.4978 |
| 11-3 | S-11 | 11.5 | 7 | Loose | 1.46 | 3760 | 5950 | 63.1933 | 67.5803 | -4.3871 |
| 12-1 | S-12 | 8.5 | 5 | Loose | 1.45 | 3800 | 6300 | 60.3175 | 57.1066 | 3.2109 |
| 12-2 | S-12 | 15 | 6 | Loose | 1.38 | 4940 | 6300 | 78.4127 | 79.7997 | -1.387 |
| 12-3 | S-12 | 21 | 6 | Loose | 1.47 | 5790 | 6300 | 91.9048 | 94.463 | -2.5583 |
| 12-4 | S-12 | 25.5 | 4 | Loose | 1.48 | 5950 | 6300 | 94.4444 | 94.463 | -0.0186 |

**Sheet: Depth\_fit**

| How deep does the soil have to be? Yield against depth on the 37 loose plots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yield (% of reference) rises in a straight line with depth, then levels off. Each column in the grid below tries one leveling-off depth; the best one has the smallest squared error. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The range is every leveling-off depth whose error is not significantly worse than the best (F test, 95%). The second grid repeats the work with a curve that bends gradually, as a check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | Line + plateau | Gradual curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plots used (loose only) | 37 | 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest sum of squared errors | 328.428 | 539.69 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth where yield levels off (in.) | 19.2 | 27.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Intercept (% of reference) | 27.4309 | 18.0298 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gain per inch before leveling off (points) | 3.4913 | 5.6603 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yield on the plateau (% of reference) | 94.463 | 96.1425 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Low end of range, 95% (in.) | 18.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| High end of range, 95% (in.) | 20.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Error limit for the range | 368.323 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R squared | 0.9763 | 0.9611 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yield at Draft 2 depth (% of reference) | 48.3784 | 48.3003 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yield at recommended depth (% of reference) | 94.463 | 90.2196 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effect of one more inch of topsoil, total depth held (points) | -0.0369 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plots at or past leveling-off: mean yield, 4 to 5 in. topsoil | 94.8544 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plots at or past leveling-off: mean yield, 6 to 7 in. topsoil | 93.9903 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grid: line + plateau |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leveling-off depth tried (in.) |   |   |   | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| Slope |   |   |   | 4.0635 | 4.0346 | 4.0057 | 3.9769 | 3.9483 | 3.9197 | 3.8913 | 3.863 | 3.8348 | 3.8068 | 3.7789 | 3.7535 |
| Intercept |   |   |   | 23.0749 | 23.2801 | 23.4866 | 23.6944 | 23.9031 | 24.1126 | 24.3227 | 24.5333 | 24.7443 | 24.9555 | 25.1668 | 25.3591 |
| Sum of squared errors |   |   |   | 576.083 | 552.542 | 530.47 | 509.81 | 490.511 | 472.519 | 455.785 | 440.26 | 425.897 | 412.651 | 400.478 | 387.791 |
| Depth, if inside the 95% range |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plot | Total depth (in.) | Yield, % of ref. | Topsoil (in.) |   |   |   |   |   |   |   |   |   |   |   |   |
| 01-1 | 4.5 | 43.7398 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 |
| 01-2 | 6.5 | 49.1057 | 6 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 |
| 01-3 | 10 | 70.2439 | 6 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 02-1 | 11.5 | 65.3125 | 5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 |
| 02-2 | 18.5 | 95.9375 | 4 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 02-3 | 24.5 | 96.0938 | 5 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 02-4 | 30 | 92.6562 | 6 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 03-1 | 5 | 47.2881 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 03-2 | 8 | 49.8305 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| 03-3 | 12.5 | 72.2034 | 4 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 |
| 04-1 | 9.5 | 56.8595 | 6 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 |
| 04-2 | 15.5 | 83.8017 | 4 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 | 15.5 |
| 04-3 | 19.5 | 93.8843 | 7 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 04-4 | 26 | 93.2231 | 6 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 05-1 | 16 | 82.0896 | 4 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| 05-2 | 22.5 | 89.7015 | 5 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 05-3 | 27.5 | 93.1343 | 4 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 06-1 | 4 | 44.4828 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| 06-2 | 6 | 46.2069 | 5 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 06-3 | 9 | 55.5172 | 7 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 07-1 | 12 | 72 | 7 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| 07-2 | 18 | 91.04 | 7 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18 |
| 07-3 | 22.5 | 97.76 | 7 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 08-1 | 7 | 53.3333 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 08-2 | 10 | 60.8333 | 6 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 08-3 | 14 | 75.3333 | 7 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| 10-1 | 14 | 72.9204 | 5 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| 10-2 | 20 | 96.2832 | 5 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 10-3 | 30.5 | 99.469 | 5 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 10-4 | 36.5 | 94.5133 | 7 | 17 | 17.1 | 17.2 | 17.3 | 17.4 | 17.5 | 17.6 | 17.7 | 17.8 | 17.9 | 18 | 18.1 |
| 11-1 | 3.5 | 37.1429 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 |
| 11-2 | 6.5 | 54.6218 | 6 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 |
| 11-3 | 11.5 | 63.1933 | 7 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 |
| 12-1 | 8.5 | 60.3175 | 5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 |

… (46 more rows and more columns in the original file)

**Sheet: Placement**

| Does the way soil is placed matter? Scraper plots against loose soil of the same depth |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scraper plots are 05-4, 07-4 and all of S-09. At S-09 the soil also went down moist to wet, so the machine and the moisture cannot be separated. That is why the limit is on density. |   |   |   |   |   |   |   |
| Plot | Site | Depth (in.) | Bulk density (g/cm3) | Yield, % of reference | Loose soil, same depth (%) | Yield lost (points) | Loose soil depth giving the same yield (in.) |
| 05-4 | S-05 | 36 | 1.66 | 77.4627 | 94.463 | 17.0003 | 14.3306 |
| 07-4 | S-07 | 28.5 | 1.7 | 73.92 | 94.463 | 20.543 | 13.3159 |
| 09-1 | S-09 | 12 | 1.72 | 38.1679 | 69.326 | 31.158 | 3.0754 |
| 09-2 | S-09 | 18 | 1.71 | 52.8244 | 90.2735 | 37.4491 | 7.2735 |
| 09-3 | S-09 | 24 | 1.74 | 73.8931 | 94.463 | 20.5699 | 13.3082 |
| 09-4 | S-09 | 29.5 | 1.72 | 79.2366 | 94.463 | 15.2264 | 14.8387 |
| Mean |   | 24.6667 | 1.7083 | 65.9175 | 89.5753 | 23.6578 |   |
| Lowest density, scraper plots |   |   | 1.66 |   |   |   |   |
| Highest density, loose plots |   |   | 1.49 |   |   |   |   |
| Recommended limit |   |   | 1.55 |   |   |   |   |
| Mean density in place, loess subsoil (borings) |   |   | 1.4607 |   |   |   |   |
| Mean density in place, fragipan (borings) |   |   | 1.7033 |   |   |   |   |

**Sheet: Cost\_by\_depth**

| Yield and cost at different depths |   |   |   |   |   |
|---|---|---|---|---|---|
| Cost uses the Producers Association figure of \$3.10 per cubic yard for all soil moved. It is less where soil goes straight from the new cut to the old one. |   |   |   |   |   |
| Soil depth (in.) | Yield, % of reference | Cubic yards per acre | Cost per acre (\$) | Added cost over Draft 2 (\$/ac) | Yield gained over Draft 2 (points) |
| 6 | 48.3784 | 806.667 | 2500.67 | 0 | 0 |
| 9 | 58.8522 | 1210 | 3751 | 1250.33 | 10.4738 |
| 12 | 69.326 | 1613.33 | 5001.33 | 2500.67 | 20.9476 |
| 16 | 83.291 | 2151.11 | 6668.44 | 4167.78 | 34.9126 |
| 18 | 90.2735 | 2420 | 7502 | 5001.33 | 41.8951 |
| 20 | 94.463 | 2688.89 | 8335.56 | 5834.89 | 46.0846 |
| 24 | 94.463 | 3226.67 | 10002.7 | 7502 | 46.0846 |
| 30 | 94.463 | 4033.33 | 12503.3 | 10002.7 | 46.0846 |
| Cost of one inch (\$/ac) |   |   | 416.778 |   |   |

**Sheet: Table1\_check**

| Every boring layer against the Draft 2 limits and the recommended limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Material is sorted by horizon name: A or Ap = topsoil; tx = fragipan; tn = sodic; "2" prefix or over the rock limit = gravelly; the rest = loess subsoil. Fragipan never counts toward depth in the recommended rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring | Horizon | Series | Material | Top (in.) | Bottom (in.) | pH | OM (%) | Rock (% vol.) | EC (dS/m) | SAR | D2: pH | D2: OM | D2: rock and EC | Meets Draft 2 | Rec: pH |
| B-01 | Ap | Loring | Topsoil | 0 | 6 | 5.6 | 1.6 | 0 | 0.14 | 0.6 | yes | no | yes | no | yes |
| B-01 | Bt1 | Loring | Loess subsoil | 6 | 16 | 5 | 0.6 | 0 | 0.12 | 0.4 | no | n/a | yes | no | yes |
| B-01 | Bt2 | Loring | Loess subsoil | 16 | 30 | 4.8 | 0.6 | 1 | 0.19 | 0.5 | no | n/a | yes | no | yes |
| B-01 | Btx | Loring | Fragipan | 30 | 56 | 4.9 | 0.2 | 0 | 0.15 | 2.1 | no | n/a | yes | no | yes |
| B-01 | 2C | Loring | Gravelly | 56 | 72 | 5 | 0.2 | 53 | 0.08 | 0.3 | no | n/a | no | no | yes |
| B-02 | A | Memphis | Topsoil | 0 | 5 | 4.9 | 2.3 | 1 | 0.25 | 0.4 | no | yes | yes | no | yes |
| B-02 | Bt1 | Memphis | Loess subsoil | 5 | 20 | 4.8 | 0.5 | 0 | 0.17 | 0.8 | no | n/a | yes | no | yes |
| B-02 | Bt2 | Memphis | Loess subsoil | 20 | 44 | 4.8 | 0.7 | 0 | 0.08 | 0.9 | no | n/a | yes | no | yes |
| B-02 | BC | Memphis | Loess subsoil | 44 | 70 | 5.1 | 0.4 | 0 | 0.09 | 0.9 | no | n/a | yes | no | yes |
| B-02 | 2C | Memphis | Gravelly | 70 | 84 | 4.9 | 0.1 | 43 | 0.06 | 0.6 | no | n/a | no | no | yes |
| B-03 | A | Saffell | Topsoil | 0 | 4 | 4.9 | 1.8 | 18 | 0.14 | 0.3 | no | no | yes | no | yes |
| B-03 | BE | Saffell | Gravelly | 4 | 9 | 5 | 0.5 | 28 | 0.08 | 0.3 | no | n/a | no | no | yes |
| B-03 | 2Bt | Saffell | Gravelly | 9 | 28 | 4.9 | 0.1 | 51 | 0.07 | 0.2 | no | n/a | no | no | yes |
| B-03 | 2C | Saffell | Gravelly | 28 | 60 | 4.7 | 0.2 | 57 | 0.09 | 0.4 | no | n/a | no | no | yes |
| B-04 | Ap | Loring | Topsoil | 0 | 5 | 5.2 | 1.3 | 0 | 0.15 | 0.5 | no | no | yes | no | yes |
| B-04 | Bt1 | Loring | Loess subsoil | 5 | 15 | 5.1 | 0.6 | 1 | 0.17 | 0.7 | no | n/a | yes | no | yes |
| B-04 | Bt2 | Loring | Loess subsoil | 15 | 28 | 5.2 | 0.7 | 1 | 0.12 | 0.9 | no | n/a | yes | no | yes |
| B-04 | Btx | Loring | Fragipan | 28 | 50 | 4.8 | 0.1 | 0 | 0.22 | 1.5 | no | n/a | yes | no | yes |
| B-04 | 2C | Loring | Gravelly | 50 | 66 | 4.8 | 0.2 | 47 | 0.08 | 0.5 | no | n/a | no | no | yes |
| B-05 | Ap | Grenada | Topsoil | 0 | 7 | 5.7 | 1.7 | 1 | 0.21 | 0.7 | yes | no | yes | no | yes |
| B-05 | Bw | Grenada | Loess subsoil | 7 | 22 | 5 | 0.6 | 1 | 0.15 | 1 | no | n/a | yes | no | yes |
| B-05 | E | Grenada | Loess subsoil | 22 | 26 | 5.1 | 0.4 | 0 | 0.06 | 1 | no | n/a | yes | no | yes |
| B-05 | Btx | Grenada | Fragipan | 26 | 54 | 4.8 | 0.1 | 0 | 0.09 | 1.4 | no | n/a | yes | no | yes |
| B-05 | 2C | Grenada | Gravelly | 54 | 80 | 4.5 | 0.1 | 59 | 0.1 | 0.6 | no | n/a | no | no | yes |
| B-06 | A | Brandon | Topsoil | 0 | 6 | 4.8 | 2.1 | 0 | 0.3 | 0.5 | no | yes | yes | no | yes |
| B-06 | Bt1 | Brandon | Loess subsoil | 6 | 18 | 4.7 | 0.6 | 1 | 0.06 | 0.9 | no | n/a | yes | no | yes |
| B-06 | Bt2 | Brandon | Loess subsoil | 18 | 32 | 5 | 0.8 | 1 | 0.1 | 0.7 | no | n/a | yes | no | yes |
| B-06 | 2C | Brandon | Gravelly | 32 | 64 | 5 | 0.2 | 63 | 0.04 | 0.4 | no | n/a | no | no | yes |
| B-07 | Ap | Loring | Topsoil | 0 | 7 | 5.3 | 1.5 | 0 | 0.3 | 0.6 | no | no | yes | no | yes |
| B-07 | Bt1 | Loring | Loess subsoil | 7 | 18 | 5 | 0.4 | 1 | 0.1 | 0.7 | no | n/a | yes | no | yes |
| B-07 | Bt2 | Loring | Loess subsoil | 18 | 33 | 5.1 | 0.5 | 1 | 0.15 | 0.8 | no | n/a | yes | no | yes |
| B-07 | Btx | Loring | Fragipan | 33 | 58 | 4.9 | 0.1 | 2 | 0.2 | 3 | no | n/a | yes | no | yes |
| B-07 | 2C | Loring | Gravelly | 58 | 76 | 4.5 | 0.1 | 45 | 0.12 | 0.2 | no | n/a | no | no | yes |
| B-08 | A | Memphis | Topsoil | 0 | 4 | 4.8 | 2.2 | 0 | 0.26 | 0.6 | no | yes | yes | no | yes |
| B-08 | Bt1 | Memphis | Loess subsoil | 4 | 18 | 5.2 | 0.7 | 0 | 0.1 | 0.8 | no | n/a | yes | no | yes |
| B-08 | Bt2 | Memphis | Loess subsoil | 18 | 40 | 4.7 | 0.5 | 1 | 0.19 | 0.8 | no | n/a | yes | no | yes |
| B-08 | BC | Memphis | Loess subsoil | 40 | 66 | 4.9 | 0.6 | 0 | 0.19 | 0.6 | no | n/a | yes | no | yes |
| B-08 | 2C | Memphis | Gravelly | 66 | 80 | 4.8 | 0.2 | 50 | 0.08 | 0.3 | no | n/a | no | no | yes |
| B-09 | Ap | Loring | Topsoil | 0 | 5 | 5.1 | 1.2 | 1 | 0.17 | 0.3 | no | no | yes | no | yes |
| B-09 | Bt1 | Loring | Loess subsoil | 5 | 14 | 4.9 | 0.7 | 1 | 0.08 | 0.7 | no | n/a | yes | no | yes |
| B-09 | Bt2 | Loring | Loess subsoil | 14 | 26 | 5.3 | 0.8 | 1 | 0.2 | 0.7 | no | n/a | yes | no | yes |
| B-09 | Btx | Loring | Fragipan | 26 | 47 | 5.1 | 0.3 | 1 | 0.13 | 3.1 | no | n/a | yes | no | yes |
| B-09 | 2C | Loring | Gravelly | 47 | 60 | 4.9 | 0.1 | 66 | 0.06 | 0.2 | no | n/a | no | no | yes |
| B-10 | Ap | Calloway | Topsoil | 0 | 8 | 5.8 | 1.8 | 0 | 0.12 | 0.6 | yes | no | yes | no | yes |
| B-10 | Bw | Calloway | Loess subsoil | 8 | 19 | 5 | 0.6 | 1 | 0.14 | 0.6 | no | n/a | yes | no | yes |
| B-10 | E | Calloway | Loess subsoil | 19 | 25 | 4.8 | 0.4 | 0 | 0.13 | 1 | no | n/a | yes | no | yes |
| B-10 | Btxg | Calloway | Fragipan | 25 | 55 | 5.1 | 0.1 | 1 | 0.17 | 1.3 | no | n/a | yes | no | yes |
| B-10 | 2C | Calloway | Gravelly | 55 | 84 | 4.7 | 0.2 | 48 | 0.09 | 0.4 | no | n/a | no | no | yes |
| B-11 | Ap | Foley (foot terrace) | Topsoil | 0 | 7 | 5.4 | 1.4 | 0 | 0.1 | 0.3 | no | no | yes | no | yes |
| B-11 | Eg | Foley (foot terrace) | Loess subsoil | 7 | 16 | 4.8 | 0.4 | 0 | 0.13 | 0.7 | no | n/a | yes | no | yes |
| B-11 | Btng1 | Foley (foot terrace) | Sodic | 16 | 34 | 8 | 0.5 | 0 | 1.56 | 17.9 | yes | n/a | yes | yes | yes |
| B-11 | Btng2 | Foley (foot terrace) | Sodic | 34 | 58 | 7.7 | 0.4 | 0 | 1.2 | 15.5 | yes | n/a | yes | yes | yes |
| B-12 | Ap | Grenada | Topsoil | 0 | 6 | 5.2 | 1.6 | 0 | 0.21 | 0.6 | no | no | yes | no | yes |
| B-12 | Bw | Grenada | Loess subsoil | 6 | 20 | 4.7 | 0.4 | 0 | 0.17 | 0.9 | no | n/a | yes | no | yes |
| B-12 | E | Grenada | Loess subsoil | 20 | 25 | 5 | 0.6 | 1 | 0.09 | 0.9 | no | n/a | yes | no | yes |
| B-12 | Btx | Grenada | Fragipan | 25 | 52 | 5 | 0.2 | 1 | 0.19 | 2.9 | no | n/a | yes | no | yes |
| B-12 | 2C | Grenada | Gravelly | 52 | 70 | 5 | 0.1 | 54 | 0.09 | 0.3 | no | n/a | no | no | yes |

… (19 more rows and more columns in the original file)

**Sheet: Supply**

| Is the material there? Layers passing each version, and soil that can be salvaged at each boring |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts come from Table1\_check. Texture is not tested separately: every layer sampled, gravel included, falls inside the Draft 2 texture list once rock is taken out. |   |   |   |   |   |   |   |   |
| Layers meeting each version of Table 1 |   |   |   |   |   |   |   |   |
| Material | Layers | Meet Draft 2 pH | Meet Draft 2 OM | Meet all of Draft 2 | Meet recommended | Mean pH | Highest SAR | Mean lime to pH 6.0 (tons/ac per 6 in.) |
| Topsoil | 16 | 5 | 3 | 0 | 16 | 5.2562 | 0.7 | 1.4062 |
| Loess subsoil | 30 | 0 | n/a | 0 | 30 | 4.9567 | 1 | 2.4833 |
| Fragipan | 9 | 0 | n/a | 0 | 9 | 4.9556 | 3.1 | 1.8889 |
| Sodic | 2 | 2 | n/a | 2 | 0 | 7.85 | 17.9 | 0 |
| Gravelly | 19 | 0 | n/a | 0 | 0 | 4.7842 | 0.6 | 1.1053 |
| Fragipan would pass the chemistry but is kept out of the depth count because it is dense and brittle in place. |   |   |   |   |   |   |   |   |
| Soil that can be salvaged at each boring |   |   |   |   |   |   |   |   |
| Boring | County | Series | Topsoil (in.) | Subsoil counted (in.) | Total counted (in.) | Recovery needed for recommended depth | Topsoil at least 6 in.? | Enough for recommended depth? |
| B-01 | Clay | Loring | 6 | 24 | 30 | 0.6667 | yes | yes |
| B-02 | Clay | Memphis | 5 | 65 | 70 | 0.2857 | no | yes |
| B-03 | Clay | Saffell | 4 | 0 | 4 | 5 | no | no |
| B-04 | Greene | Loring | 5 | 23 | 28 | 0.7143 | no | yes |
| B-05 | Greene | Grenada | 7 | 19 | 26 | 0.7692 | yes | yes |
| B-06 | Greene | Brandon | 6 | 26 | 32 | 0.625 | yes | yes |
| B-07 | Craighead | Loring | 7 | 26 | 33 | 0.6061 | yes | yes |
| B-08 | Craighead | Memphis | 4 | 62 | 66 | 0.303 | no | yes |
| B-09 | Craighead | Loring | 5 | 21 | 26 | 0.7692 | no | yes |
| B-10 | Craighead | Calloway | 8 | 17 | 25 | 0.8 | yes | yes |
| B-11 | Craighead | Foley (foot terrace) | 7 | 9 | 16 | 1.25 | yes | no |
| B-12 | Poinsett | Grenada | 6 | 19 | 25 | 0.8 | yes | yes |
| B-13 | Poinsett | Loring | 6 | 25 | 31 | 0.6452 | yes | yes |
| B-14 | Poinsett | Saffell | 5 | 0 | 5 | 4 | no | no |
| B-15 | Cross | Memphis | 7 | 69 | 76 | 0.2632 | yes | yes |
| B-16 | Cross | Loring | 5 | 24 | 29 | 0.6897 | no | yes |
| Mean / count of "yes" |   |   | 5.8125 | 26.8125 | 32.625 |   | 9 | 13 |
| Smallest / largest topsoil (in.) |   |   | 4 | 8 |   |   |   |   |
| Smallest total among borings with enough (in.) |   |   |   |   | 25 |   |   |   |

**Sheet: Slope\_calc**

| How steep and how long? Soil loss against the 3-ton limit |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A = R x K x LS x C x P with the factor values on the RUSLE tab. C between listed covers is read on a straight line, as staff did for 70 and 90%. |   |   |   |   |   |   |   |   |   |
| Longest slope = 72.6 x (allowed LS / S)^(1/m), from the S and m columns of the RUSLE tab. |   |   |   |   |   |   |   |   |   |
| A. Longest slope that stays at or under the limit (ft, horizontal) |   |   |   |   |   |   |   |   |   |
| Ground cover (%) |   |   | 70 | 80 | 85 | 88 | 90 | 95 |   |
| C factor |   |   | 0.027 | 0.013 | 0.0095 | 0.0074 | 0.006 | 0.003 |   |
| Allowed LS |   |   | 0.7559 | 1.5699 | 2.1482 | 2.7579 | 3.4014 | 6.8027 |   |
| Slope (%) | H:V | Draft rule length (ft) | 70% | 80% | 85% | 88% | 90% | 95% | Loss at draft rule length, 90% cover |
| 5 | 20:1 | no limit | 146.753 | 908.15 | 1985.45 | 3701.79 | 6245.18 | 35175.7 |   |
| 8 | 12.5:1 | 290 | 51.7294 | 235.66 | 451.752 | 758.554 | 1172.06 | 4937.35 | 1.5303 |
| 10 | 10:1 | 290 | 31.2343 | 128.06 | 234.631 | 380.04 | 569.718 | 2171.7 | 2.1145 |
| 12.5 | 8:1 | 290 | 19.0912 | 71.758 | 126.662 | 199.154 | 291.199 | 1022.19 | 2.9932 |
| 16.7 | 6:1 | 140 | 11.3293 | 38.9392 | 66.1436 | 100.868 | 143.749 | 463.554 | 2.9534 |
| 20 | 5:1 | 100 | 8.654 | 28.4569 | 47.429 | 71.2428 | 100.249 | 309.997 | 2.9954 |
| 25 | 4:1 | 65 | 6.4188 | 20.1106 | 32.8298 | 48.505 | 67.3131 | 198.82 | 2.9336 |
| 33.3 | 3:1 | 40 | 4.5476 | 13.5821 | 21.7214 | 31.5719 | 43.2164 | 121.981 | 2.8489 |
| 40 | 2.5:1 | not allowed | 3.7471 | 10.9084 | 17.255 | 24.8615 | 33.7821 | 93.0655 |   |
| 50 | 2:1 | not allowed | 3.0138 | 8.5619 | 13.402 | 19.1495 | 25.8388 | 69.5528 |   |
| Values over 300 ft run past the length columns of the RUSLE tab. They show that length does not bind there; they are not limits. A 5% slope 1,000 ft long at 90% cover loses (tons/ac/yr): |   |   |   |   |   |   |   |   | 1.4392 |
| B. Soil loss at 90% cover, from the LS table as given (tons/ac/yr) |   |   |   |   |   |   |   |   |   |
| Slope (%) | H:V |   | 25 | 50 | 75 | 100 | 150 | 200 | 300 |
| 5 | 20:1 |   | 0.3263 | 0.4322 | 0.5116 | 0.5733 | 0.6703 | 0.7497 | 0.8908 |
| 8 | 12.5:1 |   | 0.4675 | 0.6527 | 0.8026 | 0.9173 | 1.1113 | 1.2789 | 1.5611 |
| 10 | 10:1 |   | 0.5909 | 0.8555 | 1.0496 | 1.2172 | 1.5082 | 1.7464 | 2.1521 |
| 12.5 | 8:1 |   | 0.7762 | 1.1378 | 1.42 | 1.667 | 2.0815 | 2.4431 | 3.0517 |
| 16.7 | 6:1 |   | 1.0672 | 1.6052 | 2.0374 | 2.4167 | 3.0694 | 3.6427 | 4.6305 |
| 20 | 5:1 |   | 1.2789 | 1.958 | 2.5137 | 2.9988 | 3.8455 | 4.5952 | 5.8918 |
| 25 | 4:1 |   | 1.5964 | 2.4872 | 3.2193 | 3.872 | 5.0186 | 6.0241 | 7.8145 |
| 33.3 | 3:1 |   | 2.0815 | 3.3075 | 4.3306 | 5.2479 | 6.8884 | 8.3437 | 10.9368 |
| 40 | 2.5:1 |   | 2.4431 | 3.9249 | 5.1773 | 6.2975 | 8.3173 | 10.1165 | 13.3535 |
| 50 | 2:1 |   | 2.9282 | 4.7628 | 6.3239 | 7.744 | 10.2841 | 12.5773 | 16.7051 |
| C. Draft 2 at its own limits |   |   |   |   |   |   |   |   |   |
| Case | Slope (%) | Length (ft) | Cover (%) | Loss (tons/ac/yr) | Times the limit | Years to lose 1 in. of soil |   |   |   |
| Draft 2 as written | 40 | 150 | 70 | 37.4247 | 12.4749 | 4.2388 |   |   |   |
| Draft 2 slope, 90% cover | 40 | 150 | 90 | 8.3166 | 2.7722 | 19.0744 |   |   |   |
| 3:1 at 40 ft, 90% cover | 33.3 | 40 | 90 | 2.8489 | 0.9496 | 55.6819 |   |   |   |
| 4:1 at 65 ft, 90% cover | 25 | 65 | 90 | 2.9336 | 0.9779 | 54.0749 |   |   |   |
| 4:1 at 65 ft, 88% cover | 25 | 65 | 88 | 3.6181 | 1.206 | 43.8446 |   |   |   |
| The last column takes 1 acre-inch of soil at 1.4 g/cm3 (about 159 tons). |   |   |   |   |   |   |   |   |   |
| D. Thin-soil exception: longest slope at 70% cover |   |   |   |   |   |   |   |   |   |
| Slope (%) | H:V | Draft rule length (ft) | Calculated longest (ft) | Loss at draft rule length |   |   |   |   |   |
| 5 | 20:1 | 145 | 146.753 | 2.9856 |   |   |   |   |   |
| 8 | 12.5:1 | 50 | 51.7294 | 2.9512 |   |   |   |   |   |
| E. Do the factor values line up with what staff saw? Loss at each site on its steepest slope, 2025 cover, assumed 100 ft slope |   |   |   |   |   |   |   |   |   |
| Slope lengths at the sites were not recorded, so read this as a ranking, not a measurement. S and m by the Agriculture Handbook 703 formulas, which reproduce the RUSLE tab. |   |   |   |   |   |   |   |   |   |
| Site | Slope (%) | 2025 cover (%) | C | S | m | Loss, 100 ft (tons/ac/yr) | Erosion note, fall 2025 |   |   |
| S-01 | 18 | 58 | 0.0478 | 2.4762 | 0.6012 | 21.0929 | Bare patches on upper third since 2024 |   |   |
| S-02 | 14 | 93 | 0.0042 | 1.8293 | 0.5679 | 1.3546 | No rills |   |   |
| S-03 | 22 | 61 | 0.0405 | 3.1097 | 0.6253 | 22.6178 | Rills to 3 in., mid-slope |   |   |
| S-04 | 20 | 92 | 0.0048 | 2.7948 | 0.6142 | 2.4006 | No rills |   |   |
| S-05 | 12 | 95 | 0.003 | 1.5016 | 0.5457 | 0.7887 | No rills |   |   |
| S-06 | 40 | 45 | 0.0855 | 5.7394 | 0.6836 | 89.7872 | Gullies to 14 in.; repaired 2024, reopened |   |   |
| S-07 | 25 | 91 | 0.0054 | 3.5746 | 0.6395 | 3.4823 | Few rills &lt; 1 in. in 2022, healed |   |   |
| S-08 | 20 | 72 | 0.0242 | 2.7948 | 0.6142 | 12.1028 | Rills to 2 in. |   |   |
| S-09 | 15 | 67 | 0.0315 | 1.9921 | 0.5774 | 11.0978 | Ponding in spring; rills to 2 in. |   |   |
| S-10 | 16 | 92 | 0.0048 | 2.1542 | 0.586 | 1.8338 | Slow first year, no rills after 2023 |   |   |
| S-11 | 30 | 55 | 0.0565 | 4.3274 | 0.6581 | 44.3724 | Rills to 5 in., some gravel at surface |   |   |
| S-12 | 18 | 93 | 0.0042 | 2.4762 | 0.6012 | 1.8534 | No rills |   |   |

**Sheet: Site\_tests**

| The 12 monitored sites under Draft 2 and under the recommended test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Draft 2: total cover in season 1 against 70%. The transect average stands in for the eye estimate. Recommended: total cover and perennial cover (as a share of the reference area) in season 3 or later. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rills were recorded once, in fall 2025, so the rill limits are checked against the 2025 notes only. S-06 was partly regraded and reseeded in April 2024; under the recommended rule that part would start over. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Pit | Depth (in.) | Placement | Steepest slope (%) | Season 1 total cover (%) | Draft 2 result | Season 3 total cover (%) | Season 3 perennial, % of ref. | Season 3 result | Season 4 total cover (%) | Season 4 perennial, % of ref. | Season 4 result | Meets depth and placement? | Draft 2 result against 2025 condition | Erosion note, fall 2025 |
| S-01 | Walcott North | 6 | Dozer, dry | 18 | 84 | release | 63 | 52.2727 | hold | 58 | 48.8889 | hold | no | released, still short in 2025 | Bare patches on upper third since 2024 |
| S-02 | Lorado | 24 | End dump, dozer spread | 14 | 78 | release | 91 | 92.1348 | release | 93 | 94.4444 | release | yes | right call | No rills |
| S-03 | Farville Cut | 8 | Dozer, dry | 22 | 81 | release | 66 | 55.0562 | hold | 61 | 52.809 | hold | no | released, still short in 2025 | Rills to 3 in., mid-slope |
| S-04 | Bono Hill | 20 | End dump, dozer spread | 20 | 74 | release | 90 | 88.0435 | release | 92 | 92.3077 | release | yes | right call | No rills |
| S-05 | Greensboro Rd | 28 | End dump, dozer spread | 12 | 88 | release | 94 | 97.7528 | release | 95 | 97.8022 | release | yes | right call | No rills |
| S-06 | Herndon Gravel 2 | 6 | Dozer, dry | 40 | 64 | hold | 49 | 35.8696 | hold | 45 | 33.6957 | hold | no | right call | Gullies to 14 in.; repaired 2024, reopened |
| S-07 | Harrisburg East | 22 | End dump, dozer spread | 25 | 86 | release | 90 | 91.2088 | release | 91 | 92.3077 | release | yes | right call | Few rills &lt; 1 in. in 2022, healed |
| S-08 | Whitehall | 10 | Dozer, dry | 20 | 73 | release | 74 | 63.3333 | hold | 72 | 64.4444 | hold | no | released, still short in 2025 | Rills to 2 in. |
| S-09 | Cherry Valley 1 | 24 | Scraper, moist to wet | 15 | 83 | release | 69 | 57.7778 | hold | 67 | 56.6667 | hold | no | released, still short in 2025 | Ponding in spring; rills to 2 in. |
| S-10 | Birdeye | 30 | End dump, dozer spread | 16 | 61 | hold | 88 | 86.8132 | hold | 92 | 93.4783 | release | yes | held, passed later | Slow first year, no rills after 2023 |
| S-11 | Rector Pit | 7 | Dozer, dry | 30 | 79 | release | 60 | 47.7778 | hold | 55 | 44.4444 | hold | no | released, still short in 2025 | Rills to 5 in., some gravel at surface |
| S-12 | St. Francis Bluff | 21 | End dump, dozer spread | 18 | 76 | release | 91 | 93.3333 | release | 93 | 95.5556 | release | yes | right call | No rills |
| Released |   |   |   |   |   | 10 |   |   | 5 |   |   | 6 | 6 | 5 |   |
| Average season 1 total cover, sites released in season 4 |   |   |   |   | 77.1667 |   |   |   |   |   |   |   |   |   |   |
| Average season 1 total cover, sites held in season 4 |   |   |   |   | 77.3333 |   |   |   |   |   |   |   |   |   |   |
| Sites within 10 points of 70% in season 1 (two inspectors were 20 points apart on one slope) |   |   |   |   | 7 |   |   |   |   |   |   |   |   |   |   |
| Would a different number change the answer? Sites released, by threshold and season |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Season |   | Total cover at least (%) | Perennial, % of ref. at least: | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |   |   |   |   |
| 2 |   | 85 |   | 2 | 2 | 2 | 2 | 1 | 0 | 0 | 0 |   |   |   |   |
| 2 |   | 90 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 3 |   | 85 |   | 6 | 6 | 6 | 6 | 6 | 6 | 4 | 1 |   |   |   |   |
| 3 |   | 90 |   | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 1 |   |   |   |   |
| 4 |   | 85 |   | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 2 |   |   |   |   |
| 4 |   | 90 |   | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 2 |   |   |   |   |
| Season 3, perennial % of reference: lowest of the six good sites |   |   |   |   | 86.8132 |   |   |   |   |   |   |   |   |   |   |
| Season 3, perennial % of reference: highest of the six poor sites |   |   |   |   | 63.3333 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sampling**

| How many transects are enough? |   |   |
|---|---|---|
| Uses the spread of perennial cover among transects on the Cover tab. The spread of total cover was not in the data. The range is the 90% confidence half-width for the average. |   |   |
| Number of transects | Typical site | Most variable site-year |
| Std dev among transects (points) | 10.0375 | 14.6 |
| 5 | 9.5697 | 13.9195 |
| 10 | 5.8186 | 8.4633 |
| 12 | 5.2037 | 7.569 |
| 15 | 4.5647 | 6.6396 |
| 20 | 3.881 | 5.645 |
| Gap in season 3 perennial cover between the best of the poor sites and the poorest of the good sites (points) | 22 |   |

**Sheet: Read\_me**

- Crowley's Ridge reclamation monitoring data, 2022 to 2025
- Arkansas Surface Reclamation Board, Field Services. Compiled by G. Nunez, July 2, 2026.
- Sites: the 12 reclaimed pits in the monitoring program. All seeded fall 2021 or spring 2022, so 2022 is growing season 1 for every site.
- Depth\_plots: plots staked inside those pits where the depth of replaced soil was measured with a probe. Three or four per site.
- Cover: September transects. Reference areas are unmined, ungrazed grass on the same landform, within a mile of the pit.
- Borings\_lab: pre-mining borings from recent permit applications. These are different properties from the 12 monitored pits.
- RUSLE: the factor values our staff use. Please stay with these so the numbers line up with ours.
- 2022 was dry from June to late July on the whole Ridge. All four sampling Septembers were otherwise ordinary.
- S-06 was regraded and reseeded in places in April 2024 after gullying. The transects were left where they were.
- Plots 05-4 and 07-4 were built with a scraper to finish the job. The rest of those two sites was end dumped.
- Yields are dry matter. No site was grazed or hayed before clipping in 2025.

… (5 more sheets in the original file: Sites, Depth\_plots, Cover, Borings\_lab, RUSLE)

## Rule9\_SubpartD\_letter\_report.docx

[Open the file](output/Rule9_SubpartD_letter_report.docx) · Word document, 290 KB

**Halbrook Dane, Inc.**

Earth and Environment Group, Jonesboro, Arkansas

July 24, 2026

Svetlana Gonzalez, Rules Coordinator  
Arkansas Surface Reclamation Board  
Rules and Standards Office, 2210 Capitol Mall Drive  
Little Rock, Arkansas

**Re: Soil and vegetation standards for Rule 9, Subpart D. Contract ASRB-25-014, Task Order 6**

Dear Ms. Gonzalez:

Draft 2 would have released the bond on 10 of the 12 pits you monitor. Four of those 10 have since dropped below 70 percent cover, and a fifth has stalled at 72 percent with rills. Your data show why: too little soil, soil packed too tight, and a test taken while the nurse crop was still hiding the problem.

We recommend 20 inches of loosely placed soil, slopes no steeper than 3:1 with benches closer together, and a test of the permanent grass in the third growing season or later. The six pits with at least 20 inches of loose soil all pass that test by the fourth season. None of the other six does.

**Exhibit 1. What we recommend, and how firm it is**

[TABLE]

“Firm” means the data settle it. “Fair” means the data point one way but leave gaps. “Our judgment” means the Board needs a number and the data do not supply one. Attachment A has the replacement text. The workbook has every calculation.

#### Question 1. Soil depth and placement

**Recommendation.** Six inches is not enough. Require an average of 20 inches of suitable soil over the gravelly spoil, with no spot under 16 inches. Put all the salvaged topsoil on top, at least 4 inches of it, and allow subsoil for the rest. Limit how tight the soil may be, and leave the choice of machine to the operator.

##### Why 20 inches

Staff clipped 37 plots where the soil had been placed loose. With 6 inches of soil, yield was about 48 percent of what the unmined grass nearby (the reference area) produced. Each added inch brought about 3.5 points more until the depth reached 19 inches. From there yield held level at about 94 percent, and plots with 24 to 36 inches did no better. The data put the leveling-off point between 18.3 and 20.2 inches. We chose 20 to be near the top of that range.

**Exhibit 2. Yield rises with depth, then levels off at about 19 inches**

(picture: Scatter chart of forage yield against soil depth. Loose plots rise to about 94 percent of reference at 19 inches and level off. Scraper plots fall well below.)

Plots had from 3½ to 7 inches of topsoil. At a given total depth, more topsoil did not raise yield, so subsoil can make up the rest. Topsoil should still all be saved, because it holds most of the organic matter. The thinnest topsoil in your borings is 4 inches, so we set the minimum there.

**Cost.** At the Producers Association’s figure of \$3.10 per cubic yard, 20 inches costs about \$8,300 an acre, or \$5,800 more than 6 inches. It is less where soil goes straight from the new cut to the old one. Each inch is about \$420. If the Board has to trade depth for cost, 18 inches is the least we could support. It saves about \$830 an acre and gives up about 4 points of yield. Twelve inches would give only about 69 percent of reference yield.

##### Why placement belongs in the rule

Six plots were finished with a scraper. Their density was 1.66 to 1.74 g/cm³, against 1.33 to 1.49 on the loose plots, and they yielded 24 points less on average than loose soil of the same depth. One had 29.5 inches of soil and produced what we would expect from 15 inches placed loose. At Cherry Valley 1 (S‑09), 24 inches of tight soil ponded water in spring and the cover failed.

That soil also went down moist to wet, so the data cannot tell us how much was the machine and how much was the moisture. The rule does not need to know. It can set the condition of the finished ground. The inspector checks with a cone penetrometer and pulls a density core only where the ground is tight. The word “firmed” should come out of § 9.405, because it asks for the wrong thing.

**How firm.** The depth result is the strongest in this letter. A more gradual curve fits the plots less well and puts yield at 20 inches at 90 percent instead of 94. The main limit is that all the yields come from one clipping, in June 2025. Also, fresh soil settles, so an operator who stops at exactly 20 inches will end up with a little less. On density, no plot fell between 1.49 and 1.66, and four of the six tight plots are at one pit. The limit belongs somewhere in that gap, and 1.55 is our choice within it. Your cores were taken 6 to 12 inches down. We carried the limit to 18 inches so a tight layer cannot hide under a loosened top. The 300 psi penetrometer screen is common practice, not a result from your data.

#### Question 2. Suitable material

**Recommendation.** Change Table 1. As drafted it turns away the good soil on the Ridge and lets in the one material that should be kept out. We ran every layer in your 16 borings through it.

**Exhibit 3. Boring layers that meet each version of Table 1**

| **Material**      | **Layers** | **Meet Draft 2** | **Meet our version** | **What it is**                                                |
|-------------------|------------|------------------|----------------------|---------------------------------------------------------------|
| Topsoil           | 16         | 0                | 16                   | Mostly acid silt loam, gravelly on the knobs. Average pH 5.3. |
| Loess subsoil     | 30         | 0                | 30                   | Wind-laid silt under the topsoil. Average pH 5.0.             |
| Fragipan          | 9          | 0                | 9, but not counted   | Dense, brittle natural layer, 2 to 3 ft down                  |
| Sodic subsoil     | 2          | 2                | 0                    | High-sodium layer on the foot terrace (Foley soil)            |
| Gravelly material | 19         | 0                | 0                    | 26 to 67% rock                                                |

- **pH: change 5.5 to 4.5.** All 30 loess subsoil layers and 11 of 16 topsoils are below 5.5. That is normal for the Ridge, and lime corrects it. Topsoils under 5.5 need about 1 to 2½ tons of lime per acre, which § 9.407(a) already covers.

- **Organic matter: change 2.0 to 1.0 percent.** Only 3 of 16 undisturbed topsoils reach 2.0. At 1.0, every topsoil passes and no subsoil does, so the test still catches subsoil passed off as topsoil.

- **Sodium: add a limit.** The two sodic layers pass Draft 2 because it never tests for sodium. Set the sodium adsorption ratio, or SAR, at 8 or less for subsoil. Every other layer is at 3.1 or below, and the sodic ones are above 15.

- **Fragipan: leave it out.** It passes the chemistry, but in place it averages 1.70 g/cm³. There is enough good loess above it.

- **Rock, salt (electrical conductivity) and texture: keep.** The rock limit does its job. The other two rejected nothing in these borings, and they do no harm.

**Is the soil there?** At 13 of 16 borings, yes. They have 25 inches or more of suitable soil above the fragipan or gravel, so even the tightest can meet 20 inches by recovering four-fifths of it. But only 9 of 16 have 6 inches of topsoil, so Draft 2’s own topsoil depth could not be met at the other 7 from what is there.

The other three borings are short. Two are Saffell soils on gravelly knobs, with 4 to 5 inches of suitable soil. One is the Foley soil, with 16 inches above the sodic layer. Operators should first bring in loess from deeper parts of the same permit. Where the whole permit area comes up short, § 9.405(e) lets them replace what was there, on gentle slopes only.

**How firm.** The mismatch is plain in the borings, though they come from other properties than the 12 monitored pits, and none is in St. Francis County. A pH limit of 4.5 rests partly on the plots: they reached full yield with lime at seeding, but nobody recorded the pH of the subsoil beneath. Any SAR limit from about 4 to 15 would sort these borings the same way. We chose 8, well below the 13 at which soil is classed as sodic, because silty soils can lose their structure below that.

#### Question 3. Grades and slope lengths

**Recommendation.** Allow nothing steeper than 3:1, and nothing steeper than 4:1 on hayland. Replace the single 150-foot limit with a length for each grade.

**Exhibit 4. How far a slope may run before a bench, at 90 percent ground cover**

| **Grade**                | **Longest slope (ft)** | **Soil loss at that length (tons/ac/yr)** | **Soil loss at Draft 2’s 150 ft (tons/ac/yr)** |
|--------------------------|------------------------|-------------------------------------------|------------------------------------------------|
| 2.5:1 (40%)              | Not allowed            | –                                         | 8.3                                            |
| 3:1 (33%)                | 40                     | 2.8                                       | 6.9                                            |
| 4:1 (25%)                | 65                     | 2.9                                       | 5.0                                            |
| 5:1 (20%)                | 100                    | 3.0                                       | 3.8                                            |
| 6:1 (16.7%)              | 140                    | 3.0                                       | 3.1                                            |
| 8:1 to 20:1 (12.5 to 5%) | 290                    | 3.0 or less                               | 2.1 or less                                    |
| Flatter than 20:1 (5%)   | No limit               | 1.4 at 1,000 ft                           | 0.7                                            |

**Why.** We used the erosion equation and factor values your staff use (RUSLE) and solved for the longest slope that stays within the Board’s 3 tons. At its own limits, a 2.5:1 slope 150 feet long with 70 percent cover, Draft 2 allows about 37 tons an acre a year. That is 12 times the Board’s limit, or an inch of soil about every four years. Better cover alone does not save it: at 90 percent the same slope still loses 8 tons.

Cover is what makes these lengths work. At 80 percent cover, a 4:1 slope could run only 20 feet. That is why our vegetation test asks for 90 percent.

On use, Mr. Wagner will bush-hog a 3:1 slope but will not run a hay rig on anything steeper than 4:1, so we drew the hayland line there. Mr. Brooks told you 3:1 is workable and benches are no trouble if he knows the spacing first. The rule text gives him that spacing in a table. A bench only restarts the count if it catches the water from above, so the text says that too.

**How firm.** The arithmetic is sound if the factor values are. As a check, we applied them to your 12 pits, assuming 100-foot slopes because no lengths were recorded. The six good pits came out under 4 tons and the six poor ones over 11, which lines up with staff’s erosion notes. Two cautions:

- No monitored slope steeper than 25 percent had enough soil, so nothing in the field shows a 3:1 slope holding 90 percent cover. If the Board wants more margin, make 4:1 the limit everywhere. Nothing else in the standard would have to change.

- The lengths have little margin built in. At 88 percent cover, the longest 4:1 slope would lose 3.6 tons, not 3.

#### Question 4. Vegetation test

**Recommendation.** Measure total ground cover and perennial cover along 100-foot tapes, one point per foot, on at least 10 transects. Do it in September of the third growing season or any later one. Release the rest of the bond when total cover averages 90 percent, perennial cover is at least 80 percent of the reference area’s, and no rill is deeper than 1 inch.

**When.** In the first September, the six pits that went on to hold 90 percent cover averaged 77 percent. So did the six that did not. The nurse crop was doing the covering. Farville Cut (S‑03), next to Mr. Wagner’s lease, stood at 81 percent that first year and 61 percent by the fourth. In the second season no pit had reached 90 percent. By the third, five of the six good ones had.

**Exhibit 5. Cover over four seasons. The first year does not separate good pits from poor ones**

(picture: Two line charts of total cover and perennial cover over four growing seasons. Six pits with 20 inches or more of loose soil rise above 90 percent total cover. Six with thin or tight soil stall or decline.)

**What.** Total cover is what holds the soil, and 90 percent is the figure behind the slope lengths. Perennial cover shows whether it will last. In the third season the good pits had 87 to 98 percent of the reference area’s perennial cover and the poor ones 36 to 63 percent. Any line from 65 to 85 gives the same result, and we suggest 80. Draft 2 defines a reference area but never uses it.

**How.** Two inspectors called the same slope 65 and 85 percent by eye, one on each side of Draft 2’s line. Seven of the 12 pits were within 10 points of 70 in their first year. A tape and a count takes the guesswork out. Ten transects put the average perennial cover within about 6 points on a typical pit. In the third season the gap between the best of the poor pits and the poorest of the good ones was 22 points.

Draft 2 releases five pits that still fell well short in 2025 (S‑01, S‑03, S‑08, S‑09 and S‑11) and holds one that succeeded: Birdeye (S‑10), planted to native grasses, which start slowly. Under our test Birdeye waits until the fourth season and passes.

**How firm.** The case for waiting and for counting is firm. The percentages have less room. Bono Hill and Harrisburg East passed the third season at exactly 90 percent, so some good pits will need a fourth year. Rills were recorded only in fall 2025. By then the good pits had none open, and five of the six poor ones had rills or gullies from 2 to 14 inches deep. Draft 2’s 6-inch limit would have caught only one of them. Part of S‑06 was reseeded in 2024; under our text that part would start its count again. The test does not measure yield. The depth and density checks stand in for that.

**Exhibit 6. The 12 monitored pits under Draft 2 and under our test**

| **Pit**                | **Soil**      | **First-season total cover** | **Draft 2**  | **Third season: total / perennial\*** | **Our test, third season** | **Fourth season: total / perennial\*** | **Our test, fourth season** |
|------------------------|---------------|------------------------------|--------------|---------------------------------------|----------------------------|----------------------------------------|-----------------------------|
| S-01 Walcott North     | 6 in., loose  | 84%                          | Release      | 63 / 52                               | Hold                       | 58 / 49                                | Hold                        |
| S-02 Lorado            | 24 in., loose | 78%                          | Release      | 91 / 92                               | Release                    | 93 / 94                                | Release                     |
| S-03 Farville Cut      | 8 in., loose  | 81%                          | Release      | 66 / 55                               | Hold                       | 61 / 53                                | Hold                        |
| S-04 Bono Hill         | 20 in., loose | 74%                          | Release      | 90 / 88                               | Release                    | 92 / 92                                | Release                     |
| S-05 Greensboro Rd     | 28 in., loose | 88%                          | Release      | 94 / 98                               | Release                    | 95 / 98                                | Release                     |
| S-06 Herndon Gravel 2  | 6 in., loose  | 64%                          | Hold         | 49 / 36                               | Hold                       | 45 / 34                                | Hold                        |
| S-07 Harrisburg East   | 22 in., loose | 86%                          | Release      | 90 / 91                               | Release                    | 91 / 92                                | Release                     |
| S-08 Whitehall         | 10 in., loose | 73%                          | Release      | 74 / 63                               | Hold                       | 72 / 64                                | Hold                        |
| S-09 Cherry Valley 1   | 24 in., tight | 83%                          | Release      | 69 / 58                               | Hold                       | 67 / 57                                | Hold                        |
| S-10 Birdeye           | 30 in., loose | 61%                          | Hold         | 88 / 87                               | Hold                       | 92 / 93                                | Release                     |
| S-11 Rector Pit        | 7 in., loose  | 79%                          | Release      | 60 / 48                               | Hold                       | 55 / 44                                | Hold                        |
| S-12 St. Francis Bluff | 21 in., loose | 76%                          | Release      | 91 / 93                               | Release                    | 93 / 96                                | Release                     |
| **Released**           |               |                              | **10 of 12** |                                       | **5 of 12**                |                                        | **6 of 12**                 |

\*Total cover in percent, then perennial cover as a percent of the reference area’s. Transect averages stand in for the Draft 2 eye estimate.

#### How the pieces fit together

The slope lengths hold at 90 percent cover. The test asks for 90 percent cover. Only pits with 20 inches or more of loose soil reached it, and most borings show that much soil is there to save. The thin-soil exception has its own matched set. Total cover there may be 70 percent, about what Whitehall (S‑08) held on 10 inches. To stay within 3 tons at that cover, grades may be no steeper than 8 percent and slopes no longer than 50 feet, or 145 feet at 5 percent or flatter. This set is mostly our judgment.

**Settled sections.** Section 9.403 has to change. It saves only topsoil, and the definition of “spoil” takes in the loess the operator will need. The new text adds saving subsoil separately and keeping it on the permit area until there is enough. Section 9.407 needs no change, nor does § 9.409.

#### What people asked for on June 17

| **Who**                             | **What they asked**                                                                                                              | **What we recommend**                                                                                                                                                                            |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Julie Peters, Producers Association | Subsoil for anything past 6 in.; a way out where soil was never there; no more than three seasons of bond; part of it back early | Yes to subsoil, the exception and the early share. The test opens in the third season, and five of the six good pits passed then, but a pit that misses stays bonded. We could not support 6 in. |
| Pedro Brooks, Cache Bluff Gravel    | No named equipment; 2.5:1 slopes; whether he can use topsoil under pH 5.5                                                        | No equipment is named. He can use his scrapers if the ground is loose enough when he finishes. He can use his topsoil, with lime. We could not support 2.5:1.                                    |
| Bryan Wagner, Conservation District | Judge what is still growing after the nurse crop; hay ground no steeper than 4:1                                                 | Yes to both.                                                                                                                                                                                     |
| George Nunez, Field Services        | Count points on a tape; nothing that needs a model on site                                                                       | Yes. Every check uses a tape, clinometer, probe, penetrometer, density core or lab sheet.                                                                                                        |

#### What would make the numbers firmer

None of this needs to hold up the August 6 meeting. In order of value: penetrometer readings next to new density cores on the existing plots; a second year of clipping; subsoil pH on the plots; and cover on the first 3:1 slopes built with full soil depth. We suggest the Board look at the density limit and the 3:1 grade again once those are in.

We would be glad to answer the committee’s questions.

Sincerely,

Barbara Little  
Earth and Environment Group  
Halbrook Dane, Inc.

Attachment A: Replacement text for Rule 9, Subpart D  
Enclosure: Rule9_SubpartD_calculations.xlsx

#### Attachment A. Replacement text for Rule 9, Subpart D

Each section below replaces the whole of the same section in Discussion Draft 2. Sections 9.401, 9.407 and 9.409 stay as they are.

**§ 9.402 Definitions**

> "Final grade" means the slope of the land surface after backfilling, grading and soil replacement are complete.
>
> "Fragipan" means a dense, brittle subsoil layer, shown as Bx or Btx in a soil boring log.
>
> "Ground cover" means the percentage of the soil surface covered by living plants and litter. Rock is not ground cover.
>
> "Growing season" means April 1 through September 30. For land seeded in spring, the first growing season is the one in that same year. For land seeded in fall, it is the one in the next year.
>
> "Perennial cover" means the percentage of the soil surface covered by living perennial plants. Annual plants, litter and noxious weeds are not perennial cover.
>
> "Reference area" means an unmined area of permanent grass, on the same landform as the permit area, that is managed in the same way and approved by the Director.
>
> "Spoil" means overburden, fragipan, reject sand and gravel, and other material moved in mining that is not topsoil or subsoil.
>
> "Subsoil" means soil below the topsoil and above any fragipan or gravelly layer that meets the limits for subsoil in Table 1.
>
> "Suitable soil material" means topsoil or subsoil that meets Table 1.
>
> "Topsoil" means the A or Ap horizon.

**§ 9.403 Salvage and storage**

\(a\) The operator shall remove all topsoil, as a separate layer, before any other disturbance.

\(b\) After the topsoil is removed, the operator shall remove and keep enough subsoil to meet § 9.405. Subsoil shall be kept separate from topsoil and from spoil.

\(c\) Topsoil or subsoil that will be stored for more than 30 days shall be stockpiled on a stable site, seeded, and marked with signs. Topsoil and subsoil shall be in separate stockpiles.

\(d\) Topsoil shall not be sold or removed from the permit area. Subsoil shall not be sold or removed from the permit area until the Director finds in writing that enough has been kept to meet § 9.405 on all affected land.

**§ 9.404 Final grades**

\(a\) No final grade shall be steeper than 3 horizontal to 1 vertical (33 percent). Where the approved postmining land use is hayland, no final grade shall be steeper than 4 horizontal to 1 vertical (25 percent).

\(b\) No slope shall run farther than the length in Table 2 without a bench or diversion. Length is the horizontal distance from where runoff starts to a bench, a diversion or the toe of the slope.

\(c\) The grade used in Table 2 is the steepest grade found over any 25 feet of the slope.

Table 2. Longest slope without a bench or diversion.

| **Grade**                                               | **Longest slope, measured horizontally** |
|---------------------------------------------------------|------------------------------------------|
| Steeper than 4:1, up to 3:1 (over 25 to 33 percent)     | 40 feet                                  |
| Steeper than 5:1, up to 4:1 (over 20 to 25 percent)     | 65 feet                                  |
| Steeper than 6:1, up to 5:1 (over 16.7 to 20 percent)   | 100 feet                                 |
| Steeper than 8:1, up to 6:1 (over 12.5 to 16.7 percent) | 140 feet                                 |
| From 20:1 up to 8:1 (5 to 12.5 percent)                 | 290 feet                                 |
| Flatter than 20:1 (under 5 percent)                     | No limit                                 |

\(d\) Benches and diversions shall be at least 10 feet wide, shall catch the runoff from the slope above, and shall drain to a stable outlet. Runoff from land above the graded area shall be turned away from it.

**§ 9.405 Soil replacement**

\(a\) The operator shall replace an average of at least 20 inches of suitable soil material over all affected land. No point checked under (c) shall have less than 16 inches.

\(b\) All salvaged topsoil shall be spread evenly as the top layer, at least 4 inches thick. The rest of the depth may be topsoil or subsoil.

\(c\) Depth shall be measured with a soil probe at 10 or more points spread over the area, plus one point for each acre over 10.

\(d\) Replaced soil shall be left loose enough for roots. Its bulk density from 6 to 18 inches below the surface shall not be more than 1.55 grams per cubic centimeter, oven dry and corrected for rock fragments. Where spoil is shallower than 18 inches, the limit applies down to the spoil. It shall be checked as follows:

> \(1\) The inspector shall push a cone penetrometer to 18 inches, or to the spoil if shallower, at each point in (c), when the soil is moist but not saturated. If no more than 1 point in 5 reads over 300 pounds per square inch, the soil meets this paragraph.
>
> \(2\) If more points read over 300, the inspector shall take at least three density cores from the places and depths with the highest readings. The soil meets this paragraph if no core is over 1.55.
>
> \(3\) Soil that does not meet this paragraph shall be loosened and checked again.

\(e\) Thin-soil exception. The Director may approve less depth where premining borings show that the whole permit area does not hold enough suitable soil material to meet (a). The operator shall first meet (a) on as much of the land as the soil will cover. On the rest:

> \(1\) The operator shall replace all the suitable soil material there is, averaging at least 9 inches. Soil with up to 35 percent rock fragments by volume may be used. The 16-inch limit in (a) does not apply. The 4-inch limit in (b) does not apply where less topsoil was there before mining.
>
> \(2\) No final grade shall be steeper than 12.5:1 (8 percent). No slope shall run more than 50 feet without a bench or diversion, or 145 feet where the grade is 20:1 (5 percent) or flatter. These limits apply in place of § 9.404(a) and Table 2.
>
> \(3\) The reference area shall be on the same kind of thin soil.

\(f\) The operator shall not seed until the Director has approved grades, depth, bulk density and soil material.

**§ 9.406 Suitable soil material**

\(a\) Topsoil and subsoil shall meet Table 1. Samples shall be taken before the material is stripped.

Table 1. Limits for suitable soil material. One composite sample for each 5 acres and each material.

| **Property**                           | **Limit**                                                                  | **Method**              |
|----------------------------------------|----------------------------------------------------------------------------|-------------------------|
| pH                                     | 4.5 to 8.5                                                                 | 1:1 in water            |
| Electrical conductivity                | Not more than 4 dS/m                                                       | Saturation extract      |
| Sodium adsorption ratio (subsoil only) | Not more than 8                                                            | Saturation extract      |
| Organic matter (topsoil only)          | Not less than 1.0 percent                                                  | Loss on ignition        |
| Rock fragments over 2 mm               | Not more than 20 percent by volume, except as allowed by § 9.405(e)        | Field sieve or estimate |
| Texture                                | Sandy loam, loam, silt loam, sandy clay loam, clay loam or silty clay loam | Hydrometer              |

\(b\) Material outside any limit in Table 1 shall not be placed as topsoil or subsoil.

\(c\) Fragipan shall not be counted toward the depth required by § 9.405.

\(d\) Topsoil or subsoil that is acid but within the pH limit in Table 1 may be used. It shall be limed as § 9.407(a) requires.

**§ 9.408 Vegetation standard and bond release**

\(a\) Vegetation is successful when all of the following are met:

> \(1\) Total ground cover averages at least 90 percent, or 70 percent on land approved under § 9.405(e).
>
> \(2\) Perennial cover averages at least 80 percent of the perennial cover on the reference area, measured in the same month.
>
> \(3\) No rill or gully is deeper than 1 inch.

\(b\) Cover shall be measured in September, in the third growing season after seeding or any later one. Land that is regraded, resoiled or reseeded starts a new count of growing seasons for the part that was reworked. Neither the reclaimed land nor the reference area shall be grazed or hayed in the 30 days before it is measured.

\(c\) Cover shall be measured on line-point transects. Each transect is a 100-foot tape with one point at each foot. At each point the inspector shall record perennial plant, annual plant, litter touching the soil, rock or bare soil. Total ground cover is the sum of the first three.

\(d\) The inspector shall run at least 10 transects on the reclaimed land, plus one for each 2 acres over 10, and at least 5 on the reference area. Starting points shall be picked at random before the inspector walks the area. Where slopes steeper than 6:1 cover 1 acre or more, at least 5 of the transects shall be on those slopes, and those transects shall also average at least 90 percent total ground cover.

\(e\) The Director shall release the bond in two parts:

> \(1\) 50 percent when grades, soil depth, bulk density and soil material have been approved under §§ 9.404 through 9.406 and the land has been seeded and mulched under § 9.407.
>
> \(2\) The rest when (a) is met. If (a) is not met, the area may be measured again in any later September.
