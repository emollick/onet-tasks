# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DeckC\_memo.docx

[Open the file](output/DeckC_memo.docx) · Word document, 150 KB

**MEMORANDUM**

**To** Michelle Lucas, Director of Post-Closure Operations

**From** Survey and Remote Sensing

**Copy** Victoria Ferguson, Post-Closure Compliance Engineer

**Date** 31 July 2026

**Subject** Deck C settlement from the March and July 2026 flights (GEO-2287)

**The map is not ready to sign. Of the 38 stations, 29 are under the 1.00 ft action level and 9 cannot be called from the air.** Five of those nine are in the wet hollow in the middle of the deck, where a ground monument has already dropped 1.56 ft. At least one of them, C-18, is very likely over. All nine can be settled by ground survey before 30 September if the crew starts in August (section 5).

With the vegetation taken out, the ground is right to about 0.1 ft in every cover where it could be checked. But the routine accepts only 86 percent of the deck in March and 84 percent in July. RS-12 asks for 97. We held accuracy and gave up coverage.

#### 1. Which stations are over

| **Call**                    | **Stations**                                                               | **Basis**                                                                                             |
|-----------------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Over 1.00 ft                | None shown                                                                 | No station can be proved over from the flights alone                                                  |
| Not over (29)               | C-01, C-03 to C-15, C-22 to C-24, C-26 to C-32, C-35 to C-38 (28 stations) | Both flights. The largest is C-22 in July: 0.67 ft, and no more than 0.88 ft allowing for uncertainty |
|                             | C-34                                                                       | March only: 0.11 ft. July could not be corrected there (section 4)                                    |
| Cannot tell: wet hollow (5) | C-17, C-18, C-19, C-20, C-25                                               | Standing water in March, waist-high green growth in July                                              |
| Cannot tell: brush (4)      | C-02, C-16, C-21, C-33                                                     | The laser does not reach the ground through brush                                                     |

**“Cannot tell” does not mean “probably fine”.**

- **C-18** is 9 ft from monument SM-07, which was 1.56 ft down on 7 July. In March it was under water whose surface stood at 1483.22 ft, 1.00 ft below the station’s 2021 elevation. The ground is lower still by the depth of the water.

- **C-25**, 18 ft from SM-07, was under the same water. It has settled at least 0.77 ft, plus the depth of the water.

- **C-21** is 11 ft from SM-06, which was 0.65 ft down when last read in July 2024 and was losing 0.17 ft a year. At that rate it is close to 1.00 ft now.

**C-03 and C-11 show as risen, by 0.67 and 0.59 ft in July.** That is the soil lift placed in October 2024. RS-12 defines settlement as 2021 elevation minus current ground, so the results file shows them negative. Monument SM-04 was raised 0.92 ft with the same lift. Taking that off puts the settlement near 0.25 ft at C-03 and 0.33 ft at C-11. Please footnote both on the map.

(picture)

Deck C on 9 July 2026: station calls, and where the corrected ground was and was not accepted.

#### 2. How accurate the corrected ground is, and how we know

We compared it with ground survey that had no part in making the prediction: shots left out in blocks while the routine was fitted to the rest; shots from the other visit; and the settlement monuments, which the routine never uses to fit. The figures are the typical miss (RMSE) in feet, with the number of points in brackets.

| **Cover**                   | **March flight: left-out shots** | **March flight: July shots** | **March flight: monuments** | **July flight: left-out shots** | **July flight: March shots** | **July flight: monuments** |
|-----------------------------|----------------------------------|------------------------------|-----------------------------|---------------------------------|------------------------------|----------------------------|
| Pavement, gravel, bare soil | 0.05 (34)                        | 0.06 (33)                    | 0.01 (1)                    | 0.05 (33)                       | 0.04 (33)                    | 0.01 (1)                   |
| Grass                       | 0.10 (77)                        | 0.12 (47)                    | 0.07 (3)                    | 0.08 (52)                       | 0.06 (80)                    | 0.12 (3)                   |
| Turf                        | 0.04 (11)                        | 0.06 (7)                     | 0.03 (1)                    | 0.04 (7)                        | 0.06 (11)                    | 0.01 (1)                   |
| Ice plant                   | 0.08 (22)                        | 0.07 (9)                     | 0.00 (1)                    | 0.07 (9)                        | 0.06 (14)                    | 0.01 (1)                   |
| Brush                       | no survey                        | no survey                    | no survey                   | no survey                       | no survey                    | no survey                  |
| Wet hollow                  | no survey                        | no survey                    | SM-07, not accepted         | no survey                       | no survey                    | SM-07, not accepted        |

Two cautions. **Tall grass is the weakest part.** The crew worked the thinner stands, and about 8 percent of the accepted grass is taller than any they shot. The July surface sits 0.07 to 0.15 ft high at the three monuments in grass, so settlement there may be understated by about that much. No call changes. **These are not blind tests.** We saw these checks while developing the routine. The survey for the next flight will be the first clean test.

#### 3. RS-12 section 5, by flight

| **Requirement**                          | **18 March 2026**                                                                                                    | **9 July 2026**                                                                                                                                                                   |
|------------------------------------------|----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5.1 Pavement, gravel, bare soil: 0.10 ft | **Met.** 0.05 on 34 points                                                                                           | **Met.** 0.05 on 33 points                                                                                                                                                        |
| 5.2 Each vegetated cover: 0.20 ft        | **Met** in grass 0.10, turf 0.04, ice plant 0.08. **Not shown** in brush and wet hollow: no survey, no cell accepted | **Met** in grass 0.08, turf 0.04, ice plant 0.07 (west patch only). **Not shown** in brush, wet hollow and southeast ice plant                                                    |
| 5.3 Cells accepted: 97 percent           | **Not met: 86.2.** Lost to brush 9.5, wet hollow 1.9, high uncertainty 2.3                                           | **Not met: 84.2.** Lost to brush 8.9, wet hollow and southeast ice plant 4.7, high uncertainty 2.3                                                                                |

… (the rest is in the original file)

## DeckC\_results.csv

[Open the file](output/DeckC_results.csv) · CSV table, 3 KB

| station | flight\_date | corrected\_ground\_elev\_ft | correction\_removed\_ft | uncertainty\_95\_ft | accepted | settlement\_since\_2021\_ft | over\_1.00\_ft |
|---|---|---|---|---|---|---|---|
| C-01 | 2026-03-18 | 1487.66 | 0.25 | 0.14 | yes | 0.08 | no |
| C-02 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-03 | 2026-03-18 | 1485.47 | 1.38 | 0.30 | yes | -0.70 | no |
| C-04 | 2026-03-18 | 1485.49 | 0.14 | 0.10 | yes | 0.22 | no |
| C-05 | 2026-03-18 | 1485.56 | 1.10 | 0.25 | yes | 0.14 | no |
| C-06 | 2026-03-18 | 1485.68 | 0.14 | 0.10 | yes | 0.31 | no |
| C-07 | 2026-03-18 | 1486.19 | 1.04 | 0.24 | yes | 0.16 | no |
| C-08 | 2026-03-18 | 1487.29 | 0.25 | 0.14 | yes | 0.16 | no |
| C-09 | 2026-03-18 | 1487.53 | 0.25 | 0.14 | yes | 0.03 | no |
| C-10 | 2026-03-18 | 1482.70 | 0.15 | 0.10 | yes | 0.17 | no |
| C-11 | 2026-03-18 | 1484.85 | 0.65 | 0.21 | yes | -0.60 | no |
| C-12 | 2026-03-18 | 1484.52 | 1.02 | 0.24 | yes | 0.52 | no |
| C-13 | 2026-03-18 | 1485.22 | 1.28 | 0.29 | yes | 0.00 | no |
| C-14 | 2026-03-18 | 1486.25 | 1.08 | 0.26 | yes | -0.03 | no |
| C-15 | 2026-03-18 | 1485.82 | 0.80 | 0.22 | yes | 0.14 | no |
| C-16 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-17 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-18 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-19 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-20 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-21 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-22 | 2026-03-18 | 1482.48 | 1.24 | 0.28 | yes | 0.54 | no |
| C-23 | 2026-03-18 | 1482.45 | 0.67 | 0.22 | yes | 0.39 | no |
| C-24 | 2026-03-18 | 1483.23 | 0.06 | 0.09 | yes | 0.17 | no |
| C-25 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-26 | 2026-03-18 | 1484.73 | 0.61 | 0.21 | yes | 0.14 | no |
| C-27 | 2026-03-18 | 1472.59 | 0.65 | 0.14 | yes | 0.17 | no |
| C-28 | 2026-03-18 | 1470.32 | 0.66 | 0.14 | yes | 0.20 | no |
| C-29 | 2026-03-18 | 1476.98 | 0.66 | 0.14 | yes | 0.15 | no |
| C-30 | 2026-03-18 | 1451.19 | 0.71 | 0.22 | yes | 0.20 | no |
| C-31 | 2026-03-18 | 1454.76 | 1.04 | 0.27 | yes | 0.01 | no |
| C-32 | 2026-03-18 | 1464.02 | -0.01 | 0.09 | yes | 0.09 | no |
| C-33 | 2026-03-18 |   |   |   | no |   | cannot tell |
| C-34 | 2026-03-18 | 1453.64 | 0.75 | 0.14 | yes | 0.11 | no |
| C-35 | 2026-03-18 | 1465.53 | 0.00 | 0.09 | yes | 0.10 | no |
| C-36 | 2026-03-18 | 1440.53 | -0.04 | 0.10 | yes | 0.05 | no |
| C-37 | 2026-03-18 | 1445.11 | 1.60 | 0.37 | yes | -0.34 | no |
| C-38 | 2026-03-18 | 1443.28 | -0.04 | 0.10 | yes | 0.02 | no |
| C-01 | 2026-07-09 | 1487.65 | 0.04 | 0.13 | yes | 0.09 | no |
| C-02 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-03 | 2026-07-09 | 1485.44 | 0.78 | 0.19 | yes | -0.67 | no |
| C-04 | 2026-07-09 | 1485.42 | -0.06 | 0.16 | yes | 0.29 | no |
| C-05 | 2026-07-09 | 1485.47 | 0.50 | 0.17 | yes | 0.23 | no |
| C-06 | 2026-07-09 | 1485.62 | -0.07 | 0.10 | yes | 0.37 | no |
| C-07 | 2026-07-09 | 1486.21 | 0.45 | 0.16 | yes | 0.14 | no |
| C-08 | 2026-07-09 | 1487.27 | 0.04 | 0.13 | yes | 0.18 | no |
| C-09 | 2026-07-09 | 1487.49 | 0.04 | 0.13 | yes | 0.07 | no |
| C-10 | 2026-07-09 | 1482.67 | 0.07 | 0.16 | yes | 0.20 | no |
| C-11 | 2026-07-09 | 1484.84 | 0.31 | 0.13 | yes | -0.59 | no |
| C-12 | 2026-07-09 | 1484.58 | 0.54 | 0.15 | yes | 0.46 | no |
| C-13 | 2026-07-09 | 1484.98 | 0.82 | 0.20 | yes | 0.24 | no |
| C-14 | 2026-07-09 | 1486.12 | 0.64 | 0.16 | yes | 0.10 | no |
| C-15 | 2026-07-09 | 1485.80 | 0.45 | 0.14 | yes | 0.16 | no |
| C-16 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-17 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-18 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-19 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-20 | 2026-07-09 |   |   |   | no |   | cannot tell |
| C-21 | 2026-07-09 |   |   |   | no |   | cannot tell |

… (17 more rows in the original file)

## diagnostics/DeckC\_2026-03-18\_checkpoints.csv

[Open the file](output/diagnostics/DeckC_2026-03-18_checkpoints.csv) · CSV table, 20 KB

