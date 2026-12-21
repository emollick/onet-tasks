# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HX27\_design\_memo\_Hussain.docx

[Open the file](output/HX27_design_memo_Hussain.docx) · Word document, 167 KB

**Mid-century hail simulations: what we will run, and what it can tell you**

**To:** Sharon Hussain, Actuarial and Reinsurance  
**From:** Simulation lead, Atmospheric Perils  
**Copies:** Michelle Webb, Linda Kowalski, Raymond Contreras  
**Date:** 23 October 2026

We recommend running 16 past hail seasons twice each: once as they happened, and once in the climate projected for 2036-2065. This replaces the 30 past and 30 future seasons in your memo. If severe hail on the book truly changes by 15 percent, our design has about a nine-in-ten chance of showing it. Yours would have less than an even chance, and on a grid that covers the whole book it would cost more computing than we have left. You will have the result by Friday, 5 February, a week ahead of your date.

|                                                | **Your memo**                                                                            | **Recommended**                                                                       |
|------------------------------------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| **What is compared**                           | 30 seasons from the past of three climate models with 30 other seasons from their future | The same 16 seasons (1998-2024) in two climates                                       |
| **Source of the climate change**               | The three warmest of our 12 climate models                                               | The average of all 12. Your three are also run, as a high-side case, for four seasons |
| **Chance of showing a true 15 percent change** | 46 percent                                                                               | 91 percent                                                                            |
| **2026 liability inside the 3 km grid**        | 60 percent, on the pilot grid your cost was based on                                     | 100 percent, all 79 counties                                                          |
| **Core-hours (188,270 left)**                  | 102,000 as quoted. About 280,000 with the whole book and the soil run-up                 | 168,100, with 20,200 kept for reruns                                                  |

##### Why not simulate 2050 directly? (for Linda)

Severe hail on this book varies by about 37 percent from one season to the next, for reasons that have nothing to do with climate. Set 30 past seasons against 30 different future ones, and most of what you measure is which seasons happened to be drawn. Seeing a 15 percent change through that takes about 77 seasons in each climate, or nearly four times the hours we have.

Running the same season twice puts the same luck on both sides, so most of it cancels. In the 2024 trial, single seasons varied by 38 percent around their average, but two runs of the same season differed by a spread of only 19 percent. It is the logic of rerating one book under old and new rates, rather than comparing two different years' books.

A climate model's 2050 is also not a forecast of 2050. It is one possible run of weather. We are not trying to rewrite 2019. We are asking how much hail the weather of 2019 would make in a warmer, moister atmosphere.

(picture)

##### Why not only the three models? (for Raymond)

CanESM5, HadGEM3-GC31-LL and UKESM1-0-LL warm our region by 3.3 to 3.6 C by mid-century, measured from 1985-2014. The other nine models we hold warm it by 1.4 to 2.6 C. The three also add more moisture than any of the others, and two of them come from the same model family. Used alone, they would put your number at the top of the range and leave the rest of it out. We keep them in two ways: they count in the 12-model average, and four seasons are rerun with their average alone. Four seasons can suggest a direction but not a percentage, because the 90 percent range would be about plus or minus 22 points.

##### What this can tell you about 15 percent

|                                         | **Chance of showing a true 15 percent change** | **Smallest change shown four times in five** |
|-----------------------------------------|------------------------------------------------|----------------------------------------------|
| **Book as a whole**                     | 91 percent                                     | 12 percent                                   |
| **Central zone**                        | 67 percent                                     | 18 percent                                   |
| **East zone**                           | 70 percent                                     | 17 percent                                   |
| **West zone (47 percent of liability)** | Not known. The 2024 trial had no West counties | Not known                                    |

- **Your test is met for the book, but not for the zones.** We will give zone figures with their ranges, for information only.

- **The answer will be an estimate and a 90 percent range of about plus or minus 8 points.** An estimate of 15 would carry a range of roughly 7 to 23.

- **"Different from zero" is not "at least 15."** For the whole range to sit above 15, the estimate itself would have to be about 23 or more.

- **The result may well not differ from zero.** The 2024 trial gave plus 5 percent, with a range from minus 7 to plus 18. If the true change is 5 percent, we have only a one-in-four chance of showing it. Such a result would say that a large change is unlikely. It would not say that hail is unchanged.

- **These chances rest on the spread in eight trial seasons.** We will measure it again after nine pairs, without looking at the size of the change. If it is too wide, the four high-side runs give way to two more pairs.

##### What we took from the pilots

The pilot grid left out 23 counties, including 22 of the 28 in West. The new grid covers them all at 3 km. It can be called storm-resolving: the model forms the storms itself, and a hail-growth model inside them gives the stone size. We carry forward the sixth pilot. It is held to the observed large-scale weather while its soil is free to dry or moisten. It did not fail, and it found 57 percent of the county-days with severe hail on radar. Pilot 4, which restarts every three days, scored better on 2019, but it would reset the warmer climate to today's soil each time. Each season now starts the October before, so the soil has settled by April.

The sixth pilot gave too much hail overall (4.3 days against 3.7 on radar), most of all in West (4.3 against 1.5). Those few West counties lay at the pilot grid's edge, which may explain part of it. A percentage change suffers less from this than a count does, but the West result needs the most care. We check it on the first season before releasing the rest.

##### For the filing

| "The projected change in severe-hail days is \[\_\_\] percent, with a 90 percent range of \[\_\_\] to \[\_\_\] percent. It is the change in days per county per season with hail of 1.00 inch or larger, 1 April to 31 July, weighted by 2026 liability across 79 counties. It comes from simulating 16 seasons between 1998 and 2024 twice with one 3 km weather model: once as observed, and once with the average change in temperature, moisture, wind and soil temperature that 12 climate models project between 1998-2025 and 2036-2065 under a middle emissions pathway (SSP2-4.5). The figure includes the effect of warmer and moister air, a higher freezing level, a changed tendency for storms to form, and soils that dry or moisten in response. It does not include any change in how often, when or where storm systems cross the region. It does not include hail outside 1 April to 31 July, changes in hail above the 1.00 inch threshold, crop damage, or growth of the book. The range reflects season-to-season variation only. It does not cover differences among climate models, other emissions pathways, or error in the weather model. The figure is not a forecast for any one year, county or rating zone." |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

One limit matters for rating. Summer crops are 41 percent of the book and 63 percent of West. Much of that crop is still in the field after 31 July, when this measure stops.

##### Dates, and what we need from you

The first season starts on 2 November. If its checks pass, the rest follow from 9 November, and all 16 pairs finish before the computing center's outage on 8 December. The high-side runs finish by 18 December, which leaves January for reruns. You will see a draft on 22 January and the final result on 5 February.

**Please tell us by Friday, 30 October** if you object to this design, or to "present climate" meaning 1998-2025. We chose those years to match the radar record Doris Lawrence keeps. An older baseline would count warming that your recent experience already contains.

## HX27\_design\_workbook.xlsx

[Open the file](output/HX27_design_workbook.xlsx) · Excel workbook, 342 KB

**Sheet: Summary**

| Mid-century hail runs: production design |   |   |
|---|---|---|
| 23 October 2026. Every figure on this page is linked to the sheets behind it. |   |   |
| Decision |   |   |
| Driving data | ERA5 seasons run twice: as observed, and with the mean change of 12 climate models (SSP2-4.5, 2036-2065 minus 1998-2025) added |   |
| Seasons | 1 April to 31 July, 16 seasons evenly spaced through 1998-2025, plus 4 rerun with the three warmest models |   |
| Model setup | Pilot P6: Morrison with hail, YSU, Noah-MP, 15 km grid nudged to the large-scale weather, 75 s step, HAILCAST |   |
| Run-up | From 1 October on the 15 km grid, then its soil is copied to the 3 km grid on 1 April |   |
| Grid | 810 x 720 km at 3 km, inside the pilot 15 km grid. Covers all 79 counties |   |
| Output | Hourly 2-D hail, storm and surface fields; 3-D fields every 6 hours |   |
| Test | Value | Requirement |
| Chance of showing a 15 percent change, book as a whole | 0.9126 | At least 80%. Needs 12 pairs; 16 planned |
| Smallest change shown four times in five, book | 0.1236 | 90% range will be about plus or minus 8 points |
| Same, Central zone / East zone | 18% / 17% | Wanted, not required. No trial data for West. |
| Share of 2026 liability inside the 3 km grid | 1 | Pilot grid covered 60% |
| Core-hours used | 168107 | Balance 188,270 |
| Core-hours left | 20163.3 | Meets the reserve wanted (10.7% of balance) |
| Disk used, TB | 7.0093 | Available 11.2 TB; Within limit |
| Last planned run ends | 2026-12-18 | Award ends 29 January; 42 days spare |
| Final result to Sharon Hussain | 2027-02-05 | Due 12 February 2027 |
| To try a change, edit the blue cells on Inputs. The number of pairs, the grid size and the time step move the cost, disk, power and run list together. |   |   |
| Open points |   |   |
| The monthly changes must be recomputed against 1998-2025 before 2 November. The table we hold starts from 1985-2014 (Climate\_change). |   |   |
| The spread between pairs comes from eight seasons of the 2024 trial, which had no West counties. It is measured again after nine pairs. |   |   |
| Radar hail days for 2019 differ between the pilot file and the 28-year record in Central and East (Pilot\_compare, row 37). |   |   |
| Costs of metgrid and real.exe are assumed. They do not appear in the job records. |   |   |

**Sheet: Inputs**

