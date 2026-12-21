# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_SaltProng\_Y1\_Annual\_Report\_FINAL.docx

[Open the file](output/1_SaltProng_Y1_Annual_Report_FINAL.docx) · Word document, 279 KB

Monitoring year 1 July 2025 to 30 June 2026  
Prepared for Salt Prong Wind, LLC, managed by Harrow Creek Energy, and the Technical Advisory Committee  
Prepared by Trinity Fork Ecological Consultants, Dallas, Texas  
This report replaces draft v2 of 17 July 2026. The estimates in the draft should not be used.

#### Summary

**The Year 1 bat estimate is 15.0 bats per MW (90% confidence interval 12.5 to 19.3), or about 2,480 bats at the 66 turbines. This is Level 3 under the Bird and Bat Conservation Strategy (BBCS), whose trigger is more than 10.0.**

Searchers found 157 bats at the 24 searched turbines. The estimate is higher than the count because 42 turbines were not searched, most bats at road and pad plots fall outside the searched ground, scavengers remove carcasses, and searchers miss some. All the other methods and assumptions we tried also gave more than 10.0.

- **Response due.** Level 3 calls for all turbines to be curtailed below 5.0 m/s, sunset to sunrise, 1 August to 31 October. The start is due within 10 calendar days after the Company receives this estimate. Standardized monitoring must be repeated in Year 2.

- **Birds.** Small birds were 1.04 per MW (0.60 to 1.70) and large birds 0.19 per MW (0.08 to 0.31). Both are below their triggers.

- **Species of Management Concern.** One bat found on 8 September 2025 cannot be ruled out as a tricolored bat. Its identity must be confirmed by a specialist or by genetic analysis.

- **Fall curtailment.** Five of the 12 program turbines lost the 5.0 m/s setting for 50 nights. On the nights the program did run, estimated bat fatality was 58% lower than at normal cut-in (90% CI 32% to 80%).

- **All 66 turbines curtailed.** With every turbine on the 5.0 m/s fall program, we would expect Year 1 to have been about 9.2 bats per MW (6.7 to 12.9). That is about 39% lower than it was, but not clearly below 10.0.

- **Monitoring standard met.** The average chance of finding a bat killed at a searched turbine in the fall program was 0.22. The BBCS asks for 0.15 or more.

#### 1. Introduction

The Salt Prong Wind Project is in Stonewall County, Texas. It is owned by Salt Prong Wind, LLC, managed by Harrow Creek Energy (the Company). It has 66 turbines of 2.5 MW, 165 MW in all, and entered service in late 2024. Thirty turbines stand on the rim of a caprock escarpment and 36 are in the interior.

Section 6 of the BBCS (v2.1, 9 December 2024) requires standardized fatality monitoring and an annual report to the Company and the Technical Advisory Committee (TAC). This report covers the first monitoring year. Turbines are shown by code: R for rim, N for interior.

#### 2. Methods

##### 2.1 Searches

Twenty-four turbines were searched for the full year, 8 on the rim and 16 in the interior. Ten had cleared plots, mown to a 60 m radius. Fourteen had road and pad plots, which cover the gravel pad and the access road out to 100 m.

Cleared plots were scheduled twice weekly in fall, and road and pad plots weekly. Both were weekly in spring and summer and every two weeks in winter. Clearing searches were made on 28 to 30 June 2025. At each search the crew recorded one visibility class: Easy, Moderate or Difficult. Incidental finds and finds in clearing searches are reported but do not enter the estimates.

##### 2.2 Bias trials

Searcher efficiency was tested with 338 specimens set out before scheduled searches without the searchers knowing. Carcass persistence was tested with 252 specimens checked for up to 35 days. The bat estimate uses bats only. Dark house mice were also set out, but searchers found them more often than bats in grass (8 of 14 against 6 of 37 in difficult visibility) and they disappeared sooner. They do not stand in for bats at this site.

##### 2.3 Estimation

We used the general approach of GenEst (Dalthorp and others 2018): divide each carcass found by the chance of finding it, then scale up to the facility. We coded it in Python rather than using the GenEst software. The companion workbook repeats the point estimates as live formulas.

- **Persistence.** The chance a carcass is still there after t days is exp(-t/m). Mean persistence m was fitted by season. An exponential curve fitted best among the four tested.

- **Searcher efficiency.** A searcher finds a carcass that is present with probability p, set by the visibility class recorded at that search. Each later chance is multiplied by k.

- **Interval.** For an interval of L days since the last completed search, the chance a carcass is there at the next search is m(1 - exp(-L/m))/L. Actual search dates were used, so missed searches count as longer gaps. Four searches after arrival are followed.

- **Searched ground.** Fall distances follow a Rayleigh distribution (scale 21.2 m for bats), fitted to finds and the share of each 10 m ring that was searched. Searched ground holds 96% of the bats that fall at a cleared plot and 21% at a road and pad plot.

- **Scaling, bats.** All 12 program turbines were searched, so they count as themselves. The 42 unsearched turbines all ran at normal cut-in. They take the mean of the searched normal turbines on the same landform.

- **Scaling, birds.** The mean per searched turbine on each landform is applied to all turbines on that landform.

- **Confidence intervals.** We drew 5,000 bootstrap samples of the trials, fall distances and turbines, refitting everything each time. Turbines were resampled within landform and program group. The interval runs from the 5th to the 95th percentile.

##### 2.4 Fall curtailment program

From 1 August to 31 October 2025, 12 searched turbines were to run with a 5.0 m/s cut-in from sunset to sunrise, blades feathered below that speed. We used nightly turbine data to see what each one did. We then compared corrected bats per turbine between turbines that were running at 5.0 m/s and turbines running at 3.0 m/s, on the same landform and in the same part of the season. A program turbine that had lost the setting counts as a 3.0 m/s turbine for those nights.

##### 2.5 Departures from the study plan

Table 1. Departures from Study Plan Revision 1

| **What happened**                                                                                                                                                                                                         | **Effect on the results**                                                                                                                                     |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Five of 12 program turbines ran at 3.0 m/s on the 50 nights of 7 August to 25 September (3.8).                                                                                                                            | Estimates use how turbines actually ran.                                                                                                                      |
| Plots were not mown between late August and 10 to 13 October. After the September rain the cleared plots were in tall grass. 78 of 115 cleared-plot searches from 1 September to 13 October were in Difficult visibility. | Corrected with the visibility class recorded at each search.                                                                                                  |
| No searcher efficiency trials were run from 29 August to 14 October. All tall-grass trials were in May 2026.                                                                                                              | We assume May tall grass is as hard to search as September tall grass. This cannot be checked.                                                                |
| A road washout stopped searches at six turbines from 9 to 24 September (19 searches).                                                                                                                                     | Counted as longer intervals.                                                                                                                                  |
| The trial sheet dates 40 persistence drops in September 2025, 33 of them bats. The field lead’s summary says no drops were made that month, and 7 are at turbines the washout had cut off.                                | We kept them, because the sheet is the field record. Without the 33 bats the estimate is 12.8 per MW. Placement dates need to be checked with the field crew. |
| House mice were used as bat surrogates but left out of the estimate.                                                                                                                                                      | See 2.2.                                                                                                                                                      |

#### 3. Results

##### 3.1 Search effort

Of 1,221 scheduled standardized searches, 1,183 were completed and 38 (3.1%) were missed. The washout accounted for 19, lightning 12, crew vehicles 4, crane work 2 and high wind 1.

Table 2. Standardized searches by plot type and season

| **Plot type** | **Season** | **Scheduled** | **Completed** | **Missed** | **Mean days between searches** | **Longest gap, days** |
|---------------|------------|---------------|---------------|------------|--------------------------------|-----------------------|
| Cleared       | Summer     | 110           | 108           | 2          | 7.4                            | 16                    |
| Cleared       | Fall       | 300           | 288           | 12         | 3.8                            | 21                    |
| Cleared       | Winter     | 80            | 79            | 1          | 12.9                           | 28                    |
| Cleared       | Spring     | 110           | 106           | 4          | 7.1                            | 14                    |
| Road and pad  | Summer     | 145           | 144           | 1          | 7.3                            | 14                    |
| Road and pad  | Fall       | 210           | 197           | 13         | 7.4                            | 35                    |
| Road and pad  | Winter     | 112           | 110           | 2          | 13.4                           | 28                    |
| Road and pad  | Spring     | 154           | 151           | 3          | 7.1                            | 14                    |
| **All**       |            | **1,221**     | **1,183**     | **38**     | **7.4**                        | **35**                |

##### 3.2 Carcasses found

The crew and plant staff recorded 204 carcasses: 188 in standardized searches (157 bats and 31 birds), 8 in clearing searches and 8 incidentally.

Table 3. Carcasses found, by species

| **Group**  | **Species**                                        | **Standardized** | **Clearing** | **Incidental** |
|------------|----------------------------------------------------|------------------|--------------|----------------|
| Bat        | Brazilian free-tailed bat                          | 101              | 4            | 2              |
| Bat        | Eastern red bat                                    | 16               | 0            | 1              |
| Bat        | Hoary bat                                          | 15               | 0            | 2              |
| Bat        | Evening bat                                        | 11               | 0            | 1              |
| Bat        | Silver-haired bat                                  | 5                | 0            | 0              |
| Bat        | Unidentified bat                                   | 5                | 1            | 0              |
| Bat        | Cave myotis                                        | 3                | 0            | 0              |
| Bat        | Bat, not confirmed: possible tricolored bat (3.10) | 1                | 0            | 0              |
| Small bird | Lark sparrow                                       | 5                | 0            | 0              |
| Small bird | Yellow-rumped warbler                              | 5                | 0            | 0              |
| Small bird | Mourning dove                                      | 3                | 0            | 0              |
| Small bird | Grasshopper sparrow                                | 2                | 0            | 0              |
| Small bird | Nashville warbler                                  | 2                | 0            | 0              |
| Small bird | Western meadowlark                                 | 2                | 0            | 0              |
| Small bird | Cliff swallow                                      | 1                | 0            | 0              |
| Small bird | Horned lark                                        | 1                | 0            | 0              |
| Small bird | Ruby-crowned kinglet                               | 1                | 0            | 0              |
| Small bird | Dickcissel                                         | 0                | 2            | 0              |
| Small bird | Scissor-tailed flycatcher                          | 0                | 1            | 0              |
| Large bird | Red-tailed hawk                                    | 4                | 0            | 1              |
| Large bird | Turkey vulture                                     | 2                | 0            | 1              |
| Large bird | Black vulture                                      | 1                | 0            | 0              |
| Large bird | Great horned owl                                   | 1                | 0            | 0              |
| Large bird | Swainson's hawk                                    | 1                | 0            | 0              |
| **Total**  |                                                    | **188**          | **8**        | **8**          |

The unidentified bats were too decomposed or incomplete to name.

Figure 1. Bats found, and bats after correction, at each searched turbine

(picture)

Turbine R2 had the most finds (21), but its corrected total of 59 is in line with the other rim turbines, which run from 37 to 77. It had more finds because it is a cleared plot on the rim at normal cut-in.

##### 3.3 Bias trials

Table 4. Fitted trial results used in the estimates

|                                  | **Bats**  | **Small birds** | **Large birds**        |
|----------------------------------|-----------|-----------------|------------------------|
| Searcher efficiency p: Easy      | 0.84 (47) | 0.91 (31)       | 0.90 (33, all classes) |
| Searcher efficiency p: Moderate  | 0.47 (41) | 0.55 (22)       | as above               |
| Searcher efficiency p: Difficult | 0.21 (37) | 0.38 (20)       | as above               |
| Change per later search, k       | 0.73      | 1.00            | 0.79                   |
| Mean persistence, days: Summer   | 5.3 (20)  | 4.4 (14)        | 38.3 (26, all seasons) |
| Mean persistence, days: Fall     | 4.0 (44)  | 5.8 (20)        | as above               |
| Mean persistence, days: Winter   | 21.9 (12) | 14.8 (12)       | as above               |
| Mean persistence, days: Spring   | 9.4 (18)  | 9.5 (16)        | as above               |

Number of specimens in brackets. For searcher efficiency this is specimens still present at the first search. Large birds had too few trials to split.

##### 3.4 Chance of finding a bat

From 1 August to 31 October, the average chance of finding a bat killed at a searched turbine, allowing for ground not searched, was 0.22 (90% CI 0.15 to 0.29). It was 0.42 at cleared plots and 0.08 at road and pad plots. Counted per bat instead of per turbine, it was 0.18 (92 found of an estimated 523). Either way Year 1 satisfies the BBCS minimum of 0.15.

##### 3.5 Fatality estimates

Table 5. How the bat estimate adds up

| **Group**         | **Turbines in group** | **Searched** | **Bats found** | **Corrected total, searched** | **Mean per turbine** | **Facility total** |
|-------------------|-----------------------|--------------|----------------|-------------------------------|----------------------|--------------------|
| Rim, normal       | 26                    | 4            | 40             | 183.65                        | 45.91                | 1,194              |
| Rim, program      | 4                     | 4            | 26             | 196.21                        | 49.05                | 196                |
| Interior, normal  | 28                    | 8            | 67             | 263.40                        | 32.92                | 922                |
| Interior, program | 8                     | 8            | 24             | 170.81                        | 21.35                | 171                |
| **All**           | **66**                | **24**       | **157**        | **814.07**                    | **37.62**            | **2,483**          |

Facility total = turbines in group x mean per turbine. 2,483 bats / 165 MW = 15.0 bats per MW.