| point | easting\_ft | northing\_ft | surveyed\_elev\_ft | cover | test | corrected\_minus\_survey\_ft | u95\_ft | correction\_ft | in\_accepted\_cell |
|---|---|---|---|---|---|---|---|---|---|
| 1002 | 6468288.10 | 1903414.74 | 1440.864 | pavement | left-out block | 0.042 | 0.095 | -0.041 | yes |
| 1003 | 6468342.03 | 1903412.58 | 1441.317 | pavement | left-out block | 0.022 | 0.094 | -0.041 | yes |
| 1004 | 6468399.89 | 1903413.91 | 1441.643 | pavement | left-out block | -0.053 | 0.096 | -0.041 | yes |
| 1005 | 6468453.05 | 1903412.42 | 1441.806 | pavement | left-out block | -0.023 | 0.095 | -0.041 | yes |
| 1006 | 6468508.44 | 1903416.88 | 1442.214 | pavement | left-out block | -0.036 | 0.094 | -0.041 | yes |
| 1007 | 6468563.70 | 1903412.74 | 1442.547 | pavement | left-out block | 0.005 | 0.095 | -0.041 | yes |
| 1008 | 6468621.60 | 1903414.22 | 1442.809 | pavement | left-out block | -0.086 | 0.095 | -0.041 | yes |
| 1009 | 6468674.36 | 1903412.01 | 1443.019 | pavement | left-out block | -0.046 | 0.095 | -0.041 | yes |
| 1010 | 6468732.90 | 1903414.10 | 1443.426 | pavement | left-out block | -0.070 | 0.095 | -0.041 | yes |
| 1011 | 6468256.82 | 1903504.67 | 1462.622 | gravel | left-out block | -0.050 | 0.093 | -0.012 | yes |
| 1012 | 6468313.28 | 1903502.79 | 1462.998 | gravel | left-out block | -0.054 | 0.093 | -0.001 | yes |
| 1013 | 6468371.20 | 1903506.84 | 1463.275 | gravel | left-out block | 0.041 | 0.093 | -0.012 | yes |
| 1014 | 6468426.26 | 1903507.46 | 1463.710 | gravel | left-out block | -0.022 | 0.096 | 0.009 | yes |
| 1015 | 6468480.54 | 1903506.06 | 1463.985 | gravel | left-out block | 0.004 | 0.093 | -0.008 | yes |
| 1016 | 6468538.63 | 1903503.27 | 1464.256 | gravel | left-out block | -0.040 | 0.093 | 0.007 | yes |
| 1017 | 6468595.37 | 1903508.84 | 1464.614 | gravel | left-out block | -0.008 | 0.093 | -0.007 | yes |
| 1018 | 6468648.17 | 1903506.88 | 1464.843 | gravel | left-out block | 0.018 | 0.093 | -0.011 | yes |
| 1019 | 6468705.55 | 1903507.15 | 1465.201 | gravel | left-out block | -0.017 | 0.100 | 0.005 | yes |
| 1020 | 6468759.24 | 1903503.92 | 1465.494 | gravel | left-out block | 0.005 | 0.093 | -0.007 | yes |
| 1021 | 6468500.17 | 1903603.47 | 1482.947 | gravel | left-out block | -0.017 | 0.093 | 0.007 | yes |
| 1022 | 6468498.04 | 1903632.66 | 1483.342 | gravel | left-out block | -0.017 | 0.095 | 0.049 | yes |
| 1023 | 6468501.58 | 1903661.62 | 1483.671 | gravel | left-out block | 0.064 | 0.093 | 0.099 | yes |
| 1024 | 6468500.01 | 1903687.18 | 1484.009 | gravel | left-out block | 0.009 | 0.093 | 0.095 | yes |
| 1025 | 6468503.09 | 1903715.99 | 1484.431 | gravel | left-out block | -0.026 | 0.093 | 0.094 | yes |
| 1026 | 6468498.88 | 1903739.56 | 1484.674 | gravel | left-out block | 0.084 | 0.093 | 0.093 | yes |
| 1027 | 6468496.65 | 1903770.44 | 1485.196 | gravel | left-out block | 0.027 | 0.093 | 0.089 | yes |
| 1028 | 6468498.80 | 1903797.74 | 1485.719 | gravel | left-out block | 0.043 | 0.104 | 0.140 | yes |
| 1029 | 6468500.65 | 1903826.93 | 1486.225 | gravel | left-out block | 0.123 | 0.097 | 0.140 | yes |
| 1030 | 6468646.30 | 1903792.75 | 1486.861 | turf | left-out block | -0.042 | 0.140 | 0.246 | yes |
| 1031 | 6468661.99 | 1903798.05 | 1486.969 | turf | left-out block | 0.041 | 0.140 | 0.246 | yes |
| 1032 | 6468674.02 | 1903801.73 | 1487.176 | turf | left-out block | -0.030 | 0.140 | 0.246 | yes |
| 1033 | 6468687.63 | 1903804.37 | 1487.317 | turf | left-out block | -0.045 | 0.140 | 0.246 | yes |
| 1034 | 6468699.25 | 1903805.77 | 1487.313 | turf | left-out block | 0.013 | 0.140 | 0.246 | yes |
| 1035 | 6468717.18 | 1903813.24 | 1487.485 | turf | left-out block | 0.010 | 0.140 | 0.246 | yes |
| 1036 | 6468730.93 | 1903817.06 | 1487.583 | turf | left-out block | -0.026 | 0.140 | 0.246 | yes |
| 1037 | 6468741.91 | 1903821.36 | 1487.630 | turf | left-out block | 0.025 | 0.140 | 0.246 | yes |
| 1038 | 6468756.47 | 1903826.46 | 1487.645 | turf | left-out block | 0.100 | 0.140 | 0.246 | yes |
| 1039 | 6468770.37 | 1903831.20 | 1487.909 | turf | left-out block | -0.014 | 0.140 | 0.246 | yes |
| 1040 | 6468784.87 | 1903836.06 | 1488.040 | turf | left-out block | -0.005 | 0.140 | 0.246 | yes |
| 1041 | 6468233.79 | 1903549.45 | 1474.396 | grass | left-out block | -0.202 | 0.191 | 0.443 | yes |
| 1042 | 6468245.74 | 1903545.01 | 1472.886 | ice plant | left-out block | -0.067 | 0.140 | 0.655 | yes |
| 1043 | 6468264.32 | 1903545.99 | 1473.248 | ice plant | left-out block | 0.023 | 0.140 | 0.656 | yes |
| 1044 | 6468277.52 | 1903546.22 | 1473.500 | ice plant | left-out block | -0.119 | 0.140 | 0.651 | yes |
| 1045 | 6468294.43 | 1903547.63 | 1474.039 | ice plant | left-out block | -0.106 | 0.140 | 0.655 | yes |
| 1046 | 6468313.58 | 1903542.55 | 1472.473 | ice plant | left-out block | -0.087 | 0.140 | 0.655 | yes |
| 1047 | 6468325.88 | 1903541.76 | 1472.203 | ice plant | left-out block | -0.016 | 0.140 | 0.652 | yes |
| 1048 | 6468344.71 | 1903538.32 | 1471.121 | ice plant | left-out block | -0.062 | 0.140 | 0.646 | yes |
| 1049 | 6468362.09 | 1903538.50 | 1471.179 | ice plant | left-out block | 0.058 | 0.140 | 0.641 | yes |
| 1050 | 6468375.41 | 1903535.97 | 1470.475 | ice plant | left-out block | 0.011 | 0.140 | 0.652 | yes |
| 1051 | 6468390.39 | 1903535.46 | 1470.327 | ice plant | left-out block | 0.109 | 0.140 | 0.659 | yes |
| 1052 | 6468405.73 | 1903532.59 | 1469.530 | ice plant | left-out block | 0.051 | 0.140 | 0.657 | yes |
| 1053 | 6468424.37 | 1903532.60 | 1469.710 | ice plant | left-out block | 0.046 | 0.140 | 0.648 | yes |
| 1054 | 6468440.66 | 1903532.21 | 1469.687 | ice plant | left-out block | 0.102 | 0.140 | 0.658 | yes |
| 1055 | 6468450.83 | 1903527.96 | 1468.379 | ice plant | left-out block | 0.055 | 0.140 | 0.651 | yes |
| 1056 | 6468268.16 | 1903811.78 | 1484.664 | grass | left-out block | 0.147 | 0.281 | 1.312 | yes |
| 1057 | 6468278.58 | 1903805.13 | 1484.691 | grass | left-out block | -0.065 | 0.253 | 1.124 | yes |
| 1058 | 6468287.62 | 1903802.27 | 1484.897 | grass | left-out block | -0.158 | 0.237 | 0.986 | yes |
| 1059 | 6468298.86 | 1903795.58 | 1485.446 | grass | left-out block | -0.197 | 0.224 | 0.869 | yes |
| 1060 | 6468312.01 | 1903791.98 | 1485.522 | grass | left-out block | -0.268 | 0.217 | 0.825 | yes |

… (188 more rows in the original file)

## diagnostics/DeckC\_2026-03-18\_cover.asc

[Open the file](output/diagnostics/DeckC_2026-03-18_cover.asc) · ASC file, 21 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 8 8 8 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 8 8 8 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 8 4 4 4 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 8 8 8 8 4 4 8 8 8 4 4 4 4 8 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 8 8 8 4 4 4 8 8 8 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 8 8 8 4 4 4 4 8 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 4 4 4 4 4 4 4 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 8 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 8 8 8 8 4 4 4 4 4 4 4 4

… (the rest is in the original file)
```

## diagnostics/DeckC\_2026-03-18\_cover.prj

[Open the file](output/diagnostics/DeckC_2026-03-18_cover.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## diagnostics/DeckC\_2026-03-18\_run\_report.txt

[Open the file](output/diagnostics/DeckC_2026-03-18_run_report.txt) · text, 8 KB

```
DECKGROUND RUN REPORT, flight of 2026-03-18
  177,014 points, flight lines [1, 2, 3]

SURVEY DATA
  session 2026-03-17 M1: 76 shots, 2 control checks, mean miss +0.000 ft. Used as observed.
  session 2026-03-18 M2: 75 shots, 2 control checks, mean miss -0.000 ft. Used as observed.
  session 2026-07-08 J1: 43 shots, 2 control checks, mean miss -0.000 ft. Used as observed.
  session 2026-07-08 J2: 61 shots. Control missed by +0.143 ft; 7 hard-surface shots show +0.128 (early +0.161, late +0.103). Steady shift, so 0.133 ft SUBTRACTED from every shot in it.
  147 shots within 14 days of the flight build the correction; 101 from other dates only check it
  SM-06: no reading near 2026-03-18, not used (last read 2024-07-07)
  7 monuments have a reading for this date. All are held back as checks.

COVER
  bare soil and grass: shots cover greenness (NDVI) 0.174 to 0.808; 0.6% of the grid looks like it but is outside that range
  turf: shots cover greenness (NDVI) 0.834 to 0.839; 0.0% of the grid looks like it but is outside that range
  ice plant: shots cover greenness (NDVI) 0.532 to 0.545; 0.9% of the grid looks like it but is outside that range
  turf patch 1: 11,792 sq ft, 11 shots
  ice plant patch 1: 4,396 sq ft, 8 shots
  ice plant patch 2: 10,484 sq ft, 14 shots
  pavement           5.42% of cells
  gravel             8.01% of cells
  bare soil         12.36% of cells
  grass             54.09% of cells
  turf               4.35% of cells
  ice plant          5.38% of cells
  wet growth         0.00% of cells
  brush              8.55% of cells
  open water         0.58% of cells
  unsurveyed cover   1.26% of cells

FIT (one least-squares adjustment)
  shot 1143 falls in brush: not used
  line 1 offset               -0.041  (95% +/- 0.016)
  line 2 offset               +0.049  (95% +/- 0.016)
  line 3 offset               +0.140  (95% +/- 0.017)
  b1 spread                   +4.536  (95% +/- 0.586)
  b2 greenness                +0.464  (95% +/- 0.119)
  depth turf patch 1          +0.106  (95% +/- 0.035)
  depth ice plant patch 1     +0.791  (95% +/- 0.039)
  depth ice plant patch 2     +0.651  (95% +/- 0.031)
  146 ground shots and 617 line-overlap comparisons. Tallest surveyed stand has lidar spread 0.23 ft.

ACCURACY in accepted cells, corrected ground minus survey, ft. No point here was used in the fit that predicted it.
  cover       test               points   RMSE   mean  worst  inside 95% band
  pavement    left-out block          9  0.049 -0.027  -0.09            100%
  pavement    other-date shot         7  0.052 -0.009  -0.09            100%
  gravel      left-out block         19  0.046 +0.009  +0.12             95%
  gravel      other-date shot        22  0.068 +0.034  +0.18             82%
  bare soil   left-out block          6  0.047 +0.012  +0.08            100%
  bare soil   other-date shot         4  0.031 +0.003  -0.04            100%
  bare soil   monument                1  0.011 -0.011  -0.01            100%
  grass       left-out block         77  0.105 +0.012  -0.27             96%
  grass       other-date shot        47  0.116 +0.009  -0.26             94%
  grass       monument                3  0.068 +0.034  +0.11            100%
  turf        left-out block         11  0.041 +0.003  +0.10            100%
  turf        other-date shot         7  0.056 +0.038  +0.11            100%
  turf        monument                1  0.026 +0.026  +0.03            100%
  ice plant   left-out block         22  0.081 -0.003  -0.13            100%
  ice plant   other-date shot         9  0.072 +0.008  -0.12            100%
  ice plant   monument                1  0.003 -0.003  -0.00            100%

MONUMENTS on the flight date (all held back from the fit)
  SM-01  cap  1481.97  corrected ground minus cap -0.01 ft, in bare soil
  SM-02  cap  1487.17  corrected ground minus cap +0.03 ft, in turf
  SM-03  cap  1484.47  corrected ground minus cap +0.02 ft, in grass
  SM-04  cap  1485.24  corrected ground minus cap +0.11 ft, in grass
  SM-05  cap  1482.93  corrected ground minus cap -0.03 ft, in grass
  SM-07  cap  1482.88  cell not accepted: open water. Uncorrected lidar surface stands 0.44 ft above the cap
  SM-08  cap  1474.66  corrected ground minus cap -0.00 ft, in ice plant
  open water: lowest quarter of the returns lie near 1483.22 ft, taken as the water surface

RS-12 SECTION 5
  5.1 pavement, gravel, bare soil: MET, limit 0.10. left-out block 0.05 on 34; other-date shot 0.06 on 33; monument 0.01 on 1
  5.2 grass: MET, limit 0.20. left-out block 0.10 on 77; other-date shot 0.12 on 47; monument 0.07 on 3
  5.2 turf: MET, limit 0.20. left-out block 0.04 on 11; other-date shot 0.06 on 7; monument 0.03 on 1
  5.2 ice plant: MET, limit 0.20. left-out block 0.08 on 22; other-date shot 0.07 on 9; monument 0.00 on 1
  5.2 brush: NOT SHOWN, no survey in it. No cell accepted (1030 cells, 9.5% of the grid)
  5.2 unsurveyed cover: NOT SHOWN, no survey in it. No cell accepted (146 cells, 1.4% of the grid)
  5.2 open water: NOT SHOWN, no survey in it. No cell accepted (63 cells, 0.6% of the grid)
  5.3 accepted share: 86.2% of 10800 cells, limit 97%. NOT MET. Accuracy (5.1, 5.2) was held, not coverage.
       not accepted, brush: 1030 cells, 9.5%
       not accepted, open water: 63 cells, 0.6%
       not accepted, taller than any surveyed stand: 2 cells, 0.0%
       not accepted, uncertainty over limit: 247 cells, 2.3%
       not accepted, unsurveyed cover: 146 cells, 1.4%

STATIONS
  C-01  ground  1487.66  removed +0.25  +/-0.14  settlement +0.08  over: no
  C-02  no elevation                         NOT ACCEPTED (brush)
  C-03  ground  1485.47  removed +1.38  +/-0.30  settlement -0.70  over: no
  C-04  ground  1485.49  removed +0.14  +/-0.10  settlement +0.22  over: no
  C-05  ground  1485.56  removed +1.10  +/-0.25  settlement +0.14  over: no
  C-06  ground  1485.68  removed +0.14  +/-0.10  settlement +0.31  over: no
  C-07  ground  1486.19  removed +1.04  +/-0.24  settlement +0.16  over: no
  C-08  ground  1487.29  removed +0.25  +/-0.14  settlement +0.16  over: no
  C-09  ground  1487.53  removed +0.25  +/-0.14  settlement +0.03  over: no
  C-10  ground  1482.70  removed +0.15  +/-0.10  settlement +0.17  over: no
  C-11  ground  1484.85  removed +0.65  +/-0.21  settlement -0.60  over: no
  C-12  ground  1484.52  removed +1.02  +/-0.24  settlement +0.52  over: no
  C-13  ground  1485.22  removed +1.28  +/-0.29  settlement +0.00  over: no
  C-14  ground  1486.25  removed +1.08  +/-0.26  settlement -0.03  over: no
  C-15  ground  1485.82  removed +0.80  +/-0.22  settlement +0.14  over: no
  C-16  no elevation                         NOT ACCEPTED (brush)
  C-17  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-18  no elevation                         NOT ACCEPTED (open water)
  C-19  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-20  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-21  no elevation                         NOT ACCEPTED (brush)
  C-22  ground  1482.48  removed +1.24  +/-0.28  settlement +0.54  over: no
  C-23  ground  1482.45  removed +0.67  +/-0.22  settlement +0.39  over: no
  C-24  ground  1483.23  removed +0.06  +/-0.09  settlement +0.17  over: no
  C-25  no elevation                         NOT ACCEPTED (open water)
  C-26  ground  1484.73  removed +0.61  +/-0.21  settlement +0.14  over: no
  C-27  ground  1472.59  removed +0.65  +/-0.14  settlement +0.17  over: no
  C-28  ground  1470.32  removed +0.66  +/-0.14  settlement +0.20  over: no
  C-29  ground  1476.98  removed +0.66  +/-0.14  settlement +0.15  over: no
  C-30  ground  1451.19  removed +0.71  +/-0.22  settlement +0.20  over: no
  C-31  ground  1454.76  removed +1.04  +/-0.27  settlement +0.01  over: no
  C-32  ground  1464.02  removed -0.01  +/-0.09  settlement +0.09  over: no
  C-33  no elevation                         NOT ACCEPTED (brush)

