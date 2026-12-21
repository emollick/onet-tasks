# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LanesCreek\_2026\_Wheat\_Imagery\_Numbers.xlsx

[Open the file](output/LanesCreek_2026_Wheat_Imagery_Numbers.xlsx) · Excel workbook, 1.2 MB

**Sheet: Read me**

| Lanes Creek Farm, 2026 wheat imagery: numbers behind the report |   |
|---|---|
| Sheets |   |
| Scouting stops | Where to stand, acres, and the index in and outside each spot at every date |
| Fields | Index, March cover and May 6 readability by field |
| Soils | Index by soil and date, and May 6 by field and soil |
| What explains it | Split of the variation at each date |
| Rain and water | Daily rain and demand since March 17, totals between scenes, months against normal |
| March cover readings | Crystal's 20 stops and the line that turns the index into percent cover |
| Pixels | The pixel values the averages are built on |
| How it was done |   |
| Reflectance | (DN - 1000) / 10000 on every band and date, per the imagery readme, before any index |
| Canopy index | NDRE = (B08 - B05) / (B08 + B05). Chosen over NDVI because NDVI flattens out in thick April wheat. NDVI is listed alongside and orders the soils the same way on May 6. |
| Resolution | B05 is 20 m native, so NDRE edges are soft. The LC-3 strip was measured on the 10 m bands. |
| Cloud and shadow | Scene classes 3, 8, 9 and 10, widened by 2 pixels because the readme says edges can be off by a pixel or two. Index values under the shadow can look normal and were not used. |
| Field edges | Outer 15 m left out of averages |
| Expected for its soil | Average for that soil and date in the seven fields with the same variety, planted October 24 to 27 |
| What counts as a spot | At least 0.5 acre, 0.08 or more below what its soil should show on May 6. Only spots 1 to 3 and LC-5 met it. |
| What was checked |   |
| Registration | Fields, soils and scenes line up. No shift was needed. Soil lines sit within a pixel or two of what the canopy shows. |
| Acres | Field boundaries match the acres in Justin's log within 0.1 acre |
| Canopy stops | All 20 fall inside the field they are logged to |
| Weather file | 222 days, none missing. The gauge and logger notes are from December and January, before the dry spell. |
| LC-3 topdress | The log shows all of LC-3 at 90 lb N, finished March 9. The strip says part of it may not have been. Worth asking Justin. |
| What to keep in mind |   |
| Soil test | Sampled November 19, 2024, one composite per field, so it is 18 months old |
| LC-6 | Different variety (Liberty 5658), planted November 22. Not used as a comparison field. |
| Yield | No yield data in the file. Nothing here estimates yield loss. |

**Sheet: Scouting stops**

| Spots to walk, Thursday May 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates are WGS 84 decimal degrees. In = stand here first. Compare = same soil outside the spot. Index = NDRE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Where | Acres | In, lat | In, lon | Compare, lat | Compare, lon | Feb 20 in | Feb 20 outside | Mar 17 in | Mar 17 outside | Apr 11 in | Apr 11 outside | May 6 in | May 6 outside | Most likely cause |
| 1 | LC-8 Bottom Mid, northwest | 3.1 | 35.0195 | -80.3482 | 35.0187 | -80.3478 | 0.3169 | 0.3218 | 0.4739 | 0.4809 | 0.6347 | 0.6378 | 0.2856 | 0.5426 | Arrived after April 11 on deep soil. Leaf disease first on the list; also root or crown rot, insects, lodging. No fungicide in LC-8. |
| 2 | LC-3 Hilltop, full-length N-S strip | 5.8 | 35.0285 | -80.3439 | 35.0285 | -80.343 | 0.3363 | 0.3363 | 0.4876 | 0.4928 | 0.5145 | 0.636 | 0.398 | 0.5369 | Two 90 ft topdress passes missed or badly shorted (strip about 180 ft wide). |
| 3 | LC-1 Church, southeast | 1.8 | 35.026 | -80.3526 | 35.0258 | -80.3517 | 0.3049 | 0.3207 | 0.4264 | 0.4758 | 0.4833 | 0.595 | 0.2773 | 0.4454 | Thin Goldston-type ground not on the soil map. |
| 4 | LC-5 Middle, whole field | 43 | 35.0229 | -80.3477 | 35.0218 | -80.3525 | 0.2611 | 0.3094 | 0.3863 | 0.4654 | 0.5297 | 0.6014 | 0.3857 | 0.4619 | Low pH (5.2, Nov 2024), lime not spread. |
| A | LC-3 Hilltop, thin ground, reference |   | 35.0266 | -80.3402 |   |   |   |   |   |   |   |   |   |   |   |
| B | LC-2 Long Pine, under May 6 shadow (two points) |   | 35.0281 | -80.3496 | 35.0288 | -80.3489 |   |   |   |   |   |   |   |   |   |
| How the acres were drawn |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spots 1 and 3: the connected area below the midpoint between the spot and the wheat around it on May 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spot 2: a 56 m (about 180 ft) wide strip, full field length. Width comes from the 10 m red and infrared bands. 56 m / 27.4 m boom = 2.0 passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen left over if two passes were skipped: 5.8 ac x 90 lb/ac = about 520 lb N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spot 4: in = Badin soil in LC-5, outside = Badin soil in the seven comparison fields. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fields**