Table 6. Estimated fatality, Year 1, with 90% confidence intervals

| **Group**   | **Found** | **Per MW**          | **Per turbine**     | **Facility total**     |
|-------------|-----------|---------------------|---------------------|------------------------|
| Bats        | 157       | 15.0 (12.5 to 19.3) | 37.6 (31.2 to 48.2) | 2,483 (2,060 to 3,179) |
| Small birds | 22        | 1.04 (0.60 to 1.70) | 2.6 (1.5 to 4.2)    | 172 (99 to 280)        |
| Large birds | 9         | 0.19 (0.08 to 0.31) | 0.5 (0.2 to 0.8)    | 32 (14 to 52)          |

##### 3.6 How firm is the bat estimate?

Table 7 changes one thing at a time. Every version is above the Level 3 trigger of 10.0, and all 5,000 bootstrap draws were too.

Table 7. The bat estimate under other choices

| **Choice**                                            | **Bats per MW** |
|-------------------------------------------------------|-----------------|
| **Reported estimate**                                 | **15.0**        |
| Turbine R2 (most finds) left out                      | 14.4            |
| Persistence drops dated September left out            | 12.8            |
| Mice added to the bat trials                          | 15.3            |
| Visibility class ignored                              | 19.2            |
| Season ignored in persistence                         | 12.3            |
| Distances follow a gamma curve instead of Rayleigh    | 15.3            |
| Cleared plots only, scaled by landform                | 13.6            |
| Road and pad plots only, scaled by landform           | 15.2            |
| A different method: Poisson model of finds per search | 12.5            |

The Poisson model leans more on the cleared plots, where each find needs less correction. Cleared plots and road and pad plots need very different corrections but give similar answers.

The main weakness is the road and pad plots. A find there in fall stands for about 11 bats or more. The largest single weight is one bat found at turbine N4 after a 35-day gap, which stands for 46.

##### 3.7 Timing

Of the bats found in standardized searches, 59% were found from 1 August to 31 October. Half of those had been found by 10 September, and weekly finds then fell by about half. The fall in finds is mostly a fall in detection. From 11 September the chance of finding a bat on a cleared plot dropped from 0.49 to 0.36, because of tall grass and the washout.

After correction, 54% of fall bats died on or after 11 September. At normal turbines the corrected rate was 0.30 bats per turbine per night before that date and 0.28 after it. Rates were lower after the first days of October.

Figure 2. Fall bats by week, as found and after correction

(picture)

24 searched turbines, by date found. Each corrected bar sums the weights of the finds in that week. The last bar is 31 October only.

##### 3.8 Fall curtailment program

All 12 program turbines had the 5.0 m/s setting on 1 August. On 7 August lightning tripped one collector circuit. The controllers there restarted from a local backup file, and five program turbines ran at 3.0 m/s until new settings were loaded on 26 September. The turbine data show this clearly (Table 8). The program ran on 854 of 1,104 planned turbine-nights (77%).

Table 8. Share of hours with wind of 3 to 5 m/s in which the rotor was turning

| **Group**                                | **1 to 6 Aug** | **7 Aug to 25 Sep** | **26 Sep to 31 Oct** |
|------------------------------------------|----------------|---------------------|----------------------|
| 7 program turbines that ran as planned   | 4%             | 4%                  | 4%                   |
| 5 program turbines that lost the setting | 3%             | **97%**             | 4%                   |
| 12 searched normal turbines              | 96%            | 96%                 | 97%                  |

Table 9. Corrected bats at turbines running at each cut-in speed

| **Landform** | **Nights**    | **Turbines at 3.0** | **Mean per turbine (a)** | **Turbines at 5.0 (b)** | **Corrected bats (c)** | **Expected at 3.0 (a x b)** |
|--------------|---------------|---------------------|--------------------------|-------------------------|------------------------|-----------------------------|
| Rim          | 1-6 Aug       | 4                   | 0.00                     | 4                       | 3.8                    | 0.0                         |
| Rim          | 7 Aug-25 Sep  | 6                   | 28.62                    | 2                       | 19.7                   | 57.2                        |
| Rim          | 26 Sep-31 Oct | 4                   | 9.53                     | 4                       | 33.8                   | 38.1                        |
| Interior     | 1-6 Aug       | 8                   | 0.14                     | 8                       | 0.0                    | 1.1                         |
| Interior     | 7 Aug-25 Sep  | 11                  | 17.40                    | 5                       | 15.3                   | 87.0                        |
| Interior     | 26 Sep-31 Oct | 8                   | 3.90                     | 8                       | 17.3                   | 31.2                        |
| **All**      |               |                     |                          |                         | **89.9**               | **214.7**                   |

Reduction = 1 - 89.9 / 214.7 = 58% (90% CI 32% to 80%). Totals are of unrounded values. The workbook has the full figures.

Raw counts should not be used for this comparison. Nine of the 12 program turbines had road and pad plots, where few bats are found under any cut-in speed, against five of the 12 normal turbines. Draft v2 also reported 58%, from raw counts. The match is a coincidence: plot type pushed that figure up and the 50 lost nights pulled it down. Comparing the 12 and 12 as assigned, after correction but ignoring the lost nights, gives 35%. The Poisson model gives 52% (25% to 70%).

##### 3.9 Year 1 with all 66 turbines on the fall program

The TAC chair asked what Year 1 would have looked like with all 66 turbines at 5.0 m/s on fall nights. **Our answer is about 1,520 bats, or 9.2 per MW (90% CI 6.7 to 12.9), instead of 15.0.**

Table 10. Expected Year 1 bats with all 66 turbines on the 5.0 m/s fall program

| **Step**                                                        | **Bats**  |
|-----------------------------------------------------------------|-----------|
| Year 1 as operated (Table 5)                                    | 2,483     |
| Of these, 1 August to 31 October at turbines running at 3.0 m/s | 1,651     |
| 26 rim normal turbines, 35.31 each                              | 918       |
| 28 interior normal turbines, 22.04 each                         | 617       |
| 5 program turbines on their 50 lost nights                      | 116       |
| Avoided: 1,651 x 58.15% (Table 9)                               | 960       |
| **Year 1 with all 66 curtailed: 2,483 - 960**                   | **1,523** |
| **Per MW: 1,523 / 165**                                         | **9.2**   |

In 38% of the bootstrap draws the result was still above 10.0, so we cannot say the year would have been below Level 3. The program has no effect on the 742 bats (4.5 per MW) estimated to have died outside 1 August to 31 October. The answer also assumes the reduction seen at the program turbines would hold at all 66.

##### 3.10 Species of Management Concern

**One bat cannot be ruled out as a tricolored bat (Perimyotis subflavus).** Carcass SP-250908-063 was found on 8 September 2025 in a standardized search at turbine R4, a rim turbine at normal cut-in. It was an adult female, fresh, estimated dead 2 to 3 days. The field log coded it as a myotis not determined to species. The notes describe a small bat with fur dark at the base, pale yellow-brown in the middle and dark at the tip, pinkish forearm skin, and a tail membrane furred on the front third. Forearm length was 33.4 mm. The three cave myotis found measured 43.6 to 44.7 mm. The description fits a tricolored bat. Draft v2 did not identify this find.

The specimen is recorded as held in the freezer at the TFEC Abilene field office. No specialist has examined it. Section 6.4 of the BBCS requires its identity to be confirmed by a qualified mammalogist or by genetic analysis. It also requires TFEC to report it to the Company within 2 business days of this determination, and the Company to report it to the TAC within 5.

The BBCS lists the tricolored bat as proposed for listing as endangered (87 FR 56381, 14 September 2022). That was its status on 9 December 2024. Check the current status before quoting it.

Six other bats, five from standardized searches and one from a clearing search, were too incomplete to identify. They cannot be ruled out either and should be tested at the same time. About 8% of bats killed at turbine R4 in fall are found, so one find does not mean one death. We make no estimate for the species from a single unconfirmed find. No whooping crane or eagle was found.

#### 4. Discussion

Level 3 does not depend on any one choice. Allowing for ground not searched is the largest correction, and by itself takes the draft figure of 6.4 to 13.4. Brazilian free-tailed bats made up 64% of the bats found (101 of 157).

Corrected bat fatality averaged 47 per searched turbine on the rim and 27 in the interior. Only 8 of 30 rim turbines were searched, and 4 of those were in the program. The rim is where more search effort would help most.

The program appears to have worked where it ran. The size of the effect is uncertain because it rests on 12 turbines, and from 7 August to 25 September on seven. We make no comparison with other wind projects. This study did not collect data from other sites, and published rates use different methods.

#### 5. Trigger assessment

Table 11. Year 1 results against the BBCS triggers

| **Group**                     | **Estimate per MW (90% CI)** | **Trigger**             | **Result**                      |
|-------------------------------|------------------------------|-------------------------|---------------------------------|
| Bats                          | 15.0 (12.5 to 19.3)          | Level 3: more than 10.0 | **Level 3 reached**             |
| Small birds                   | 1.04 (0.60 to 1.70)          | More than 4.0           | Not reached                     |
| Large birds                   | 0.19 (0.08 to 0.31)          | More than 1.0           | Not reached                     |
| Species of Management Concern | One possible tricolored bat  | Any find                | **TAC considers it on its own** |

Level 3 calls for the following (BBCS 6.3):

- **(a)** Curtail all turbines below 5.0 m/s, blades feathered, sunset to sunrise, 1 August to 31 October. Start within 10 calendar days after the Company receives the estimate, and repeat in the following fall. An estimate received on 14 August means a start by 24 August 2026; one received on 17 August means 27 August 2026.

- **(b)** Repeat standardized monitoring in the next year, 1 July 2026 to 30 June 2027.

- **(c)** Review the result with the TAC, which meets on 25 August 2026.

The study plan states that 54 turbines need a controller card before they can run a night setting. The other 12 can run one now. The dates and wind speed in (a) can be changed only with TAC concurrence.

#### 6. Recommendations for Year 2

1.  **Start curtailment now at the 12 turbines that can run it.** Level 3 covers all 66, so the Company should bring the TAC a dated plan for the other 54 on 25 August.

2.  **Check the setting every week from turbine data**, and after every controller restart or software update. Put the night setting in the local backup files.

3.  **Run the standardized searches without a gap.** At Year 1 detection rates, fall searches must be under way by about 24 August 2026 for the fall average to reach 0.15.

4.  **Keep the ten cleared plots.** With road and pad plots at all 24 turbines, the fall average would be about 0.08 and Year 2 would not satisfy the BBCS. Mow every three weeks through October, with a second contractor on call.

5.  **Search more rim turbines** where the slopes allow.

6.  **Run bias trials every month, with bats and not mice,** and in tall grass in fall if plots are not mown.

7.  **Keep the fall program at 1 August to 31 October.** The corrected data do not support ending it on 10 September.

8.  **Send the possible tricolored bat and the six unidentified bats for confirmation** before the TAC considers the find.

#### References

Dalthorp, D., L. Madsen, M. Huso, P. Rabie, R. Wolpert, J. Studyvin, J. Simonis, and J. Mintz. 2018. GenEst statistical models: a generalized estimator of mortality. U.S. Geological Survey Techniques and Methods 7-A2.

Salt Prong Wind, LLC. 2024. Bird and Bat Conservation Strategy, Section 6, version 2.1.

Trinity Fork Ecological Consultants. 2025. Post-Construction Fatality Monitoring Study Plan, Year 1, Revision 1.

U.S. Fish and Wildlife Service. 2012. Land-Based Wind Energy Guidelines.

Companion file: Salt Prong Year 1 analysis workbook (Excel). It contains turbine numbers and is not for public release.

Released by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Peggy Brooks, Trinity Fork Ecological Consultants

## 2\_SaltProng\_Y1\_Analysis\_Workbook.xlsx

[Open the file](output/2_SaltProng_Y1_Analysis_Workbook.xlsx) · Excel workbook, 2.4 MB

**Sheet: README**