| Assumptions |   |   |   |
|---|---|---|---|
| Blue cells on cream are the ones to change. Everything else in the workbook follows from them. |   |   |   |
| Item | Value | Unit | Where it comes from |
| The question |   |   |   |
| Change the runs must be able to show | 0.15 | of present | Hussain memo, 9 October |
| Two-sided significance level | 0.1 |   | Hussain memo: 90 percent confidence, two-sided |
| Chance of showing it (power) | 0.8 |   | Hussain memo: four in five |
| Severe-hail threshold | 25.4 | mm | 1.00 inch |
| Run set |   |   |   |
| Paired seasons (present + changed) | 16 | pairs | Design choice. Run\_list takes this many from the order on Season\_choice (up to 18). |
| High-side runs (changed climate only) | 4 | runs | Design choice. Seasons already in the paired set, rerun with the mean change of CanESM5, HadGEM3-GC31-LL and UKESM1-0-LL (up to 4). |
| Grid |   |   |   |
| 3 km grid: i\_parent\_start | 61 |   | Design choice (pilot 83) |
| 3 km grid: j\_parent\_start | 54 |   | Design choice (pilot 65) |
| 3 km grid: e\_we | 271 | points | Design choice (pilot 171). Must be a multiple of 5, plus 1 |
| 3 km grid: e\_sn | 241 | points | Design choice (pilot 161). Must be a multiple of 5, plus 1 |
| 15 km grid: e\_we | 200 | points | As pilots |
| 15 km grid: e\_sn | 160 | points | As pilots |
| Distance from county centroid to county edge | 10 | cells | Assumed: 30 km covers all 79 counties |
| Clear distance wanted, county edge to grid edge | 25 | cells | Judgment: 75 km for storms to form inside the grid. Counties near the pilot edge were the worst modelled (Pilot\_counties). |
| Model setup and time |   |   |   |
| time\_step, 15 km grid | 75 | s | Pilot P6: no failures. At 90 s, P1, P2, P3 and P5 all failed at least once. |
| Run-up start, month | 10 |   | Soil\_runup: an October start is settled by April in the top metre |
| Days simulated with the 3 km grid, per season | 122.5 | days | 1 April 00Z to 1 August 12Z, so that the 12Z-12Z day of 31 July is complete |
| Nodes for a season job | 2 | nodes | 3 km season is longer than the 24 h job limit on one node |
| Nodes for a run-up job | 1 | nodes |   |
| Extra cost of nudging on the 15 km grid | 0.05 |   | First leg of P5 against P3 in the job records: about 1 percent of the whole job, about 5 percent of the 15 km share |
| Extra cost of two nodes on the larger grid | 0.03 |   | Judgment. Two nodes cost 7 percent more on the pilot grid, but the new grid gives each core 2.4 times the work. |
| Preparation jobs (metgrid, real.exe), per run | 64 | core-h | Assumed: half an hour on one node. No such job is in the job records. |
| Allocation |   |   |   |
| Awarded | 205000 | core-h | CRCC letter, 1 October |
| Charged through 30 September | 14788 | core-h | CRCC letter. Job\_records adds to the same figure. |
| Cores per node | 128 |   | CRCC letter, section 2 |
| Nodes at once, whole project | 4 | nodes | CRCC letter, section 3 |
| Job time limit | 24 | h | CRCC letter, section 3 |
| Reserve wanted | 0.1 | of balance | Judgment: covers reruns, tests and two possible extra pairs |
| Disk |   |   |   |
| /project free at 30 September | 12 | TB | CRCC letter, section 4 |
| Deduct for pilot P6 output | 1 | 1 = yes | P6 finished on 7 October, after the letter. Assumed to be on /project. |
| Hourly 2-D slices kept, 3 km grid | 114 | slices | Pilot log, Output\_files: soil 12, surface 88, hail and storm 14 |
| 6-hourly 3-D slices kept, each grid | 402 | slices | U V T P PB PH PHB QVAPOR, 8 fields on about 50 levels |
| Hours between 3-D files | 6 | h | Design choice (iofields files, stream 7) |
| Restart files and logs kept, per run | 5 | GB | One restart pair at the end of the season, the 1 April d01 restart, and logs |
| Analysis files, total | 0.3 | TB | Assumed: county-day tables, mean-change files, plots |
| Largest share of free disk to use | 0.75 |   | Judgment: writes fail when the quota is reached and no space can be added before March |

**Sheet: Pilot\_compare**

| Which pilot setup to carry forward: P6 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2019 season, 56 counties inside the pilot grid, scored against radar hail size (MESH). |   |   |   |   |   |   |   |
|   | Radar | P1 | P2 | P3 | P4 | P5 | P6 |
| Setup |   | Thompson, MYNN | WSM6, YSU, cumulus scheme on at 3 km | Morrison, YSU | Thompson, MYNN, restarted every 72 h | Morrison, YSU, nudged, 90 s | Morrison, YSU, nudged, 75 s |
| Hail days per county, liability-weighted |   |   |   |   |   |   |   |
| Book (56 counties) | 3.7076 | 2.4412 | 3.8408 | 4.4269 | 3.9269 | 4.3277 | 4.3008 |
| West (6 of 28 counties) | 1.459 | 2.7842 | 3.1217 | 4.3211 | 2.8955 | 4.0648 | 4.2849 |
| Central (27 of 28 counties) | 4.4152 | 3.2312 | 4.6295 | 4.9247 | 4.8189 | 4.9458 | 4.8256 |
| East (23 counties) | 3.6078 | 1.4265 | 3.1638 | 3.8896 | 3.2304 | 3.7021 | 3.7039 |
| Right place, right day (county-days at or above the threshold) |   |   |   |   |   |   |   |
| Hits | 206 | 57 | 35 | 73 | 154 | 118 | 117 |
| Forecast county-days |   | 141 | 209 | 251 | 217 | 240 | 237 |
| Share of radar hail days found |   | 0.2767 | 0.1699 | 0.3544 | 0.7476 | 0.5728 | 0.568 |
| Share of model hail days that were false |   | 0.5957 | 0.8325 | 0.7092 | 0.2903 | 0.5083 | 0.5063 |
| Critical success index (hits / hits + misses + false) |   | 0.1966 | 0.0921 | 0.1901 | 0.5725 | 0.3598 | 0.3589 |
| Time of day of rain (May to July) |   |   |   |   |   |   |   |
| Hour of heaviest rain, CST | 1 | 23 | 16 | 2 | 1 | 2 | 2 |
| Correlation with Stage IV over 24 hours |   | 0.8961 | -0.4473 | 0.9382 | 0.9958 | 0.9591 | 0.9666 |
| Station bias, season (71 sites) |   |   |   |   |   |   |   |
| Daily max T, C |   | 0.92 | -1.23 | 0.06 | -0.01 | 0 | -0.03 |
| Daily min T, C |   | 0.64 | 1.34 | 0.36 | 0.16 | 0.29 | 0.27 |
| Mean dewpoint, C |   | -1.06 | 0.98 | -0.3 | -0.08 | -0.23 | -0.24 |
| July dewpoint, C (does the land dry out?) |   | -1.81 | 1.43 | -0.8 | -0.18 | -0.62 | -0.65 |
| Cost and reliability, 2019 season |   |   |   |   |   |   |   |
| Core-hours charged, including reruns |   | 1719.7 | 1491.1 | 1727.6 | 2280.4 | 1707.2 | 1870.5 |
| Failed jobs |   | 1 | 1 | 2 | 0 | 3 | 0 |
| Can it be used to ask what a warmer climate does? |   |   |   |   |   |   |   |
| Soil carries forward from week to week |   | Yes | Yes | Yes | No, reset every 72 h | Yes | Yes |
| Weather kept in step between paired runs |   | Boundary only | Boundary only | Boundary only | By restarting | Yes, nudged | Yes, nudged |
| Storms resolved on the 3 km grid, no cumulus scheme |   | Yes | No | Yes | Yes | Yes | Yes |
| Verdict |   | Too few, misplaced | Right total, wrong days | Not held to observed weather | Best score, wrong test | Right, but fails at 90 s | USE |
| P4 scores best because it is put back to the observed atmosphere and soil every three days. A changed-climate run treated the same way would be given present-day soil every three days, so it could not dry out or moisten in response to the warming. It also costs the most. |   |   |   |   |   |   |   |
| P2 has the closest total (3.84 against 3.71), but it finds only 17 percent of the radar hail days and puts the heaviest rain in mid-afternoon instead of overnight. The total is right because errors cancel. |   |   |   |   |   |   |   |
| P5 and P6 are the same model. P6 takes 75 s steps, costs about 10 percent more than P5 with its reruns, and did not fail. P5 lost three jobs to fast updrafts, and a warmer climate makes fast updrafts more likely. Their season totals differ by under 1 percent, so a short rerun at another time step … |   |   |   |   |   |   |   |
| Unexplained: the radar column here gives 4.42 (Central) and 3.61 (East) for 2019, but hail\_record\_1998\_2025.xlsx gives 3.67 and 5.52 for nearly the same counties. The ranking of the pilots is not affected, since all six are scored on the same radar column. Absolute bias is uncertain until the … |   |   |   |   |   |   |   |
| West is the weak spot: P6 gives 4.28 days where radar has 1.46. The six West counties in the pilot sit within 10 cells of the grid edge, which explains part of it. The first production season has all 28 West counties well inside and is the real test. |   |   |   |   |   |   |   |
| Mean rain rate by hour, mm per hour, May to July 2019, all land points of the 3 km grid |   |   |   |   |   |   |   |
| Hour, CST | Stage IV | P1 | P2 | P3 | P4 | P5 | P6 |
| 0 | 0.132 | 0.093 | 0.055 | 0.117 | 0.124 | 0.12 | 0.123 |
| 1 | 0.134 | 0.095 | 0.056 | 0.124 | 0.132 | 0.13 | 0.127 |
| 2 | 0.13 | 0.091 | 0.057 | 0.136 | 0.125 | 0.134 | 0.137 |
| 3 | 0.122 | 0.08 | 0.055 | 0.129 | 0.126 | 0.134 | 0.13 |
| 4 | 0.109 | 0.066 | 0.051 | 0.124 | 0.102 | 0.128 | 0.128 |
| 5 | 0.095 | 0.059 | 0.048 | 0.121 | 0.087 | 0.105 | 0.105 |
| 6 | 0.08 | 0.047 | 0.044 | 0.097 | 0.076 | 0.093 | 0.089 |
| 7 | 0.066 | 0.041 | 0.045 | 0.086 | 0.065 | 0.081 | 0.082 |
| 8 | 0.054 | 0.035 | 0.045 | 0.07 | 0.052 | 0.071 | 0.067 |
| 9 | 0.045 | 0.031 | 0.052 | 0.059 | 0.044 | 0.059 | 0.054 |
| 10 | 0.039 | 0.029 | 0.062 | 0.051 | 0.037 | 0.048 | 0.045 |
| 11 | 0.035 | 0.029 | 0.084 | 0.043 | 0.035 | 0.038 | 0.04 |
| 12 | 0.033 | 0.028 | 0.113 | 0.04 | 0.035 | 0.037 | 0.038 |
| 13 | 0.034 | 0.034 | 0.151 | 0.04 | 0.035 | 0.037 | 0.041 |
| 14 | 0.04 | 0.038 | 0.189 | 0.043 | 0.041 | 0.041 | 0.042 |
| 15 | 0.049 | 0.049 | 0.192 | 0.056 | 0.053 | 0.048 | 0.052 |
| 16 | 0.06 | 0.062 | 0.21 | 0.064 | 0.06 | 0.063 | 0.062 |
| 17 | 0.073 | 0.076 | 0.188 | 0.077 | 0.076 | 0.07 | 0.076 |
| 18 | 0.084 | 0.085 | 0.157 | 0.087 | 0.084 | 0.081 | 0.087 |
| 19 | 0.094 | 0.093 | 0.118 | 0.091 | 0.091 | 0.085 | 0.096 |
| 20 | 0.101 | 0.093 | 0.092 | 0.089 | 0.097 | 0.093 | 0.094 |
| 21 | 0.109 | 0.101 | 0.072 | 0.098 | 0.103 | 0.096 | 0.095 |