| Field by field |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages are live formulas over the Pixels sheet, pixels at least 15 m inside the field edge. May 6 leaves out cloud and shadow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Acres | Planted | Variety | Soil pH | NDRE Feb 20 | NDRE Mar 17 | NDRE Apr 11 | NDRE May 6 | NDVI Feb 20 | NDVI Mar 17 | NDVI Apr 11 | NDVI May 6 | Green cover Mar 17, % | NDRE vs soils, Mar 17 | NDRE vs soils, May 6 |
| LC-1 Church | 48.2 | 2025-10-24 | Hilliard | 6.1 | 0.3135 | 0.4582 | 0.571 | 0.4249 | 0.5025 | 0.6775 | 0.7882 | 0.6308 | 65.6173 | -0.0027 | -0.0174 |
| LC-2 Long Pine | 41.7 | 2025-10-24 | Hilliard | 6.2 | 0.2974 | 0.4372 | 0.5806 | 0.4362 | 0.4797 | 0.6548 | 0.7957 | 0.6422 | 62.5263 | -0.0007 | 0.0035 |
| LC-3 Hilltop | 56.7 | 2025-10-25 | Hilliard | 6.1 | 0.3305 | 0.4821 | 0.5899 | 0.4557 | 0.5223 | 0.7043 | 0.8115 | 0.6686 | 69.157 | 0.009 | -0.0102 |
| LC-4 Barn West | 45.1 | 2025-10-25 | Hilliard | 6 | 0.2868 | 0.425 | 0.5732 | 0.4344 | 0.4689 | 0.6411 | 0.7896 | 0.6404 | 60.7173 | -0.0058 | -0.0064 |
| LC-5 Middle | 43 | 2025-10-26 | Hilliard | 5.2 | 0.2474 | 0.3623 | 0.5 | 0.3522 | 0.4183 | 0.5722 | 0.7222 | 0.5529 | 51.4617 | -0.0733 | -0.0679 |
| LC-6 Old Dairy | 44.3 | 2025-11-22 | Liberty 5658 | 6.3 | 0.2009 | 0.3592 | 0.578 | 0.4944 | 0.3424 | 0.553 | 0.7911 | 0.7007 | 51.0028 | -0.1101 | 0.0106 |
| LC-7 Bottom West | 30.8 | 2025-10-27 | Hilliard | 6 | 0.276 | 0.4184 | 0.5931 | 0.4799 | 0.4556 | 0.635 | 0.8069 | 0.6874 | 59.7444 | -0.0181 | -0.0179 |
| LC-8 Bottom Mid | 38.7 | 2025-10-27 | Hilliard | 6.1 | 0.2909 | 0.4458 | 0.6323 | 0.5329 | 0.4766 | 0.6694 | 0.8441 | 0.7386 | 63.7943 | 0.0045 | -0.0371 |
| LC-9 Bottom East | 38.5 | 2025-10-27 | Hilliard | 6.2 | 0.2584 | 0.3904 | 0.5857 | 0.494 | 0.435 | 0.6108 | 0.803 | 0.7029 | 55.6143 | -0.0061 | -0.0001 |
| All wheat | 387 |   |   |   | 0.2804 | 0.4227 | 0.5773 | 0.4543 | 0.4585 | 0.6382 | 0.7941 | 0.6613 | 60.376 |   |   |
| "NDRE vs soils" is the field average gap between each pixel and the comparison-field average for its soil, using pixels at least 20 m from a soil line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Soils**

| Canopy by soil and date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Comparison fields only: LC-1, 2, 3, 4, 7, 8, 9 (Hilliard, planted October 24 to 27), at least 20 m from soil lines, spots 1 to 3 left out. Live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Soil | Acres in wheat | Rock, in. | Water held, 0-40 in. | Drainage | Map symbol | NDRE Feb 20 | NDRE Mar 17 | NDRE Apr 11 | NDRE May 6 | NDVI Feb 20 | NDVI Mar 17 | NDVI Apr 11 | NDVI May 6 | NDRE change Apr 11 to May 6 | Green cover Mar 17, % |
| Goldston | 49.8906 | 10-20 | 1.5 | Well drained | GoC | 0.3164 | 0.4372 | 0.4686 | 0.2571 | 0.5082 | 0.66 | 0.6935 | 0.4567 | -0.2115 | 62.5277 |
| Badin | 155.973 | 20-40 | 3.9 | Well drained | BaB | 0.3094 | 0.4654 | 0.6014 | 0.4619 | 0.4987 | 0.6879 | 0.8161 | 0.6702 | -0.1394 | 66.6874 |
| Cid | 60.3431 | 20-40 | 4.3 | Somewhat poorly drained | CmB | 0.2422 | 0.3584 | 0.565 | 0.4347 | 0.4128 | 0.5703 | 0.7852 | 0.6443 | -0.1303 | 50.8745 |
| Tatum | 85.8938 | 40-60 | 6.2 | Well drained | TaB | 0.3369 | 0.4972 | 0.6477 | 0.5646 | 0.5252 | 0.7126 | 0.8543 | 0.7701 | -0.0831 | 71.3793 |
| Chewacla | 34.8666 | &gt;60 | 8.4 | Somewhat poorly drained | ChA | 0.2269 | 0.3634 | 0.6271 | 0.6264 | 0.3994 | 0.5888 | 0.8413 | 0.8367 | -0.0007 | 51.6141 |
| NDRE on May 6 by field and soil (median, 15 m inside the edge, cloud and shadow left out; blank = under 0.4 acre) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Goldston | Badin | Cid | Tatum | Chewacla |   |   |   |   |   |   |   |   |   |   |
| LC-1 | 0.2609 | 0.4409 | 0.43 | 0.563 |   |   |   |   |   |   |   |   |   |   |   |
| LC-2 | 0.2471 | 0.4369 | 0.4456 | 0.5726 |   |   |   |   |   |   |   |   |   |   |   |
| LC-3 | 0.2763 | 0.467 |   | 0.5593 |   |   |   |   |   |   |   |   |   |   |   |
| LC-4 | 0.2543 | 0.4545 | 0.4323 | 0.5697 |   |   |   |   |   |   |   |   |   |   |   |
| LC-5 | 0.2045 | 0.3822 | 0.3902 |   | 0.4224 |   |   |   |   |   |   |   |   |   |   |
| LC-6 | 0.2811 | 0.4696 |   | 0.5809 |   |   |   |   |   |   |   |   |   |   |   |
| LC-7 |   | 0.461 | 0.4317 | 0.524 | 0.5892 |   |   |   |   |   |   |   |   |   |   |
| LC-8 |   | 0.4735 |   | 0.5381 | 0.635 |   |   |   |   |   |   |   |   |   |   |
| LC-9 | 0.2631 | 0.4833 | 0.445 |   | 0.6196 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: What explains it**