| Salt Prong Wind Project: Year 1 fatality estimate, analysis workbook |   |
|---|---|
| TFEC 24-0317. Monitoring year 1 July 2025 to 30 June 2026. Supports the final Year 1 report dated 14 August 2026. |   |
| NOT FOR PUBLIC RELEASE. This workbook shows turbine numbers so that field records can be traced. The report uses codes. The key is on the Turbines sheet. Coordinates are left out. |   |
| How to trace a number |   |
| 1. Find it on Results. Each line links to the sheet that calculates it. |   |
| 2. Estimate adds up the facility totals. Curtailment has the program effect and the all-66-turbines scenario. |   |
| 3. Turbines holds the corrected total for each searched turbine. It is the sum of that turbine's rows on Carcasses. |   |
| 4. Carcasses gives each find a weight: 1 / (chance of detection x share of carcasses landing in searched ground). |   |
| 5. Intervals\_Bat, \_SmallBird and \_LargeBird work out the chance of detection for every completed search, from Parameters and the search log. |   |
| 6. Parameters holds the fitted trial values. The checks beside them show that each is at the maximum of its likelihood. |   |
| What is live and what is not |   |
| Yellow cells: fitted or chosen inputs. Change one and the estimates recalculate. Green cells: main results. |   |
| Grey cells: pasted from the Python script on the Code sheet, because they need refitting or resampling (Bootstrap draws, Sensitivity, model selection). Everything else is a formula or a field record. |   |
| Detection model |   |
| A carcass is equally likely to arrive on any day of the interval L since the last completed search. It stays with probability exp(-t/m). The searcher finds it with probability p at the first search, p x k at the second, p x k x k at the third, and so on. Four searches are followed. |   |
| Chance it is there at the first search = m x (1 - exp(-L/m)) / L. m depends on season and p on the visibility class recorded at that search. |   |
| A find can have arrived in the last interval or an earlier one. Its weight averages 1/g over the intervals it could have come from, in proportion to how likely each is. |   |
| Nights: "night of" a date runs from sunset on that date. A search on date b after a search on date a covers the nights of a to b-1. |   |
| Field files used |   |
| SaltProng\_search\_log.csv, SaltProng\_carcass\_log.csv, SaltProng\_bias\_trials.xlsx, SaltProng\_turbines\_and\_plots.xlsx, SaltProng\_SCADA\_nightly\_Aug-Oct2025.xlsx. All rows are reproduced here unchanged apart from the coordinates. |   |
| Sheet | What it holds |
| Results | Every main number in the report, with its source |
| Estimate | Facility totals for bats, small birds and large birds, by group of turbines |
| Curtailment | As-operated program effect, and Year 1 with all 66 turbines curtailed |
| Bridge | From the draft v2 estimate (6.4) to the final estimate, step by step |
| Turbines | Turbine key, program status, finds and corrected totals |
| Carcasses | All 204 carcass records, with the weight of each of the 188 standardized finds |
| Intervals\_Bat | 1,183 completed searches and the chance of detecting a bat |
| Intervals\_SmallBird | Same, small birds |
| Intervals\_LargeBird | Same, large birds |
| Parameters | Fitted searcher efficiency, persistence and distance values, with checks |
| SE\_Trials | 338 searcher efficiency trials |
| CP\_Trials | 252 persistence trials |
| Distance | Fit of the distance distribution |
| Rings | Searched share of each 10 m ring, and area correction by turbine |
| Effort | Searches scheduled, completed and missed |
| Timing | Fall finds by week, raw and corrected |
| SCADA\_Summary | How the 12 program turbines actually ran |
| Sensitivity | The estimate under other choices |
| Bootstrap | 5,000 draws behind the 90% confidence intervals |
| Search\_Log | Field search log |
| SCADA\_Nightly | Plant export, 66 turbines x 92 nights |
| Code | Python script that fits, resamples and cross-checks |

**Sheet: Results**

| Main numbers in the report |   |   |   |   |   |
|---|---|---|---|---|---|
| Values are live links. Section and table numbers refer to the final Year 1 report. |   |   |   |   |   |
| Number | Value | 90% CI low | 90% CI high | In the report | Calculated on |
| Bats per MW per year | 15.0464 | 12.4834 | 19.2685 | Summary, 3.5 | Estimate |
| Bats per turbine per year | 37.6161 | 31.2086 | 48.1714 | Table 6 | Estimate |
| Bats, facility total | 2482.66 | 2059.76 | 3179.31 | Summary, Tables 5, 6 | Estimate |
| Small birds per MW per year | 1.0433 | 0.6017 | 1.6979 | Table 6 | Estimate |
| Small birds per turbine per year | 2.6084 | 1.5042 | 4.2448 | Table 6 | Estimate |
| Small birds, facility total | 172.152 | 99.2752 | 280.159 | Table 6 | Estimate |
| Large birds per MW per year | 0.1918 | 0.0847 | 0.3143 | Table 6 | Estimate |
| Large birds per turbine per year | 0.4794 | 0.2117 | 0.7858 | Table 6 | Estimate |
| Large birds, facility total | 31.6393 | 13.9724 | 51.8651 | Table 6 | Estimate |
| Bats found in standardized searches | 157 |   |   | Table 3 | Turbines |
| Small birds found | 22 |   |   | Table 3 | Turbines |
| Large birds found | 9 |   |   | Table 3 | Turbines |
| Fall detection probability, mean of 24 turbines | 0.2213 | 0.1531 | 0.2908 | 3.4 | Turbines |
| Same, cleared plots | 0.4175 |   |   | 3.4 | Turbines |
| Same, road and pad plots | 0.0811 |   |   | 3.4 | Turbines |
| Fall bats found / fall bats estimated, 24 turbines | 0.1758 |   |   | 3.4 | Turbines |
| Mean fall detection if all 24 plots were road and pad | 0.0811 |   |   | 6 | Turbines |
| Program reduction, nights it ran | 0.5815 | 0.323 | 0.799 | Summary, 3.8 | Curtailment |
| Share of planned turbine-nights that ran | 0.7736 |   |   | 3.8 | Curtailment |
| All 66 curtailed: bats per MW per year | 9.2273 | 6.6697 | 12.8684 | Summary, 3.9 | Curtailment |
| All 66 curtailed: bats, total | 1522.51 | 1100.5 | 2123.29 | 3.9 | Curtailment |
| All 66 curtailed: share of draws above 10.0 | 0.3758 |   |   | 3.9 | Bootstrap |
| Share of fall bats dying from 11 September on | 0.5417 |   |   | 3.7 | Timing |
| Standardized searches scheduled | 1221 |   |   | Table 2 | Effort |
| Standardized searches completed | 1183 |   |   | Table 2 | Effort |
| Standardized searches missed | 38 |   |   | Table 2 | Effort |

**Sheet: Estimate**

| Facility estimates |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bats, as the facility was operated: the 12 program turbines were all searched, so they count as themselves. The 42 turbines nobody searched all ran at the normal 3.0 m/s cut-in, so they take the mean of the searched normal turbines on the same landform. |   |   |   |   |   |   |   |   |
| Bats: group | landform | program | turbines in group | searched | bats found | corrected total, searched | mean per turbine | facility total |
| Rim, normal | Rim | Normal | 26 | 4 | 40 | 183.653 | 45.9132 | 1193.74 |
| Rim, program | Rim | Program | 4 | 4 | 26 | 196.212 | 49.0531 | 196.212 |
| Interior, normal | Interior | Normal | 28 | 8 | 67 | 263.4 | 32.925 | 921.899 |
| Interior, program | Interior | Program | 8 | 8 | 24 | 170.81 | 21.3512 | 170.81 |
| All |   |   | 66 | 24 | 157 | 814.074 | 37.6161 | 2482.66 |
| Installed capacity, MW |   |   |   |   |   |   |   | 165 |
| Bats per MW per year |   |   |   |   |   |   |   | 15.0464 |
| Small birds: group | landform |   | turbines in group | searched | found | corrected total, searched | mean per turbine | facility total |
| Rim | Rim |   | 30 | 8 | 7 | 26.0583 | 3.2573 | 97.7187 |
| Interior | Interior |   | 36 | 16 | 15 | 33.0816 | 2.0676 | 74.4336 |
| All |   |   | 66 | 24 | 22 | 59.1399 | 2.6084 | 172.152 |
| Small birds per MW per year |   |   |   |   |   |   |   | 1.0433 |
| Large birds: group | landform |   | turbines in group | searched | found | corrected total, searched | mean per turbine | facility total |
| Rim | Rim |   | 30 | 8 | 1 | 1.2771 | 0.1596 | 4.7892 |
| Interior | Interior |   | 36 | 16 | 8 | 11.9334 | 0.7458 | 26.8502 |
| All |   |   | 66 | 24 | 9 | 13.2105 | 0.4794 | 31.6393 |
| Large birds per MW per year |   |   |   |   |   |   |   | 0.1918 |
| Birds are not split by program, because the program was not designed to act on them and the counts are small. |   |   |   |   |   |   |   |   |

**Sheet: Curtailment**

| Fall curtailment: effect as operated, and the all-66 scenario |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Corrected bats per turbine in each period, by how the turbine actually ran. The five program turbines on one circuit ran at 3.0 m/s on the nights of 7 Aug to 25 Sep, so they count as normal in that period. |   |   |   |   |   |   |   |   |   |
| landform | period | nights | turbines at 3.0 m/s | corrected bats | mean per turbine (a) | turbines at 5.0 m/s (b) | corrected bats (c) | mean per turbine | expected at 3.0 m/s = a x b |
| Rim | 1-6 Aug | 6 | 4 | 0.0067 | 0.0017 | 4 | 3.841 | 0.9603 | 0.0067 |
| Rim | 7 Aug-25 Sep | 50 | 6 | 171.693 | 28.6155 | 2 | 19.6941 | 9.847 | 57.231 |
| Rim | 26 Sep-31 Oct | 36 | 4 | 38.1267 | 9.5317 | 4 | 33.7569 | 8.4392 | 38.1267 |
| Interior | 1-6 Aug | 6 | 8 | 1.138 | 0.1423 | 8 | 0.003 | 0.0004 | 1.138 |
| Interior | 7 Aug-25 Sep | 50 | 11 | 191.349 | 17.3953 | 5 | 15.2836 | 3.0567 | 86.9767 |
| Interior | 26 Sep-31 Oct | 36 | 8 | 31.2324 | 3.9041 | 8 | 17.2814 | 2.1602 | 31.2324 |
| All |   |   |   |   |   |   | 89.86 |   | 214.712 |
| Reduction on nights the program ran = 1 - corrected / expected |   |   |   |   |   |   |   |   | 0.5815 |
| Turbine-nights planned (12 x 92) |   |   |   |   |   |   |   |   | 1104 |
| Turbine-nights lost (5 x 50) |   |   |   |   |   |   |   |   | 250 |
| Turbine-nights the program ran |   |   |   |   |   |   |   |   | 854 |
| Share that ran |   |   |   |   |   |   |   |   | 0.7736 |
| Year 1 with all 66 turbines at 5.0 m/s on fall nights |   |   |   |   |   |   |   |   | Bats |
| Year 1 as operated (Estimate sheet) |   |   |   |   |   |   |   |   | 2482.66 |
| Fall bats, 26 rim normal turbines |   |   |   |   |   |   |   |   | 918.062 |
| Fall bats, 28 interior normal turbines |   |   |   |   |   |   |   |   | 617.181 |
| Bats on the 50 lost nights, five program turbines |   |   |   |   |   |   |   |   | 115.968 |
| Fall bats at 3.0 m/s, total |   |   |   |   |   |   |   |   | 1651.21 |
| Avoided = that total x reduction |   |   |   |   |   |   |   |   | 960.155 |
| Year 1 with all 66 curtailed |   |   |   |   |   |   |   |   | 1522.51 |
| Per MW per year |   |   |   |   |   |   |   |   | 9.2273 |
| Change from as operated |   |   |   |   |   |   |   |   | -0.3867 |
| Bats outside 1 Aug-31 Oct, which the program does not affect |   |   |   |   |   |   |   |   | 741.593 |
| Same, per MW |   |   |   |   |   |   |   |   | 4.4945 |
| Assumes the reduction seen at the program turbines would hold at every turbine, rim and interior, and on every fall night. |   |   |   |   |   |   |   |   |   |
| Same comparison by program label, ignoring the lost nights |   |   | turbines | fall bats, corrected | mean normal |   | fall bats, corrected, program |   | expected at normal |
| Rim |   |   | 4 |   | 35.3101 |   | 125.878 |   | 141.24 |
| Interior |   |   | 8 |   | 22.0422 |   | 79.9498 |   | 176.337 |
| Reduction by label |   |   |   |   |   |   |   |   | 0.3519 |

**Sheet: Bridge**

| From the draft v2 bat estimate to the final |   |   |   |
|---|---|---|---|
| Each step adds one change to the step before. |   |   |   |
| Draft inputs: searcher efficiency p | 0.64 |   |   |
| Draft inputs: mean persistence t, days | 5.8 |   |   |
| Draft inputs: mean interval I, days | 7.2 |   |   |
| Draft detection = t p/I x (e^(I/t)-1)/(e^(I/t)-1+p) | 0.4091 |   |   |
| Step | Bats per MW | Change | Why |
| 0. Draft v2, rebuilt | 6.3957 |   | Rebuilds the draft figure of 6.4 from its own inputs |
| 1. Allow for ground not searched | 13.3754 | 6.9797 | Road and pad plots cover about 21% of the ground where bats fall, weighted by where they fall. The draft assumed 100%. |
| 2. Detection by visibility, season and actual interval, bats only | 13.5679 | 0.1925 | Mice removed. Tall grass, missed searches and seasonal persistence used as recorded. The effects largely cancel. |
| 3. Scale up by landform and by how turbines ran | 15.0464 | 1.4785 | Half the searched turbines were in the program but only 12 of 66 were. Rim turbines were 8 of 24 searched but are 30 of 66. |

**Sheet: Turbines**