… (2 more rows in the original file)

**Sheet: Soil\_runup**

| How long the soil needs to settle |   |   |   |   |   |
|---|---|---|---|---|---|
| Book-county mean soil moisture on the 15 km grid, 2018-19, from the pilot log. The reference run started in October 2014. |   |   |   |   |   |
| Start of run | 0-10 cm | 10-40 cm | 40-100 cm | 100-200 cm | Reading |
| Soil moisture on 1 April 2019, m3/m3 |   |   |   |   |   |
| Reference, October 2014 | 0.2558 | 0.2664 | 0.2807 | 0.2864 |   |
| October 2018 | 0.2558 | 0.2664 | 0.2838 | 0.2989 |   |
| January 2019 | 0.2552 | 0.2689 | 0.2928 | 0.307 |   |
| March 2019 | 0.2576 | 0.2815 | 0.3089 | 0.3185 |   |
| Difference from reference on 1 April |   |   |   |   |   |
| October 2018 | 0 | 0 | 0.011 | 0.0436 | Use. Top metre within about 1 percent. The layer below 1 m is still 4 percent too wet, in both climates. |
| January 2019 | -0.0023 | 0.0094 | 0.0431 | 0.0719 | Root zone (40-100 cm) still 4 percent too wet. |
| March 2019 | 0.007 | 0.0567 | 0.1005 | 0.1121 | 10 percent too wet in the root zone. |
| What ERA5 soil looks like |   |   |   |   |   |
| ERA5 soil on 1 March 2019 | 0.2879 | 0.3049 | 0.3192 | 0.3289 | First day of the March run |
| Reference run, same day | 0.2539 | 0.2639 | 0.2729 | 0.2909 |   |
| ERA5 wetter by | 0.1339 | 0.1554 | 0.1697 | 0.1306 | The size of the error if the 3 km grid is opened on ERA5 soil |
| The pilots opened the 3 km grid on 1 April from a wrfinput\_d02 made by real.exe, that is, on ERA5 soil. Their run-up reached the 15 km grid only. In production the 1 April soil of the 15 km run is copied into wrfinput\_d02 (soil\_d01\_to\_d02.py). Otherwise both climates would start the season with the … |   |   |   |   |   |
| Sea surface temperature was also fixed at its first-day value in the pilots (sst\_update = 0). From an October start the Gulf would stay at its October temperature through July. Production reads it every 6 hours (sst\_update = 1). |   |   |   |   |   |
| The pilot run-up from October 2018 cannot be reused. It was shared by all six pilots, so it does not match the P6 setup, and it has the fixed sea temperature. |   |   |   |   |   |

**Sheet: Seasons\_needed**

| How many seasons are needed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Paired: the same season run in both climates. Unpaired: different seasons in each climate. |   |   |   |   |   |   |
| A. The 2024 paired trial: liability-weighted severe-hail days per county per season |   |   |   |   |   |   |
| Season | Region present | Region warmed | Central present | Central warmed | East present | East warmed |
| 2015 | 2.29 | 2.61 | 2.16 | 3.33 | 2.43 | 1.89 |
| 2016 | 5.16 | 5.64 | 5.29 | 4.16 | 5.03 | 7.12 |
| 2017 | 2.81 | 3.43 | 2.57 | 3.25 | 3.05 | 3.61 |
| 2018 | 5.73 | 4.96 | 6.04 | 5.23 | 5.41 | 4.69 |
| 2019 | 4.48 | 5.76 | 5.01 | 7.22 | 3.96 | 4.29 |
| 2020 | 3.07 | 2.47 | 3.17 | 2.19 | 2.98 | 2.75 |
| 2021 | 7.14 | 8.27 | 6.77 | 7.25 | 7.52 | 9.3 |
| 2022 | 3.66 | 3.01 | 4.12 | 3.48 | 3.2 | 2.54 |
| Mean | 4.2925 | 4.5187 | 4.3913 | 4.5137 | 4.1975 | 4.5237 |
|   | Region | Central | East |   |   |   |
| Change seen in the trial | 0.0527 | 0.0279 | 0.0777 |   |   |   |
| SD of the paired difference, share of the present mean | 0.1888 | 0.2739 | 0.2611 |   |   |   |
| Same, from ratios (SD of the log ratio) | 0.188 | 0.2977 | 0.2213 |   |   |   |
| SD of one season, present climate, share of mean | 0.3845 | 0.3794 | 0.4045 |   |   |   |
| 90% range of the trial result, plus or minus | 0.1265 | 0.1835 | 0.1749 |   |   |   |
| SD used for planning | 0.1888 | 0.2739 | 0.2611 |   |   |   |
| SD of one season, radar record 1998-2025 | 0.3711 | 0.4147 | 0.4483 |   |   |   |
| West had no counties in the 2024 grid, so there is no paired figure for it. Cell B22 can be overtyped to test a larger spread. |   |   |   |   |   |   |
| B. Chance of showing the target change, by number of paired seasons |   |   |   |   |   |   |
| Paired seasons | Book | Central | East | Book, if SD is 25% larger | Smallest change shown with the required chance, book |   |
| 6 | 0.4738 | 0.2652 | 0.285 | 0.333 | 0.2262 |   |
| 7 | 0.5604 | 0.3193 | 0.3435 | 0.4011 | 0.2033 |   |
| 8 | 0.6325 | 0.3698 | 0.3977 | 0.4627 | 0.1863 |   |
| 9 | 0.6927 | 0.4169 | 0.4476 | 0.5182 | 0.173 |   |
| 10 | 0.7429 | 0.4607 | 0.4937 | 0.5681 | 0.1622 |   |
| 11 | 0.785 | 0.5014 | 0.5362 | 0.6131 | 0.1532 |   |
| 12 | 0.8202 | 0.5393 | 0.5753 | 0.6536 | 0.1456 |   |
| 13 | 0.8497 | 0.5745 | 0.6114 | 0.6901 | 0.139 |   |
| 14 | 0.8745 | 0.6073 | 0.6446 | 0.7229 | 0.1333 |   |
| 15 | 0.8953 | 0.6377 | 0.6751 | 0.7523 | 0.1282 |   |
| 16 | 0.9126 | 0.6659 | 0.7032 | 0.7788 | 0.1236 |   |
| 17 | 0.9272 | 0.6921 | 0.729 | 0.8026 | 0.1196 |   |
| 18 | 0.9393 | 0.7164 | 0.7527 | 0.8239 | 0.1158 |   |
| 19 | 0.9495 | 0.7389 | 0.7745 | 0.8431 | 0.1125 |   |
| 20 | 0.958 | 0.7598 | 0.7944 | 0.8602 | 0.1094 |   |
| 21 | 0.9651 | 0.7791 | 0.8127 | 0.8756 | 0.1065 |   |
| 22 | 0.971 | 0.7969 | 0.8295 | 0.8893 | 0.1039 |   |
| 23 | 0.9759 | 0.8134 | 0.8448 | 0.9016 | 0.1014 |   |
| 24 | 0.98 | 0.8286 | 0.8588 | 0.9125 | 0.0991 |   |
| 25 | 0.9835 | 0.8427 | 0.8717 | 0.9223 | 0.097 |   |
| 26 | 0.9863 | 0.8556 | 0.8834 | 0.931 | 0.095 |   |
| 27 | 0.9887 | 0.8676 | 0.8941 | 0.9388 | 0.0931 |   |
| 28 | 0.9906 | 0.8786 | 0.9038 | 0.9457 | 0.0913 |   |
| 29 | 0.9922 | 0.8888 | 0.9127 | 0.9519 | 0.0896 |   |
| 30 | 0.9936 | 0.8981 | 0.9208 | 0.9574 | 0.088 |   |
| 31 | 0.9947 | 0.9067 | 0.9282 | 0.9623 | 0.0865 |   |
| 32 | 0.9956 | 0.9146 | 0.9349 | 0.9666 | 0.0851 |   |
| 33 | 0.9964 | 0.9218 | 0.941 | 0.9704 | 0.0837 |   |
| 34 | 0.997 | 0.9285 | 0.9466 | 0.9739 | 0.0824 |   |
| 35 | 0.9975 | 0.9346 | 0.9516 | 0.9769 | 0.0812 |   |
| 36 | 0.998 | 0.9403 | 0.9562 | 0.9796 | 0.08 |   |
| 37 | 0.9983 | 0.9454 | 0.9604 | 0.982 | 0.0788 |   |
| 38 | 0.9986 | 0.9501 | 0.9642 | 0.9841 | 0.0778 |   |
| 39 | 0.9989 | 0.9545 | 0.9676 | 0.9859 | 0.0767 |   |
| 40 | 0.9991 | 0.9584 | 0.9707 | 0.9876 | 0.0757 |   |
| Result | Book | Central | East | Book, if SD is 25% larger |   |   |

… (15 more rows in the original file)

**Sheet: Season\_choice**

