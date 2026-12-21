# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DTP-0447\_block\_program.csv

[Open the file](output/DTP-0447_block_program.csv) · CSV table, 1 KB

| TITLE | V-rod bracket 5174820 DTP-0447 rev A |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PART | 5174820 |   |   |   |   |   |   |
| PASSES | 28 |   |   |   |   |   |   |
| STEP | FL\_MEAN\_KN | FL\_AMP\_KN | FR\_MEAN\_KN | FR\_AMP\_KN | PHASE\_DEG | FREQ\_HZ | CYCLES |
| 1 | 6.0 | 45.0 | 6.0 | 45.0 | 0 | 7.6 | 20450 |
| 2 | 6.0 | 48.0 | 6.0 | 48.0 | 180 | 4.6 | 10700 |
| 3 | 6.0 | 54.0 | 6.0 | 54.0 | 0 | 6.3 | 34550 |
| 4 | 6.0 | 59.0 | 6.0 | 59.0 | 180 | 3.7 | 16850 |
| 5 | 6.0 | 32.0 | 6.0 | 32.0 | 0 | 8.0 | 48050 |
| 6 | 6.0 | 35.0 | 6.0 | 35.0 | 180 | 6.3 | 23350 |
| 7 | 6.0 | 52.0 | 6.0 | 52.0 | 0 | 6.6 | 38700 |
| 8 | 6.0 | 57.0 | 6.0 | 57.0 | 180 | 3.8 | 18700 |

## DTP-0447\_cover\_note.docx

[Open the file](output/DTP-0447_cover_note.docx) · Word document, 38 KB

**To:** Martha McCoy **Cc:** Rosa Perez **From:** Helen Rose **Date:** December 14, 2026

The procedure, load workbook and TS-4 file are ready for your signature. The test can support Rosa’s claim and it fits the slot, but **with two brackets, not six**.

##### What we can claim if both pass

R90C90 at 250,000 miles for the 90th percentile customer, at the center gusset weld and both side flange welds. Each bracket runs 2.28 lives (5.92 million cycles, 277 hours) with no failure.

##### When it finishes

Bracket 1 runs January 16 to 29 and bracket 2 runs February 2 to 15. TS-4 is clear on February 16, with three days in hand before the cab mount job and eight days before the release review.

##### The risk: a crack is more likely than a pass

Eric’s weld data puts this bracket close to the target life, and a two-bracket test has to run well past it. I put the chance of both passing between 1 in 20 and 1 in 3. Six brackets would not improve that. After one failure the R90C90 claim is gone for this slot. One crack at one life and one pass would still show 72 % reliability at 250,000 miles, or R90C90 at 169,000 miles. LS-214 gives no release on that, so Rosa should plan the review for both outcomes.

##### What I need you to agree to

1\. **Two brackets.** Six at R90C90 need 73 days and we have 40. Six squeezed into the slot would show only 40 % reliability. Brackets 3 to 6 stay in the lab, untouched.

2\. **FX-118, not FX-090.** On FX-090 the side flange sees only 58 % of its road stress. FX-118 matches the truck within 1 %. DTP-0391 used FX-090 with in-phase load only, which is how 5168033 passed and then cracked at the flange in 18 of 21 claims.

3\. **Weibull slope of 2.90**, from eight flange failures of 5168033. It is a small set. If the true slope is 2.5, a pass shows 87 % reliability, not 90 %.

4\. **Rebuilt flange loads.** SG2 was lost 71 seconds into the haul road run, and the right flange was never gauged. I rebuilt both from the leg loads. Where SG2 was good, the rebuilt damage is 4 to 6 % low on the surfaces that matter, and the program covers that.

5\. **Small road cycles count as damage.** I did not use the 52.6 MPa fatigue limit, because it comes from constant-amplitude tests. This is the harder assumption. Eric should confirm it.

6\. **No second tries.** A cracked bracket is not replaced and the count is not restarted, unless the log shows a rig fault and you void the result in writing.

##### Needed before the holidays

**Bobby:** pull FX-118, MPI its crossmember (it carried 7.75 million cycles in 2024), and add a gauge pair at the right flange of P-03. He also needs to confirm two settings his data book does not give: 400 N·m on the T-slot clamps (from DTP-0391) and a 60 °C oil trip (my figure).

**Eric:** his fixed-base model shows the side flange at 56 % of its measured road stress. He should correct that before the model is used again.

## DTP-0447\_load\_workbook.xlsx

[Open the file](output/DTP-0447_load_workbook.xlsx) · Excel workbook, 75 KB

**Sheet: Summary**

| DTP-0447 load workbook: V-rod frame bracket 5174820 |   |   |   |   |
|---|---|---|---|---|
| Road data to rig program. Blue on cream cells are inputs; everything else follows from them. |   |   |   |   |
| Result |   |   |   |   |
| Item | HS-1 gusset toe | HS-2 left flange | HS-2 right flange | How |
| Damage, 90th percentile customer, life target | 1.0637 | 0.883 | 0.8391 | Rainflow, Damage, Fleet |
| Damage required on each bracket | 2.427 | 2.0148 | 1.9147 | Times the lives below |
| Damage the released program gives | 2.5258 | 2.1059 | 2.1059 | Program, FX-118 survey gains |
| Given / required | 1.0407 | 1.0452 | 1.0999 | LS-214 4.1 band is 100 to 115 % |
| Item | Value | Unit |   | How |
| Brackets on test | 2 |   |   | Inputs |
| Weibull slope | 2.8987 |   |   | Slope: 8 flange failures of 5168033 |
| Lives on each bracket | 2.2818 | lives |   | Sample size |
| Passes on each bracket (released) | 28 | passes |   | Program |
| Cycles on each bracket (released) | 5917800 | cycles |   | Program |
| Rig hours on each bracket (released) | 277.265 | h |   | Program |
| Last bracket finishes | 2027-02-15 |   |   | Schedule |
| Station clear | 2027-02-16 |   |   | Schedule |
| Days in hand | 3 | days |   | Schedule |
| LS-214 checks not met | 0 |   |   | Program |
| CSV matches the live program? | OK |   |   | REISSUE means an input has moved the cycles |
| How the numbers flow |   |   |   |   |
| Sheet | What it does |   |   | Change here |
| Rainflow | Cycle counts from the five files, per run and weld toe |   |   | Fixed. New road data needs a new count |
| SG2 rebuild | Flange stress from leg loads where SG2 was lost or never fitted |   |   | Fixed |
| Damage | Counts to damage per mile on each surface |   |   | Run distances; S-N data on Inputs |
| Fleet | Damage for each of 52 trucks, then the 90th percentile |   |   | Miles for any truck |
| Survey | Stress and stroke per kN on FX-118, checked against the truck |   |   | Survey readings |
| Slope | Weibull slope from lab failures |   |   | Cycles; method on Inputs |
| Sample size | Brackets, lives and days; claims after a crack; odds of a pass |   |   | Brackets on Inputs |
| Program | Steps, cycles, frequency, oil, coverage, LS-214 checks |   |   | Levels, shares, passes |
| Schedule | Calendar |   |   | Dates and durations on Inputs |
| Judgments made |   |   |   |   |
| Cycles below the 52.6 MPa limit count at slope 3. The limit is a constant-amplitude result. This gives the highest requirement of the three treatments (Fleet, cells E6 to G8). Every program step sits above the limit, so the test also covers the other two treatments. |   |   |   |   |
| The customer percentile is on damage per truck, at each toe separately. Percentile method is Excel PERCENTILE (inclusive). |   |   |   |   |
| One bracket carries both loading conditions, so each bracket counts for all three toes. |   |   |   |   |
| Both legs carry a +6 kN mean. Road means run 3.4 to 9.0 kN, and it keeps the largest compression inside what the road showed. Mean stress has no effect on these welds (SA-26-203). |   |   |   |   |
| The bolt holes were not gauged, so LS-214 3.4 does not list them. In the model their stress follows FL + FR as HS-1 does. A crack there still fails the bracket. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Change a blue cell here (or the miles on Fleet, the levels on Program) and the rest of the book follows. |   |   |   |
| Life target and demonstration |   |   |   |
| Item | Value | Unit | Source or reason |
| Life target | 250000 | miles | LS-214 2.1 |
| Customer percentile | 0.9 |   | LS-214 2.1. Taken on damage at each weld toe, not on miles |
| Reliability | 0.9 |   | LS-214 2.2 |
| Confidence | 0.9 |   | LS-214 2.2 |
| Brackets on test | 2 |   | LS-214 5.2 needs two or more. See Sample size for 2 to 6 |
| Most lives credited to one bracket | 3 | lives | LS-214 5.2 |
| Weibull slope choice | 1 | 1, 2 or 3 | 1 = lab failures, maximum likelihood. 2 = same failures, median rank regression. 3 = typed value below |
| Typed slope (used if choice is 3) | 2 |   | LS-214 5.3 default when there are fewer than five failures |
| Slope in use | 2.8987 |   |   |
| Weld fatigue data (SA-26-203) |   |   |   |
| Item | Value | Unit | Source or reason |
| Stress range at reference cycles | 90 | MPa | Both weld toes, 97.7 % survival |
| Reference cycles | 2000000 | cycles |   |
| Slope m | 3 |   |   |
| Constant-amplitude fatigue limit | 52.6 | MPa | At 10,000,000 cycles |
| Treatment below the limit | 1 | 1, 2 or 3 | 1 = carry slope m straight down (used). 2 = second slope below the limit. 3 = no damage below the limit. The limit came from constant-amplitude tests. On the road the larger cycles open the crack and the small ones then grow it, so 3 is unsafe here |
| Second slope (choice 2) | 5 |   | 2m - 1 |
| Standard deviation of log10 life | 0.2 |   | SA-26-203 |
| Range gate | 5 | MPa | LS-214 3.2 maximum. Keep to a multiple of 2.5 (bin width) |
| Elastic modulus | 207 | GPa | RLDA 26-118 section 1 |
| Station TS-4 (data book rev 11) |   |   |   |
| Item | Value | Unit | Source or reason |
| Piston area, each actuator | 4831 | mm² | Section 1 |
| Oil for both actuators, average | 60 | L/min | Section 1, until March 2027 |
| Share of the oil planned on | 0.95 |   | 5 % held back for leakage and tuning |
| Highest frequency | 8 | Hz | Section 1 |
| Servovalve rating at 70 bar drop | 57 | L/min | Section 1 |
| Step change | 12 | s | Section 4 |
| Running hours per calendar day | 20 | h | Section 4 |
| Calendar |   |   |   |
| Item | Value | Unit | Source or reason |
| First day on station | 2027-01-11 |   | Data book section 4 |
| Last day on station | 2027-02-19 |   | Data book section 4 |
| Pump shutdown, first day | 2027-01-30 |   | Data book section 4 |
| Pump shutdown, last day | 2027-01-31 |   | Data book section 4 |
| Install and align FX-118 | 3 | days | Data book section 2 |
| Static survey and tuning | 1 | days | Data book section 4 |
| Take out P-03, fit the first bracket | 1 | days | Planned as one bracket change |
| Bracket change | 1 | days | Data book section 4 |
| Strip the station | 1 | days | Data book section 4 |
| Largest leg loads on the road (RLDA 26-118) |   |   |   |
| Item | Value | Unit | Source or reason |
| Left leg, tension | 66.52 | kN | R5 |
| Left leg, compression | -57.82 | kN | R5 |
| Right leg, tension | 69.14 | kN | R4 |
| Right leg, compression | -54.54 | kN | R5 |

**Sheet: Rainflow**