| Turbine key and corrected totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Codes are used in the report. Corrected totals are sums of the Carcasses sheet. NOT FOR PUBLIC RELEASE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| turbine | report code | landform | plot type | fall 2025 program | circuit | program group | bats found | bats 1-6 Aug | bats 7 Aug-25 Sep | bats 26 Sep-31 Oct | bats other nights | bats, corrected total | bats, fall nights | small birds found | small birds, corrected |
| T-03 | R2 | Rim | CLEARED | Normal | 1 | Normal | 21 | 0.0011 | 32.7843 | 17.8745 | 7.92 | 58.5798 | 50.6599 | 2 | 3.7587 |
| T-07 | R3 | Rim | CLEARED | Program | 2 | Program, ran as planned | 11 | 3.8409 | 8.356 | 11.4294 | 16.8094 | 40.4357 | 23.6263 | 2 | 3.0585 |
| T-12 | R5 | Rim | ROADPAD | Program | 3 | Program, lost 50 nights | 7 | 0.0001 | 44.888 | 22.3275 | 9.3187 | 76.5343 | 67.2156 | 1 | 8.107 |
| T-14 | R7 | Rim | ROADPAD | Program | 3 | Program, lost 50 nights | 4 | 0 | 23.6981 | 0 | 17.6937 | 41.3918 | 23.6981 | 0 | 0 |
| T-18 | R4 | Rim | ROADPAD | Normal | 4 | Normal | 4 | 0.0056 | 37.8259 | 0 | 8.1436 | 45.9751 | 37.8315 | 0 | 0 |
| T-23 | R6 | Rim | ROADPAD | Program | 5 | Program, ran as planned | 4 | 0 | 11.3381 | 0 | 26.5123 | 37.8504 | 11.3381 | 1 | 9.6099 |
| T-26 | R1 | Rim | CLEARED | Normal | 6 | Normal | 11 | 0 | 9.2254 | 8.6165 | 18.73 | 36.5719 | 17.8419 | 1 | 1.5243 |
| T-29 | R8 | Rim | ROADPAD | Normal | 6 | Normal | 4 | 0 | 23.2714 | 11.6357 | 7.6189 | 42.526 | 34.9071 | 0 | 0 |
| T-32 | N13 | Interior | CLEARED | Normal | 1 | Normal | 10 | 0 | 7.4044 | 4.5859 | 12.4754 | 24.4656 | 11.9903 | 1 | 1.5037 |
| T-35 | N2 | Interior | CLEARED | Program | 1 | Program, ran as planned | 6 | 0 | 3.4032 | 5.029 | 7.712 | 16.1443 | 8.4323 | 2 | 3.0671 |
| T-38 | N10 | Interior | ROADPAD | Program | 2 | Program, ran as planned | 2 | 0 | 0 | 0 | 14.5051 | 14.5051 | 0 | 0 | 0 |
| T-40 | N1 | Interior | CLEARED | Normal | 2 | Normal | 15 | 1.123 | 15.8858 | 7.2671 | 13.2439 | 37.5197 | 24.2758 | 3 | 6.4032 |
| T-42 | N3 | Interior | ROADPAD | Normal | 2 | Normal | 2 | 0 | 36.9375 | 4.1627 | 0 | 41.1003 | 41.1003 | 0 | 0 |
| T-44 | N7 | Interior | CLEARED | Program | 3 | Program, lost 50 nights | 6 | 0.0007 | 7.6979 | 5.6384 | 0 | 13.337 | 13.337 | 2 | 2.909 |
| T-45 | N4 | Interior | ROADPAD | Program | 3 | Program, lost 50 nights | 4 | 0 | 39.684 | 6.614 | 28.8399 | 75.1379 | 46.2979 | 0 | 0 |
| T-47 | N9 | Interior | ROADPAD | Program | 3 | Program, lost 50 nights | 1 | 0 | 0 | 0 | 7.0584 | 7.0584 | 0 | 0 | 0 |
| T-49 | N16 | Interior | CLEARED | Normal | 4 | Normal | 11 | 0.0103 | 4.9973 | 0.006 | 19.1299 | 24.1434 | 5.0136 | 4 | 8.5687 |
| T-52 | N6 | Interior | ROADPAD | Program | 4 | Program, ran as planned | 1 | 0 | 0 | 0 | 7.4001 | 7.4001 | 0 | 0 | 0 |
| T-55 | N5 | Interior | CLEARED | Normal | 5 | Normal | 9 | 0 | 12.5915 | 2.5926 | 4.8738 | 20.058 | 15.1841 | 2 | 3.5793 |
| T-57 | N11 | Interior | ROADPAD | Program | 5 | Program, ran as planned | 1 | 0 | 0 | 0 | 7.8293 | 7.8293 | 0 | 1 | 7.0506 |
| T-59 | N14 | Interior | ROADPAD | Normal | 5 | Normal | 5 | 0.0048 | 32.6457 | 10.8837 | 7.0228 | 50.557 | 43.5342 | 0 | 0 |
| T-61 | N8 | Interior | CLEARED | Normal | 6 | Normal | 12 | 0 | 21.6852 | 1.7343 | 12.8755 | 36.295 | 23.4196 | 0 | 0 |
| T-63 | N12 | Interior | ROADPAD | Program | 6 | Program, ran as planned | 3 | 0.0022 | 11.8804 | 0 | 17.515 | 29.3976 | 11.8826 | 0 | 0 |
| T-66 | N15 | Interior | ROADPAD | Normal | 6 | Normal | 3 | 0 | 11.8195 | 0 | 17.4411 | 29.2607 | 11.8195 | 0 | 0 |
| Total |   |   |   |   |   |   | 157 | 4.9887 | 398.02 | 120.397 | 290.669 | 814.074 | 523.406 | 22 | 59.1399 |
| Cleared plots, mean |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Road and pad plots, mean |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Carcasses**

| Carcass records and weights |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field file SaltProng\_carcass\_log.csv, all rows. Only STANDARD finds enter the estimates. Corrected number = weight / area correction: how many dead animals this find stands for at that turbine. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| carcass\_id | found\_date | turbine | plot\_type | found\_during | species\_code | common\_name | class | distance\_m | bearing\_deg | visibility | condition | est\_time\_since\_death | forearm\_mm | sex | age |
| SP-250628-001 | 2025-06-28 | T-03 | CLEARED | CLEARING | TABR | Brazilian free-tailed bat | Bat | 6.9 | 68 | Easy | Early decomposition | 4-7 d | 43.8 | U | AD |
| SP-250628-002 | 2025-06-28 | T-26 | CLEARED | CLEARING | TABR | Brazilian free-tailed bat | Bat | 22.1 | 139 | Easy | Late decomposition | 4-7 d | 41.4 | M | AD |
| SP-250628-003 | 2025-06-28 | T-35 | CLEARED | CLEARING | TABR | Brazilian free-tailed bat | Bat | 41.8 | 263 | Easy | Desiccated | &gt;14 d | 43.5 | M | U |
| SP-250628-004 | 2025-06-28 | T-42 | ROADPAD | CLEARING | STFL | Scissor-tailed flycatcher | Small bird | 6.5 | 154 | Easy | Late decomposition | 4-7 d |   | U | U |
| SP-250629-005 | 2025-06-29 | T-07 | CLEARED | CLEARING | TABR | Brazilian free-tailed bat | Bat | 22.6 | 220 | Easy | Late decomposition | 8-14 d | 42.2 | U | AD |
| SP-250630-006 | 2025-06-30 | T-32 | CLEARED | CLEARING | UNBA | Unidentified bat | Bat | 40.2 | 257 | Easy | Late decomposition | 4-7 d |   | F | AD |
| SP-250630-007 | 2025-06-30 | T-40 | CLEARED | CLEARING | DICK | Dickcissel | Small bird | 10.6 | 50 | Easy | Desiccated | &gt;14 d |   | U | U |
| SP-250630-008 | 2025-06-30 | T-45 | ROADPAD | CLEARING | DICK | Dickcissel | Small bird | 6.5 | 251 | Easy | Desiccated | &gt;14 d |   | U | U |
| SP-250707-009 | 2025-07-07 | T-32 | CLEARED | STANDARD | LABO | Eastern red bat | Bat | 9.3 | 241 | Easy | Early decomposition | 2-3 d | 37 | M | AD |
| SP-250714-010 | 2025-07-14 | T-49 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 58.4 | 86 | Moderate | Late decomposition | 4-7 d | 43.9 | F | U |
| SP-250715-011 | 2025-07-15 | T-07 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 38 | 184 | Moderate | Desiccated | 8-14 d | 43.3 | U | U |
| SP-250721-012 | 2025-07-21 | T-26 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 17 | 327 | Moderate | Fresh | 0-1 d | 42.4 | M | U |
| SP-250724-013 | 2025-07-24 | T-14 | ROADPAD | STANDARD | LABO | Eastern red bat | Bat | 16.5 | 122 | Easy | Late decomposition | 4-7 d | 40.1 | M | AD |
| SP-250728-014 | 2025-07-28 | T-32 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 30.5 | 127 | Easy | Fresh | 0-1 d | 43.8 | F | AD |
| SP-250729-015 | 2025-07-29 | T-23 | ROADPAD | STANDARD | LASP | Lark sparrow | Small bird | 27.1 | 201 | Easy | Desiccated | &gt;14 d |   | U | U |
| SP-250729-016 | 2025-07-29 | T-35 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 10.4 | 157 | Easy | Fresh | 0-1 d | 42.6 | F | AD |
| SP-250730-017 | 2025-07-30 | T-63 | ROADPAD | STANDARD | TABR | Brazilian free-tailed bat | Bat | 8.8 | 167 | Easy | Early decomposition | 4-7 d | 42 | M | AD |
| SP-250805-018 | 2025-08-05 | T-07 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 33.2 | 36 | Easy | Late decomposition | 4-7 d | 42.6 | U | U |
| SP-250805-019 | 2025-08-05 | T-07 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 19.6 | 48 | Easy | Early decomposition | 2-3 d | 43.8 | U | AD |
| SP-250808-020 | 2025-08-08 | T-07 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 18.4 | 172 | Easy | Fresh | 0-1 d | 42.9 | U | U |
| SP-250808-021 | 2025-08-08 | T-35 | CLEARED | STANDARD | TUVU | Turkey vulture | Large bird | 18.6 | 345 | Easy | Fresh | 0-1 d |   | U | U |
| SP-250808-022 | 2025-08-08 | T-40 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 15.3 | 246 | Easy | Fresh | 0-1 d | 44.7 | U | AD |
| SP-250811-023 | 2025-08-11 | T-49 | CLEARED | STANDARD | LASP | Lark sparrow | Small bird | 16.6 | 170 | Easy | Early decomposition | 2-3 d |   | U | U |
| SP-250814-024 | 2025-08-14 | T-49 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 32.6 | 2 | Easy | Early decomposition | 2-3 d | 44 | U | AD |
| SP-250815-025 | 2025-08-15 | T-40 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 16.2 | 20 | Easy | Early decomposition | 2-3 d | 43.7 | U | AD |
| SP-250818-026 | 2025-08-18 | T-03 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 27.5 | 127 | Easy | Fresh | 0-1 d | 42.6 | F | AD |
| SP-250819-027 | 2025-08-19 | T-44 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 26.3 | 115 | Easy | Early decomposition | 2-3 d | 44.9 | F | U |
| SP-250821-028 | 2025-08-21 | T-09 | NOT SAMPLED | INCIDENTAL | LACI | Hoary bat | Bat | 7.2 | 103 | Easy | Fresh | 0-1 d | 53.3 | U | AD |
| SP-250821-029 | 2025-08-21 | T-49 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 11.8 | 21 | Easy | Early decomposition | 2-3 d | 42.5 | U | AD |
| SP-250822-030 | 2025-08-22 | T-40 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 33.2 | 174 | Easy | Fresh | 0-1 d | 42.8 | U | AD |
| SP-250825-031 | 2025-08-25 | T-03 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 35.3 | 246 | Easy | Fresh | 0-1 d | 43.5 | M | AD |
| SP-250825-032 | 2025-08-25 | T-18 | ROADPAD | STANDARD | NYHU | Evening bat | Bat | 10.6 | 265 | Easy | Early decomposition | 2-3 d | 36.9 | U | AD |
| SP-250825-033 | 2025-08-25 | T-32 | CLEARED | STANDARD | LABO | Eastern red bat | Bat | 5.9 | 227 | Easy | Late decomposition | 8-14 d | 37.7 | F | AD |
| SP-250825-034 | 2025-08-25 | T-49 | CLEARED | STANDARD | GRSP | Grasshopper sparrow | Small bird | 27.6 | 175 | Easy | Fresh | 0-1 d |   | U | U |
| SP-250825-035 | 2025-08-25 | T-55 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 30.1 | 192 | Easy | Fresh | 0-1 d | 42.9 | M | U |
| SP-250825-036 | 2025-08-25 | T-59 | ROADPAD | STANDARD | TABR | Brazilian free-tailed bat | Bat | 39.4 | 83 | Easy | Early decomposition | 2-3 d | 43 | F | JU |
| SP-250826-037 | 2025-08-26 | T-44 | CLEARED | STANDARD | LASP | Lark sparrow | Small bird | 56.3 | 354 | Easy | Early decomposition | 2-3 d |   | U | U |
| SP-250826-038 | 2025-08-26 | T-61 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 44 | 162 | Easy | Early decomposition | 4-7 d | 43.3 | F | AD |
| SP-250827-039 | 2025-08-27 | T-63 | ROADPAD | STANDARD | TABR | Brazilian free-tailed bat | Bat | 6.5 | 352 | Easy | Early decomposition | 2-3 d | 42.3 | M | JU |
| SP-250828-040 | 2025-08-28 | T-03 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 14.4 | 253 | Easy | Late decomposition | 4-7 d | 43.7 | F | AD |
| SP-250828-041 | 2025-08-28 | T-03 | CLEARED | STANDARD | NYHU | Evening bat | Bat | 27.8 | 72 | Easy | Fresh | 0-1 d | 35.9 | U | U |
| SP-250828-042 | 2025-08-28 | T-49 | CLEARED | STANDARD | UNBA | Unidentified bat | Bat | 17.2 | 294 | Easy | Late decomposition | 4-7 d |   | U | AD |
| SP-250828-043 | 2025-08-28 | T-55 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 3.3 | 207 | Easy | Early decomposition | 2-3 d | 43.4 | F | U |
| SP-250829-044 | 2025-08-29 | T-40 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 42.1 | 226 | Easy | Fresh | 0-1 d | 42.1 | F | AD |
| SP-250829-045 | 2025-08-29 | T-44 | CLEARED | STANDARD | LACI | Hoary bat | Bat | 18.1 | 129 | Easy | Fresh | 0-1 d | 52.5 | F | AD |
| SP-250829-046 | 2025-08-29 | T-61 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 56.7 | 254 | Easy | Fresh | 0-1 d | 43 | F | AD |
| SP-250901-047 | 2025-09-01 | T-03 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 45.4 | 330 | Easy | Fresh | 0-1 d | 42.1 | F | AD |
| SP-250901-048 | 2025-09-01 | T-55 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 24.7 | 146 | Easy | Early decomposition | 4-7 d | 42.5 | F | U |
| SP-250902-049 | 2025-09-02 | T-40 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 59.3 | 264 | Easy | Early decomposition | 2-3 d | 41.3 | F | AD |
| SP-250902-050 | 2025-09-02 | T-44 | CLEARED | STANDARD | LABO | Eastern red bat | Bat | 30.5 | 283 | Easy | Early decomposition | 2-3 d | 39.9 | U | AD |
| SP-250902-051 | 2025-09-02 | T-44 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 5.3 | 81 | Easy | Fresh | 0-1 d | 44.7 | M | AD |
| SP-250902-052 | 2025-09-02 | T-61 | CLEARED | STANDARD | LACI | Hoary bat | Bat | 33.8 | 75 | Easy | Fresh | 0-1 d | 55.3 | U | U |
| SP-250903-053 | 2025-09-03 | T-12 | ROADPAD | STANDARD | TABR | Brazilian free-tailed bat | Bat | 6.5 | 166 | Easy | Early decomposition | 2-3 d | 42.7 | F | AD |
| SP-250904-054 | 2025-09-04 | T-03 | CLEARED | STANDARD | TABR | Brazilian free-tailed bat | Bat | 49.7 | 178 | Easy | Fresh | 2-3 d | 42 | U | U |
| SP-250904-055 | 2025-09-04 | T-14 | ROADPAD | STANDARD | TABR | Brazilian free-tailed bat | Bat | 9.4 | 92 | Easy | Fresh | 0-1 d | 43.8 | M | AD |
| SP-250904-056 | 2025-09-04 | T-21 | NOT SAMPLED | INCIDENTAL | LABO | Eastern red bat | Bat | 8.1 | 301 | Easy | Fresh | 0-1 d | 39.2 | U | AD |
| SP-250904-057 | 2025-09-04 | T-55 | CLEARED | STANDARD | LABO | Eastern red bat | Bat | 17.7 | 24 | Easy | Early decomposition | 2-3 d | 38.1 | F | AD |