| Which seasons, and in what order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All 28 seasons with radar data and ERA5 from the October before. Selection is by even spacing, not by hail. |   |   |   |   |   |   |   |   |   |
| Season | Record no. | Region | West | Central | East | Run order | In planned set | High-side run | Note |
| 1998 | 1 | 4.08 | 4.17 | 4.75 | 3.13 | 6 | 1 | 0 |   |
| 1999 | 2 | 1.42 | 1.21 | 1.38 | 1.86 |   | 0 | 0 |   |
| 2000 | 3 | 3.42 | 3.83 | 3.56 | 2.47 | 13 | 1 | 0 |   |
| 2001 | 4 | 2.67 | 2.2 | 2.64 | 3.62 | 2 | 1 | 1 |   |
| 2002 | 5 | 3.5 | 2.27 | 4.13 | 5.08 | 17 | 0 | 0 | Reserve pair 17 |
| 2003 | 6 | 3.2 | 2.81 | 3.86 | 3.18 | 10 | 1 | 0 |   |
| 2004 | 7 | 1.97 | 1.64 | 1.77 | 2.82 |   | 0 | 0 |   |
| 2005 | 8 | 2.65 | 2.21 | 3.71 | 2.25 | 5 | 1 | 0 |   |
| 2006 | 9 | 3.25 | 3.14 | 3.55 | 3.11 |   | 0 | 0 |   |
| 2007 | 10 | 1.46 | 1.62 | 1.37 | 1.27 | 14 | 1 | 0 |   |
| 2008 | 11 | 2.36 | 2.69 | 2.3 | 1.77 | 8 | 1 | 0 |   |
| 2009 | 12 | 1.93 | 1.62 | 1.79 | 2.7 |   | 0 | 0 |   |
| 2010 | 13 | 1.88 | 1.8 | 1.95 | 1.93 | 3 | 1 | 1 |   |
| 2011 | 14 | 2.66 | 2.36 | 2.29 | 3.67 |   | 0 | 0 |   |
| 2012 | 15 | 4.13 | 3.64 | 4.12 | 5.07 | 12 | 1 | 0 |   |
| 2013 | 16 | 2.85 | 2.32 | 3.38 | 3.25 |   | 0 | 0 |   |
| 2014 | 17 | 3.12 | 3.05 | 2.84 | 3.6 | 4 | 1 | 1 |   |
| 2015 | 18 | 2.36 | 2.08 | 1.98 | 3.35 | 15 | 1 | 0 |   |
| 2016 | 19 | 4.58 | 4.39 | 4.47 | 5.09 |   | 0 | 0 |   |
| 2017 | 20 | 2.89 | 3.13 | 2.25 | 3.18 | 9 | 1 | 0 |   |
| 2018 | 21 | 5.21 | 4.16 | 6.67 | 5.48 |   | 0 | 0 |   |
| 2019 | 22 | 4.15 | 3.72 | 3.67 | 5.52 | 1 | 1 | 1 | First season. Can be checked against pilot P6. |
| 2020 | 23 | 2.8 | 2.82 | 3.16 | 2.31 | 18 | 0 | 0 | Reserve pair 18 |
| 2021 | 24 | 5.95 | 5.01 | 5.53 | 8.23 | 11 | 1 | 0 |   |
| 2022 | 25 | 3.42 | 2.94 | 4.24 | 3.36 | 7 | 1 | 0 |   |
| 2023 | 26 | 1.6 | 1.49 | 1.56 | 1.87 |   | 0 | 0 |   |
| 2024 | 27 | 1.73 | 1.34 | 2.01 | 2.16 | 16 | 1 | 0 |   |
| 2025 | 28 | 3.06 | 2.85 | 3.65 | 2.74 |   | 0 | 0 |   |
|   |   | Region | West | Central | East | Mean season |   |   |   |
| All 28 seasons, mean |   | 3.0107 | 2.7325 | 3.1636 | 3.3596 | 2011.5 |   |   |   |
| Planned set, mean |   | 3.0919 | 2.89 | 3.1738 | 3.3806 | 2011 |   |   |   |
| Planned against all |   | 0.027 | 0.0576 | 0.0032 | 0.0062 | -0.5 |   |   |   |
| High-side set, mean |   | 2.955 | 2.6925 | 2.775 | 3.6675 | 2011 |   |   |   |
| Rule: one season every 1.75 years through 1998-2025. Of the evenly spaced sets that include 2019, this one has zone means closest to the 28-season record. The run order spreads early and late, quiet and active seasons through each batch, so the set stays balanced if the work has to stop early. |   |   |   |   |   |   |   |   |   |

**Sheet: Climate\_change**

| The change added to the weather |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change 2036-2065 minus 1985-2014, SSP2-4.5, April to July, from cmip6\_change\_southern\_plains.xlsx. |   |   |   |   |   |   |   |   |   |   |
| Model | 2 m temperature, C | 850 hPa specific humidity, % | 500 hPa temperature, C | Freezing level, m | Most-unstable CAPE, % | Most-unstable CIN, J/kg (negative = stronger cap) | 0-6 km shear, % | Centre | Days per year | In high-side set |
| ACCESS-ESM1-5 | 2.3 | 6 | 2.2 | 340 | 4 | -14 | -4 | CSIRO, Australia | 365/366 | 0 |
| CanESM5 | 3.3 | 19 | 3.3 | 520 | 27 | -16 | -5 | CCCma, Canada | 365 | 1 |
| CESM2 | 2.6 | 14 | 2.7 | 420 | 18 | -12 | -4 | NCAR, USA | 365 | 0 |
| CNRM-ESM2-1 | 2 | 11 | 2 | 310 | 14 | -8 | -2 | CNRM-CERFACS, France | 365/366 | 0 |
| EC-Earth3 | 2.3 | 15 | 2.4 | 370 | 21 | -8 | -3 | EC-Earth consortium | 365/366 | 0 |
| GFDL-ESM4 | 1.7 | 7 | 1.6 | 250 | 7 | -9 | -3 | NOAA-GFDL, USA | 365 | 0 |
| HadGEM3-GC31-LL | 3.4 | 16 | 3.4 | 530 | 19 | -20 | -6 | Met Office, UK | 360 | 1 |
| MIROC6 | 1.5 | 11 | 1.6 | 240 | 19 | -4 | -2 | MIROC, Japan | 365/366 | 0 |
| MPI-ESM1-2-HR | 1.6 | 10 | 1.7 | 260 | 14 | -6 | -1 | MPI-M, Germany | 365/366 | 0 |
| MRI-ESM2-0 | 1.6 | 9 | 1.7 | 255 | 12 | -5 | -3 | MRI, Japan | 365/366 | 0 |
| NorESM2-MM | 1.4 | 5 | 1.4 | 215 | 6 | -7 | -2 | NCC, Norway | 365 | 0 |
| UKESM1-0-LL | 3.6 | 18 | 3.6 | 560 | 22 | -21 | -5 | Met Office / NERC, UK | 360 | 1 |
| All 12 models, mean | 2.275 | 11.75 | 2.3 | 355.833 | 15.25 | -10.8333 | -3.3333 |   |   |   |
| The three requested models, mean | 3.4333 | 17.6667 | 3.4333 | 536.667 | 22.6667 | -19 | -5.3333 |   |   |   |
| The other nine, mean | 1.8889 | 9.7778 | 1.9222 | 295.556 | 12.7778 | -8.1111 | -2.6667 |   |   |   |
| Three models against all 12 | 0.5092 | 0.5035 | 0.4928 | 0.5082 | 0.4863 | 0.7538 | 0.6 |   |   |   |
| Rank of the coolest of the three, warmest = 1 | 3 |   |   |   |   |   |   |   |   |   |
| Baseline |   |   |   |   |   |   |   |   |   |   |
| Centre of the table baseline, 1985-2014 | 1999.5 |   |   |   |   |   |   |   |   |   |
| Centre of the radar record and season set, 1998-2025 | 2011.5 |   |   |   |   |   |   |   |   |   |
| Centre of the future period, 2036-2065 | 2050.5 |   |   |   |   |   |   |   |   |   |
| Years of change to add | 39 |   |   |   |   |   |   |   |   |   |
| Share of the tabulated change (if warming is steady) | 0.7647 |   |   |   |   |   |   |   |   |   |
| Rough all-12 warming on the 1998-2025 baseline, C | 1.7397 |   |   |   |   |   |   |   |   |   |
| Rough high-side warming on the same baseline, C | 2.6255 |   |   |   |   |   |   |   |   |   |
| The tabulated change starts from 1985-2014. Our seasons run from 1998 to 2025 and are already warmer than that. Adding the tabulated change to them would count about 12 years of warming twice. The monthly changes must be recomputed as 2036-2065 minus 1998-2025 from the monthly means on disk. The … |   |   |   |   |   |   |   |   |   |   |
| Why not drive with the three models directly: they are the three warmest of the twelve, HadGEM3-GC31-LL and UKESM1-0-LL come from the same model family, and both use a 360-day year, which WRF cannot read without altering the dates. |   |   |   |   |   |   |   |   |   |   |
| The greenhouse gas table for the changed runs is moved by the same number of years, so that a 2019 season sees 2058 gases. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Grid**