… (the rest is in the original file)
```

## diagnostics/DeckC\_2026-07-09\_checkpoints.csv

[Open the file](output/diagnostics/DeckC_2026-07-09_checkpoints.csv) · CSV table, 20 KB

| point | easting\_ft | northing\_ft | surveyed\_elev\_ft | cover | test | corrected\_minus\_survey\_ft | u95\_ft | correction\_ft | in\_accepted\_cell |
|---|---|---|---|---|---|---|---|---|---|
| 2002 | 6468295.94 | 1903413.26 | 1440.983 | pavement | left-out block | -0.086 | 0.104 | 0.017 | yes |
| 2003 | 6468367.70 | 1903414.56 | 1441.510 | pavement | left-out block | 0.029 | 0.102 | 0.017 | yes |
| 2004 | 6468439.96 | 1903413.22 | 1441.661 | pavement | left-out block | 0.067 | 0.102 | 0.017 | yes |
| 2005 | 6468513.68 | 1903412.61 | 1442.160 | pavement | left-out block | -0.005 | 0.108 | 0.017 | yes |
| 2006 | 6468582.23 | 1903412.25 | 1442.624 | pavement | left-out block | -0.017 | 0.103 | 0.017 | yes |
| 2007 | 6468654.39 | 1903413.34 | 1442.933 | pavement | left-out block | -0.017 | 0.103 | 0.017 | yes |
| 2008 | 6468721.79 | 1903415.46 | 1443.325 | pavement | left-out block | -0.002 | 0.105 | 0.017 | yes |
| 2009 | 6468275.98 | 1903505.44 | 1462.711 | gravel | left-out block | -0.018 | 0.102 | 0.096 | yes |
| 2010 | 6468343.21 | 1903504.50 | 1463.141 | gravel | left-out block | -0.018 | 0.102 | 0.072 | yes |
| 2011 | 6468407.62 | 1903503.91 | 1463.548 | gravel | left-out block | -0.055 | 0.102 | 0.073 | yes |
| 2012 | 6468477.03 | 1903505.83 | 1463.862 | gravel | left-out block | 0.077 | 0.102 | 0.088 | yes |
| 2013 | 6468543.64 | 1903504.70 | 1464.247 | gravel | left-out block | -0.031 | 0.102 | 0.091 | yes |
| 2014 | 6468611.99 | 1903506.29 | 1464.634 | gravel | left-out block | 0.009 | 0.102 | 0.094 | yes |
| 2015 | 6468676.15 | 1903503.41 | 1465.065 | gravel | left-out block | -0.125 | 0.102 | 0.092 | yes |
| 2016 | 6468745.69 | 1903506.21 | 1465.414 | gravel | left-out block | 0.022 | 0.102 | 0.117 | yes |
| 2017 | 6468503.53 | 1903606.51 | 1482.907 | gravel | left-out block | 0.031 | 0.102 | 0.086 | yes |
| 2018 | 6468501.18 | 1903645.05 | 1483.367 | gravel | left-out block | 0.132 | 0.102 | 0.020 | yes |
| 2019 | 6468501.40 | 1903679.85 | 1483.900 | gravel | left-out block | 0.018 | 0.102 | 0.127 | yes |
| 2020 | 6468500.00 | 1903714.45 | 1484.318 | gravel | left-out block | 0.034 | 0.103 | 0.038 | yes |
| 2021 | 6468497.37 | 1903748.47 | 1484.802 | gravel | left-out block | 0.022 | 0.102 | 0.088 | yes |
| 2022 | 6468499.88 | 1903782.89 | 1485.463 | gravel | left-out block | -0.053 | 0.103 | -0.071 | yes |
| 2023 | 6468499.63 | 1903817.57 | 1485.994 | gravel | left-out block | 0.089 | 0.105 | -0.071 | yes |
| 2024 | 6468651.82 | 1903796.76 | 1486.891 | turf | left-out block | -0.005 | 0.126 | 0.040 | yes |
| 2025 | 6468673.08 | 1903799.91 | 1487.148 | turf | left-out block | -0.064 | 0.126 | 0.040 | yes |
| 2026 | 6468692.41 | 1903806.88 | 1487.279 | turf | left-out block | -0.012 | 0.126 | 0.040 | yes |
| 2027 | 6468713.87 | 1903810.77 | 1487.421 | turf | left-out block | -0.005 | 0.126 | 0.040 | yes |
| 2028 | 6468735.80 | 1903814.24 | 1487.546 | turf | left-out block | -0.027 | 0.126 | 0.040 | yes |
| 2029 | 6468756.91 | 1903821.23 | 1487.629 | turf | left-out block | 0.033 | 0.126 | 0.040 | yes |
| 2030 | 6468777.26 | 1903826.61 | 1487.772 | turf | left-out block | 0.058 | 0.127 | 0.040 | yes |
| 2031 | 6468543.49 | 1903607.95 | 1483.164 | bare soil | left-out block | 0.020 | 0.161 | 0.076 | yes |
| 2032 | 6468543.93 | 1903631.06 | 1483.425 | bare soil | left-out block | -0.025 | 0.161 | 0.157 | yes |
| 2033 | 6468543.61 | 1903655.96 | 1483.776 | bare soil | left-out block | -0.072 | 0.158 | 0.085 | yes |
| 2034 | 6468542.65 | 1903674.42 | 1483.985 | bare soil | left-out block | -0.012 | 0.158 | 0.088 | yes |
| 2035 | 6468280.79 | 1903807.72 | 1484.678 | grass | left-out block | -0.063 | 0.161 | 0.485 | yes |
| 2036 | 6468298.72 | 1903797.14 | 1485.393 | grass | left-out block | -0.031 | 0.140 | 0.322 | yes |
| 2037 | 6468316.28 | 1903791.58 | 1485.527 | grass | left-out block | -0.039 | 0.133 | 0.275 | yes |
| 2038 | 6468331.34 | 1903781.09 | 1485.407 | grass | left-out block | -0.015 | 0.154 | 0.457 | yes |
| 2039 | 6468384.81 | 1903759.65 | 1485.164 | grass | left-out block | 0.179 | 0.182 | 0.742 | yes |
| 2040 | 6468404.05 | 1903754.11 | 1484.410 | grass | left-out block | 0.004 | 0.168 | 0.668 | yes |
| 2041 | 6468454.28 | 1903734.73 | 1484.421 | grass | left-out block | -0.010 | 0.145 | 0.500 | yes |
| 2042 | 6468471.48 | 1903725.05 | 1484.379 | grass | left-out block | -0.013 | 0.164 | 0.652 | yes |
| 2044 | 6468545.15 | 1903803.58 | 1486.092 | grass | left-out block | -0.006 | 0.167 | 0.531 | yes |
| 2045 | 6468555.41 | 1903792.75 | 1485.957 | grass | left-out block | -0.035 | 0.145 | 0.367 | yes |
| 2046 | 6468562.83 | 1903786.04 | 1485.876 | grass | left-out block | -0.011 | 0.139 | 0.338 | yes |
| 2047 | 6468568.98 | 1903774.21 | 1485.710 | grass | left-out block | 0.072 | 0.143 | 0.408 | yes |
| 2048 | 6468577.50 | 1903764.53 | 1485.553 | grass | left-out block | 0.198 | 0.144 | 0.493 | yes |
| 2049 | 6468588.41 | 1903757.47 | 1485.604 | grass | left-out block | 0.023 | 0.133 | 0.401 | yes |
| 2050 | 6468591.47 | 1903746.17 | 1485.498 | grass | left-out block | 0.003 | 0.132 | 0.394 | yes |
| 2051 | 6468601.15 | 1903734.80 | 1485.396 | grass | left-out block | 0.044 | 0.120 | 0.276 | yes |
| 2052 | 6468609.26 | 1903724.20 | 1485.371 | grass | left-out block | -0.007 | 0.117 | 0.181 | yes |
| 2053 | 6468614.61 | 1903716.25 | 1485.192 | grass | left-out block | 0.043 | 0.120 | 0.263 | yes |
| 2054 | 6468667.17 | 1903707.28 | 1485.347 | grass | left-out block | 0.021 | 0.139 | 0.450 | yes |
| 2055 | 6468677.05 | 1903709.59 | 1485.407 | grass | left-out block | 0.022 | 0.144 | 0.509 | yes |
| 2056 | 6468690.87 | 1903711.87 | 1485.511 | grass | left-out block | 0.053 | 0.140 | 0.459 | yes |
| 2057 | 6468703.72 | 1903717.94 | 1485.698 | grass | left-out block | 0.083 | 0.138 | 0.441 | yes |
| 2058 | 6468713.49 | 1903722.42 | 1485.895 | grass | left-out block | 0.036 | 0.130 | 0.373 | yes |
| 2059 | 6468727.70 | 1903727.39 | 1486.123 | grass | left-out block | -0.040 | 0.122 | 0.241 | yes |
| 2060 | 6468735.69 | 1903733.46 | 1486.356 | grass | left-out block | -0.093 | 0.116 | 0.192 | yes |
| 2061 | 6468746.67 | 1903734.27 | 1486.358 | grass | left-out block | 0.004 | 0.119 | 0.156 | yes |

… (187 more rows in the original file)

## diagnostics/DeckC\_2026-07-09\_cover.asc

[Open the file](output/diagnostics/DeckC_2026-07-09_cover.asc) · ASC file, 22 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 4 8 8 8 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 8 8 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 8 4 4 4 8 8 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 8 8 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 8 8 8 4 4 4 4 8 8 4 4 4 4 4 4 4 3 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 8 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 8 8 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 8 8 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 3 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 4 4 3 3 3 3 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 8 8 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
3 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 8 4 4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 4 4 4 4 4 4 4 4 4 4 4 4 4 2 2 2 2 4 4 4 4 4 4 4 4 4 4 4 4 4 4 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 8 8 8 8 8 8 8 8 4 4 4 4 4 4 4 4

… (the rest is in the original file)
```

## diagnostics/DeckC\_2026-07-09\_cover.prj