… (147 more rows and more columns in the original file)

**Sheet: Intervals\_Bat**

| Chance of detection by search interval: bats |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per completed standardized search. Missed searches make the next interval longer. Weights are 1/g averaged over the intervals a find at this search could have come from; they exclude the area correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| key | search\_id | turbine | prev. completed search | this search | days L | season | visibility | p | m | nights 1-6 Aug | nights 7 Aug-25 Sep | nights 26 Sep-31 Oct | other nights | fall nights from 11 Sep | there at 1st search |
| T-03\|20250707 | S0025 | T-03 | 2025-06-28 | 2025-07-07 | 9 | Summer | Easy | 0.8439 | 5.2674 | 0 | 0 | 0 | 9 | 0 | 0.4793 |
| T-03\|20250714 | S0049 | T-03 | 2025-07-07 | 2025-07-14 | 7 | Summer | Moderate | 0.471 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20250721 | S0073 | T-03 | 2025-07-14 | 2025-07-21 | 7 | Summer | Moderate | 0.471 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20250728 | S0097 | T-03 | 2025-07-21 | 2025-07-28 | 7 | Summer | Easy | 0.8439 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20250804 | S0121 | T-03 | 2025-07-28 | 2025-08-04 | 7 | Fall | Easy | 0.8439 | 4.0212 | 3 | 0 | 0 | 4 | 0 | 0.4737 |
| T-03\|20250807 | S0140 | T-03 | 2025-08-04 | 2025-08-07 | 3 | Fall | Easy | 0.8439 | 4.0212 | 3 | 0 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250811 | S0155 | T-03 | 2025-08-07 | 2025-08-11 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 4 | 0 | 0 | 0 | 0.6335 |
| T-03\|20250814 | S0174 | T-03 | 2025-08-11 | 2025-08-14 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 3 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250818 | S0189 | T-03 | 2025-08-14 | 2025-08-18 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 4 | 0 | 0 | 0 | 0.6335 |
| T-03\|20250821 | S0208 | T-03 | 2025-08-18 | 2025-08-21 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 3 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250825 | S0223 | T-03 | 2025-08-21 | 2025-08-25 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 4 | 0 | 0 | 0 | 0.6335 |
| T-03\|20250828 | S0242 | T-03 | 2025-08-25 | 2025-08-28 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 3 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250901 | S0257 | T-03 | 2025-08-28 | 2025-09-01 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 4 | 0 | 0 | 0 | 0.6335 |
| T-03\|20250904 | S0276 | T-03 | 2025-09-01 | 2025-09-04 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 3 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250908 | S0291 | T-03 | 2025-09-04 | 2025-09-08 | 4 | Fall | Moderate | 0.471 | 4.0212 | 0 | 4 | 0 | 0 | 0 | 0.6335 |
| T-03\|20250911 | S0310 | T-03 | 2025-09-08 | 2025-09-11 | 3 | Fall | Moderate | 0.471 | 4.0212 | 0 | 3 | 0 | 0 | 0 | 0.7047 |
| T-03\|20250915 | S0325 | T-03 | 2025-09-11 | 2025-09-15 | 4 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 4 | 0 | 0 | 4 | 0.6335 |
| T-03\|20250918 | S0344 | T-03 | 2025-09-15 | 2025-09-18 | 3 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 3 | 0 | 0 | 3 | 0.7047 |
| T-03\|20250922 | S0359 | T-03 | 2025-09-18 | 2025-09-22 | 4 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 4 | 0 | 0 | 4 | 0.6335 |
| T-03\|20250925 | S0378 | T-03 | 2025-09-22 | 2025-09-25 | 3 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 3 | 0 | 0 | 3 | 0.7047 |
| T-03\|20250929 | S0393 | T-03 | 2025-09-25 | 2025-09-29 | 4 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 1 | 3 | 0 | 4 | 0.6335 |
| T-03\|20251002 | S0412 | T-03 | 2025-09-29 | 2025-10-02 | 3 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 0 | 3 | 0 | 3 | 0.7047 |
| T-03\|20251006 | S0427 | T-03 | 2025-10-02 | 2025-10-06 | 4 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 0 | 4 | 0 | 4 | 0.6335 |
| T-03\|20251009 | S0446 | T-03 | 2025-10-06 | 2025-10-09 | 3 | Fall | Difficult | 0.2103 | 4.0212 | 0 | 0 | 3 | 0 | 3 | 0.7047 |
| T-03\|20251013 | S0461 | T-03 | 2025-10-09 | 2025-10-13 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 4 | 0 | 4 | 0.6335 |
| T-03\|20251016 | S0480 | T-03 | 2025-10-13 | 2025-10-16 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 3 | 0 | 3 | 0.7047 |
| T-03\|20251020 | S0495 | T-03 | 2025-10-16 | 2025-10-20 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 4 | 0 | 4 | 0.6335 |
| T-03\|20251023 | S0514 | T-03 | 2025-10-20 | 2025-10-23 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 3 | 0 | 3 | 0.7047 |
| T-03\|20251027 | S0529 | T-03 | 2025-10-23 | 2025-10-27 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 4 | 0 | 4 | 0.6335 |
| T-03\|20251030 | S0548 | T-03 | 2025-10-27 | 2025-10-30 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 3 | 0 | 3 | 0.7047 |
| T-03\|20251103 | S0563 | T-03 | 2025-10-30 | 2025-11-03 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 2 | 2 | 2 | 0.6335 |
| T-03\|20251106 | S0582 | T-03 | 2025-11-03 | 2025-11-06 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 0 | 3 | 0 | 0.7047 |
| T-03\|20251110 | S0597 | T-03 | 2025-11-06 | 2025-11-10 | 4 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 0 | 4 | 0 | 0.6335 |
| T-03\|20251113 | S0616 | T-03 | 2025-11-10 | 2025-11-13 | 3 | Fall | Easy | 0.8439 | 4.0212 | 0 | 0 | 0 | 3 | 0 | 0.7047 |
| T-03\|20251117 | S0631 | T-03 | 2025-11-13 | 2025-11-17 | 4 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 4 | 0 | 0.9139 |
| T-03\|20251201 | S0655 | T-03 | 2025-11-17 | 2025-12-01 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20251215 | S0679 | T-03 | 2025-12-01 | 2025-12-15 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20251229 | S0703 | T-03 | 2025-12-15 | 2025-12-29 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20260112 | S0727 | T-03 | 2025-12-29 | 2026-01-12 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20260126 | S0751 | T-03 | 2026-01-12 | 2026-01-26 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20260209 | S0775 | T-03 | 2026-01-26 | 2026-02-09 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20260223 | S0799 | T-03 | 2026-02-09 | 2026-02-23 | 14 | Winter | Easy | 0.8439 | 21.8747 | 0 | 0 | 0 | 14 | 0 | 0.7386 |
| T-03\|20260302 | S0823 | T-03 | 2026-02-23 | 2026-03-02 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260309 | S0847 | T-03 | 2026-03-02 | 2026-03-09 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260316 | S0871 | T-03 | 2026-03-09 | 2026-03-16 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260323 | S0895 | T-03 | 2026-03-16 | 2026-03-23 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260330 | S0919 | T-03 | 2026-03-23 | 2026-03-30 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260406 | S0943 | T-03 | 2026-03-30 | 2026-04-06 | 7 | Spring | Easy | 0.8439 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260413 | S0967 | T-03 | 2026-04-06 | 2026-04-13 | 7 | Spring | Moderate | 0.471 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260420 | S0991 | T-03 | 2026-04-13 | 2026-04-20 | 7 | Spring | Moderate | 0.471 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260427 | S1015 | T-03 | 2026-04-20 | 2026-04-27 | 7 | Spring | Moderate | 0.471 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260504 | S1039 | T-03 | 2026-04-27 | 2026-05-04 | 7 | Spring | Difficult | 0.2103 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260511 | S1063 | T-03 | 2026-05-04 | 2026-05-11 | 7 | Spring | Difficult | 0.2103 | 9.3931 | 0 | 0 | 0 | 7 | 0 | 0.705 |
| T-03\|20260518 | S1087 | T-03 | 2026-05-11 | 2026-05-18 | 7 | Summer | Difficult | 0.2103 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20260525 | S1111 | T-03 | 2026-05-18 | 2026-05-25 | 7 | Summer | Moderate | 0.471 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20260601 | S1135 | T-03 | 2026-05-25 | 2026-06-01 | 7 | Summer | Moderate | 0.471 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |
| T-03\|20260608 | S1159 | T-03 | 2026-06-01 | 2026-06-08 | 7 | Summer | Easy | 0.8439 | 5.2674 | 0 | 0 | 0 | 7 | 0 | 0.5533 |

… (1,126 more rows and more columns in the original file)

**Sheet: Intervals\_SmallBird**