| The 3 km grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grid positions are computed live from the projection in namelist.wps. Change the grid on Inputs and the margins move. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| True latitudes |   | 33 |   | Result |   |   | Pilot grid | New grid |   |   |   |   |   |   |
|   |   | 40 |   | Counties inside |   |   | 56 | 79 |   | Size, km | 810 x 720 |   |   |   |
| Reference latitude |   | 36.6 |   | Share of 2026 liability inside |   |   | 0.6032 | 1 |   | Columns, new / pilot | 2.3723 |   |   |   |
| Reference longitude |   | -98 |   | Fewest clear cells, west side |   |   |   | 42.309 |   | Sizes fit nest ratio | Yes |   |   |   |
| Cone constant |   | 0.5952 |   | Fewest clear cells, east side |   |   |   | 27.8384 |   |   |   |   |   |   |
| F |   | 2.0267 |   | Fewest clear cells, south side |   |   |   | 40.6279 |   |   |   |   |   |   |
| Rho at reference, km |   | 8576.05 |   | Fewest clear cells, north side |   |   |   | 27.3577 |   |   |   |   |   |   |
|   |   |   |   | Meets the distance wanted on all sides |   |   |   | Yes |   |   |   |   |   |   |
| Code | State | County | Zone | Lat | Lon | Liability \$ | i on 15 km | j on 15 km | i on new 3 km | j on new 3 km | Cells clear, new grid | Cells to pilot edge | In pilot | In new grid |
| OK-101 | OK | Garfield | East | 36.38 | -97.78 | 19030000 | 101.31 | 78.3739 | 204.552 | 124.87 | 55.4482 | 69.8697 | 1 | 1 |
| OK-102 | OK | Grant | East | 36.8 | -97.79 | 9519000 | 101.244 | 81.481 | 204.22 | 140.405 | 55.7799 | 74.5952 | 1 | 1 |
| OK-103 | OK | Kay | East | 36.82 | -97.14 | 16591000 | 105.093 | 81.6503 | 223.466 | 141.252 | 36.5343 | 56.5343 | 1 | 1 |
| OK-104 | OK | Noble | East | 36.39 | -97.23 | 13340000 | 104.586 | 78.4648 | 220.928 | 125.324 | 39.072 | 59.072 | 1 | 1 |
| OK-105 | OK | Payne | East | 36.08 | -96.98 | 4306000 | 106.099 | 76.1853 | 228.493 | 113.927 | 31.5066 | 51.5066 | 1 | 1 |
| OK-106 | OK | Logan | East | 35.92 | -97.44 | 18202000 | 103.355 | 74.979 | 214.776 | 107.895 | 45.2239 | 52.8952 | 1 | 1 |
| OK-107 | OK | Kingfisher | East | 35.95 | -97.94 | 13481000 | 100.359 | 75.1913 | 199.797 | 108.957 | 60.2032 | 53.9567 | 1 | 1 |
| OK-108 | OK | Blaine | East | 35.88 | -98.43 | 13508000 | 97.4223 | 74.6791 | 185.112 | 106.395 | 74.8883 | 51.3955 | 1 | 1 |
| OK-109 | OK | Major | East | 36.31 | -98.54 | 6070000 | 96.7808 | 77.8636 | 181.904 | 122.318 | 78.0961 | 67.318 | 1 | 1 |
| OK-110 | OK | Alfalfa | East | 36.73 | -98.32 | 8292000 | 98.1026 | 80.9649 | 188.513 | 137.825 | 71.4868 | 77.1755 | 1 | 1 |
| OK-111 | OK | Woods | Central | 36.77 | -98.87 | 10390000 | 94.8443 | 81.281 | 172.221 | 139.405 | 87.7786 | 62.2214 | 1 | 1 |
| OK-112 | OK | Woodward | Central | 36.42 | -99.26 | 9195000 | 92.4993 | 78.7174 | 160.497 | 126.587 | 99.5034 | 50.4966 | 1 | 1 |
| OK-113 | OK | Harper | Central | 36.79 | -99.67 | 8100000 | 90.1063 | 81.4914 | 148.532 | 140.457 | 89.5428 | 38.5317 | 1 | 1 |
| OK-114 | OK | Ellis | Central | 36.22 | -99.75 | 8707000 | 89.5558 | 77.2837 | 145.779 | 119.418 | 109.418 | 35.7789 | 1 | 1 |
| OK-115 | OK | Dewey | Central | 35.99 | -99.01 | 12938000 | 93.9541 | 75.5189 | 167.771 | 110.594 | 92.2294 | 55.5944 | 1 | 1 |
| OK-116 | OK | Custer | Central | 35.64 | -99 | 14400000 | 93.9871 | 72.9289 | 167.935 | 97.6444 | 87.6444 | 42.6444 | 1 | 1 |
| OK-117 | OK | Roger Mills | Central | 35.69 | -99.7 | 5890000 | 89.7849 | 73.3578 | 146.925 | 99.789 | 89.789 | 36.9246 | 1 | 1 |
| OK-118 | OK | Beckham | Central | 35.27 | -99.68 | 6190000 | 89.8508 | 70.2485 | 147.254 | 84.2424 | 74.2424 | 29.2424 | 1 | 1 |
| OK-119 | OK | Washita | Central | 35.29 | -98.99 | 7164000 | 94.0206 | 70.3387 | 168.103 | 84.6933 | 74.6933 | 29.6933 | 1 | 1 |
| OK-120 | OK | Caddo | East | 35.17 | -98.38 | 5285000 | 97.7013 | 69.4245 | 186.507 | 80.1223 | 70.1223 | 25.1223 | 1 | 1 |
| OK-121 | OK | Canadian | East | 35.54 | -97.98 | 8822000 | 100.12 | 72.1578 | 198.602 | 93.7888 | 61.3979 | 38.7888 | 1 | 1 |
| OK-122 | OK | Kiowa | Central | 34.92 | -98.98 | 12693000 | 94.0531 | 67.6001 | 168.266 | 71.0004 | 61.0004 | 16.0004 | 1 | 1 |
| OK-123 | OK | Grady | East | 35.02 | -97.88 | 4140000 | 100.727 | 68.3103 | 201.636 | 74.5516 | 58.3636 | 19.5516 | 1 | 1 |
| OK-124 | OK | Jackson | Central | 34.59 | -99.41 | 5718000 | 91.4081 | 65.1902 | 155.041 | 58.9511 | 48.9511 | 3.9511 | 1 | 1 |
| OK-125 | OK | Tillman | Central | 34.37 | -98.92 | 7324000 | 94.3783 | 63.5256 | 169.891 | 50.6279 | 40.6279 | -4.3721 | 0 | 1 |
| OK-126 | OK | Beaver | Central | 36.75 | -100.48 | 10207000 | 85.3009 | 81.2991 | 124.504 | 139.495 | 90.5047 | 14.5044 | 1 | 1 |
| OK-127 | OK | Texas | West | 36.75 | -101.49 | 13780000 | 79.3168 | 81.4847 | 94.5839 | 140.423 | 84.5839 | -15.4161 | 0 | 1 |
| OK-128 | OK | Cimarron | West | 36.75 | -102.52 | 17958000 | 73.2165 | 81.7386 | 64.0827 | 141.693 | 54.0827 | -45.9173 | 0 | 1 |
| KS-129 | KS | Sumner | East | 37.24 | -97.48 | 11032000 | 103.063 | 84.7431 | 213.314 | 156.716 | 46.6859 | 58.2843 | 1 | 1 |
| KS-130 | KS | Harper | East | 37.19 | -98.08 | 13330000 | 99.5285 | 84.3651 | 195.642 | 154.826 | 64.3576 | 60.1744 | 1 | 1 |
| KS-131 | KS | Barber | Central | 37.23 | -98.68 | 7314000 | 95.9943 | 84.675 | 177.971 | 156.375 | 73.6249 | 58.6249 | 1 | 1 |
| KS-132 | KS | Comanche | Central | 37.19 | -99.27 | 10230000 | 92.515 | 84.4143 | 160.575 | 155.071 | 74.9285 | 50.5748 | 1 | 1 |
| KS-133 | KS | Clark | Central | 37.23 | -99.82 | 16007000 | 89.2793 | 84.7622 | 144.397 | 156.811 | 73.1889 | 34.3966 | 1 | 1 |
| KS-134 | KS | Meade | Central | 37.24 | -100.37 | 10200000 | 86.042 | 84.9067 | 128.21 | 157.533 | 72.4666 | 18.2098 | 1 | 1 |
| KS-135 | KS | Seward | West | 37.19 | -100.85 | 15570000 | 83.2048 | 84.6136 | 114.024 | 156.068 | 73.9322 | 4.0241 | 1 | 1 |
| KS-136 | KS | Stevens | West | 37.19 | -101.31 | 9191000 | 80.495 | 84.7003 | 100.475 | 156.501 | 73.4985 | -9.525 | 0 | 1 |
| KS-137 | KS | Morton | West | 37.19 | -101.8 | 38203000 | 77.609 | 84.8069 | 86.0448 | 157.035 | 72.9654 | -23.9552 | 0 | 1 |
| KS-138 | KS | Kingman | East | 37.56 | -98.14 | 11829000 | 99.1788 | 87.1031 | 193.894 | 168.516 | 61.4845 | 46.4845 | 1 | 1 |
| KS-139 | KS | Pratt | Central | 37.65 | -98.74 | 6928000 | 95.6647 | 87.7851 | 176.324 | 171.925 | 58.0745 | 43.0745 | 1 | 1 |
| KS-140 | KS | Kiowa | Central | 37.56 | -99.29 | 7632000 | 92.4338 | 87.1532 | 160.169 | 168.766 | 61.234 | 46.234 | 1 | 1 |
| KS-141 | KS | Ford | Central | 37.69 | -99.89 | 13006000 | 88.9339 | 88.1731 | 142.669 | 173.865 | 56.1347 | 32.6693 | 1 | 1 |
| KS-142 | KS | Gray | Central | 37.74 | -100.44 | 10066000 | 85.7235 | 88.6153 | 126.618 | 176.077 | 53.9233 | 16.6177 | 1 | 1 |
| KS-143 | KS | Haskell | West | 37.56 | -100.87 | 7929000 | 83.1686 | 87.3534 | 113.843 | 169.767 | 60.2329 | 3.843 | 1 | 1 |
| KS-144 | KS | Grant | West | 37.56 | -101.31 | 18665000 | 80.5891 | 87.4362 | 100.946 | 170.181 | 59.8188 | -9.0544 | 0 | 1 |
| KS-145 | KS | Stanton | West | 37.56 | -101.78 | 17711000 | 77.8342 | 87.5377 | 87.1711 | 170.689 | 59.3113 | -22.8289 | 0 | 1 |
| KS-146 | KS | Sedgwick | East | 37.68 | -97.46 | 8493000 | 103.162 | 87.9993 | 213.812 | 172.996 | 46.1882 | 42.0035 | 1 | 1 |
| KS-147 | KS | Reno | East | 37.95 | -98.09 | 7970000 | 99.4748 | 89.9886 | 195.374 | 182.943 | 47.0568 | 32.0568 | 1 | 1 |
| KS-148 | KS | Stafford | Central | 38.03 | -98.72 | 8364000 | 95.8029 | 90.5961 | 177.015 | 185.981 | 44.0194 | 29.0194 | 1 | 1 |
| KS-149 | KS | Edwards | Central | 37.89 | -99.31 | 9021000 | 92.3497 | 89.5964 | 159.749 | 180.982 | 49.0178 | 34.0178 | 1 | 1 |

… (31 more rows in the original file)

**Sheet: Core\_hours**