| Rainflow counts from the five road files |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASTM E1049 count of every cycle, full files at 100 Hz, hot-spot stress = microstrain x 207 GPa. Bins 2.5 MPa wide. 'Range' is the cube-root-mean-cube range in the bin, so damage at slope 3 equals the cycle-by-cycle sum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | HS-1 gusset toe (SG1) |   |   |   |   |   |   |   |   |   | HS-2 left flange toe (SG2; R4 rebuilt from leg loads) |   |   |   |
|   |   | R1 highway |   | R2 county |   | R3 city |   | R4 haul road |   | R5 jobsite |   | R1 highway |   | R2 county |   |
| Bin from (MPa) | Bin to (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) | Cycles | Range (MPa) |
| 0 | 2.5 | 1479.5 | 1.0084 | 1435 | 0.9892 | 2177.5 | 1.0048 | 2753.5 | 1.0159 | 2445 | 1.0036 | 2733 | 0.9419 | 2523.5 | 0.9358 |
| 2.5 | 5 | 233.5 | 3.7706 | 217.5 | 3.7818 | 294 | 3.7589 | 363.5 | 3.7892 | 302.5 | 3.843 | 177 | 3.6423 | 174.5 | 3.7883 |
| 5 | 7.5 | 152 | 6.2292 | 140 | 6.2476 | 182 | 6.2225 | 214.5 | 6.1798 | 201.5 | 6.12 | 82 | 6.1767 | 88 | 6.2458 |
| 7.5 | 10 | 127 | 8.8271 | 113.5 | 8.7607 | 142 | 8.7649 | 154.5 | 8.8219 | 121.5 | 8.688 | 48 | 8.7178 | 40.5 | 8.7137 |
| 10 | 12.5 | 79.5 | 11.3389 | 77 | 11.2364 | 90 | 11.1591 | 114 | 11.185 | 86 | 11.2541 | 37 | 11.3413 | 35.5 | 11.26 |
| 12.5 | 15 | 72 | 13.7107 | 61 | 13.6922 | 73.5 | 13.7131 | 81 | 13.7429 | 56 | 13.7235 | 31 | 13.8594 | 40.5 | 13.5821 |
| 15 | 17.5 | 59 | 16.2207 | 50 | 16.2827 | 42.5 | 16.0865 | 82.5 | 16.2082 | 43 | 16.3775 | 19 | 16.5296 | 17 | 16.1097 |
| 17.5 | 20 | 37.5 | 18.7153 | 37.5 | 18.6152 | 26.5 | 18.6207 | 46.5 | 18.8154 | 21.5 | 18.746 | 16 | 18.7061 | 14.5 | 18.7746 |
| 20 | 22.5 | 21.5 | 21.1828 | 24 | 20.8799 | 22.5 | 21.2822 | 41 | 21.1076 | 17 | 20.9738 | 13.5 | 20.7976 | 18 | 21.0287 |
| 22.5 | 25 | 15.5 | 23.7945 | 33 | 23.7041 | 9 | 23.3437 | 21.5 | 23.565 | 11.5 | 23.5981 | 15 | 23.6325 | 9.5 | 23.3713 |
| 25 | 27.5 | 5.5 | 26.4021 | 15.5 | 26.3315 | 8.5 | 26.7822 | 31 | 26.3303 | 8 | 26.5747 | 7.5 | 26.3292 | 16 | 26.4509 |
| 27.5 | 30 | 12 | 28.8855 | 16.5 | 28.6597 | 6.5 | 28.7201 | 15.5 | 28.4967 | 6 | 28.1672 | 7 | 28.5723 | 4 | 29.0563 |
| 30 | 32.5 | 6 | 31.2703 | 11 | 31.2212 | 4.5 | 31.1087 | 16 | 31.2524 | 4 | 30.8868 | 5.5 | 31.2838 | 5.5 | 31.2742 |
| 32.5 | 35 | 2 | 33.5381 | 5.5 | 33.5652 | 3.5 | 33.4724 | 9 | 33.9659 | 7 | 33.7339 | 2.5 | 33.5038 | 3.5 | 33.5188 |
| 35 | 37.5 | 0 | 0 | 6.5 | 36.3335 | 4 | 36.0848 | 7.5 | 36.0441 | 5 | 36.4818 | 2 | 35.7098 | 4 | 36.8654 |
| 37.5 | 40 | 2.5 | 38.318 | 3.5 | 38.2766 | 1 | 39.2058 | 7.5 | 38.6409 | 4.5 | 38.7705 | 0.5 | 38.088 | 2 | 38.8993 |
| 40 | 42.5 | 1.5 | 42.2349 | 2.5 | 41.1042 | 1 | 40.6134 | 9 | 41.2264 | 1.5 | 41.051 | 1 | 41.4621 | 4 | 40.9886 |
| 42.5 | 45 | 1 | 43.6563 | 4 | 43.9709 | 0 | 0 | 6 | 43.5949 | 0 | 0 | 2 | 43.3713 | 3.5 | 43.6339 |
| 45 | 47.5 | 0.5 | 46.575 | 2 | 46.7127 | 0 | 0 | 6 | 45.9849 | 0.5 | 47.0304 | 0 | 0 | 1 | 46.0161 |
| 47.5 | 50 | 0.5 | 48.7899 | 1.5 | 49.2109 | 1 | 48.7071 | 3.5 | 48.4029 | 0.5 | 48.645 | 0 | 0 | 1 | 48.645 |
| 50 | 52.5 | 0 | 0 | 2 | 51.2539 | 0 | 0 | 2 | 50.7369 | 0.5 | 50.301 | 0.5 | 50.5701 | 0.5 | 52.0812 |
| 52.5 | 55 | 0 | 0 | 0 | 0 | 0 | 0 | 2.5 | 53.7644 | 1 | 53.4474 | 0 | 0 | 0 | 0 |
| 55 | 57.5 | 1 | 55.89 | 1 | 57.1527 | 1 | 57.4632 | 3.5 | 56.8735 | 0 | 0 | 0 | 0 | 0.5 | 57.1734 |
| 57.5 | 60 | 0 | 0 | 0 | 0 | 0.5 | 58.5603 | 0 | 0 | 0 | 0 | 0 | 0 | 1.5 | 58.5248 |
| 60 | 62.5 | 0 | 0 | 0.5 | 60.237 | 0 | 0 | 4 | 61.1903 | 0 | 0 | 0 | 0 | 0 | 0 |
| 62.5 | 65 | 0 | 0 | 0 | 0 | 0 | 0 | 2.5 | 64.4441 | 1 | 63.9995 | 0 | 0 | 0.5 | 63.8388 |
| 65 | 67.5 | 0.5 | 66.6126 | 0 | 0 | 1 | 66.1572 | 1 | 65.0187 | 0 | 0 | 0 | 0 | 0 | 0 |
| 67.5 | 70 | 0 | 0 | 0 | 0 | 1.5 | 67.9583 | 3 | 68.9329 | 0 | 0 | 0 | 0 | 0.5 | 67.8753 |
| 70 | 72.5 | 0.5 | 71.4564 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 72.5 | 75 | 0 | 0 | 1 | 72.823 | 0 | 0 | 1 | 74.2923 | 0 | 0 | 0 | 0 | 0 | 0 |
| 75 | 77.5 | 0 | 0 | 0 | 0 | 1 | 75.2238 | 3.5 | 76.0152 | 0 | 0 | 0 | 0 | 0.5 | 76.8177 |
| 77.5 | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 78.66 |
| 80 | 82.5 | 0 | 0 | 0 | 0 | 0 | 0 | 1.5 | 80.7786 | 0 | 0 | 0 | 0 | 0 | 0 |
| 82.5 | 85 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 82.5102 | 0 | 0 | 0 | 0 | 0 | 0 |
| 85 | 87.5 | 0 | 0 | 0.5 | 86.733 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 87.5 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 88.1199 | 0 | 0 | 0 | 0 | 0 | 0 |
| 90 | 92.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 92.5 | 95 | 0 | 0 | 0.5 | 92.736 | 0 | 0 | 0.5 | 93.4605 | 0 | 0 | 0 | 0 | 0 | 0 |
| 95 | 97.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 97.3107 | 0 | 0 | 0 | 0 | 0 | 0 |
| 97.5 | 100 | 0 | 0 | 0 | 0 | 0.5 | 99.567 | 0.5 | 97.8903 | 0 | 0 | 0 | 0 | 0 | 0 |
| 100 | 102.5 | 0 | 0 | 0.5 | 100.871 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102.5 | 105 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 105 | 107.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 107.5 | 110 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 110 | 112.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 112.5 | 115 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 114.453 | 0 | 0 | 0 | 0 | 0 | 0 |
| 115 | 117.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 117.5 | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 120 | 122.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 122.5 | 125 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 125 | 127.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 127.5 | 130 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 130 | 132.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 132.5 | 135 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 135 | 137.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (3 more rows and more columns in the original file)

**Sheet: Damage**

| Damage per mile on each surface |   |   |   |   |   |
|---|---|---|---|---|---|
| Miner sum of the rainflow counts on the issued S-N curve, divided by run distance. |   |   |   |   |   |
| Run | R1 highway | R2 county | R3 city | R4 haul road | R5 jobsite |
| Distance (mi) | 2.58 | 1.96 | 1.05 | 1.27 | 0.35 |
| Treatment 1. Slope m carried straight down |   |   |   |   |   |
| Damage per mile | R1 highway | R2 county | R3 city | R4 haul road | R5 jobsite |
| HS-1 gusset toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 left flange toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 mirror, right flange toe | 0 | 0 | 0 | 0 | 0 |
| Treatment 2. Second slope below the limit |   |   |   |   |   |
| Damage per mile | R1 highway | R2 county | R3 city | R4 haul road | R5 jobsite |
| HS-1 gusset toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 left flange toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 mirror, right flange toe | 0 | 0 | 0 | 0 | 0 |
| Treatment 3. No damage below the limit |   |   |   |   |   |
| Damage per mile | R1 highway | R2 county | R3 city | R4 haul road | R5 jobsite |
| HS-1 gusset toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 left flange toe | 0 | 0 | 0 | 0 | 0 |
| HS-2 mirror, right flange toe | 0 | 0 | 0 | 0 | 0 |
| Check: cycle-by-cycle sums run outside this book (treatment 1, gate 5 MPa) |   |   |   |   |   |
| Damage per mile | R1 highway | R2 county | R3 city | R4 haul road | R5 jobsite |
| HS1 | 0 | 0 | 0 | 0 | 0 |
| HS2L | 0 | 0 | 0 | 0 | 0 |
| HS2R | 0 | 0 | 0 | 0 | 0 |
| Largest difference, bins against cycle by cycle | 0 |   |   |   |   |
| Largest range counted, MPa (LS-214 4.4) |   |   |   |   |   |
| Location | Largest | Run |   |   |   |
| HS-1 | 114.97 | R4 |   |   |   |
| HS-2 left | 139.31 | R5 |   |   |   |
| HS-2 mirror, right | 137.79 | R5 |   |   |   |

**Sheet: Fleet**