| Chance of detection by search interval: small birds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per completed standardized search. Missed searches make the next interval longer. Weights are 1/g averaged over the intervals a find at this search could have come from; they exclude the area correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| key | search\_id | turbine | prev. completed search | this search | days L | season | visibility | p | m | nights 1-6 Aug | nights 7 Aug-25 Sep | nights 26 Sep-31 Oct | other nights | fall nights from 11 Sep | there at 1st search |
| T-03\|20250707 | S0025 | T-03 | 2025-06-28 | 2025-07-07 | 9 | Summer | Easy | 0.9091 | 4.3636 | 0 | 0 | 0 | 9 | 0 | 0.4232 |
| T-03\|20250714 | S0049 | T-03 | 2025-07-07 | 2025-07-14 | 7 | Summer | Moderate | 0.5485 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20250721 | S0073 | T-03 | 2025-07-14 | 2025-07-21 | 7 | Summer | Moderate | 0.5485 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20250728 | S0097 | T-03 | 2025-07-21 | 2025-07-28 | 7 | Summer | Easy | 0.9091 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20250804 | S0121 | T-03 | 2025-07-28 | 2025-08-04 | 7 | Fall | Easy | 0.9091 | 5.7658 | 3 | 0 | 0 | 4 | 0 | 0.5791 |
| T-03\|20250807 | S0140 | T-03 | 2025-08-04 | 2025-08-07 | 3 | Fall | Easy | 0.9091 | 5.7658 | 3 | 0 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250811 | S0155 | T-03 | 2025-08-07 | 2025-08-11 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 4 | 0 | 0 | 0 | 0.7212 |
| T-03\|20250814 | S0174 | T-03 | 2025-08-11 | 2025-08-14 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 3 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250818 | S0189 | T-03 | 2025-08-14 | 2025-08-18 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 4 | 0 | 0 | 0 | 0.7212 |
| T-03\|20250821 | S0208 | T-03 | 2025-08-18 | 2025-08-21 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 3 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250825 | S0223 | T-03 | 2025-08-21 | 2025-08-25 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 4 | 0 | 0 | 0 | 0.7212 |
| T-03\|20250828 | S0242 | T-03 | 2025-08-25 | 2025-08-28 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 3 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250901 | S0257 | T-03 | 2025-08-28 | 2025-09-01 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 4 | 0 | 0 | 0 | 0.7212 |
| T-03\|20250904 | S0276 | T-03 | 2025-09-01 | 2025-09-04 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 3 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250908 | S0291 | T-03 | 2025-09-04 | 2025-09-08 | 4 | Fall | Moderate | 0.5485 | 5.7658 | 0 | 4 | 0 | 0 | 0 | 0.7212 |
| T-03\|20250911 | S0310 | T-03 | 2025-09-08 | 2025-09-11 | 3 | Fall | Moderate | 0.5485 | 5.7658 | 0 | 3 | 0 | 0 | 0 | 0.7797 |
| T-03\|20250915 | S0325 | T-03 | 2025-09-11 | 2025-09-15 | 4 | Fall | Difficult | 0.375 | 5.7658 | 0 | 4 | 0 | 0 | 4 | 0.7212 |
| T-03\|20250918 | S0344 | T-03 | 2025-09-15 | 2025-09-18 | 3 | Fall | Difficult | 0.375 | 5.7658 | 0 | 3 | 0 | 0 | 3 | 0.7797 |
| T-03\|20250922 | S0359 | T-03 | 2025-09-18 | 2025-09-22 | 4 | Fall | Difficult | 0.375 | 5.7658 | 0 | 4 | 0 | 0 | 4 | 0.7212 |
| T-03\|20250925 | S0378 | T-03 | 2025-09-22 | 2025-09-25 | 3 | Fall | Difficult | 0.375 | 5.7658 | 0 | 3 | 0 | 0 | 3 | 0.7797 |
| T-03\|20250929 | S0393 | T-03 | 2025-09-25 | 2025-09-29 | 4 | Fall | Difficult | 0.375 | 5.7658 | 0 | 1 | 3 | 0 | 4 | 0.7212 |
| T-03\|20251002 | S0412 | T-03 | 2025-09-29 | 2025-10-02 | 3 | Fall | Difficult | 0.375 | 5.7658 | 0 | 0 | 3 | 0 | 3 | 0.7797 |
| T-03\|20251006 | S0427 | T-03 | 2025-10-02 | 2025-10-06 | 4 | Fall | Difficult | 0.375 | 5.7658 | 0 | 0 | 4 | 0 | 4 | 0.7212 |
| T-03\|20251009 | S0446 | T-03 | 2025-10-06 | 2025-10-09 | 3 | Fall | Difficult | 0.375 | 5.7658 | 0 | 0 | 3 | 0 | 3 | 0.7797 |
| T-03\|20251013 | S0461 | T-03 | 2025-10-09 | 2025-10-13 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 4 | 0 | 4 | 0.7212 |
| T-03\|20251016 | S0480 | T-03 | 2025-10-13 | 2025-10-16 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 3 | 0 | 3 | 0.7797 |
| T-03\|20251020 | S0495 | T-03 | 2025-10-16 | 2025-10-20 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 4 | 0 | 4 | 0.7212 |
| T-03\|20251023 | S0514 | T-03 | 2025-10-20 | 2025-10-23 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 3 | 0 | 3 | 0.7797 |
| T-03\|20251027 | S0529 | T-03 | 2025-10-23 | 2025-10-27 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 4 | 0 | 4 | 0.7212 |
| T-03\|20251030 | S0548 | T-03 | 2025-10-27 | 2025-10-30 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 3 | 0 | 3 | 0.7797 |
| T-03\|20251103 | S0563 | T-03 | 2025-10-30 | 2025-11-03 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 2 | 2 | 2 | 0.7212 |
| T-03\|20251106 | S0582 | T-03 | 2025-11-03 | 2025-11-06 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 0 | 3 | 0 | 0.7797 |
| T-03\|20251110 | S0597 | T-03 | 2025-11-06 | 2025-11-10 | 4 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 0 | 4 | 0 | 0.7212 |
| T-03\|20251113 | S0616 | T-03 | 2025-11-10 | 2025-11-13 | 3 | Fall | Easy | 0.9091 | 5.7658 | 0 | 0 | 0 | 3 | 0 | 0.7797 |
| T-03\|20251117 | S0631 | T-03 | 2025-11-13 | 2025-11-17 | 4 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 4 | 0 | 0.8764 |
| T-03\|20251201 | S0655 | T-03 | 2025-11-17 | 2025-12-01 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20251215 | S0679 | T-03 | 2025-12-01 | 2025-12-15 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20251229 | S0703 | T-03 | 2025-12-15 | 2025-12-29 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20260112 | S0727 | T-03 | 2025-12-29 | 2026-01-12 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20260126 | S0751 | T-03 | 2026-01-12 | 2026-01-26 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20260209 | S0775 | T-03 | 2026-01-26 | 2026-02-09 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20260223 | S0799 | T-03 | 2026-02-09 | 2026-02-23 | 14 | Winter | Easy | 0.9091 | 14.8235 | 0 | 0 | 0 | 14 | 0 | 0.6471 |
| T-03\|20260302 | S0823 | T-03 | 2026-02-23 | 2026-03-02 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260309 | S0847 | T-03 | 2026-03-02 | 2026-03-09 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260316 | S0871 | T-03 | 2026-03-09 | 2026-03-16 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260323 | S0895 | T-03 | 2026-03-16 | 2026-03-23 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260330 | S0919 | T-03 | 2026-03-23 | 2026-03-30 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260406 | S0943 | T-03 | 2026-03-30 | 2026-04-06 | 7 | Spring | Easy | 0.9091 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260413 | S0967 | T-03 | 2026-04-06 | 2026-04-13 | 7 | Spring | Moderate | 0.5485 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260420 | S0991 | T-03 | 2026-04-13 | 2026-04-20 | 7 | Spring | Moderate | 0.5485 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260427 | S1015 | T-03 | 2026-04-20 | 2026-04-27 | 7 | Spring | Moderate | 0.5485 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260504 | S1039 | T-03 | 2026-04-27 | 2026-05-04 | 7 | Spring | Difficult | 0.375 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260511 | S1063 | T-03 | 2026-05-04 | 2026-05-11 | 7 | Spring | Difficult | 0.375 | 9.5052 | 0 | 0 | 0 | 7 | 0 | 0.7077 |
| T-03\|20260518 | S1087 | T-03 | 2026-05-11 | 2026-05-18 | 7 | Summer | Difficult | 0.375 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20260525 | S1111 | T-03 | 2026-05-18 | 2026-05-25 | 7 | Summer | Moderate | 0.5485 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20260601 | S1135 | T-03 | 2026-05-25 | 2026-06-01 | 7 | Summer | Moderate | 0.5485 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |
| T-03\|20260608 | S1159 | T-03 | 2026-06-01 | 2026-06-08 | 7 | Summer | Easy | 0.9091 | 4.3636 | 0 | 0 | 0 | 7 | 0 | 0.498 |

… (1,126 more rows and more columns in the original file)

**Sheet: Intervals\_LargeBird**

| Chance of detection by search interval: large birds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per completed standardized search. Missed searches make the next interval longer. Weights are 1/g averaged over the intervals a find at this search could have come from; they exclude the area correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| key | search\_id | turbine | prev. completed search | this search | days L | season | visibility | p | m | nights 1-6 Aug | nights 7 Aug-25 Sep | nights 26 Sep-31 Oct | other nights | fall nights from 11 Sep | there at 1st search |
| T-03\|20250707 | S0025 | T-03 | 2025-06-28 | 2025-07-07 | 9 | Summer | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 9 | 0 | 0.8913 |
| T-03\|20250714 | S0049 | T-03 | 2025-07-07 | 2025-07-14 | 7 | Summer | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20250721 | S0073 | T-03 | 2025-07-14 | 2025-07-21 | 7 | Summer | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20250728 | S0097 | T-03 | 2025-07-21 | 2025-07-28 | 7 | Summer | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20250804 | S0121 | T-03 | 2025-07-28 | 2025-08-04 | 7 | Fall | Easy | 0.9032 | 38.3499 | 3 | 0 | 0 | 4 | 0 | 0.914 |
| T-03\|20250807 | S0140 | T-03 | 2025-08-04 | 2025-08-07 | 3 | Fall | Easy | 0.9032 | 38.3499 | 3 | 0 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250811 | S0155 | T-03 | 2025-08-07 | 2025-08-11 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 0 | 0.9496 |
| T-03\|20250814 | S0174 | T-03 | 2025-08-11 | 2025-08-14 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250818 | S0189 | T-03 | 2025-08-14 | 2025-08-18 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 0 | 0.9496 |
| T-03\|20250821 | S0208 | T-03 | 2025-08-18 | 2025-08-21 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250825 | S0223 | T-03 | 2025-08-21 | 2025-08-25 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 0 | 0.9496 |
| T-03\|20250828 | S0242 | T-03 | 2025-08-25 | 2025-08-28 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250901 | S0257 | T-03 | 2025-08-28 | 2025-09-01 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 0 | 0.9496 |
| T-03\|20250904 | S0276 | T-03 | 2025-09-01 | 2025-09-04 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250908 | S0291 | T-03 | 2025-09-04 | 2025-09-08 | 4 | Fall | Moderate | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 0 | 0.9496 |
| T-03\|20250911 | S0310 | T-03 | 2025-09-08 | 2025-09-11 | 3 | Fall | Moderate | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 0 | 0.9619 |
| T-03\|20250915 | S0325 | T-03 | 2025-09-11 | 2025-09-15 | 4 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 4 | 0.9496 |
| T-03\|20250918 | S0344 | T-03 | 2025-09-15 | 2025-09-18 | 3 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 3 | 0.9619 |
| T-03\|20250922 | S0359 | T-03 | 2025-09-18 | 2025-09-22 | 4 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 4 | 0 | 0 | 4 | 0.9496 |
| T-03\|20250925 | S0378 | T-03 | 2025-09-22 | 2025-09-25 | 3 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 3 | 0 | 0 | 3 | 0.9619 |
| T-03\|20250929 | S0393 | T-03 | 2025-09-25 | 2025-09-29 | 4 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 1 | 3 | 0 | 4 | 0.9496 |
| T-03\|20251002 | S0412 | T-03 | 2025-09-29 | 2025-10-02 | 3 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 0 | 3 | 0 | 3 | 0.9619 |
| T-03\|20251006 | S0427 | T-03 | 2025-10-02 | 2025-10-06 | 4 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 0 | 4 | 0 | 4 | 0.9496 |
| T-03\|20251009 | S0446 | T-03 | 2025-10-06 | 2025-10-09 | 3 | Fall | Difficult | 0.9032 | 38.3499 | 0 | 0 | 3 | 0 | 3 | 0.9619 |
| T-03\|20251013 | S0461 | T-03 | 2025-10-09 | 2025-10-13 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 4 | 0 | 4 | 0.9496 |
| T-03\|20251016 | S0480 | T-03 | 2025-10-13 | 2025-10-16 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 3 | 0 | 3 | 0.9619 |
| T-03\|20251020 | S0495 | T-03 | 2025-10-16 | 2025-10-20 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 4 | 0 | 4 | 0.9496 |
| T-03\|20251023 | S0514 | T-03 | 2025-10-20 | 2025-10-23 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 3 | 0 | 3 | 0.9619 |
| T-03\|20251027 | S0529 | T-03 | 2025-10-23 | 2025-10-27 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 4 | 0 | 4 | 0.9496 |
| T-03\|20251030 | S0548 | T-03 | 2025-10-27 | 2025-10-30 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 3 | 0 | 3 | 0.9619 |
| T-03\|20251103 | S0563 | T-03 | 2025-10-30 | 2025-11-03 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 2 | 2 | 2 | 0.9496 |
| T-03\|20251106 | S0582 | T-03 | 2025-11-03 | 2025-11-06 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 3 | 0 | 0.9619 |
| T-03\|20251110 | S0597 | T-03 | 2025-11-06 | 2025-11-10 | 4 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 4 | 0 | 0.9496 |
| T-03\|20251113 | S0616 | T-03 | 2025-11-10 | 2025-11-13 | 3 | Fall | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 3 | 0 | 0.9619 |
| T-03\|20251117 | S0631 | T-03 | 2025-11-13 | 2025-11-17 | 4 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 4 | 0 | 0.9496 |
| T-03\|20251201 | S0655 | T-03 | 2025-11-17 | 2025-12-01 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20251215 | S0679 | T-03 | 2025-12-01 | 2025-12-15 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20251229 | S0703 | T-03 | 2025-12-15 | 2025-12-29 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20260112 | S0727 | T-03 | 2025-12-29 | 2026-01-12 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20260126 | S0751 | T-03 | 2026-01-12 | 2026-01-26 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20260209 | S0775 | T-03 | 2026-01-26 | 2026-02-09 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20260223 | S0799 | T-03 | 2026-02-09 | 2026-02-23 | 14 | Winter | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 14 | 0 | 0.8378 |
| T-03\|20260302 | S0823 | T-03 | 2026-02-23 | 2026-03-02 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260309 | S0847 | T-03 | 2026-03-02 | 2026-03-09 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260316 | S0871 | T-03 | 2026-03-09 | 2026-03-16 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260323 | S0895 | T-03 | 2026-03-16 | 2026-03-23 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260330 | S0919 | T-03 | 2026-03-23 | 2026-03-30 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260406 | S0943 | T-03 | 2026-03-30 | 2026-04-06 | 7 | Spring | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260413 | S0967 | T-03 | 2026-04-06 | 2026-04-13 | 7 | Spring | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260420 | S0991 | T-03 | 2026-04-13 | 2026-04-20 | 7 | Spring | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260427 | S1015 | T-03 | 2026-04-20 | 2026-04-27 | 7 | Spring | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260504 | S1039 | T-03 | 2026-04-27 | 2026-05-04 | 7 | Spring | Difficult | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260511 | S1063 | T-03 | 2026-05-04 | 2026-05-11 | 7 | Spring | Difficult | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260518 | S1087 | T-03 | 2026-05-11 | 2026-05-18 | 7 | Summer | Difficult | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260525 | S1111 | T-03 | 2026-05-18 | 2026-05-25 | 7 | Summer | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260601 | S1135 | T-03 | 2026-05-25 | 2026-06-01 | 7 | Summer | Moderate | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |
| T-03\|20260608 | S1159 | T-03 | 2026-06-01 | 2026-06-08 | 7 | Summer | Easy | 0.9032 | 38.3499 | 0 | 0 | 0 | 7 | 0 | 0.914 |