| How much of the variation each factor accounts for |   |   |   |   |
|---|---|---|---|---|
| Canopy index (NDRE) across all nine fields, 15 m inside the edge, using the pixels readable on all four dates. Variation = variance x 10,000. |   |   |   |   |
| Share of variation | Feb 20 | Mar 17 | Apr 11 | May 6 |
| Soil type | 0.2426 | 0.3761 | 0.6102 | 0.71 |
| LC-5 and LC-6 field effects | 0.5247 | 0.355 | 0.099 | 0.0412 |
| Spots 1, 2 and 3 | 0.0017 | 0.0027 | 0.0601 | 0.0863 |
| Not assigned | 0.231 | 0.2662 | 0.2307 | 0.1624 |
| Amount | Feb 20 | Mar 17 | Apr 11 | May 6 |
| Soil type | 5.9297 | 14.0299 | 27.0713 | 85.0321 |
| LC-5 and LC-6 field effects | 12.8235 | 13.2427 | 4.3943 | 4.9386 |
| Spots 1, 2 and 3 | 0.0412 | 0.1015 | 2.6644 | 10.3405 |
| Not assigned | 5.6449 | 9.9303 | 10.2373 | 19.4538 |
| Total | 24.4393 | 37.3045 | 44.3673 | 119.765 |
| Standard deviation of NDRE | 0.0494 | 0.0611 | 0.0666 | 0.1094 |
| Average NDRE | 0.2817 | 0.4241 | 0.5786 | 0.4543 |
| March to May soil pattern, correlation | 0.1331 |   |   |   |
| Share of May soil pattern in line with March | 0.0177 |   |   |   |
| Factors are added in the order listed: soil averages first, then one offset each for LC-5 and LC-6, then one for each spot. A different order moves a few points between them. |   |   |   |   |
| Ground and weather are not separate rows because one season cannot separate them. The soil share is the soil pattern as this season's rain brought it out. |   |   |   |   |
| The correlation compares the five soil averages on March 17 and May 6, weighted by acres. |   |   |   |   |

**Sheet: Rain and water**