| Core-hour budget |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rates come from the job records. The charge is nodes x 128 x hours. |   |   |   |   |   |   |
| A. Balance | Core-hours |   |   |   |   |   |
| Awarded | 205000 |   |   |   |   |   |
| Charged through 30 September (letter) | -14788 |   |   |   |   |   |
| Charged since 1 October (P6 and the scaling tests) | -1941.9 |   |   |   |   |   |
| Balance today | 188270 |   |   |   |   |   |
| Check: job records before October less the letter | 0.4 |   |   |   |   |   |
| B. Rates from the pilots | Value | Basis |   |   |   |   |
| 15 km grid alone, core-h per day at 90 s | 2.4172 | Runs to 31 July of 304, 212 and 153 days |   |   |   |   |
| 15 km grid at the production time step, with nudging | 3.0457 |   |   |   |   |   |
| Pilot P6, both grids, core-h per day at 75 s | 15.332 | One clean job, 122 days |   |   |   |   |
| 3 km share of P6 | 12.2863 |   |   |   |   |   |
| Columns in the new 3 km grid, relative to the pilot | 2.3723 |   |   |   |   |   |
| 3 km grid, new size, production time step | 30.0208 |   |   |   |   |   |
| C. Cost of one run (365-day year) | Core-hours | Nodes | Hours | Within limit? |   |   |
| Run-up, 1 October to 1 April, 15 km grid | 554.31 | 1 | 4.3305 | Yes |   |   |
| Season, 1 April to 1 August, 15 km and 3 km | 4050.65 | 2 | 15.8228 | Yes |   |   |
| Preparation jobs | 64 |   |   |   |   |   |
| One run | 4668.96 |   |   |   |   |   |
| One pair | 9337.91 |   |   |   |   |   |
| Season job on one node, hours | 31.6457 |   |   | Over the 24 h limit |   |   |
| Cost of the request's figure, about 1,700, as a share of one run | 0.3641 |   |   |   |   |   |
| D. The plan | Runs | Core-hours | Share of balance |   |   |   |
| Paired seasons, both climates | 32 | 149431 | 0.7937 |   |   |   |
| High-side runs | 4 | 18675.8 | 0.0992 |   |   |   |
| Total | 36 | 168107 | 0.8929 |   |   |   |
| Left in reserve |   | 20163.3 | 0.1071 | Meets the reserve wanted |   |   |
| Extra pairs the reserve could pay for |   | 2 |   |   |   |   |
| Node-hours needed, and days if all four nodes ran without a break |   | 1313.33 | 13.6806 |   |   |   |
| E. Other designs, all on the new grid | Seasons run | Core-hours | Share of balance | Fits? | Chance of showing the target | Comment |
| Request as costed (pilot grid, no run-up) | 60 | 102000 | 0.5418 | Yes | 0.4579 | Leaves out 40 percent of the liability and the soil run-up |
| Request on a grid that covers the book, with run-up | 60 | 280137 | 1.488 | NO | 0.4579 | Over the balance |
| Unpaired seasons, enough of them | 154 | 719019 | 3.8191 | NO | 0.8 | What simulating a separate 2050 would take |
| Paired, bare minimum | 24 | 112055 | 0.5952 | Yes | 0.8202 | Meets the test only if the trial spread is right |
| Paired, 18 seasons, no high-side runs | 36 | 168082 | 0.8928 | Yes | 0.9393 | The fallback if the spread proves larger |
| Recommended | 36 | 168107 | 0.8929 | Yes | 0.9126 | Pairs, plus high-side runs on the three requested models |

**Sheet: Disk**

| Disk budget |   |   |   |   |
|---|---|---|---|---|
| Sizes scale from the pilot log, sheet Output\_files: 1,664 slices make a 183.2 MB hourly file on the pilot grid. |   |   |   |   |
| A. Space on /project | TB |   |   |   |
| Free at 30 September | 12 |   |   |   |
| Pilot P6 output, written after the letter | -0.7899 |   |   |   |
| Available | 11.2101 |   |   |   |
| B. Size of one slice | MB |   |   |   |
| 3 km grid, new size | 0.2612 |   |   |   |
| 15 km grid | 0.128 |   |   |   |
| C. Kept from one run | Slices | Files or times | MB each | GB |
| 3 km, hourly, 2-D fields (hail, storm, surface) | 114 | 2941 | 29.7743 | 87.5662 |
| 3 km, 3-D fields for CAPE, cap, freezing level, shear | 402 | 491 | 104.993 | 51.5518 |
| 15 km, season, 3-hourly, 2-D | 114 | 981 | 14.5925 | 14.3153 |
| 15 km, season, 3-D | 402 | 491 | 51.4579 | 25.2658 |
| 15 km, run-up, daily, 2-D | 114 | 183 | 14.5925 | 2.6704 |
| Restart files and logs kept |   |   |   | 5 |
| One run |   |   |   | 186.37 |
| D. The plan | Runs | TB | Share of available |   |
| All runs | 36 | 6.7093 | 0.5985 |   |
| Analysis files |   | 0.3 | 0.0268 |   |
| Total |   | 7.0093 | 0.6253 | Within limit |
| Left free |   | 4.2008 | 0.3747 |   |
| E. If every field were kept, as in the pilots | GB per run | Runs that fit | TB for the plan |   |
| Full hourly 3 km files and 3-hourly 15 km files | 1487.11 | 7 | 53.536 |   |
| F. Working space on /scratch, per run (estimates) | GB |   |   |   |
| met\_em files, both grids | 82.4478 |   |   |   |
| Boundary, nudging and lower-boundary files | 89.5763 |   |   |   |
| Restart files in the season, every 5 days | 74.539 |   |   |   |
| Output before copying | 186.37 |   |   |   |
| One batch of four pairs, TB (scratch limit 15) | 3.4635 |   |   |   |
| /scratch deletes files older than 14 days every Sunday. Each season is staged, run, checked and copied to /project inside one week. Nothing is written straight to /project by WRF. |   |   |   |   |
| The hail fields must stay in the main hourly history file. WRF resets the hourly maxima each time it writes that file, so moving them to another stream at another interval would corrupt the hail count. |   |   |   |   |

**Sheet: Run\_list**

| Run list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order, cost, disk and dates. Rows beyond the numbers chosen on Inputs show as spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run names: HX27-P = present, HX27-C = changed (mean of 12 models), HX27-H = high side (mean of the three requested models). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Run | Season | Climate | Run-up from | Season from | Run-up days | Run-up core-h | Season core-h | Run core-h | Balance after | Batch | Run-up start | Season job start | Disk, GB | Disk total, TB |
| 1 | HX27-P19 | 2019 | Present | 2018-10-01 | 2019-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 183601 | 0 | 2026-11-02 | 2026-11-03 | 186.37 | 0.1864 |
| 2 | HX27-C19 | 2019 | Changed | 2018-10-01 | 2019-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 178932 | 0 | 2026-11-02 | 2026-11-03 | 186.37 | 0.3727 |
| 3 | HX27-P01 | 2001 | Present | 2000-10-01 | 2001-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 174263 | 1 | 2026-11-09 | 2026-11-10 | 186.37 | 0.5591 |
| 4 | HX27-C01 | 2001 | Changed | 2000-10-01 | 2001-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 169594 | 1 | 2026-11-09 | 2026-11-10 | 186.37 | 0.7455 |
| 5 | HX27-P10 | 2010 | Present | 2009-10-01 | 2010-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 164925 | 1 | 2026-11-09 | 2026-11-11 | 186.37 | 0.9318 |
| 6 | HX27-C10 | 2010 | Changed | 2009-10-01 | 2010-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 160256 | 1 | 2026-11-09 | 2026-11-11 | 186.37 | 1.1182 |
| 7 | HX27-P14 | 2014 | Present | 2013-10-01 | 2014-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 155587 | 1 | 2026-11-09 | 2026-11-12 | 186.37 | 1.3046 |
| 8 | HX27-C14 | 2014 | Changed | 2013-10-01 | 2014-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 150918 | 1 | 2026-11-09 | 2026-11-12 | 186.37 | 1.491 |
| 9 | HX27-P05 | 2005 | Present | 2004-10-01 | 2005-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 146249 | 1 | 2026-11-09 | 2026-11-13 | 186.37 | 1.6773 |
| 10 | HX27-C05 | 2005 | Changed | 2004-10-01 | 2005-04-01 | 182 | 554.31 | 4050.65 | 4668.96 | 141581 | 1 | 2026-11-09 | 2026-11-13 | 186.37 | 1.8637 |

… (the rest is in the original file)

## run\_files\_2019/changed/namelist.input.1\_real

[Open the file](output/run_files_2019/changed/namelist.input.1_real) · 1_REAL file, 5 KB

```
! HX27-C19  (changed climate)  WRF v4.5.2
! STEP 1, real.exe only. d01 1 Oct 2018 - 1 Aug 2019 12Z, d02 1 Apr - 1 Aug 2019 12Z
! Changed climate: met_em files carry the 12-model mean change. Link CAMtr_volume_mixing_ratio.SSP245_plus39 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2018, 2019,
 start_month                         = 10, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 08, 08,
 end_day                             = 01, 01,
 end_hour                            = 12, 12,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 180, 60,
 frames_per_outfile                  = 8, 24,
 restart                             = .false.,
 restart_interval                    = 7200,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/changed/namelist.input.2\_runup

[Open the file](output/run_files_2019/changed/namelist.input.2_runup) · 2_RUNUP file, 5 KB

```
! HX27-C19  (changed climate)  WRF v4.5.2
! STEP 2, wrf.exe. Run-up, 15 km grid only, 1 Oct 2018 - 1 Apr 2019. 1 node
! Changed climate: met_em files carry the 12-model mean change. Link CAMtr_volume_mixing_ratio.SSP245_plus39 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2018, 2019,
 start_month                         = 10, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 04, 04,
 end_day                             = 01, 01,
 end_hour                            = 00, 00,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 1440, 60,
 frames_per_outfile                  = 31, 24,
 restart                             = .false.,
 restart_interval                    = 10080,
 iofields_filename                   = "iofields_d01.txt", "iofields_d02.txt",
 ignore_iofields_warning             = .true.,
 auxhist7_outname                    = "wrf3d_d<domain>_<date>",
 auxhist7_interval                   = 0, 0,
 frames_per_auxhist7                 = 4, 4,
 io_form_auxhist7                    = 2,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 1,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/changed/namelist.input.3\_season