| Fleet duty: damage for each truck over the life target |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Miles from vocational\_fleet\_duty\_2026.xlsx (R. Lee, 2026-11-09). Each truck's own surface mix is scaled to the life target, so days monitored does not matter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Percentile customer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location |   | Design (treatment in use) |   | Treatment 1 | Treatment 2 | Treatment 3 | Fleet mean (in use) |   |   |   |   |   |   |   |   |
| HS-1 | gusset toe | 1.0637 |   | 1.0637 | 0.7538 | 0.5458 | 0.7486 |   |   |   |   |   |   |   |   |
| HS-2 L | left flange toe | 0.883 |   | 0.883 | 0.6994 | 0.5483 | 0.5639 |   |   |   |   |   |   |   |   |
| HS-2 R | right flange toe | 0.8391 |   | 0.8391 | 0.6729 | 0.5466 | 0.5308 |   |   |   |   |   |   |   |   |
| Damage 1.0 is the design-curve (97.7 % survival) life. The percentile is taken separately at each toe because the trucks that are hardest on the gusset (haul road) are not all the same trucks that are hardest on the flanges (haul road plus jobsite). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Damage over life target, treatment 1 |   |   | Damage over life target, treatment 2 |   |   |
| Unit | Vocation | Home base | Days | Highway (mi) | County road (mi) | City (mi) | Haul road (mi) | Jobsite (mi) | Total (mi) | HS-1 | HS-2 L | HS-2 R | HS-1 | HS-2 L | HS-2 R |
| TL-1029 | Mixer 6x4 | Corpus Christi, TX | 244 | 1419 | 3248 | 5278 | 22 | 469 | 10436 | 0.607 | 0.3413 | 0.3048 | 0.3508 | 0.2201 | 0.2016 |
| TL-1068 | Heavy haul tractor | Lake Charles, LA | 365 | 22132 | 15964 | 2777 | 10459 | 1 | 51333 | 0.7725 | 0.5187 | 0.4988 | 0.5305 | 0.3877 | 0.3786 |
| TL-1122 | Dump 6x4 | Conroe, TX | 365 | 3208 | 6536 | 6202 | 3795 | 1220 | 20961 | 0.9104 | 0.6889 | 0.6533 | 0.6027 | 0.53 | 0.5108 |
| TL-1125 | Dump 6x4 | Houston, TX | 181 | 3837 | 2133 | 946 | 3547 | 36 | 10499 | 1.0456 | 0.7334 | 0.7165 | 0.7546 | 0.5802 | 0.5736 |
| TL-1127 | Flatbed/crane | Houston, TX | 297 | 10688 | 5776 | 4510 | 1960 | 999 | 23933 | 0.5993 | 0.4488 | 0.4185 | 0.3658 | 0.3221 | 0.3056 |
| TL-1134 | Water/fuel service | Shreveport, LA | 365 | 5491 | 6817 | 2221 | 4537 | 61 | 19127 | 0.8946 | 0.5957 | 0.5739 | 0.6232 | 0.4536 | 0.4437 |
| TL-1135 | Heavy haul tractor | San Antonio, TX | 365 | 30687 | 12278 | 3241 | 1829 | 0 | 48035 | 0.4007 | 0.229 | 0.2084 | 0.2294 | 0.1322 | 0.1222 |
| TL-1141 | Mixer 6x4 | Baton Rouge, LA | 365 | 1833 | 3388 | 10093 | 5 | 1797 | 17116 | 0.6763 | 0.5292 | 0.4809 | 0.3797 | 0.3832 | 0.356 |
| TL-1202 | Dump 6x4 | Lake Charles, LA | 365 | 4303 | 4032 | 1586 | 8516 | 381 | 18818 | 1.3156 | 0.9883 | 0.9687 | 0.9664 | 0.8044 | 0.7959 |
| TL-1241 | Dump 6x4 | Houston, TX | 365 | 3681 | 6314 | 1955 | 7502 | 69 | 19521 | 1.1939 | 0.8369 | 0.8176 | 0.8694 | 0.6685 | 0.6606 |
| TL-1267 | Flatbed/crane | Houston, TX | 181 | 4648 | 4320 | 3658 | 25 | 539 | 13190 | 0.4983 | 0.3296 | 0.2956 | 0.2752 | 0.2128 | 0.1945 |
| TL-1304 | Dump 6x4 | Lake Charles, LA | 338 | 5279 | 8294 | 1329 | 4138 | 2172 | 21212 | 0.9118 | 0.8867 | 0.8415 | 0.5912 | 0.7025 | 0.6743 |
| TL-1338 | Dump 6x4 | Tulsa, OK | 365 | 5905 | 5664 | 3964 | 7296 | 475 | 23304 | 1.0652 | 0.7608 | 0.7381 | 0.7565 | 0.6008 | 0.5905 |
| TL-1350 | Water/fuel service | Shreveport, LA | 244 | 3810 | 5982 | 426 | 1943 | 985 | 13146 | 0.7842 | 0.7226 | 0.6819 | 0.4989 | 0.5582 | 0.5332 |
| TL-1355 | Flatbed/crane | Shreveport, LA | 365 | 5946 | 9274 | 5848 | 81 | 631 | 21780 | 0.5184 | 0.3107 | 0.2773 | 0.2933 | 0.1946 | 0.1768 |
| TL-1382 | Mixer 6x4 | Conroe, TX | 365 | 1675 | 1876 | 9508 | 587 | 771 | 14417 | 0.7099 | 0.3988 | 0.3637 | 0.431 | 0.2731 | 0.2565 |
| TL-1428 | Mixer 6x4 | Corpus Christi, TX | 297 | 727 | 3003 | 5287 | 615 | 1050 | 10682 | 0.7765 | 0.6187 | 0.5715 | 0.4655 | 0.4622 | 0.4355 |
| TL-1447 | Mixer 6x4 | Baton Rouge, LA | 126 | 395 | 1745 | 2326 | 793 | 757 | 6016 | 0.9223 | 0.8435 | 0.7917 | 0.5765 | 0.6603 | 0.6292 |
| TL-1460 | Dump 6x4 | Lake Charles, LA | 365 | 4329 | 3899 | 3941 | 5349 | 1573 | 19091 | 1.0735 | 0.9191 | 0.8825 | 0.7337 | 0.7361 | 0.7153 |
| TL-1471 | Mixer 6x4 | Midland, TX | 181 | 571 | 2666 | 3074 | 24 | 747 | 7082 | 0.6729 | 0.5733 | 0.5222 | 0.3765 | 0.4196 | 0.3895 |
| TL-1477 | Flatbed/crane | Tulsa, OK | 365 | 14657 | 6604 | 5570 | 756 | 1676 | 29263 | 0.4924 | 0.407 | 0.3728 | 0.2718 | 0.284 | 0.2645 |
| TL-1492 | Water/fuel service | Tulsa, OK | 365 | 4629 | 6463 | 5149 | 1302 | 727 | 18270 | 0.6585 | 0.4476 | 0.4141 | 0.4049 | 0.3168 | 0.299 |
| TL-1500 | Dump 6x4 | San Antonio, TX | 365 | 5571 | 6108 | 3278 | 5564 | 1436 | 21957 | 0.9938 | 0.8289 | 0.7946 | 0.6764 | 0.6564 | 0.6371 |
| TL-1518 | Water/fuel service | Shreveport, LA | 365 | 1925 | 5126 | 575 | 2124 | 74 | 9824 | 0.8858 | 0.6106 | 0.5841 | 0.6094 | 0.4627 | 0.4492 |
| TL-1521 | Mixer 6x4 | Tulsa, OK | 244 | 973 | 765 | 4192 | 1830 | 1080 | 8840 | 1.0499 | 0.914 | 0.8679 | 0.687 | 0.7276 | 0.7011 |
| TL-1537 | Flatbed/crane | Beaumont, TX | 338 | 8576 | 5133 | 5486 | 1208 | 769 | 21172 | 0.5731 | 0.3881 | 0.358 | 0.3432 | 0.2677 | 0.252 |
| TL-1545 | Flatbed/crane | Shreveport, LA | 181 | 9435 | 1987 | 959 | 19 | 829 | 13229 | 0.3631 | 0.3694 | 0.3365 | 0.1735 | 0.2539 | 0.2342 |
| TL-1557 | Heavy haul tractor | Beaumont, TX | 365 | 34683 | 8500 | 6534 | 113 | 1 | 49831 | 0.3234 | 0.1512 | 0.1316 | 0.1669 | 0.0647 | 0.0557 |
| TL-1568 | Dump 6x4 | Lake Charles, LA | 365 | 4262 | 11546 | 3698 | 8225 | 20 | 27751 | 1.049 | 0.6988 | 0.6766 | 0.7466 | 0.5433 | 0.5336 |
| TL-1586 | Dump 6x4 | Lake Charles, LA | 365 | 3166 | 6736 | 5027 | 1878 | 87 | 16894 | 0.7259 | 0.4003 | 0.3739 | 0.4735 | 0.2764 | 0.2644 |
| TL-1596 | Mixer 6x4 | San Antonio, TX | 126 | 1552 | 240 | 2867 | 86 | 311 | 5056 | 0.5949 | 0.3703 | 0.3359 | 0.342 | 0.2507 | 0.2336 |
| TL-1639 | Flatbed/crane | Midland, TX | 126 | 5524 | 2418 | 1161 | 589 | 80 | 9772 | 0.4804 | 0.2939 | 0.2713 | 0.2881 | 0.1885 | 0.1775 |
| TL-1652 | Water/fuel service | Shreveport, LA | 351 | 4586 | 3934 | 657 | 1986 | 1439 | 12602 | 0.812 | 0.8494 | 0.803 | 0.5084 | 0.6707 | 0.6412 |
| TL-1673 | Water/fuel service | Baton Rouge, LA | 351 | 3412 | 7726 | 3366 | 3567 | 534 | 18605 | 0.8793 | 0.623 | 0.5928 | 0.5926 | 0.4729 | 0.4573 |
| TL-1720 | Mixer 6x4 | Shreveport, LA | 365 | 1996 | 2103 | 13080 | 507 | 1013 | 18699 | 0.6941 | 0.3748 | 0.3394 | 0.4166 | 0.2517 | 0.2351 |
| TL-1750 | Dump 6x4 | Corpus Christi, TX | 244 | 3294 | 3763 | 2754 | 4666 | 15 | 14492 | 1.0762 | 0.7101 | 0.6913 | 0.7729 | 0.5568 | 0.5497 |
| TL-1764 | Dump 6x4 | Conroe, TX | 365 | 6647 | 4564 | 4078 | 2234 | 5 | 17528 | 0.675 | 0.3812 | 0.3599 | 0.444 | 0.2646 | 0.2557 |
| TL-1797 | Heavy haul tractor | Midland, TX | 365 | 26188 | 11918 | 10340 | 310 | 2 | 48758 | 0.3972 | 0.1737 | 0.1517 | 0.2195 | 0.0815 | 0.0715 |
| TL-1811 | Flatbed/crane | Shreveport, LA | 351 | 10533 | 5232 | 2407 | 2538 | 1656 | 22366 | 0.666 | 0.6156 | 0.5792 | 0.4093 | 0.4684 | 0.4466 |
| TL-1820 | Dump 6x4 | Conroe, TX | 365 | 10283 | 7160 | 2883 | 1965 | 531 | 22822 | 0.5819 | 0.405 | 0.3777 | 0.3603 | 0.2837 | 0.2694 |
| TL-1827 | Heavy haul tractor | San Antonio, TX | 181 | 13514 | 8032 | 641 | 59 | 567 | 22813 | 0.3699 | 0.2784 | 0.2498 | 0.19 | 0.1717 | 0.1555 |
| TL-1832 | Mixer 6x4 | Beaumont, TX | 244 | 715 | 2622 | 5022 | 76 | 694 | 9129 | 0.6711 | 0.4578 | 0.4145 | 0.3871 | 0.3206 | 0.2972 |
| TL-1881 | Mixer 6x4 | Houston, TX | 338 | 5837 | 3032 | 5548 | 25 | 544 | 14986 | 0.492 | 0.2867 | 0.256 | 0.2732 | 0.1774 | 0.1619 |
| TL-1906 | Mixer 6x4 | Shreveport, LA | 297 | 2327 | 1460 | 6192 | 381 | 207 | 10567 | 0.626 | 0.2715 | 0.2445 | 0.3822 | 0.1641 | 0.1531 |
| TL-1917 | Dump 6x4 | Corpus Christi, TX | 244 | 6434 | 2942 | 1913 | 1650 | 1155 | 14094 | 0.6879 | 0.6447 | 0.6068 | 0.4231 | 0.4937 | 0.4711 |
| TL-1918 | Flatbed/crane | Midland, TX | 181 | 5122 | 4668 | 1842 | 43 | 1530 | 13205 | 0.5366 | 0.6051 | 0.5548 | 0.2767 | 0.4517 | 0.4197 |
| TL-1937 | Flatbed/crane | Lake Charles, LA | 126 | 3643 | 1638 | 2615 | 892 | 205 | 8993 | 0.6413 | 0.3978 | 0.3725 | 0.4064 | 0.2787 | 0.2668 |
| TL-1959 | Mixer 6x4 | Midland, TX | 365 | 1814 | 3809 | 3552 | 430 | 658 | 10263 | 0.6617 | 0.489 | 0.4486 | 0.3918 | 0.3499 | 0.3274 |
| TL-1960 | Mixer 6x4 | Conroe, TX | 297 | 1042 | 1785 | 6937 | 2208 | 1464 | 13436 | 0.9779 | 0.8049 | 0.7599 | 0.6304 | 0.6302 | 0.6049 |
| TL-1961 | Dump 6x4 | Tulsa, OK | 365 | 3512 | 2957 | 1322 | 4116 | 1527 | 13434 | 1.1226 | 1.078 | 1.0352 | 0.7637 | 0.8753 | 0.8489 |