| Rain, crop demand and drawdown since March 17 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Station LCF-WX1. Drawdown = running ETo minus rain, never below zero, from a full profile on March 17. Live formulas. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain, in. | ETo, in. | Rain to date | ETo to date | Drawdown, in. | Between scenes | Days | Rain, in. | Normal, in. | % of normal | ETo, in. |
| 2026-03-17 | 0 | 0.11 | 0 | 0 | 0 | Feb 20 to Mar 17 | 25 | 2.8 | 3.19 | 0.8777 | 2.26 |
| 2026-03-18 | 0 | 0.12 | 0 | 0.12 | 0.12 | Mar 17 to Apr 11 | 25 | 0.64 | 3.21 | 0.1994 | 3.2 |
| 2026-03-19 | 0 | 0.1 | 0 | 0.22 | 0.22 | Apr 11 to May 6 | 25 | 0.5 | 2.98 | 0.1678 | 4.39 |
| 2026-03-20 | 0.31 | 0.09 | 0.31 | 0.31 | 0 | Mar 17 to May 6 | 50 | 1.14 | 6.19 | 0.1842 | 7.59 |
| 2026-03-21 | 0 | 0.09 | 0.31 | 0.4 | 0.09 |   |   |   |   |   |   |
| 2026-03-22 | 0 | 0.1 | 0.31 | 0.5 | 0.19 |   |   |   |   |   |   |
| 2026-03-23 | 0 | 0.1 | 0.31 | 0.6 | 0.29 | Month |   | Rain, in. | Normal, in. | % of normal |   |
| 2026-03-24 | 0 | 0.09 | 0.31 | 0.69 | 0.38 | October 2025 |   | 2.62 | 3.5 | 0.7486 |   |
| 2026-03-25 | 0 | 0.08 | 0.31 | 0.77 | 0.46 | November 2025 |   | 2.56 | 3.2 | 0.8 |   |
| 2026-03-26 | 0 | 0.09 | 0.31 | 0.86 | 0.55 | December 2025 |   | 3.8 | 3.6 | 1.0556 |   |
| 2026-03-27 | 0.16 | 0.09 | 0.47 | 0.95 | 0.48 | January 2026 |   | 4.67 | 3.9 | 1.1974 |   |
| 2026-03-28 | 0 | 0.14 | 0.47 | 1.09 | 0.62 | February 2026 |   | 5.61 | 3.3 | 1.7 |   |
| 2026-03-29 | 0 | 0.15 | 0.47 | 1.24 | 0.77 | March 2026 |   | 2.17 | 4.1 | 0.5293 |   |
| 2026-03-30 | 0 | 0.15 | 0.47 | 1.39 | 0.92 | April 2026 |   | 0.59 | 3.7 | 0.1595 |   |
| 2026-03-31 | 0 | 0.16 | 0.47 | 1.55 | 1.08 |   |   |   |   |   |   |
| 2026-04-01 | 0 | 0.17 | 0.47 | 1.72 | 1.25 |   |   |   |   |   |   |
| 2026-04-02 | 0 | 0.15 | 0.47 | 1.87 | 1.4 | Between-scene normals are the monthly normals prorated by day. |   |   |   |   |   |
| 2026-04-03 | 0.12 | 0.13 | 0.59 | 2 | 1.41 | Each interval starts the day after the first scene. |   |   |   |   |   |
| 2026-04-04 | 0.05 | 0.08 | 0.64 | 2.08 | 1.44 | March 17 itself had no rain and starts the drawdown at zero. |   |   |   |   |   |
| 2026-04-05 | 0 | 0.15 | 0.64 | 2.23 | 1.59 | ETo stands in for crop demand at full cover (crop factor 1.0). |   |   |   |   |   |
| 2026-04-06 | 0 | 0.15 | 0.64 | 2.38 | 1.74 | Real stress starts before the stored water is gone. |   |   |   |   |   |
| 2026-04-07 | 0 | 0.17 | 0.64 | 2.55 | 1.91 |   |   |   |   |   |   |
| 2026-04-08 | 0 | 0.17 | 0.64 | 2.72 | 2.08 |   |   |   |   |   |   |
| 2026-04-09 | 0 | 0.17 | 0.64 | 2.89 | 2.25 |   |   |   |   |   |   |
| 2026-04-10 | 0 | 0.14 | 0.64 | 3.03 | 2.39 |   |   |   |   |   |   |
| 2026-04-11 | 0 | 0.17 | 0.64 | 3.2 | 2.56 |   |   |   |   |   |   |
| 2026-04-12 | 0 | 0.19 | 0.64 | 3.39 | 2.75 |   |   |   |   |   |   |
| 2026-04-13 | 0 | 0.18 | 0.64 | 3.57 | 2.93 |   |   |   |   |   |   |
| 2026-04-14 | 0.21 | 0.13 | 0.85 | 3.7 | 2.85 |   |   |   |   |   |   |
| 2026-04-15 | 0 | 0.2 | 0.85 | 3.9 | 3.05 |   |   |   |   |   |   |
| 2026-04-16 | 0 | 0.19 | 0.85 | 4.09 | 3.24 |   |   |   |   |   |   |
| 2026-04-17 | 0 | 0.17 | 0.85 | 4.26 | 3.41 |   |   |   |   |   |   |
| 2026-04-18 | 0 | 0.2 | 0.85 | 4.46 | 3.61 |   |   |   |   |   |   |
| 2026-04-19 | 0.04 | 0.14 | 0.89 | 4.6 | 3.71 |   |   |   |   |   |   |
| 2026-04-20 | 0 | 0.17 | 0.89 | 4.77 | 3.88 |   |   |   |   |   |   |
| 2026-04-21 | 0 | 0.18 | 0.89 | 4.95 | 4.06 |   |   |   |   |   |   |
| 2026-04-22 | 0 | 0.18 | 0.89 | 5.13 | 4.24 |   |   |   |   |   |   |
| 2026-04-23 | 0 | 0.2 | 0.89 | 5.33 | 4.44 |   |   |   |   |   |   |
| 2026-04-24 | 0 | 0.19 | 0.89 | 5.52 | 4.63 |   |   |   |   |   |   |
| 2026-04-25 | 0 | 0.19 | 0.89 | 5.71 | 4.82 |   |   |   |   |   |   |
| 2026-04-26 | 0.17 | 0.14 | 1.06 | 5.85 | 4.79 |   |   |   |   |   |   |
| 2026-04-27 | 0 | 0.16 | 1.06 | 6.01 | 4.95 |   |   |   |   |   |   |
| 2026-04-28 | 0 | 0.16 | 1.06 | 6.17 | 5.11 |   |   |   |   |   |   |
| 2026-04-29 | 0 | 0.15 | 1.06 | 6.32 | 5.26 |   |   |   |   |   |   |
| 2026-04-30 | 0 | 0.16 | 1.06 | 6.48 | 5.42 |   |   |   |   |   |   |
| 2026-05-01 | 0 | 0.17 | 1.06 | 6.65 | 5.59 |   |   |   |   |   |   |
| 2026-05-02 | 0.08 | 0.15 | 1.14 | 6.8 | 5.66 |   |   |   |   |   |   |
| 2026-05-03 | 0 | 0.19 | 1.14 | 6.99 | 5.85 |   |   |   |   |   |   |
| 2026-05-04 | 0 | 0.21 | 1.14 | 7.2 | 6.06 |   |   |   |   |   |   |
| 2026-05-05 | 0 | 0.19 | 1.14 | 7.39 | 6.25 |   |   |   |   |   |   |
| 2026-05-06 | 0 | 0.2 | 1.14 | 7.59 | 6.45 |   |   |   |   |   |   |
| 2026-05-07 | 0 | 0.23 | 1.14 | 7.82 | 6.68 |   |   |   |   |   |   |
| 2026-05-08 | 0 | 0.17 | 1.14 | 7.99 | 6.85 |   |   |   |   |   |   |
| 2026-05-09 | 0.11 | 0.13 | 1.25 | 8.12 | 6.87 |   |   |   |   |   |   |
| 2026-05-10 | 0 | 0.24 | 1.25 | 8.36 | 7.11 |   |   |   |   |   |   |

**Sheet: March cover readings**