… (1,126 more rows and more columns in the original file)

**Sheet: Parameters**

| Fitted values used in the estimate |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maximum likelihood fits to the trial data. Yellow cells feed every Intervals sheet. Bats: fresh bats only. Dark house mice were not used (see model selection below). |   |   |   |   |   |   |   |   |   |
| Searcher efficiency | Easy | Moderate | Difficult | k (change per later search) |   |   |   |   |   |
| Bat | 0.8439 | 0.471 | 0.2103 | 0.7263 |   |   |   |   |   |
| Small bird | 0.9091 | 0.5485 | 0.375 | 0.9997 |   |   |   |   |   |
| Large bird | 0.9032 | 0.9032 | 0.9032 | 0.7908 |   |   |   |   |   |
| Mean persistence, days (exponential) | Summer | Fall | Winter | Spring |   |   |   |   |   |
| Bat | 5.2674 | 4.0212 | 21.8747 | 9.3931 |   |   |   |   |   |
| Small bird | 4.3636 | 5.7658 | 14.8235 | 9.5052 |   |   |   |   |   |
| Large bird | 38.3499 | 38.3499 | 38.3499 | 38.3499 |   |   |   |   |   |
| Distance from tower (Rayleigh) | Scale sigma, m |   |   |   |   |   |   |   |   |
| Bat | 21.202 |   |   |   |   |   |   |   |   |
| Small bird | 20.438 |   |   |   |   |   |   |   |   |
| Large bird | 15.6777 |   |   |   |   |   |   |   |   |
| Large birds: one searcher efficiency and one mean persistence for all conditions, because the trials are too few to split (36 and 26). |   |   |   |   |   |   |   |   |   |
| Trial outcomes (specimens still there at that search) | Visibility | 1st search: found | 1st: not found | 2nd: found | 2nd: not found | 3rd: found | 3rd: not found | 1st search rate | Log-likelihood at fitted values |
| Bat | Easy | 40 | 7 | 1 | 2 | 0 | 0 | 0.8511 | -22.1774 |
| Bat | Moderate | 20 | 21 | 3 | 7 | 0 | 2 | 0.4878 | -35.1501 |
| Bat | Difficult | 6 | 31 | 2 | 9 | 2 | 1 | 0.1622 | -26.4396 |
| Bat surrogate | Easy | 44 | 5 | 0 | 0 | 0 | 0 | 0.898 |   |
| Bat surrogate | Moderate | 17 | 7 | 0 | 1 | 0 | 0 | 0.7083 |   |
| Bat surrogate | Difficult | 8 | 6 | 0 | 1 | 0 | 0 | 0.5714 |   |
| Small bird | Easy | 28 | 3 | 2 | 0 | 0 | 0 | 0.9032 | -10.0537 |
| Small bird | Moderate | 12 | 10 | 4 | 3 | 1 | 1 | 0.5455 | -21.3422 |
| Small bird | Difficult | 8 | 12 | 1 | 3 | 0 | 0 | 0.4 | -15.8772 |
| Large bird | Easy | 14 | 0 | 0 | 0 | 0 | 0 | 1 | -1.425 |
| Large bird | Moderate | 9 | 1 | 1 | 0 | 0 | 0 | 0.9 | -3.5879 |
| Large bird | Difficult | 7 | 2 | 0 | 2 | 2 | 0 | 0.7778 | -9.0311 |
| The fit uses all three searches together, so fitted p differs a little from the 1st search rate. Specimens gone before a search are not counted at it. |   |   |   |   |   |   |   |   |   |
| Check: bat searcher efficiency is at its maximum | p Easy | p Moderate | p Difficult | k | Log-likelihood | Below the fitted value by |   |   |   |
| Fitted | 0.8439 | 0.471 | 0.2103 | 0.7263 | -83.767 | 0 |   |   |   |
| p Easy +0.03 | 0.8739 | 0.471 | 0.2103 | 0.7263 | -83.9442 | 0.1772 |   |   |   |
| p Easy -0.03 | 0.8139 | 0.471 | 0.2103 | 0.7263 | -83.9114 | 0.1443 |   |   |   |
| p Moderate +0.03 | 0.8439 | 0.501 | 0.2103 | 0.7263 | -83.8513 | 0.0842 |   |   |   |
| p Moderate -0.03 | 0.8439 | 0.441 | 0.2103 | 0.7263 | -83.8525 | 0.0855 |   |   |   |
| p Difficult +0.03 | 0.8439 | 0.471 | 0.2403 | 0.7263 | -83.8862 | 0.1192 |   |   |   |
| p Difficult -0.03 | 0.8439 | 0.471 | 0.1803 | 0.7263 | -83.9046 | 0.1375 |   |   |   |
| k +0.03 | 0.8439 | 0.471 | 0.2103 | 0.7563 | -83.7839 | 0.0169 |   |   |   |
| k -0.03 | 0.8439 | 0.471 | 0.2103 | 0.6963 | -83.7839 | 0.0168 |   |   |   |
| Check: mean persistence is at its maximum | Season | Trials | Fitted mean | Log-lik. at fitted | Log-lik. at 0.9 x fitted | Log-lik. at 1.1 x fitted |   |   |   |
| Bat | Summer | 20 | 5.2674 | -45.4899 | -45.603 | -45.5766 |   |   |   |
| Bat | Fall | 44 | 4.0212 | -89.3984 | -89.6455 | -89.588 |   |   |   |
| Bat | Winter | 12 | 21.8747 | -28.172 | -28.2236 | -28.2115 |   |   |   |
| Bat | Spring | 18 | 9.3931 | -40.715 | -40.8166 | -40.793 |   |   |   |
| Small bird | Summer | 14 | 4.3636 | -30.4533 | -30.5326 | -30.5141 |   |   |   |
| Small bird | Fall | 20 | 5.7658 | -46.7642 | -46.8774 | -46.851 |   |   |   |
| Small bird | Winter | 12 | 14.8235 | -28.0319 | -28.1001 | -28.0842 |   |   |   |
| Small bird | Spring | 16 | 9.5052 | -38.6097 | -38.6948 | -38.6749 |   |   |   |
| Large bird | All | 26 | 38.3499 | -51.6795 | -51.7656 | -51.7454 |   |   |   |
| Model selection (AICc, lower is better; from the script) | Exponential | Weibull | Lognormal | Log-logistic |   |   |   |   |   |
| Bat persistence, by season | 416 | 420.6 | 430.3 | 430.6 |   |   |   |   |   |
| Bat persistence, seasons pooled | 441.5 | 439.5 | 442.2 | 442.6 |   |   |   |   |   |
| Small bird persistence, by season | 296.4 | 303.2 | 307.6 | 307 |   |   |   |   |   |
| Small bird persistence, seasons pooled | 301.9 | 303.8 | 303.5 | 304.9 |   |   |   |   |   |
| Large bird persistence, by season | 106.2 | 119.1 | 117.1 | 118.1 |   |   |   |   |   |
| Large bird persistence, seasons pooled | 105.5 | 107.9 | 105.8 | 106.6 |   |   |   |   |   |
| Distance of bats from tower (AIC) | Rayleigh | Weibull | Gamma | Lognormal |   |   |   |   |   |
| All 157 bats | 1110.5 | 1110.7 | 1113.8 | 1124.9 |   |   |   |   |   |
| Mice against bats | Bats | Mice |   |   |   |   |   |   |   |
| Found at 1st search, difficult visibility | 6 of 37 | 8 of 14 |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: SE\_Trials**

| Searcher efficiency trials |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Field file SaltProng\_bias\_trials.xlsx, all rows. |   |   |   |   |   |   |   |   |   |   |
| trial\_id | date\_placed | turbine | plot\_type | specimen | class | visibility\_class | searcher | search\_1 | search\_2 | search\_3 |
| SE-001 | 2025-07-08 | T-35 | CLEARED | House mouse (dark) | Bat surrogate | Easy | VK | Found |   |   |
| SE-002 | 2025-07-14 | T-03 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | EG | Found |   |   |
| SE-003 | 2025-07-14 | T-26 | CLEARED | Rock pigeon | Large bird | Moderate | VK | Found |   |   |
| SE-004 | 2025-07-14 | T-32 | CLEARED | Coturnix quail chick | Small bird | Moderate | VK | Not found | Found |   |
| SE-005 | 2025-07-14 | T-49 | CLEARED | Hoary bat | Bat | Moderate | MS | Found |   |   |
| SE-006 | 2025-07-14 | T-49 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | MS | Not found | Gone |   |
| SE-007 | 2025-07-14 | T-49 | CLEARED | Coturnix quail chick | Small bird | Moderate | MS | Found |   |   |
| SE-008 | 2025-07-14 | T-55 | CLEARED | Evening bat | Bat | Moderate | MS | Not found | Gone |   |
| SE-009 | 2025-07-14 | T-55 | CLEARED | House sparrow | Small bird | Moderate | MS | Found |   |   |
| SE-010 | 2025-07-15 | T-07 | CLEARED | Hoary bat | Bat | Moderate | MS | Not found | Gone |   |
| SE-011 | 2025-07-15 | T-35 | CLEARED | Brazilian free-tailed bat | Bat | Moderate | EG | Found |   |   |
| SE-012 | 2025-07-15 | T-35 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | EG | Not found | Gone |   |
| SE-013 | 2025-07-15 | T-40 | CLEARED | Eastern red bat | Bat | Moderate | MS | Found |   |   |
| SE-014 | 2025-07-15 | T-61 | CLEARED | Hoary bat | Bat | Moderate | EG | Gone |   |   |
| SE-015 | 2025-07-15 | T-61 | CLEARED | Coturnix quail chick | Small bird | Moderate | EG | Found |   |   |
| SE-016 | 2025-07-15 | T-61 | CLEARED | Ring-necked pheasant hen | Large bird | Moderate | EG | Not found | Found |   |
| SE-017 | 2025-07-16 | T-45 | ROADPAD | House mouse (dark) | Bat surrogate | Easy | VK | Found |   |   |
| SE-018 | 2025-07-17 | T-14 | ROADPAD | House mouse (dark) | Bat surrogate | Easy | VK | Found |   |   |
| SE-019 | 2025-07-21 | T-03 | CLEARED | Hoary bat | Bat | Moderate | EG | Found |   |   |
| SE-020 | 2025-07-21 | T-03 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | EG | Gone |   |   |
| SE-021 | 2025-07-21 | T-26 | CLEARED | Brazilian free-tailed bat | Bat | Moderate | EG | Found |   |   |
| SE-022 | 2025-07-21 | T-32 | CLEARED | Brazilian free-tailed bat | Bat | Moderate | MS | Not found | Not found | Gone |
| SE-023 | 2025-07-21 | T-32 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | MS | Found |   |   |
| SE-024 | 2025-07-21 | T-32 | CLEARED | Brown-headed cowbird | Small bird | Moderate | MS | Found |   |   |
| SE-025 | 2025-07-21 | T-49 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | EG | Found |   |   |
| SE-026 | 2025-07-21 | T-49 | CLEARED | House sparrow | Small bird | Moderate | EG | Found |   |   |
| SE-027 | 2025-07-21 | T-49 | CLEARED | Ring-necked pheasant hen | Large bird | Moderate | EG | Found |   |   |
| SE-028 | 2025-07-21 | T-55 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | EG | Found |   |   |
| SE-029 | 2025-07-21 | T-55 | CLEARED | House sparrow | Small bird | Moderate | EG | Found |   |   |
| SE-030 | 2025-07-22 | T-07 | CLEARED | Hoary bat | Bat | Moderate | VK | Found |   |   |
| SE-031 | 2025-07-22 | T-07 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | VK | Found |   |   |
| SE-032 | 2025-07-22 | T-07 | CLEARED | Brown-headed cowbird | Small bird | Moderate | VK | Not found | Found |   |
| SE-033 | 2025-07-22 | T-35 | CLEARED | Hoary bat | Bat | Moderate | VK | Found |   |   |
| SE-034 | 2025-07-22 | T-35 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | VK | Not found | Gone |   |
| SE-035 | 2025-07-22 | T-35 | CLEARED | House sparrow | Small bird | Moderate | VK | Found |   |   |
| SE-036 | 2025-07-22 | T-40 | CLEARED | Hoary bat | Bat | Moderate | VK | Found |   |   |
| SE-037 | 2025-07-22 | T-44 | CLEARED | House mouse (dark) | Bat surrogate | Moderate | VK | Not found | Gone |   |
| SE-038 | 2025-07-22 | T-61 | CLEARED | Brown-headed cowbird | Small bird | Moderate | EG | Found |   |   |
| SE-039 | 2025-07-24 | T-14 | ROADPAD | Rock pigeon | Large bird | Easy | MS | Found |   |   |
| SE-040 | 2025-07-28 | T-18 | ROADPAD | Hoary bat | Bat | Easy | MS | Found |   |   |
| SE-041 | 2025-07-31 | T-66 | ROADPAD | House mouse (dark) | Bat surrogate | Easy | EG | Found |   |   |
| SE-042 | 2025-07-31 | T-66 | ROADPAD | House sparrow | Small bird | Easy | EG | Found |   |   |
| SE-043 | 2025-08-04 | T-42 | ROADPAD | Hoary bat | Bat | Easy | MS | Not found | Gone |   |
| SE-044 | 2025-08-04 | T-49 | CLEARED | House mouse (dark) | Bat surrogate | Easy | EG | Found |   |   |
| SE-045 | 2025-08-05 | T-07 | CLEARED | Coturnix quail chick | Small bird | Easy | VK | Found |   |   |
| SE-046 | 2025-08-06 | T-38 | ROADPAD | Eastern red bat | Bat | Easy | EG | Found |   |   |
| SE-047 | 2025-08-07 | T-14 | ROADPAD | Brazilian free-tailed bat | Bat | Easy | EG | Found |   |   |
| SE-048 | 2025-08-07 | T-55 | CLEARED | House mouse (dark) | Bat surrogate | Easy | EG | Found |   |   |
| SE-049 | 2025-08-07 | T-55 | CLEARED | House sparrow | Small bird | Easy | EG | Found |   |   |
| SE-050 | 2025-08-08 | T-61 | CLEARED | House mouse (dark) | Bat surrogate | Easy | EG | Found |   |   |
| SE-051 | 2025-08-11 | T-03 | CLEARED | Eastern red bat | Bat | Easy | VK | Found |   |   |
| SE-052 | 2025-08-12 | T-40 | CLEARED | House mouse (dark) | Bat surrogate | Easy | VK | Not found | Gone |   |
| SE-053 | 2025-08-14 | T-47 | ROADPAD | House mouse (dark) | Bat surrogate | Easy | MS | Found |   |   |
| SE-054 | 2025-08-14 | T-47 | ROADPAD | Ring-necked pheasant hen | Large bird | Easy | MS | Found |   |   |
| SE-055 | 2025-08-14 | T-57 | ROADPAD | House mouse (dark) | Bat surrogate | Easy | EG | Found |   |   |
| SE-056 | 2025-08-14 | T-66 | ROADPAD | Eastern red bat | Bat | Easy | VK | Gone |   |   |
| SE-057 | 2025-08-19 | T-35 | CLEARED | Brazilian free-tailed bat | Bat | Easy | EG | Found |   |   |