[Open the file](output/run_files_2019/changed/namelist.input.3_season) · 3_SEASON file, 5 KB

```
! HX27-C19  (changed climate)  WRF v4.5.2
! STEP 4, wrf.exe. Season, 15 km + 3 km, 1 Apr - 1 Aug 2019 12Z. 2 nodes. Run soil_d01_to_d02.py (step 3) first
! Changed climate: met_em files carry the 12-model mean change. Link CAMtr_volume_mixing_ratio.SSP245_plus39 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2019, 2019,
 start_month                         = 04, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 08, 08,
 end_day                             = 01, 01,
 end_hour                            = 12, 12,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 180, 60,
 frames_per_outfile                  = 8, 24,
 restart                             = .true.,
 restart_interval                    = 7200,
 override_restart_timers             = .true.,
 write_hist_at_0h_rst                = .true.,
 iofields_filename                   = "iofields_d01.txt", "iofields_d02.txt",
 ignore_iofields_warning             = .true.,
 auxhist7_outname                    = "wrf3d_d<domain>_<date>",
 auxhist7_interval                   = 360, 360,
 frames_per_auxhist7                 = 4, 4,
 io_form_auxhist7                    = 2,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/iofields\_d01.txt

[Open the file](output/run_files_2019/iofields_d01.txt) · text, 1 KB

```
-:h:0:U,V,W,T,THM,P,PB,PH,PHB,P_HYD,QVAPOR
-:h:0:QCLOUD,QRAIN,QICE,QSNOW,QGRAUP,QHAIL
-:h:0:QNICE,QNSNOW,QNRAIN,QNGRAUPEL,QNCLOUD,QNHAIL
-:h:0:CLDFRA,RTHRATEN,RTHRATLW,RTHRATSW,REFL_10CM,H_DIABATIC
-:h:0:EL_PBL,TKE_PBL,QKE,EXCH_H,EXCH_M
-:h:0:RUBLTEN,RVBLTEN,RTHBLTEN,RQVBLTEN,RTHCUTEN,RQVCUTEN
-:h:0:RUNDGDTEN,RVNDGDTEN,RTHNDGDTEN,RPHNDGDTEN,RQVNDGDTEN
+:h:7:U,V,T,P,PB,PH,PHB,QVAPOR
```

## run\_files\_2019/iofields\_d02.txt

[Open the file](output/run_files_2019/iofields_d02.txt) · text, 1 KB

```
-:h:0:U,V,W,T,THM,P,PB,PH,PHB,P_HYD,QVAPOR
-:h:0:QCLOUD,QRAIN,QICE,QSNOW,QGRAUP,QHAIL
-:h:0:QNICE,QNSNOW,QNRAIN,QNGRAUPEL,QNCLOUD,QNHAIL
-:h:0:CLDFRA,RTHRATEN,RTHRATLW,RTHRATSW,REFL_10CM,H_DIABATIC
-:h:0:EL_PBL,TKE_PBL,QKE,EXCH_H,EXCH_M
-:h:0:RUBLTEN,RVBLTEN,RTHBLTEN,RQVBLTEN,RTHCUTEN,RQVCUTEN
-:h:0:RUNDGDTEN,RVNDGDTEN,RTHNDGDTEN,RPHNDGDTEN,RQVNDGDTEN
+:h:7:U,V,T,P,PB,PH,PHB,QVAPOR
```

## run\_files\_2019/LAUNCH\_NOTE\_2019.txt

[Open the file](output/run_files_2019/LAUNCH_NOTE_2019.txt) · text, 4 KB

```
LAUNCH NOTE: HX27, first season (2019)                                      23 October 2026
To: Caleb Mitchell     From: Simulation lead, Atmospheric Perils      WRF 4.5.2

2019 is run twice. P19 = ERA5 as it is. C19 = the same weather plus the mean change of 12 CMIP6
models. Setup is pilot P6 (nudged d01, 75 s) on a wider 3 km grid, 271 x 241. P and C namelists
are the same; only run directory, met_em files and gas table differ. Run on /scratch.

BEFORE 2 NOV, for C19 (no HX24 warming code was in my folder; tell me now if you have none)
 a. Change = 2036-2065 minus 1998-2025 (historical + SSP2-4.5), by calendar month, equal mean of
    all 12 models. Do NOT use the 1985-2014 base: our seasons already hold part of that warming.
 b. Add to met_em d01 AND d02 at every time, interpolated between mid-months: ta ua va zg; hus
    (convert to RH, cap at 100); tas huss at the surface level; ts/tos to SKINTEMP, SST; psl ps;
    tsl (or tas) to soil temperatures; annual mean tas to SOILTEMP. Leave soil moisture and snow.
 c. Gas table moved 39 years, linked as CAMtr_volume_mixing_ratio in the C19 directory only:
      awk '$1 ~ /^[0-9][0-9][0-9][0-9]$/ {sub(/[0-9][0-9][0-9][0-9]/, sprintf("%4d",$1-39))}
           {print}' CAMtr_volume_mixing_ratio.SSP245 > CAMtr_volume_mixing_ratio.SSP245_plus39

STEPS, in each run directory. Copy the named file to namelist.input. Link both iofields files.
 0. geogrid, metgrid (one namelist.wps for both). Expect 1219 met_em.d01 and 491 met_em.d02.
 1. namelist.input.1_real, real.exe: wrfinput, wrflowinp (d01, d02), wrfbdy_d01, wrffdda_d01.
 2. namelist.input.2_runup, wrf.exe, 1 node, about 4.5 h. Leaves wrfrst_d01_2019-04-01_00:00:00.
 3. python soil_d01_to_d02.py wrfrst_d01_2019-04-01_00:00:00 wrfinput_d02
    Do not skip: real.exe fills d02 with ERA5 soil, 13-17% too wet. As far as I know,
    fine_input_stream = 2 reads that soil too. Tested on made-up files only: read its table.
 4. namelist.input.3_season, wrf.exe, 2 nodes, about 16 h. P and C together. Request 20 h.
    rsl must say nest 2 is initialized from an input file. If it looks for wrfrst_d02, start d01
    from wrfrst_d01_2019-03-25_00:00:00 and leave the d02 start at 1 April.

IF A RUN CRASHES ON CFL  Restart from the last 5-day wrfrst pair at time_step = 60 for 5 days,
 then return to 75. Set both start dates to the restart time. First move the old wrfout files
 aside; keep their frame for the restart hour. Log it. The partner run need not be repeated.
 Two crashes in one run: stop and call me.

CHECK BEFORE RELEASING THE REST (by Fri 6 Nov). All must pass. Send me the numbers.
 [ ] Files, first hour: an hourly d02 frame is about 30 MB (24-frame file 0.7 GB). If larger, a
     3-D field is left: add it to iofields_d02.txt. HAILCAST fields must be in wrfout_d02.
 [ ] Soil, 1 April: d02 layer means match d01 to 0.01 m3/m3, drier than ERA5; P19, C19 differ.
 [ ] CO2 in use: about 410 ppm in P19, over 500 ppm in C19.
 [ ] Gulf SST in wrfout_d01 changes from month to month.
 [ ] Same weather, d01: daily 500 hPa heights of P and C correlate above 0.95. C minus P at
     500 hPa equals the added temperature change to 0.3 C in every month.
 [ ] P19 hail days per county (25.4 mm or more, liability-weighted): 56 pilot counties 3.2 to 5.4
     (P6 4.30); all 79, 2.8 to 5.5 (radar 4.15); West under 5.6 (radar 3.72).
 [ ] Cost: run-up under 650 core-h, season under 4,500 (plan 554 and 4,051). Under 200 GB a run.

THE REST  Order and dates: workbook, sheets Run_list and Schedule. Change only the years. For
 leap years (2000, 2008, 2012, 2024) set run-up restart_interval = 87840, gfdda_end_h = 7344.
 /scratch drops files over 14 days old each Sunday: copy each season to /project within a week.
 Nothing running at 06:00 on 8 Dec, or from 24 Dec to 3 Jan.
```

## run\_files\_2019/namelist.wps

[Open the file](output/run_files_2019/namelist.wps) · WPS file, 1 KB

```
&share
 wrf_core = 'ARW',
 max_dom = 2,
 start_date = '2018-10-01_00:00:00','2019-04-01_00:00:00',
 end_date   = '2019-08-01_12:00:00','2019-08-01_12:00:00',
 interval_seconds = 21600,
 io_form_geogrid = 2,
/

&geogrid
 parent_id         =   1,   1,
 parent_grid_ratio =   1,   5,
 i_parent_start    =   1,  61,
 j_parent_start    =   1,  54,
 e_we              = 200, 271,
 e_sn              = 160, 241,
 geog_data_res = 'modis_landuse_20class_30s_with_lakes+default','modis_landuse_20class_30s_with_lakes+default',
 dx = 15000,
 dy = 15000,
 map_proj = 'lambert',
 ref_lat   =  36.60,
 ref_lon   = -98.00,
 truelat1  =  33.0,
 truelat2  =  40.0,
 stand_lon = -98.0,
 geog_data_path = '/project/cpm-perils/geog/WPS_GEOG/',
/

&ungrib
 out_format = 'WPS',
 prefix = 'ERA5',
/

&metgrid
 fg_name = 'ERA5',
 io_form_metgrid = 2,
/
```

## run\_files\_2019/present/namelist.input.1\_real

[Open the file](output/run_files_2019/present/namelist.input.1_real) · 1_REAL file, 5 KB

```
! HX27-P19  (present climate)  WRF v4.5.2
! STEP 1, real.exe only. d01 1 Oct 2018 - 1 Aug 2019 12Z, d02 1 Apr - 1 Aug 2019 12Z
! Present climate: ERA5 as it is. Link the standard CAMtr_volume_mixing_ratio.SSP245 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2018, 2019,
 start_month                         = 10, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 08, 08,
 end_day                             = 01, 01,
 end_hour                            = 12, 12,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 180, 60,
 frames_per_outfile                  = 8, 24,
 restart                             = .false.,
 restart_interval                    = 7200,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/present/namelist.input.2\_runup

[Open the file](output/run_files_2019/present/namelist.input.2_runup) · 2_RUNUP file, 5 KB