| Crystal's March 17 readings against the image |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Index = mean of the 3 x 3 pixels around each stop. Fit statistics are live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Field | Latitude | Longitude | Soil | Green cover, % | Tillers / sq ft | NDRE Mar 17 | NDVI Mar 17 | Cover from image, % | Miss, points |   |   |
| 1 | LC-1 | 35.0282 | -80.3533 | Tatum | 75 | 91 | 0.5181 | 0.7341 | 74.474 | 0.526 | Slope | 147.737 |
| 2 | LC-1 | 35.0275 | -80.353 | Goldston | 73 | 107 | 0.4591 | 0.6879 | 65.7599 | 7.2401 | Intercept | -2.0679 |
| 3 | LC-2 | 35.0262 | -80.3488 | Cid | 51 | 82 | 0.3738 | 0.5899 | 53.16 | -2.16 | R squared | 0.9106 |
| 4 | LC-2 | 35.0287 | -80.349 | Tatum | 73 | 100 | 0.5163 | 0.7345 | 74.2079 | -1.2079 | Typical miss, leave-one-out, points | 3.4389 |
| 5 | LC-2 | 35.028 | -80.3486 | Badin | 65 | 93 | 0.443 | 0.6678 | 63.3782 | 1.6218 | R squared if NDVI used instead | 0.8838 |
| 6 | LC-3 | 35.0272 | -80.3444 | Tatum | 66 | 96 | 0.4747 | 0.6826 | 68.059 | -2.059 | R squared, NDRE against tillers | 0.4668 |
| 7 | LC-3 | 35.0266 | -80.3406 | Goldston | 73 | 107 | 0.5009 | 0.7394 | 71.9268 | 1.0732 |   |   |
| 8 | LC-4 | 35.0224 | -80.3561 | Cid | 45 | 64 | 0.3431 | 0.5477 | 48.6178 | -3.6178 |   |   |
| 9 | LC-4 | 35.0215 | -80.355 | Badin | 59 | 86 | 0.4026 | 0.6167 | 57.4089 | 1.5911 |   |   |
| 10 | LC-5 | 35.0224 | -80.3482 | Badin | 56 | 90 | 0.4014 | 0.623 | 57.2343 | -1.2343 |   |   |
| 11 | LC-5 | 35.0238 | -80.3489 | Cid | 43 | 81 | 0.335 | 0.5461 | 47.43 | -4.43 |   |   |
| 12 | LC-6 | 35.0222 | -80.3425 | Tatum | 56 | 86 | 0.4122 | 0.6241 | 58.8288 | -2.8288 |   |   |
| 13 | LC-6 | 35.0217 | -80.345 | Badin | 51 | 86 | 0.3476 | 0.5358 | 49.2828 | 1.7172 |   |   |
| 14 | LC-6 | 35.024 | -80.3419 | Goldston | 49 | 71 | 0.3174 | 0.5033 | 44.8211 | 4.1789 |   |   |
| 15 | LC-7 | 35.0198 | -80.3544 | Cid | 47 | 73 | 0.3607 | 0.5727 | 51.2277 | -4.2277 |   |   |
| 16 | LC-7 | 35.019 | -80.3555 | Badin | 65 | 100 | 0.4483 | 0.6631 | 64.1551 | 0.8449 |   |   |
| 17 | LC-8 | 35.02 | -80.3474 | Tatum | 72 | 96 | 0.5161 | 0.7347 | 74.1775 | -2.1775 |   |   |
| 18 | LC-8 | 35.0189 | -80.3465 | Chewacla | 53 | 86 | 0.3829 | 0.6082 | 54.5002 | -1.5002 |   |   |
| 19 | LC-9 | 35.0177 | -80.3402 | Chewacla | 49 | 73 | 0.3398 | 0.5566 | 48.1355 | 0.8645 |   |   |
| 20 | LC-9 | 35.0198 | -80.3415 | Cid | 53 | 104 | 0.3336 | 0.5285 | 47.2147 | 5.7853 |   |   |
| Use for March 17 only. No other scene has ground readings. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stops cover NDRE 0.32 to 0.52. About 8% of the wheat falls outside that and is extended along the line. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pixels**

