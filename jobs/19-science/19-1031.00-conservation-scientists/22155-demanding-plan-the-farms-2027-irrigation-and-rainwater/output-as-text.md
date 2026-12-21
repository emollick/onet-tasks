# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Penrose\_Flats\_2027\_Water\_Account.xlsx

[Open the file](output/Penrose_Flats_2027_Water_Account.xlsx) · Excel workbook, 5.6 MB

**Sheet: Read me**

| Penrose Flats Farm: 2027 water account |   |
|---|---|
| How this workbook is built and how to rerun it next winter |   |
|   | What it does |
|   | Runs a daily root-zone water account for each block, using the farm's own method (Irrigation planning notes, 2022, table updated November 2026). Ten seasons of weather (2017-2026) are run through the 2027 crop plan. The average year is the mean of the ten. The dry year is the season that needs the … |
|   | Start here |
|   | Savings, Summary, Card minutes, Hot night and Quarter cut hold the answers. Yellow cells are inputs. Everything else is a live formula. |
|   | To rerun next winter |
|   | 1. In Weather ET, every Acct sheet (T to F) and Tank, copy the whole 2026 block (rows 1931 to 2144) and paste it directly below, at row 2145. 2. In Weather ET, type or paste the 2027 April-October data over columns A to I of the new rows. Delete nothing. 3. In Summary, type 2027 over 2017 in cell … |
|   | To report to the Fund in November 2027 |
|   | After the rerun, look at the 2027 column (B) in Summary and the 2027 row in Savings: that is what the farm should have used in 2027's weather. Set the meter against that, and against the 2026 growing and packing figure. Read the meter at 8 pm and 6 am once a month on a night with no runs, to prove … |
|   | Three traps in the data |
|   | 1. The station's et\_ref\_in is a tall-crop (alfalfa) reference: Cn 1600, Cd 0.38. The FAO-56 Kc in our notes need the grass reference, so ETo is recalculated here. Using et\_ref\_in would add about 27%. 2. SW3 wind is measured at 10 m. 3. Our own station read solar about 30% low from early July to … |
|   | Assumptions to check |
|   | Tunnel ET taken as equal to outdoor ET (no tunnel measurement; it is probably lower). Roof capture 95% after first flush. Block C DU 0.75 and 12.9 gpm after the nozzle swap. Pack shed use as in 2026. Soil full on April 1. Roots fill the full depth of mix and stop at the fabric. No water counted for … |
|   | Not tested |
|   | The Block E figures rest on our own Kc estimate for perennials. The controller may not offer every rule used here (skip small runs, hot-week switch). Kai to check against the manual. |
|   | Sheets |
|   | Savings \| Summary \| Card minutes \| Hot night \| Quarter cut \| Inputs \| DU \| Weather ET \| Acct T to Acct F \| Tank \| 2026 meter \| 2026 runs \| Acct A 2026, Acct D 2026 \| 2026 lessons \| 2026 drained \| Station check \| Controller settings |

**Sheet: Savings**