… (281 more rows in the original file)

… (11 more sheets in the original file: CP\_Trials, Distance, Rings, Effort, Timing, SCADA\_Summary, Sensitivity, Bootstrap, Search\_Log, SCADA\_Nightly, Code)

## 3\_HarrowCreek\_comments\_with\_TFEC\_responses.docx

[Open the file](output/3_HarrowCreek_comments_with_TFEC_responses.docx) · Word document, 39 KB

#### Salt Prong Wind, LLC: comments on Year 1 report, draft v2

From: Tamika Martinez, Environmental Compliance Manager, Harrow Creek Energy (manager of Salt Prong Wind, LLC)  
To: Peggy Brooks, Trinity Fork Ecological Consultants  
Date: 5 August 2026

**TFEC response: 14 August 2026. Section numbers in the responses are those of the final report.**

Thanks for the draft. Comments from our side (compliance, operations, asset management) are below. Please return the table with your response beside each one, along with the final report.

| **No.** | **Section** | **Comment**                                                                                                                                                                                                                                         | **TFEC response**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Summary     | Please lead the Summary with "curtailment cut bat fatalities by 58%". Asset management will use that sentence in the lender report and a press release.                                                                                             | **Not accepted as worded.** The draft’s 58% compared raw counts and should not be used. The final report leads with the annual estimate and the Level 3 result. After correction, the effect on the nights the program ran is also 58%, with a 90% confidence interval of 32% to 80%. If asset management needs a sentence, we can support this one: “At turbines running the 5.0 m/s cut-in on fall nights, estimated bat fatality was 58% lower than at normal cut-in (90% confidence interval 32% to 80%).” Five of the 12 program turbines lost the setting from 7 August to 25 September 2025 after a circuit trip. See 3.8. |
| 2       | Summary, 4  | Please state clearly that the project had no effect on any listed or proposed species in Year 1. Our lender covenant certificate quotes this line.                                                                                                  | **Not accepted.** We cannot make this statement. One bat found on 8 September 2025 (SP-250908-063) cannot be ruled out as a tricolored bat, which the BBCS lists as proposed for listing as endangered. Its identity must be confirmed. A lack of finds would not show “no effect” either, because most carcasses are never found. Please do not quote the draft’s line in the covenant certificate. See 3.10.                                                                                                                                                                                                                    |
| 3       | 3.5         | Figure 2 shows bat activity dropping by half after 11 September, and half of the fall bats were in by the 10th. If we curtail again, operations wants to run it 1 August to 10 September only. Please say that the data support the shorter season. | **Not accepted.** The drop is in detection, not in deaths. After 11 September the cleared plots were in tall grass and a washout stopped searches at six turbines. After correction, 54% of fall bats died on or after 11 September, at almost the same nightly rate as before. Ending on 10 September would leave those bats unprotected. Rates do fall in October. Any change of dates needs TAC concurrence (BBCS 6.3). See 3.7.                                                                                                                                                                                               |
| 4       | Fig. 1      | T-03 had 21 bats, far more than any other turbine. It is an outlier and not typical of the site. Please drop it from the estimate, or show the estimate without it.                                                                                 | **Estimate without it added; turbine kept in.** Without T-03 the estimate is 14.4 bats per MW (90% CI 12.2 to 18.3), still Level 3. The record shows no error. T-03 has the most finds because it is a cleared plot on the rim at normal cut-in. After correction its total is in line with the other rim turbines. See Figure 1 and 3.6.                                                                                                                                                                                                                                                                                         |
| 5       | 5           | For Year 2 please recommend road and pad plots at all 24 turbines, searched weekly in fall, and no cleared plots. Mowing cost us \$61,000 and the pads are easier to search.                                                                        | **Not accepted.** Road and pad plots catch only about 21% of the bats that fall. With them at all 24 turbines the average chance of finding a bat in fall would be about 0.08. The BBCS needs 0.15, so Year 2 would not satisfy it. At Year 1 rates five cleared plots is the fewest that reaches 0.15, with no margin. We recommend keeping ten. We recognize the \$61,000 cost and can discuss how to lower it. See 3.4 and 6.                                                                                                                                                                                                  |
| 6       | 3.4         | Our executives will ask why 157 bats found becomes a much larger number. Can the Summary use the count found and leave the estimate in the body?                                                                                                    | **Partly accepted.** The Summary now gives the count and explains in one sentence why the estimate is higher. The estimate stays in the Summary, because the BBCS trigger is judged on it and not on the count.                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 7       | 4           | Please add a sentence saying that Salt Prong is low compared with other Texas wind projects.                                                                                                                                                        | **Not accepted.** This study has no data from other projects, and published rates use different methods. At 15.0 bats per MW and Level 3, we could not defend “low”. See 4.                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 8       | General     | The public version should not show turbine numbers or coordinates. Codes are fine.                                                                                                                                                                  | **Accepted.** The report uses codes throughout and has no coordinates, so it can serve as the public version. The analysis workbook and this table show turbine numbers and are not for public release.                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 9       | 1           | Please give the owner as "Salt Prong Wind, LLC, managed by Harrow Creek Energy".                                                                                                                                                                    | **Accepted.** Changed on the title page and in section 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

**A change your comments did not raise.** The draft put Year 1 at 6.4 bats per MW, Level 2. The final estimate is 15.0 (90% CI 12.5 to 19.3), which is Level 3. The draft made no allowance for ground that was not searched. Level 3 calls for curtailment of all turbines to start within 10 calendar days after the Company receives the estimate, and for standardized monitoring to be repeated in Year 2. See sections 5 and 6. Please do not use the draft’s figures in any document.

## 4\_Note\_to\_Peggy.docx

[Open the file](output/4_Note_to_Peggy.docx) · Word document, 38 KB

**To:** Peggy Brooks **Re:** Salt Prong Year 1 report, TFEC 24-0317 **Date:** 11 August 2026

**The result has changed from Level 2 to Level 3.** Bats are 15.0 per MW (90% CI 12.5 to 19.3), not 6.4. Every other method I tried also came out above 10. There is also a possible tricolored bat that the draft missed, and **it has to be reported by Thursday.**

**What you need to do or decide**

1.  **By Thursday 13 August: report the bat to Tamika.** SP-250908-063, logged as “myotis”, fits a tricolored bat. The BBCS gives us 2 business days from today, so this can’t wait for the report. The Company then has 5 business days to tell the committee. The wording is in file 5. The record dates from last September, so expect to be asked why it is late.

2.  **Get the specimen confirmed.** It should be in the Abilene freezer. Have someone check that it is there, then choose a mammalogist or a genetics lab. Send the six unidentified bats too.

3.  **Before release: check the tricolored bat’s current federal listing status.** I couldn’t check it. The report gives only the status in the BBCS, as of December 2024.

4.  **Decide when Tamika gets the report.** Receipt starts a 10-day clock to curtail all 66 turbines: by 24 August if she gets it Friday, 27 August if Monday. I’d call her first and send it Friday. She still thinks this is Level 2 and wants the 58% for a lender report and press release. Only 12 turbines can run the setting now; 54 need a controller card, so the Company needs a plan for the 25th.

5.  **Find a Year 2 crew.** Level 3 requires another year of searches. Year 2 began on 1 July, Marvin’s last searches were 30 June and he is at Coleman County through August. I found no sign of searches since. At Year 1 rates they must start by about 24 August to meet the 0.15 detection minimum.

6.  **Ask Marvin about the September persistence trials.** He wrote that no drops were made in September. The trial sheet has 40, seven of them at turbines the washout had cut off. I kept them and say so in the report. Without the 33 bats the estimate is 12.8, still Level 3.

7.  **Sign the report.** I took Daniel’s name off the title page because the numbers are no longer his.

**What changed from Daniel’s draft, and why**

| **Change**                                                                                                                     | **Bats per MW** |
|--------------------------------------------------------------------------------------------------------------------------------|-----------------|
| Daniel’s draft, which I could rebuild from his stated inputs                                                                   | 6.4             |
| Allowed for ground not searched. Road and pad plots catch only about 21% of the bats that fall; he assumed all of them.        | 13.4            |
| Detection by grass height, season and actual search dates, with mice removed from the trials. These largely cancel out.        | 13.6            |
| Scaled up by rim and interior, and by how turbines ran. Half the searched turbines were in the program, but only 12 of all 66. | **15.0**        |

- **Curtailment.** Five of the 12 program turbines lost the setting for 50 nights (7 August to 25 September). The draft said all 12 ran on all 92. On the nights it ran, the cut is 58% (32% to 80%). It matches the draft’s 58% only by coincidence.

- **Ronald’s question.** With all 66 on the fall program we’d expect about 9.2 bats per MW (6.7 to 12.9). Don’t let anyone say that would have been below Level 3: there is about a 4 in 10 chance it would not.

- **Tamika’s comments.** Accepted: codes and owner name. Partly: the count in the Summary, and T-03, where we show the estimate without it (14.4) but keep it in. Declined: the 58% line, “no effect” on species, ending on 10 September, no cleared plots, and “low for Texas”.

- **Method.** I used the GenEst approach in Python, not the GenEst package. The code is in the workbook. The weakest point is that all tall-grass trials were in May, while the tall grass was in September.

- **Workbook.** It shows turbine numbers. TPWD and USFWS may have to release what they hold, so ask Tamika before it goes to them.

## 5\_DRAFT\_notice\_to\_Tamika\_due\_13\_Aug.docx

[Open the file](output/5_DRAFT_notice_to_Tamika_due_13_Aug.docx) · Word document, 37 KB

**DRAFT for Peggy Brooks to send by Thursday 13 August 2026**

**To:** Tamika Martinez, Harrow Creek Energy  
**Subject:** Salt Prong: possible tricolored bat, notice under BBCS section 6.4

Tamika,

This is notice under section 6.4 of the Bird and Bat Conservation Strategy. While preparing the final Year 1 report, we determined on 11 August 2026 that one bat found at Salt Prong cannot be ruled out as a tricolored bat (Perimyotis subflavus), a Species of Management Concern.

**The find.** Carcass SP-250908-063, found 8 September 2025 in a standardized search at T-18, 5.8 m from the tower. Adult female, fresh, estimated dead 2 to 3 days. Forearm 33.4 mm. Fur dark at the base, pale yellow-brown in the middle, dark at the tip. Pinkish forearm skin. Tail membrane furred on the front third. T-18 was running at normal cut-in.

**What we know and don’t know.** The field log coded it as a myotis not determined to species, and draft v2 did not flag it. No specialist has examined it. It is recorded as held in our Abilene freezer. We will have its identity confirmed by a qualified mammalogist or by genetic analysis, along with six other bats that were too incomplete to identify.

**What the BBCS asks of the Company.** Please report the find to the Technical Advisory Committee within 5 business days.

Please do not use the draft report’s statement that no Species of Management Concern were found, including in the lender covenant certificate.

Peggy Brooks  
Trinity Fork Ecological Consultants