| Every 10 m wheat pixel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTM 17N pixel centers. 1 = yes, 0 = no. Comparison = used for soil averages. Cover from image is for March 17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Easting | Northing | Field | Soil | 15 m inside edge | Comparison | Readable May 6 | NDRE Feb 20 | NDRE Mar 17 | NDRE Apr 11 | NDRE May 6 | NDVI Feb 20 | NDVI Mar 17 | NDVI Apr 11 | NDVI May 6 | Cover Mar 17, % |
| 558865 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.3019 | 0.4312 | 0.5498 | 0.4907 | 0.4416 | 0.6368 | 0.78 | 0.6878 | 61.6 |
| 558875 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.3121 | 0.4385 | 0.5542 | 0.4962 | 0.4659 | 0.6369 | 0.7871 | 0.6955 | 62.7 |
| 558885 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.3164 | 0.4498 | 0.5806 | 0.5076 | 0.4775 | 0.6589 | 0.8122 | 0.7039 | 64.4 |
| 558895 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.3196 | 0.4388 | 0.5769 | 0.5139 | 0.487 | 0.6566 | 0.8083 | 0.7177 | 62.8 |
| 558905 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.2936 | 0.4294 | 0.5672 | 0.4917 | 0.4832 | 0.6515 | 0.8112 | 0.7106 | 61.4 |
| 558915 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.2979 | 0.4185 | 0.5639 | 0.4903 | 0.4766 | 0.6438 | 0.8032 | 0.7112 | 59.8 |
| 558925 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.2879 | 0.416 | 0.5431 | 0.46 | 0.4559 | 0.6204 | 0.7742 | 0.694 | 59.4 |
| 558935 | 3876505 | LC-1 | TaB | 0 | 0 | 1 | 0.2785 | 0.411 | 0.5325 | 0.4504 | 0.4367 | 0.6232 | 0.7547 | 0.6559 | 58.7 |
| 559375 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3102 | 0.4385 | 0.5616 | 0.4856 | 0.4835 | 0.6687 | 0.8015 | 0.7326 | 62.7 |
| 559385 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.337 | 0.4724 | 0.5895 | 0.5272 | 0.5153 | 0.7184 | 0.8417 | 0.7603 | 67.7 |
| 559395 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3563 | 0.4708 | 0.5975 | 0.5345 | 0.5498 | 0.7281 | 0.8378 | 0.7638 | 67.5 |
| 559405 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3431 | 0.4956 | 0.6294 | 0.5506 | 0.5536 | 0.7206 | 0.8593 | 0.7775 | 71.2 |
| 559415 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3491 | 0.5015 | 0.6302 | 0.5522 | 0.5651 | 0.7294 | 0.8615 | 0.7848 | 72 |
| 559425 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3642 | 0.5015 | 0.6269 | 0.5591 | 0.5698 | 0.7374 | 0.8599 | 0.7962 | 72 |
| 559435 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3642 | 0.5072 | 0.6196 | 0.556 | 0.5507 | 0.72 | 0.8512 | 0.7903 | 72.9 |
| 559445 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3376 | 0.4854 | 0.5983 | 0.5419 | 0.5322 | 0.725 | 0.8483 | 0.7814 | 69.6 |
| 559455 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3425 | 0.4839 | 0.6008 | 0.5435 | 0.5429 | 0.7142 | 0.8412 | 0.7872 | 69.4 |
| 559465 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3447 | 0.4721 | 0.612 | 0.5397 | 0.5197 | 0.7097 | 0.8554 | 0.7692 | 67.7 |
| 559475 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3449 | 0.4694 | 0.6079 | 0.5338 | 0.5252 | 0.7067 | 0.8432 | 0.7716 | 67.3 |
| 559485 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3309 | 0.4692 | 0.6041 | 0.5388 | 0.5247 | 0.7254 | 0.8532 | 0.7733 | 67.3 |
| 559495 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3378 | 0.4734 | 0.5965 | 0.5281 | 0.5263 | 0.7076 | 0.8303 | 0.7521 | 67.9 |
| 559505 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3145 | 0.4668 | 0.5872 | 0.5113 | 0.513 | 0.7151 | 0.8246 | 0.7573 | 66.9 |
| 559515 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.307 | 0.4684 | 0.5809 | 0.5138 | 0.5105 | 0.7178 | 0.8204 | 0.748 | 67.1 |
| 559525 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3021 | 0.4751 | 0.5838 | 0.5117 | 0.5148 | 0.7041 | 0.8263 | 0.7518 | 68.1 |
| 559535 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.3064 | 0.4762 | 0.5812 | 0.5072 | 0.5102 | 0.6954 | 0.825 | 0.7499 | 68.3 |
| 559545 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.2982 | 0.4445 | 0.5517 | 0.4907 | 0.4936 | 0.6686 | 0.8054 | 0.7263 | 63.6 |
| 559555 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.2909 | 0.4333 | 0.5329 | 0.4686 | 0.4708 | 0.6322 | 0.7602 | 0.6957 | 61.9 |
| 559565 | 3876505 | LC-2 | TaB | 0 | 0 | 1 | 0.2728 | 0.4053 | 0.5282 | 0.4607 | 0.4648 | 0.6302 | 0.7673 | 0.6862 | 57.8 |
| 558745 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3104 | 0.4532 | 0.6089 | 0.5291 | 0.4916 | 0.6601 | 0.7927 | 0.7173 | 64.9 |
| 558755 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3292 | 0.4667 | 0.6261 | 0.5445 | 0.5099 | 0.6874 | 0.8178 | 0.7479 | 66.9 |
| 558765 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3258 | 0.4914 | 0.6311 | 0.5412 | 0.5233 | 0.6984 | 0.8377 | 0.7509 | 70.5 |
| 558775 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3395 | 0.4896 | 0.6336 | 0.5449 | 0.5336 | 0.704 | 0.8447 | 0.7579 | 70.3 |
| 558785 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3394 | 0.4834 | 0.6474 | 0.5602 | 0.538 | 0.7214 | 0.8599 | 0.7734 | 69.3 |
| 558795 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3436 | 0.4907 | 0.6529 | 0.561 | 0.5324 | 0.7166 | 0.8453 | 0.7681 | 70.4 |
| 558805 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3555 | 0.5123 | 0.6531 | 0.5751 | 0.5354 | 0.7187 | 0.8553 | 0.7735 | 73.6 |
| 558815 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3609 | 0.5206 | 0.6572 | 0.5771 | 0.5294 | 0.7413 | 0.8654 | 0.7925 | 74.8 |
| 558825 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3461 | 0.5163 | 0.643 | 0.5807 | 0.5406 | 0.7422 | 0.8623 | 0.7881 | 74.2 |
| 558835 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3426 | 0.5034 | 0.6401 | 0.5773 | 0.5346 | 0.706 | 0.85 | 0.7755 | 72.3 |
| 558845 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3434 | 0.4846 | 0.6373 | 0.5635 | 0.5281 | 0.696 | 0.8511 | 0.7745 | 69.5 |
| 558855 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3422 | 0.4828 | 0.6437 | 0.5597 | 0.525 | 0.6965 | 0.8567 | 0.7607 | 69.3 |
| 558865 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3345 | 0.4765 | 0.6614 | 0.56 | 0.5286 | 0.6884 | 0.8543 | 0.767 | 68.3 |
| 558875 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3206 | 0.4802 | 0.6645 | 0.551 | 0.5155 | 0.6879 | 0.8636 | 0.762 | 68.9 |
| 558885 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3062 | 0.4547 | 0.6547 | 0.5369 | 0.4945 | 0.6568 | 0.8643 | 0.7387 | 65.1 |
| 558895 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.2974 | 0.4394 | 0.6481 | 0.5321 | 0.4858 | 0.6554 | 0.8448 | 0.74 | 62.8 |
| 558905 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.2898 | 0.4568 | 0.6472 | 0.5419 | 0.475 | 0.6459 | 0.8467 | 0.7506 | 65.4 |
| 558915 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3047 | 0.465 | 0.6467 | 0.5412 | 0.4805 | 0.6724 | 0.8418 | 0.7552 | 66.6 |
| 558925 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3091 | 0.486 | 0.636 | 0.5472 | 0.4967 | 0.7001 | 0.8489 | 0.7541 | 69.7 |
| 558935 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3115 | 0.4849 | 0.634 | 0.5456 | 0.4946 | 0.6895 | 0.837 | 0.7527 | 69.6 |
| 558945 | 3876495 | LC-1 | TaB | 0 | 0 | 1 | 0.3175 | 0.4858 | 0.6376 | 0.552 | 0.4959 | 0.6941 | 0.8357 | 0.7532 | 69.7 |
| 558955 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3028 | 0.4782 | 0.6279 | 0.5492 | 0.4803 | 0.6993 | 0.8319 | 0.7383 | 68.6 |
| 558965 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3103 | 0.4562 | 0.5951 | 0.5005 | 0.4823 | 0.6765 | 0.7953 | 0.7101 | 65.3 |
| 558975 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.2875 | 0.4362 | 0.5796 | 0.468 | 0.4652 | 0.659 | 0.7844 | 0.6537 | 62.4 |
| 558985 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3043 | 0.4372 | 0.5931 | 0.4518 | 0.4831 | 0.6564 | 0.8096 | 0.6398 | 62.5 |
| 558995 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3019 | 0.4576 | 0.5985 | 0.461 | 0.4801 | 0.6751 | 0.8113 | 0.6501 | 65.5 |
| 559005 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3106 | 0.4703 | 0.5854 | 0.4504 | 0.4916 | 0.6803 | 0.8082 | 0.6409 | 67.4 |
| 559015 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3031 | 0.4606 | 0.5796 | 0.4538 | 0.4915 | 0.6696 | 0.7926 | 0.6491 | 66 |
| 559025 | 3876495 | LC-1 | BaB | 0 | 0 | 1 | 0.3079 | 0.4632 | 0.5853 | 0.4596 | 0.4908 | 0.6911 | 0.7927 | 0.6624 | 66.4 |