| Savings forecast, April 1 to October 31, 2027 |   |   |   |   |
|---|---|---|---|---|
| Gallons. All figures are live formulas. |   |   |   |   |
|   | Average year (mean of 10 seasons) | Dry year (driest of 10) | 2026 weather again | How |
| Water the blocks need, equipment as tested | 742066 | 850395 | 775450 | Block accounts, 2027 crops |
| Less: Block C nozzle swap | -46582.1 | -52954.2 | -48287 | DU 0.58 to 0.75 (assumed until the March test) |
| Less: rain tank | -58332.5 | -41629.7 | -56627.1 | Tank sheet, tomatoes and flowers |
| Plus: pack shed | 39032 | 39032 | 39032 | Same as 2026 |
| City water forecast, 2027 | 676183 | 794843 | 709568 | Leak fixed |
| 2026 city meter, whole | 863664 | 863664 | 863664 | Includes the leak |
| 2026 growing and packing | 775358 | 775358 | 775358 | Blocks plus pack shed. The measure in agreement 5.1 |
| Saving against growing and packing | 0.1279 | -0.0251 | 0.0849 | The fair test of the project |
| Saving at the meter | 0.2171 | 0.0797 | 0.1784 | Includes fixing the leak, which the project did not do |
| 35 percent would mean, gal | 503983 | 503983 | 503983 | Against growing and packing |
| Short of 35 percent by, gal | 172200 | 290860 | 205585 |   |
| From 2026 to an average 2027, step by step |   |   |   |   |
| Step | Gallons | Share of 2026 growing and packing |   | What it is |
| 2026 city meter | 863664 | 1.1139 |   |   |
| Leak repaired | -88305.7 | -0.1139 |   | Not a project saving |
| Feed the blocks what 2026 left them short of | 40683.9 | 0.0525 |   | Same weather and crops as 2026, right amounts |
| Crop move (carrots to A, sweet potato to D) | -1560.25 | -0.002 |   |   |
| Average weather instead of 2026 | -33384.1 | -0.0431 |   | Luck, not saving |
| Nozzle swap in Block C | -46582.1 | -0.0601 |   | Project and farm work |
| Rain tank | -58332.5 | -0.0752 |   | Project |
| 2027 forecast, average year | 676183 |   |   | Must equal B9 |
| What would move it (average year) |   |   |   |   |
| If... | City water, gal | Saving, growing and packing | Saving at the meter |   |
| Leak not fixed | 788081 | 0.1279 | 0.0875 | Leak water counted at the meter only |
| Nozzles not changed | 722766 | 0.0678 | 0.1631 |   |
| Tank not in use (for example, no backflow device) | 734516 | 0.0527 | 0.1495 |   |
| Tank held full until August 1 | 709204 | 0.0853 | 0.1788 |   |
| No nozzle swap and no tank | 781098 | -0.0074 | 0.0956 |   |
| Proposed figure under agreement 5.2 |   |   |   |   |
| Proposed cut, growing and packing, average weather | 0.1 |   |   |   |
| City water at that figure, gal | 697823 |   |   |   |
| Seasons out of 10 at or under it | 6 |   |   |   |
| Gallons and saving by season (2027 crops on each year's weather) |   |   |   |   |
| Season | City water, gal | Saving, growing and packing | Saving at the meter |   |
| 2017 | 623274 | 0.1961 | 0.2783 |   |
| 2018 | 687006 | 0.114 | 0.2045 |   |
| 2019 | 695645 | 0.1028 | 0.1945 |   |
| 2020 | 568090 | 0.2673 | 0.3422 |   |
| 2021 | 609787 | 0.2135 | 0.294 |   |
| 2022 | 697917 | 0.0999 | 0.1919 |   |
| 2023 | 670875 | 0.1348 | 0.2232 |   |
| 2024 | 704829 | 0.091 | 0.1839 |   |
| 2025 | 794843 | -0.0251 | 0.0797 |   |
| 2026 | 709568 | 0.0849 | 0.1784 |   |

**Sheet: Summary**

| Ten-season summary by block |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every season 2017-2026 run through the 2027 crop plan. Gallons at the emitter, before the Block C nozzle swap unless stated. |   |   |   |   |   |   |   |   |   |   |   |   |
| Gallons | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Mean (average year) | Driest (most water) |
| Tunnels 1-2: Tomato | 78516.5 | 78485.3 | 84622.1 | 74525.3 | 78179 | 81062.9 | 78877.1 | 83061.9 | 87328.5 | 84302.2 | 80896.1 | 87328.5 |
| Block A: Carrots | 104868 | 121127 | 116445 | 104442 | 106404 | 122591 | 125381 | 122222 | 132028 | 118485 | 117400 | 132028 |
| Block B: Peppers | 84897.4 | 88595.6 | 91941.4 | 74509 | 80917.8 | 88342.2 | 79949.3 | 89240.4 | 102555 | 92731.5 | 87368 | 102555 |
| Block C: Salad greens | 186589 | 209912 | 211483 | 172469 | 191513 | 212230 | 213073 | 208929 | 233296 | 212734 | 205223 | 233296 |
| Block D: Sweet potato | 77086.4 | 91168.3 | 91825.1 | 76831.1 | 75745.1 | 89517.8 | 71926.4 | 87947.6 | 103007 | 95444.7 | 86050 | 103007 |
| Block E: Flowers, perennials | 87593.1 | 96878.4 | 101917 | 81612.5 | 86679.4 | 102237 | 94221.3 | 104737 | 116937 | 102910 | 97572.2 | 116937 |
| Block F: Garlic, then broccoli and kale | 64910.4 | 63247.5 | 63992.9 | 59014.5 | 60520.7 | 71704.3 | 76292.2 | 71806.5 | 75244.1 | 68843 | 67557.6 | 75244.1 |
| All blocks, nozzles as tested | 684461 | 749414 | 762227 | 643404 | 679959 | 767685 | 739720 | 767945 | 850395 | 775450 | 742066 | 850395 |
| Block C after the nozzle swap | 144237 | 162265 | 163480 | 133322 | 148042 | 164057 | 164709 | 161505 | 180341 | 164447 | 158641 | 180341 |
| All blocks, after the nozzle swap | 642109 | 701767 | 714224 | 604256 | 636489 | 719512 | 691356 | 720521 | 797441 | 727163 | 695484 | 797441 |
| Tank water to tomatoes | 33500.6 | 30319.8 | 34939 | 42427.7 | 38190.1 | 30973.2 | 34258.4 | 29811.3 | 22990.3 | 30684 | 32809.4 | 22990.3 |
| Tank water to flowers | 24365.8 | 23473.2 | 22672 | 32770.4 | 27544.1 | 29654.7 | 25254.8 | 24913.4 | 18639.4 | 25943.2 | 25523.1 | 18639.4 |
| City water the tank replaces | 57866.5 | 53793 | 57611 | 75198.1 | 65734.2 | 60627.9 | 59513.3 | 54724.7 | 41629.7 | 56627.1 | 58332.5 | 41629.7 |
| Same, if held full until Aug 1 | 23860.4 | 21205.9 | 23109 | 28794.5 | 23102.5 | 30375.3 | 34470.9 | 24819.5 | 21199.3 | 22180.4 | 25311.8 | 21199.3 |
| August only: the plan | 15224.9 | 7275.7 | 15446.9 | 22745.3 | 14016.3 | 20675.9 | 13469.4 | 16288.1 | 4732.91 | 7339.2 | 13721.4 | 4732.91 |
| August only: held full until Aug 1 | 19785.9 | 12185 | 20935.7 | 24612.6 | 17911.8 | 23517.4 | 18488 | 21438.8 | 10221.7 | 11910.4 | 18100.7 | 10221.7 |
| Roof water that overflows | 57220.4 | 102634 | 61870.8 | 53363.1 | 75093.9 | 27317.3 | 55894.9 | 26507.4 | 69497 | 15042.6 | 54444.2 | 69497 |
| City water for the blocks | 584242 | 647974 | 656613 | 529058 | 570755 | 658885 | 631843 | 665797 | 755811 | 670536 | 637151 | 755811 |
| Season ETo, in | 34.2798 | 34.7179 | 36.8032 | 33.233 | 34.8713 | 35.9095 | 35.9406 | 36.8806 | 37.81 | 36.7361 | 35.7182 | 37.81 |
| Station tall-crop ET, in (do not use with these Kc) | 43.525 | 44.162 | 46.978 | 42.158 | 44.465 | 45.568 | 46.144 | 47.123 | 48.02 | 46.943 | 45.5086 | 48.02 |
| Season rain, in | 25.51 | 33.87 | 26.07 | 28.38 | 31.23 | 19.57 | 24.76 | 18.34 | 24.14 | 16.42 | 24.829 | 24.14 |
| Hot dry nights (every block runs) | 5 | 10 | 17 | 5 | 4 | 18 | 6 | 15 | 26 | 18 | 12.4 | 26 |
| Nights each block runs | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Mean (average year) | Driest (most water) |
| Tunnels 1-2 | 82 | 83 | 91 | 81 | 81 | 88 | 80 | 85 | 95 | 88 | 85.4 | 95 |
| Block A | 66 | 81 | 79 | 69 | 69 | 83 | 79 | 82 | 84 | 80 | 77.2 | 84 |
| Block B | 71 | 69 | 74 | 60 | 65 | 71 | 67 | 73 | 86 | 75 | 71.1 | 86 |
| Block C | 88 | 97 | 99 | 80 | 89 | 99 | 96 | 97 | 106 | 97 | 94.8 | 106 |
| Block D | 32 | 38 | 40 | 31 | 32 | 42 | 30 | 39 | 46 | 44 | 37.4 | 46 |
| Block E | 44 | 51 | 56 | 42 | 45 | 57 | 48 | 55 | 66 | 58 | 52.2 | 66 |
| Block F | 61 | 58 | 62 | 58 | 54 | 67 | 68 | 69 | 71 | 71 | 63.9 | 71 |
| Driest season = the one that needs the most irrigation |   |   |   |   |   |   |   |   | Year | 2025 | Column no. | 9 |
| Season rain alone does not pick the dry year: 2026 and 2024 had less rain than 2025, but 2025 had almost none in July and August and the highest ETo. |   |   |   |   |   |   |   |   |   |   |   |   |
| Average-year gallons by month (mean of 10 seasons) | Apr | May | Jun | Jul | Aug | Sep | Oct | Season |   |   |   |   |
| Tunnels 1-2 | 3400.4 | 10039.7 | 17614.7 | 20707.7 | 18534.5 | 10599.2 | 0 | 80896.1 |   |   |   |   |
| Block A | 7901.51 | 19402.4 | 27858.7 | 12321.4 | 18318.4 | 19804 | 11793.2 | 117400 |   |   |   |   |
| Block B | 0 | 5441.05 | 14675.9 | 24923.8 | 23245.2 | 16787.7 | 2294.39 | 87368 |   |   |   |   |
| Block C | 15762.9 | 30377.3 | 38340.7 | 39409.4 | 34939.2 | 27703.8 | 18689.2 | 205223 |   |   |   |   |
| Block D | 0 | 0 | 11647.7 | 27699.7 | 27613 | 17336.6 | 1752.99 | 86050 |   |   |   |   |
| Block E | 2114.79 | 12074.2 | 23222.3 | 24136.9 | 21743.7 | 14114.4 | 165.979 | 97572.2 |   |   |   |   |
| Block F | 8952.45 | 13820.9 | 14020.6 | 842.189 | 10719.5 | 11781.6 | 7420.36 | 67557.6 |   |   |   |   |
| All blocks | 38132 | 91155.5 | 147381 | 150041 | 155113 | 118127 | 42116.1 | 742066 |   |   |   |   |
| Dry-year gallons by month (driest season) | Apr | May | Jun | Jul | Aug | Sep | Oct | Season |   |   |   |   |
| Tunnels 1-2 | 3239.89 | 10472.9 | 20757.5 | 21830.2 | 19652.4 | 11375.6 | 0 | 87328.5 |   |   |   |   |
| Block A | 7074.74 | 18632.2 | 37468.9 | 14804.9 | 22064.8 | 21364.9 | 10617.6 | 132028 |   |   |   |   |
| Block B | 0 | 6225.6 | 20435.8 | 28851.4 | 26957.3 | 17945.6 | 2139.52 | 102555 |   |   |   |   |
| Block C | 15079.6 | 30930.3 | 51471.1 | 46902.6 | 41426.5 | 28978.5 | 18507 | 233296 |   |   |   |   |
| Block D | 0 | 0 | 16259.8 | 33607.7 | 31025.9 | 19931.3 | 2182.71 | 103007 |   |   |   |   |
| Block E | 1830.87 | 12076.2 | 32749.6 | 29029.2 | 25855.1 | 15395.7 | 0 | 116937 |   |   |   |   |
| Block F | 9002.49 | 14148.2 | 19492.7 | 1052.71 | 13127.5 | 12351.2 | 6069.44 | 75244.1 |   |   |   |   |
| All blocks | 36227.6 | 92485.3 | 198635 | 176079 | 180110 | 127343 | 39516.3 | 850395 |   |   |   |   |

**Sheet: Card minutes**

| Minutes for the shed card |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Built from the block accounts. Yellow cells on Inputs change these. |   |   |   |   |   |   |   |   |   |
| Normal week, minutes a run | Zone | Crop no. | Apr | May | Jun | Jul | Aug | Sep | Oct |
| Tunnels 1-2: Tomato | T | 1 | 70 | 90 | 85 | 90 | 80 | 110 | - |
| Block A: Carrot 1 | A | 1 | 90 | 145 | 95 | 90 | - | - | - |
| Block A: Carrot 2 | A | 2 | - | - | - | 130 | 135 | 135 | 95 |
| Block B: Peppers | B | 1 | - | 80 | 115 | 85 | 80 | 120 | 90 |
| Block C: Greens | C | 1 | 125 | 145 | 90 | 90 | 80 | 125 | 85 |
| Block D: Sweet potato | D | 1 | - | - | 110 | 200 | 195 | 130 | 80 |
| Block E: Flowers | E | 1 | 75 | 120 | 200 | 205 | 180 | 125 | 80 |
| Block F: Garlic | F | 1 | 110 | 145 | 75 | - | - | - | - |
| Block F: Broccoli | F | 2 | - | - | - | 110 | 115 | 120 | 90 |
| Green cells run every night. White cells run every other night. Rounded up to 5 minutes. |   |   |   |   |   |   |   |   |   |
| Hot dry week, minutes, every block every night | Zone | Crop no. | Apr | May | Jun | Jul | Aug | Sep | Oct |
| Tunnels 1-2: Tomato | T | 1 | - | - | 115 | 120 | 115 | - | - |
| Block A: Carrot 1 | A | 1 | - | - | 125 | 115 | - | - | - |
| Block A: Carrot 2 | A | 2 | - | - | - | 80 | 90 | - | - |
| Block B: Peppers | B | 1 | - | - | 85 | 115 | 110 | - | - |
| Block C: Greens | C | 1 | - | - | 115 | 115 | 110 | - | - |
| Block D: Sweet potato | D | 1 | - | - | 80 | 135 | 140 | - | - |
| Block E: Flowers | E | 1 | - | - | 130 | 130 | 125 | - | - |
| Block F: Garlic | F | 1 | - | - | 115 | - | - | - | - |
| Block F: Broccoli | F | 2 | - | - | - | 40 | 75 | - | - |
| From the hottest 7 days of that month in ten years (7-day mean crop ET). |   |   |   |   |   |   |   |   |   |
| Mean crop ET, in/day (ten seasons) | Zone | Crop no. | Apr | May | Jun | Jul | Aug | Sep | Oct |
| Tunnels 1-2: Tomato | T | 1 | 0.089 | 0.1165 | 0.217 | 0.2417 | 0.2152 | 0.1421 | - |
| Block A: Carrot 1 | A | 1 | 0.1029 | 0.1605 | 0.2174 | 0.2067 | - | - | - |
| Block A: Carrot 2 | A | 2 | - | - | - | 0.1437 | 0.1503 | 0.1526 | 0.1068 |
| Block B: Peppers | B | 1 | - | 0.0827 | 0.1195 | 0.1833 | 0.169 | 0.1263 | 0.0948 |
| Block C: Greens | C | 1 | 0.1397 | 0.1648 | 0.1986 | 0.1997 | 0.1784 | 0.1392 | 0.0964 |
| Block D: Sweet potato | D | 1 | - | - | 0.1208 | 0.2213 | 0.2159 | 0.1438 | 0.0851 |
| Block E: Flowers | E | 1 | 0.0741 | 0.1152 | 0.1963 | 0.1997 | 0.1784 | 0.1201 | 0.078 |
| Block F: Garlic | F | 1 | 0.1316 | 0.1735 | 0.181 | - | - | - | - |
| Block F: Broccoli | F | 2 | - | - | - | 0.1328 | 0.1351 | 0.1421 | 0.1088 |
| Block C after the nozzle swap: minutes change by this factor |   |   | 1.0487 |   |   |   |   |   |   |
| Near 1.00, so the same card minutes hold after the swap if the retest gives these figures. Outside 0.95 to 1.10, reissue the card. |   |   |   |   |   |   |   |   |   |
| Tank gauge rule |   |   |   |   |   |   |   |   |   |
| Gallons per inch of tank |   |   | 48.1473 |   |   |   |   |   |   |
| Longest tomato run, gal |   |   | 888 |   |   |   |   |   |   |
| Gauge needed for tomatoes, in (above cut-off) |   |   | 36.4434 |   |   |   |   |   |   |
| Gauge on the card for tomatoes, in |   |   | 38 |   |   |   |   |   |   |

**Sheet: Hot night**

| Hottest week: one full night on city water |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week of July 31 to August 6 (2026 weather, 2027 crops). Every block every night. |   |   |   |   |   |   |   |
| Block | Zone | Minutes (card, hot week, Aug) | Start | Stop | Flow, gpm | Gallons | Runs beside |
| Block C: Greens | C | 110 | 22:00 | 23:50 | 17.5 | 1925 | alone: 17.5 gpm leaves no room for a drip zone under 24 |
| Tunnels 1-2: Tomato | T | 115 | 23:55 | 1900-01-01 01:50 | 7.4 | 851 | B |
| Block B: Peppers | B | 110 | 23:55 | 1900-01-01 01:45 | 11.2 | 1232 | T |
| Block D: Sweet potato | D | 140 | 1900-01-01 01:55 | 1900-01-01 04:15 | 11.4 | 1596 | E, then A |
| Block E: Flowers | E | 125 | 1900-01-01 01:50 | 1900-01-01 03:55 | 9.8 | 1225 | D |
| Block A: Carrot 2 | A | 90 | 1900-01-01 04:00 | 1900-01-01 05:30 | 11.6 | 1044 | D, then F |
| Block F: Broccoli | F | 75 | 1900-01-01 04:20 | 1900-01-01 05:35 | 8.1 | 607.5 | A |
| Whole night |   |   |   | 1900-01-01 05:35 |   | 8480.5 | Must stop by 6:00 am |
| Spare minutes before 6:00 am |   | 25 |   |   |   |   |   |
| Pressure check at the valve header (service test 9/23/2026, 11:15 pm). Zones need 45 psi. |   |   |   |   |   |   |   |
| Pair | Flow, gpm | Header, psi | OK? |   |   |   |   |
| C alone | 17.5 | 51.5 | yes |   |   |   |   |
| T + B | 18.6 | 50.4 | yes |   |   |   |   |
| T + E | 17.2 | 51.8 | yes |   |   |   |   |
| D + E | 21.2 | 47.8 | yes |   |   |   |   |
| D + A | 23 | 46 | yes |   |   |   |   |
| F + A | 19.7 | 49.3 | yes |   |   |   |   |
| When the tank feeds T or E the start times stay the same; only the three-way valve changes. |   |   |   |   |   |   |   |
| At 7:30 am the header drops to 46 psi at 10 gpm and 40 psi at 16 gpm, so Block C cannot run properly after 6 am. |   |   |   |   |   |   |   |

**Sheet: Quarter cut**

| Cutting city water by a quarter for one dry week |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Edit the yellow cells. Tank taken as empty, which is the worst case. |   |   |   |   |   |   |   |   |
| Week ending | 2026-08-06 |   |   |   | 2019-07-25 |   |   |   |
| Block | August week: full need, gal | Cut, % | Saved, gal | Left, gal | July week: full need, gal | Cut, % | Saved, gal | Left, gal |
| Block E: Flowers, perennials | 8605.48 | 1 | 8605.48 | 0 | 8556.25 | 1 | 8556.25 | 0 |
| Block D: Sweet potato | 10853.5 | 0.52 | 5643.8 | 5209.66 | 10791.4 | 0.4 | 4316.54 | 6474.81 |
| Tunnels 1-2: Tomato | 5829.6 | 0 | 0 | 5829.6 | 5796.24 | 0 | 0 | 5796.24 |
| Block B: Peppers | 8592.08 | 0 | 0 | 8592.08 | 8542.92 | 0 | 0 | 8542.92 |
| Block F: Garlic, then broccoli and kale | 4308.74 | 0 | 0 | 4308.74 | 0 | 0 | 0 | 0 |
| Block C: Salad greens | 10404.8 | 0 | 0 | 10404.8 | 10345.3 | 0 | 0 | 10345.3 |
| Block A: Carrots | 6535.43 | 0 | 0 | 6535.43 | 5464.92 | 0 | 0 | 5464.92 |
| Pack shed | 1192.26 | 0 | 0 | 1192.26 | 1336.32 | 0 | 0 | 1336.32 |
| Whole farm | 56321.9 | 0.253 | 14249.3 | 42072.6 | 50833.3 | 0.2532 | 12872.8 | 37960.5 |
| Order of giving way: flowers, then sweet potatoes, then tomatoes, then peppers. Greens and carrots last. (Leticia Payne, Dec 7, 2026.) |   |   |   |   |   |   |   |   |
| Block C is taken after the nozzle swap. A full tank at the start of the week would cover this share of the August cut: |   |   |   |   |   |   |   |   |
| 0.3852 |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the ones to edit. Source in the right-hand column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Zone | Bed area, sq ft | Flow, gpm | DU used | Mix depth, in (mean of 3) | Available water, fraction | Rain reaches beds (1 yes, 0 no) | Tank-fed (1/0) | ET factor |   |   |   |   | Source / note |
| Tunnels 1-2 | T | 4000 | 7.4 | 0.9002 | 9.4167 | 0.131 | 0 | 1 | 1 |   |   |   |   | Tunnels: no rain on the beds. ET factor 1.00 = full outdoor ET (safe side). Try 0.80. |
| Block A | A | 7200 | 11.6 | 0.8798 | 9.5833 | 0.128 | 1 | 0 | 1 |   |   |   |   | Area, flow: zone tests 9/22-24/2026. |
| Block B | B | 7200 | 11.2 | 0.8604 | 9 | 0.128 | 1 | 0 | 1 |   |   |   |   | Mix depth: June 2026 probes, PF-ENV-07. |
| Block C | C | 7200 | 17.5 | 0.5798 | 9.8333 | 0.131 | 1 | 0 | 1 |   |   |   |   | Available water: 1/3 bar minus 15 bar, BST-26-1187. |
| Block D | D | 7200 | 11.4 | 0.8704 | 9.25 | 0.131 | 1 | 0 | 1 |   |   |   |   | DU: sheet DU. |
| Block E | E | 5400 | 9.8 | 0.6801 | 9.9167 | 0.13 | 1 | 1 | 1 |   |   |   |   |   |
| Block F | F | 4800 | 8.1 | 0.8897 | 9.75 | 0.13 | 1 | 0 | 1 |   |   |   |   |   |
| 2. Crops 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crop | Zone | Start month | Start day | Days: start | growth | full | late | Kc start | Kc full | Kc end | Usual root depth, in | Allowed depletion | Rain share |   |
| Tomato | T | 4 | 15 | 30 | 40 | 65 | 30 | 0.6 | 1.15 | 0.8 | 30 | 0.4 | 0 | Kc, stages, root depth, allowed depletion: irrigation planning notes, Nov 2026 table. |
| (none) | T | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Root zone used = the lesser of usual root depth and mix depth. Roots stop at the fabric. |
| Carrot 1 | A | 4 | 8 | 20 | 30 | 25 | 15 | 0.7 | 1.05 | 0.95 | 24 | 0.35 | 1 |   |
| Carrot 2 | A | 7 | 20 | 20 | 30 | 35 | 15 | 0.7 | 1.05 | 0.95 | 24 | 0.35 | 1 |   |
| Peppers | B | 5 | 14 | 25 | 35 | 60 | 25 | 0.45 | 0.9 | 0.75 | 24 | 0.3 | 0.5 | Peppers: half the rain counted, black plastic. |
| (none) | B | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Greens | C | 4 | 10 | 0 | 0 | 205 | 0 | 0.95 | 0.95 | 0.95 | 12 | 0.3 | 1 |   |
| (none) | C | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Sweet potato | D | 6 | 3 | 15 | 30 | 50 | 30 | 0.5 | 1.15 | 0.65 | 40 | 0.65 | 1 |   |
| (none) | D | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Flowers | E | 4 | 15 | 20 | 35 | 90 | 25 | 0.5 | 0.95 | 0.6 | 24 | 0.5 | 1 |   |
| (none) | E | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Garlic | F | 4 | 1 | 0 | 20 | 46 | 23 | 0.8 | 1 | 0.7 | 18 | 0.3 | 1 |   |
| Broccoli | F | 7 | 28 | 25 | 30 | 25 | 10 | 0.7 | 1.05 | 0.95 | 20 | 0.45 | 1 |   |
| 2b. Crops that were in A and D in 2026 (for the 2026 comparison) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sweet potato | A | 6 | 3 | 15 | 30 | 50 | 30 | 0.5 | 1.15 | 0.65 | 40 | 0.65 | 1 |   |
| (none) | A | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Carrot 1 | D | 4 | 8 | 20 | 30 | 25 | 15 | 0.7 | 1.05 | 0.95 | 24 | 0.35 | 1 |   |
| Carrot 2 | D | 7 | 20 | 20 | 30 | 35 | 15 | 0.7 | 1.05 | 0.95 | 24 | 0.35 | 1 |   |
| 3. Watering nights: 1 = every night, 2 = every other night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Zone |   | Apr | May | Jun | Jul | Aug | Sep | Oct | 2nd crop |   |   |   |   |
| Tunnels 1-2 | T |   | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 |   |   |   | Second crop in a block (fall carrots, broccoli) uses the last column in every month. |
| Block A | A |   | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 2 |   |   |   |   |
| Block B | B |   | 2 | 2 | 2 | 1 | 1 | 2 | 2 | 2 |   |   |   |   |
| Block C | C |   | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 |   |   |   |   |
| Block D | D |   | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |   |   |   |   |
| Block E | E |   | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |   |   |   |   |
| Block F | F |   | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |   |   |   |   |
| 4. Rules and constants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Skip a run if the balance is under this share of the allowed depletion |   |   |   | 0.5 | Keeps runs from being tiny and leaves room for rain. |   |   |   |   |   |   |   |   |   |
| Hot dry rule: 3-day mean ETo at or above, in/day |   |   |   | 0.24 | June, July, August only. Then every block runs every night. |   |   |   |   |   |   |   |   |   |
| Hot dry rule: 3-day rain under, in. |   |   |   | 0.1 |   |   |   |   |   |   |   |   |   |   |
| Hot dry: skip if balance under this share |   |   |   | 0.25 |   |   |   |   |   |   |   |   |   |   |
| Latitude, deg |   |   |   | 39.886 | Station sheet rev. 7 |   |   |   |   |   |   |   |   |   |
| Elevation, m |   |   |   | 3 | Station sheet rev. 7 |   |   |   |   |   |   |   |   |   |
| Wind sensor height, m |   |   |   | 10 | Station sheet rev. 7: sonic on a 10 m mast |   |   |   |   |   |   |   |   |   |
| Cn, grass reference |   |   |   | 900 | ASCE-EWRI 2005, daily, short reference. The station's own field uses 1600 (tall). |   |   |   |   |   |   |   |   |   |
| Cd, grass reference |   |   |   | 0.34 | ASCE-EWRI 2005. The station's own field uses 0.38 (tall). |   |   |   |   |   |   |   |   |   |
| Gallons per cubic foot |   |   |   | 7.4805 |   |   |   |   |   |   |   |   |   |   |
| Tank catchment, sq ft (footprint) |   |   |   | 8160 | Commissioning report: plan footprint, not the 10,570 sq ft of sloped surface. |   |   |   |   |   |   |   |   |   |
| First flush, in. per rain day |   |   |   | 0.03 | Commissioning report |   |   |   |   |   |   |   |   |   |
| Roof and gutter capture |   |   |   | 0.95 | ASSUMED. Splash and gutter loss after first flush. |   |   |   |   |   |   |   |   |   |
| Tank inside diameter, in |   |   |   | 119 | Commissioning report |   |   |   |   |   |   |   |   |   |
| Overflow height, in |   |   |   | 132 | Commissioning report |   |   |   |   |   |   |   |   |   |
| Pump cut-off height, in |   |   |   | 18 | Commissioning report |   |   |   |   |   |   |   |   |   |
| Usable tank water, gal |   |   |   | 5488.79 | Between cut-off and overflow. Nominal 6,500. |   |   |   |   |   |   |   |   |   |
| Hold-until month (Leticia's idea) |   |   |   | 8 | Tank sheet, right-hand columns |   |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: DU**

| Distribution uniformity from the September 2026 catch tests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DU = mean of the lowest 6 of 24 catches / mean of all 24. Paste new catches over the yellow cells after a retest. |   |   |   |   |   |   |   |
| Point | Zone T | Zone A | Zone B | Zone C | Zone D | Zone E | Zone F |
| 1 | 40.4 | 31.7 | 40 | 62.3 | 43.6 | 37.3 | 39.4 |
| 2 | 36.3 | 39.4 | 46 | 70.7 | 35.1 | 27.6 | 42.6 |
| 3 | 36.4 | 36.2 | 44.2 | 31.5 | 36.7 | 40.5 | 36.5 |
| 4 | 36 | 33.9 | 39.3 | 30 | 41 | 45.3 | 44.6 |
| 5 | 41.2 | 40.3 | 37.5 | 40.8 | 30.2 | 37.5 | 36.4 |
| 6 | 36.1 | 36.2 | 37.4 | 77.3 | 35.5 | 36.2 | 30.7 |
| 7 | 42 | 42.9 | 34.8 | 60.9 | 41.1 | 30.8 | 36.9 |
| 8 | 42 | 35.7 | 34.7 | 32.2 | 41.9 | 20.1 | 41.4 |
| 9 | 35.9 | 36.5 | 26.6 | 35.2 | 37.7 | 34.4 | 39.6 |
| 10 | 38.6 | 31.3 | 45.1 | 50.4 | 36.2 | 48.5 | 35.5 |
| 11 | 30.3 | 39 | 37.7 | 46.6 | 36.3 | 39.2 | 40 |
| 12 | 39.1 | 34.3 | 46.2 | 15.4 | 36.2 | 25.2 | 36.8 |
| 13 | 40.1 | 45.1 | 41.8 | 33.9 | 35.4 | 47.7 | 39.3 |
| 14 | 36.5 | 41 | 37.4 | 41.3 | 46.8 | 44 | 32.9 |
| 15 | 39 | 41.8 | 41 | 46.8 | 38.9 | 42.7 | 39.2 |
| 16 | 38.1 | 35.4 | 37.4 | 29.5 | 35.1 | 20.9 | 35.3 |
| 17 | 41.6 | 34 | 35.1 | 67.3 | 45 | 36.4 | 39.3 |
| 18 | 36.2 | 44.9 | 36.2 | 84.3 | 39.6 | 42 | 42.1 |
| 19 | 42.1 | 36 | 38.4 | 34.5 | 35.4 | 52.1 | 40.2 |
| 20 | 40.9 | 37.2 | 35.9 | 36.7 | 30.1 | 50.6 | 33.5 |
| 21 | 30.8 | 43.5 | 35.5 | 69.4 | 45.9 | 48.9 | 38.2 |
| 22 | 36.2 | 36.7 | 33.2 | 48.5 | 32.5 | 36.2 | 40.8 |
| 23 | 38.8 | 36.7 | 31.8 | 37 | 35.7 | 37.6 | 34.9 |
| 24 | 37.6 | 42.3 | 38.9 | 21.4 | 39.9 | 30.5 | 35.7 |
| Mean of all 24 | 38.0083 | 38 | 38.0042 | 45.9958 | 37.9917 | 38.0083 | 37.9917 |
| Mean of lowest 6 | 34.2167 | 33.4333 | 32.7 | 26.6667 | 33.0667 | 25.85 | 33.8 |
| DU, low quarter | 0.9002 | 0.8798 | 0.8604 | 0.5798 | 0.8704 | 0.6801 | 0.8897 |
| The 2026 controller used 0.85 for every zone. That was too high for Block C (0.58) and Block E (0.68), and slightly low for T, A, D and F. |   |   |   |   |   |   |   |

**Sheet: Controller settings**

| Controller settings to enter in March 2027 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Replaces the single 85% efficiency used in 2026. |   |   |   |   |   |   |   |
| Zone | Efficiency (DU) | Application rate, in/hr | Root zone, in | Allowed depletion, in (crop 1) | Allowed depletion, in (crop 2) | Rain credit | Note |
| Tunnels 1-2 | 0.9002 | 0.1782 | 9.4167 | 0.4934 | - | 0 | Take tunnels off the fixed timer. No rain credit. |
| Block A | 0.8798 | 0.1552 | 9.5833 | 0.4293 | 0.4293 | 1 | Second sowing starts July 20: reset crop start date. |
| Block B | 0.8604 | 0.1498 | 9 | 0.3456 | - | 0.5 | Half the rain, because of the plastic. |
| Block C | 0.5798 | 0.2341 | 9.8333 | 0.3865 | - | 1 | 0.58 and 17.5 gpm until the March retest, then the new figures. |
| Block D | 0.8704 | 0.1525 | 9.25 | 0.7876 | - | 1 | Crop starts June 3. |
| Block E | 0.6801 | 0.1748 | 9.9167 | 0.6446 | - | 1 | Uneven emitters. Stays at 0.68 until the lines are replaced. |
| Block F | 0.8897 | 0.1625 | 9.75 | 0.3802 | 0.5704 | 1 | Off June 28 to July 28. |
| Kc by crop stage: Inputs, section 2. Water days: Inputs, section 3. Water window 10 pm to 6 am, all zones. |   |   |   |   |   |   |   |
| ET source: the farm station (grass reference). Do not load et\_ref\_in from SW3. It is a tall-crop figure, about 27% too high for these Kc. |   |   |   |   |   |   |   |

**Sheet: Weather ET**

| Daily weather and grass-reference ET, station SW3, April to October 2017-2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ETo: ASCE-EWRI (2005), Cn 900, Cd 0.34, wind moved from 10 m to 2 m. Column H is the station's own tall-crop ET and is for checking only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Tmax F | Tmin F | RH max | RH min | Solar MJ/m2 | Wind mph, 10 m | Station ET (tall), in | Rain, in | Year | Month | Wind 2 m, m/s | es kPa | ea kPa | Delta | Ra MJ/m2 |
| 2017-04-01 | 59.9 | 43.1 | 99 | 49 | 13.77 | 6.6 | 0.122 | 0 | 2017 | 4 | 2.2068 | 1.3535 | 0.8997 | 0.0864 | 31.5392 |
| 2017-04-02 | 62.6 | 44 | 96 | 45 | 19.87 | 10.1 | 0.174 | 0 | 2017 | 4 | 3.3771 | 1.4584 | 0.906 | 0.0916 | 31.7779 |
| 2017-04-03 | 57.8 | 42 | 96 | 49 | 12.57 | 11.3 | 0.139 | 0 | 2017 | 4 | 3.7783 | 1.2701 | 0.8354 | 0.082 | 32.015 |
| 2017-04-04 | 60.2 | 40.1 | 99 | 44 | 21.88 | 7.7 | 0.157 | 0 | 2017 | 4 | 2.5746 | 1.3111 | 0.8085 | 0.0827 | 32.2503 |
| 2017-04-05 | 50.2 | 38.6 | 97 | 57 | 14.99 | 8.4 | 0.101 | 1.92 | 2017 | 4 | 2.8087 | 1.0158 | 0.7379 | 0.0683 | 32.4837 |
| 2017-04-06 | 58.2 | 40.6 | 87 | 42 | 22.01 | 11.1 | 0.181 | 0 | 2017 | 4 | 3.7114 | 1.258 | 0.7216 | 0.0807 | 32.7152 |
| 2017-04-07 | 63.9 | 43.2 | 82 | 36 | 24.29 | 7.6 | 0.201 | 0 | 2017 | 4 | 2.5412 | 1.4889 | 0.7544 | 0.0923 | 32.9448 |
| 2017-04-08 | 58.5 | 41.7 | 90 | 45 | 17.36 | 10.8 | 0.164 | 0 | 2017 | 4 | 3.6111 | 1.2857 | 0.7802 | 0.0826 | 33.1723 |
| 2017-04-09 | 61.6 | 43.5 | 89 | 42 | 25.04 | 7.6 | 0.182 | 0 | 2017 | 4 | 2.5412 | 1.4156 | 0.8203 | 0.0894 | 33.3978 |
| 2017-04-10 | 61.3 | 46.9 | 93 | 51 | 14.99 | 13.4 | 0.166 | 1.17 | 2017 | 4 | 4.4805 | 1.472 | 0.9803 | 0.094 | 33.621 |
| 2017-04-11 | 63.6 | 48.1 | 93 | 49 | 16.28 | 6.7 | 0.147 | 0.22 | 2017 | 4 | 2.2402 | 1.5754 | 1.0236 | 0.0994 | 33.8421 |
| 2017-04-12 | 58.9 | 43.1 | 93 | 48 | 10.71 | 6.8 | 0.121 | 0 | 2017 | 4 | 2.2737 | 1.3226 | 0.8477 | 0.085 | 34.0608 |
| 2017-04-13 | 59.7 | 41.3 | 97 | 45 | 6.28 | 8.2 | 0.119 | 0 | 2017 | 4 | 2.7418 | 1.3155 | 0.8214 | 0.0836 | 34.2772 |
| 2017-04-14 | 56.1 | 41.6 | 88 | 47 | 13.68 | 6.3 | 0.124 | 0.02 | 2017 | 4 | 2.1065 | 1.2146 | 0.7539 | 0.0792 | 34.4913 |
| 2017-04-15 | 59 | 39.6 | 92 | 41 | 25.7 | 7.8 | 0.176 | 0 | 2017 | 4 | 2.608 | 1.2657 | 0.7296 | 0.0804 | 34.7029 |
| 2017-04-16 | 69.8 | 46.2 | 88 | 35 | 26.13 | 6.2 | 0.217 | 0 | 2017 | 4 | 2.0731 | 1.7758 | 0.9037 | 0.1064 | 34.912 |
| 2017-04-17 | 65.2 | 52.3 | 91 | 53 | 11.65 | 5.7 | 0.127 | 0.28 | 2017 | 4 | 1.9059 | 1.7298 | 1.1708 | 0.1089 | 35.1185 |
| 2017-04-18 | 65.8 | 46.5 | 90 | 41 | 25.06 | 9.2 | 0.213 | 0 | 2017 | 4 | 3.0761 | 1.622 | 0.9288 | 0.1003 | 35.3225 |
| 2017-04-19 | 57 | 45.8 | 94 | 58 | 18.58 | 5.4 | 0.122 | 0.19 | 2017 | 4 | 1.8056 | 1.3179 | 0.9531 | 0.0861 | 35.5238 |
| 2017-04-20 | 63.4 | 46.7 | 99 | 51 | 21.92 | 11.8 | 0.179 | 0.3 | 2017 | 4 | 3.9455 | 1.539 | 1.0453 | 0.0969 | 35.7224 |
| 2017-04-21 | 63.5 | 49.4 | 99 | 56 | 10.57 | 7.9 | 0.122 | 0.36 | 2017 | 4 | 2.6415 | 1.6004 | 1.1544 | 0.1013 | 35.9183 |
| 2017-04-22 | 67.3 | 45.3 | 82 | 34 | 26.86 | 8.3 | 0.238 | 0 | 2017 | 4 | 2.7752 | 1.6558 | 0.8099 | 0.1008 | 36.1115 |
| 2017-04-23 | 61.3 | 47.1 | 99 | 56 | 17.85 | 5.3 | 0.128 | 0.16 | 2017 | 4 | 1.7721 | 1.4762 | 1.0635 | 0.0943 | 36.3018 |
| 2017-04-24 | 60.8 | 50.2 | 99 | 65 | 7.05 | 10.7 | 0.098 | 0.01 | 2017 | 4 | 3.5777 | 1.5277 | 1.2033 | 0.0983 | 36.4894 |
| 2017-04-25 | 61.9 | 46 | 92 | 48 | 20.62 | 7.3 | 0.164 | 0.03 | 2017 | 4 | 2.4409 | 1.4736 | 0.9398 | 0.0935 | 36.674 |
| 2017-04-26 | 60.9 | 49.4 | 99 | 62 | 17.4 | 5.8 | 0.122 | 0.24 | 2017 | 4 | 1.9393 | 1.5128 | 1.1601 | 0.0972 | 36.8557 |
| 2017-04-27 | 69.5 | 47.2 | 96 | 40 | 27.21 | 9.5 | 0.237 | 0 | 2017 | 4 | 3.1765 | 1.7837 | 1.0231 | 0.1076 | 37.0345 |
| 2017-04-28 | 61.9 | 44.1 | 92 | 44 | 26.64 | 5.5 | 0.177 | 0 | 2017 | 4 | 1.839 | 1.4367 | 0.868 | 0.0907 | 37.2103 |
| 2017-04-29 | 53.9 | 37.8 | 96 | 48 | 18.1 | 6.9 | 0.128 | 0 | 2017 | 4 | 2.3071 | 1.0939 | 0.7098 | 0.0717 | 37.3832 |
| 2017-04-30 | 52 | 43.6 | 82 | 55 | 14.8 | 9.3 | 0.13 | 0.19 | 2017 | 4 | 3.1096 | 1.1434 | 0.759 | 0.0765 | 37.553 |
| 2017-05-01 | 58.1 | 44.2 | 82 | 45 | 17.59 | 5.8 | 0.147 | 0.22 | 2017 | 5 | 1.9393 | 1.3189 | 0.7761 | 0.0854 | 37.7197 |
| 2017-05-02 | 62.5 | 52.5 | 99 | 64 | 14.97 | 5.2 | 0.115 | 0.59 | 2017 | 5 | 1.7387 | 1.639 | 1.2847 | 0.1047 | 37.8834 |
| 2017-05-03 | 64.3 | 54.2 | 99 | 65 | 10.36 | 9 | 0.114 | 0.38 | 2017 | 5 | 3.0093 | 1.7452 | 1.3781 | 0.1107 | 38.0439 |
| 2017-05-04 | 61.4 | 51.8 | 95 | 62 | 12 | 7.6 | 0.117 | 0.72 | 2017 | 5 | 2.5412 | 1.585 | 1.1993 | 0.1018 | 38.2013 |
| 2017-05-05 | 65.7 | 52.9 | 99 | 60 | 19.11 | 7.1 | 0.149 | 0.24 | 2017 | 5 | 2.374 | 1.7633 | 1.3245 | 0.1108 | 38.3556 |
| 2017-05-06 | 65 | 52 | 99 | 59 | 18.71 | 6.8 | 0.146 | 0.1 | 2017 | 5 | 2.2737 | 1.715 | 1.2764 | 0.1081 | 38.5067 |
| 2017-05-07 | 67 | 48.3 | 99 | 47 | 29.22 | 7.7 | 0.21 | 0 | 2017 | 5 | 2.5746 | 1.7057 | 1.1013 | 0.1052 | 38.6547 |
| 2017-05-08 | 68.7 | 49.3 | 97 | 45 | 28.23 | 8.2 | 0.221 | 0 | 2017 | 5 | 2.7418 | 1.7957 | 1.1191 | 0.1098 | 38.7994 |
| 2017-05-09 | 77.3 | 55.2 | 95 | 41 | 25.95 | 6.4 | 0.242 | 0 | 2017 | 5 | 2.1399 | 2.3431 | 1.3622 | 0.1373 | 38.9409 |
| 2017-05-10 | 74.9 | 53 | 80 | 35 | 23.21 | 8.9 | 0.273 | 0 | 2017 | 5 | 2.9758 | 2.1631 | 1.0658 | 0.128 | 39.0792 |
| 2017-05-11 | 74.1 | 59.3 | 96 | 54 | 24.12 | 4.4 | 0.19 | 0.25 | 2017 | 5 | 1.4712 | 2.3 | 1.604 | 0.1392 | 39.2142 |
| 2017-05-12 | 71.4 | 59.2 | 99 | 60 | 12.43 | 10.1 | 0.153 | 0.75 | 2017 | 5 | 3.3771 | 2.1718 | 1.638 | 0.1334 | 39.346 |
| 2017-05-13 | 76.1 | 53.9 | 95 | 41 | 30.03 | 7.9 | 0.269 | 0 | 2017 | 5 | 2.6415 | 2.2464 | 1.3039 | 0.1322 | 39.4745 |
| 2017-05-14 | 76.4 | 57.1 | 91 | 44 | 28.25 | 8.6 | 0.267 | 0 | 2017 | 5 | 2.8755 | 2.3491 | 1.4079 | 0.1394 | 39.5997 |
| 2017-05-15 | 77.3 | 62.7 | 99 | 57 | 20.34 | 7.9 | 0.199 | 0.17 | 2017 | 5 | 2.6415 | 2.572 | 1.8744 | 0.1537 | 39.7216 |
| 2017-05-16 | 83.3 | 59.3 | 88 | 36 | 29.7 | 8.1 | 0.321 | 0 | 2017 | 5 | 2.7083 | 2.8076 | 1.4589 | 0.1597 | 39.8402 |
| 2017-05-17 | 91.2 | 66.4 | 99 | 41 | 24.35 | 4.2 | 0.254 | 0 | 2017 | 5 | 1.4043 | 3.6058 | 2.12 | 0.1987 | 39.9555 |
| 2017-05-18 | 84.6 | 63.5 | 99 | 45 | 29.19 | 8.7 | 0.3 | 0 | 2017 | 5 | 2.909 | 3.0287 | 1.9029 | 0.1732 | 40.0675 |
| 2017-05-19 | 79.9 | 59.4 | 88 | 41 | 22.16 | 6.1 | 0.24 | 0 | 2017 | 5 | 2.0396 | 2.6073 | 1.4755 | 0.1521 | 40.1761 |
| 2017-05-20 | 77.6 | 56.6 | 90 | 40 | 22.76 | 7.4 | 0.249 | 0 | 2017 | 5 | 2.4743 | 2.3978 | 1.3502 | 0.1409 | 40.2814 |
| 2017-05-21 | 81.4 | 63.1 | 99 | 50 | 20.99 | 10.3 | 0.25 | 0 | 2017 | 5 | 3.4439 | 2.8157 | 1.891 | 0.1643 | 40.3834 |
| 2017-05-22 | 77.7 | 57.7 | 94 | 44 | 17.84 | 6.2 | 0.205 | 0 | 2017 | 5 | 2.0731 | 2.4348 | 1.4782 | 0.1434 | 40.482 |
| 2017-05-23 | 76.7 | 57.6 | 96 | 46 | 29.52 | 6.5 | 0.25 | 0 | 2017 | 5 | 2.1734 | 2.3791 | 1.4999 | 0.1411 | 40.5772 |
| 2017-05-24 | 76.2 | 58.3 | 98 | 49 | 18.71 | 6.8 | 0.198 | 0 | 2017 | 5 | 2.2737 | 2.374 | 1.5707 | 0.1415 | 40.6691 |
| 2017-05-25 | 74.2 | 52.1 | 95 | 40 | 22.91 | 4 | 0.196 | 0 | 2017 | 5 | 1.3375 | 2.1066 | 1.2077 | 0.1249 | 40.7576 |
| 2017-05-26 | 68.1 | 50.1 | 92 | 45 | 21.96 | 6.2 | 0.191 | 0 | 2017 | 5 | 2.0731 | 1.7894 | 1.0949 | 0.1101 | 40.8427 |
| 2017-05-27 | 80.2 | 61.4 | 89 | 44 | 26.51 | 6.7 | 0.263 | 0 | 2017 | 5 | 2.2402 | 2.6882 | 1.6007 | 0.1574 | 40.9245 |

… (2,083 more rows and more columns in the original file)

**Sheet: Acct T**

| Water account: Tunnels 1-2 (Tomato), 2027 crops on 2017-2026 weather |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Depletion account, inches. A run refills the root zone at 10 pm to 6 am before the day shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Crop (1 or 2) | Day of crop | Kc | Crop ET, in | Rain counted, in | Allowed depletion, in | Depletion before run, in | Nights since last run | Net run, in | Depletion, end of day, in | Gallons | Minutes | 7-day mean crop ET, in |
| 2017-04-01 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-02 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-03 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-04 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-05 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-06 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-07 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-08 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-09 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-10 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-11 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-12 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-13 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-14 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-15 | 1 | 0 | 0.6 | 0.0826 | 0 | 0.4934 | 0 | 10 | 0 | 0.0826 | 0 | 0 | 0.0118 |
| 2017-04-16 | 1 | 1 | 0.6 | 0.1018 | 0 | 0.4934 | 0.0826 | 11 | 0 | 0.1845 | 0 | 0 | 0.0264 |
| 2017-04-17 | 1 | 2 | 0.6 | 0.0594 | 0 | 0.4934 | 0.1845 | 12 | 0 | 0.2439 | 0 | 0 | 0.0348 |
| 2017-04-18 | 1 | 3 | 0.6 | 0.0976 | 0 | 0.4934 | 0.2439 | 13 | 0 | 0.3414 | 0 | 0 | 0.0488 |
| 2017-04-19 | 1 | 4 | 0.6 | 0.0617 | 0 | 0.4934 | 0.3414 | 14 | 0.3414 | 0.0617 | 945.111 | 127.718 | 0.0576 |
| 2017-04-20 | 1 | 5 | 0.6 | 0.0824 | 0 | 0.4934 | 0.0617 | 1 | 0 | 0.144 | 0 | 0 | 0.0694 |
| 2017-04-21 | 1 | 6 | 0.6 | 0.0556 | 0 | 0.4934 | 0.144 | 2 | 0 | 0.1996 | 0 | 0 | 0.0773 |
| 2017-04-22 | 1 | 7 | 0.6 | 0.1079 | 0 | 0.4934 | 0.1996 | 3 | 0 | 0.3075 | 0 | 0 | 0.0809 |
| 2017-04-23 | 1 | 8 | 0.6 | 0.0646 | 0 | 0.4934 | 0.3075 | 4 | 0.3075 | 0.0646 | 851.23 | 115.031 | 0.0756 |
| 2017-04-24 | 1 | 9 | 0.6 | 0.0429 | 0 | 0.4934 | 0.0646 | 1 | 0 | 0.1075 | 0 | 0 | 0.0732 |
| 2017-04-25 | 1 | 10 | 0.6 | 0.0779 | 0 | 0.4934 | 0.1075 | 2 | 0 | 0.1854 | 0 | 0 | 0.0704 |
| 2017-04-26 | 1 | 11 | 0.6 | 0.0625 | 0 | 0.4934 | 0.1854 | 3 | 0 | 0.248 | 0 | 0 | 0.0705 |
| 2017-04-27 | 1 | 12 | 0.6 | 0.109 | 0 | 0.4934 | 0.248 | 4 | 0.248 | 0.109 | 686.445 | 92.7628 | 0.0744 |
| 2017-04-28 | 1 | 13 | 0.6 | 0.0881 | 0 | 0.4934 | 0.109 | 1 | 0 | 0.1972 | 0 | 0 | 0.079 |
| 2017-04-29 | 1 | 14 | 0.6 | 0.061 | 0 | 0.4934 | 0.1972 | 2 | 0 | 0.2582 | 0 | 0 | 0.0723 |
| 2017-04-30 | 1 | 15 | 0.6 | 0.059 | 0 | 0.4934 | 0.2582 | 3 | 0.2582 | 0.059 | 714.672 | 96.5773 | 0.0715 |
| 2017-05-01 | 1 | 16 | 0.6 | 0.0694 | 0 | 0.4934 | 0.059 | 1 | 0 | 0.1284 | 0 | 0 | 0.0753 |
| 2017-05-02 | 1 | 17 | 0.6 | 0.059 | 0 | 0.4934 | 0.1284 | 2 | 0 | 0.1874 | 0 | 0 | 0.0726 |
| 2017-05-03 | 1 | 18 | 0.6 | 0.0531 | 0 | 0.4934 | 0.1874 | 3 | 0 | 0.2405 | 0 | 0 | 0.0712 |
| 2017-05-04 | 1 | 19 | 0.6 | 0.0557 | 0 | 0.4934 | 0.2405 | 4 | 0 | 0.2961 | 0 | 0 | 0.0636 |
| 2017-05-05 | 1 | 20 | 0.6 | 0.0746 | 0 | 0.4934 | 0.2961 | 5 | 0.2961 | 0.0746 | 819.731 | 110.775 | 0.0617 |
| 2017-05-06 | 1 | 21 | 0.6 | 0.0731 | 0 | 0.4934 | 0.0746 | 1 | 0 | 0.1477 | 0 | 0 | 0.0634 |
| 2017-05-07 | 1 | 22 | 0.6 | 0.1037 | 0 | 0.4934 | 0.1477 | 2 | 0 | 0.2514 | 0 | 0 | 0.0698 |
| 2017-05-08 | 1 | 23 | 0.6 | 0.1068 | 0 | 0.4934 | 0.2514 | 3 | 0.2514 | 0.1068 | 695.931 | 94.0447 | 0.0751 |
| 2017-05-09 | 1 | 24 | 0.6 | 0.1168 | 0 | 0.4934 | 0.1068 | 1 | 0 | 0.2236 | 0 | 0 | 0.0834 |
| 2017-05-10 | 1 | 25 | 0.6 | 0.1215 | 0 | 0.4934 | 0.2236 | 2 | 0 | 0.3451 | 0 | 0 | 0.0932 |
| 2017-05-11 | 1 | 26 | 0.6 | 0.0999 | 0 | 0.4934 | 0.3451 | 3 | 0.3451 | 0.0999 | 955.425 | 129.112 | 0.0995 |
| 2017-05-12 | 1 | 27 | 0.6 | 0.0703 | 0 | 0.4934 | 0.0999 | 1 | 0 | 0.1702 | 0 | 0 | 0.0989 |
| 2017-05-13 | 1 | 28 | 0.6 | 0.129 | 0 | 0.4934 | 0.1702 | 2 | 0 | 0.2993 | 0 | 0 | 0.1069 |
| 2017-05-14 | 1 | 29 | 0.6 | 0.1271 | 0 | 0.4934 | 0.2993 | 3 | 0.2993 | 0.1271 | 828.424 | 111.949 | 0.1102 |
| 2017-05-15 | 1 | 30 | 0.6138 | 0.1001 | 0 | 0.4934 | 0.1271 | 1 | 0 | 0.2272 | 0 | 0 | 0.1093 |
| 2017-05-16 | 1 | 31 | 0.6275 | 0.1564 | 0 | 0.4934 | 0.2272 | 2 | 0 | 0.3836 | 0 | 0 | 0.1149 |
| 2017-05-17 | 1 | 32 | 0.6412 | 0.137 | 0 | 0.4934 | 0.3836 | 3 | 0.3836 | 0.137 | 1061.78 | 143.484 | 0.1171 |
| 2017-05-18 | 1 | 33 | 0.655 | 0.1578 | 0 | 0.4934 | 0.137 | 1 | 0 | 0.2948 | 0 | 0 | 0.1254 |
| 2017-05-19 | 1 | 34 | 0.6687 | 0.1272 | 0 | 0.4934 | 0.2948 | 2 | 0.2948 | 0.1272 | 815.987 | 110.269 | 0.1335 |
| 2017-05-20 | 1 | 35 | 0.6825 | 0.1318 | 0 | 0.4934 | 0.1272 | 1 | 0 | 0.259 | 0 | 0 | 0.1339 |
| 2017-05-21 | 1 | 36 | 0.6963 | 0.1342 | 0 | 0.4934 | 0.259 | 2 | 0.259 | 0.1342 | 717.029 | 96.8958 | 0.1349 |
| 2017-05-22 | 1 | 37 | 0.71 | 0.1142 | 0 | 0.4934 | 0.1342 | 1 | 0 | 0.2484 | 0 | 0 | 0.1369 |
| 2017-05-23 | 1 | 38 | 0.7238 | 0.1511 | 0 | 0.4934 | 0.2484 | 2 | 0.2484 | 0.1511 | 687.585 | 92.9169 | 0.1362 |
| 2017-05-24 | 1 | 39 | 0.7375 | 0.1164 | 0 | 0.4934 | 0.1511 | 1 | 0 | 0.2675 | 0 | 0 | 0.1332 |
| 2017-05-25 | 1 | 40 | 0.7512 | 0.1235 | 0 | 0.4934 | 0.2675 | 2 | 0.2675 | 0.1235 | 740.537 | 100.073 | 0.1283 |
| 2017-05-26 | 1 | 41 | 0.765 | 0.1179 | 0 | 0.4934 | 0.1235 | 1 | 0 | 0.2414 | 0 | 0 | 0.127 |
| 2017-05-27 | 1 | 42 | 0.7788 | 0.1662 | 0 | 0.4934 | 0.2414 | 2 | 0 | 0.4076 | 0 | 0 | 0.1319 |

… (2,083 more rows in the original file)

**Sheet: Acct A**

| Water account: Block A (Carrots), 2027 crops on 2017-2026 weather |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Depletion account, inches. A run refills the root zone at 10 pm to 6 am before the day shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Crop (1 or 2) | Day of crop | Kc | Crop ET, in | Rain counted, in | Allowed depletion, in | Depletion before run, in | Nights since last run | Net run, in | Depletion, end of day, in | Gallons | Minutes | 7-day mean crop ET, in |
| 2017-04-01 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-02 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-03 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-04 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-05 | 0 |   | 0 | 0 | 1.92 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-06 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |
| 2017-04-07 | 0 |   | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2017-04-08 | 1 | 0 | 0.7 | 0.0835 | 0 | 0.4293 | 0 | 10 | 0 | 0.0835 | 0 | 0 | 0.0119 |
| 2017-04-09 | 1 | 1 | 0.7 | 0.0994 | 0 | 0.4293 | 0.0835 | 11 | 0 | 0.1829 | 0 | 0 | 0.0261 |
| 2017-04-10 | 1 | 2 | 0.7 | 0.0832 | 1.17 | 0.4293 | 0.1829 | 12 | 0 | 0 | 0 | 0 | 0.038 |
| 2017-04-11 | 1 | 3 | 0.7 | 0.08 | 0.22 | 0.4293 | 0 | 13 | 0 | 0 | 0 | 0 | 0.0495 |
| 2017-04-12 | 1 | 4 | 0.7 | 0.0629 | 0 | 0.4293 | 0 | 14 | 0 | 0.0629 | 0 | 0 | 0.0584 |
| 2017-04-13 | 1 | 5 | 0.7 | 0.057 | 0 | 0.4293 | 0.0629 | 15 | 0 | 0.1199 | 0 | 0 | 0.0666 |
| 2017-04-14 | 1 | 6 | 0.7 | 0.0663 | 0.02 | 0.4293 | 0.1199 | 16 | 0 | 0.1662 | 0 | 0 | 0.0761 |
| 2017-04-15 | 1 | 7 | 0.7 | 0.0964 | 0 | 0.4293 | 0.1662 | 17 | 0 | 0.2626 | 0 | 0 | 0.0779 |
| 2017-04-16 | 1 | 8 | 0.7 | 0.1188 | 0 | 0.4293 | 0.2626 | 18 | 0.2626 | 0.1188 | 1338.86 | 115.419 | 0.0807 |
| 2017-04-17 | 1 | 9 | 0.7 | 0.0693 | 0.28 | 0.4293 | 0.1188 | 1 | 0 | 0 | 0 | 0 | 0.0787 |
| 2017-04-18 | 1 | 10 | 0.7 | 0.1138 | 0 | 0.4293 | 0 | 2 | 0 | 0.1138 | 0 | 0 | 0.0835 |
| 2017-04-19 | 1 | 11 | 0.7 | 0.072 | 0.19 | 0.4293 | 0.1138 | 3 | 0 | 0 | 0 | 0 | 0.0848 |
| 2017-04-20 | 1 | 12 | 0.7 | 0.0961 | 0.3 | 0.4293 | 0 | 4 | 0 | 0 | 0 | 0 | 0.0904 |
| 2017-04-21 | 1 | 13 | 0.7 | 0.0648 | 0.36 | 0.4293 | 0 | 5 | 0 | 0 | 0 | 0 | 0.0902 |
| 2017-04-22 | 1 | 14 | 0.7 | 0.1259 | 0 | 0.4293 | 0 | 6 | 0 | 0.1259 | 0 | 0 | 0.0944 |
| 2017-04-23 | 1 | 15 | 0.7 | 0.0753 | 0.16 | 0.4293 | 0.1259 | 7 | 0 | 0.0412 | 0 | 0 | 0.0882 |
| 2017-04-24 | 1 | 16 | 0.7 | 0.0501 | 0.01 | 0.4293 | 0.0412 | 8 | 0 | 0.0814 | 0 | 0 | 0.0854 |
| 2017-04-25 | 1 | 17 | 0.7 | 0.0909 | 0.03 | 0.4293 | 0.0814 | 9 | 0 | 0.1422 | 0 | 0 | 0.0822 |
| 2017-04-26 | 1 | 18 | 0.7 | 0.073 | 0.24 | 0.4293 | 0.1422 | 10 | 0 | 0 | 0 | 0 | 0.0823 |
| 2017-04-27 | 1 | 19 | 0.7 | 0.1272 | 0 | 0.4293 | 0 | 11 | 0 | 0.1272 | 0 | 0 | 0.0867 |
| 2017-04-28 | 1 | 20 | 0.7117 | 0.1045 | 0 | 0.4293 | 0.1272 | 12 | 0 | 0.2317 | 0 | 0 | 0.0924 |
| 2017-04-29 | 1 | 21 | 0.7233 | 0.0736 | 0 | 0.4293 | 0.2317 | 13 | 0.2317 | 0.0736 | 1181.4 | 101.845 | 0.0849 |
| 2017-04-30 | 1 | 22 | 0.735 | 0.0723 | 0.19 | 0.4293 | 0.0736 | 1 | 0 | 0 | 0 | 0 | 0.0845 |
| 2017-05-01 | 1 | 23 | 0.7467 | 0.0864 | 0.22 | 0.4293 | 0 | 2 | 0 | 0 | 0 | 0 | 0.0897 |
| 2017-05-02 | 1 | 24 | 0.7583 | 0.0745 | 0.59 | 0.4293 | 0 | 3 | 0 | 0 | 0 | 0 | 0.0874 |
| 2017-05-03 | 1 | 25 | 0.77 | 0.0681 | 0.38 | 0.4293 | 0 | 4 | 0 | 0 | 0 | 0 | 0.0867 |
| 2017-05-04 | 1 | 26 | 0.7817 | 0.0725 | 0.72 | 0.4293 | 0 | 5 | 0 | 0 | 0 | 0 | 0.0788 |
| 2017-05-05 | 1 | 27 | 0.7933 | 0.0987 | 0.24 | 0.4293 | 0 | 6 | 0 | 0 | 0 | 0 | 0.078 |
| 2017-05-06 | 1 | 28 | 0.805 | 0.098 | 0.1 | 0.4293 | 0 | 7 | 0 | 0 | 0 | 0 | 0.0815 |
| 2017-05-07 | 1 | 29 | 0.8167 | 0.1412 | 0 | 0.4293 | 0 | 8 | 0 | 0.1412 | 0 | 0 | 0.0913 |
| 2017-05-08 | 1 | 30 | 0.8283 | 0.1475 | 0 | 0.4293 | 0.1412 | 9 | 0 | 0.2886 | 0 | 0 | 0.1001 |
| 2017-05-09 | 1 | 31 | 0.84 | 0.1635 | 0 | 0.4293 | 0.2886 | 10 | 0.2886 | 0.1635 | 1471.51 | 126.855 | 0.1128 |
| 2017-05-10 | 1 | 32 | 0.8517 | 0.1725 | 0 | 0.4293 | 0.1635 | 1 | 0 | 0.336 | 0 | 0 | 0.1277 |
| 2017-05-11 | 1 | 33 | 0.8633 | 0.1438 | 0.25 | 0.4293 | 0.336 | 2 | 0.336 | 0 | 1713.22 | 147.691 | 0.1379 |
| 2017-05-12 | 1 | 34 | 0.875 | 0.1026 | 0.75 | 0.4293 | 0 | 1 | 0 | 0 | 0 | 0 | 0.1384 |
| 2017-05-13 | 1 | 35 | 0.8867 | 0.1907 | 0 | 0.4293 | 0 | 2 | 0 | 0.1907 | 0 | 0 | 0.1517 |
| 2017-05-14 | 1 | 36 | 0.8983 | 0.1903 | 0 | 0.4293 | 0.1907 | 3 | 0 | 0.381 | 0 | 0 | 0.1587 |
| 2017-05-15 | 1 | 37 | 0.91 | 0.1484 | 0.17 | 0.4293 | 0.381 | 4 | 0.381 | 0 | 1942.23 | 167.434 | 0.1588 |
| 2017-05-16 | 1 | 38 | 0.9217 | 0.2297 | 0 | 0.4293 | 0 | 1 | 0 | 0.2297 | 0 | 0 | 0.1683 |
| 2017-05-17 | 1 | 39 | 0.9333 | 0.1994 | 0 | 0.4293 | 0.2297 | 2 | 0.2297 | 0.1994 | 1171.11 | 100.958 | 0.1721 |
| 2017-05-18 | 1 | 40 | 0.945 | 0.2276 | 0 | 0.4293 | 0.1994 | 1 | 0 | 0.427 | 0 | 0 | 0.1841 |
| 2017-05-19 | 1 | 41 | 0.9567 | 0.182 | 0 | 0.4293 | 0.427 | 2 | 0.427 | 0.182 | 2177.15 | 187.685 | 0.1954 |
| 2017-05-20 | 1 | 42 | 0.9683 | 0.187 | 0 | 0.4293 | 0.182 | 1 | 0 | 0.369 | 0 | 0 | 0.1949 |
| 2017-05-21 | 1 | 43 | 0.98 | 0.1889 | 0 | 0.4293 | 0.369 | 2 | 0.369 | 0.1889 | 1881.28 | 162.179 | 0.1947 |
| 2017-05-22 | 1 | 44 | 0.9917 | 0.1595 | 0 | 0.4293 | 0.1889 | 1 | 0 | 0.3484 | 0 | 0 | 0.1963 |
| 2017-05-23 | 1 | 45 | 1.0033 | 0.2094 | 0 | 0.4293 | 0.3484 | 2 | 0.3484 | 0.2094 | 1776.17 | 153.118 | 0.1934 |
| 2017-05-24 | 1 | 46 | 1.015 | 0.1603 | 0 | 0.4293 | 0.2094 | 1 | 0 | 0.3697 | 0 | 0 | 0.1878 |
| 2017-05-25 | 1 | 47 | 1.0267 | 0.1687 | 0 | 0.4293 | 0.3697 | 2 | 0.3697 | 0.1687 | 1884.82 | 162.484 | 0.1794 |
| 2017-05-26 | 1 | 48 | 1.0383 | 0.1601 | 0 | 0.4293 | 0.1687 | 1 | 0 | 0.3288 | 0 | 0 | 0.1763 |
| 2017-05-27 | 1 | 49 | 1.05 | 0.224 | 0 | 0.4293 | 0.3288 | 2 | 0.3288 | 0.224 | 1676.34 | 144.512 | 0.1816 |

… (2,083 more rows in the original file)

… (13 more sheets in the original file: Acct B, Acct C, Acct D, Acct E, Acct F, Tank, 2026 meter, 2026 lessons, 2026 drained, 2026 runs, Acct A 2026, Acct D 2026, Station check)

## Penrose\_Flats\_2027\_Water\_Plan.docx

[Open the file](output/Penrose_Flats_2027_Water_Plan.docx) · Word document, 93 KB

**2027 water plan, April 1 to October 31**

Penrose Flats Farm. For Danielle Day, Leticia Payne and Theresa Romero. Work order WO-2612-019, December 2026.

#### The short version

- **Watering: little and often.** Our beds are only 9 to 10 inches deep. In July they hold one to two days of safe water for most crops. Greens, tomatoes and peppers run every night in July and August. In a hot dry week every block runs every night, and the whole farm fits between 10:00 pm and 5:35 am.

- **Tank: tomatoes and flowers only, and use it as it fills.** That replaces about 58,000 gallons of city water in an average year and 42,000 in a dry one. Held full until August, it would replace about 25,000.

- **2026: the total was nearly right, but it went on at the wrong time.** We drained about 182,000 gallons through the beds by June 21, then gave the crops about 70 percent of what they needed until mid-September. A leak took another 88,000 gallons, a tenth of the meter. It began the day the hydrant behind Block F was replaced.

- **Cutting a quarter for a week:** flowers stop, sweet potatoes go to about half. No one else gives anything.

- **The 35 percent: no, we will not meet it.** I forecast a 13 percent cut in growing and packing water in an average year. In a year as dry as 2025 we would use slightly more than in 2026. I recommend asking the Fund to change the figure to 10 percent. They allow one request, in writing, before April 1.

#### What has to happen, and by when

|     | **Action**                                                                                                                                                                                                                                                                                                                                                                          | **Who**                    | **By**                       |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|------------------------------|
| 1   | **Drain the tank pump, filter, manifold and first-flush diverters.** Winter shutdown was outside the installer's scope, and on December 3 nothing had been touched. Ask Bruce Mason if the tank itself can stay a third full.                                                                                                                                                       | Steven                     | This week                    |
| 2   | **Find and fix the leak.** Start at the hydrant behind Block F. With nothing running, the meter should stand still overnight. It is losing about 520 gallons a day, so 112,000 over next season if left. Check the site cover plan before digging.                                                                                                                                  | Steven (plumber if needed) | Before Jan 15                |
| 3   | **No tank water to any block until the tank is safely separated from city water.** The bypass valve and the three-way valves join untreated tank water to the main that feeds the pack shed. I found no record of a backflow preventer. Cap the bypass, and get a licensed plumber's quote for a tested one. Confirm the type with the Water Department. This is not in the budget. | Danielle                   | Quote by Jan 31, in by Apr 1 |
| 4   | **Put one nozzle size in Block C.** Swap the blue 12-gph nozzles for black 7-gph, then repeat the flow and catch tests.                                                                                                                                                                                                                                                             | Steven, Kai                | Mar 26                       |
| 5   | **Load the new controller settings** (workbook, sheet "Controller settings"). Put the tunnels on the ET program. Wipe the weather station.                                                                                                                                                                                                                                          | Kai                        | Mar 31                       |
| 6   | **Tank fittings.** Add a gauge marked in inches and "untreated water" labels. Lock the Block A valve (CV-2) on CITY.                                                                                                                                                                                                                                                                | Steven                     | Mar 31                       |
| 7   | **Decide on the 10 percent request** and sign page 6.                                                                                                                                                                                                                                                                                                                               | Danielle                   | Jan 15                       |

Items 2, 4 and 6 should fit in about two days of Steven's time if the leak is at the hydrant. I have no prices for the parts or the backflow work.

#### 1. How often and how long to run each block

Minutes per run. **Green = every night. White = every other night.** The controller does this and trims for rain. The shed card carries the same numbers, so anyone can check it or run it by hand.

**Normal week** (columns 2 to 8), then **hot dry week, every block every night** (last three columns)

| **Block, 2027 crop**     | **Apr** | **May** | **Jun** | **Jul** | **Aug** | **Sep** | **Oct** | **Jun** | **Jul** | **Aug** |
|--------------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| **Tunnels: tomatoes**    | 70      | 90      | 85      | 90      | 80      | 110     | –       | 115     | 120     | 115     |
| **A: spring carrots**    | 90      | 145     | 95      | 90      | –       | –       | –       | 125     | 115     | –       |
| **A: fall carrots**      | –       | –       | –       | 130     | 135     | 135     | 95      | –       | 80      | 90      |
| **B: peppers**           | –       | 80      | 115     | 85      | 80      | 120     | 90      | 85      | 115     | 110     |
| **C: salad greens**      | 125     | 145     | 90      | 90      | 80      | 125     | 85      | 115     | 115     | 110     |
| **D: sweet potatoes**    | –       | –       | 110     | 200     | 195     | 130     | 80      | 80      | 135     | 140     |
| **E: flowers**           | 75      | 120     | 200     | 205     | 180     | 125     | 80      | 130     | 130     | 125     |
| **F: garlic**            | 110     | 145     | 75      | –       | –       | –       | –       | 115     | –       | –       |
| **F: broccoli and kale** | –       | –       | –       | 110     | 115     | 120     | 90      | –       | 40      | 75      |

Block A is off July 7 to 19 and Block F June 29 to July 27. Where blocks run every other night, A, B and D go one night and C, E, F and the tunnels go the next.

- **Hot dry week:** June to August, no real rain for three days and our station averages 0.24 in. of ET a day or more. That is about 12 nights in an average season and 26 in a dry one. Kai calls it.

- **Rain:** a quarter inch or more skips the next run. Three quarters or more skips the next two. Tunnels never skip.

- **New carrot sowings:** for the first two weeks, give half the minutes every night so the top inch stays damp.

##### Average year against dry year

The minutes per run stay the same. A dry year has more nights. The average year is the mean of ten seasons (2017 to 2026) run through the 2027 crops. The dry year is 2025, the season of the ten that asks for the most water.

| **Season**              | **Tunnels** | **A**   | **B**   | **C**   | **D**   | **E**   | **F**  | **All blocks** |
|-------------------------|-------------|---------|---------|---------|---------|---------|--------|----------------|
| **Nights run: average** | 85          | 77      | 71      | 95      | 37      | 52      | 64     |                |
| **Nights run: dry**     | 95          | 84      | 86      | 106     | 46      | 66      | 71     |                |
| **Gallons: average**    | 80,900      | 117,400 | 87,400  | 205,200 | 86,000  | 97,600  | 67,600 | 742,100        |
| **Gallons: dry**        | 87,300      | 132,000 | 102,600 | 233,300 | 103,000 | 116,900 | 75,200 | 850,400        |

This is with Block C as tested today. The nozzle swap takes about 47,000 gallons off in an average year. The card minutes should still hold, because the flow drops as the spread evens out. If the March retest gives an evenness (DU) below 0.70, I would reissue the card.

##### One full night in the hottest week

Based on the hottest week for this crop mix in ten years (July 31 to August 6, 2026). All on city water.

| **Block**                | **Start**    | **Stop**    | **Minutes** | **Gallons** | **Running beside it**                    |
|--------------------------|--------------|-------------|-------------|-------------|------------------------------------------|
| **C: greens**            | 10:00 pm     | 11:50 pm    | 110         | 1,925       | Nothing. It needs the pressure to itself |
| **Tunnels: tomatoes**    | 11:55 pm     | 1:50 am     | 115         | 851         | Peppers                                  |
| **B: peppers**           | 11:55 pm     | 1:45 am     | 110         | 1,232       | Tomatoes                                 |
| **D: sweet potatoes**    | 1:55 am      | 4:15 am     | 140         | 1,596       | Flowers, then carrots                    |
| **E: flowers**           | 1:50 am      | 3:55 am     | 125         | 1,225       | Sweet potatoes                           |
| **A: fall carrots**      | 4:00 am      | 5:30 am     | 90          | 1,044       | Sweet potatoes, then broccoli            |
| **F: broccoli and kale** | 4:20 am      | 5:35 am     | 75          | 608         | Carrots                                  |
| **Whole farm**           | **10:00 pm** | **5:35 am** |             | **8,480**   | **25 minutes to spare**                  |

No pair draws more than 23 gpm. At night the service holds 45 psi up to 24 gpm. Greens go first so the leaves have hours to dry before a Tuesday or Friday cut. Start times stay the same when the tank feeds tomatoes or flowers.

#### 2. The rain tank

**What it feeds:** the tunnels (CV-1) and the flowers (CV-3). **Not Block A.** The valve was plumbed when A held sweet potatoes. In 2027 A is carrots, and drip there would put untested roof water right on the roots the schools eat. CV-2 stays on CITY.

**What it holds:** 5,490 usable gallons, between the pump cut-off and the overflow, not the nominal 6,500. About 1.2 in. of rain fills it. In the hottest week, tomatoes and flowers empty it in under three nights.

| **City water replaced, gallons**  | **Average year** | **Dry year** |
|-----------------------------------|------------------|--------------|
| **Use it as it fills (the plan)** | **58,300**       | **41,600**   |
| Hold it full until August 1       | 25,300           | 21,200       |

##### Running it through the year

- **Now to mid-March:** drained and off.

- **Late March:** clean gutters and diverters, close the drains, let it fill. No tank water goes out until action 3 is done.

- **April 15 to October 1:** read the gauge every afternoon and set two valves. **38 in. or more:** tomatoes and flowers on TANK. **24 to 38 in.:** tomatoes to CITY, flowers stay on TANK. **Under 24 in.:** both on CITY. This matters because when the pump cuts out, its zones stay dry until someone turns the valve. Flowers can wait a night. Tomatoes should not.

- **After October 1:** nothing on the tank needs water. Drain it before the first hard freeze.

Linking Block D through a spare valve would add only about 2,000 gallons a year, because the tank is already empty when D needs water. I would not spend on it.

##### Theresa: which water goes on which crop

| **Block**   | **2027 crop**                                      | **Water**    | **How it gets there**     | **Touches the part people eat?**  |
|-------------|----------------------------------------------------|--------------|---------------------------|-----------------------------------|
| **Tunnels** | Tomatoes                                           | Tank or city | Drip line on the ground   | No, if fruit stays on the trellis |
| **A**       | Carrots                                            | City only    | Drip tape                 | Yes                               |
| **B**       | Peppers                                            | City only    | Drip tape under plastic   | No                                |
| **C**       | Salad greens                                       | City only    | Overhead micro-sprinklers | Yes                               |
| **D**       | Sweet potatoes                                     | City only    | Drip tape                 | Yes                               |
| **E**       | Cut flowers                                        | Tank or city | Drip line                 | Not a food crop                   |
| **F**       | Garlic, then broccoli, kale                        | City only    | Drip tape                 | Garlic yes; broccoli and kale no  |
| **Other**   | Pack shed, hydrants, hand watering, winter spinach | City only    | Hose and taps             | Yes                               |

Tank water is untreated and untested roof water. It is never sprayed, never used for washing or hand watering, and never goes on a root or leaf crop. In the tunnels, fix drip leaks the same day and do not harvest fruit that has touched the ground. I have taken trellised tomatoes on ground drip as outside "agricultural water" because it should not touch the fruit. Please check that against the current rule text.

**One for your records:** the November 9 test put about 170 gallons of tank water on Block A. Flush that header with city water before carrots are sown on April 8.

#### Leticia: your two ideas, and July

**"Keep the tank full for August."** I would not. A full tank is under three hot nights for tomatoes and flowers, and less than one night for the whole farm. While it sits full, every rain runs to the overflow. Holding it would give August about 4,400 more gallons in an average year, and cost 37,000 gallons from April to July. Used as it fills, it still catches each good August rain.

**"One long soak a week, to get roots down."** The roots cannot go down. There is 9 in. of mix in Block B, then fabric. The lab saw it in July: white roots in a flat mat at the bottom. Peppers in the hottest week need about 1.65 in. of water. The whole bed holds 1.15 in., and only 0.35 in. of that is safe to use. So a weekly soak would lose nearly a third out of the stone outlets, and the plants would be short by the second day. The wilting on Mondays and Thursdays was this same problem. Block B ran early Tuesday and Friday, so those were the last days before a run. Blossom end rot fits that pattern too.

**"Don't make July worse."** This plan gives **more** water in July and August than 2026 did, by about a quarter even after the nozzle swap. The cut comes in April, May and June, when the beds could not hold what we gave them. You asked for greens and carrots first, and they are: both keep full water in every case in this plan.

#### 3. What 2026 can teach us

The city meter read **863,700 gallons**: blocks 736,300 (85 percent), pack shed 39,000 (5 percent) and the leak 88,300 (10 percent). The chart shows all blocks together. "Needed" is the same daily account, with 2026 crops and weather.

(picture)

| **What went wrong**                                                                                                                            | **How we know**                                                      | **2027**                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|---------------------------------------------------------------|
| **Leak.** Nearly nothing unexplained until May 20, then about 520 gallons a day, Sundays included.                                             | Meter less run log less pack shed                                    | Action 2                                                      |
| **Spring timers.** 319,000 gallons on by June 21 against 209,000 needed. It took nitrogen with it.                                             | Outlets running 4/21 and 6/9. Yellow carrots 4/24, yellow garlic 5/1 | Run by need from April 1                                      |
| **Dusty sensor.** Chips tipped by the mast on June 24. Solar then read 30% low and ET 18% low until it was wiped on September 18.              | Our station against SW3                                              | Wipe monthly. Compare with SW3 weekly. No dumping by the mast |
| **One efficiency for every block.** The controller used 85%. Greens test at 58% and flowers at 68%. Greens got 55% of need in July and August. | Catch tests. Lush and burnt beds 7/6, bitter greens 8/7              | Each block gets its own figure. One nozzle size in C          |
| **Runs too far apart.** Three or four days, for beds that hold one or two.                                                                     | Run log, peppers 7/17                                                | Nightly, or every other night                                 |
| **Runs too late.** 41% of block water ran after 6 am, when pressure is too low for Block C.                                                    | Run log, service test 9/24                                           | All off by 6 am                                               |

#### 4. Cutting city water by a quarter for a dry week

I used the hottest August and July weeks in the record, with the tank empty. If it is full that week, put it on the tomatoes: it covers about 40 percent of the August cut.

| **In order of giving way** | **August: full need** | **Cut**  | **Gallons saved** | **July: full need** | **Cut**  | **Gallons saved** |
|----------------------------|-----------------------|----------|-------------------|---------------------|----------|-------------------|
| **1. Flowers**             | **8,600**             | **100%** | **8,600**         | **8,600**           | **100%** | **8,600**         |
| **2. Sweet potatoes**      | **10,900**            | **52%**  | **5,600**         | **10,800**          | **40%**  | **4,300**         |
| 3\. Tomatoes               | 5,800                 | 0        | 0                 | 5,800               | 0        | 0                 |
| 4\. Peppers                | 8,600                 | 0        | 0                 | 8,500               | 0        | 0                 |
| Broccoli and kale          | 4,300                 | 0        | 0                 | 0                   | 0        | 0                 |
| Greens                     | 10,400                | 0        | 0                 | 10,300              | 0        | 0                 |
| Carrots                    | 6,500                 | 0        | 0                 | 5,500               | 0        | 0                 |
| Pack shed                  | 1,200                 | 0        | 0                 | 1,300               | 0        | 0                 |
| **Whole farm, one week**   | **56,300**            | **25%**  | **14,200**        | **50,800**          | **25%**  | **12,900**        |

- **Flowers: valve off for the week.** They will drop blooms and look rough by day five. Give them one full run at the end.

- **Sweet potatoes: 65 minutes a night in August, 80 in July** (from about 135). They should lose little growth in one week. But they are not as tough here as in deep ground, because their roots stop at 9 in. too. Do not turn them off.

- **If it lasts a second week,** keep those two cuts, give the flowers one 125-minute run, and take the difference from tomatoes (about 20 percent). Peppers go last of the fruiting crops, because short water brings back the blossom end rot.

#### 5. Will we meet the 35 percent?

No. The agreement counts city water used for growing and packing, so I take the leak out of the 2026 figure. That leaves 775,400 gallons to beat.

| **2027 forecast, gallons**           | **Average year** | **Dry year (2025)** | **2026 weather again** |
|--------------------------------------|------------------|---------------------|------------------------|
| Blocks, as tested today              | 742,100          | 850,400             | 775,500                |
| Nozzle swap in Block C               | –46,600          | –53,000             | –48,300                |
| Rain tank                            | –58,300          | –41,600             | –56,600                |
| Pack shed                            | 39,000           | 39,000              | 39,000                 |
| **City water, 2027**                 | **676,200**      | **794,800**         | **709,600**            |
| **Cut in growing and packing water** | **13%**          | **3% more**         | **8%**                 |
| Drop at the meter, leak fixed        | 22%              | 8%                  | 18%                    |

Thirty-five percent would mean 504,000 gallons. We would need to find another 172,000, more than the greens will use all season. Two things explain the gap. The tank is small next to what the beds use. And a better controller does not cut our total much: what it saves in spring, it gives back in July and August, when 2026 ran the crops short.

**My recommendation: ask for 10 percent of growing and packing use, in average weather.** That is 697,800 gallons. The plan meets it in six of the ten seasons, and it leaves about 3 percent for real-life slips. Without the tank the average-year cut falls to 5 percent, and without the nozzle swap to 7 percent.

#### What I assumed

- **Reference ET** is recalculated for grass from the SW3 readings. SW3's own ET column is for a tall crop and would overstate our crops by about 27 percent with the Kc values in our notes.

- **Tunnels** use full outdoor ET, as nobody has measured inside. They probably need less: in 2026 the tomatoes got 71 percent of this from late June to mid-September and the diary shows no complaint. If the tunnel outlets run, try 80 percent of the minutes. That would save about 15,000 gallons of city water.

- **Block C after the swap:** evenness of 0.75 and 12.9 gpm, assuming blue and black are half and half today. The March test will settle it.

- **Roots** use the full depth of mix and stop at the fabric. **Roof capture** is 95 percent after the first flush, on the plan footprint (8,160 sq ft).

- **Controller:** Kai should confirm it can skip small runs and switch to nightly in hot weeks. If not, the card works by hand and uses about the same water.

- **Pack shed** use stays as in 2026 and can run by day. The 10 pm to 6 am rule covers irrigation.

**Penrose Flats Farm Trust**

January \_\_\_\_, 2027

Andrea James, Program Officer  
Tidal Schuylkill Water Fund

**Grant agreement TSWF-25-031: 2027 water forecast (6.1) and request to revise the 35 percent (5.2)**

Dear Andrea,

We do not expect to reach 35 percent in 2027. We forecast a **13 percent** cut in the city water we use for growing and packing in an average season, and we ask the Fund to revise our figure to **10 percent**.

| **April 1 to October 31**                 | **Gallons** | **Against 2026 growing and packing** | **Against the whole 2026 meter** |
|-------------------------------------------|-------------|--------------------------------------|----------------------------------|
| 2026, city meter                          | 863,700     |                                      |                                  |
| of which a leak, to be fixed before April | 88,300      |                                      |                                  |
| of which growing and packing              | 775,400     |                                      |                                  |
| **2027 forecast, average season**         | **676,200** | **13% less**                         | **22% less**                     |
| 2027 forecast, dry season like 2025       | 794,800     | 3% more                              | 8% less                          |
| 2027 forecast, if 2026 weather repeats    | 709,600     | 8% less                              | 18% less                         |

**How we got there.** We kept a daily water account for each growing block: crop use goes out, rain and irrigation come in, and the bed holds only so much. Crop use comes from a nearby weather network station and published crop figures. We used our own tests of soil, bed depth, flow and evenness. We ran the 2027 crop plan through the weather of the last ten seasons. The average season is the mean of the ten, and the dry season is the one that needed the most water.

**What the project does.** The rain tank should replace about 58,000 gallons of city water in an average season and 42,000 in a dry one. It holds about 5,500 usable gallons and feeds only tomatoes and flowers, because the water is untreated. Matching the sprinkler nozzles in our salad block should save about 47,000 more. The controller mostly moves water to when crops need it.

**What is not the project.** The leak is not a saving, so we left it out of the 13 percent. About 33,000 gallons of the drop, 4 of the 13 points, comes from assuming average weather after a dry 2026. Also, in 2026 a dusty weather sensor and wrong settings left our crops short from late June to mid-September, and we lost some greens. We plan to give that water back, about 41,000 gallons over the season.

**Our request.** The 35 percent was set before we had meter data. Please revise it to **10 percent of growing and packing use, 697,800 gallons, in a season of average weather**. The plan meets that in six of the last ten seasons. In November we will report the meter reading, and run the same account on 2027 weather so you can see what the season itself did.

**What it depends on.** Three jobs must be finished before April: the leak repair, the new nozzles, and a backflow preventer between the tank and city water. If the tank cannot be used, we forecast 5 percent in an average season. Our meter readings, run logs, weather records and the workbook behind this page are open to you.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Danielle Day  
Director of Land and Water, Penrose Flats Farm Trust

## Shed\_Card\_2027\_11x17.pdf

[Open the file](output/Shed_Card_2027_11x17.pdf) · PDF, 36 KB

```
WATER MINUTES 2027
All irrigation between 10 pm and 6 am.
Minutes for each run. Gray = off.
NORMAL WEEK
HOT DRY WEEK
BLOCK
APR
MAY
JUN
JUL
AUG
SEP
OCT
JUN
JUL
AUG
TUNNELS tomatoes
70
90
85
90
80
110
115
120
115
A
spring carrots, to July 6
90
145
95
90
125
115
A
fall carrots, from July 20
130
135
135
95
80
90
B
peppers
80
115
85
80
120
90
85
115
110
C
salad greens
125
145
90
90
80
125
85
115
115
110
D
sweet potatoes
110
200
195
130
80
80
135
140
E
flowers, to Oct 1
75
120
200
205
180
125
80
130
130
125
F
garlic, to June 28
110
145
75
115
F
broccoli, kale, from July 28
110
115
120
90
40
75
EVERY NIGHT
EVERY OTHER NIGHT:  A, B, D one night.  C, E, F, tunnels the next.
EVERY BLOCK, EVERY NIGHT
RAIN AND SPECIAL WEEKS
Rain 1/4 in. or more: skip the next run
Rain 3/4 in. or more: skip the next two
Tunnels never skip.
HOT DRY WEEK: red numbers, if sign is up.
New carrots, first 2 weeks: every night,
45 minutes in April, 65 in July.
TANK: CHECK DAILY, APRIL 15 TO OCT 1
TUNNELS
FLOWERS (E)
38 in. or more
TANK
TANK
24 to 38 in.
CITY
TANK
Under 24 in.
CITY
CITY
All other blocks: CITY, always. A stays locked.
No TANK until Steven hangs the "TANK OK" tag.
NEVER
Never run irrigation after 6 am.
Never wash, spray or hand water
with tank water.
Never open the bypass valve.
Never run C with another block.
Others: two at a time, no more.
```