[Open the file](output/diagnostics/DeckC_2026-07-09_cover.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## diagnostics/DeckC\_2026-07-09\_run\_report.txt

[Open the file](output/diagnostics/DeckC_2026-07-09_run_report.txt) · text, 8 KB

```
DECKGROUND RUN REPORT, flight of 2026-07-09
  177,811 points, flight lines [1, 2, 3]

SURVEY DATA
  session 2026-03-17 M1: 76 shots, 2 control checks, mean miss +0.000 ft. Used as observed.
  session 2026-03-18 M2: 75 shots, 2 control checks, mean miss -0.000 ft. Used as observed.
  session 2026-07-08 J1: 43 shots, 2 control checks, mean miss -0.000 ft. Used as observed.
  session 2026-07-08 J2: 61 shots. Control missed by +0.143 ft; 7 hard-surface shots show +0.119 (early +0.159, late +0.090). Steady shift, so 0.130 ft SUBTRACTED from every shot in it.
  101 shots within 14 days of the flight build the correction; 147 from other dates only check it
  SM-06: no reading near 2026-07-09, not used (last read 2024-07-07)
  7 monuments have a reading for this date. All are held back as checks.

COVER
  bare soil: only 4 shots this flight. Used with the grass shots; its accuracy figure rests on few points
  bare soil and grass: shots cover greenness (NDVI) 0.169 to 0.259; 1.3% of the grid looks like it but is outside that range
  turf: shots cover greenness (NDVI) 0.833 to 0.839; 2.0% of the grid looks like it but is outside that range
  ice plant: shots cover greenness (NDVI) 0.539 to 0.545; 0.9% of the grid looks like it but is outside that range
  turf patch 1: 11,896 sq ft, 7 shots
  ice plant patch 1: 4,796 sq ft, 0 shots. NOT CORRECTED: needs 5 shots of its own, the lidar cannot see its depth
  ice plant patch 2: 11,336 sq ft, 9 shots
  pavement           5.52% of cells
  gravel             7.97% of cells
  bare soil         13.03% of cells
  grass             52.63% of cells
  turf               4.41% of cells
  ice plant          4.24% of cells
  wet growth         0.00% of cells
  brush              7.97% of cells
  open water         0.00% of cells
  unsurveyed cover   4.23% of cells

FIT (one least-squares adjustment)
  line 1 offset               +0.017  (95% +/- 0.018)
  line 2 offset               +0.168  (95% +/- 0.018)
  line 3 offset               -0.071  (95% +/- 0.019)
  b1 spread                   +2.701  (95% +/- 0.460)
  b2 greenness                +1.561  (95% +/- 0.984)
  depth turf patch 1          +0.110  (95% +/- 0.045)
  depth ice plant patch 2     +0.632  (95% +/- 0.040)
  101 ground shots and 577 line-overlap comparisons. Tallest surveyed stand has lidar spread 0.24 ft.

ACCURACY in accepted cells, corrected ground minus survey, ft. No point here was used in the fit that predicted it.
  cover       test               points   RMSE   mean  worst  inside 95% band
  pavement    left-out block          7  0.044 -0.005  -0.09            100%
  pavement    other-date shot         9  0.025 -0.016  -0.04            100%
  gravel      left-out block         22  0.053 +0.006  +0.13             91%
  gravel      other-date shot        19  0.046 -0.023  -0.08            100%
  bare soil   left-out block          4  0.040 -0.022  -0.07            100%
  bare soil   other-date shot         5  0.057 -0.039  -0.09            100%
  bare soil   monument                1  0.009 -0.009  -0.01            100%
  grass       left-out block         52  0.077 -0.002  -0.25             94%
  grass       other-date shot        80  0.064 -0.003  -0.19             99%
  grass       monument                3  0.122 +0.117  +0.15            100%
  turf        left-out block          7  0.037 -0.003  -0.06            100%
  turf        other-date shot        11  0.057 -0.032  -0.09            100%
  turf        monument                1  0.011 +0.011  +0.01            100%
  ice plant   left-out block          9  0.075 -0.002  -0.14             89%
  ice plant   other-date shot        14  0.056 -0.007  -0.10            100%
  ice plant   monument                1  0.008 -0.008  -0.01            100%

MONUMENTS on the flight date (all held back from the fit)
  SM-01  cap  1481.96  corrected ground minus cap -0.01 ft, in bare soil
  SM-02  cap  1487.17  corrected ground minus cap +0.01 ft, in turf
  SM-03  cap  1484.44  corrected ground minus cap +0.15 ft, in grass
  SM-04  cap  1485.23  corrected ground minus cap +0.13 ft, in grass
  SM-05  cap  1482.92  corrected ground minus cap +0.07 ft, in grass
  SM-07  cap  1482.72  cell not accepted: unsurveyed cover. Uncorrected lidar surface stands 1.59 ft above the cap
  SM-08  cap  1474.65  corrected ground minus cap -0.01 ft, in ice plant

RS-12 SECTION 5
  5.1 pavement, gravel, bare soil: MET, limit 0.10. left-out block 0.05 on 33; other-date shot 0.04 on 33; monument 0.01 on 1
  5.2 grass: MET, limit 0.20. left-out block 0.08 on 52; other-date shot 0.06 on 80; monument 0.12 on 3
  5.2 turf: MET, limit 0.20. left-out block 0.04 on 7; other-date shot 0.06 on 11; monument 0.01 on 1
  5.2 ice plant: MET, limit 0.20. left-out block 0.07 on 9; other-date shot 0.06 on 14; monument 0.01 on 1
  5.2 brush: NOT SHOWN, no survey in it. No cell accepted (958 cells, 8.9% of the grid)
  5.2 unsurveyed cover: NOT SHOWN, no survey in it. No cell accepted (503 cells, 4.7% of the grid)
  5.3 accepted share: 84.2% of 10800 cells, limit 97%. NOT MET. Accuracy (5.1, 5.2) was held, not coverage.
       not accepted, brush: 958 cells, 8.9%
       not accepted, taller than any surveyed stand: 8 cells, 0.1%
       not accepted, uncertainty over limit: 239 cells, 2.2%
       not accepted, unsurveyed cover: 503 cells, 4.7%
  5.4 change since 2026-03-18 (3.7 months), cells accepted in both, comparison only:
      pavement            +0.002 ft, 483 cells. MET
      gravel              -0.028 ft, 826 cells. MET
      bare soil (both)    -0.043 ft, 1158 cells. MET
      grass (either date) -0.014 ft, 5474 cells. MET
      turf                -0.034 ft, 470 cells. MET
      ice plant           -0.010 ft, 406 cells. MET

STATIONS
  C-01  ground  1487.65  removed +0.04  +/-0.13  settlement +0.09  over: no
  C-02  no elevation                         NOT ACCEPTED (brush)
  C-03  ground  1485.44  removed +0.78  +/-0.19  settlement -0.67  over: no
  C-04  ground  1485.42  removed -0.06  +/-0.16  settlement +0.29  over: no
  C-05  ground  1485.47  removed +0.50  +/-0.17  settlement +0.23  over: no
  C-06  ground  1485.62  removed -0.07  +/-0.10  settlement +0.37  over: no
  C-07  ground  1486.21  removed +0.45  +/-0.16  settlement +0.14  over: no
  C-08  ground  1487.27  removed +0.04  +/-0.13  settlement +0.18  over: no
  C-09  ground  1487.49  removed +0.04  +/-0.13  settlement +0.07  over: no
  C-10  ground  1482.67  removed +0.07  +/-0.16  settlement +0.20  over: no
  C-11  ground  1484.84  removed +0.31  +/-0.13  settlement -0.59  over: no
  C-12  ground  1484.58  removed +0.54  +/-0.15  settlement +0.46  over: no
  C-13  ground  1484.98  removed +0.82  +/-0.20  settlement +0.24  over: no
  C-14  ground  1486.12  removed +0.64  +/-0.16  settlement +0.10  over: no
  C-15  ground  1485.80  removed +0.45  +/-0.14  settlement +0.16  over: no
  C-16  no elevation                         NOT ACCEPTED (brush)
  C-17  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-18  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-19  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-20  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-21  no elevation                         NOT ACCEPTED (brush)
  C-22  ground  1482.35  removed +0.86  +/-0.18  settlement +0.67  over: no
  C-23  ground  1482.47  removed +0.44  +/-0.13  settlement +0.37  over: no
  C-24  ground  1483.19  removed +0.18  +/-0.16  settlement +0.21  over: no
  C-25  no elevation                         NOT ACCEPTED (unsurveyed cover)
  C-26  ground  1484.74  removed +0.39  +/-0.13  settlement +0.13  over: no
  C-27  ground  1472.58  removed +0.73  +/-0.12  settlement +0.18  over: no
  C-28  ground  1470.32  removed +0.72  +/-0.12  settlement +0.20  over: no
  C-29  ground  1476.97  removed +0.73  +/-0.12  settlement +0.16  over: no
  C-30  ground  1451.29  removed +0.41  +/-0.14  settlement +0.10  over: no

… (the rest is in the original file)
```

## grids/DeckC\_2026-03-18\_correction.asc

[Open the file](output/grids/DeckC_2026-03-18_correction.asc) · ASC file, 64 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
1.394 1.388 1.373 1.397 1.450 1.466 1.423 1.387 1.349 1.273 1.228 1.224 1.209 1.171 1.126 1.070 0.993 0.895 0.753 0.627 0.586 0.598 0.674 0.790 0.844 0.901 0.938 0.958 0.982 1.005 1.014 1.022 1.028 1.014 0.946 0.874 0.851 0.824 0.719 0.636 0.507 0.452 0.895 0.985 1.242 1.339 1.338 1.288 1.294 1.284 1.266 1.216 1.091 1.000 1.014 1.019 1.017 1.056 0.892 0.140 0.140 0.140 1.288 1.297 1.328 1.355 1.408 1.444 1.424 1.371 1.273 1.174 1.100 1.056 1.006 0.967 0.958 0.945 0.990 1.082 1.147 1.202 1.248 1.264 1.171 1.087 0.537 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
1.388 1.380 1.355 1.368 1.419 1.449 1.427 1.407 1.379 1.318 1.279 1.277 1.254 1.197 1.131 1.077 0.999 0.908 0.698 0.544 0.496 0.502 0.618 0.776 0.875 0.950 0.985 1.015 1.032 1.041 1.032 1.022 1.020 1.015 0.920 0.844 0.771 0.729 0.795 -9999 -9999 1.214 1.299 1.378 1.420 1.440 1.444 1.384 1.334 1.282 1.255 1.215 1.105 1.021 1.004 0.996 1.000 1.028 0.140 0.140 0.140 0.140 1.342 1.329 1.374 1.414 1.467 1.496 1.460 1.411 1.283 1.178 1.103 1.069 1.025 1.007 0.999 0.995 1.039 1.104 1.160 1.218 1.274 1.304 1.222 0.982 0.364 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
1.386 1.381 1.353 1.344 1.394 1.442 1.450 1.448 1.421 1.381 1.332 1.310 1.274 1.206 1.125 1.056 0.988 0.859 0.618 0.466 0.443 0.464 0.563 0.776 0.913 1.013 1.056 1.088 1.108 1.102 1.076 1.029 0.815 0.568 0.316 0.254 0.161 0.183 0.318 -9999 -9999 -9999 1.324 1.425 1.460 1.481 1.464 1.430 1.354 1.277 1.229 -9999 -9999 -9999 0.994 0.978 0.977 0.996 0.140 0.140 0.140 0.140 1.409 1.409 1.442 1.466 1.510 1.536 1.486 1.431 1.310 1.206 1.140 1.096 1.052 1.040 1.032 1.034 1.087 1.148 1.209 1.264 1.309 1.324 1.275 0.958 0.354 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
1.353 1.347 1.349 1.354 1.391 1.442 1.490 1.505 1.505 1.478 1.431 1.363 1.301 1.222 1.124 1.033 0.948 0.791 0.524 0.434 0.428 0.440 0.541 0.816 0.975 1.051 1.112 1.147 1.160 1.151 1.112 0.657 0.214 0.141 0.132 0.128 0.137 0.127 0.131 -9999 -9999 -9999 1.377 1.494 1.513 1.521 1.507 1.478 1.369 1.284 1.239 -9999 -9999 -9999 -9999 0.968 0.963 0.967 0.140 0.140 0.140 0.140 1.488 1.532 1.557 1.568 1.580 1.579 1.513 1.452 1.342 1.242 1.189 1.149 1.089 1.062 1.055 1.059 1.114 1.183 1.255 1.312 1.347 1.361 1.315 1.130 0.477 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
1.286 1.301 1.316 1.334 1.371 1.441 1.512 1.571 1.594 1.600 1.557 1.479 1.344 1.242 1.136 1.029 0.927 0.719 0.482 0.421 0.413 0.417 0.503 0.864 1.033 1.108 1.160 1.210 1.224 1.220 0.768 0.167 0.143 0.129 0.127 0.129 0.132 0.127 0.129 0.132 0.157 0.182 1.361 1.581 1.602 1.606 1.579 1.518 1.389 1.294 1.243 -9999 -9999 -9999 0.966 0.917 0.912 0.935 0.140 0.140 0.140 0.140 1.569 1.607 1.615 1.629 1.634 1.598 1.520 1.460 1.354 1.259 1.219 1.182 1.126 1.107 1.104 1.107 1.148 1.208 1.283 1.350 1.378 1.392 1.351 1.165 0.487 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
1.050 1.287 1.301 1.319 1.356 1.445 1.538 1.611 1.643 1.660 1.592 1.506 1.389 1.286 1.167 1.065 0.950 0.743 0.489 0.420 0.410 0.414 0.597 0.977 1.104 1.167 1.236 1.279 1.288 1.274 0.260 0.133 0.120 0.122 0.121 0.126 0.134 0.136 0.138 0.144 0.156 0.157 0.491 1.550 1.660 1.661 1.639 1.570 -9999 1.307 1.196 1.146 -9999 -9999 0.811 0.670 0.667 0.704 0.140 0.140 0.140 0.140 1.601 1.641 1.629 1.623 1.600 1.544 1.451 1.396 1.331 1.263 1.231 1.200 1.151 1.126 1.108 1.109 1.150 1.217 1.288 1.349 1.377 1.379 1.314 1.129 0.422 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
0.183 0.797 1.284 1.335 -9999 -9999 1.582 1.645 1.672 1.685 1.614 1.507 1.389 1.304 1.195 1.082 0.970 0.808 0.519 0.432 0.423 0.426 0.643 1.026 1.157 1.217 1.288 1.345 1.356 1.326 0.222 0.126 0.124 0.120 0.122 0.127 0.133 0.134 0.134 0.144 0.147 -9999 -9999 -9999 -9999 1.653 1.621 -9999 -9999 -9999 1.141 1.075 1.007 0.870 -9999 0.454 0.453 0.470 0.140 0.140 0.140 0.140 1.592 1.642 1.616 1.586 1.546 1.471 1.370 1.310 1.282 1.241 1.208 -9999 -9999 -9999 -9999 1.074 1.121 1.193 1.276 1.326 1.357 1.373 1.290 1.082 0.362 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
0.160 0.164 0.868 -9999 -9999 -9999 1.542 1.630 1.646 1.655 1.607 1.510 1.396 1.328 1.222 1.101 0.970 0.871 0.620 0.456 0.426 0.435 0.599 1.034 1.212 1.251 1.324 1.365 1.348 1.320 0.592 0.134 0.133 0.130 0.133 0.138 0.142 0.138 0.136 0.143 -9999 -9999 -9999 -9999 1.684 1.630 1.585 -9999 -9999 -9999 1.118 1.057 0.979 0.778 0.475 0.440 0.442 0.435 0.140 0.140 0.140 0.140 1.550 1.582 1.540 1.498 1.452 1.381 1.277 1.230 1.199 1.164 1.141 -9999 -9999 -9999 -9999 1.009 1.065 1.115 1.194 1.263 1.313 1.347 1.268 1.168 0.411 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
0.153 0.150 0.200 -9999 -9999 1.350 1.470 1.545 1.573 1.602 1.585 1.536 1.412 1.341 1.239 1.124 1.017 0.950 0.769 0.519 0.451 0.453 0.610 1.033 1.208 1.276 1.355 1.388 1.339 1.278 1.259 0.115 0.134 0.142 0.144 0.155 0.160 0.146 0.138 0.150 -9999 -9999 -9999 -9999 1.585 1.614 1.563 1.523 -9999 1.227 1.113 1.023 0.948 0.649 0.446 0.436 0.437 0.434 0.140 0.140 0.140 0.140 1.453 1.451 1.406 1.382 1.343 1.283 1.177 1.137 1.088 1.062 1.051 -9999 -9999 -9999 0.964 0.962 0.997 1.004 1.095 1.166 1.240 1.295 1.245 1.086 0.555 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246
0.149 0.153 0.158 0.394 1.052 1.241 1.346 1.402 1.443 1.484 1.499 1.457 1.381 1.311 1.235 1.145 1.052 0.984 0.910 0.697 0.533 0.519 0.694 1.029 1.201 1.271 1.364 1.423 1.364 1.283 1.223 0.289 0.149 0.149 0.152 0.163 0.158 0.149 0.140 0.146 0.155 -9999 0.164 0.181 1.473 1.486 1.458 1.404 1.297 1.181 1.077 0.979 0.912 0.654 0.443 0.428 0.429 0.432 0.140 0.140 0.140 0.140 1.360 1.349 1.319 1.302 1.252 1.211 1.144 1.086 1.024 0.989 0.969 0.949 0.907 0.883 0.877 0.871 0.924 0.967 1.039 1.101 1.161 1.229 1.206 1.099 0.599 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246 0.246

… (the rest is in the original file)
```

## grids/DeckC\_2026-03-18\_correction.prj

[Open the file](output/grids/DeckC_2026-03-18_correction.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-03-18\_elevation.asc

[Open the file](output/grids/DeckC_2026-03-18_elevation.asc) · ASC file, 91 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
1484.884 1484.951 1485.020 1485.152 1485.123 1485.011 1485.081 1485.212 1485.142 1485.058 1484.951 1484.930 1484.986 1485.136 1485.172 1485.171 1485.241 1485.225 1485.250 1485.264 1485.344 1485.337 1485.301 1485.366 1485.484 1485.624 1485.767 1485.872 1485.904 1485.891 1485.871 1485.835 1485.900 1485.974 1485.981 1485.918 1485.874 1485.799 1485.836 1485.845 1485.993 1486.027 1485.729 1485.739 1485.651 1485.829 1485.987 1486.147 1486.318 1486.273 1486.262 1486.161 1486.176 1486.347 1486.413 1486.466 1486.628 1486.721 1485.956 1486.760 1486.774 1486.752 1486.731 1486.852 1486.834 1486.801 1486.766 1486.774 1486.742 1486.754 1486.877 1486.935 1486.971 1487.133 1487.161 1487.253 1487.309 1487.456 1487.452 1487.507 1487.540 1487.567 1487.609 1487.588 1487.740 1487.760 1487.425 1487.539 1487.561 1487.593 1487.628 1487.644 1487.690 1487.742 1487.755 1487.781 1487.788 1487.801 1487.822 1487.806 1487.828 1487.846 1487.843 1487.855 1487.842 1487.837 1487.848 1487.875 1487.874 1487.892 1487.938 1487.972 1488.014 1488.050 1488.089 1488.141 1488.191 1488.192 1488.250 1488.281
1484.943 1484.938 1484.992 1485.040 1485.096 1485.058 1485.103 1485.081 1485.149 1485.275 1485.247 1485.144 1485.152 1485.104 1485.145 1485.081 1485.061 1485.044 1485.143 1485.218 1485.250 1485.241 1485.273 1485.237 1485.391 1485.513 1485.600 1485.726 1485.836 1485.905 1485.795 1485.726 1485.615 1485.501 1485.481 1485.574 1485.579 1485.665 1485.594 -9999 -9999 1485.700 1485.781 1485.912 1486.164 1486.240 1486.200 1486.211 1486.200 1486.223 1486.180 1486.107 1486.215 1486.377 1486.354 1486.407 1486.513 1486.598 1486.645 1486.666 1486.700 1486.658 1486.595 1486.860 1486.866 1486.704 1486.603 1486.656 1486.665 1486.705 1486.833 1486.872 1486.934 1487.031 1487.011 1487.134 1487.176 1487.252 1487.319 1487.339 1487.394 1487.430 1487.479 1487.483 1487.591 1487.539 1487.315 1487.461 1487.499 1487.551 1487.560 1487.585 1487.659 1487.686 1487.690 1487.709 1487.722 1487.732 1487.768 1487.774 1487.793 1487.770 1487.801 1487.807 1487.785 1487.801 1487.796 1487.825 1487.852 1487.866 1487.883 1487.929 1487.970 1487.987 1488.023 1488.058 1488.111 1488.137 1488.160 1488.198
1484.765 1484.871 1484.964 1484.984 1485.034 1485.055 1485.179 1485.236 1485.406 1485.370 1485.373 1485.405 1485.269 1485.200 1485.065 1485.065 1484.965 1484.943 1485.107 1485.168 1485.171 1485.187 1485.226 1485.142 1485.236 1485.447 1485.629 1485.714 1485.786 1485.732 1485.595 1485.461 1485.394 1485.483 1485.531 1485.615 1485.702 1485.700 1485.799 -9999 -9999 -9999 1485.897 1486.214 1486.387 1486.310 1486.246 1486.142 1486.237 1486.278 1486.212 -9999 -9999 -9999 1486.301 1486.343 1486.413 1486.470 1486.525 1486.589 1486.534 1486.568 1486.519 1486.861 1486.770 1486.685 1486.719 1486.564 1486.654 1486.637 1486.733 1486.760 1486.901 1486.991 1487.061 1487.071 1487.110 1487.156 1487.152 1487.151 1487.207 1487.248 1487.366 1487.322 1487.483 1487.501 1487.362 1487.415 1487.439 1487.492 1487.536 1487.563 1487.602 1487.638 1487.655 1487.663 1487.683 1487.695 1487.723 1487.731 1487.750 1487.729 1487.758 1487.781 1487.760 1487.759 1487.768 1487.781 1487.783 1487.819 1487.824 1487.875 1487.927 1487.937 1487.972 1488.007 1488.032 1488.079 1488.121 1488.133
1484.805 1484.878 1484.986 1485.015 1485.067 1485.095 1485.164 1485.241 1485.405 1485.455 1485.256 1485.345 1485.259 1485.186 1485.008 1484.939 1484.922 1484.941 1485.049 1485.105 1485.114 1485.101 1485.158 1485.034 1485.209 1485.482 1485.587 1485.666 1485.673 1485.536 1485.220 1485.270 1485.452 1485.537 1485.538 1485.662 1485.642 1485.690 1485.758 -9999 -9999 -9999 1485.707 1486.116 1486.355 1486.298 1486.163 1486.116 1486.201 1486.209 1486.183 -9999 -9999 -9999 -9999 1486.178 1486.206 1486.253 1486.448 1486.432 1486.446 1486.505 1486.473 1486.646 1486.730 1486.707 1486.646 1486.640 1486.586 1486.578 1486.643 1486.745 1486.822 1486.809 1486.939 1486.923 1486.956 1487.048 1486.994 1486.989 1487.077 1487.231 1487.272 1487.207 1487.436 1487.414 1487.282 1487.366 1487.391 1487.432 1487.482 1487.544 1487.548 1487.580 1487.600 1487.611 1487.625 1487.651 1487.658 1487.681 1487.690 1487.675 1487.711 1487.711 1487.722 1487.714 1487.708 1487.711 1487.727 1487.766 1487.783 1487.808 1487.831 1487.907 1487.903 1487.951 1487.971 1488.021 1488.065 1488.076
1484.761 1484.813 1484.877 1484.996 1485.121 1485.063 1485.115 1485.161 1485.310 1485.230 1485.178 1485.173 1485.252 1485.179 1484.990 1484.848 1484.847 1484.902 1484.972 1485.029 1485.035 1485.026 1485.098 1484.950 1485.096 1485.335 1485.523 1485.585 1485.611 1485.327 1485.125 1485.397 1485.409 1485.450 1485.532 1485.538 1485.559 1485.603 1485.656 1485.641 1485.671 1485.694 1485.260 1485.739 1486.156 1486.127 1486.109 1486.189 1486.203 1486.181 1486.082 -9999 -9999 -9999 1485.927 1485.978 1486.035 1486.094 1486.335 1486.323 1486.366 1486.396 1486.443 1486.491 1486.564 1486.605 1486.517 1486.500 1486.578 1486.496 1486.539 1486.659 1486.708 1486.673 1486.838 1486.905 1486.940 1486.915 1486.959 1486.971 1486.976 1487.063 1487.144 1487.141 1487.329 1487.367 1487.229 1487.295 1487.362 1487.394 1487.413 1487.456 1487.484 1487.499 1487.530 1487.559 1487.568 1487.589 1487.614 1487.627 1487.612 1487.617 1487.661 1487.646 1487.667 1487.681 1487.685 1487.686 1487.706 1487.716 1487.755 1487.746 1487.776 1487.814 1487.844 1487.894 1487.922 1487.959 1487.982 1488.022
1484.281 1484.535 1484.792 1484.854 1484.968 1484.903 1485.007 1485.076 1485.117 1485.123 1485.244 1485.261 1485.181 1484.976 1484.848 1484.738 1484.686 1484.774 1484.905 1484.981 1484.996 1484.995 1484.954 1484.788 1484.940 1485.238 1485.432 1485.561 1485.623 1484.984 1485.218 1485.344 1485.359 1485.399 1485.439 1485.452 1485.492 1485.529 1485.536 1485.534 1485.570 1485.611 1485.464 1485.115 1485.800 1485.967 1486.011 1485.981 -9999 1486.068 1486.011 1485.827 -9999 -9999 1485.928 1485.974 1486.013 1486.070 1486.145 1486.243 1486.223 1486.295 1486.159 1486.434 1486.584 1486.491 1486.576 1486.439 1486.548 1486.510 1486.470 1486.508 1486.496 1486.538 1486.685 1486.784 1486.904 1486.847 1486.897 1486.970 1486.970 1487.010 1487.152 1487.241 1487.277 1487.337 1487.201 1487.223 1487.281 1487.324 1487.361 1487.382 1487.423 1487.470 1487.504 1487.490 1487.508 1487.523 1487.556 1487.543 1487.558 1487.577 1487.588 1487.597 1487.599 1487.598 1487.587 1487.638 1487.660 1487.650 1487.678 1487.686 1487.727 1487.758 1487.779 1487.817 1487.846 1487.878 1487.915 1487.940
1484.477 1484.333 1484.329 1484.653 -9999 -9999 1484.828 1484.891 1485.047 1485.116 1485.084 1485.075 1485.108 1484.825 1484.810 1484.685 1484.673 1484.689 1484.858 1484.904 1484.906 1484.927 1484.770 1484.619 1484.835 1485.069 1485.279 1485.426 1485.549 1485.002 1485.134 1485.249 1485.295 1485.361 1485.359 1485.415 1485.400 1485.458 1485.516 1485.506 1485.556 -9999 -9999 -9999 -9999 1485.979 1485.908 -9999 -9999 -9999 1485.999 1485.891 1485.779 1485.650 -9999 1485.933 1485.977 1486.030 1486.068 1486.137 1486.170 1486.134 1485.885 1486.236 1486.533 1486.494 1486.443 1486.346 1486.469 1486.388 1486.213 1486.250 1486.417 -9999 -9999 -9999 -9999 1486.766 1486.788 1486.840 1486.880 1486.931 1487.009 1487.078 1487.244 1487.287 1487.102 1487.134 1487.203 1487.232 1487.283 1487.308 1487.366 1487.380 1487.416 1487.425 1487.438 1487.452 1487.462 1487.496 1487.492 1487.511 1487.534 1487.542 1487.538 1487.537 1487.571 1487.603 1487.623 1487.613 1487.639 1487.652 1487.700 1487.722 1487.728 1487.760 1487.773 1487.813 1487.843 1487.870

… (the rest is in the original file)
```

## grids/DeckC\_2026-03-18\_elevation.prj

[Open the file](output/grids/DeckC_2026-03-18_elevation.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-03-18\_status.asc

[Open the file](output/grids/DeckC_2026-03-18_status.asc) · ASC file, 21 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 0 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 0 0 0 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 0 0 0 0 0 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 0 1 0 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1

… (the rest is in the original file)
```

## grids/DeckC\_2026-03-18\_status.prj

[Open the file](output/grids/DeckC_2026-03-18_status.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-03-18\_uncertainty.asc

[Open the file](output/grids/DeckC_2026-03-18_uncertainty.asc) · ASC file, 63 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
0.367 0.310 0.302 0.304 0.314 0.318 0.310 0.303 0.296 0.283 0.276 0.278 0.276 0.267 0.260 0.251 0.243 0.233 0.220 0.212 0.204 0.205 0.214 0.220 0.224 0.229 0.233 0.235 0.238 0.241 0.244 0.248 0.250 0.250 0.241 0.231 0.230 0.229 0.227 0.235 0.230 0.247 0.339 0.308 0.340 0.315 0.312 0.296 0.289 0.295 0.284 0.276 0.255 0.241 0.243 0.244 0.246 0.259 0.613 0.107 0.094 0.114 0.300 0.294 0.295 0.299 0.310 0.318 0.315 0.304 0.286 0.268 0.257 0.248 0.241 0.235 0.234 0.233 0.240 0.255 0.266 0.278 0.295 0.289 0.273 0.262 0.142 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.143 0.140 0.140 0.143 0.140
0.314 0.304 0.296 0.297 0.305 0.312 0.305 0.302 0.297 0.288 0.281 0.281 0.278 0.268 0.257 0.249 0.241 0.233 0.213 0.198 0.193 0.194 0.206 0.218 0.226 0.233 0.237 0.240 0.243 0.245 0.245 0.246 0.249 0.264 0.268 0.278 0.259 0.229 0.260 -9999 -9999 0.284 0.321 0.305 0.309 0.313 0.311 0.301 0.290 0.280 0.276 0.270 0.254 0.241 0.238 0.239 0.243 0.264 0.105 0.094 0.094 0.114 0.318 0.295 0.300 0.305 0.317 0.323 0.316 0.305 0.283 0.265 0.253 0.247 0.242 0.238 0.237 0.237 0.244 0.254 0.264 0.273 0.284 0.290 0.277 0.239 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.304 0.297 0.294 0.299 0.312 0.317 0.309 0.304 0.300 0.294 0.285 0.281 0.276 0.265 0.254 0.244 0.238 0.227 0.203 0.190 0.189 0.190 0.200 0.219 0.228 0.238 0.244 0.248 0.252 0.252 0.250 0.320 0.269 0.220 0.117 0.107 0.103 0.100 0.187 -9999 -9999 -9999 0.295 0.307 0.310 0.314 0.311 0.304 0.290 0.276 0.268 -9999 -9999 -9999 0.236 0.235 0.237 0.245 0.111 0.096 0.106 0.122 0.320 0.305 0.305 0.309 0.317 0.323 0.314 0.305 0.283 0.265 0.255 0.251 0.246 0.242 0.240 0.240 0.248 0.257 0.267 0.277 0.283 0.286 0.277 0.234 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.297 0.290 0.290 0.293 0.308 0.318 0.320 0.314 0.314 0.310 0.302 0.290 0.279 0.268 0.252 0.240 0.232 0.220 0.195 0.188 0.188 0.188 0.197 0.225 0.235 0.243 0.251 0.256 0.260 0.262 0.279 0.246 0.094 0.109 0.098 0.097 0.095 0.094 0.096 -9999 -9999 -9999 0.304 0.318 0.318 0.319 0.317 0.311 0.291 0.277 0.270 -9999 -9999 -9999 -9999 0.234 0.236 0.247 0.098 0.096 0.097 0.110 0.323 0.325 0.325 0.327 0.329 0.330 0.318 0.307 0.287 0.271 0.261 0.256 0.248 0.243 0.242 0.243 0.251 0.262 0.273 0.283 0.288 0.290 0.286 0.262 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.141 0.140 0.140
0.303 0.286 0.283 0.284 0.297 0.307 0.317 0.325 0.330 0.333 0.325 0.310 0.287 0.271 0.254 0.240 0.231 0.213 0.192 0.187 0.187 0.187 0.194 0.233 0.243 0.251 0.258 0.266 0.271 0.327 0.259 0.100 0.096 0.093 0.093 0.094 0.119 0.096 0.096 0.102 0.093 0.119 0.374 0.337 0.336 0.334 0.328 0.317 0.294 0.281 0.270 -9999 -9999 -9999 0.236 0.235 0.236 0.256 0.143 0.098 0.095 0.111 0.339 0.339 0.336 0.338 0.340 0.333 0.319 0.308 0.290 0.274 0.267 0.261 0.253 0.250 0.249 0.250 0.256 0.265 0.277 0.288 0.292 0.294 0.296 0.271 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.141 0.140 0.140
0.325 0.289 0.286 0.285 0.290 0.305 0.321 0.333 0.340 0.344 0.331 0.314 0.294 0.276 0.258 0.245 0.232 0.217 0.192 0.187 0.186 0.187 0.205 0.244 0.253 0.261 0.270 0.278 0.285 0.364 0.121 0.094 0.098 0.093 0.093 0.105 0.095 0.104 0.094 0.099 0.094 0.097 0.211 0.391 0.349 0.345 0.339 0.326 -9999 0.281 0.263 0.292 -9999 -9999 0.240 0.218 0.214 0.229 0.108 0.095 0.095 0.129 0.345 0.345 0.338 0.336 0.332 0.323 0.306 0.296 0.285 0.274 0.269 0.264 0.257 0.253 0.250 0.250 0.257 0.266 0.277 0.287 0.292 0.292 0.283 0.258 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.143 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.101 0.277 0.293 0.302 -9999 -9999 0.330 0.340 0.345 0.347 0.334 0.314 0.294 0.280 0.263 0.248 0.235 0.222 0.194 0.188 0.187 0.187 0.214 0.250 0.260 0.268 0.279 0.290 0.317 0.302 0.127 0.093 0.095 0.097 0.094 0.093 0.101 0.097 0.096 0.093 0.109 -9999 -9999 -9999 -9999 0.346 0.336 -9999 -9999 -9999 0.256 0.248 0.240 0.237 -9999 0.191 0.189 0.192 0.110 0.097 0.100 0.120 0.395 0.345 0.336 0.329 0.322 0.309 0.292 0.281 0.278 0.271 0.265 -9999 -9999 -9999 -9999 0.246 0.253 0.263 0.277 0.283 0.288 0.291 0.278 0.249 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.100 0.101 0.313 -9999 -9999 -9999 0.324 0.338 0.340 0.341 0.333 0.315 0.295 0.284 0.267 0.250 0.235 0.227 0.203 0.189 0.187 0.188 0.203 0.248 0.269 0.272 0.284 0.292 0.297 0.296 0.220 0.097 0.093 0.094 0.096 0.104 0.112 0.094 0.106 0.099 -9999 -9999 -9999 -9999 0.604 0.343 0.332 -9999 -9999 -9999 0.253 0.245 0.237 0.239 0.190 0.188 0.188 0.188 0.110 0.095 0.094 0.120 0.360 0.335 0.323 0.313 0.305 0.293 0.276 0.268 0.263 0.258 0.255 -9999 -9999 -9999 -9999 0.238 0.249 0.259 0.272 0.277 0.283 0.287 0.275 0.260 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.093 0.093 0.113 -9999 -9999 0.294 0.311 0.323 0.326 0.332 0.329 0.325 0.298 0.287 0.270 0.253 0.239 0.236 0.217 0.194 0.189 0.190 0.202 0.248 0.267 0.275 0.289 0.298 0.290 0.283 0.500 0.099 0.096 0.101 0.100 0.128 0.100 0.098 0.096 0.097 -9999 -9999 -9999 -9999 0.464 0.342 0.328 0.386 -9999 0.272 0.251 0.240 0.235 0.208 0.188 0.187 0.187 0.187 0.121 0.094 0.096 0.110 0.334 0.311 0.299 0.293 0.286 0.276 0.260 0.254 0.248 0.244 0.242 -9999 -9999 -9999 0.232 0.232 0.238 0.244 0.258 0.268 0.272 0.278 0.271 0.249 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.141 0.140 0.140 0.140 0.140 0.140 0.140 0.140
0.103 0.097 0.103 0.241 0.270 0.276 0.289 0.296 0.302 0.313 0.314 0.306 0.293 0.282 0.270 0.256 0.244 0.237 0.230 0.209 0.195 0.194 0.209 0.244 0.265 0.275 0.294 0.313 0.301 0.282 0.297 0.158 0.107 0.099 0.105 0.123 0.094 0.106 0.102 0.100 0.098 -9999 0.103 0.093 0.395 0.319 0.309 0.298 0.286 0.261 0.246 0.234 0.228 0.210 0.189 0.187 0.187 0.188 0.107 0.094 0.095 0.113 0.310 0.295 0.285 0.280 0.272 0.265 0.254 0.247 0.243 0.238 0.233 0.230 0.226 0.223 0.223 0.223 0.230 0.236 0.244 0.252 0.259 0.268 0.265 0.250 0.142 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140 0.140

… (the rest is in the original file)
```

## grids/DeckC\_2026-03-18\_uncertainty.prj

[Open the file](output/grids/DeckC_2026-03-18_uncertainty.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-07-09\_correction.asc

[Open the file](output/grids/DeckC_2026-07-09_correction.asc) · ASC file, 64 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
0.635 0.643 0.655 0.661 0.674 0.699 0.681 0.663 0.646 0.635 0.603 0.541 0.503 0.480 0.449 0.417 0.381 0.335 0.280 0.208 0.165 0.159 0.227 0.317 0.417 0.422 0.469 0.506 0.513 0.475 0.438 0.439 0.422 0.377 0.399 0.363 0.305 0.204 0.167 0.178 0.277 0.267 0.268 0.383 0.548 0.589 0.597 0.602 0.565 0.510 0.466 0.440 0.410 0.383 0.373 0.422 0.450 0.444 -0.071 -0.071 -0.071 -0.071 0.617 0.653 0.662 0.636 0.612 0.595 0.526 0.510 0.466 0.462 0.481 0.468 0.449 0.429 0.408 0.422 0.456 0.514 0.545 0.567 0.588 0.597 0.596 0.597 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
0.635 0.626 0.634 0.642 0.640 0.676 0.708 0.726 0.697 0.668 0.644 0.581 0.524 0.501 0.449 0.396 0.347 0.284 0.239 0.153 0.094 0.109 0.176 0.262 0.396 0.444 0.490 0.517 0.528 0.505 0.433 0.406 0.394 0.300 0.222 0.205 0.164 0.130 0.149 0.137 -9999 0.413 0.416 0.488 0.579 0.620 0.619 0.616 0.574 0.519 0.479 0.449 0.404 0.373 0.389 0.420 0.425 0.415 -0.071 -0.071 -0.071 -0.071 0.654 0.678 0.685 0.677 0.653 0.647 0.594 0.578 0.524 0.504 0.504 0.471 0.419 0.414 0.406 0.405 0.441 0.490 0.534 0.570 0.587 0.603 0.606 0.620 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
0.617 0.615 0.629 0.646 0.664 0.703 0.752 0.756 0.737 0.732 0.716 0.668 0.599 0.538 0.456 0.392 0.355 0.262 0.153 0.117 0.081 0.089 0.159 0.285 0.417 0.452 0.497 0.529 0.539 0.525 0.482 0.362 0.212 0.063 0.008 0.032 -0.026 -0.002 0.049 -9999 -9999 -9999 0.488 0.523 0.570 0.641 0.636 0.638 0.632 0.569 0.521 -9999 -9999 -9999 0.393 0.387 0.406 0.395 -0.071 -0.071 -0.071 -0.071 0.704 0.721 0.711 0.713 0.682 0.648 0.624 0.627 0.575 0.551 0.538 0.486 0.430 0.419 0.411 0.412 0.441 0.484 0.538 0.574 0.580 0.588 0.588 0.586 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
0.617 0.604 0.612 0.635 0.661 0.711 0.767 0.796 0.798 0.806 0.792 0.720 0.651 0.576 0.460 0.404 0.339 0.221 0.106 0.091 0.087 0.096 0.104 0.307 0.475 0.486 0.513 0.541 0.551 0.518 0.357 0.155 0.018 -0.030 -0.032 -0.036 -0.047 -0.038 -0.039 -9999 -9999 0.321 0.519 0.602 0.620 0.654 0.656 0.669 0.653 0.613 0.570 -9999 -9999 -9999 0.362 0.351 0.393 0.350 -0.071 -0.071 -0.071 -0.071 0.754 0.750 0.740 0.738 0.728 0.689 0.660 0.653 0.597 0.580 0.542 0.482 0.439 0.431 0.402 0.421 0.452 0.485 0.534 0.572 0.590 0.599 0.599 0.591 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
0.592 0.584 0.594 0.631 0.667 0.709 0.783 0.824 0.847 0.865 0.832 0.789 0.703 0.582 0.489 0.432 0.329 0.175 0.060 0.070 0.087 0.072 0.137 0.331 0.492 0.533 0.546 0.552 0.550 0.506 0.159 0.027 -0.032 -0.032 -0.046 -0.009 -0.025 -0.016 0.044 -0.029 -0.032 0.067 0.438 0.612 0.647 0.673 0.673 0.679 0.653 0.613 0.564 -9999 -9999 -9999 0.353 0.309 0.305 0.272 -0.071 -0.071 -0.071 -0.071 0.777 0.789 0.769 0.763 0.749 0.745 0.704 0.673 0.624 0.575 0.545 0.516 0.456 0.410 0.385 0.404 0.445 0.468 0.522 0.567 0.594 0.605 0.606 0.598 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
0.582 0.582 0.610 0.651 0.671 0.722 0.778 0.822 0.853 0.864 0.826 0.801 0.739 0.642 0.550 0.469 0.308 0.156 0.061 0.057 0.070 0.090 0.133 0.359 0.539 0.564 0.568 0.547 0.540 0.531 0.079 -0.040 -0.036 -0.045 -0.070 -0.050 -0.066 -0.045 -0.019 -0.099 -0.105 -0.078 0.167 0.579 0.618 0.672 0.672 0.673 -9999 0.624 0.572 0.525 -9999 -9999 0.291 0.191 0.158 0.161 -0.071 -0.071 -0.071 -0.071 0.790 0.786 0.776 0.763 0.748 0.754 0.700 0.659 0.610 0.583 0.534 0.516 0.434 0.393 0.387 0.398 0.435 0.483 0.534 0.585 0.620 0.628 0.616 0.630 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
-0.034 0.193 0.527 0.669 0.741 0.711 0.740 0.785 0.826 0.842 0.828 0.812 0.754 0.656 0.586 0.518 0.414 0.252 0.118 0.080 0.074 0.099 0.100 0.354 0.565 0.570 0.587 0.592 0.581 0.578 0.077 -0.066 -0.056 -0.063 -0.063 -0.055 -0.056 -0.058 -0.055 -0.074 -0.050 -9999 -9999 0.275 0.639 0.664 0.668 -9999 -9999 -9999 0.536 0.487 0.460 0.284 0.110 0.109 0.099 0.092 -0.071 -0.071 -0.071 -0.071 0.777 0.782 0.760 0.745 0.735 0.713 0.684 0.638 0.588 0.554 0.508 -9999 -9999 -9999 -9999 0.400 0.436 0.478 0.532 0.589 0.620 0.635 0.642 0.656 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
-0.062 0.013 0.233 0.556 -9999 -9999 0.677 0.723 0.777 0.806 0.824 0.793 0.732 0.658 0.573 0.530 0.480 0.291 0.118 0.092 0.090 0.091 0.119 0.344 0.525 0.538 0.592 0.645 0.630 0.676 0.161 -0.056 -0.054 -0.063 -0.062 -0.055 -0.071 -0.064 -0.050 -0.067 -9999 -9999 -9999 -9999 0.574 0.624 0.653 0.737 -9999 -9999 0.489 0.459 0.404 0.058 0.057 0.081 0.069 0.079 -0.071 -0.071 -0.071 -0.071 0.749 0.757 0.738 0.724 0.720 0.702 0.654 0.599 0.549 0.520 0.475 -9999 -9999 -9999 -9999 0.389 0.432 0.449 0.508 0.574 0.601 0.616 0.617 0.659 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
-0.052 -0.014 0.010 0.284 -9999 0.605 0.634 0.682 0.736 0.754 0.775 0.761 0.711 0.656 0.597 0.523 0.446 0.344 0.231 0.125 0.106 0.110 0.151 0.265 0.426 0.522 0.581 0.618 0.625 0.651 0.428 -0.003 -0.056 -0.015 -0.066 -0.055 -0.052 -0.049 -0.054 -0.055 -9999 -9999 -9999 -9999 0.455 0.585 0.597 0.637 0.602 0.542 0.490 0.454 0.385 0.138 0.054 0.043 0.038 0.058 -0.071 -0.071 -0.071 -0.071 0.709 0.719 0.715 0.685 0.678 0.683 0.634 0.574 0.500 0.475 0.461 0.437 -9999 -9999 0.375 0.361 0.404 0.431 0.479 0.518 0.548 0.570 0.589 0.563 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040
-0.019 -0.024 -0.034 0.022 0.287 0.565 0.614 0.651 0.692 0.713 0.732 0.727 0.716 0.664 0.595 0.541 0.490 0.403 0.275 0.213 0.193 0.159 0.165 0.256 0.376 0.456 0.555 0.611 0.630 0.664 0.670 0.026 -0.036 -0.031 -0.035 -0.049 -0.046 -0.055 -0.066 -0.040 -0.049 -9999 -0.042 -0.010 0.423 0.550 0.560 0.571 0.551 0.525 0.504 0.455 0.366 0.169 0.050 0.037 0.055 0.065 -0.071 -0.071 -0.071 -0.071 0.669 0.674 0.668 0.638 0.610 0.596 0.551 0.476 0.414 0.420 0.405 0.391 0.392 0.364 0.316 0.313 0.335 0.347 0.428 0.456 0.495 0.528 0.543 0.524 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040 0.040

… (the rest is in the original file)
```

## grids/DeckC\_2026-07-09\_correction.prj

[Open the file](output/grids/DeckC_2026-07-09_correction.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-07-09\_elevation.asc

[Open the file](output/grids/DeckC_2026-07-09_elevation.asc) · ASC file, 91 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
1485.230 1485.056 1485.035 1485.137 1485.109 1485.046 1485.299 1485.267 1485.235 1485.090 1485.086 1485.013 1485.088 1485.196 1485.234 1485.185 1485.181 1485.194 1485.227 1485.242 1485.278 1485.324 1485.283 1485.272 1485.275 1485.383 1485.409 1485.498 1485.511 1485.730 1485.794 1485.706 1485.711 1485.848 1485.858 1485.790 1485.873 1485.897 1485.933 1485.946 1485.824 1485.848 1485.939 1485.867 1485.811 1485.902 1485.984 1486.126 1486.237 1486.299 1486.259 1486.303 1486.479 1486.515 1486.662 1486.554 1486.618 1486.537 1486.734 1486.723 1486.760 1487.051 1486.806 1486.768 1486.873 1486.950 1486.886 1486.959 1486.910 1486.874 1487.026 1486.952 1486.957 1486.986 1487.108 1487.156 1487.220 1487.283 1487.251 1487.274 1487.226 1487.349 1487.432 1487.589 1487.575 1487.618 1487.488 1487.530 1487.559 1487.591 1487.597 1487.616 1487.650 1487.668 1487.691 1487.732 1487.746 1487.746 1487.779 1487.793 1487.788 1487.805 1487.835 1487.813 1487.822 1487.825 1487.829 1487.862 1487.884 1487.870 1487.891 1487.909 1488.000 1488.046 1488.072 1488.097 1488.131 1488.182 1488.273 1488.235
1485.118 1485.001 1485.022 1485.002 1484.998 1485.052 1485.062 1485.140 1485.189 1485.182 1485.165 1485.190 1485.185 1485.188 1485.189 1485.171 1485.117 1485.152 1485.147 1485.203 1485.254 1485.232 1485.243 1485.252 1485.259 1485.327 1485.416 1485.457 1485.475 1485.495 1485.587 1485.604 1485.633 1485.684 1485.759 1485.721 1485.766 1485.846 1485.860 1485.871 -9999 1485.866 1486.001 1485.990 1486.015 1486.104 1486.130 1486.179 1486.179 1486.271 1486.268 1486.327 1486.379 1486.451 1486.481 1486.495 1486.564 1486.645 1486.609 1486.638 1486.674 1486.674 1486.817 1486.894 1486.981 1486.835 1486.861 1486.895 1486.875 1486.844 1486.979 1486.914 1486.982 1486.963 1487.029 1487.121 1487.118 1487.209 1487.274 1487.281 1487.238 1487.301 1487.343 1487.420 1487.414 1487.500 1487.406 1487.458 1487.494 1487.526 1487.559 1487.568 1487.585 1487.626 1487.678 1487.689 1487.712 1487.727 1487.733 1487.738 1487.739 1487.752 1487.765 1487.752 1487.761 1487.755 1487.784 1487.787 1487.797 1487.826 1487.851 1487.864 1487.921 1487.949 1487.988 1488.036 1488.075 1488.122 1488.132 1488.137
1485.017 1484.917 1484.951 1484.964 1485.014 1485.064 1485.026 1485.207 1485.187 1485.108 1485.098 1485.064 1485.101 1485.030 1485.116 1485.099 1485.054 1485.103 1485.147 1485.133 1485.171 1485.195 1485.171 1485.137 1485.195 1485.305 1485.471 1485.460 1485.433 1485.446 1485.416 1485.476 1485.548 1485.613 1485.603 1485.589 1485.697 1485.681 1485.726 -9999 -9999 -9999 1485.987 1486.198 1486.245 1486.092 1486.146 1486.107 1486.108 1486.207 1486.186 -9999 -9999 -9999 1486.350 1486.386 1486.464 1486.553 1486.524 1486.526 1486.539 1486.934 1486.727 1486.747 1486.821 1486.714 1486.776 1486.814 1486.805 1486.829 1486.805 1486.792 1486.865 1486.911 1487.008 1487.085 1487.048 1487.076 1487.107 1487.187 1487.204 1487.230 1487.281 1487.356 1487.398 1487.326 1487.336 1487.386 1487.442 1487.492 1487.513 1487.524 1487.564 1487.596 1487.614 1487.639 1487.652 1487.690 1487.678 1487.694 1487.708 1487.710 1487.680 1487.678 1487.681 1487.699 1487.719 1487.756 1487.770 1487.785 1487.803 1487.823 1487.866 1487.880 1487.934 1487.987 1488.020 1488.043 1488.075 1488.099
1484.876 1484.888 1484.889 1484.888 1484.968 1485.063 1484.998 1484.997 1485.054 1484.977 1485.052 1484.999 1485.045 1485.105 1485.175 1485.047 1484.967 1485.008 1485.108 1485.037 1485.057 1485.103 1485.160 1485.083 1485.095 1485.248 1485.272 1485.326 1485.425 1485.461 1485.383 1485.385 1485.416 1485.445 1485.507 1485.547 1485.568 1485.602 1485.631 -9999 -9999 1485.645 1485.785 1486.050 1486.117 1486.062 1486.047 1485.978 1486.018 1486.101 1486.106 -9999 -9999 -9999 1486.320 1486.265 1486.330 1486.405 1486.433 1486.403 1486.428 1486.431 1486.540 1486.756 1486.875 1486.750 1486.678 1486.812 1486.681 1486.683 1486.757 1486.782 1486.827 1486.870 1486.896 1486.994 1487.017 1487.079 1487.037 1487.078 1487.150 1487.194 1487.180 1487.292 1487.361 1487.383 1487.287 1487.320 1487.373 1487.422 1487.464 1487.485 1487.508 1487.530 1487.547 1487.599 1487.588 1487.606 1487.634 1487.652 1487.668 1487.679 1487.622 1487.658 1487.657 1487.671 1487.669 1487.685 1487.714 1487.734 1487.756 1487.781 1487.807 1487.837 1487.882 1487.917 1487.944 1487.963 1487.998 1488.035
1484.705 1484.858 1484.780 1484.752 1484.724 1484.811 1484.925 1485.023 1484.955 1485.082 1485.072 1485.075 1484.969 1485.004 1484.897 1484.885 1484.896 1485.024 1485.094 1484.966 1484.967 1485.030 1485.063 1485.011 1484.993 1485.152 1485.346 1485.375 1485.374 1485.303 1485.331 1485.306 1485.355 1485.354 1485.457 1485.434 1485.440 1485.498 1485.485 1485.590 1485.637 1485.633 1485.509 1485.688 1485.945 1485.984 1486.041 1486.058 1485.956 1485.951 1486.062 -9999 -9999 -9999 1486.055 1486.138 1486.232 1486.334 1486.250 1486.293 1486.329 1486.512 1486.543 1486.740 1486.667 1486.665 1486.671 1486.612 1486.531 1486.578 1486.665 1486.693 1486.777 1486.850 1486.872 1487.018 1486.964 1486.964 1486.976 1487.027 1487.064 1487.084 1487.252 1487.296 1487.330 1487.334 1487.232 1487.255 1487.317 1487.348 1487.394 1487.406 1487.426 1487.485 1487.515 1487.539 1487.540 1487.554 1487.575 1487.616 1487.603 1487.606 1487.609 1487.616 1487.612 1487.621 1487.631 1487.632 1487.650 1487.678 1487.689 1487.742 1487.754 1487.775 1487.800 1487.842 1487.862 1487.908 1487.929 1487.948
1484.085 1484.640 1484.730 1484.661 1484.725 1484.913 1484.918 1484.908 1484.898 1485.017 1485.062 1485.008 1484.879 1484.871 1484.817 1484.824 1484.946 1484.996 1484.969 1484.912 1484.979 1484.956 1484.989 1484.909 1484.872 1485.087 1485.323 1485.385 1485.364 1485.079 1485.158 1485.252 1485.269 1485.287 1485.379 1485.398 1485.475 1485.447 1485.464 1485.588 1485.594 1485.570 1485.474 1485.502 1485.878 1485.959 1486.017 1485.923 -9999 1485.752 1485.896 1485.955 -9999 -9999 1485.956 1486.034 1486.088 1486.197 1486.170 1486.186 1486.230 1486.446 1486.471 1486.369 1486.266 1486.610 1486.578 1486.547 1486.607 1486.490 1486.526 1486.573 1486.596 1486.709 1486.644 1486.779 1486.904 1486.863 1486.895 1486.947 1486.991 1487.001 1487.172 1487.207 1487.261 1487.182 1487.165 1487.212 1487.245 1487.254 1487.314 1487.355 1487.379 1487.427 1487.442 1487.443 1487.484 1487.497 1487.494 1487.534 1487.553 1487.548 1487.559 1487.557 1487.558 1487.571 1487.588 1487.593 1487.605 1487.634 1487.646 1487.662 1487.675 1487.689 1487.740 1487.787 1487.823 1487.851 1487.883 1487.894
1484.490 1484.438 1484.493 1484.564 1484.727 1484.801 1484.783 1484.717 1484.639 1484.732 1484.817 1484.887 1484.820 1484.832 1484.750 1484.766 1484.737 1484.811 1484.891 1484.916 1484.936 1484.901 1484.957 1484.836 1484.784 1484.958 1485.108 1485.252 1485.310 1485.049 1485.182 1485.198 1485.264 1485.258 1485.308 1485.328 1485.340 1485.394 1485.418 1485.456 1485.466 -9999 -9999 1485.391 1485.572 1485.907 1485.858 -9999 -9999 -9999 1485.713 1485.813 1485.753 1485.833 1485.928 1485.950 1486.035 1486.001 1485.971 1486.076 1486.097 1486.221 1486.265 1486.178 1486.274 1486.413 1486.414 1486.413 1486.418 1486.430 1486.467 1486.527 1486.541 -9999 -9999 -9999 -9999 1486.825 1486.833 1486.891 1486.909 1486.904 1487.108 1487.137 1487.102 1487.158 1487.079 1487.150 1487.168 1487.191 1487.242 1487.289 1487.328 1487.364 1487.400 1487.383 1487.401 1487.414 1487.446 1487.474 1487.482 1487.483 1487.514 1487.516 1487.521 1487.517 1487.528 1487.544 1487.579 1487.578 1487.608 1487.638 1487.647 1487.657 1487.719 1487.754 1487.759 1487.792 1487.820 1487.836

… (the rest is in the original file)
```

## grids/DeckC\_2026-07-09\_elevation.prj

[Open the file](output/grids/DeckC_2026-07-09_elevation.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-07-09\_status.asc

[Open the file](output/grids/DeckC_2026-07-09_status.asc) · ASC file, 21 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 1 1 1 1 1 0 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1

… (the rest is in the original file)
```

## grids/DeckC\_2026-07-09\_status.prj

[Open the file](output/grids/DeckC_2026-07-09_status.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## grids/DeckC\_2026-07-09\_uncertainty.asc

[Open the file](output/grids/DeckC_2026-07-09_uncertainty.asc) · ASC file, 63 KB

```
ncols 120
nrows 90
xllcorner 6468200.0
yllcorner 1903400.0
cellsize 5.0
NODATA_value -9999
0.235 0.214 0.208 0.205 0.216 0.235 0.219 0.198 0.193 0.189 0.183 0.177 0.170 0.163 0.156 0.151 0.147 0.142 0.137 0.129 0.124 0.126 0.132 0.145 0.161 0.158 0.170 0.205 0.193 0.165 0.159 0.172 0.166 0.157 0.184 0.173 0.156 0.132 0.126 0.127 0.139 0.149 0.158 0.176 0.194 0.193 0.226 0.199 0.181 0.170 0.172 0.169 0.156 0.178 0.172 0.161 0.168 0.298 0.112 0.102 0.106 0.233 0.310 0.200 0.197 0.192 0.187 0.184 0.178 0.172 0.175 0.172 0.170 0.162 0.165 0.161 0.152 0.156 0.181 0.182 0.182 0.180 0.197 0.195 0.201 0.302 0.136 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.127 0.126 0.126 0.126 0.126 0.126 0.127 0.130 0.128
0.205 0.190 0.188 0.194 0.198 0.203 0.205 0.205 0.203 0.199 0.187 0.178 0.169 0.162 0.154 0.148 0.141 0.135 0.131 0.123 0.119 0.120 0.124 0.134 0.152 0.158 0.165 0.175 0.170 0.166 0.157 0.153 0.154 0.140 0.131 0.131 0.126 0.122 0.123 0.129 -9999 0.159 0.168 0.171 0.183 0.189 0.203 0.189 0.184 0.175 0.162 0.156 0.148 0.152 0.154 0.153 0.155 0.198 0.120 0.102 0.104 0.110 0.212 0.204 0.201 0.195 0.192 0.189 0.188 0.179 0.176 0.169 0.165 0.159 0.155 0.152 0.149 0.149 0.153 0.160 0.169 0.174 0.179 0.189 0.194 0.273 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.196 0.185 0.189 0.191 0.192 0.201 0.209 0.208 0.208 0.209 0.199 0.193 0.179 0.168 0.154 0.146 0.141 0.132 0.122 0.119 0.118 0.119 0.122 0.136 0.151 0.154 0.161 0.166 0.170 0.169 0.163 0.147 0.129 0.120 0.122 0.128 0.119 0.158 0.116 -9999 -9999 -9999 0.163 0.171 0.179 0.190 0.190 0.190 0.259 0.185 0.167 -9999 -9999 -9999 0.145 0.149 0.153 0.175 0.113 0.106 0.105 0.323 0.210 0.208 0.203 0.200 0.194 0.187 0.183 0.204 0.187 0.174 0.168 0.160 0.154 0.150 0.147 0.151 0.153 0.158 0.167 0.173 0.179 0.180 0.181 0.199 0.129 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.192 0.183 0.186 0.187 0.194 0.199 0.210 0.215 0.219 0.219 0.223 0.237 0.211 0.173 0.163 0.146 0.140 0.128 0.119 0.118 0.127 0.118 0.119 0.174 0.158 0.159 0.167 0.172 0.173 0.168 0.147 0.123 0.158 0.158 0.160 0.159 0.159 0.158 0.159 -9999 -9999 0.142 0.171 0.186 0.184 0.194 0.194 0.197 0.234 0.203 0.176 -9999 -9999 -9999 0.141 0.141 0.152 0.152 0.130 0.113 0.102 0.109 0.217 0.212 0.207 0.208 0.206 0.194 0.187 0.192 0.178 0.178 0.168 0.162 0.154 0.153 0.146 0.152 0.159 0.160 0.166 0.174 0.177 0.180 0.184 0.185 0.131 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.127 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.187 0.185 0.185 0.188 0.196 0.200 0.214 0.228 0.244 0.233 0.222 0.213 0.196 0.176 0.161 0.151 0.139 0.128 0.125 0.127 0.130 0.118 0.121 0.141 0.162 0.170 0.173 0.179 0.176 0.170 0.139 0.122 0.158 0.159 0.158 0.161 0.160 0.158 0.159 0.171 0.166 0.174 0.165 0.196 0.191 0.197 0.197 0.196 0.190 0.184 0.177 -9999 -9999 -9999 0.152 0.137 0.140 0.137 0.123 0.103 0.102 0.155 0.267 0.239 0.213 0.214 0.218 0.204 0.196 0.194 0.180 0.174 0.169 0.164 0.155 0.193 0.145 0.146 0.153 0.155 0.164 0.172 0.178 0.181 0.185 0.186 0.129 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.379 0.192 0.189 0.192 0.193 0.200 0.212 0.231 0.238 0.229 0.220 0.214 0.209 0.193 0.170 0.156 0.136 0.122 0.117 0.124 0.117 0.123 0.121 0.145 0.178 0.179 0.175 0.183 0.184 0.179 0.130 0.158 0.160 0.161 0.159 0.159 0.164 0.159 0.158 0.159 0.160 0.160 0.127 0.228 0.187 0.194 0.193 0.270 -9999 0.183 0.181 0.172 -9999 -9999 0.135 0.125 0.123 0.124 0.104 0.105 0.103 0.116 0.238 0.232 0.212 0.211 0.219 0.207 0.203 0.194 0.178 0.176 0.171 0.163 0.230 0.212 0.145 0.145 0.150 0.156 0.165 0.174 0.182 0.187 0.188 0.198 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.175 0.196 0.192 0.207 0.325 0.225 0.207 0.221 0.221 0.223 0.225 0.217 0.208 0.188 0.175 0.164 0.151 0.131 0.120 0.119 0.118 0.119 0.155 0.145 0.204 0.189 0.180 0.192 0.189 0.211 0.166 0.159 0.158 0.160 0.158 0.158 0.163 0.160 0.159 0.159 0.161 -9999 -9999 0.183 0.196 0.195 0.196 -9999 -9999 -9999 0.168 0.161 0.158 0.136 0.120 0.120 0.125 0.122 0.120 0.104 0.102 0.167 0.267 0.223 0.212 0.206 0.202 0.197 0.190 0.181 0.175 0.171 0.167 -9999 -9999 -9999 -9999 0.146 0.151 0.157 0.165 0.175 0.184 0.191 0.199 0.289 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.127
0.160 0.160 0.140 0.218 -9999 -9999 0.199 0.206 0.211 0.233 0.241 0.219 0.206 0.191 0.175 0.168 0.161 0.135 0.121 0.119 0.119 0.118 0.120 0.143 0.192 0.176 0.183 0.195 0.194 0.275 0.151 0.158 0.159 0.159 0.160 0.158 0.163 0.159 0.159 0.158 -9999 -9999 -9999 -9999 0.189 0.190 0.200 0.291 -9999 -9999 0.163 0.158 0.151 0.147 0.117 0.118 0.120 0.163 0.109 0.102 0.102 0.222 0.288 0.213 0.208 0.203 0.198 0.196 0.186 0.175 0.168 0.165 0.161 -9999 -9999 -9999 -9999 0.145 0.152 0.154 0.162 0.173 0.179 0.187 0.197 0.277 0.127 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.159 0.162 0.163 0.145 -9999 0.258 0.198 0.207 0.210 0.209 0.219 0.209 0.201 0.194 0.179 0.166 0.155 0.141 0.129 0.121 0.119 0.119 0.122 0.132 0.153 0.168 0.180 0.222 0.192 0.201 0.176 0.165 0.159 0.160 0.185 0.158 0.161 0.159 0.159 0.159 -9999 -9999 -9999 -9999 0.211 0.182 0.184 0.196 0.220 0.204 0.166 0.157 0.148 0.122 0.125 0.117 0.116 0.128 0.121 0.103 0.109 0.114 0.261 0.208 0.205 0.195 0.194 0.197 0.187 0.173 0.164 0.158 0.156 0.162 -9999 -9999 0.145 0.144 0.150 0.151 0.159 0.168 0.174 0.179 0.183 0.245 0.130 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126
0.158 0.158 0.163 0.160 0.162 0.184 0.192 0.203 0.199 0.203 0.204 0.202 0.200 0.193 0.177 0.167 0.161 0.149 0.133 0.128 0.126 0.124 0.123 0.130 0.144 0.159 0.176 0.239 0.189 0.199 0.232 0.128 0.163 0.161 0.159 0.161 0.159 0.167 0.168 0.163 0.169 -9999 0.161 0.160 0.160 0.175 0.173 0.177 0.174 0.168 0.168 0.157 0.145 0.124 0.122 0.117 0.150 0.119 0.130 0.104 0.103 0.112 0.244 0.201 0.197 0.186 0.181 0.181 0.174 0.174 0.161 0.150 0.147 0.145 0.146 0.143 0.137 0.138 0.141 0.141 0.152 0.157 0.165 0.172 0.174 0.214 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126

… (the rest is in the original file)
```

## grids/DeckC\_2026-07-09\_uncertainty.prj

[Open the file](output/grids/DeckC_2026-07-09_uncertainty.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],UNIT["US survey foot",0.304800609601219]],VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]
```

## routine/deckground.py

[Open the file](output/routine/deckground.py) · Python code, 50 KB

```
#!/usr/bin/env python3
"""deckground.py - takes the vegetation out of one airborne lidar flight (RS-12 rev 2).

One command, one flight, unattended:

    python deckground.py --flight <delivery.zip> --rtk <shots.csv>
                         --monuments <monuments.xlsx> --stations <stations_2021.csv>
                         --settings settings.toml --out <folder>

How it works (the numbers match the section headings below)
  1. flight    point cloud and five-band image, straight from the delivery zip
  2. survey    ground shots; a session that misses its control checks is adjusted or left out.
               Monuments are read for the flight date and held back as checks
  3. cover     what is growing on each 2 ft pixel, learned from this flight's own shots.
               A pixel that looks like nowhere a shot was taken is not corrected
  4. fit       one least-squares adjustment for flight-line offsets and vegetation depth,
               then the same fit with blocks of shots left out, to show accuracy
  5. grid      local plane through the points at each 5 ft cell, less the fitted depth
  6. RS-12     section 5 tests at survey points, coverage, change since the last flight
  7. outputs   four grids, station rows, check points and a run report

Vegetation depth:
  pavement, gravel           zero
  bare soil, grass           b1 x (lidar spread above bare soil) + b2 x (greenness above bare soil)
  turf, ice plant, wet growth   one depth per separate patch. The lidar looks the same over thin and
                             thick ice plant, so a patch with no shots of its own is not corrected
  anything else              no shots, no correction, no elevation (RS-12 3.5)
"""
import argparse, csv, datetime as dt, os, re, struct, sys, tomllib, zipfile
from types import SimpleNamespace as NS

import numpy as np
from scipy import ndimage
from scipy.optimize import minimize
from scipy.spatial import cKDTree

# cover codes written to the cover layer (diagnostic, not one of the RS-12 layers)
COVERS = {1: "pavement", 2: "gravel", 3: "bare soil", 4: "grass", 5: "turf", 6: "ice plant",
          7: "wet growth", 8: "brush", 9: "open water", 10: "unsurveyed cover"}
CODE = {v: k for k, v in COVERS.items()}
BRUSH, WATER, UNSURVEYED = 8, 9, 10
SOFT = (3, 4, 5, 6, 7)          # covers that can be corrected, given shots
NC = len(COVERS) + 1
Z95 = 1.96

PRJ = ('PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",'
       'DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],'
       'UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],'
       'PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],'
       'PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],'
       'PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],'
       'UNIT["US survey foot",0.304800609601219]],'
       'VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],'
       'PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]')


# ------------------------------------------------------------------ 1. flight
def read_flight(path, cfg):
    """Delivery zip (or unpacked folder) -> points and image in grid feet."""
    if os.path.isdir(path):
        files = {n: open(os.path.join(path, n), "rb").read() for n in os.listdir(path)}
    else:
        with zipfile.ZipFile(path) as z:
            files = {n: z.read(n) for n in z.namelist()}

    def one(ext):
        hit = [n for n in files if n.lower().endswith(ext)]
        if len(hit) != 1:
            sys.exit(f"STOP: expected one {ext} file in {path}, found {len(hit)}")
        return hit[0], files[hit[0]]

    las_name, b = one(".las")
    if b[:4] != b"LASF":
        sys.exit(f"STOP: {las_name} is not a LAS file")
    doy, year = struct.unpack("<HH", b[90:94])
    off, = struct.unpack("<I", b[96:100])
    fmt, rec, n = struct.unpack("<BHI", b[104:111])
    if fmt & 0x3F > 3:
        sys.exit(f"STOP: LAS point format {fmt} not supported (formats 0 to 3 are)")
    s = struct.unpack("<6d", b[131:179])
    d = np.frombuffer(b, np.dtype({"names": ["x", "y", "z", "i", "f", "line"],
                                   "formats": ["<i4", "<i4", "<i4", "<u2", "u1", "<u2"],
                                   "offsets": [0, 4, 8, 12, 14, 18], "itemsize": rec}), n, off)
    date = dt.date(year, 1, 1) + dt.timedelta(days=doy - 1)
    m = re.search(r"(\d{4})-(\d\d)-(\d\d)", las_name)
    if m and dt.date(*map(int, m.groups())) != date:
        sys.exit(f"STOP: date in file name {las_name} and date in LAS header {date} differ")
    g = cfg["grid"]
    p = NS(x=d["x"] * s[0] + s[3] - g["west_ft"], y=d["y"] * s[1] + s[4] - g["south_ft"],
           z=d["z"] * s[2] + s[5], i=d["i"].astype(float), line=d["line"].astype(int),
           two=((d["f"] >> 3) & 7) > 1)

    _, h = one(".hdr")
    _, raw = one(".dat")
    h = h.decode("latin-1")
    key = lambda k: re.search(rf"^\s*{k}\s*=\s*(\{{[^}}]*\}}|\S+)", h, re.M | re.I).group(1).strip("{}")
    ns, nl, nb = int(key("samples")), int(key("lines")), int(key("bands"))
    if key("interleave").lower() != "bsq" or key("data type") != "12":
        sys.exit("STOP: image must be band sequential, unsigned 16-bit")
    mi = [v.strip() for v in key("map info").split(",")]
    px, west, north = float(mi[5]), float(mi[3]) - g["west_ft"], float(mi[4]) - g["south_ft"]
    wl = [float(v) for v in key("wavelength").split(",")]
    im = np.frombuffer(raw, ">u2" if key("byte order") == "1" else "<u2").reshape(nb, nl, ns)
    im = im / float(key("reflectance scale factor"))
    band = lambda w: im[int(np.argmin(np.abs(np.array(wl) - w)))][::-1]     # row 0 = south
    im = NS(green=band(560), red=band(668), edge=band(717), nir=band(842), px=px, west=west,
            south=north - nl * px, shape=(nl, ns))
    W, H = g["columns"] * g["cell_ft"], g["rows"] * g["cell_ft"]
    if im.west > 0.5 or im.south > 0.5 or im.west + ns * px < W - .5 or north < H - .5:
        sys.exit("STOP: the image does not cover the whole output grid")
    return p, im, date


def at_pixel(im, a, x, y):
    c = np.clip(((np.asarray(x) - im.west) // im.px).astype(int), 0, im.shape[1] - 1)
    r = np.clip(((np.asarray(y) - im.south) // im.px).astype(int), 0, im.shape[0] - 1)
    return a[r, c]


# ------------------------------------------------------------------ 2. survey
def read_rtk(path, flight_date, cfg, gap, log):
    """All shots, with sessions that missed control adjusted. Shots near the flight
    build the correction; the rest (inside check_window_days) only check it."""
    sv, g = cfg["survey"], cfg["grid"]
    S = []
    for r in csv.DictReader(open(path, newline="", encoding="utf-8-sig")):
        code = r["code"].strip()
        cover = "control" if code.startswith("CK") else next(
            (v for k, v in sorted(cfg["codes"].items(), key=lambda t: -len(t[0])) if code.startswith(k)), None)
        if cover is None:
            log(f"  shot {r['pt']}: field code '{code}' is not in settings, left out")
            continue
        S.append(NS(pt=r["pt"], date=dt.date.fromisoformat(r["date"]), session=r["date"] + " " + r["session"],
                    time=r["time"], x=float(r["easting_ft"]) - g["west_ft"], y=float(r["northing_ft"]) - g["south_ft"],
                    z=float(r["elev_ft"]), code=code, cover=cover, cp=code[2:].strip()))
    # control value = mean over sessions that both opened and closed on control and agree
    ses = {}
    for s in S:
        ses.setdefault(s.session, []).append(s)
    ck = {k: sorted((s for s in v if s.cover == "control"), key=lambda s: s.time) for k, v in ses.items()}
    closed = {k for k, c in ck.items() if len(c) >= 2 and np.ptp([s.z for s in c if s.cp == c[0].cp]) <= sv["control_tolerance_ft"]}
    ref = {}
    for k in closed:

… (the rest is in the original file)
```

## routine/README.md

[Open the file](output/routine/README.md) · text, 5 KB

# deckground: vegetation correction for Deck C lidar flights (RS-12 rev 2)

One command takes one delivered flight and the survey files and writes the four RS-12 grids, the station
rows and a run report. Nothing is typed in or drawn by hand. The same code and `settings.toml` are used
for every flight.

## Needs

Python 3.11 or later, with `numpy`, `scipy` and `openpyxl`:

    pip install numpy scipy openpyxl

Built and run on Python 3.13, numpy 2.5, scipy 1.18, openpyxl 3.1. A flight takes about 10 seconds.

## Run it

From the folder that holds `inputs/` and `output/`, each command on one line. Run flights in date order into
the same `--out` folder, so that the later one can be compared with the earlier one (RS-12 5.4).

18 March 2026:

    python output/routine/deckground.py --flight inputs/TM_DeckC_flight_2026-03-18.zip --rtk inputs/RTK_shots_DeckC_2026.csv --monuments inputs/DeckC_settlement_monuments.xlsx --stations inputs/DeckC_stations_2021.csv --settings output/routine/settings.toml --out output

9 July 2026:

    python output/routine/deckground.py --flight inputs/TM_DeckC_flight_2026-07-09.zip --rtk inputs/RTK_shots_DeckC_2026.csv --monuments inputs/DeckC_settlement_monuments.xlsx --stations inputs/DeckC_stations_2021.csv --settings output/routine/settings.toml --out output

Next flight: change only the `--flight` file. Add the new shots to the same RTK file and the new readings to
the same monument workbook. Keep the old rows: they become checks.

## What comes out

| File | Content |
|---|---|
| `grids/DeckC_<date>_elevation.asc` | corrected ground elevation, ft |
| `grids/DeckC_<date>_correction.asc` | correction removed, ft |
| `grids/DeckC_<date>_uncertainty.asc` | 95 percent uncertainty of the elevation, ft |
| `grids/DeckC_<date>_status.asc` | 1 accepted, 0 not accepted |
| `DeckC_results.csv` | one row per station per flight; a rerun replaces that flight's rows only |
| `diagnostics/DeckC_<date>_run_report.txt` | **read this first**: survey sessions adjusted or left out, fit, accuracy, RS-12 section 5, why stations were not accepted |
| `diagnostics/DeckC_<date>_checkpoints.csv` | every check point and its miss |
| `diagnostics/DeckC_<date>_cover.asc` | 1 pavement, 2 gravel and concrete, 3 bare soil, 4 grass, 5 turf, 6 ice plant, 7 wet growth, 8 brush, 9 open water, 10 unsurveyed cover |

Grids are Esri ASCII, 120 x 90 cells of 5 ft, NODATA -9999, each with a `.prj`.

- **Correction removed** is the delivered lidar surface minus the corrected ground. It includes the
  flight-line adjustment as well as the vegetation, so it is not quite zero on pavement and can be slightly negative.
- **No elevation is written where no correction could be supported** (brush, open water, unsurveyed cover).
  The grid has NODATA and the CSV has blanks. An uncorrected surface there would be mistaken for ground.
  Cells rejected only for high uncertainty keep their elevation, with status 0.
- **Station values** are interpolated (bilinear) between the four surrounding cell centres of the delivered
  grids. A station is accepted only if all four cells are. On the 3:1 slope the value of the single cell that
  holds the station can differ from the station by up to 0.8 ft, because the cell value is for the cell centre.
- **Over 1.00 ft** is `yes` or `no` only when settlement clears 1.00 ft by more than its 95 percent
  uncertainty, which combines the grid uncertainty with the 0.05 ft standard error of the 2021 survey.

## What the routine needs from the field crew

| Need | If it is missing |
|---|---|
| Shots within 14 days of the flight | the routine stops; it will not borrow an earlier flight's correction |
| Control check at start and end of every session | the session is left out, unless at least 4 gravel or pavement shots prove one steady shift |
| At least 5 shots in grass; in each separate patch of turf, ice plant and wet growth | that cover or patch is not accepted |
| Bare soil shots (8 or more) and gravel or pavement shots (15 or more) | they set the zero for grass and the level of each flight line |
| Shots in the tallest grass, not only the thin stands | tall stands get a high uncertainty or are rejected |

Field codes recognised: `EP`, `GR`, `GS BARE`, `GS GRASS`, `GS TURF`, `GS ICEPL`, `GS SEDGE` (cattail and
flatsedge, new), `CK` + control point. Code wet growth `GS SEDGE`, never `GS GRASS`, or the routine will
treat the two as the same plant. A code not in the list is reported and left out.

Brush is never corrected, even with shots in it: the laser does not reach the ground there. Cut it before the flight.

## Method in brief

1. Lines are tied to each other where they overlap on gravel and pavement.
2. Each 2 ft image pixel is matched to the surveyed cover it most resembles (colour, return strength).
   Pixels outside the range of this flight's shots are "unsurveyed". Brush is found from two-return pulses.
3. One least-squares fit to this flight's shots solves the line offsets and the vegetation depth together.
   Grass depth comes from how widely the laser points scatter and how green the pixel is. Turf, ice plant and
   wet growth get one depth per patch.
4. Each cell is a local plane through the points, less the fitted depth. A cell is accepted if its 95 percent
   uncertainty is within 1.96 times the RS-12 5.1 or 5.2 limit.
5. Accuracy is tested on blocks of shots left out of the fit, on shots from other dates, and on monuments.
   Monuments and other-date shots are never used in the fit.

The only coordinates in the settings are the grid corner that RS-12 4.1 fixes.

## routine/settings.toml

[Open the file](output/routine/settings.toml) · TOML file, 4 KB

```
# settings.toml - the one settings file for deckground.py (RS-12 rev 2).
# The same file is used for every flight. Nothing here is fitted to a flight
# and nothing here describes a place on the site. The only coordinates are the
# output grid corner fixed by RS-12 section 4.1.

[grid]                       # RS-12 4.1
cell_ft       = 5.0
columns       = 120
rows          = 90
west_ft       = 6468200.0
south_ft      = 1903400.0
nodata        = -9999.0

[limits]                     # RS-12 section 5 and 6
rmse_hard_ft        = 0.10   # 5.1 pavement, gravel, bare soil
rmse_vegetated_ft   = 0.20   # 5.2 each vegetated cover
accepted_share      = 0.97   # 5.3
change_ft           = 0.10   # 5.4
change_months       = 6.0    # 5.4
action_level_ft     = 1.00   # 6.3
station_2021_se_ft  = 0.05   # 6.2

[survey]
window_days           = 14   # shots this close to the flight build the correction
check_window_days     = 182  # shots outside window_days but inside this only check it
monument_gap_days     = 100  # two readings this close bracket the flight: interpolate
monument_nearest_days = 30   # no bracket: use one reading this close, else leave out
monument_jump_ft      = 0.30 # bigger step between two readings = cap reset, leave out
control_tolerance_ft  = 0.05 # session whose control checks miss by more is adjusted
confirm_tolerance_ft  = 0.05 # hard-surface repeats must confirm the adjustment this well
min_shots_per_cover   = 5    # fewer than this and a cover (or a patch of turf, ice plant, wet growth) is not corrected
left_out_block_ft     = 75   # accuracy test: shots are left out of the fit in blocks this size

[codes]                      # field code (start of text) -> cover
"EP"       = "pavement"
"GR"       = "gravel"
"GS BARE"  = "bare soil"
"GS GRASS" = "grass"
"GS TURF"  = "turf"
"GS ICEPL" = "ice plant"
"GS SEDGE" = "wet growth"    # cattail and flatsedge. No shots carry this code yet

[covers]
hard      = ["pavement", "gravel"]        # lidar sees the ground, correction is zero
measured  = ["bare soil", "grass"]        # depth read from lidar spread and greenness
constant  = ["turf", "ice plant", "wet growth"]   # one depth per cover, lidar cannot see depth

[cover_map]
water_green_nir_index   = 0.20   # (green-NIR)/(green+NIR) above this is open water
hard_max_ndvi           = 0.13   # no vegetation and no soil signature
patch_min_cells         = 4      # smaller patches of an unsurveyed cover are ignored
tall_reach_ft           = 8.0    # brush is looked for this close to a two-return pulse
tall_tolerance          = 4.0    # how close to the brush colour, in pixel noise units
ndvi_margin             = 0.008  # how far past the surveyed greenness is still "surveyed"
ndvi_margin_constant    = 0.03   # the same for turf and ice plant (spread is checked as well)
roughness_margin_ft     = 0.05   # the same for lidar spread in the constant covers
roughness_ratio         = 1.5    # spread allowed past the tallest surveyed stand (measured covers)
mixed_cell_share        = 0.25   # not accepted if more of the cell than this is unsupported

[surface]
noise_ft            = 0.048  # lidar spread on bare hard ground
smooth_window_ft    = 2.9    # radius used on hard and bare ground
rough_window_ft     = 4.5    # radius used in vegetation
slope_window_ft     = 2.9    # across-slope-break radius on steep ground
contour_window_ft   = 7.0    # along-contour radius on steep ground
steep_slope         = 0.15   # ft per ft
min_points          = 6      # fewest points a cell can be estimated from
max_leverage        = 0.5    # a cell whose points all lie to one side is not estimated
pool_min            = 80     # lidar spread is pooled over 3 x 3 cells, or 5 x 5 where 3 x 3 holds fewer points than this
like_share          = 0.35   # points count as the same stand if they are this close in greenness,
like_min            = 0.03   # ... as a share of the flight's range from bare soil to greenest grass
like_max            = 0.15   # ... kept between these limits
register_ft         = 1.0    # points this close to a cover edge are set aside if enough others remain
```