… (15,603 more rows and more columns in the original file)

## LanesCreek\_2026\_Wheat\_Imagery\_Report.pdf

[Open the file](output/LanesCreek_2026_Wheat_Imagery_Report.pdf) · PDF, 1.7 MB

```
--- page 1 of 4 ---
Lanes Creek Farm, 2026 wheat imagery
Page 1 of 4
Lanes Creek Farm: what is driving the 2026 wheat canopy
Satellite scenes of February 20, March 17, April 11 and May 6, 2026. 387 acres of wheat, fields LC-1 to LC-9. For the farm walk on
Thursday, May 14.
Most of it is the ground, and the dry spring is what brought the ground out. On May 6 soil type accounts for 71% of the
variation in canopy across the wheat we can read, up from 38% on March 17. The total variation about tripled in between. The
soils did not change; the rain did. From March 17 to May 6 the station caught 1.14 in. against about 6.2 in. normal, and the
canopy faded in the order of how little water each soil holds. The ground decided where, the weather decided when and how
hard.
One season cannot split those two any further. But only about 2% of the May soil pattern lines up with the March one, so nearly
all of it opened up after the rain stopped. The same soils in a wetter spring would be the real test.
March was less even than it looked. Crystal's own readings that day ran from 43% to 75% green cover. The slow ground then
was the winter-wet soil, late-planted LC-6, and LC-5. The creek bottom has since gone from near last to the greenest wheat on
the farm.
Three spots and one field are left over. Neither the soil map nor the rain explains them. The three spots cover about 11 acres
and make up 9% of the May variation. LC-5 is a whole field running behind its soils at every date. LC-5 and late-planted LC-6
together account for another 4%. The last 16% is scattered, with no other patch big or strong enough to send anyone to.
Where
Acres
Most likely cause
How sure
1
LC-8 Bottom Mid, northwest
3
Something that moved in after April 11, with leaf disease
first on the list. LC-8 is the only wheat that got no
fungicide.
The patch is certain. The cause is
not.
2
LC-3 Hilltop, north-south strip
6
Two topdress passes missed or badly shorted. The strip is
about 180 ft wide, twice the 90 ft boom.
Fairly sure. Justin's log shows the
field as fully topdressed.
3
LC-1 Church, southeast
2
Thin, rocky ground the soil map does not show.
Fairly sure. A soil probe settles it.
4
LC-5 Middle, whole field
43
Low pH: 5.2 on the last soil test, and the lime is not spread
yet.
Probable. It is the one difference
in the records.
We cannot judge LC-2 (Long Pine) from the May 6 scene. Cloud shadow and a safety margin around it take out 37% of the field.
The part in the clear looks normal for its soils, and the whole field looked normal on April 11. LC-6 lost 19% to cloud, including
over half of its thin ground, so read it with care.

--- page 2 of 4 ---
Lanes Creek Farm, 2026 wheat imagery
Page 2 of 4
How the canopy tracked the soils, and what the rain was doing
The "canopy index" here is NDRE, a red-edge greenness measure. Higher means denser, greener wheat. Each map shows how
far a spot sat above (green) or below (brown) the wheat average that day, so the four dates compare directly. Thin black lines are
soil lines.
In February and March the wet soils lagged. It was a wet winter (February had 5.61 in., against 3.3 normal). Cid and Chewacla,
which carry a high water table into April, sat lowest, while thin Goldston ground looked fine. By April 11 that had turned over:
Goldston had stalled and the wet soils had caught up. By May 6 Goldston had collapsed, Badin and Cid had faded, Tatum had
faded less and Chewacla had not faded at all.
Soil
Acres of
wheat
Water
held, in.
Index change Apr
11 to May 6
Goldston
50
1.5
−0.21
Badin
156
3.9
−0.14
Cid
60
4.3
−0.13
Tatum
86
6.2
−0.08
Chewacla
35
8.4
0.00
Between scenes
Rain, in.
Normal, in.
Crop demand,
in.
Feb 20 to Mar 17
2.80
3.2
2.26
Mar 17 to Apr 11
0.64
3.2
3.20
Apr 11 to May 6
0.50
3.0
4.39
Crop demand is the station's ETo. The drawdown line is ETo minus rain from a
full profile on March 17. It shows the order soils run short in, not the exact
day.

--- page 3 of 4 ---
Lanes Creek Farm, 2026 wheat imagery
Page 3 of 4
Real ground cover on March 17, and how each field stands
Crystal's 20 readings line up well with that day's image, so the index can be turned into percent green cover. The wheat averaged
60%. These numbers hold for March 17 only. The other three dates have no ground readings, so they stay as an index.
Field
Acres
Green cover
Mar 17
Index vs. its
soils, Mar 17
Index vs. its
soils, May 6
Readable
May 6
Where it stands
LC-1 Church
48.2
66%
0.00
−0.02
95%
Tracks its soils, apart from spot 3
LC-2 Long Pine
41.7
63%
0.00
0.00
63%
Not judged. Over a third under shadow
LC-3 Hilltop
56.7
69%
+0.01
−0.01
99%
Best March cover. Strip at spot 2
LC-4 Barn West
45.1
61%
−0.01
−0.01
100%
Tracks its soils
LC-5 Middle
43.0
51%
−0.07
−0.07
92%
Behind on every soil at every date. Spot 4
LC-6 Old Dairy
44.3
51%
−0.11
+0.01
81%
Planted Nov 22, four weeks after the rest.
Caught up by April 11
LC-7 Bottom West
30.8
60%
−0.02
−0.02
100%
Tracks its soils
LC-8 Bottom Mid
38.7
64%
0.00
−0.04
100%
Tracks its soils, apart from spot 1
LC-9 Bottom East
38.5
56%
−0.01
0.00
100%
Tracks its soils
Bar height is total variation in the index. Spot 1 matched its neighbors until April 11. Spot 2 split after the March topdress. Spot 3
behaves like Goldston ground, slightly behind in March and far behind after the rain quit. LC-5 was behind from the start.
Where this can be argued with
Some fading by May 6 is normal ripening. The creek bottom, same variety and planting week, did not fade, so ripening alone
looks small, but wet ground also ripens later. LC-6 looks slightly green for its soils because it is a later planting of a different
variety, not because it is better wheat. Soil map lines are only good to a pixel or two (30 to 60 ft), which makes up part of the
unassigned share. Nothing here is a yield estimate.

--- page 4 of 4 ---
Lanes Creek Farm, 2026 wheat imagery
Page 4 of 4
Walk sheet for Thursday, May 14
Suggested order: A, 2, B, 3, 4, 1. A shows what plain
drought looks like. Spot 1 goes last so a disease is not
carried on boots. If time runs short, do 1 and 2.
Stop
Stand here first
Then compare here
1
35.01950, -80.34825
35.01873, -80.34776
2
35.02850, -80.34390
35.02849, -80.34297
3
35.02604, -80.35256
35.02579, -80.35165
4
35.02293, -80.34767
35.02178, -80.35250
(in LC-4)
A
35.02658, -80.34019
B
35.02808, -80.34960
35.02875, -80.34888
(second look)
Latitude, then longitude, WGS 84. They paste straight
into a phone map. Each compare point is on the same soil
as its spot. Dashed outline: whole field.
Spot
What the imagery shows
What to check
1. LC-8
northwest
about 3 ac
Normal through April 11, then the canopy
index fell to 0.29 against 0.54 on the same
deep Tatum soil. More orange in the image
than the drought-burned ground. The whole
field went unsprayed, so the skip alone does
not explain one patch.
Flag leaves: orange or yellow pustules that rub off on a finger, or leaf
spots. Pull plants and look for black crowns or roots. Look for white heads,
armyworms, lodging. Walk out past the edge to see if it is moving. Bag
leaves and whole plants for John. If it is disease: growth stage and label
days to harvest decide whether a spray is still possible, and that is John's
call.
2. LC-3
full-length strip
about 6 ac
Straight, about 180 ft wide, runs the way the
sprayer runs. No sign on March 17. Index 0.51
against 0.64 on April 11, crossing two soils at
the same width.
Pace the width. Yellow lower leaves, shorter wheat, fewer heads. More
weeds inside would point to a skip, since Harmony Extra went on with the
topdress. Flag leaf samples in and out for nitrogen. Ask Justin about the
March 6 stop and March 9 restart: two passes would leave about 520 lb of
N unused.
3. LC-1
southeast
about 2 ac
Mapped as Badin, acts like Goldston. Index
0.28 against 0.45 on May 6, and Goldston
elsewhere averages 0.26.
Push a probe in and out. Rock at 10 to 20 in. inside and deeper outside
means thin ground, and the soil map should be corrected. If it goes deep,
look for compaction.
4. LC-5
whole field
43 ac
Index 0.39 against 0.46 for the same Badin soil
in other fields. Behind on every soil, all four
dates. March cover 51%, where its soils would
give about 62%.
Pull 0 to 6 in. cores for pH here and at the LC-4 compare point, and one
set on the wet north end. Stubby, thick roots. Heads per foot of row
against LC-4. The soil test is one composite from November 2024, so it
needs a fresh look before lime goes out.
A. LC-3
thin ground
Typical of 50 acres of Goldston that dried
down early.
See what plain drought looks like here: leaves fired from the bottom, small
heads. Use it to judge spots 1 and 3.
B. LC-2
under shadow
No usable May 6 reading for over a third of
the field.
Two quick looks. Nothing pointed to trouble here on April 11. Photograph
and mark any dead or off-color patch.
Notes
```