```
! HX27-P19  (present climate)  WRF v4.5.2
! STEP 2, wrf.exe. Run-up, 15 km grid only, 1 Oct 2018 - 1 Apr 2019. 1 node
! Present climate: ERA5 as it is. Link the standard CAMtr_volume_mixing_ratio.SSP245 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2018, 2019,
 start_month                         = 10, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 04, 04,
 end_day                             = 01, 01,
 end_hour                            = 00, 00,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 1440, 60,
 frames_per_outfile                  = 31, 24,
 restart                             = .false.,
 restart_interval                    = 10080,
 iofields_filename                   = "iofields_d01.txt", "iofields_d02.txt",
 ignore_iofields_warning             = .true.,
 auxhist7_outname                    = "wrf3d_d<domain>_<date>",
 auxhist7_interval                   = 0, 0,
 frames_per_auxhist7                 = 4, 4,
 io_form_auxhist7                    = 2,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 1,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/present/namelist.input.3\_season

[Open the file](output/run_files_2019/present/namelist.input.3_season) · 3_SEASON file, 5 KB

```
! HX27-P19  (present climate)  WRF v4.5.2
! STEP 4, wrf.exe. Season, 15 km + 3 km, 1 Apr - 1 Aug 2019 12Z. 2 nodes. Run soil_d01_to_d02.py (step 3) first
! Present climate: ERA5 as it is. Link the standard CAMtr_volume_mixing_ratio.SSP245 as CAMtr_volume_mixing_ratio.
! Physics, nudging and time step are those of pilot P6. The present and changed files are identical below this header;
! the climates differ only in run directory, met_em files and greenhouse gas table.
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2019, 2019,
 start_month                         = 04, 04,
 start_day                           = 01, 01,
 start_hour                          = 00, 00,
 end_year                            = 2019, 2019,
 end_month                           = 08, 08,
 end_day                             = 01, 01,
 end_hour                            = 12, 12,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 fine_input_stream                   = 0, 0,
 history_interval                    = 180, 60,
 frames_per_outfile                  = 8, 24,
 restart                             = .true.,
 restart_interval                    = 7200,
 override_restart_timers             = .true.,
 write_hist_at_0h_rst                = .true.,
 iofields_filename                   = "iofields_d01.txt", "iofields_d02.txt",
 ignore_iofields_warning             = .true.,
 auxhist7_outname                    = "wrf3d_d<domain>_<date>",
 auxhist7_interval                   = 360, 360,
 frames_per_auxhist7                 = 4, 4,
 io_form_auxhist7                    = 2,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360, 360,
 io_form_auxinput4                   = 2,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 nwp_diagnostics                     = 1,
 /

 &domains
 time_step                           = 75,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 200, 271,
 e_sn                                = 160, 241,
 e_vert                              = 51, 51,
 p_top_requested                     = 5000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 15000,
 dy                                  = 15000,
 grid_id                             = 1, 2,
 parent_id                           = 1, 1,
 i_parent_start                      = 1, 61,
 j_parent_start                      = 1, 54,
 parent_grid_ratio                   = 1, 5,
 parent_time_step_ratio              = 1, 5,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 10, 10,
 hail_opt                            = 1,
 hailcast_opt                        = 0, 1,
 haildt                              = 0, 60,
 ra_lw_physics                       = 4, 4,
 ra_sw_physics                       = 4, 4,
 radt                                = 15, 15,
 ghg_input                           = 1,
 sf_sfclay_physics                   = 1, 1,
 sf_surface_physics                  = 4, 4,
 bl_pbl_physics                      = 1, 1,
 bldt                                = 0, 0,
 cu_physics                          = 16, 0,
 cudt                                = 0, 0,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0, 0,
 sst_update                          = 1,
 /

 &fdda
 grid_fdda                           = 2, 0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360, 0,
 gfdda_end_h                         = 7320, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0, 0,
 if_no_pbl_nudging_uv                = 1, 0,
 if_no_pbl_nudging_t                 = 1, 0,
 if_no_pbl_nudging_ph                = 1, 0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gph                                 = 0.0003, 0.,
 gq                                  = 0., 0.,
 xwavenum                            = 3, 0,
 ywavenum                            = 2, 0,
 if_ramping                          = 0,
 dtramp_min                          = 0.,
 /

 &dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2, 2,
 km_opt                              = 4, 4,
 diff_6th_opt                        = 0, 0,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2, 0.2,
 epssm                               = 0.1, 0.1,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1, 1,
 scalar_adv_opt                      = 1, 1,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## run\_files\_2019/soil\_d01\_to\_d02.py

[Open the file](output/run_files_2019/soil_d01_to_d02.py) · Python code, 5 KB

```
#!/usr/bin/env python3
"""Step 3: give the 3 km grid the soil that the 15 km run-up produced.

    python soil_d01_to_d02.py wrfrst_d01_2019-04-01_00:00:00 wrfinput_d02

real.exe fills wrfinput_d02 with raw ERA5 soil, so without this step the 3 km grid
ignores the run-up. The script replaces SMOIS, SH2O and TSLB on d02 land points.
Moisture comes from the nearest d01 land points with the same soil texture (within 60 km,
otherwise the nearest d01 land point). Soil temperature is adjusted for height, 6.5 K/km.
Snow, canopy water and all atmospheric fields are left as real.exe wrote them.
A copy of the original is kept as wrfinput_d02.era5soil. Needs numpy, scipy, netCDF4.
"""
import os, shutil, sys
import numpy as np
from scipy.spatial import cKDTree

LAPSE, REACH = 0.0065, 4.0          # K per m; search radius in d01 cells (60 km)
WATER_SOIL = 14                     # ISLTYP category for water


def parent_xy(ny, nx, ip, jp, ratio):
    """d01 mass-point coordinates (counting from 1) of every d02 mass point."""
    off = (ratio + 1) / 2.0
    x = ip + (np.arange(1, nx + 1) - off) / ratio
    y = jp + (np.arange(1, ny + 1) - off) / ratio
    return np.meshgrid(x, y)


def donors(land1, soil1, land2, soil2, x2, y2, k=4):
    """Indices (n, k) into the flattened d01 grid for each d02 land point."""
    ny, nx = land1.shape
    xx, yy = np.meshgrid(np.arange(1, nx + 1), np.arange(1, ny + 1))
    flat = np.arange(nx * ny).reshape(ny, nx)
    pts = np.column_stack([x2[land2], y2[land2]])
    tree = cKDTree(np.column_stack([xx[land1], yy[land1]]))
    out = np.repeat(flat[land1][tree.query(pts)[1]][:, None], k, axis=1)
    same = np.zeros(len(pts), bool)
    s2 = soil2[land2]
    for cat in np.unique(s2):
        src = land1 & (soil1 == cat)
        want = np.where(s2 == cat)[0]
        if not src.any():
            continue
        kk = min(k, int(src.sum()))
        dist, idx = cKDTree(np.column_stack([xx[src], yy[src]])).query(pts[want], k=kk)
        dist, idx = dist.reshape(len(want), kk), idx.reshape(len(want), kk)
        ok = dist[:, 0] <= REACH
        idx = np.where(dist <= REACH, idx, idx[:, :1])      # repeat nearest if others are far
        cand = flat[src][idx]
        if kk < k:
            cand = np.hstack([cand, np.repeat(cand[:, :1], k - kk, axis=1)])
        out[want[ok]] = cand[ok]
        same[want[ok]] = True
    return out, same


def transfer(d1, d2, ip, jp, ratio):
    """d1, d2: dicts of arrays (no Time dimension). Returns new SMOIS, SH2O, TSLB for d02."""
    land1 = (d1["XLAND"] < 1.5) & (d1["ISLTYP"] != WATER_SOIL)
    land2 = (d2["XLAND"] < 1.5) & (d2["ISLTYP"] != WATER_SOIL)
    ny, nx = land2.shape
    x2, y2 = parent_xy(ny, nx, ip, jp, ratio)
    if x2.max() > land1.shape[1] or y2.max() > land1.shape[0]:
        raise SystemExit("d02 does not fit inside d01: wrong pair of files")
    idx, same = donors(land1, d1["ISLTYP"], land2, d2["ISLTYP"], x2, y2)
    new = {v: d2[v].copy() for v in ("SMOIS", "SH2O", "TSLB")}
    for lev in range(new["SMOIS"].shape[0]):
        for v in ("SMOIS", "SH2O"):
            new[v][lev][land2] = d1[v][lev].ravel()[idx].mean(axis=1)
        t0 = d1["TSLB"][lev] + LAPSE * d1["HGT"]            # bring donors to sea level
        new["TSLB"][lev][land2] = t0.ravel()[idx].mean(axis=1) - LAPSE * d2["HGT"][land2]
    new["SH2O"] = np.minimum(new["SH2O"], new["SMOIS"])
    return new, land2, same


def main(rst, inp):
    from netCDF4 import Dataset
    names = ("XLAND", "ISLTYP", "HGT", "SMOIS", "SH2O", "TSLB")
    with Dataset(rst) as f:
        d1 = {v: np.array(f.variables[v][0]) for v in names}
    with Dataset(inp, "a") as f:
        if "SOIL_SOURCE" in f.ncattrs():
            raise SystemExit("wrfinput_d02 has already been changed. Nothing done.")
        stamp = lambda g: b"".join(np.array(g.variables["Times"][0]).astype("S1").tolist()).decode()
        with Dataset(rst) as g:
            if stamp(g) != stamp(f):
                raise SystemExit(f"Times differ: {stamp(g)} and {stamp(f)}. Nothing done.")
        shutil.copy2(inp, inp + ".era5soil")
        d2 = {v: np.array(f.variables[v][0]) for v in names}
        new, land, same = transfer(d1, d2, int(f.I_PARENT_START), int(f.J_PARENT_START), int(f.PARENT_GRID_RATIO))
        print(f"{land.sum()} land points, {100 * same.mean():.1f}% matched on soil texture")
        print("layer   ERA5 m3/m3   run-up m3/m3   ERA5 K   run-up K   (d02 land means)")
        for k in range(new["SMOIS"].shape[0]):
            print(f"{k + 1:5d} {d2['SMOIS'][k][land].mean():12.4f} {new['SMOIS'][k][land].mean():14.4f}"
                  f" {d2['TSLB'][k][land].mean():8.2f} {new['TSLB'][k][land].mean():10.2f}")
        for v, a in new.items():
            f.variables[v][0] = a
        f.setncattr("SOIL_SOURCE", os.path.basename(rst))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
```