… (2 more rows and more columns in the original file)

**Sheet: SG2 rebuild**

| Flange stress where there was no good gauge |   |   |   |   |
|---|---|---|---|---|
| SG2 went open 71 s into the haul road run. The right flange was never gauged. Both are rebuilt from the leg loads, which are good for every run. |   |   |   |   |
| SG2 = a x FL + b x FR + zero, fitted run by run (microstrain per kN) |   |   |   |   |
| Run | a, left leg | b, right leg | R² | Scatter (µε) |
| R1 highway | 3.1888 | -2.3665 | 0.9911 | 2.5047 |
| R2 county | 3.1869 | -2.3659 | 0.996 | 2.524 |
| R3 city | 3.1907 | -2.3695 | 0.986 | 2.4939 |
| R4 haul road (first 71 s) | 3.1897 | -2.3659 | 0.9967 | 2.5314 |
| R5 jobsite | 3.1873 | -2.3698 | 0.9971 | 2.5089 |
| Used for the rebuild (all good data together) | 3.1884 | -2.3674 |   |   |
| SG1 on the same basis, for the rig check | 2.7054 | 2.3674 |   |   |
| Does the rebuild give the right damage? Left flange, treatment 1, damage per mile |   |   |   |   |
| Run | Measured SG2 | Rebuilt | Rebuilt / measured |   |
| R1 highway | 0 | 0 | 0.9053 |   |
| R2 county | 0 | 0 | 0.9408 |   |
| R3 city | 0 | 0 | 0.8557 |   |
| R4 haul road (first 71 s) | 0 | 0 | 0.9393 |   |
| R5 jobsite | 0 | 0 | 0.9647 |   |
| R4 full run, rebuilt |   | 0 |   |   |
| R4 full run against its first 71 s, per mile |   |   | 2.6571 |   |
| The rebuild runs 4 to 6 % low on the three surfaces that do most of the flange damage (county, haul road, jobsite), because it leaves out gauge noise. Only the haul road part of the left flange figure is rebuilt, so that figure is low by 4 % at most, and the right flange figure by 6 %. The program … |   |   |   |   |
| The right flange uses the left flange factors swapped (drawing note 5: bracket is symmetric). DTP-0447 step B3 checks this with a gauge pair on the right flange of P-03 before the first bracket runs. |   |   |   |   |

**Sheet: Survey**

| Which fixture loads the bracket the way the truck does |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Static survey of P-03, November 23 and 24, 2026 (data book section 3), against the same gauges on the road. |   |   |   |   |   |   |   |
| FX-118 (used). Overwrite with the January 14 readings to re-check the program |   |   |   |   |   |   |   |
| Case | FL (kN) | FR (kN) | SG1 (µε) | SG2 (µε) | Left actuator (mm) | Right actuator (mm) |   |
| 1 | 40 | 0 | 105 | 126 | 3.66 | -0.8 |   |
| 2 | -40 | 0 | -106 | -126 | -3.65 | 0.79 |   |
| 3 | 0 | 40 | 97 | -95 | -0.8 | 3.66 |   |
| 4 | 0 | -40 | -98 | 96 | 0.78 | -3.65 |   |
| 5 | 40 | 40 | 203 | 28 | 2.85 | 2.87 |   |
| 6 | -40 | -40 | -201 | -30 | -2.85 | -2.87 |   |
| 7 | 40 | -40 | 9 | 221 | 4.45 | -4.45 |   |
| 8 | -40 | 40 | -11 | -221 | -4.45 | 4.44 |   |
| FX-090 (not used) |   |   |   |   |   |   |   |
| Case | FL (kN) | FR (kN) | SG1 (µε) | SG2 (µε) | Left actuator (mm) | Right actuator (mm) |   |
| 1 | 40 | 0 | 116 | 78 | 1.01 | -0.06 |   |
| 2 | -40 | 0 | -116 | -77 | -1.04 | 0.07 |   |
| 3 | 0 | 40 | 104 | -51 | -0.07 | 1.04 |   |
| 4 | 0 | -40 | -107 | 50 | 0.09 | -1.02 |   |
| 5 | 40 | 40 | 224 | 25 | 0.94 | 0.97 |   |
| 6 | -40 | -40 | -219 | -23 | -0.96 | -0.95 |   |
| 7 | 40 | -40 | 11 | 129 | 1.11 | -1.1 |   |
| 8 | -40 | 40 | -13 | -127 | -1.11 | 1.1 |   |
| Gain per kN in one leg (least squares over the eight cases) |   |   |   |   |   |   |   |
| Gain | FX-118 | FX-090 | On the truck (RLDA) | FE model, fixed base | FX-118 / truck | FX-090 / truck | FE / truck |
| HS-1 per kN left leg (MPa) | 0.5477 | 0.6029 | 0.56 | 0.61 | 0.978 | 1.0765 | 1.0892 |
| HS-1 per kN right leg (MPa) | 0.4994 | 0.5434 | 0.4901 | 0.55 | 1.0191 | 1.1088 | 1.1223 |
| HS-2 per kN left leg (MPa) | 0.6486 | 0.3959 | 0.66 | 0.38 | 0.9827 | 0.5998 | 0.5758 |
| HS-2 per kN right leg (MPa) | -0.4959 | -0.2665 | -0.4901 | -0.26 | 1.012 | 0.5438 | 0.5305 |
| Left actuator per kN left leg (mm) | 0.0913 | 0.0257 |   |   |   |   |   |
| Left actuator per kN right leg (mm) | -0.0199 | -0.002 |   |   |   |   |   |
| Right actuator per kN left leg (mm) | -0.0198 | -0.0017 |   |   |   |   |   |
| Right actuator per kN right leg (mm) | 0.0914 | 0.0257 |   |   |   |   |   |
| Two loading conditions, stress per kN of amplitude |   |   |   |   |   |   |   |
| Condition | FX-118 | FX-090 | On the truck |   | FX-118 / truck | FX-090 / truck | Damage on FX-090 / truck, same load |
| In phase, HS-1 | 1.0471 | 1.1463 | 1.0501 |   | 0.9971 | 1.0916 | 1.3008 |
| Out of phase, HS-2 | 1.1445 | 0.6624 | 1.1501 |   | 0.9952 | 0.576 | 0.1911 |
| FX-118 matches the truck within 1 % at both toes. FX-090 and Eric's model both hold the base plate rigid, so the side flange toe sees only 56 to 58 % of its road stress and a fifth of its road damage. That fits the history: 5168033 passed DTP-0391 on FX-090 in phase, then cracked at the side flange … |   |   |   |   |   |   |   |

**Sheet: Slope**

| Weibull slope from our own lab failures (LS-214 5.3) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Bracket 5168033, vrod\_bracket\_test\_history.xlsx. Cycles to first 10 mm crack. |   |   |   |   |   |   |   |
| Side flange toe, INV-24-07: eight failures, one failure mode, FX-118, out of phase, ±45 kN |   |   |   |   |   |   |   |
| Test | Cycles | t = cycles / 1e6 | ln t | Rank | Median rank | ln(-ln(1 - F)) |   |
| 24-213 | 412300 | 0.4123 | -0.886 | 1 | 0.0833 | -2.4417 |   |
| 24-220 | 1016400 | 1.0164 | 0.0163 | 5 | 0.5595 | -0.1986 |   |
| 24-227 | 1641900 | 1.6419 | 0.4959 | 8 | 0.9167 | 0.9102 |   |
| 24-234 | 1093700 | 1.0937 | 0.0896 | 6 | 0.6786 | 0.1266 |   |
| 24-241 | 655800 | 0.6558 | -0.4219 | 2 | 0.2024 | -1.4867 |   |
| 24-248 | 1318200 | 1.3182 | 0.2763 | 7 | 0.7976 | 0.4685 |   |
| 24-255 | 742100 | 0.7421 | -0.2983 | 3 | 0.3214 | -0.9474 |   |
| 24-262 | 871500 | 0.8715 | -0.1375 | 4 | 0.4405 | -0.5436 |   |
| Maximum likelihood, Newton steps |   |   |   |   |   |   |   |
| Iteration | Slope |   |   |   |   | Result | Value |
| 0 | 2 |   |   |   |   | Flange slope, maximum likelihood | 2.8987 |
| 1 | 2.6701 |   |   |   |   | Flange slope, rank regression | 2.5173 |
| 2 | 2.8846 |   |   |   |   | Flange slope, likelihood with small-sample correction | 2.5591 |
| 3 | 2.8986 |   |   |   |   | Gusset slope, maximum likelihood | 3.1483 |
| 4 | 2.8987 |   |   |   |   |   |   |
| 5 | 2.8987 |   |   |   |   |   |   |
| 6 | 2.8987 |   |   |   |   |   |   |
| 7 | 2.8987 |   |   |   |   |   |   |
| 8 | 2.8987 |   |   |   |   |   |   |
| Center gusset toe, over-test 21-03: six failures; other cracks and stops treated as suspensions |   |   |   |   |   |   |   |
| Test | Cycles | t = cycles / 1e6 | Gusset crack? (1 = yes) |   |   | Remark |   |
| 21-143 | 420000 | 0.42 | 0 |   |   | Stopped, rig needed |   |
| 21-150 | 96200 | 0.0962 | 0 |   |   | Bolt hole 3 fretting |   |
| 21-157 | 171500 | 0.1715 | 1 |   |   | Gusset toe |   |
| 21-164 | 259300 | 0.2593 | 1 |   |   | Gusset toe |   |
| 21-171 | 214800 | 0.2148 | 1 |   |   | Gusset toe |   |
| 21-178 | 331900 | 0.3319 | 1 |   |   | Gusset toe |   |
| 21-185 | 348100 | 0.3481 | 0 |   |   | Bolt hole 5 fretting |   |
| 21-192 | 402700 | 0.4027 | 1 |   |   | Gusset toe |   |
| 21-199 | 284600 | 0.2846 | 1 |   |   | Gusset toe |   |
| 21-206 | 420000 | 0.42 | 0 |   |   | Stopped, rig needed |   |
| Iteration | Slope |   |   |   |   |   |   |
| 0 | 2 |   |   |   |   |   |   |
| 1 | 2.762 |   |   |   |   |   |   |
| 2 | 3.1052 |   |   |   |   |   |   |
| 3 | 3.1478 |   |   |   |   |   |   |
| 4 | 3.1483 |   |   |   |   |   |   |
| 5 | 3.1483 |   |   |   |   |   |   |
| 6 | 3.1483 |   |   |   |   |   |   |
| 7 | 3.1483 |   |   |   |   |   |   |
| 8 | 3.1483 |   |   |   |   |   |   |
| The flange set is used for both toes: it is the field failure mode, it was run on the truck-like fixture, and it gives the lower slope of the two. The sets are not pooled, because load, fixture and crack location all differ. The six DTP-0391 runs gave no failures. Eight failures is a small set, so … |   |   |   |   |   |   |   |

**Sheet: Program**

| Block program for one bracket |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amplitude is half the peak to peak. Phase is the lag of FR behind FL. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Passes |   | 28 |   | Aim, share of required damage: HS-1 |   |   |   | 1.04 |   | HS-2 | 1.04 |   | Lives to run on each bracket |   |   |
| Live program (follows the inputs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Condition | FL mean (kN) | FL amp (kN) | FR mean (kN) | FR amp (kN) | Phase (deg) | Aim share | HS-1 range (MPa) | HS-2 L range (MPa) | HS-2 R range (MPa) | Cycles to fail, driven toe | Freq (Hz) | Cycles per pass | Left stroke amp (mm) | Right stroke amp (mm) |
| 1 | In phase | 6 | 45 | 6 | 45 | 0 | 0.13 | 94.2368 | 13.7396 | 13.7396 | 1,742,194.44 | 7.6 | 20450 | 3.2119 | 3.225 |
| 2 | Out of phase | 6 | 48 | 6 | 48 | 180 | 0.13 | 4.6368 | 109.876 | 109.876 | 1,099,141.85 | 4.6 | 10700 | 5.338 | 5.336 |
| 3 | In phase | 6 | 54 | 6 | 54 | 0 | 0.38 | 113.084 | 16.4875 | 16.4875 | 1,008,214.38 | 6.3 | 34550 | 3.8542 | 3.87 |
| 4 | Out of phase | 6 | 59 | 6 | 59 | 180 | 0.38 | 5.6994 | 135.055 | 135.055 | 591863 | 3.7 | 16850 | 6.5613 | 6.5588 |
| 5 | In phase | 6 | 32 | 6 | 32 | 0 | 0.11 | 67.0128 | 9.7704 | 9.7704 | 4,844,893.45 | 8 | 48050 | 2.284 | 2.2933 |
| 6 | Out of phase | 6 | 35 | 6 | 35 | 180 | 0.11 | 3.381 | 80.1176 | 80.1176 | 2,835,132.26 | 6.3 | 23350 | 3.8923 | 3.8908 |
| 7 | In phase | 6 | 52 | 6 | 52 | 0 | 0.38 | 108.896 | 15.8769 | 15.8769 | 1,129,078.49 | 6.6 | 38700 | 3.7115 | 3.7267 |
| 8 | Out of phase | 6 | 57 | 6 | 57 | 180 | 0.38 | 5.5062 | 130.477 | 130.477 | 656376 | 3.8 | 18700 | 6.3389 | 6.3365 |
| Sum, one pass |   |   |   |   |   |   |   |   |   |   |   |   | 211350 |   |   |
|   | Total for one bracket |   |   | HS-1 | HS-2 left | HS-2 right |   |   |   |   |   |   |   |   |   |
|   | Damage given |   |   | 2.5258 | 2.1059 | 2.1059 |   |   | Hours per bracket |   |   |   | 277.265 |   |   |
|   | Damage required |   |   | 2.427 | 2.0148 | 1.9147 |   |   | Running days per bracket |   |   |   | 13.8632 |   |   |
|   | Given / required |   |   | 1.0407 | 1.0452 | 1.0999 |   |   | Cycles per bracket |   |   |   | 5917800 |   |   |
| Released program: the values in DTP-0447 table 6.1 and the CSV (fixed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Passes |   | 28 |   | Lives released for |   |   | 2.2818 |   |   |   |   |   |   |   |   |
| Step | Condition | FL mean (kN) | FL amp (kN) | FR mean (kN) | FR amp (kN) | Phase (deg) | Aim share | HS-1 range (MPa) | HS-2 L range (MPa) | HS-2 R range (MPa) | Cycles to fail, driven toe | Freq (Hz) | Cycles per pass | Left stroke amp (mm) | Right stroke amp (mm) |
| 1 | In phase | 6 | 45 | 6 | 45 | 0 |   | 94.2368 | 13.7396 | 13.7396 | 1,742,194.44 | 7.6 | 20450 | 3.2119 | 3.225 |
| 2 | Out of phase | 6 | 48 | 6 | 48 | 180 |   | 4.6368 | 109.876 | 109.876 | 1,099,141.85 | 4.6 | 10700 | 5.338 | 5.336 |
| 3 | In phase | 6 | 54 | 6 | 54 | 0 |   | 113.084 | 16.4875 | 16.4875 | 1,008,214.38 | 6.3 | 34550 | 3.8542 | 3.87 |
| 4 | Out of phase | 6 | 59 | 6 | 59 | 180 |   | 5.6994 | 135.055 | 135.055 | 591863 | 3.7 | 16850 | 6.5613 | 6.5588 |
| 5 | In phase | 6 | 32 | 6 | 32 | 0 |   | 67.0128 | 9.7704 | 9.7704 | 4,844,893.45 | 8 | 48050 | 2.284 | 2.2933 |
| 6 | Out of phase | 6 | 35 | 6 | 35 | 180 |   | 3.381 | 80.1176 | 80.1176 | 2,835,132.26 | 6.3 | 23350 | 3.8923 | 3.8908 |
| 7 | In phase | 6 | 52 | 6 | 52 | 0 |   | 108.896 | 15.8769 | 15.8769 | 1,129,078.49 | 6.6 | 38700 | 3.7115 | 3.7267 |
| 8 | Out of phase | 6 | 57 | 6 | 57 | 180 |   | 5.5062 | 130.477 | 130.477 | 656376 | 3.8 | 18700 | 6.3389 | 6.3365 |
| Sum, one pass |   |   |   |   |   |   |   |   |   |   |   |   | 211350 |   |   |
|   | Total for one bracket |   |   | HS-1 | HS-2 left | HS-2 right |   |   |   |   |   |   |   |   |   |
|   | Damage given |   |   | 2.5258 | 2.1059 | 2.1059 |   |   | Hours per bracket |   |   |   | 277.265 |   |   |
|   | Damage required |   |   | 2.427 | 2.0148 | 1.9147 |   |   | Running days per bracket |   |   |   | 13.8632 |   |   |
|   | Given / required |   |   | 1.0407 | 1.0452 | 1.0999 |   |   | Cycles per bracket |   |   |   | 5917800 |   |   |
| LS-214 checks on the released program, against the inputs as they stand now |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   | Check |   |   |   |   |   | Value | Limit |   | Result |   |   |   |   |
| 4.1 |   | HS-1, given / required |   |   |   |   |   | 1.0407 | 100 to 115 % |   | OK |   |   |   |   |
| 4.1 |   | HS-2 left, given / required |   |   |   |   |   | 1.0452 | 100 to 115 % |   | OK |   |   |   |   |
| 4.1 |   | HS-2 right, given / required |   |   |   |   |   | 1.0999 | 100 to 115 % |   | OK |   |   |   |   |
| 4.2 |   | In phase: levels, lowest / highest |   |   |   |   |   | 0.5926 | 60 %, 4 levels |   | OK |   |   |   |   |
| 4.2 |   | Out of phase: levels, lowest / highest |   |   |   |   |   | 0.5932 | 60 %, 4 levels |   | OK |   |   |   |   |
| 4.3 |   | Smallest share of damage, any level |   |   |   |   |   | 0.1095 | 10 % |   | OK |   |   |   |   |
| 4.3 |   | Largest share of damage, any level |   |   |   |   |   | 0.38 | 40 % |   | OK |   |   |   |   |
| 4.4 |   | Largest HS-1 range (MPa) |   |   |   |   |   | 113.084 | 114.97 |   | OK |   |   |   |   |
| 4.4 |   | Largest HS-2 left range (MPa) |   |   |   |   |   | 135.055 | 139.31 |   | OK |   |   |   |   |
| 4.4 |   | Largest HS-2 right range (MPa) |   |   |   |   |   | 135.055 | 137.79 |   | OK |   |   |   |   |
| 4.4 |   | Left leg, highest tension (kN) |   |   |   |   |   | 65 | 66.52 |   | OK |   |   |   |   |
| 4.4 |   | Left leg, deepest compression (kN) |   |   |   |   |   | -53 | -57.82 |   | OK |   |   |   |   |
| 4.4 |   | Right leg, highest tension (kN) |   |   |   |   |   | 65 | 69.14 |   | OK |   |   |   |   |
| 4.4 |   | Right leg, deepest compression (kN) |   |   |   |   |   | -53 | -54.54 |   | OK |   |   |   |   |
| 4.5 |   | Highest average oil flow (L/min) |   |   |   |   |   | 56.929 | 60 |   | OK |   |   |   |   |
| 4.5 |   | Highest peak flow, one valve (L/min) |   |   |   |   |   | 44.7953 | 57 |   | OK |   |   |   |   |
| 4.5 |   | Highest frequency (Hz) |   |   |   |   |   | 8 | 8 |   | OK |   |   |   |   |
| 5.2 |   | Lives credited to one bracket |   |   |   |   |   | 2.2818 | 3 |   | OK |   |   |   |   |
| 6, book |   | Steps, passes, cycles per step (data book limits) |   |   |   |   |   | 10700 | 50 or more |   | OK |   |   |   |   |
|   |   | Live program and released program are the same |   |   |   |   |   | 0 | 0 |   | OK |   |   |   |   |
| Oil: each actuator uses piston area x 4 x stroke amplitude every cycle (equal area, both directions). Peak valve flow falls at mid-stroke, where the leg load is near its mean and almost the full 207 bar is there to drive it, so the 70 bar rating is a safe limit. If a check reads REISSUE, the CSV … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sample size**

| How many brackets, and for how long |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Zero failures. Lives on each bracket = \[ln(1 - C) / (n ln R)\] ^ (1 / slope). |   |   |   |   |   |   |   |
| Options for the slot |   |   |   |   |   |   |   |
| Brackets on test | Lives on each | Within 3 lives? | Hours each | Days each (whole) | Calendar days needed | Days booked | Fits? |
| 2 | 2.2818 | Yes | 277.265 | 14 | 37 | 40 | Yes |
| 3 | 1.9839 | Yes | 241.071 | 13 | 49 | 40 | No |
| 4 | 1.7965 | Yes | 218.295 | 11 | 55 | 40 | No |
| 5 | 1.6634 | Yes | 202.121 | 11 | 67 | 40 | No |
| 6 | 1.562 | Yes | 189.799 | 10 | 73 | 40 | No |
| 22 | 0.9977 | Yes | 121.235 | 7 | 183 | 40 | No |
| Rig hours per life, live program | 121.513 |   |   |   |   |   |   |
| Fixed days: install, survey, first fit, strip, shutdown | 8 |   |   |   |   |   |   |
| If all six had to go through this slot |   |   |   |   |   |   |   |
| Lives each bracket would get | 0.7407 |   |   |   |   |   |   |
| Reliability at 90 % confidence, no failures | 0.4 |   |   |   |   |   |   |
| What the released test shows if the true slope is different (two brackets, no failures) |   |   |   |   |   |   |   |
| Slope | Reliability at the set confidence | Confidence in the set reliability | Basis |   |   |   |   |
| 3.1483 | 0.9178 | 0.9409 | Gusset failures, likelihood |   |   |   |   |
| 2.8987 | 0.9 | 0.9 | Flange failures, likelihood (used) |   |   |   |   |
| 2.5591 | 0.8699 | 0.8245 | Flange, small-sample corrected |   |   |   |   |
| 2.5173 | 0.8656 | 0.8138 | Flange, rank regression |   |   |   |   |
| 2 | 0.8016 | 0.6662 | LS-214 5.3 default |   |   |   |   |
| If one bracket cracks early and the other runs out (or both crack) |   |   |   |   |   |   |   |
| First bracket cracks at (lives) | Second bracket reaches (lives) | Cracked brackets | Total, sum of lives ^ slope | Reliability at the life target | Miles shown at the set R and C |   |   |
| 0.5 | 2.2818 | 1 | 11.0617 | 0.7035 | 164000 |   |   |
| 1 | 2.2818 | 1 | 11.9276 | 0.7217 | 169000 |   |   |
| 1.5 | 2.2818 | 1 | 14.1667 | 0.7599 | 179000 |   |   |
| 2 | 2.2818 | 1 | 18.3849 | 0.8093 | 196000 |   |   |
| 1 | 1 | 2 | 2 | 0.0699 | 82000 |   |   |
| 1.5 | 1.5 | 2 | 6.4783 | 0.4397 | 123000 |   |   |
| 2 | 2 | 2 | 14.9146 | 0.6999 | 164000 |   |   |
| Weibull with the slope held at the value in use, chi-square bound with 2r + 2 degrees of freedom. LS-214 gives no route to a release claim after a failure, so these are for the review discussion only. Confidence is the value on Inputs. |   |   |   |   |   |   |   |
| What Eric's S-N data says about the odds of a pass |   |   |   |   |   |   |   |
| Weld toe | Damage in the test, one bracket | Median damage at failure | Chance one bracket survives | Survives the life target, 90th percentile customer |   |   |   |
| HS-1 gusset toe | 2.5258 | 2.5119 | 0.4952 | 0.969 |   |   |   |
| HS-2 left flange toe | 2.1059 | 2.5119 | 0.6491 | 0.9884 |   |   |   |
| HS-2 right flange toe | 2.1059 | 2.5119 | 0.6491 | 0.9914 |   |   |   |
| All three toes, one bracket |   |   | 0.2086 | 0.9495 |   |   |   |
| Both brackets pass, toes independent |   |   | 0.0435 |   |   |   |   |
| Both brackets pass, gusset toe alone |   |   | 0.2453 |   |   |   |   |
| Six brackets at their shorter life, toes independent |   |   | 0.0575 |   |   |   |   |
| Both brackets pass, if the spread follows the Weibull slope |   |   | 0.322 |   |   |   |   |
| The 97.7 % curve sits two standard deviations below the median, so a median weld fails at damage 2.5. The bracket looks about right for the life target, but a zero-failure test has to run it close to the median life, so a crack is quite likely even if the part is good. Using six brackets does not … |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Calendar for TS-4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Whole days. Work that would fall on the pump shutdown moves past it. |   |   |   |   |   |
| Activity | Days | First day | Last day | Remark | Working: day count |
| Install and align FX-118 | 3 | 2027-01-11 | 2027-01-13 |   | 2027-01-13 |
| Static survey with P-03, tuning | 1 | 2027-01-14 | 2027-01-14 |   | 2027-01-14 |
| P-03 out, bracket 1 in | 1 | 2027-01-15 | 2027-01-15 |   | 2027-01-15 |
| Run bracket 1 | 14 | 2027-01-16 | 2027-01-29 |   | 2027-01-29 |
| Change to bracket 2 | 1 | 2027-01-30 | 2027-02-01 | Includes the pump shutdown | 2027-02-01 |
| Run bracket 2 | 14 | 2027-02-02 | 2027-02-15 |   | 2027-02-15 |
| Change to bracket 3 | 0 |   |   |   | 2027-02-15 |
| Run bracket 3 | 0 |   |   |   | 2027-02-15 |
| Change to bracket 4 | 0 |   |   |   | 2027-02-15 |
| Run bracket 4 | 0 |   |   |   | 2027-02-15 |
| Change to bracket 5 | 0 |   |   |   | 2027-02-15 |
| Run bracket 5 | 0 |   |   |   | 2027-02-15 |
| Change to bracket 6 | 0 |   |   |   | 2027-02-15 |
| Run bracket 6 | 0 |   |   |   | 2027-02-15 |
| Last MPI, strip the station | 1 | 2027-02-16 | 2027-02-16 |   | 2027-02-16 |
| Last bracket finishes |   | 2027-02-15 |   |   |   |
| Station clear |   | 2027-02-16 |   |   |   |
| Days in hand before the booking ends |   | 3 |   |   |   |

## DTP-0447\_rev\_A.docx

[Open the file](output/DTP-0447_rev_A.docx) · Word document, 389 KB

| **Rev** | **Date**           | **Prepared** | **Approved** |
|---------|--------------------|--------------|--------------|
| A       | 2026-12-14         | Helen Rose   | Martha McCoy |
|         | Signature and date |              |              |

#### 1. Purpose and claim

This test checks the weld life of V-rod frame bracket 5174820 under braking, drive and side loads before release. It replaces bracket 5168033 on the vocational 6x4 trucks.

**If both brackets pass, the claim is R90C90 at 250,000 miles for the 90th percentile customer** (LS-214 2.1 and 2.2), at the center gusset weld toe (HS-1) and at both side flange weld toes (HS-2).

The claim rests on the road loads in RLDA 26-118 (one truck, five surfaces), a Weibull slope of 2.90 from eight lab failures of 5168033, and fixture FX-118. It does not cover corrosion.

**What changes from DTP-0391**

| **Item**   | **DTP-0391**        | **DTP-0447**                   | **Why**                                                                                                       |
|------------|---------------------|--------------------------------|---------------------------------------------------------------------------------------------------------------|
| Fixture    | FX-090, rigid plate | FX-118, rails and crossmember  | FX-118 matches the truck strains within 1 %. On FX-090 the side flange toe sees only 58 % of its road stress. |
| Loading    | In phase only       | In phase and 180° out of phase | In-phase load hardly works the side flanges. 5168033 passed DTP-0391, then cracked there in service.          |
| Program    | One level           | Eight steps, 28 passes         | LS-214 rev F, section 4                                                                                       |
| Brackets   | Six                 | Two, at 2.28 lives each        | Six do not fit the slot                                                                                       |
| Interlocks | ±60 kN, ±4 mm       | See section 7                  | The old limits would stop this program on step 3.                                                             |

#### 2. References

Drawing 5174820 rev B. Report SA-26-203 (stress and fatigue data). RLDA 26-118. LS-214 rev F. TS-4 rig data book rev 11. DTP-0447_load_workbook.xlsx (derivation). DTP-0447_block_program.csv (controller file).

#### 3. Test parts

- Six pilot brackets 5174820 rev B, e-coated, due January 8. Record mill and weld lot. Stamp each 1 to 6 on the base plate edge.

- **Run brackets 1 and 2.** Give out the numbers by drawing lots before anyone inspects the welds. If there is more than one weld lot, brackets 1 and 2 must come from different lots.

- Keep brackets 3 to 6 untouched in the lab. None goes on the rig without Martha McCoy’s written agreement.

- Prototype P-03, with its road gauges, is for the static survey only.

#### 4. Equipment

| **Item**    | **Detail**                                                                                                                                                    |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Station     | TS-4, two 100 kN actuators with ±125 kN load cells (calibration due 2027-08-14)                                                                               |
| Fixture     | **FX-118**: two 1.4 m production rails, production crossmember, pedestals. Not FX-090.                                                                        |
| Legs        | Two instrumented dummy V-rod legs, spherical ends. Gauge bar for 32°.                                                                                         |
| Survey part | P-03 with SG1 and SG2. Before January 11, add gauge pair SG2R at the right side flange toe, the mirror of SG2: 4.8 mm and 12 mm from the toe (0.4t and 1.0t). |
| Fasteners   | Three sets of six M16 x 2.0 class 10.9 flange bolts and class 10 nuts: P-03, bracket 1, bracket 2. One spare set.                                             |
| Tools       | Torque wrench 60 to 340 N·m. Wet fluorescent MPI kit. Paint pen. 0.05 mm feeler gauge. Camera and scale.                                                      |

#### 5. Setup

##### 5.1 How the load goes in and out

Each actuator pushes and pulls along one dummy leg, 32° from the truck centerline and 105 mm above the crossmember face. The load passes from the leg through the leg ear, the bracket welds and the six bolts into the crossmember, as on the truck. The rails carry it to the pedestals and the bedplate. The reaction frame carries the other end of each actuator to the same bedplate. Figure 1 shows the setup.

Largest loads on the fixture: 102 kN fore and aft (step 3) and 63 kN sideways (step 4). The fore and aft load turns the bolted joint with 10.7 kN·m.

##### 5.2 Install the fixture (January 11 to 13)

**A1** Lock out the station.

**A2** MPI the FX-118 crossmember at the six bracket holes and at its joints to the rails. It has already carried 7.75 million cycles in 2024. If there is any crack, stop and tell Bobby Soto.

**A3** Set the pedestals on the T-slots and clamp the rail ends. Torque the T-slot clamps to 400 N·m.

**A4** Set both actuators to 32° with the gauge bar, within 0.5°. Set the load line 105 mm above the crossmember face, within 2 mm.

**A5** Remove the lock. With no bracket fitted, trip every interlock in section 7 once and see that the station does what the table says. Use temporary low limits for load and displacement.

(picture)

**Figure 1. Setup on TS-4 with FX-118.** Not to scale outside the bracket. Left and right are as seen looking forward.

##### 5.3 Static survey with P-03 (January 14)

**B1** Fit P-03 as in steps C2 to C6.

**B2** Connect the SG1 and SG2 pairs to the four strain inputs. Shunt check. Zero at no load. Set the strain interlock to ±400 µε.

**B3** Apply the eight cases in table 5.1 and log strain and displacement. Then connect the SG2R pair in place of SG1 and repeat all eight.

**B4** Compare with table 5.1. It holds the November readings on FX-118. **Accept** each strain within 5 % or 6 µε, whichever is larger, and each displacement within 5 % or 0.10 mm, whichever is larger.

**B5** Helen Rose enters the readings on the Survey sheet of the load workbook. The released program must still give 100 to 115 % at all three toes. That allows about 1.3 % low or 1.5 % high on the November strains. If it does not, she issues a new file and a new revision of table 6.1 before bracket 1 runs.

**B6** Tune each step of table 6.1 on P-03 for 200 cycles. Load peaks must hold within 1 % of the amplitude. Strain ranges must be within 5 % of table 6.2.

**B7** Helen Rose signs sheet B. Take P-03 off.

**Table 5.1. Static survey cases and expected readings**

| **Case** | **FL (kN)** | **FR (kN)** | **SG1 (µε)** | **SG2 (µε)** | **SG2R (µε)** | **Left disp. (mm)** | **Right disp. (mm)** |
|----------|-------------|-------------|--------------|--------------|---------------|---------------------|----------------------|
| 1        | +40         | 0           | +105         | +126         | −95           | +3.66               | −0.80                |
| 2        | −40         | 0           | −106         | −126         | +96           | −3.65               | +0.79                |
| 3        | 0           | +40         | +97          | −95          | +126          | −0.80               | +3.66                |
| 4        | 0           | −40         | −98          | +96          | −126          | +0.78               | −3.65                |
| 5        | +40         | +40         | +203         | +28          | +28           | +2.85               | +2.87                |
| 6        | −40         | −40         | −201         | −30          | −30           | −2.85               | −2.87                |
| 7        | +40         | −40         | +9           | +221         | −221          | +4.45               | −4.45                |
| 8        | −40         | +40         | −11          | −221         | +221          | −4.45               | +4.44                |

SG2R was not gauged in November. Its values are the SG2 readings mirrored.

##### 5.4 Fit each bracket (January 15 and February 1)

**C1** Check the stamp against sheet A. MPI the six weld toes in figure 2. This is the pass 0 inspection. A bracket with any indication does not run. Tell Helen Rose.

**C2** Lock out the station. Clean the crossmember face and the base plate. Fit six new bolts and nuts. No oil on the threads.

**C3** Torque in sequence 2-5-1-6-3-4, first to 140 N·m, then to 280 N·m. Paint a witness mark across each nut, bolt and plate.

**C4** Fit the dummy legs. Check both at 32° with the gauge bar, within 0.5°.

**C5** Zero the load cells with the legs hanging free. Connect the clevis pins. Zero the displacements at zero load.

**C6** Close the guard and remove the lock. Ramp both legs to +20 kN, then −20 kN, three times. Load must return to zero within 0.2 kN and displacement within 0.1 mm.

**C7** Apply cases 5 to 8 of table 5.1. Displacements must be within 5 % of the P-03 readings from January 14. If not, check torque and angle and repeat from C3 with new bolts.

**C8** Load DTP-0447_block_program.csv. Check part number, 28 passes and all eight steps on the screen against table 6.1. A second person checks and signs.

**C9** Set the interlocks in section 7. Run 1,000 cycles of each step, attended. Store the displacement range of each step, each actuator, as its baseline. These cycles are extra and are not counted.

**C10** Start the program at pass 1. It may then run unattended.

#### 6. Load program

All waves are sine, under load control. One pass is the eight steps in order. **One bracket gets 28 passes.** Phase is the lag of the right leg behind the left.

**Table 6.1. Block program, one bracket**

| **Step** | **Left leg (kN)** | **Right leg (kN)** | **Phase (deg)** | **Freq. (Hz)** | **Cycles per pass** | **Cycles in 28 passes** | **Peak / valley (kN)** |
|----------|-------------------|--------------------|-----------------|----------------|---------------------|-------------------------|------------------------|
| 1        | +6 ± 45           | +6 ± 45            | 0               | 7.6            | 20,450              | 572,600                 | +51 / −39              |
| 2        | +6 ± 48           | +6 ± 48            | 180             | 4.6            | 10,700              | 299,600                 | +54 / −42              |
| 3        | +6 ± 54           | +6 ± 54            | 0               | 6.3            | 34,550              | 967,400                 | +60 / −48              |
| 4        | +6 ± 59           | +6 ± 59            | 180             | 3.7            | 16,850              | 471,800                 | +65 / −53              |
| 5        | +6 ± 32           | +6 ± 32            | 0               | 8.0            | 48,050              | 1,345,400               | +38 / −26              |
| 6        | +6 ± 35           | +6 ± 35            | 180             | 6.3            | 23,350              | 653,800                 | +41 / −29              |
| 7        | +6 ± 52           | +6 ± 52            | 0               | 6.6            | 38,700              | 1,083,600               | +58 / −46              |
| 8        | +6 ± 57           | +6 ± 57            | 180             | 3.8            | 18,700              | 523,600                 | +63 / −51              |
| **Sum**  |                   |                    |                 |                | **211,350**         | **5,917,800**           |                        |

One pass takes 9.9 hours with 12 s at each step change. One bracket takes 277 hours, or 13.9 running days at 20 hours a day. Two passes fill one running day.

**Table 6.2. What each step does, and what the station needs**

| **Step** | **Weld toe driven** | **Stress range (MPa)** | **Strain range on P-03 (µε)** | **Disp. range (mm)** | **Share of damage** | **Oil, both (L/min)** | **Peak flow, one valve (L/min)** |
|----------|---------------------|------------------------|-------------------------------|----------------------|---------------------|-----------------------|----------------------------------|
| 1        | HS-1, gusset        | 94                     | SG1 455                       | 6.4                  | 13 %                | 57                    | 45                               |
| 2        | HS-2, flanges       | 110                    | SG2 531                       | 10.7                 | 13 %                | 57                    | 45                               |
| 3        | HS-1, gusset        | 113                    | SG1 546                       | 7.7                  | 38 %                | 56                    | 44                               |
| 4        | HS-2, flanges       | 135                    | SG2 652                       | 13.1                 | 38 %                | 56                    | 44                               |
| 5        | HS-1, gusset        | 67                     | SG1 324                       | 4.6                  | 11 %                | 42                    | 33                               |
| 6        | HS-2, flanges       | 80                     | SG2 387                       | 7.8                  | 11 %                | 57                    | 45                               |
| 7        | HS-1, gusset        | 109                    | SG1 526                       | 7.4                  | 38 %                | 57                    | 45                               |
| 8        | HS-2, flanges       | 130                    | SG2 630                       | 12.7                 | 38 %                | 56                    | 44                               |

Limits: 60 L/min average oil for both actuators, 57 L/min rated flow at each valve, 8 Hz. Oil per actuator is piston area x 4 x stroke amplitude x frequency. The largest ranges counted on the road are 115 MPa at HS-1, 139 MPa at HS-2 left and 138 MPa at HS-2 right. The largest leg loads on the road are +66.5 / −57.8 kN left and +69.1 / −54.5 kN right. No step exceeds any of these.

**Table 6.3. Damage on one bracket (LS-214 4.1, 100 to 115 %)**

| **Weld toe**        | **250,000 miles, 90th percentile customer** | **Required, x 2.28 lives** | **Given by 28 passes** | **Given / required** |
|---------------------|---------------------------------------------|----------------------------|------------------------|----------------------|
| HS-1, center gusset | 1.064                                       | 2.427                      | 2.526                  | 104.1 %              |
| HS-2, left flange   | 0.883                                       | 2.015                      | 2.106                  | 104.5 %              |
| HS-2, right flange  | 0.839                                       | 1.915                      | 2.106                  | 110.0 %              |

#### 7. Interlocks

All are live for every unattended hour. A change to any number needs a new revision of this procedure.

| **Interlock**             | **Setting**                                                  | **Station does**       |
|---------------------------|--------------------------------------------------------------|------------------------|
| Load, upper               | +67 kN, either leg (program peak +65)                        | Ramp to zero, pump off |
| Load, lower               | −55 kN, either leg (program valley −53)                      | Ramp to zero, pump off |
| Load error                | 2 kN peak                                                    | Ramp to zero, pump off |
| Displacement, upper       | +8.0 mm, either actuator (expected peak +7.0)                | Ramp to zero, pump off |
| Displacement, lower       | −7.1 mm, either actuator (expected valley −6.1)              | Ramp to zero, pump off |
| Displacement range change | ±10 % from the stored baseline of that step, either actuator | Ramp to zero, pump off |
| Strain limit              | ±400 µε, SG1, SG2, SG2R. Survey of P-03 only.                | Ramp to zero, pump off |
| Oil temperature           | 60 °C                                                        | Ramp to zero, pump off |
| Oil level                 | Low level switch                                             | Pump off               |
| Guard door                | Open                                                         | Pump off               |
| E-stop                    | Pressed                                                      | Pump off               |

**Who may restart**

| **Stop**                                  | **Before restart**                                                                   | **Who signs sheet E**         |
|-------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------|
| Guard, oil, E-stop, or a hold by the crew | Find the cause and log it                                                            | Lab supervisor                |
| Load limit, load error                    | As above. Check the peaks on the log for any load past +67 or −55 kN. Repeat step C6 | Lab supervisor                |
| Displacement limit or range change        | MPI all six toes. Check bolts and fixture. Repeat step C7                            | Lab supervisor and Helen Rose |
| Crack or bolt failure                     | Section 9. No restart                                                                | —                             |

A restart picks up at the cycle where the program stopped. Never reset the pass count and never store a new baseline on a bracket that has started.

#### 8. Running and inspection

##### 8.1 Every running day, after the second pass

- Read the peak and valley log for steps 3 and 4. Both legs must be within 1 % of the amplitude. If not, stop and retune.

- Read the displacement range change for every step and enter the largest on sheet D.

- On weekdays, look over the welds, the witness marks and the fixture with the station locked out. At weekends the rig runs unattended and the log is read on Monday.

##### 8.2 MPI stops

Inspect by wet fluorescent MPI at zero load, station locked out, on **both sides of welds W1, W2 and W3** (six toes, figure 2). Look at the leg ear and tie strap welds and the base plate round each bolt with the black light as well. Clean off the ink before restart. The stops fall on weekdays.

**Table 8.1. MPI stops**

| **Bracket 1, pass** | **Cycles** | **Lives** | **Date**   | **Bracket 2, pass** | **Cycles** | **Lives** | **Date**   |
|---------------------|------------|-----------|------------|---------------------|------------|-----------|------------|
| 0                   | 0          | 0         | Fri Jan 15 | 0                   | 0          | 0         | Mon Feb 1  |
| 6                   | 1,268,100  | 0.5       | Mon Jan 18 | 4                   | 845,400    | 0.3       | Wed Feb 3  |
| 10                  | 2,113,500  | 0.8       | Wed Jan 20 | 8                   | 1,690,800  | 0.7       | Fri Feb 5  |
| 14                  | 2,958,900  | 1.1       | Fri Jan 22 | 14                  | 2,958,900  | 1.1       | Mon Feb 8  |
| 20                  | 4,227,000  | 1.6       | Mon Jan 25 | 18                  | 3,804,300  | 1.5       | Wed Feb 10 |
| 24                  | 5,072,400  | 2.0       | Wed Jan 27 | 22                  | 4,649,700  | 1.8       | Fri Feb 12 |
| 28                  | 5,917,800  | 2.3       | Fri Jan 29 | 28                  | 5,917,800  | 2.3       | Mon Feb 15 |

One life is 250,000 miles for the 90th percentile customer and takes 12.3 passes.

(picture)

**Figure 2. Weld toes and bolt numbers.** SG1, SG2 and SG2R are on P-03 only.

##### 8.3 A crack shorter than 10 mm

This is not a failure (LS-214 8.2). Mark both ends, measure, photograph and log it on sheet F. Keep running. From then on do the MPI after every second pass, weekends included, until the bracket fails or finishes.

##### 8.4 After pass 28

MPI on the fixture. Take the bracket off and record the torque at which each bolt breaks loose. MPI the whole bracket, with the underside and the six bolt holes.

##### 8.5 Calendar

| **Dates, 2027**           | **Work**                                                |
|---------------------------|---------------------------------------------------------|
| Mon Jan 11 to Wed Jan 13  | Install and align FX-118                                |
| Thu Jan 14                | Static survey with P-03, tuning                         |
| Fri Jan 15                | Fit bracket 1 and start it the same evening             |
| Sat Jan 16 to Fri Jan 29  | Bracket 1, 28 passes                                    |
| Sat Jan 30 and Sun Jan 31 | Pump room shutdown, no oil                              |
| Mon Feb 1                 | Change to bracket 2                                     |
| Tue Feb 2 to Mon Feb 15   | Bracket 2, 28 passes                                    |
| Tue Feb 16                | Last MPI, strip the station                             |
| Wed Feb 17 to Fri Feb 19  | In hand. Cab mount program starts Saturday, February 20 |

#### 9. Failure, stop rules and acceptance

##### 9.1 A bracket has failed when any of these is first met

- a crack of 10 mm or longer, at any weld or in parent metal, bolt holes included

- a change of 15 % in displacement range at constant load, either actuator, any step

- a broken or loose fastener. Loose means a witness mark has moved or the 0.05 mm feeler goes under a bolt or nut flange.

##### 9.2 If a bracket cracks before pass 28

**1** Ramp to zero and lock out. Leave the bracket on the rig. It gets no more cycles.

**2** Record pass, step, cycle count, crack position and length on sheet F. Photograph with a scale. Photograph the witness marks.

**3** Tell Helen Rose and Martha McCoy the same day. Martha McCoy tells Rosa Perez.

**4** **The R90C90 claim is lost, and it cannot be won back in this slot.** Do not restart the count, repair the bracket, or swap in one of brackets 3 to 6 to replace the result.

**5** The result is void only if the log shows a load past +67 or −55 kN, or if the setup was wrong (torque, angle, cracked fixture). Martha McCoy decides in writing, from the log, before the crack is opened. Only then may bracket 3 take its place.

**6** Go on to the next bracket with the same program, all 28 passes. The second result sets what can still be said at the review.

**7** Section the crack. Structures gets the fracture face and a weld section. Compare the start point with HS-1 and HS-2.

**Table 9.1. What the test still shows at 90 % confidence after a failure**

| **Result**                                          | **Reliability at 250,000 miles** | **R90C90 life** |
|-----------------------------------------------------|----------------------------------|-----------------|
| One cracks at 1.0 life (pass 12), the other passes  | 72 %                             | 169,000 miles   |
| One cracks at 2.0 lives (pass 24), the other passes | 81 %                             | 196,000 miles   |
| Both crack at 1.0 life                              | 7 %                              | 82,000 miles    |
| Both crack at 2.0 lives                             | 70 %                             | 164,000 miles   |

These are for discussion at the release review. LS-214 gives no release on them. Other cases are on the Sample size sheet of the workbook.

##### 9.3 Stop rules

| **If**                                                                   | **Then**                                                                                                                                  |
|--------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Bracket 1 is not finished when the oil goes off at the end of January 29 | Hold at the end of a pass. Leave the bracket on the rig. Finish on February 1, then change over. This uses one of the three days in hand. |
| Bracket 2 is not running by February 5                                   | It cannot finish by February 18. Tell Martha McCoy that day. Do not cut the passes.                                                       |
| The FX-118 crossmember or rail cracks, or a clamp moves                  | Not a bracket failure. Stop, repair, then repeat step C7. Tell Helen Rose, who decides if the survey has to be repeated.                  |
| A program change is proposed for any reason                              | Stop. Only a new revision of this procedure can change the program.                                                                       |
| Both brackets have cracked                                               | Stop the test. Martha McCoy decides what is done with brackets 3 to 6.                                                                    |

##### 9.4 Acceptance

The bracket is accepted if **brackets 1 and 2 both complete 28 passes (5,917,800 cycles) with no failure**. One failure means the test has not shown R90C90. A bracket that finishes with a crack under 10 mm has passed, and the crack is reported.

#### 10. Records

File the log, survey, MPI photos, torque sheets and sheets A to G under DTP-0447 and the test number. Keep both tested brackets, and any failed part, for two years. Helen Rose sends the result to Martha McCoy and Rosa Perez within two working days of the last pass, before the February 24 review.

#### Record sheets

##### Sheet A. Brackets received

| **No.** | **Mill heat** | **Weld lot** | **Received** | **Rev B, e-coat and mass OK** | **On test?** | **Initials** |
|---------|---------------|--------------|--------------|-------------------------------|--------------|--------------|
| 1       |               |              |              |                               | Yes          |              |
| 2       |               |              |              |                               | Yes          |              |
| 3       |               |              |              |                               | No, hold     |              |
| 4       |               |              |              |                               | No, hold     |              |
| 5       |               |              |              |                               | No, hold     |              |
| 6       |               |              |              |                               | No, hold     |              |

##### Sheet B. Fixture and static survey, P-03

| **Check**                                          | **Reading** | **OK** | **Initials** |
|----------------------------------------------------|-------------|--------|--------------|
| A2 MPI of FX-118 crossmember and joints            |             |        |              |
| A3 T-slot clamps 400 N·m                           |             |        |              |
| A4 Leg angle left / right (32° ± 0.5°)             |             |        |              |
| A4 Load line height (105 ± 2 mm)                   |             |        |              |
| A5 Every interlock tripped                         |             |        |              |
| B2 Shunt check SG1 / SG2 / SG2R                    |             |        |              |
| B6 Load peaks within 1 %, strain ranges within 5 % |             |        |              |

| **Case** | **FL** | **FR** | **SG1 (µε)** | **SG2 (µε)** | **SG2R (µε)** | **Left disp. (mm)** | **Right disp. (mm)** | **In band?** |
|----------|--------|--------|--------------|--------------|---------------|---------------------|----------------------|--------------|
| 1        | +40    | 0      |              |              |               |                     |                      |              |
| 2        | −40    | 0      |              |              |               |                     |                      |              |
| 3        | 0      | +40    |              |              |               |                     |                      |              |
| 4        | 0      | −40    |              |              |               |                     |                      |              |
| 5        | +40    | +40    |              |              |               |                     |                      |              |
| 6        | −40    | −40    |              |              |               |                     |                      |              |
| 7        | +40    | −40    |              |              |               |                     |                      |              |
| 8        | −40    | +40    |              |              |               |                     |                      |              |

| **Given / required from the workbook, with these readings**           | **HS-1** | **HS-2 left** | **HS-2 right** |
|-----------------------------------------------------------------------|----------|---------------|----------------|
| Must be 100 to 115 %. Released to run: Helen Rose, signature and date |          |               |                |

##### Sheet C1. Setup, bracket 1

| **Lot** | **Start date and time** | **Torque wrench no. and cal. date** | **Technician** |
|---------|-------------------------|-------------------------------------|----------------|
|         |                         |                                     |                |

| **Check**                                        | **Reading** | **OK** | **Initials** |
|--------------------------------------------------|-------------|--------|--------------|
| C1 Pass 0 MPI, six toes clear                    |             |        |              |
| C3 Torque 140 then 280 N·m, sequence 2-5-1-6-3-4 |             |        |              |
| C3 Six witness marks                             |             |        |              |
| C4 Leg angle left / right (32° ± 0.5°)           |             |        |              |
| C5, C6 Zero returns within 0.2 kN and 0.1 mm     |             |        |              |
| C7 Disp. cases 5 to 8 within 5 % of P-03         |             |        |              |
| C8 File and 28 passes checked by second person   |             |        |              |
| C9 Interlocks set, baselines stored              |             |        |              |

| **Baseline range (mm), step** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |
|-------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|
| Left actuator                 |       |       |       |       |       |       |       |       |
| Right actuator                |       |       |       |       |       |       |       |       |

##### Sheet D1. Running and inspection, bracket 1

| **Pass** | **Plan**   | **Cycles** | **FL step 4 (+65 / −53)** | **FR step 4 (+65 / −53)** | **Range change L (%)** | **Range change R (%)** | **MPI result** | **Marks OK** | **Initials** |
|----------|------------|------------|---------------------------|---------------------------|------------------------|------------------------|----------------|--------------|--------------|
| 2        | Sat Jan 16 | 422,700    |                           |                           |                        |                        | —              |              |              |
| 4        | Sun Jan 17 | 845,400    |                           |                           |                        |                        | —              |              |              |
| **6**    | Mon Jan 18 | 1,268,100  |                           |                           |                        |                        | **MPI due**    |              |              |
| 8        | Tue Jan 19 | 1,690,800  |                           |                           |                        |                        | —              |              |              |
| **10**   | Wed Jan 20 | 2,113,500  |                           |                           |                        |                        | **MPI due**    |              |              |
| 12       | Thu Jan 21 | 2,536,200  |                           |                           |                        |                        | —              |              |              |
| **14**   | Fri Jan 22 | 2,958,900  |                           |                           |                        |                        | **MPI due**    |              |              |
| 16       | Sat Jan 23 | 3,381,600  |                           |                           |                        |                        | —              |              |              |
| 18       | Sun Jan 24 | 3,804,300  |                           |                           |                        |                        | —              |              |              |
| **20**   | Mon Jan 25 | 4,227,000  |                           |                           |                        |                        | **MPI due**    |              |              |
| 22       | Tue Jan 26 | 4,649,700  |                           |                           |                        |                        | —              |              |              |
| **24**   | Wed Jan 27 | 5,072,400  |                           |                           |                        |                        | **MPI due**    |              |              |
| 26       | Thu Jan 28 | 5,495,100  |                           |                           |                        |                        | —              |              |              |
| **28**   | Fri Jan 29 | 5,917,800  |                           |                           |                        |                        | **MPI due**    |              |              |

##### Sheet C2. Setup, bracket 2

| **Lot** | **Start date and time** | **Torque wrench no. and cal. date** | **Technician** |
|---------|-------------------------|-------------------------------------|----------------|
|         |                         |                                     |                |

| **Check**                                        | **Reading** | **OK** | **Initials** |
|--------------------------------------------------|-------------|--------|--------------|
| C1 Pass 0 MPI, six toes clear                    |             |        |              |
| C3 Torque 140 then 280 N·m, sequence 2-5-1-6-3-4 |             |        |              |
| C3 Six witness marks                             |             |        |              |
| C4 Leg angle left / right (32° ± 0.5°)           |             |        |              |
| C5, C6 Zero returns within 0.2 kN and 0.1 mm     |             |        |              |
| C7 Disp. cases 5 to 8 within 5 % of P-03         |             |        |              |
| C8 File and 28 passes checked by second person   |             |        |              |
| C9 Interlocks set, baselines stored              |             |        |              |

| **Baseline range (mm), step** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |
|-------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|
| Left actuator                 |       |       |       |       |       |       |       |       |
| Right actuator                |       |       |       |       |       |       |       |       |

##### Sheet D2. Running and inspection, bracket 2

| **Pass** | **Plan**   | **Cycles** | **FL step 4 (+65 / −53)** | **FR step 4 (+65 / −53)** | **Range change L (%)** | **Range change R (%)** | **MPI result** | **Marks OK** | **Initials** |
|----------|------------|------------|---------------------------|---------------------------|------------------------|------------------------|----------------|--------------|--------------|
| 2        | Tue Feb 2  | 422,700    |                           |                           |                        |                        | —              |              |              |
| **4**    | Wed Feb 3  | 845,400    |                           |                           |                        |                        | **MPI due**    |              |              |
| 6        | Thu Feb 4  | 1,268,100  |                           |                           |                        |                        | —              |              |              |
| **8**    | Fri Feb 5  | 1,690,800  |                           |                           |                        |                        | **MPI due**    |              |              |
| 10       | Sat Feb 6  | 2,113,500  |                           |                           |                        |                        | —              |              |              |
| 12       | Sun Feb 7  | 2,536,200  |                           |                           |                        |                        | —              |              |              |
| **14**   | Mon Feb 8  | 2,958,900  |                           |                           |                        |                        | **MPI due**    |              |              |
| 16       | Tue Feb 9  | 3,381,600  |                           |                           |                        |                        | —              |              |              |
| **18**   | Wed Feb 10 | 3,804,300  |                           |                           |                        |                        | **MPI due**    |              |              |
| 20       | Thu Feb 11 | 4,227,000  |                           |                           |                        |                        | —              |              |              |
| **22**   | Fri Feb 12 | 4,649,700  |                           |                           |                        |                        | **MPI due**    |              |              |
| 24       | Sat Feb 13 | 5,072,400  |                           |                           |                        |                        | —              |              |              |
| 26       | Sun Feb 14 | 5,495,100  |                           |                           |                        |                        | —              |              |              |
| **28**   | Mon Feb 15 | 5,917,800  |                           |                           |                        |                        | **MPI due**    |              |              |

##### Sheet E. Stops and restarts

| **Date, time** | **Bracket** | **Pass, step, cycle** | **Interlock or reason** | **Cause and action** | **Signed, restart** |
|----------------|-------------|-----------------------|-------------------------|----------------------|---------------------|
|                |             |                       |                         |                      |                     |
|                |             |                       |                         |                      |                     |
|                |             |                       |                         |                      |                     |
|                |             |                       |                         |                      |                     |
|                |             |                       |                         |                      |                     |

… (the rest is in the original file)
